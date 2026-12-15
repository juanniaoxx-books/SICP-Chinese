# 计算机程序的构造和解释

**Structure and Interpretation of Computer Programs, Second Edition**

中文译注 · Harold Abelson、Gerald Jay Sussman、Julie Sussman · MIT Press, 1996 · 第二版

> 从「构造过程抽象」到「构造数据抽象」、模块化与状态、元语言抽象、寄存器机器——一本讲怎样用程序构造系统、以及语言本身怎样被构造出来的经典教材。

## 收录范围

- **保留**：第 1–5 章正文、小节标题、图题、脚注与代码清单，以及 **原书全部习题（Exercise 1.1–5.52，共 356 题）**。
- 章节按第 1–5 章平铺，**不分卷**。
- 原文的 Foreword、两版 Preface、Acknowledgments、References、List of Exercises / Figures、Index 等前后辅文未收录。
- 判断题、习题在正文中的交叉引用按原文保留。

## 翻译与排版约定

- Scheme 代码用 `scheme` 代码块（SICP 的代码以缩进对齐，本译本保留）；shell 输出用 `text`。
- 图号沿用原书；示意图用按原书裁切的 PNG，代码清单图改写为代码块并保留图题。
- 公式用 MathJax 渲染，行内 `$...$`，独立公式 `$$...$$`。
- 原书习题一律译出，题号沿用原书，以 `**习题 1.1**` 起始，不删题。
- 区分“过程”（procedure，静态描述）与“计算过程”（process，执行时的演化）；第 3.4 节并发语境沿用“进程”。
- 术语表在附录 `glossary`；首次出现的术语给出 `中文（English）`。

## 进度

| 章节 | 状态 |
| --- | --- |
| 第 1 章 构造过程抽象 | 已完成（习题 1.1–1.46） |
| 第 2 章 构造数据抽象 | 已完成（习题 2.1–2.97） |
| 第 3 章 模块化、对象和状态 | 已完成（习题 3.1–3.82） |
| 第 4 章 元语言抽象 | 已完成（习题 4.1–4.79） |
| 第 5 章 寄存器机器里的计算 | 已完成（习题 5.1–5.52） |

全书约 23.5 万汉字、5 章 22 节、83 幅插图、5 张表格。

## 本地预览

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build_site.py
.venv/bin/mkdocs build --strict
python scripts/check_links.py
```

## 目录结构

```text
book.yml          章与册的注册表（五章平铺，不分卷）
c1.md … c5.md      章节源文件
images/chNN/      按原书图号裁好的插图
data/glossary.tsv  术语表
scripts/          抽取、裁图、切分、构建、链接检查
docs/             MkDocs 源（首页、关于、assets）
```
