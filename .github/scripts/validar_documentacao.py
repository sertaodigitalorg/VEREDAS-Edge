#!/usr/bin/env python3
"""Valida localmente a integridade documental do DoD do VEREDAS-Edge."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
POLICY_ISSUE = "https://github.com/sertaodigitalorg/VEREDAS/issues/83"
POLICY_PATH = "sertaodigitalorg/VEREDAS:docs/definition-of-done-gate-local.md"
POLICY_FILES = (
    "AGENTS.md",
    "CONTRIBUTING.md",
    ".github/copilot-instructions.md",
    ".github/ISSUE_TEMPLATE/entrega.md",
    ".github/pull_request_template.md",
    "docs/governanca-contribuicoes.md",
)
TEMPORARY_POLICY_LINK = re.compile(
    r"github\.com/sertaodigitalorg/VEREDAS/blob/chore/issue-83-governanca-dod-gate-local/"
)


def validate_policy_text(name: str, text: str) -> list[str]:
    errors: list[str] = []
    if POLICY_ISSUE not in text:
        errors.append(f"{name}: falta a referência estável {POLICY_ISSUE}")
    if POLICY_PATH not in text:
        errors.append(f"{name}: falta o caminho canônico {POLICY_PATH}")
    if TEMPORARY_POLICY_LINK.search(text):
        errors.append(f"{name}: contém link temporário da branch de trabalho")
    return errors


def validate_repository(root: pathlib.Path = ROOT) -> list[str]:
    errors: list[str] = []
    documents: dict[str, str] = {}
    for relative in POLICY_FILES:
        path = root / relative
        if not path.is_file():
            errors.append(f"{relative}: arquivo obrigatório ausente")
            continue
        documents[relative] = path.read_text(encoding="utf-8")
        errors.extend(validate_policy_text(relative, documents[relative]))

    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        relative = path.relative_to(root).as_posix()
        if TEMPORARY_POLICY_LINK.search(path.read_text(encoding="utf-8")):
            errors.append(f"{relative}: contém link temporário da branch de trabalho")

    pr_template = documents.get(".github/pull_request_template.md", "")
    if "Testes unitários locais de software PASS" not in pr_template:
        errors.append(".github/pull_request_template.md: falta o gate de testes unitários")
    if "Testes funcionais locais de software PASS" not in pr_template:
        errors.append(".github/pull_request_template.md: falta o gate de testes funcionais")
    issue_template = documents.get(".github/ISSUE_TEMPLATE/entrega.md", "")
    if "PENDING_SYNC" not in issue_template:
        errors.append(".github/ISSUE_TEMPLATE/entrega.md: falta o tratamento de PENDING_SYNC")
    return errors


def main() -> int:
    errors = validate_repository()
    if errors:
        print("Validação documental: FAIL", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("Validação documental: PASS")
    print(f"Arquivos de política verificados: {len(POLICY_FILES)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
