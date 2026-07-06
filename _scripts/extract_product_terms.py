"""Convert Microsoft Product Terms .docx files to markdown for grep + git diff.

Reads every .docx in ms-product-terms/, writes a parallel .md file to
ms-product-terms-text/ using mammoth's docx -> markdown converter.

Output is deterministic: re-running on the same input produces the same bytes,
so future Product Terms updates show up cleanly in git diff.

Run: python _scripts/extract_product_terms.py
"""

import sys
from pathlib import Path

import mammoth

SRC = Path("ms-product-terms")
DST = Path("ms-product-terms-text")


def convert(docx_path: Path) -> tuple[str, list[str]]:
    with docx_path.open("rb") as f:
        result = mammoth.convert_to_markdown(f)
    return result.value, [m.message for m in result.messages]


def main() -> int:
    if not SRC.is_dir():
        print(f"missing source dir: {SRC}", file=sys.stderr)
        return 1
    DST.mkdir(exist_ok=True)

    docx_files = sorted(SRC.glob("*.docx"))
    if not docx_files:
        print(f"no .docx files in {SRC}", file=sys.stderr)
        return 1

    for docx in docx_files:
        md_name = docx.stem + ".md"
        md_path = DST / md_name
        text, warnings = convert(docx)
        md_path.write_text(text, encoding="utf-8", newline="\n")
        size_kb = md_path.stat().st_size // 1024
        warn_count = len(warnings)
        print(f"  {docx.name} -> {md_path.name} ({size_kb} KB, {warn_count} warnings)")

    print(f"\nwrote {len(docx_files)} files to {DST}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
