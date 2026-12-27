# 广义空间 · 从索引系统到射影与相交几何

**v4 精修阅读稿**　2026 年 12 月 28 日 · 五编十四章 · 140 页

[PDF](general-space.pdf) · [XeLaTeX 源码](general-space.tex) · [逐节审校与 B01 复核](AUDIT.md) · [研究纲领与问题清单](RESEARCH.md)

本版依据 [v3 快照](https://github.com/iH-3/General-Space/tree/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3) 修订，保留 [v1](../v1/)、[v2](../v2/)、[v3](../v3/) 和 [原始笔记](../../raw/)。正文节号沿用 v3，§10.6 分为七小节。审校记录对照 114 节，其中 36 节有正文改动。

## 阅读入口

- 第 3–4 页区分纤维对象、截面与广义点，说明测试范围与射影对偶约定。
- 第 5 页按问题查找，第 6 页以平方为零的方程串联仿射测试、理想运算、射影化与重数。点击页眉左侧的书名可返回目录。
- 第 83–88 页核验 B01。第 86 页给出包含判据，第 87 页由上集的极小元证明规范形唯一，第 88 页演示删项和多元反例。
- 第 89–90 页讨论 B03。先比较两条已知表达式，再研究从受限测试恢复未知运算。一般底环问题仍保留。
- 第 133–139 页收录 42 个研究题编号。B01 已证，含 B03 在内的其他 41 项仍有待处理的内容。第 140 页列出参考资料。

## 章节与原稿对照

| 编 | 章 | 主题 | v4 页码 | 原稿 |
| --- | --- | --- | --- | --- |
| 一般索引系统 | 1 | 索引系统与广义空间 | 7–13 | [13](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/13-indexed-spaces/indexed.tex) |
| 一般索引系统 | 2 | 子空间、像、商与正合性 | 14–21 | [14](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/14-regularity/regularity.tex) |
| 从系统到截面 | 3 | 全局点与松保点态射 | 22–27 | [11](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/11-abstract-morphisms/properties.tex) |
| 从系统到截面 | 4 | 极限的提升与完备性障碍 | 28–33 | [12](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/12-limits-colimits/limits.tex) |
| 从系统到截面 | 5 | 截面范畴与系统变换 | 34–43 | [06](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/06-value-systems/systems.tex) |
| 从系统到截面 | 6 | 从基箭头到截面分类 | 44–52 | [07](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/07-base-examples/examples.tex) |
| 交换代数上的几何 | 7 | 点函子与仿射测试 | 53–60 | [01](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/01-foundations/general-spaces.tex) §§1–7 |
| 交换代数上的几何 | 8 | 代数值函子与自然标量 | 61–67 | [08](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/08-algebra-valued/algebra.tex) |
| 交换代数上的几何 | 9 | 局部几何与消失理想 | 68–76 | [02](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/02-local-geometry/local-geometry.tex) |
| 交换代数上的几何 | 10 | 理想空间与自然运算 | 77–93 | [03](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/03-ideal-space/ideal-space.tex) |
| 射影几何与相交 | 11 | 朴素射影化与齐次方程 | 94–98 | [01](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/01-foundations/general-spaces.tex) §§8–11 |
| 射影几何与相交 | 12 | 线性关联与高阶构造 | 99–108 | [05](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/05-incidence-geometry/incidence.tex) |
| 射影几何与相交 | 13 | 相交、重数与参数退化 | 109–118 | [09](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/09-intersection-geometry/intersection.tex) |
| 高阶几何 | 14 | 同伦截面与导出几何 | 119–124 | [10](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/10-higher-spaces/higher.tex) |
| 附录 | A | 定义与记号速查 | 125–132 | [04](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/04-definitions/definitions.tex) |

## 编译

安装 XeLaTeX、latexmk、Noto Serif CJK SC 和 Noto Sans CJK SC 后，在本目录执行 `latexmk -xelatex general-space.tex`。源码自包含。[有限核对程序](verify_b01.py) 可用 `python3 verify_b01.py` 运行，不参与编译。后续修改时请同步更新页码、源码行号和问题编号。
