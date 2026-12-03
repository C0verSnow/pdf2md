"""Tests for scripts/convert.py."""

from pathlib import Path
import sys

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import convert  # noqa: E402


def _make_text_pdf(path: Path, text: str) -> None:
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((72, 72), text, fontsize=14)
    doc.save(path)
    doc.close()


def _make_scanned_pdf(path: Path, text: str) -> None:
    src = pymupdf.open()
    src_page = src.new_page()
    src_page.insert_text((72, 120), text, fontsize=28)
    pix = src_page.get_pixmap(dpi=150, alpha=False)
    src.close()

    dst = pymupdf.open()
    dst_page = dst.new_page(width=pix.width, height=pix.height)
    dst_page.insert_image(dst_page.rect, pixmap=pix)
    dst.save(path)
    dst.close()


def test_format_ocr_lines_groups_rows_and_columns() -> None:
    sample = [
        ([[100, 10], [150, 10], [150, 20], [100, 20]], "Col2", 0.99),
        ([[10, 12], [60, 12], [60, 22], [10, 22]], "Col1", 0.99),
        ([[10, 50], [80, 50], [80, 60], [10, 60]], "SecondRow", 0.99),
    ]
    assert convert.format_ocr_lines(sample) == "Col1 | Col2\nSecondRow"
    assert convert.format_ocr_lines([]) == ""


def test_convert_all_handles_missing_and_empty_dirs(tmp_path: Path) -> None:
    assert convert.convert_all(tmp_path / "missing", tmp_path / "out") == 1

    empty_in = tmp_path / "empty"
    empty_in.mkdir()
    assert convert.convert_all(empty_in, tmp_path / "out") == 0


def test_convert_all_text_and_scanned_pdfs(tmp_path: Path) -> None:
    in_dir = tmp_path / "input"
    out_dir = tmp_path / "output"
    nested = in_dir / "sub"
    nested.mkdir(parents=True)

    text_pdf = nested / "text_doc.pdf"
    scanned_pdf = in_dir / "scanned_doc.pdf"
    _make_text_pdf(text_pdf, "Hello PDF2MD text layer verification content.")
    _make_scanned_pdf(scanned_pdf, "HELLO OCR")

    assert convert.convert_all(in_dir, out_dir) == 0

    text_md = (out_dir / "sub" / "text_doc.md").read_text(encoding="utf-8")
    assert "Hello PDF2MD text layer verification content." in text_md

    scanned_md = (out_dir / "scanned_doc.md").read_text(encoding="utf-8")
    assert "<!-- Page 1 / 1 -->" in scanned_md
    assert "HELLO" in scanned_md.upper()
