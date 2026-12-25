from dataclasses import replace
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import governanca_manifesto as governance


def target(branch="community"):
    source = {"integration": "community", "main": "integration"}.get(branch, "feat/example")
    return governance.Target(
        governance.REPOSITORY, 1, branch, "a" * 40, "b" * 40,
        governance.REPOSITORY, source, "c" * 64,
    )


def change(name, **document):
    return governance.Change(
        governance.ROOT + name + ".json", "A", json.dumps(document).encode()
    )


CONTRIBUTION = change("tdg02", version=1, kind="contribution", issues=[45])
PUBLICATION = change("publication-80", version=1, kind="publication", publication=80)
TREE = "d" * 40


def approved(target, publication=PUBLICATION):
    return governance.ApprovedBatch(
        target, TREE, publication.path, hashlib.sha256(publication.contents).hexdigest(),
    )


def evaluate_promotion(destination, changes, previous=None, publication=PUBLICATION):
    return governance.evaluate_manifest(
        destination, changes, issue, True, previous,
        merge_tree_sha=TREE, approved_batch=approved(destination, publication),
    )


def issue(number):
    if number == 80:
        return governance.Issue("Publicação: candidata sintética", False)
    if number == 45:
        return governance.Issue("Rastreabilidade", False)
    if number == 95:
        return governance.Issue("Pull request", True)
    raise governance.GovernanceError("Issue indisponível.")


class ManifestTests(unittest.TestCase):
    def test_reads_versioned_record_for_this_proposal(self):
        relative = governance.ROOT + "tdg02-manifest-proposal.json"
        repository = Path(__file__).resolve().parents[2]
        contents = (repository / relative).read_bytes()
        record = governance.read_record(governance.Change(relative, "A", contents))
        self.assertEqual((record.kind, record.numbers), ("contribution", (45,)))

    def test_contributions_can_accumulate_in_the_promotion(self):
        other = change("outra-mudanca", version=1, kind="contribution", issues=[45])
        diff = (CONTRIBUTION, other, PUBLICATION)
        digest = evaluate_promotion(target("integration"), diff)
        self.assertEqual(
            evaluate_promotion(target("integration"), diff[::-1]), digest
        )

    def test_requires_independent_acceptance_of_the_actual_cumulative_tree(self):
        destination = target("integration")
        for batch in (None, replace(approved(destination), merge_tree_sha="a" * 40)):
            with self.subTest(batch=batch), self.assertRaisesRegex(governance.GovernanceError, "sem aceite"):
                governance.evaluate_manifest(
                    destination, (PUBLICATION,), issue, True, merge_tree_sha=TREE, approved_batch=batch,
                )

    def test_cancellation_keeps_history_and_allows_one_replacement(self):
        old = change("old", version=1, kind="publication", publication=999)
        cancel = change("cancel-old", version=1, kind="publication-cancellation", cancels="old.json")
        for active, pending in ((False, {old.path}), (True, set())):
            with self.subTest(active=active, pending=pending), self.assertRaises(governance.GovernanceError):
                governance.evaluate_manifest(
                    target(), (CONTRIBUTION, cancel), issue, active, pending_publications=frozenset(pending),
                )
        governance.evaluate_manifest(
            target(), (CONTRIBUTION, cancel, PUBLICATION), issue, True,
            pending_publications=frozenset({old.path}),
        )
        evaluate_promotion(target("integration"), (old, cancel, PUBLICATION))
        with self.assertRaises(governance.GovernanceError):
            evaluate_promotion(target("integration"), (cancel, PUBLICATION))

    def test_publication_is_prepared_through_a_community_contribution(self):
        governance.evaluate_manifest(target(), (CONTRIBUTION, PUBLICATION), issue)
        with self.assertRaises(governance.GovernanceError):
            governance.evaluate_manifest(target(), (PUBLICATION,), issue)

    def test_rejects_missing_or_ambiguous_publication(self):
        another = replace(PUBLICATION, path=governance.ROOT + "other.json")
        for diff in ((), (PUBLICATION, another)):
            with self.subTest(diff=diff), self.assertRaises(governance.GovernanceError):
                governance.evaluate_manifest(target("integration"), diff, issue, True)

    def test_rejects_updates_deletions_and_duplicate_json_fields(self):
        malformed = replace(CONTRIBUTION, contents=b'{"version":1,"version":1}')
        for item in (replace(PUBLICATION, status="M"), replace(PUBLICATION, status="D"), malformed):
            with self.subTest(item=item), self.assertRaises(governance.GovernanceError):
                governance.read_record(item)

    def test_rejects_noncanonical_values(self):
        for numbers in ([True], [0], [45, 45.0], ["45"], [1 << 31], [45.1]):
            with self.subTest(numbers=numbers), self.assertRaises(governance.GovernanceError):
                governance.read_record(change("bad", version=1, kind="contribution", issues=numbers))
        item = change("integral", version=1.0, kind="contribution", issues=[45.0])
        self.assertEqual(governance.read_record(item).numbers, (45,))

    def test_rejects_pr_as_issue_missing_issue_and_wrong_title(self):
        for number in (95, 999, 45):
            with self.subTest(number=number), self.assertRaises(governance.GovernanceError):
                item = change("pub", version=1, kind="publication", publication=number)
                evaluate_promotion(target("integration"), (item,), publication=item)

    def test_requires_correct_origin_and_active_guardian(self):
        destination = target("integration")
        for candidate, active in ((destination, False), (replace(destination, source_branch="other"), True)):
            with self.subTest(candidate=candidate), self.assertRaises(governance.GovernanceError):
                governance.evaluate_manifest(candidate, (PUBLICATION,), issue, active)

    def test_continuity_compares_protected_merge_sha_and_publication_bytes(self):
        destination = target("main")
        previous = governance.PreviousPromotion(
            governance.REPOSITORY, "community", "integration", destination.head_sha,
            PUBLICATION.path, hashlib.sha256(PUBLICATION.contents).hexdigest(),
        )
        evaluate_promotion(destination, (PUBLICATION,), previous)
        for bad in (None, replace(previous, merge_sha="d" * 40), replace(previous, publication_digest="e" * 64)):
            with self.subTest(previous=bad), self.assertRaises(governance.GovernanceError):
                evaluate_promotion(destination, (PUBLICATION,), bad)


OPENSSL = os.environ.get("VEREDAS_TEST_OPENSSL") or shutil.which("openssl")


@unittest.skipUnless(OPENSSL, "OpenSSL necessário para a integração de assinatura efêmera")
class SignatureIntegrationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.command("genpkey", "-algorithm", "ED25519", "-out", "ephemeral.pem")
        self.command("pkey", "-in", "ephemeral.pem", "-pubout", "-out", "public.pem")
        self.now = datetime(2026, 12, 13, tzinfo=timezone.utc)
        self.target = target("integration")
        self.digest = evaluate_promotion(self.target, (PUBLICATION,))
        self.evidence = governance.Evidence(self.target, self.digest, "v1", "fixture", self.now, "success")

    def command(self, *args, check=True):
        return subprocess.run([OPENSSL, *args], cwd=self.directory, capture_output=True, check=check)

    def sign(self, evidence):
        (self.directory / "payload").write_bytes(evidence.payload())
        self.command("pkeyutl", "-sign", "-rawin", "-inkey", "ephemeral.pem", "-in", "payload", "-out", "sig")
        return (self.directory / "sig").read_bytes()

    def verify(self, key_id, payload, signature):
        if key_id != "fixture":
            return False
        (self.directory / "verified-payload").write_bytes(payload)
        (self.directory / "verified-sig").write_bytes(signature)
        return self.command(
            "pkeyutl", "-verify", "-rawin", "-pubin", "-inkey", "public.pem",
            "-in", "verified-payload", "-sigfile", "verified-sig", check=False,
        ).returncode == 0

    def accepts(self, evidence, signature, candidate=None, digest=None, now=None):
        return governance.accepts_evidence(
            evidence, signature, candidate or self.target, digest or self.digest, "v1",
            now or self.now, timedelta(minutes=5), self.verify,
        )

    def test_accepts_a_verified_signature_for_the_current_candidate(self):
        self.assertTrue(self.accepts(self.evidence, self.sign(self.evidence)))

    def test_a_valid_prior_signature_does_not_authorize_another_candidate(self):
        signature = self.sign(self.evidence)
        for field, value in {
            "pr": 2, "repository": "example/fork", "branch": "main",
            "head_sha": "d" * 40, "base_sha": "e" * 40, "revision": "f" * 64,
        }.items():
            with self.subTest(field=field):
                self.assertFalse(self.accepts(self.evidence, signature, replace(self.target, **{field: value})))
        self.assertFalse(self.accepts(self.evidence, signature, digest="0" * 64))

    def test_rejects_fresh_but_tampered_unknown_key_and_expired_evidence(self):
        signature = self.sign(self.evidence)
        self.assertFalse(self.accepts(self.evidence, signature[:-1]))
        unknown = replace(self.evidence, key_id="old")
        self.assertFalse(self.accepts(unknown, self.sign(unknown)))
        self.assertFalse(self.accepts(self.evidence, signature, now=self.now + timedelta(minutes=6)))
