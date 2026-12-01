from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "README.md",
    ".github/copilot-instructions.md",
    ".github/instructions/backend.instructions.md",
    ".github/instructions/frontend.instructions.md",
    ".github/agents/feature-engineer.agent.md",
    ".github/agents/quality-engineer.agent.md",
    ".github/agents/security-reviewer.agent.md",
    ".github/agents/release-engineer.agent.md",
    ".github/skills/feature-delivery/SKILL.md",
    ".github/skills/testing-strategy/SKILL.md",
    ".github/skills/secure-change/SKILL.md",
    ".github/skills/release-readiness/SKILL.md",
    ".github/prompts/feature-workflow.prompt.md",
    ".github/prompts/bug-fix-workflow.prompt.md",
    ".github/prompts/review-workflow.prompt.md",
    ".github/workflows/validate-framework.yml",
    "standards/coding-standards.md",
    "standards/testing-guidelines.md",
    "standards/security-guardrails.md",
    "standards/ci-cd.md",
    "process/sdlc-lifecycle.md",
    "process/work-item-controls.md",
    "templates/application-ci.yml",
)
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def validate_required_files() -> list[str]:
    return [
        f"Missing required file: {relative_path}"
        for relative_path in REQUIRED_FILES
        if not (ROOT / relative_path).is_file()
    ]


def validate_internal_links() -> list[str]:
    errors = []
    for markdown_file in ROOT.rglob("*.md"):
        if ".git" in markdown_file.parts:
            continue
        content = markdown_file.read_text(encoding="utf-8")
        for match in LINK_PATTERN.finditer(content):
            target = match.group(1).strip().split()[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            path = Path(unquote(parsed.path.replace("/", "\\")))
            resolved = (markdown_file.parent / path).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(
                    f"Broken internal link in {markdown_file.relative_to(ROOT)}: {target}"
                )
    return errors


def main() -> int:
    errors = validate_required_files() + validate_internal_links()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Framework validation passed ({len(REQUIRED_FILES)} required files checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
