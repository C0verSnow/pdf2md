"""Convert PDF files in input/ to Markdown files in output/.

Powered by microsoft/markitdown (https://github.com/microsoft/markitdown).
"""

from pathlib import Path
import sys

from markitdown import MarkItDown


def convert_all(input_dir: Path, output_dir: Path) -> int:
    """Convert all PDFs under input_dir into mirrored Markdown paths under output_dir."""
    if not input_dir.is_dir():
        print(f"Input directory not found: {input_dir}", file=sys.stderr)
        return 1

    pdfs = sorted(
        p for p in input_dir.rglob("*") if p.is_file() and p.suffix.lower() == ".pdf"
    )
    if not pdfs:
        print("No PDF files found in input/. Nothing to convert.")
        return 0

    converter = MarkItDown()
    output_dir.mkdir(parents=True, exist_ok=True)

    failed: list[tuple[Path, Exception]] = []
    for pdf_path in pdfs:
        rel_md = pdf_path.relative_to(input_dir).with_suffix(".md")
        md_path = output_dir / rel_md
        md_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            result = converter.convert(str(pdf_path))
            md_path.write_text(result.text_content, encoding="utf-8")
            print(f"Converted: {pdf_path} -> {md_path}")
        except Exception as exc:  # noqa: BLE001 - report per-file failure before exiting
            failed.append((pdf_path, exc))
            print(f"Failed: {pdf_path} ({exc})", file=sys.stderr)

    if failed:
        print(f"{len(failed)} file(s) failed to convert.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    sys.exit(convert_all(root / "input", root / "output"))
