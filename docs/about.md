---
title: 关于本书
hide:
  - toc
---

# 关于本书

<div class="chap-en">About This Book</div>

《计算机程序的构造和解释》（Structure and Interpretation of Computer Programs，SICP）第二版的中文译注。本站把逐章翻译的 Markdown 组织成一本可在浏览器里连续阅读的电子书：统一的排版、可检索的全文、按章编排的目录，以及随页面出现的插图。

## 体例

- 译文尽量忠实于原文，专业术语首次出现时以「中文（English）」标注，其后统一使用中文；Scheme 标识符、变量名、系统名保留原文。
- **原书全部习题（Exercise）均完整保留并翻译**，题号沿用原书。
- 五章按章平铺、不分卷。图、表编号沿用原书；示意图与截图以图片呈现，代码清单以可复制的代码块呈现；公式由 MathJax 渲染。
- 全书术语集中收录在附录的[术语表](glossary.md)，按英文条目排序。

## 技术实现

- 源文件：根目录下的 <code>cN.md</code> 与 <code>images/</code> 插图目录。
- 构建：<code>scripts/build_site.py</code> 生成章节页、目录、术语表与导航，MkDocs + Material 渲染。
- 部署：GitHub Actions 构建并发布到 GitHub Pages（见 <code>.github/workflows/deploy.yml</code>）。

本书译文仅供学习交流，不得用于商业用途。
