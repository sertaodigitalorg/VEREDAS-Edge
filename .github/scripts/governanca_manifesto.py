"""Modelo do gate. O adaptador do GitHub e o serviço de assinatura são externos."""

from dataclasses import asdict, dataclass
from datetime import datetime, timedelta
from decimal import Decimal
import hashlib
import json
import re
from typing import Callable

ROOT = ".github/governance/records/"
REPOSITORY = "sertaodigitalorg/VEREDAS-Edge"
SOURCE_BRANCH = {"integration": "community", "main": "integration"}


class GovernanceError(ValueError):
    """A candidata deve ser bloqueada."""


@dataclass(frozen=True)
class Change:
    path: str
    status: str
    contents: bytes


@dataclass(frozen=True)
class Target:
    repository: str
    pr: int
    branch: str
    base_sha: str
    head_sha: str
    source_repository: str
    source_branch: str
    revision: str


@dataclass(frozen=True)
class PreviousPromotion:
    repository: str
    source: str
    destination: str
    merge_sha: str
    publication_path: str
    publication_digest: str


@dataclass(frozen=True)
class Record:
    path: str
    kind: str
    numbers: tuple[int, ...]
    digest: str
    cancels: str | None = None


@dataclass(frozen=True)
class ApprovedBatch:
    target: Target
    merge_tree_sha: str
    publication_path: str
    publication_digest: str


@dataclass(frozen=True)
class Issue:
    title: str
    is_pull_request: bool


@dataclass(frozen=True)
class Evidence:
    target: Target
    manifest_digest: str
    policy_version: str
    key_id: str
    checked_at: datetime
    decision: str

    def payload(self) -> bytes:
        fields = asdict(self)
        fields["type"] = "veredas-edge-governance-evidence-v1"
        fields["checked_at"] = self.checked_at.isoformat()
        return json.dumps(fields, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def _unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise GovernanceError(f"Campo JSON duplicado: {key}")
        fields[key] = value
    return fields


def _integer(value, maximum):
    if type(value) is int and 1 <= value <= maximum:
        return value
    if isinstance(value, Decimal) and 1 <= value <= maximum and value == value.to_integral_value():
        return int(value)
    raise GovernanceError("Inteiro fora do intervalo permitido.")


def read_record(change: Change) -> Record:
    if not change.path.startswith(ROOT) or not re.fullmatch(
        r"[a-z0-9][a-z0-9-]{0,62}\.json", change.path.removeprefix(ROOT)
    ):
        raise GovernanceError("Caminho de manifesto inválido.")
    if change.status != "A" or len(change.contents) > 4096:
        raise GovernanceError("Registros são imutáveis e limitados a 4 KiB.")
    try:
        document = json.loads(
            change.contents.decode("utf-8"), object_pairs_hook=_unique_fields, parse_float=Decimal,
        )
    except (UnicodeError, RecursionError, ValueError) as error:
        raise GovernanceError("JSON de manifesto inválido.") from error
    if not isinstance(document, dict):
        raise GovernanceError("Versão de manifesto inválida.")
    _integer(document.get("version"), 1)
    kind = document.get("kind")
    digest = hashlib.sha256(change.contents).hexdigest()
    if kind == "contribution" and set(document) == {"version", "kind", "issues"}:
        numbers = document["issues"]
    elif kind == "publication" and set(document) == {"version", "kind", "publication"}:
        numbers = [document["publication"]]
    elif kind == "publication-cancellation" and set(document) == {"version", "kind", "cancels"}:
        cancelled = document["cancels"]
        if not isinstance(cancelled, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}\.json", cancelled):
            raise GovernanceError("Nome da publicação cancelada inválido.")
        return Record(change.path, kind, (), digest, ROOT + cancelled)
    else:
        raise GovernanceError("Tipo ou campos do manifesto inválidos.")
    if not isinstance(numbers, list) or not 1 <= len(numbers) <= 32:
        raise GovernanceError("Quantidade de referências inválida.")
    numbers = tuple(_integer(number, 2_147_483_647) for number in numbers)
    if len(set(numbers)) != len(numbers):
        raise GovernanceError("Referências duplicadas.")
    return Record(change.path, kind, numbers, digest)


def evaluate_manifest(
    target: Target,
    changes: tuple[Change, ...],
    lookup_issue: Callable[[int], Issue],
    guardian_active: bool = False,
    previous: PreviousPromotion | None = None,
    *,
    merge_tree_sha: str | None = None,
    approved_batch: ApprovedBatch | None = None,
    pending_publications: frozenset[str] = frozenset(),
) -> str:
    """Avalia um diff de árvores fixadas. O adaptador deve fornecer o diff completo."""
    if (
        target.repository != REPOSITORY
        or type(target.pr) is not int or target.pr <= 0
        or target.branch not in {"community", "integration", "main"}
        or not re.fullmatch(r"[a-f0-9]{40}", target.base_sha)
        or not re.fullmatch(r"[a-f0-9]{40}", target.head_sha)
        or not re.fullmatch(r"[a-f0-9]{64}", target.revision)
    ):
        raise GovernanceError("Identidade da candidata inválida.")
    records = [read_record(change) for change in changes if change.path.startswith(ROOT)]
    if len({record.path for record in records}) != len(records):
        raise GovernanceError("Diff com registros duplicados.")
    publications = [record for record in records if record.kind == "publication"]
    contributions = [record for record in records if record.kind == "contribution"]
    cancellations = [record.cancels for record in records if record.cancels is not None]
    if len(cancellations) != len(set(cancellations)):
        raise GovernanceError("Cancelamento duplicado.")
    publication_paths = {record.path for record in publications}
    if target.branch == "community":
        if len(contributions) != 1 or len(publications) > 1:
            raise GovernanceError("A contribuição exige um registro próprio e até uma publicação.")
        if cancellations and (guardian_active is not True or not set(cancellations) <= pending_publications):
            raise GovernanceError("Cancelamento exige Guardião e publicação ainda pendente em community.")
    else:
        if (
            target.source_repository != REPOSITORY
            or target.source_branch != SOURCE_BRANCH[target.branch]
            or guardian_active is not True
        ):
            raise GovernanceError("Origem ou autoria da promoção inválida.")
        if not set(cancellations) <= publication_paths:
            raise GovernanceError("O lote contém cancelamento sem a publicação correspondente.")
        publications = [record for record in publications if record.path not in cancellations]
        if len(publications) != 1:
            raise GovernanceError("O lote cumulativo exige uma única publicação nova.")
        publication = publications[0]
        if not merge_tree_sha or not re.fullmatch(r"[a-f0-9]{40}", merge_tree_sha):
            raise GovernanceError("Árvore de merge cumulativa não identificada.")
        expected = ApprovedBatch(target, merge_tree_sha, publication.path, publication.digest)
        if approved_batch != expected:
            raise GovernanceError("Árvore cumulativa sem aceite para a candidata atual.")
    if target.branch == "main":
        publication = publications[0]
        if previous != PreviousPromotion(
            REPOSITORY, "community", "integration", target.head_sha,
            publication.path, publication.digest,
        ):
            raise GovernanceError("Continuidade da publicação não comprovada.")
    for record in records:
        if record.path in cancellations:
            continue
        for number in record.numbers:
            issue = lookup_issue(number)
            if issue.is_pull_request or (
                record.kind == "publication" and not issue.title.startswith("Publicação:")
            ):
                raise GovernanceError(f"Referência central inelegível: #{number}")
    manifest = sorted((record.path, record.digest) for record in records)
    return hashlib.sha256(json.dumps(manifest, separators=(",", ":")).encode()).hexdigest()


def accepts_evidence(
    evidence: Evidence,
    signature: bytes,
    target: Target,
    manifest_digest: str,
    policy_version: str,
    now: datetime,
    max_age: timedelta,
    verify_signature: Callable[[str, bytes, bytes], bool],
) -> bool:
    """O chamador deve obter a candidata vigente e a chave fora da evidência."""
    if now.utcoffset() is None or evidence.checked_at.utcoffset() is None:
        return False
    age = now - evidence.checked_at
    return (
        evidence.target == target
        and evidence.manifest_digest == manifest_digest
        and evidence.policy_version == policy_version
        and evidence.decision == "success"
        and max_age > timedelta(0)
        and timedelta(0) <= age <= max_age
        and bool(signature)
        and verify_signature(evidence.key_id, evidence.payload(), signature) is True
    )
