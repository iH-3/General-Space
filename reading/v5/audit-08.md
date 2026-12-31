# 卷 08 审计 · 高阶截面与导出零点

[总稿](08-higher.pdf) · [源码](08-higher.tex) · [逐题记录](../../research/records.md) · [原稿基线 c2044d6](https://github.com/iH-3/General-Space/tree/c2044d62b7592fd0cd9b72ce4ec1ed42a87cea86)

核查范围为 E01–E11。涉及空间值图的极限均按同伦极限计算。直化、带指定系数的高阶 gerbe 分类、连通模的零次张量公式等标准结果按原稿给出的定理使用。审计核对了这些输入如何进入证明，未重新证明外部基础定理。

## 逐篇证据

| 原稿与位置 | 复核结论 |
| --- | --- |
| [10 §1–3](../../raw/10-higher-spaces/higher.tex#L43)、[§4–6](../../raw/10-higher-spaces/higher.tex#L115) | E08–E11。一般截面需取函子范畴的纤维，余笛卡尔截面才给出一般范畴值图的极限。平凡模二系数的周期分解检出同阶截断反例。零轨道截面使正阶群列分裂，第一阶保留半直积作用。普通张量与导出张量在双数环的例子中确有不同。 |
| [39 命题 1–2](../../raw/39-derived-equations/derived-equations.tex#L61)、[引理 3 到定理 5](../../raw/39-derived-equations/derived-equations.tex#L110)、[§5–7](../../raw/39-derived-equations/derived-equations.tex#L168) | E02。保留环境后，可在支集上由带环路作用的主丛恢复方程。投射模保证模映射空间的同伦群逐项计算。自由代数增广纤维连通，用其零次张量得到模去 Koszul 关系的商。把余法模上的同构先提升，再沿 IG 到理想平方的满射修正，得保持端点的自然路径空间等价。核验局部可换基而整体失败的例子和实球面非自由切模的例子。单纯与谱两种约定仅共用低阶判据。 |
| [42 §1–3](../../raw/42-section-truncation/section-truncation.tex#L63)、[定理 5–6](../../raw/42-section-truncation/section-truncation.tex#L139)、[例 7 至例 11](../../raw/42-section-truncation/section-truncation.tex#L192) | E04、E07。用谱极限计算可变系数截面及边界。第一略去层至少二阶时，可由实际截面拉回系数图；逐级连通度趋于无穷才可消去逆极限修正项。临界阶的比较纤维取连接映射余核，零阶取环路搬运轨道。复核普通范畴中权重支集的置换作用与幂等始对象构造。一般高阶指标反例的边界矩阵行列式为 1，置换表示的乘积为五循环。 |
| [43 引理 1 与定理 2](../../raw/43-postnikov-lifts/postnikov-lifts.tex#L57)、[§3–5](../../raw/43-postnikov-lifts/postnikov-lifts.tex#L92)、[定理 10–11 与§8](../../raw/43-postnikov-lifts/postnikov-lifts.tex#L178) | E03。比较方向从直边指向两段复合，四面体等式与系数的搬运关系同向。二面体外作用的平方要求矛盾。有限偏序的 192 条极大链模二成循环，连续反号链恰有一条。逐点系数分别能实现，仍可能无法共用首层。对子群包含的周期分解重算限制奇次为零、偶次为同构，得到限制类与限制等价两种不同分类。 |

## 三个容易越界的推论

- [E02](../../research/records.md#e02) 的一阶测试指同伦群在一次以上消失的导出代数。只取普通平方零环，或只用经商环分解的分裂测试，都不足以替代这一测试族。判等价也没有给出所有高阶映射空间等价。
- [E04](../../research/records.md#e04) 的统一阶差判据限于输入截断阶至少为一。零阶端点在一般高阶指标上另需连通群胚图检验。对单个给定图，统一上同调维数界只作充分条件。
- [E03](../../research/records.md#e03) 的整塔恢复要求逐阶相容的比较。单独知道每层存在等价不能替代这个输入。[E01](../../research/records.md#e01) 缺少全轨道的作用及连接数据，[E05](../../research/records.md#e05) 涉及层内收敛，[E06](../../research/records.md#e06) 尚需高阶松比较与加权极限。三项仍待研究。[E12](../../research/records.md#e12) 的对象是无界导出模，另归下降专题。

本卷没有改变 E 组题目的研究状态。
