# General Space · 广义空间

## 笔记分区

- [原始笔记](raw/) 按讨论主题保存定义、推导、反例与待核问题，便于追加和修订。每篇保留同名 TeX 源文件与 PDF。
- [阅读笔记](reading/) 将原始笔记按阅读顺序整合，统一记号，核对假设和证明，精修后收录。阅读稿注明所依据的原始笔记。

## 原始笔记索引

| 编号 | 主题 | 文件 |
| --- | --- | --- |
| 01 | 广义 R-空间：从点函子到朴素射影化 | [PDF](raw/01-foundations/general-spaces.pdf) · [TeX](raw/01-foundations/general-spaces.tex) |

第 1–3 节讨论广义点、仿射化与态射，第 4–5 节讨论零点闭包和理想系统，第 6–7 节讨论基变换与下降，第 8–11 节讨论朴素射影化、齐次理想与射影态射。

## 编译

第 01 篇使用 XeLaTeX，需安装 Noto Serif CJK SC 和 Noto Sans CJK SC 字体。在仓库根目录运行

```sh
cd raw/01-foundations
latexmk -xelatex general-spaces.tex
```
