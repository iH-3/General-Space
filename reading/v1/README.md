# 广义空间：从点函子到索引系统

**v1 · 待精修**　[PDF 阅读稿](general-space.pdf) · [TeX 源码](general-space.tex) · [研究纲领与待研究问题](RESEARCH.md)

本稿依据 [原始笔记 01–14 的固定版本](https://github.com/iH-3/General-Space/tree/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw) 整合。原稿中的定义、推导和反例按主题重排，增加导读、五篇编首推导、交叉引用和研究问题索引。下表的原稿链接指向同一快照。各章保留原稿节序及章内命题编号。第 04 篇移作附录。

## 阅读路线

- 研究零点与射影几何，可从第 1–3 章转到第 7–9 章。第 8 章区分了长度、横截性与高阶 Tor。
- 研究范畴结构，可从第 4 章转到第 10–13 章。第 11 章的完备性障碍针对全局点函子，第 12 章改用一般索引函子。
- 查阅定义可直接读第 119–126 页。研究纲领和问题表在第 127–133 页。

## 章节与原稿对照

| 编 | 章 | 标题 | 页码 | 原稿 |
| --- | --- | --- | --- | --- |
| 一 | 1 | 点函子、方程与朴素射影化 | 5–16 | [01](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/01-foundations/general-spaces.tex) |
| 一 | 2 | 局部几何与消失理想 | 17–25 | [02](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/02-local-geometry/local-geometry.tex) |
| 一 | 3 | 理想空间及其自然运算 | 26–35 | [03](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/03-ideal-space/ideal-space.tex) |
| 二 | 4 | 取值系统、截面及其态射 | 37–46 | [06](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/06-value-systems/systems.tex) |
| 二 | 5 | 基范畴如何约束截面 | 47–55 | [07](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/07-base-examples/examples.tex) |
| 二 | 6 | 代数值函子与自然标量 | 56–62 | [08](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/08-algebra-valued/algebra.tex) |
| 三 | 7 | 线性关联与高阶构造 | 64–73 | [05](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/05-incidence-geometry/incidence.tex) |
| 三 | 8 | 相交、重数与参数退化 | 74–83 | [09](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/09-intersection-geometry/intersection.tex) |
| 四 | 9 | 全局点与同伦相容的截面 | 85–90 | [10](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/10-higher-spaces/higher.tex) |
| 四 | 10 | 松保点态射与伴随提升 | 91–96 | [11](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/11-abstract-morphisms/properties.tex) |
| 四 | 11 | 极限、余极限与完备性障碍 | 97–102 | [12](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/12-limits-colimits/limits.tex) |
| 五 | 12 | 一般索引系统与总范畴 | 104–110 | [13](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/13-indexed-spaces/indexed.tex) |
| 五 | 13 | 子空间、像、商与正合性 | 111–118 | [14](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/14-regularity/regularity.tex) |
| 附录 | A | 定义与记号速查 | 119–126 | [04](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/04-definitions/definitions.tex) |

## 核校范围

已检查编排、章节映射、问题编号与文内引用。原稿中的证明尚待逐条独立复核。后续精修应优先核对基变换和下降所需的有限性、严格与同伦相容截面的区分、商与像的稳定性。问题清单按原题、边界、延伸标识，未作全领域文献查新。

## 编译

安装 XeLaTeX、latexmk、Noto Serif CJK SC 与 Noto Sans CJK SC 后，在本目录执行 `latexmk -xelatex general-space.tex`。源码自包含，编译不读取原稿。修改问题清单时同步维护 TeX 末尾的同号条目。
