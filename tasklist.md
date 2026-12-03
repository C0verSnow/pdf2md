# 本文档为4象限的任务清单，全文书写大白话

## 想做：

- [1796298274] 在 PR 跑通 CI 测试后合并到 main，触发 GitHub Actions 转换两个 PDF，将输出同步回本地目标目录并关闭 issue #1。

## 做完：

- [1796298224] 克隆 C0verSnow/pdf2md 到本地并切出 feat/ocr-pdf2md 分支，核对 microsoft/markitdown、RapidAI/RapidOCR、pymupdf/PyMuPDF 开源信息。
- [1796298274] 更新 requirements.txt、scripts/convert.py（支持扫描版 RapidOCR 兜底）、tests/test_convert.py、.github/workflows/pdf2md.yml 与 README.md，并将两个目标 PDF 放入 input/。

## 没做：

## 在做：

- [1796298274] 提交 feat/ocr-pdf2md 分支并创建 PR，等待远端 CI 测试通过。
