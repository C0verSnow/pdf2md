"""Convert PDF files in input/ to Markdown files in output/.

Text-layer PDFs use microsoft/markitdown (https://github.com/microsoft/markitdown).
Scanned PDFs or mixed PDFs fall back page-by-page to pymupdf/PyMuPDF
(https://github.com/pymupdf/PyMuPDF) and RapidAI/RapidOCR
(https://github.com/RapidAI/RapidOCR).
"""

from __future__ import annotations

from pathlib import Path
import sys

from markitdown import MarkItDown
import numpy as np
import pymupdf
from rapidocr_onnxruntime import RapidOCR

_OCR_ENGINE: RapidOCR | None = None


def get_ocr_engine() -> RapidOCR:
    """Lazily initialize a shared RapidOCR instance."""
    global _OCR_ENGINE
    if _OCR_ENGINE is None:
        _OCR_ENGINE = RapidOCR()
    return _OCR_ENGINE


def format_ocr_lines(ocr_result: list | None, y_tol: float = 12.0) -> str:
    """Group RapidOCR boxes into reading-order lines, preserving column alignment."""
    if not ocr_result:
        return ""

    items: list[tuple[float, float, str]] = []
    for box, text, _score in ocr_result:
        cleaned = str(text).strip()
        if not cleaned:
            continue
        ys = [pt[1] for pt in box]
        xs = [pt[0] for pt in box]
        items.append((sum(ys) / len(ys), min(xs), cleaned))

    if not items:
        return ""

    items.sort(key=lambda item: (item[0], item[1]))
    rows: list[list[tuple[float, float, str]]] = []
    for item in items:
        if not rows or abs(item[0] - rows[-1][0][0]) > y_tol:
            rows.append([item])
        else:
            rows[-1].append(item)

    lines: list[str] = []
    for row in rows:
        row.sort(key=lambda item: item[1])
        lines.append(" | ".join(item[2] for item in row) if len(row) > 1 else row[0][2])
    return "\n".join(lines)


def convert_pdf(
    pdf_path: Path,
    converter: MarkItDown | None = None,
    dpi: int = 150,
    text_threshold: int = 20,
) -> str:
    """Convert a PDF to Markdown, using RapidOCR for pages without a text layer."""
    with pymupdf.open(pdf_path) as doc:
        total_pages = len(doc)
        if total_pages == 0:
            return ""

        native_pages = [page.get_text("text").strip() for page in doc]
        if all(len(text) >= text_threshold for text in native_pages):
            md_converter = converter or MarkItDown()
            return md_converter.convert(str(pdf_path)).text_content

        scale = dpi / 72.0
        matrix = pymupdf.Matrix(scale, scale)
        chunks: list[str] = [f"# {pdf_path.stem}\n"]

        for idx, native_text in enumerate(native_pages):
            if len(native_text) >= text_threshold:
                page_md = native_text
            else:
                pix = doc[idx].get_pixmap(matrix=matrix, alpha=False)
                img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
                    pix.height, pix.width, pix.n
                )
                ocr_res, _ = get_ocr_engine()(img)
                page_md = format_ocr_lines(ocr_res)

            chunks.append(f"\n<!-- Page {idx + 1} / {total_pages} -->\n\n{page_md}\n")

        return "\n".join(chunks)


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
            content = convert_pdf(pdf_path, converter=converter)
            md_path.write_text(content, encoding="utf-8")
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
