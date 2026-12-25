import importlib.util
import pathlib
import sys
import unittest

SCRIPT = pathlib.Path(__file__).parents[1] / "scripts" / "validar_documentacao.py"
SPEC = importlib.util.spec_from_file_location("validar_documentacao", SCRIPT)
documentation = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
sys.modules[SPEC.name] = documentation
SPEC.loader.exec_module(documentation)


class DocumentationValidationTests(unittest.TestCase):
    def valid_text(self):
        return (
            f"{documentation.POLICY_ISSUE}\n"
            f"`{documentation.POLICY_PATH}`\n"
        )

    def test_accepts_stable_issue_and_canonical_path(self):
        self.assertEqual(
            documentation.validate_policy_text("documento.md", self.valid_text()),
            [],
        )

    def test_rejects_missing_stable_issue(self):
        text = self.valid_text().replace(documentation.POLICY_ISSUE, "")
        errors = documentation.validate_policy_text("documento.md", text)
        self.assertTrue(any("referência estável" in error for error in errors))

    def test_rejects_missing_canonical_path(self):
        text = self.valid_text().replace(documentation.POLICY_PATH, "")
        errors = documentation.validate_policy_text("documento.md", text)
        self.assertTrue(any("caminho canônico" in error for error in errors))

    def test_rejects_temporary_branch_link(self):
        text = (
            self.valid_text()
            + " https://github.com/sertaodigitalorg/VEREDAS/blob/"
            "chore/issue-83-governanca-dod-gate-local/docs/definition-of-done-gate-local.md"
        )
        errors = documentation.validate_policy_text("documento.md", text)
        self.assertTrue(any("link temporário" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
