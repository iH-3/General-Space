# 卷 03 审计 · 自然理想运算、代数值空间与张量升阶

[总稿](03-operations.pdf) · [源码](03-operations.tex) · [B 组](../../research/records.md#b01) · [J11–J16](../../research/records.md#j11)

本卷以 c2044d6 为原稿基线。B07、B12–B14 的截面问题归入卷 01。B18–B20 取卷 05 的坐标理想作输入。全部理想运算都要求对所有测试代数及其同态严格自然。

## 核查路径

| 位置 | 复核与限制 |
| --- | --- |
| [03 §3–5](../../raw/03-ideal-space/ideal-space.tex#L113)、[§7–9](../../raw/03-ideal-space/ideal-space.tex#L192) | B08–B10。两截面的开集有包含方向。到一般概形的映射先在底纤维用有理闭点，再拉回仿射开，未假设靶分离。平方零提升的图需要乘法条件。 |
| [v4 定理 4A](../v4/general-space.tex#L2368)、[引理 4B](../v4/general-space.tex#L2415) | B01。在泛单项式上，和中必须有同一个乘积同时满足每一行、每一层的尾和不等式。反向从高位到低位分配，剩余容量始终是当前块长的倍数。尾和偏序与理想包含反向，极小元取自规范上集。 |
| [20 引理 2、定理 3](../../raw/20-ideal-operations/ideal-operations.tex#L92)、[命题 4](../../raw/20-ideal-operations/ideal-operations.tex#L143)、[定理 6–7](../../raw/20-ideal-operations/ideal-operations.tex#L197) | B02、B15、B16。缩放一个变量时参数必须可逆。代入线性组合要留足备用变量以维持输入理想。权重由整数系数生成的理想给出，不能假设底环是域。有限表达式仍允许任意理想作系数。 |
| [20 定理 9–10](../../raw/20-ideal-operations/ideal-operations.tex#L258)、[定理 12](../../raw/20-ideal-operations/ideal-operations.tex#L327) | B03、B17。两端点均能实现。受限输入缺少备用变量时，泛矩阵行列式首项为单位，从而模去泛理想再反演仍单射。局部生成的版本用理想相等可在覆盖上检验。 |
| [25 §13–15](../../raw/25-projective-descent/projective-descent.tex#L365) | B18–B20。重新计算模四的二次例子。已知两候选均有次数界时先压缩小部件，再在最小不可逆素数的剩余域给出下界。只知一方有界不能套用最小规模。 |
| [08 §3–5](../../raw/08-algebra-valued/algebra.tex#L128)、[29 定理 1–3](../../raw/29-tensor-scalars/tensor-scalars.tex#L52) | B05、B11。泛多项式的乘法比较产生幂等分片。不能仅由剩余域推出整片特征，要再使用中间二项式系数的素数赋值。扩张标量处处相容只需检验从底环出发的箭头。 |
| [30 定理 1–3](../../raw/30-idempotent-iteration/idempotent-iteration.tex#L55) | B06。给定复合同构时先检验结合律，再分别检验同态集的单射及逆乘法可提升。严格幂等反例以目标已在像中的两条不同箭头验证第二项失败。 |
| [31 §1–3](../../raw/31-tensor-lift/tensor-lift.tex#L55)、[§4–6](../../raw/31-tensor-lift/tensor-lift.tex#L123) | J11–J16。末变量取单位只能给出存在某个相容结构，给定转移并不自动相容。二元域上的秩一非零矩阵共九个，添零为十个，完整张量积有十六个元素。该反例只否定 J13。J16 仅知对角，仍待研究。 |
| [32 定理 1](../../raw/32-ideal-lifts/ideal-lifts.tex#L48)、[例 3–5](../../raw/32-ideal-lifts/ideal-lifts.tex#L89)、[定理 6、命题 7–8](../../raw/32-ideal-lifts/ideal-lifts.tex#L129) | B04。截断截面只按模同态使用。垂直核的包含保证公式有定义，不能保证延拓。检查 $x(x+t)=t(x+t)$ 的两种指定值互斥。相容塔只恢复闭理想，换环后垂直核的张量公式使用平坦性。 |

本卷沿用上述各题的原状态。特别是 v4 末尾一般底环和有限测试的历史问题，应按原稿 20 与 25 的较新结果阅读。
