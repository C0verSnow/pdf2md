# 本文档为4象限的任务清单，全文书写大白话

## 想做：

## 做完：

- [1796298224] 克隆 C0verSnow/pdf2md 到本地并切出 feat/ocr-pdf2md 分支，核对 microsoft/markitdown、RapidAI/RapidOCR、pymupdf/PyMuPDF 开源信息。
- [1796298274] 更新 requirements.txt、scripts/convert.py（支持扫描版 RapidOCR 兜底）、tests/test_convert.py、.github/workflows/pdf2md.yml 与 README.md，并将两个目标 PDF 放入 input/。
- [1796298742] PR #2 通过远端 pytest 测试并合入 main，触发 GitHub Actions Run 47099175557 完成两个 PDF 的 OCR 转换并提交到 output/，同时关闭 issue #1。
- [1796298742] 拉取 main 最新结果，把两个 .md 文件同步复制到 /Users/troy/Desktop/2/1/homework/水利工程造价定额（2025版）/。

## 没做：

## 在做：
