# pdf2md

通过 GitHub Actions 自动将 `input/` 目录下的 PDF 文件转换为 Markdown 并输出到 `output/` 目录（原 PDF 保留在 `input/`）。

## 使用方式

1. 将 `.pdf` 文件上传或推送到 `input/` 目录（支持子目录，如 `input/docs/a.pdf`）。
2. GitHub Actions（[.github/workflows/pdf2md.yml](.github/workflows/pdf2md.yml)）会自动运行，或在 **Actions** 页面手动点击 **Run workflow** 触发。
3. 转换后的 `.md` 文件会自动提交到 `output/` 目录（对应路径如 `output/docs/a.md`），同时也会作为 Workflow Artifact 上传。

## 说明与致谢

- 转换引擎基于 [microsoft/markitdown](https://github.com/microsoft/markitdown)（`markitdown[pdf]`）。
- 适用于包含可选中文本层的 PDF；纯扫描图片型 PDF 需另行配合 OCR 工具处理。
