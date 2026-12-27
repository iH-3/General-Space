# 广义空间 · 从索引系统到射影与相交几何

**v2 精修阅读稿**　2026 年 12 月 27 日 · 133 页

[PDF](general-space.pdf) · [XeLaTeX 源码](general-space.tex) · [逐节审校记录](AUDIT.md) · [研究纲领与问题清单](RESEARCH.md)

由 [v1 快照](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex) 修订。保留[原始笔记](../../raw/)及 [v1](../v1/)。第 3–4 页以一个环同态解释纤维对象、截面和点的区别，列出大小与射影约定。原第 1 章在本版拆为第 7、11 章。

| 编 | 章 | 主题 | 页码 | v1 章 | 原稿 |
| --- | --- | --- | --- | --- | --- |
| 一般索引系统 | 1 | 索引系统与广义空间 | 5–11 | 12 | [13](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/13-indexed-spaces/indexed.tex) |
| 一般索引系统 | 2 | 子空间、像、商与正合性 | 12–19 | 13 | [14](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/14-regularity/regularity.tex) |
| 从系统到截面 | 3 | 全局点与松保点态射 | 20–25 | 10 | [11](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/11-abstract-morphisms/properties.tex) |
| 从系统到截面 | 4 | 极限的提升与完备性障碍 | 26–31 | 11 | [12](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/12-limits-colimits/limits.tex) |
| 从系统到截面 | 5 | 截面范畴与系统变换 | 32–41 | 4 | [06](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/06-value-systems/systems.tex) |
| 从系统到截面 | 6 | 从基箭头到截面分类 | 42–50 | 5 | [07](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/07-base-examples/examples.tex) |
| 交换代数上的几何 | 7 | 点函子与仿射测试 | 51–58 | 1 | [01](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/01-foundations/general-spaces.tex) |
| 交换代数上的几何 | 8 | 代数值函子与自然标量 | 59–65 | 6 | [08](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/08-algebra-valued/algebra.tex) |
| 交换代数上的几何 | 9 | 局部几何与消失理想 | 66–74 | 2 | [02](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/02-local-geometry/local-geometry.tex) |
| 交换代数上的几何 | 10 | 理想空间与自然运算 | 75–86 | 3 | [03](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/03-ideal-space/ideal-space.tex) |
| 射影几何与相交 | 11 | 朴素射影化与齐次方程 | 87–91 | 1 | [01](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/01-foundations/general-spaces.tex) |
| 射影几何与相交 | 12 | 线性关联与高阶构造 | 92–101 | 7 | [05](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/05-incidence-geometry/incidence.tex) |
| 射影几何与相交 | 13 | 相交、重数与参数退化 | 102–111 | 8 | [09](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/09-intersection-geometry/intersection.tex) |
| 高阶几何 | 14 | 同伦截面与导出几何 | 112–117 | 9 | [10](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/10-higher-spaces/higher.tex) |
| 附录 | A | 定义与记号速查 | 118–125 | A | [04](https://github.com/iH-3/General-Space/blob/bb6cb6274ae263ad83f9388664327821ed0c24a0/raw/04-definitions/definitions.tex) |

第 126–132 页为四阶段研究纲领与六组问题。沿用 42 个编号，B01 的证明见第 82–83 页，余 41 项待处理。第 133 页列出参考资料。项目中的待研究状态只反映本稿覆盖范围。

## 编译

安装 XeLaTeX、latexmk、Noto Serif CJK SC 和 Noto Sans CJK SC。在本目录执行 `latexmk -xelatex general-space.tex`。源码自包含。修订正文后同步核对审校表的源码行号、页码与研究清单。
