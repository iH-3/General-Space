# 广义空间 v2 逐节审校记录

[阅读稿](general-space.pdf) · [源文件](general-space.tex) · [研究清单](RESEARCH.md) · [v1 基线 50ae593](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex)

## 核验方法与边界

按 v2 的阅读顺序列出正文 107 节和附录 7 节。表中两列节号分别链接到旧稿和新稿的定义、论证及例子。每行列出所在节的主要条目与核验要点。导读和编首材料重新编写，原稿编号用于追溯。对有方向的构造检查源靶、单位、复合及逆构造，对等价命题分查两向，对反例还检查它满足哪些正面假设。

这是数学审读。对 Roby 表示、忠实平坦下降、反直化、Postnikov 收敛等引用结果，核对使用范围，未重新证明全部外部定理。没有做形式化验证或研究优先权认定。第 14 章中需要选取高阶模型的说明，按所列模型和假设理解。

## 影响结论或使用范围的修订

- **对象的层次**　§1.1 的对象为基与纤维中的一对数据。§5.2 的空间是取值系统及其一份截面。只有指定全局点索引后，才能直接套用第 4 章的离散性障碍。
- **极限与满性**　§1.3 在使用极限公式之前给出锥的证明。§5.1 不再由函子范畴中有极限直接断言逐点计算。§1.4 和 §2.5 分别演示后续传递与跨基商的拉回如何失效。
- **仿射化**　§7.2–7.4、§9.7、附录 A.2 区分形成函数环、将其作为测试对象、使用仿射反射这三步。函数环过大时可使用逐点定义。
- **无穷小与射影**　§7.3 修正单射的量词。§11.1 和导读标出线与商之间的对偶。§12.4、§12.6、§12.7 明确环境维数、几何无基点条件与行列式的域值解释。
- **相交**　§13.5 与 §13.9 补正则参数和 Koszul 论证，区分期望维数、切空间超额、概形长度和交数。
- **新增证明**　B01 从待研究移至 §10.6，第 82–83 页。自然性对所有代数同态成立是关键。扩充变量时先投影再分离单项式，无须假定理想运算单调。有限词引理只保证有限表达，不保证唯一。混合特征不在证明范围内。
- **记号与版式**　集合值态射用 Nat，内部映射对象用带下划线的 Hom，代数同态注明所在范畴。区分理想空间、关联函子、Frobenius 零点轨迹。正文与附录共享章节目次，研究题保留原编号。

## 第 1 章　索引系统与广义空间

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [12.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2790) | [1.1](general-space.tex#L162) | 索引系统与总范畴 | 用比较箭头的源和靶检验复合次序。增列截面相容律，说明其与单个纤维对象的差别。 |
| [12.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2810) | [1.2](general-space.tex#L183) | 沿基态射的两种分解 · 命题 1、命题 2 | 由提升分解和伴随双射分别构造两类提升。补两次分解给出互逆的证明。 |
| [12.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2840) | [1.3](general-space.tex#L214) | 典范截面、始终对象与极限 · 定理 3 | 用始、终纤维对象分别得到两侧伴随。补固定基因子时锥和余锥的唯一分解。 |
| [12.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2860) | [1.4](general-space.tex#L234) | 单态射与满态射的判据 · 定理 4、定理 5 | 单性检验转置，满性须对每个后续传递检验。补阿贝尔群上垂直满射失效例。 |
| [12.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2881) | [1.5](general-space.tex#L256) | 子空间的分类与包含关系 · 定理 6 | 不交并只分类集合。偏序还要沿唯一基因子拉回比较，核对指定子集例。 |
| [12.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2911) | [1.6](general-space.tex#L286) | 不同索引系统之间的态射 · 定理 7 | 将一般箭头分成余笛卡尔与垂直两段，分别核对松自然性的单位和复合。 |
| [12.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2942) | [1.7](general-space.tex#L317) | 伪函子、代数例子与高阶形式 | 核对张量结合、环满态射及推出方块。高阶对应取映射空间的同伦纤维。 |

## 第 2 章　子空间、像、商与正合性

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [13.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3004) | [2.1](general-space.tex#L378) | 基本假设与子空间 | 先用伴随保证投影保持有限极限。补余等化子对单态射左正交的两个三角形。 |
| [13.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3022) | [2.2](general-space.tex#L396) | 直接像、任意交与并 · 命题 1、定理 2 | 直接像取转置的像。任意交并另需所列格条件，不能由有限极限单独推出。 |
| [13.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3053) | [2.3](general-space.tex#L427) | 像分解与强商空间 · 定理 3 | 先分解基，再分解转置。正交方块经伴随还原，进一步取商按核对包含检验。 |
| [13.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3077) | [2.4](general-space.tex#L451) | 正则商的检验与三条直线 · 命题 4 | 按指标对计算三条线的交，两个核对箭头相等，平面投影的核却非零。 |
| [13.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3100) | [2.5](general-space.tex#L474) | 总范畴正则性的纤维判据 · 引理 5、定理 6 | 分开检验 V 和 C。补对角线拉回为零的直接反例。复合的正则满性由两次满拉回证明。 |
| [13.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3122) | [2.6](general-space.tex#L497) | 内部等价关系与有效商 · 定理 7 | 把自反、对称、传递逐一转置。区分余等化子存在与重建核对同构。 |
| [13.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3148) | [2.7](general-space.tex#L523) | 两个反例与偏序基的完整判据 · 定理 8 | 分别检验逆像丢失满性、指定子集丢失关系。偏序基上正则商垂直，故可反推纤维结论。 |
| [13.8](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3162) | [2.8](general-space.tex#L537) | 随环变化的模与箭头范畴 | 环模商由零类决定，检查理想乘模落入子模。箭头范畴用逐项有效商。 |

## 第 3 章　全局点与松保点态射

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [10.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2407) | [3.1](general-space.tex#L591) | 全局点与态射范畴 · 命题 1 | 明确严格终对象。用逗号范畴逐项核对二阶三角形和离散纤维化。 |
| [10.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2427) | [3.2](general-space.tex#L611) | 纤维、传递与两种分解 · 命题 2 | 固定基箭头再看比较胞腔，反向传递需要相应右伴随。 |
| [10.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2451) | [3.3](general-space.tex#L635) | 伴随、等价与对称性 · 定理 3 | 用单位、余单位核对伴随转置的方向，分别处理严格逆与等价。 |
| [10.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2478) | [3.4](general-space.tex#L662) | 终对象、乘积与相交 · 定理 4 | 以全局点为测试恢复表示对象，补预合成下的自然性检验。 |
| [10.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2498) | [3.5](general-space.tex#L683) | 单态射与子空间 · 定理 5 | 核对余积测试如何检出基单性，以及缺少测试对象时的反例。 |
| [10.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2521) | [3.6](general-space.tex#L706) | 固定系统中的判据与高阶形式 | 固定取值和改变取值的消去条件分开。高阶版本需另给松余切片模型。 |

## 第 4 章　极限的提升与完备性障碍

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [11.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2579) | [4.1](general-space.tex#L763) | 一个全局点带来的限制 · 引理 1 | 从终对象出发的两条不同箭头无等化锥，始对象也会迫使这些箭头相等。 |
| [11.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2601) | [4.2](general-space.tex#L785) | 完备性与余完备性的判据 · 定理 2 | 离散时化为普通余切片。极限逐底层取，余极限需添加共同起点，含空图。 |
| [11.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2632) | [4.3](general-space.tex#L816) | 任意乘积与不存在的二元余积 · 命题 3 | 逐分量检验严格乘积。区分纤维中的余积和总余积。 |
| [11.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2658) | [4.4](general-space.tex#L843) | 沿底层极限提升的可表性判据 · 定理 4 | 逐基因子检查锥函子可表性，有右伴随时验证所写纤维极限。 |
| [11.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2685) | [4.5](general-space.tex#L870) | 余极限与更一般的索引范畴 · 定理 5、定理 6 | 核对出射传递只需保持当前余极限。一般索引系统的充分条件与全局点障碍分开。 |
| [11.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2711) | [4.6](general-space.tex#L896) | 模、截面与高阶极限 | 检查模的限制标量、截面的逐点假设及同伦相容锥的适用范围。 |

## 第 5 章　截面范畴与系统变换

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [4.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L942) | [5.1](general-space.tex#L948) | 固定取值与广义点 | 按两个变量核对广义点的变性。改为各求值图表存在相应极限时逐点构造。 |
| [4.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L963) | [5.2](general-space.tex#L969) | 一般取值系统与截面 | 检查收缩图等式。始对象只恢复余笛卡尔截面，一般截面可有额外数据。 |
| [4.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L994) | [5.3](general-space.tex#L1000) | 不同取值系统之间的态射 | 核对系统函子在基上严格交换，比较自然变换各分量垂直。 |
| [4.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1027) | [5.4](general-space.tex#L1033) | 总范畴与态射分解 · 命题 1、命题 2 | 核对两级换基及标准分解，区分换代数和换系统。 |
| [4.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1056) | [5.5](general-space.tex#L1062) | 消去律、伴随与共同取值 | 消去时先检查系统分量。伴随用转置比较，不能忽略系统函子。 |
| [4.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1079) | [5.6](general-space.tex#L1085) | 二阶态射与多项式律 | 明确除幂表示中的模同态类型，补有限域泛标量测试。 |
| [4.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1103) | [5.7](general-space.tex#L1110) | 理想、商代数与零点闭包 | 用幂零根比较包含与等号，核实取商和零点传递所需方向。 |
| [4.8](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1126) | [5.8](general-space.tex#L1133) | 射影化保留了哪些信息 | 逐点检验稳定子及次数，区分轨道集、作用群胚与叠化。 |
| [4.9](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1146) | [5.9](general-space.tex#L1154) | 切片中的带基点对象 · 命题 3 | 在切片中展开全局点和松比较，核对其与截面定义一致。 |
| [4.10](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1165) | [5.10](general-space.tex#L1174) | 收缩图、幂等分裂与结构函子 · 命题 4 | 由收缩得幂等，再取严格像。核对满性和忘掉系统后的信息损失。 |

## 第 6 章　从基箭头到截面分类

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [5.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1219) | [6.1](general-space.tex#L1230) | 从截面到普通函子 | 例 1–3 检验恒等系统、乘积系统与常值截面。 |
| [5.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1238) | [6.2](general-space.tex#L1249) | 基范畴中有多少箭头 | 例 4–7 对照单对象、离散、单箭头及偏序基的相容条件。 |
| [5.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1265) | [6.3](general-space.tex#L1276) | 群作用、群表示与分裂 | 例 8–10 检查群作用、表示与扩张分裂，区分截面与同构类。 |
| [5.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1291) | [6.4](general-space.tex#L1301) | 开集、模层与平行移动 | 例 11–14 检查限制方向及路径反演，保留局部系统对应所需的局部条件。 |
| [5.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1313) | [6.5](general-space.tex#L1323) | 交换代数与仿射开集 | 例 15–19 检查扩标量及局部化，区分余笛卡尔与一般比较。 |
| [5.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1340) | [6.6](general-space.tex#L1350) | 线性映射决定哪些关联得以保持 | 例 20–23 用非单射检验相关性、零轨道和秩变化，用全体线性映射检验刚性。 |
| [5.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1360) | [6.7](general-space.tex#L1369) | 从基范畴自身出发 | 例 24–26 核对可表函子的方差、箭头投影与子对象的两个传递方向。 |
| [5.8](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1389) | [6.8](general-space.tex#L1398) | 以广义空间为基的函子 | 例 27–29 预合成反变。核对弱系统、严格系统与交核之间的区别。 |
| [5.9](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1423) | [6.9](general-space.tex#L1432) | 截面的存在、分类、恢复、延拓与刚性 | 分别检验存在、唯一和延拓。补两端点延拓到单箭头的例子。 |

## 第 7 章　点函子与仿射测试

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [1.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L141) | [7.1](general-space.tex#L1493) | 广义点与万有元 | 用恒等测试恢复万有元，检查模结构所需线性条件。 |
| [1.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L161) | [7.2](general-space.tex#L1513) | 仿射生成、映射空间与仿射化 | 区别自然变换集与内部映射对象。限制仿射化的测试范围，核对余极限指标的反向。 |
| [1.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L185) | [7.3](general-space.tex#L1537) | 态射、纤维与无穷小结构 | 提升单射改为至多一个。补节点的切空间计算及目标仿射化的存在假设。 |
| [1.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L207) | [7.4](general-space.tex#L1561) | 全局方程与相对零点闭包 | 用两个主开集验证穿孔平面函数拼接与饱和。分离测试限制和层化，限定纤维积写法。 |
| [1.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L230) | [7.5](general-space.tex#L1585) | 在每个仿射测试空间上恢复理想 · 定理 | 由商映射检测定义理想，反向用严格扩张等式验证每个拉回可表。 |
| [1.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L255) | [7.6](general-space.tex#L1610) | 基变换与三重伴随 | 按指定结构映射分纤维，逐项检验左右伴随及映射空间的换基。 |
| [1.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L284) | [7.7](general-space.tex#L1640) | 全局函数的比较与忠实平坦下降 | 分别检查张量与极限交换、忠实平坦下降及预层反例的条件。 |

## 第 8 章　代数值函子与自然标量

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [6.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1484) | [8.1](general-space.tex#L1693) | 固定取值与内部代数 | 逐点核对内部代数的运算和自由代数的伴随。 |
| [6.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1504) | [8.2](general-space.tex#L1713) | 广义点与逐点构造 | 显式标注代数同态类型，核对求值的表示对象及常值测试两端。 |
| [6.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1539) | [8.3](general-space.tex#L1748) | 子代数、相容理想与商 | 检查扩张包含、商映射与逐点像。理想作为加法子函子处理。 |
| [6.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1561) | [8.4](general-space.tex#L1770) | 自然标量与扩张标量 | 对照自然标量与扩标量同构，补多项式环第二个变量不在像中的例子。 |
| [6.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1587) | [8.5](general-space.tex#L1797) | 由一个泛元素分类结构映射 · 定理 | 比较乘法系数得正交幂等元，再用中间二项式系数排除非素数幂和更高特征。 |
| [6.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1610) | [8.6](general-space.tex#L1820) | 复合、迭代与单子 | 核对复合、单位和乘法所在范畴，分别检查幂等与过滤条件。 |
| [6.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1633) | [8.7](general-space.tex#L1843) | 可表示性与几何变换 | 用逆向代数箭头读取余运算，区分底层可表与附加代数结构。 |

## 第 9 章　局部几何与消失理想

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [2.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L425) | [9.1](general-space.tex#L1910) | 覆盖、筛与局部成员关系 | 检验成员筛沿基变换拉回及局部闭包幂等性。补主开覆盖换环计算。 |
| [2.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L451) | [9.2](general-space.tex#L1937) | 广义点附近的开集、芽与无穷小邻域 | 固定测试后才谈芽和局部环。核对局部环值点与邻域延拓的差异。 |
| [2.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L479) | [9.3](general-space.tex#L1964) | 逐点交核与零元检测 · 定理 1 | 分别检查零元检测的充分性和由覆盖筛反推必要性的论证。 |
| [2.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L508) | [9.4](general-space.tex#L1993) | 相容理想系统与三个闭包 · 定理 2 | 逐项核对全局、系统、局部闭包的包含方向和附加假设。 |
| [2.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L541) | [9.5](general-space.tex#L2026) | 商环上的局部恢复判据 · 定理 3 | 由全体商环点而非源点本身检验局部隶属，再回推严格相容性。 |
| [2.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L568) | [9.6](general-space.tex#L2052) | 四个例子分辨不同的障碍 | 对照变覆盖、开条件、全局函数与无穷小四种信息损失。 |
| [2.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L590) | [9.7](general-space.tex#L2074) | 层化、理想下降与闭包交换 · 定理 4 | 检查理想下降、层化左正合性及交换闭包所需条件。 |
| [2.8](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L610) | [9.8](general-space.tex#L2094) | 反向构造：能够检测零元的最细拓扑 | 验证筛的任意基变换与传递性。单次共同核为零不足以充当覆盖。 |

## 第 10 章　理想空间与自然运算

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [3.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L696) | [10.1](general-space.tex#L2179) | 闭子空间的分类对象 · 命题 1 | 从严格理想系统到零点，再用万有商取回原系统。 |
| [3.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L721) | [10.2](general-space.tex#L2204) | 运算、生成族与仿射测试 | 逐项检验理想运算是否与扩张交换。区分有限生成与无界生成族。 |
| [3.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L744) | [10.3](general-space.tex#L2227) | 可表开子空间与两个截面 · 定理 2 | 用两截面和仿射测试核对开子空间分类及补集的含义。 |
| [3.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L760) | [10.4](general-space.tex#L2243) | 全局函数与概形值态射 · 定理 3 | 用域纤维有理点闭性代替分离性假设。补仿射开覆盖拼接给出的不可表性论证。 |
| [3.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L781) | [10.5](general-space.tex#L2265) | 特征零域上的自然理想运算 · 定理 4 | 在有限变量支撑上反演 Vandermonde，再投影到每组一变量确定唯一上集。 |
| [3.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L799) | [10.6](general-space.tex#L2283) | 闭子空间链与正特征的分歧 · 补充定理（B01） | 检验零次幂、零环及不可比反例。新增 B01 证明，分别核验分次、扩变量、数位分裂和有限性。 |
| [3.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L823) | [10.7](general-space.tex#L2346) | 平方零扩张上的切函子 · 定理 5 | 由平方零理想取垂直核及模商中的图，反向检查乘法封闭。 |
| [3.8](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L851) | [10.8](general-space.tex#L2374) | 形式邻域与仿射直线收缩 | 区分逐元素幂零与统一幂零，检查无限生成例和收缩端点。 |
| [3.9](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L879) | [10.9](general-space.tex#L2402) | 平坦下降与朴素射影化 | 核对局部主理想的生成元差一个单位的条件及高维幺模轨道的层化。 |

## 第 11 章　朴素射影化与齐次方程

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [1.8](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L304) | [11.1](general-space.tex#L2451) | 朴素射影化与轨道商 | 按单位作用的轨道验证商泛性质。补线包含对偶满射的源、靶与生成元。 |
| [1.9](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L324) | [11.2](general-space.tex#L2472) | 齐次函数与射影闭子空间 | 用可逆泛参数提取权分量。严格系统下降要求轨道不变。 |
| [1.10](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L337) | [11.3](general-space.tex#L2485) | 齐次零点定理与通常射影空间 | 用齐次商环检测原理想，比较饱和；补局部等价例中非零幂零项。 |
| [1.11](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L357) | [11.4](general-space.tex#L2505) | 射影态射的提升、分类与恢复 · 分类定理 | 在整环上比较 Laurent 多项式两端次数，再用复合次数证明可逆态射为一次。保留含幂零元的边界。 |

## 第 12 章　线性关联与高阶构造

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [7.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1700) | [12.1](general-space.tex#L2561) | 对象与测试范围 | 分别检验零轨道、自由生成线和局部直和因子之间的映射。 |
| [7.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1722) | [12.2](general-space.tex#L2583) | 固定子空间与一次零点闭包 | 固定子空间由线性形式截出，核对一次闭包在扩域后的意义。 |
| [7.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1750) | [12.3](general-space.tex#L2611) | 变动子空间、对偶与经典构型 | 检查关联条件和对偶方向，按坐标代入 Desargues 与 Pappus 构型。 |
| [7.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1783) | [12.4](general-space.tex#L2644) | 交、联结与共线的退化 | 以子式而非剩余域秩检验常秩。明确对偶数环反例的三维环境。 |
| [7.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1814) | [12.5](general-space.tex#L2675) | 从两束直线到有理正规曲线 | 核对公共线退化与两端仿射图的递推粘合，明确正维参数范围。 |
| [7.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1842) | [12.6](general-space.tex#L2703) | 投影、扫掠与高维线性化 | 无公共零点按几何点解释。补三次卷轴由秩一矩阵反向求参数的步骤。 |
| [7.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1862) | [12.7](general-space.tex#L2723) | 公共截线与行列式方程 | 限制外积判据的点态解释。补图子模例，行列式为零却无公共幺模点。 |
| [7.8](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1882) | [12.8](general-space.tex#L2744) | 实际像、局部像与代数闭包 | 检验消元刻画闭包时的测试范围以及实际辅助解缺失的情形。 |
| [7.9](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1906) | [12.9](general-space.tex#L2768) | 底域、特征与维数的交叉分类 | 按维数、特征及分裂性复核标架和构型的边界。 |
| [7.10](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1927) | [12.10](general-space.tex#L2789) | 有限域上的检测、极值与恢复 | 检查评价核维数和弧的计数。补偶特征核点处直线限制的平方计算。 |

## 第 13 章　相交、重数与参数退化

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [8.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1970) | [13.1](general-space.tex#L2831) | 公共点的泛性质 | 展开纤维积的两个投影与唯一因子，区分公共点和附带见证的解。 |
| [8.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L1987) | [13.2](general-space.tex#L2848) | 在哪些测试对象上存在交点 | 对照有理点、扩域点及零环测试，检验张量积的方向。 |
| [8.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2010) | [13.3](general-space.tex#L2871) | 定义理想相加，消失理想如何恢复 | 用商代数检测理想和，检查非仿射时何处需要严格系统。 |
| [8.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2036) | [13.4](general-space.tex#L2897) | 相交与局部闭包 | 利用共同加细证明局部闭包保有限交，核对其余闭包的反例。 |
| [8.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2060) | [13.5](general-space.tex#L2921) | 期望维数与横截性 | 区分维数超额和切空间余核。补几何点处正则参数论证。 |
| [8.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2083) | [13.6](general-space.tex#L2945) | 高阶接触与相交重数 | 核对逐阶接触与商环长度，保留重数公式的正则性条件。 |
| [8.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2107) | [13.7](general-space.tex#L2969) | 参数族、判别轨迹与基变换 | 检验移动直线、判别条件和维数跳跃，区分特征相关的重根现象。 |
| [8.8](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2122) | [13.8](general-space.tex#L2984) | 射影相交与锥顶 | 在共同作用环境中证明稳定子集的交与商交换，处理锥顶及饱和。 |
| [8.9](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2137) | [13.9](general-space.tex#L2999) | 自相交与同调信息 | 核对 Tor 与正则序列，补 Koszul 正次同调消失时长度等于交数的理由。 |
| [8.10](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2158) | [13.10](general-space.tex#L3021) | 计数与取值变换 | 核对剩余域次数权重，标明取值变换保持相交所用的拉回条件。 |

## 第 14 章　同伦截面与导出几何

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [9.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2224) | [14.1](general-space.tex#L3073) | 全局点与松保点态射 | 以第 3 章严格模型为起点，核对松比较的方向和二阶复合。 |
| [9.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2245) | [14.2](general-space.tex#L3094) | 从基对象恢复截面 | 分别展开严格截面与同伦纤维，核对乘积系统。 |
| [9.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2272) | [14.3](general-space.tex#L3121) | 高阶态射与可变取值 | 核对高阶映射空间中的比较和由初始纤维恢复的余笛卡尔条件。 |
| [9.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2296) | [14.4](general-space.tex#L3145) | 截断、重构与群上同调 | 收敛限定于同伦类型值。用周期分解复算循环群例的分支与环路。 |
| [9.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2322) | [14.5](general-space.tex#L3171) | 射影化的零轨道能看见什么 | 核对零轨道的分裂与稳定子，补离散作用群胚取骨架的说明。 |
| [9.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L2350) | [14.6](general-space.tex#L3200) | 零点、相交与局部粘合 | 检查同伦零点的路径数据、恒零方程和下降。区分更换取值与更换测试代数。 |

## 附录 A　定义与记号速查

| v1 | v2 | 核验条目 | 核验要点及处理 |
| --- | --- | --- | --- |
| [A.1](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3238) | [A.1](general-space.tex#L3278) | 空间与广义点 | 对照第 7 章的点、映射、像与拉回定义。 |
| [A.2](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3263) | [A.2](general-space.tex#L3304) | 函数与映射空间 | 同步自然变换记号及全局函数环的大小条件。 |
| [A.3](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3284) | [A.3](general-space.tex#L3326) | 方程与理想空间 | 对照严格相容系统与全局理想的取值环。 |
| [A.4](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3309) | [A.4](general-space.tex#L3352) | 覆盖与局部成员关系 | 核对筛的方向、成员条件及零元检测。 |
| [A.5](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3334) | [A.5](general-space.tex#L3378) | 开闭浸入与三种几何闭包 | 按第 9 章检查三种闭包的比较与严格化。 |
| [A.6](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3361) | [A.6](general-space.tex#L3406) | 芽与无穷小结构 | 核对芽、喷射、平方零扩张及两类形式邻域。 |
| [A.7](https://github.com/iH-3/General-Space/blob/50ae5931df8debcd5c75d6d2dee99a2391af10d4/reading/v1/general-space.tex#L3381) | [A.7](general-space.tex#L3427) | 朴素射影化与齐次方程 | 按标准坐标核对单位轨道、齐次权重与可逆商模。 |
