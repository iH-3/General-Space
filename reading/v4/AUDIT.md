# v4 审校记录

[PDF](general-space.pdf) · [源码](general-space.tex) · [v3 基线](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex) · [问题清单](RESEARCH.md) · [有限检验程序](verify_b01.py)

本版对照 v3 的 107 节正文与 7 节附录。36 节正文发生变动，78 节沿用。沿用项保留此前的核验要点以便对照。序言、索引、研究清单、页眉页脚和全局宏不计入节数。数学审读以论证和反例为依据，标准结果按引用条件使用，未用形式化证明器，亦未做优先权调查。

## B01 复核结论

第 84–87 页的定理 4A 在原假设下成立。对象是正特征域上的全部交换含幺代数，箭头为所有底域代数同态。固定有限个输入，理想按扩张传递，要求严格自然。允许有限域和无限生成理想。

| 位置 | 核验问题 | 结论 |
| --- | --- | --- |
| [泛环](general-space.tex#L2368) | 有限域不能任意插值，能否仍逐项分离？ | 包含与单变量乘 Laurent 单位给出的扩张理想相同。商环中按单位参数的幂比较系数。 |
| [数位分裂](general-space.tex#L2392) | 增添变量是否偷偷假设保序？ | 把新变量置零是满射。先提升再分离旧单项式。各数位选择次数小于特征，目标项系数是可逆的阶乘之积。特化时另设备用变量保证生成整个输入。 |
| [引理 4B](general-space.tex#L2415) | 是否可按行分别选求和项？ | 不可。独立变量形成的一个单项式落在和里，至少有一个生成单项式整除它。同一个求和项同时满足所有尾和条件。无限和也成立。 |
| [充分性](general-space.tex#L2415) | 总量足够会不会因各个变量剩余指数太小而无法分配？ | 从大到小处理。在第 h 层，只计入原指数足够大的变量，余额都是当前素数幂的非负整倍数，故总份数足够即能分配。 |
| [有限性](general-space.tex#L2442) | 最高位无界时怎样抽取子列？ | 下一行的最高位可选到单独支配前一行总次数。最高位有界时逐坐标抽子列。有限元数使逐行抽取可终止。 |
| [唯一性](general-space.tex#L2442) | 是否只证明了某个表达式内部的不可再删性？ | 对任意表达式，运算本身定义的上集恰是该表达式的矩阵向上生成的集合。其极小元内在唯一。允许重复项、冗余项或改变因子顺序时原式不唯一。 |
| [反例](general-space.tex#L2465) | 空积、空和及多组输入如何处理？ | 零矩阵和空集分别给单位与零。两变量例说明即使每组都存在局部选择，也未必存在统一求和项。 |

## B03 的适用范围

- [第 89 页](general-space.tex#L2492)对两条已知的正特征有限表达式，先判定是否普遍相等，再在不等时从一个生成元起找最小区分规模。受限整除判据使用各变量指数除以当前素数幂的整数部分，不能把不同变量的余数合并。
- [第 90 页](general-space.tex#L2515)固定测试规模，判断给定运算能否在所有候选运算中唯一恢复。分别检查已知成员生成的最小上集和已知非成员允许的最大上集。高位行与截断的低位行只用于有限判定，不能把截断后的数据等同于原矩阵。
- 特征零域的主理想检验见 §10.5。一般底环的分类问题保留。程序的有限计算不覆盖命题 4C 的无限量词，相关论证见正文。

## 可复现的有限检验

在本目录运行 `python3 verify_b01.py`，保留 Python 的断言。每个特征取两个输入，每组至多两个因子，指数从 1、p、p² 中选取。100 个矩阵用作左端，右端从相同集合中选零、一或两个不同矩阵，共 5,051 种。程序以递归枚举分配检验整除，再以尾和独立计算包含。它还用所有左端测试形成的结果核对化简后的矩阵集合。另取一至三个变量、每个变量指数为 0–12，测试第 89 页取整公式。

| 特征 | 包含检验 | 不同测试结果向量 | 取整公式检验 |
| --- | ---: | ---: | ---: |
| 2 | 505,100 | 2,126 | 5,590 |
| 3 | 505,100 | 2,126 | 5,590 |
| 5 | 505,100 | 2,126 | 5,590 |

全部断言通过。有限算例用于发现方向、边界或实现错误，普遍结论由正文证明。

## 逐节对照


### 第 1 章　索引系统与广义空间

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [1.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L207) | [1.1](general-space.tex#L210) | 索引系统与总范畴 | 沿用 | 用比较箭头的源和靶检验复合次序。检查截面相容律，说明其与单个纤维对象的差别。 |
| [1.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L228) | [1.2](general-space.tex#L231) | 沿基态射的两种分解 | 沿用 | 唯一性指使提升三角形交换的垂直同构，并非对象间不存在其他同构。 |
| [1.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L259) | [1.3](general-space.tex#L262) | 典范截面、始终对象与极限 | 修订 | 补明锥顶，固定基因子后转置的源为从该锥顶传递得到的对象。 |
| [1.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L279) | [1.4](general-space.tex#L282) | 单态射与满态射的判据 | 修订 | 写出导致垂直满射在总范畴中不满的两条后续箭头。 |
| [1.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L301) | [1.5](general-space.tex#L304) | 子空间的分类与包含关系 | 沿用 | 不交并只分类集合。偏序还要沿唯一基因子拉回比较，核对指定子集例。 |
| [1.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L331) | [1.6](general-space.tex#L334) | 不同索引系统之间的态射 | 沿用 | 将一般箭头分成余笛卡尔与垂直两段，分别核对松自然性的单位和复合。 |
| [1.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L362) | [1.7](general-space.tex#L365) | 伪函子、代数例子与高阶形式 | 沿用 | 核对张量结合、环满态射及推出方块。高阶对应取映射空间的同伦纤维。 |

### 第 2 章　子空间、像、商与正合性

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [2.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L423) | [2.1](general-space.tex#L426) | 基本假设与子空间 | 沿用 | 由对角判据解释有限极限函子保持单态射。 |
| [2.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L441) | [2.2](general-space.tex#L444) | 直接像、任意交与并 | 沿用 | 直接像取转置的像。任意交并另需所列格条件，不能由有限极限单独推出。 |
| [2.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L472) | [2.3](general-space.tex#L475) | 像分解与强商空间 | 修订 | 强商的不交并公式只给集合双射。直接使用左伴随保余等化子验证提升。 |
| [2.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L496) | [2.4](general-space.tex#L499) | 正则商的检验与三条直线 | 沿用 | 按指标对计算三条线的交，两个核对箭头相等，平面投影的核却非零。 |
| [2.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L519) | [2.5](general-space.tex#L522) | 总范畴正则性的纤维判据 | 修订 | 补垂直商在总范畴的泛性质，指定基箭头后比较箭头唯一经传递的商分解。 |
| [2.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L542) | [2.6](general-space.tex#L545) | 内部等价关系与有效商 | 修订 | 从有效关系取正则商时明确其核对与原关系相同。 |
| [2.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L568) | [2.7](general-space.tex#L571) | 两个反例与偏序基的完整判据 | 沿用 | 补出分解的第二段为什么仍在同一纤维中。 |
| [2.8](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L582) | [2.8](general-space.tex#L585) | 随环变化的模与箭头范畴 | 沿用 | 澄清环和模是两类底层对象，正合性由逐分量下降直接证明。 |

### 第 3 章　全局点与松保点态射

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [3.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L636) | [3.1](general-space.tex#L639) | 全局点与态射范畴 | 修订 | 固定基箭头还须限制到恒等二阶箭头上方，才能得到离散纤维。 |
| [3.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L656) | [3.2](general-space.tex#L659) | 纤维、传递与两种分解 | 沿用 | 固定基箭头再看比较胞腔，反向传递需要相应右伴随。 |
| [3.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L680) | [3.3](general-space.tex#L683) | 伴随、等价与对称性 | 修订 | 明确单位与余单位的提升使用二阶态射条件，区别于伴随三角恒等式。 |
| [3.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L707) | [3.4](general-space.tex#L710) | 终对象、乘积与相交 | 沿用 | 以全局点为测试恢复表示对象，核对预合成下的自然性检验。 |
| [3.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L728) | [3.5](general-space.tex#L731) | 单态射与子空间 | 沿用 | 核对余积测试如何检出基单性，以及缺少测试对象时的反例。 |
| [3.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L751) | [3.6](general-space.tex#L754) | 固定系统中的判据与高阶形式 | 沿用 | 固定取值和改变取值的消去条件分开。高阶版本需另给松余切片模型。 |

### 第 4 章　极限的提升与完备性障碍

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [4.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L808) | [4.1](general-space.tex#L811) | 一个全局点带来的限制 | 沿用 | 从终对象出发的两条不同箭头无等化锥，始对象也会迫使这些箭头相等。 |
| [4.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L830) | [4.2](general-space.tex#L833) | 完备性与余完备性的判据 | 沿用 | 离散时化为普通余切片。极限逐底层取，余极限需添加共同起点，含空图。 |
| [4.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L861) | [4.3](general-space.tex#L864) | 任意乘积与不存在的二元余积 | 修订 | 明示两条不同因子共同限制到的那一对全局点。 |
| [4.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L888) | [4.4](general-space.tex#L891) | 沿底层极限提升的可表性判据 | 沿用 | 把等化子和拉回公式中对象的一部分统一称为纤维分量。 |
| [4.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L915) | [4.5](general-space.tex#L918) | 余极限与更一般的索引范畴 | 沿用 | 明确候选余锥的分量及全局点特例对严格终对象的依赖。 |
| [4.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L941) | [4.6](general-space.tex#L944) | 模、截面与高阶极限 | 修订 | 补始对象与终对象互逆的同伦论证，区分连通与可缩。 |

### 第 5 章　截面范畴与系统变换

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [5.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L993) | [5.1](general-space.tex#L996) | 固定取值与广义点 | 沿用 | 按两个变量核对广义点的变性。改为各求值图表存在相应极限时逐点构造。 |
| [5.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1014) | [5.2](general-space.tex#L1017) | 一般取值系统与截面 | 修订 | 对照伪函子的两种单位同构方向。 |
| [5.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1045) | [5.3](general-space.tex#L1048) | 不同取值系统之间的态射 | 沿用 | 核对系统函子在基上严格交换，比较自然变换各分量垂直。 |
| [5.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1078) | [5.4](general-space.tex#L1081) | 总范畴与态射分解 | 沿用 | 核对两级换基及标准分解，区分换代数和换系统。 |
| [5.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1107) | [5.5](general-space.tex#L1110) | 消去律、伴随与共同取值 | 沿用 | 补明行走箭头测试可用的原因。此处系统允许任意到基的函子。 |
| [5.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1130) | [5.6](general-space.tex#L1133) | 二阶态射与多项式律 | 修订 | 写出所用伴随等价的方向和单位，检查准逆比较的源靶。 |
| [5.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1160) | [5.7](general-space.tex#L1163) | 理想、商代数与零点闭包 | 沿用 | 系统变换还须保持所用的交，只有有限极限时不能直接推及无限方程族。 |
| [5.8](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1183) | [5.8](general-space.tex#L1186) | 射影化保留了哪些信息 | 修订 | 对偶数环的稳定子例中注明域及其底环结构。 |
| [5.9](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1204) | [5.9](general-space.tex#L1207) | 切片中的带基点对象 | 沿用 | 在切片中展开全局点和松比较，核对其与截面定义一致。 |
| [5.10](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1224) | [5.10](general-space.tex#L1227) | 收缩图、幂等分裂与结构函子 | 沿用 | 反例比较严格纤维，避免将其理解为同伦纤维。 |

### 第 6 章　从基箭头到截面分类

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [6.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1280) | [6.1](general-space.tex#L1283) | 从截面到普通函子 | 沿用 | 例 1–3 检验恒等系统、乘积系统与常值截面。 |
| [6.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1299) | [6.2](general-space.tex#L1302) | 基范畴中有多少箭头 | 沿用 | 例 4–7 对照单对象、离散、单箭头及偏序基的相容条件。 |
| [6.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1326) | [6.3](general-space.tex#L1329) | 群作用、群表示与分裂 | 沿用 | 例 8–10 检查群作用、表示与扩张分裂，区分截面与同构类。 |
| [6.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1351) | [6.4](general-space.tex#L1354) | 开集、模层与平行移动 | 沿用 | 例 11–14 检查限制方向及路径反演，保留局部系统对应所需的局部条件。 |
| [6.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1373) | [6.5](general-space.tex#L1376) | 交换代数与仿射开集 | 修订 | 例 16 指定逐坐标换环后写出逆映射。例 15 统一理想空间记号。 |
| [6.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1400) | [6.6](general-space.tex#L1403) | 线性映射决定哪些关联得以保持 | 沿用 | 例 20–23 用非单射检验相关性、零轨道和秩变化，用全体线性映射检验刚性。 |
| [6.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1419) | [6.7](general-space.tex#L1422) | 从基范畴自身出发 | 沿用 | 例 24–26 核对可表函子的方差、箭头投影与子对象的两个传递方向。 |
| [6.8](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1448) | [6.8](general-space.tex#L1451) | 以广义空间为基的函子 | 沿用 | 补交核沿后续换环仍满足包含的证明。 |
| [6.9](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1482) | [6.9](general-space.tex#L1485) | 截面的存在、分类、恢复、延拓与刚性 | 修订 | 从初始纤维恢复的结论限定在以底环为始对象的基上。 |

### 第 7 章　点函子与仿射测试

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [7.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1543) | [7.1](general-space.tex#L1546) | 广义点与万有元 | 沿用 | 用恒等测试恢复万有元，检查模结构所需线性条件。 |
| [7.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1563) | [7.2](general-space.tex#L1566) | 仿射生成、映射空间与仿射化 | 沿用 | 区别自然变换集与内部映射对象。限制仿射化的测试范围，核对余极限指标的反向。 |
| [7.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1587) | [7.3](general-space.tex#L1590) | 态射、纤维与无穷小结构 | 修订 | 把分离性施加到结构映射，将图态射与逐点像分开。 |
| [7.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1611) | [7.4](general-space.tex#L1614) | 全局方程与相对零点闭包 | 沿用 | 使用商同态作见证之前限定商代数的大小。 |
| [7.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1635) | [7.5](general-space.tex#L1638) | 在每个仿射测试空间上恢复理想 | 修订 | 指定在测试对象上方的同构；用射影直线两图计算全局函数。 |
| [7.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1660) | [7.6](general-space.tex#L1663) | 基变换与三重伴随 | 修订 | 补平坦覆盖的二元自由基，说明为何在所有特征下都成立。 |
| [7.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1690) | [7.7](general-space.tex#L1693) | 全局函数的比较与忠实平坦下降 | 修订 | 从目标层中的唯一粘合推得下降映射的自然性。 |

### 第 8 章　代数值函子与自然标量

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [8.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1743) | [8.1](general-space.tex#L1746) | 固定取值与内部代数 | 沿用 | 限制自由代数构造的集合大小，避免把外层集合误作内层代数的生成族。 |
| [8.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1763) | [8.2](general-space.tex#L1766) | 广义点与逐点构造 | 沿用 | 把空指标余积与空笛卡尔积区分开，前者在此为底环。 |
| [8.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1798) | [8.3](general-space.tex#L1801) | 子代数、相容理想与商 | 沿用 | 检查扩张包含、商映射与逐点像。理想作为加法子函子处理。 |
| [8.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1820) | [8.4](general-space.tex#L1823) | 自然标量与扩张标量 | 沿用 | 删除重复的张量平方反例，改以恒等函子的两种自然标量检验余笛卡尔性。 |
| [8.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1847) | [8.5](general-space.tex#L1850) | 由一个泛元素分类结构映射 | 沿用 | 比较乘法系数得正交幂等元，再用中间二项式系数排除非素数幂和更高特征。 |
| [8.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1870) | [8.6](general-space.tex#L1873) | 复合、迭代与单子 | 沿用 | 核对复合、单位和乘法所在范畴，分别检查幂等与过滤条件。 |
| [8.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1893) | [8.7](general-space.tex#L1896) | 可表示性与几何变换 | 沿用 | 用逆向代数箭头读取余运算，区分底层可表与附加代数结构。 |

### 第 9 章　局部几何与消失理想

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [9.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1960) | [9.1](general-space.tex#L1963) | 覆盖、筛与局部成员关系 | 修订 | 主开族例限定为 Zariski 覆盖。用拉回和传递性证明覆盖筛的交仍覆盖。 |
| [9.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L1987) | [9.2](general-space.tex#L1990) | 广义点附近的开集、芽与无穷小邻域 | 沿用 | 局部环判据同时列出环境和子函子保持滤过余极限的假设。 |
| [9.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2014) | [9.3](general-space.tex#L2017) | 逐点交核与零元检测 | 修订 | 补幂零商覆盖的换基与复合，列出复合核的幂零指数上界。 |
| [9.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2043) | [9.4](general-space.tex#L2046) | 相容理想系统与三个闭包 | 沿用 | 仿射测试上由恒等点唯一决定只对严格系统作此断言。幂零根给出弱系统的反例。 |
| [9.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2076) | [9.5](general-space.tex#L2079) | 商环上的局部恢复判据 | 沿用 | 由全体商环点而非源点本身检验局部隶属，再回推严格相容性。 |
| [9.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2102) | [9.6](general-space.tex#L2105) | 四个例子分辨不同的障碍 | 沿用 | 对照变覆盖、开条件、全局函数与无穷小四种信息损失。 |
| [9.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2124) | [9.7](general-space.tex#L2127) | 层化、理想下降与闭包交换 | 沿用 | 检查理想下降、层化左正合性及交换闭包所需条件。 |
| [9.8](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2144) | [9.8](general-space.tex#L2147) | 反向构造：能够检测零元的最细拓扑 | 修订 | 澄清失败的是由所有共同核为零的筛直接构成覆盖的规则。 |

### 第 10 章　理想空间与自然运算

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [10.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2229) | [10.1](general-space.tex#L2232) | 闭子空间的分类对象 | 修订 | 右端已取反偏序，故方框所示是偏序同构。补理想到筛的自然性。 |
| [10.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2254) | [10.2](general-space.tex#L2257) | 运算、生成族与仿射测试 | 修订 | 分开固定生成元个数的像与所有有限生成理想的并。 |
| [10.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2277) | [10.3](general-space.tex#L2280) | 可表开子空间与两个截面 | 沿用 | 分开剩余域和任意测试环。对偶数环上的例子说明为什么需要后者。 |
| [10.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2293) | [10.4](general-space.tex#L2296) | 全局函数与概形值态射 | 沿用 | 用闭点逆像包含稠密开集补出特化论证。 |
| [10.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2315) | [10.5](general-space.tex#L2318) | 特征零域上的自然理想运算 | 修订 | 指出特征零域上主理想测试已恢复上集。 |
| [10.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2333) | [10.6](general-space.tex#L2336) | 闭子空间链与正特征的分歧 | 修订 | 重新证明引理 4B 与规范形唯一性，扩充为七小节。新增例子、受限测试及命题 4C。 |
| [10.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2454) | [10.7](general-space.tex#L2542) | 平方零扩张上的切函子 | 沿用 | 由平方零理想取垂直核及模商中的图，反向检查乘法封闭。 |
| [10.8](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2482) | [10.8](general-space.tex#L2570) | 形式邻域与仿射直线收缩 | 沿用 | 使用分类将两种邻域的系统闭包结论推广到任意域。截断多项式环检测最小总次数。 |
| [10.9](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2510) | [10.9](general-space.tex#L2598) | 平坦下降与朴素射影化 | 沿用 | 核对局部主理想的生成元差一个单位的条件及高维幺模轨道的层化。 |

### 第 11 章　朴素射影化与齐次方程

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [11.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2559) | [11.1](general-space.tex#L2647) | 朴素射影化与轨道商 | 修订 | 说明幺模向量生成同一条线时系数互逆，明确轨道映射结论的方向。 |
| [11.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2580) | [11.2](general-space.tex#L2668) | 齐次函数与射影闭子空间 | 沿用 | 明确由常数性推出的是从轨道商出发的映射分解。原锥本身可有非常值函数。 |
| [11.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2593) | [11.3](general-space.tex#L2681) | 齐次零点定理与通常射影空间 | 修订 | 指出单位理想的商环为零环，避免遗漏退化情形。 |
| [11.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2613) | [11.4](general-space.tex#L2701) | 射影态射的提升、分类与恢复 | 修订 | 区分万有点处的一个单位及其逐点特化。补同次组确实下降的逆向论证。 |

### 第 12 章　线性关联与高阶构造

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [12.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2669) | [12.1](general-space.tex#L2757) | 对象与测试范围 | 沿用 | 分别检验零轨道、自由生成线和局部直和因子之间的映射。 |
| [12.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2691) | [12.2](general-space.tex#L2779) | 固定子空间与一次零点闭包 | 修订 | 统一对偶数环术语，保留非约化测试分辨一次闭包的例子。 |
| [12.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2719) | [12.3](general-space.tex#L2807) | 变动子空间、对偶与经典构型 | 修订 | 写出 Pappus 两条交叉连线的方程并代入。 |
| [12.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2752) | [12.4](general-space.tex#L2840) | 交、联结与共线的退化 | 沿用 | 写出剩余域秩为零、矩阵仍有非零一阶子式的例子。 |
| [12.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2783) | [12.5](general-space.tex#L2871) | 从两束直线到有理正规曲线 | 修订 | 检验端点坐标片的参数比互逆，补局部逆的粘合步骤。 |
| [12.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2811) | [12.6](general-space.tex#L2899) | 投影、扫掠与高维线性化 | 修订 | 指明割线簇取几何点的张成并作 Zariski 闭包，允许不足指定数目的点。 |
| [12.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2831) | [12.7](general-space.tex#L2919) | 公共截线与行列式方程 | 沿用 | 把非幺模核向量的重复例子并入末段图子模计算。 |
| [12.8](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2852) | [12.8](general-space.tex#L2940) | 实际像、局部像与代数闭包 | 沿用 | 检验消元刻画闭包时的测试范围以及实际辅助解缺失的情形。 |
| [12.9](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2876) | [12.9](general-space.tex#L2964) | 底域、特征与维数的交叉分类 | 沿用 | 加上点数下界和无附加关联条件，避免把标架后的参数计数用于受约束构型。 |
| [12.10](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2897) | [12.10](general-space.tex#L2985) | 有限域上的检测、极值与恢复 | 沿用 | 检查评价核维数和弧的计数。核对偶特征核点处直线限制的平方计算。 |

### 第 13 章　相交、重数与参数退化

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [13.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2939) | [13.1](general-space.tex#L3027) | 公共点的泛性质 | 修订 | 截面范畴显记为 Sect(p)，与总范畴区分。 |
| [13.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2956) | [13.2](general-space.tex#L3044) | 在哪些测试对象上存在交点 | 沿用 | 统一代表函子的代数同态记号。 |
| [13.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L2979) | [13.3](general-space.tex#L3067) | 定义理想相加，消失理想如何恢复 | 沿用 | 用商代数检测理想和，检查非仿射时何处需要严格系统。 |
| [13.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3005) | [13.4](general-space.tex#L3093) | 相交与局部闭包 | 沿用 | 利用共同加细证明局部闭包保有限交，核对其余闭包的反例。 |
| [13.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3029) | [13.5](general-space.tex#L3117) | 期望维数与横截性 | 沿用 | 解释对角方程的微分为何来自切映射之差的对偶，再应用局部参数论证。 |
| [13.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3053) | [13.6](general-space.tex#L3141) | 高阶接触与相交重数 | 沿用 | 标明喷射测试使用了给定坐标，区分它与内在长度。 |
| [13.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3077) | [13.7](general-space.tex#L3165) | 参数族、判别轨迹与基变换 | 沿用 | 检验移动直线、判别条件和维数跳跃，区分特征相关的重根现象。 |
| [13.8](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3092) | [13.8](general-space.tex#L3180) | 射影相交与锥顶 | 沿用 | 在共同作用环境中证明稳定子集的交与商交换，处理锥顶及饱和。 |
| [13.9](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3107) | [13.9](general-space.tex#L3195) | 自相交与同调信息 | 沿用 | 核对 Tor 与正则序列，核对 Koszul 正次同调消失时长度等于交数的理由。 |
| [13.10](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3129) | [13.10](general-space.tex#L3217) | 计数与取值变换 | 修订 | 补孤立横截点贡献一的理由，明确局部参数与高阶同调的作用。 |

### 第 14 章　同伦截面与导出几何

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [14.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3181) | [14.1](general-space.tex#L3269) | 全局点与松保点态射 | 沿用 | 以第 3 章严格模型为起点，核对松比较的方向和二阶复合。 |
| [14.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3202) | [14.2](general-space.tex#L3290) | 从基对象恢复截面 | 沿用 | 改用节号回指严格切片定义，防止页码变化后失效。 |
| [14.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3229) | [14.3](general-space.tex#L3317) | 高阶态射与可变取值 | 沿用 | 修正充分条件被写作必要条件的问题。指向固定终对象的箭头给出反例。 |
| [14.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3253) | [14.4](general-space.tex#L3341) | 截断、重构与群上同调 | 沿用 | 收敛限定于同伦类型值。用周期分解复算循环群例的分支与环路。 |
| [14.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3279) | [14.5](general-space.tex#L3367) | 射影化的零轨道能看见什么 | 修订 | 说明一阶分裂只能保证半直积，二阶及以上用阿贝尔群得到直和。 |
| [14.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3308) | [14.6](general-space.tex#L3396) | 零点、相交与局部粘合 | 修订 | 强调给定自然零同伦时才能用路径平移给出所写等价。 |

### 附录 A　定义与记号速查

| v3 | v4 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [A.1](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3386) | [A.1](general-space.tex#L3474) | 空间与广义点 | 沿用 | 对照第 7 章的点、映射、像与拉回定义。 |
| [A.2](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3412) | [A.2](general-space.tex#L3500) | 函数与映射空间 | 沿用 | 同步自然变换记号及全局函数环的大小条件。 |
| [A.3](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3434) | [A.3](general-space.tex#L3522) | 方程与理想空间 | 沿用 | 与正文统一普通幂和 Frobenius 幂的零点记号。 |
| [A.4](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3460) | [A.4](general-space.tex#L3548) | 覆盖与局部成员关系 | 沿用 | 核对筛的方向、成员条件及零元检测。 |
| [A.5](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3486) | [A.5](general-space.tex#L3574) | 开闭浸入与三种几何闭包 | 沿用 | 按第 9 章检查三种闭包的比较与严格化。 |
| [A.6](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3514) | [A.6](general-space.tex#L3602) | 芽与无穷小结构 | 沿用 | 核对芽、喷射、平方零扩张及两类形式邻域。 |
| [A.7](https://github.com/iH-3/General-Space/blob/16dabf4c9978c933c9ce8228e45f0b51d4a14da6/reading/v3/general-space.tex#L3535) | [A.7](general-space.tex#L3623) | 朴素射影化与齐次方程 | 沿用 | 按标准坐标核对单位轨道、齐次权重与可逆商模。 |
