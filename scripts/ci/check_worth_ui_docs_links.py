from __future__ import annotations

import re
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
MANIFEST = ROOT / "contracts/milestone-3.16-docs.json"
EXPECTED_CONTINUING_DOCUMENTS = [
    "docs/application-lifecycle.md",
    "docs/authored-composition.md",
    "docs/hot-rebind.md",
    "docs/interaction-and-intents.md",
    "docs/runtime-services.md",
    "docs/runtime-subsystems.md",
    "docs/text-platform.md",
    "docs/native-host-platform.md",
    "docs/inspection.md",
    "docs/visual-inspection.md",
    "docs/appearance-and-themes.md",
    "AI_README.md",
    "plans/worth_ui_roadmap.md",
    "plans/milestone-3.16.md",
]
EXPECTED_PLANNED_DOCUMENTS: list[str] = []


def validate(root: Path, manifest: Path | None = None) -> None:
    if manifest is None:
        documents = sorted((root / "plans").glob("**/*.md"))
        documents += sorted((root).glob("**/*.md"))
    else:
        contract = json.loads(manifest.read_text(encoding="utf-8"))
        if set(contract) != {"continuing_documents", "planned_documents"}:
            raise ValueError("documentation manifest keys must remain exact")
        if contract["continuing_documents"] != EXPECTED_CONTINUING_DOCUMENTS:
            raise ValueError("continuing Worth UI document set must remain exact")
        if contract["planned_documents"] != EXPECTED_PLANNED_DOCUMENTS:
            raise ValueError("planned Worth UI document set must remain exact")
        documents = [root / path for path in contract["continuing_documents"]]
    if not documents:
        raise ValueError("no continuing Worth UI documentation discovered")
    for document in documents:
        for target in LINK.findall(document.read_text(encoding="utf-8")):
            target = target.split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (document.parent / target).resolve()
            if not resolved.exists():
                raise ValueError(f"{document.relative_to(root)}: broken local link {target}")


def main() -> int:
    try:
        validate(ROOT, MANIFEST)
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        print(f"Worth UI documentation/link gate failed: {error}", file=sys.stderr)
        return 1
    print("Worth UI documentation/link gate passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
