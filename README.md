# pdf2md

通过 GitHub Actions 自动将 `input/` 目录下的 PDF 文件转换为 Markdown 并输出到 `output/` 目录（原 PDF 保留在 `input/`）。

## 使用方式

1. 将 `.pdf` 文件上传或推送到 `input/` 目录（支持子目录，如 `input/docs/a.pdf`）。
2. GitHub Actions（[.github/workflows/pdf2md.yml](.github/workflows/pdf2md.yml)）会先运行 `pytest` 测试，再自动执行转换；也可在 **Actions** 页面手动点击 **Run workflow** 触发。
3. 转换后的 `.md` 文件会自动提交到 `output/` 目录（对应路径如 `output/docs/a.md`），同时也会作为 Workflow Artifact 上传。

## 说明与致谢

- 文本型 PDF 转换基于 [microsoft/markitdown](https://github.com/microsoft/markitdown)（`markitdown[pdf]`，MIT）。
- 扫描型或混合型 PDF 逐页自动回退到 [pymupdf/PyMuPDF](https://github.com/pymupdf/PyMuPDF)（AGPL-3.0）渲染并调用 [RapidAI/RapidOCR](https://github.com/RapidAI/RapidOCR)（`rapidocr-onnxruntime`，Apache-2.0）进行 OCR 识别。
- 单元测试位于 [tests/test_convert.py](tests/test_convert.py)。
