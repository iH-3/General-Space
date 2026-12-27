# v3 数学审校与复核记录

[阅读稿](general-space.pdf) · [源码](general-space.tex) · [v2 基线](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex) · [研究清单](RESEARCH.md)

本轮按同一章节目次对照正文 107 节与附录 7 节。下表中“修订”指正文表述或公式发生变化，“沿用”指保留原论证，并列出复核关注点。宏定义、导读和版式另行统一。这里的证明审读与小规模计算均未使用形式化证明器。对标准表示、下降、直化和相交定理核对适用范围，不对引入的全部外部理论重建证明。未作优先权调查。

## 先看四处会影响使用的修订

- **§5.6**　旧式在 $L\alpha$ 之后接 $\beta_H$，前者的目标是 $LK$，后者的源却是 $LH$。改为 $\beta_K\circ L\alpha=M\alpha\circ\beta_H$。原证明下一行实际已用到正确分量。
- **§7.3**　作为原基上的预层，纤维积在 $T$ 上的点含一条 $A\to T$。只有固定该结构映射，才可只记录方程的解。
- **§10.3**　剩余域只能确定零点的底层闭集。零截面拉回的概形结构由全部测试同态经商环分解的泛性质确定。
- **§14.3**　从起点恢复箭头的充分条件曾被写成必要条件。固定终点为终对象的箭头范畴也等价于起点范畴。

## B01 独立复查

[v2 证明](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2307) · [定理 4A](general-space.tex#L2362) · [数位分裂](general-space.tex#L2386) · [引理 4B](general-space.tex#L2409) · [有限性与唯一性](general-space.tex#L2437)

**结论**　v2 的有限表达结论成立。要求固定有限元数、底环是特征为素数的域、对所有代数同态按扩张理想严格自然。没有有限生成、无限域或先验保序假设。原词嵌入证明提供了足够的删项规则，但不能反过来用它刻画所有包含。v3 重新证明有限性，并给出唯一的不可再删的矩阵集合。

| 环节 | 核验依据 |
| --- | --- |
| 分次 | 比较两条到 Laurent 扩张的映射。扩张理想相同，商环中 Laurent 单项式线性独立。每个多项式只涉及有限个变量。 |
| 扩大生成族 | 把新变量置零的映射是满射，故扩张理想等于集合像。提升目标单项式并分离不含新变量的项。不能由旧变量的包含直接得出。 |
| 数位分裂 | 每个变量在第 h 位的选择次数小于 p，故不会进位。规定每个新变量的目标指数后，选择次数逐位唯一，系数为各位阶乘之积。 |
| 从泛环特化 | 用备用变量覆盖输入的生成族，分裂后的变量才能独立取值。反向允许多个变量使用同一元素。 |
| 包含的必要性 | 为左端每个因子使用互异变量。一个单项式落在单项式理想之和中，必有单个求和项的生成单项式整除它。对所有组须选同一个求和项。 |
| 充分性 | 从最大数位向下分配指数。剩余指数都是当前素数幂的倍数，逐层总量不等式足够。 |
| 有限性 | 一组中最高位有界则逐坐标抽子列，无界则取足以支配前一项总次数的高位。只对有限组依次抽取。 |
| 唯一性 | 相邻尾和之差恢复矩阵。两组极小项若给出同一运算，两次应用包含判据即得逐项相等。原始表达式允许重复和冗余，仍不唯一。 |
| 边界 | 核对常零、常单位、空组、有限域上元素立方的反例及无限生成输入。B02 的混合特征与 B03 的最小测试规模仍保留。 |

### 引理 4B 的有限核对

下列 Python 3 代码只依赖标准库。对每个素数列出 126 种单组指数多重集，逐对比较直接递归分配与尾和判据。实际执行共 47,628 对，无不一致。程序只测试单组的整除判据；任意组数、无限输入及唯一性由正文证明。

```python
from itertools import combinations_with_replacement as comb, product
from functools import lru_cache

@lru_cache(None)
def divides(a,b):
    if not b:
        return True
    # b 的最后一个因子可分配给任一指数足够大的变量
    for j,n in enumerate(a):
        if n>=b[-1]:
            rem=tuple(sorted(a[:j]+(n-b[-1],)+a[j+1:]))
            if divides(rem,b[:-1]):
                return True
    return False

for p in (2,3,5):
    levels=[1,p,p*p,p**3]
    rows=[w for n in range(6) for w in comb(levels,n)]
    def tails(w):
        return tuple(sum(x for x in w if x>=q) for q in levels)
    t={w:tails(w) for w in rows}
    for a,b in product(rows,repeat=2):
        order=all(x>=y for x,y in zip(t[a],t[b]))
        assert divides(a,b)==order,(p,a,b)
    print(p,len(rows),len(rows)**2)
    divides.cache_clear()
```

## 逐节位置及处理

### 第 1 章　索引系统与广义空间

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [1.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L162) | [1.1](general-space.tex#L207) | 索引系统与总范畴 | 沿用 | 用比较箭头的源和靶检验复合次序。检查截面相容律，说明其与单个纤维对象的差别。 |
| [1.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L183) | [1.2](general-space.tex#L228) | 沿基态射的两种分解 | 修订 | 唯一性指使提升三角形交换的垂直同构，并非对象间不存在其他同构。 |
| [1.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L214) | [1.3](general-space.tex#L259) | 典范截面、始终对象与极限 | 修订 | 标出转置前后的源靶，将拉回中的纤维分量与截面分开。 |
| [1.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L234) | [1.4](general-space.tex#L279) | 单态射与满态射的判据 | 修订 | 明确反例已撤去传递有右伴随的假设，避免与左伴随保持满态射矛盾。 |
| [1.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L256) | [1.5](general-space.tex#L301) | 子空间的分类与包含关系 | 沿用 | 不交并只分类集合。偏序还要沿唯一基因子拉回比较，核对指定子集例。 |
| [1.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L286) | [1.6](general-space.tex#L331) | 不同索引系统之间的态射 | 沿用 | 将一般箭头分成余笛卡尔与垂直两段，分别核对松自然性的单位和复合。 |
| [1.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L317) | [1.7](general-space.tex#L362) | 伪函子、代数例子与高阶形式 | 沿用 | 核对张量结合、环满态射及推出方块。高阶对应取映射空间的同伦纤维。 |

### 第 2 章　子空间、像、商与正合性

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [2.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L378) | [2.1](general-space.tex#L423) | 基本假设与子空间 | 修订 | 由对角判据解释有限极限函子保持单态射。 |
| [2.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L396) | [2.2](general-space.tex#L441) | 直接像、任意交与并 | 沿用 | 直接像取转置的像。任意交并另需所列格条件，不能由有限极限单独推出。 |
| [2.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L427) | [2.3](general-space.tex#L472) | 像分解与强商空间 | 沿用 | 先分解基，再分解转置。正交方块经伴随还原，进一步取商按核对包含检验。 |
| [2.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L451) | [2.4](general-space.tex#L496) | 正则商的检验与三条直线 | 沿用 | 按指标对计算三条线的交，两个核对箭头相等，平面投影的核却非零。 |
| [2.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L474) | [2.5](general-space.tex#L519) | 总范畴正则性的纤维判据 | 修订 | 写明对哪两个核对投影使用满态射消去，避免预设正则满态射可复合。 |
| [2.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L497) | [2.6](general-space.tex#L542) | 内部等价关系与有效商 | 修订 | 标明基关系单性的来源，区分两个方向所需的假设。 |
| [2.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L523) | [2.7](general-space.tex#L568) | 两个反例与偏序基的完整判据 | 修订 | 补出分解的第二段为什么仍在同一纤维中。 |
| [2.8](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L537) | [2.8](general-space.tex#L582) | 随环变化的模与箭头范畴 | 修订 | 澄清环和模是两类底层对象，正合性由逐分量下降直接证明。 |

### 第 3 章　全局点与松保点态射

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [3.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L591) | [3.1](general-space.tex#L636) | 全局点与态射范畴 | 沿用 | 明确严格终对象。用逗号范畴逐项核对二阶三角形和离散纤维化。 |
| [3.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L611) | [3.2](general-space.tex#L656) | 纤维、传递与两种分解 | 沿用 | 固定基箭头再看比较胞腔，反向传递需要相应右伴随。 |
| [3.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L635) | [3.3](general-space.tex#L680) | 伴随、等价与对称性 | 修订 | 短正合列使用严格自同构群，未对二阶同构取商。 |
| [3.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L662) | [3.4](general-space.tex#L707) | 终对象、乘积与相交 | 沿用 | 以全局点为测试恢复表示对象，核对预合成下的自然性检验。 |
| [3.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L683) | [3.5](general-space.tex#L728) | 单态射与子空间 | 沿用 | 核对余积测试如何检出基单性，以及缺少测试对象时的反例。 |
| [3.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L706) | [3.6](general-space.tex#L751) | 固定系统中的判据与高阶形式 | 沿用 | 固定取值和改变取值的消去条件分开。高阶版本需另给松余切片模型。 |

### 第 4 章　极限的提升与完备性障碍

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [4.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L763) | [4.1](general-space.tex#L808) | 一个全局点带来的限制 | 沿用 | 从终对象出发的两条不同箭头无等化锥，始对象也会迫使这些箭头相等。 |
| [4.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L785) | [4.2](general-space.tex#L830) | 完备性与余完备性的判据 | 沿用 | 离散时化为普通余切片。极限逐底层取，余极限需添加共同起点，含空图。 |
| [4.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L816) | [4.3](general-space.tex#L861) | 任意乘积与不存在的二元余积 | 沿用 | 逐分量检验严格乘积。区分纤维中的余积和总余积。 |
| [4.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L843) | [4.4](general-space.tex#L888) | 沿底层极限提升的可表性判据 | 修订 | 把等化子和拉回公式中对象的一部分统一称为纤维分量。 |
| [4.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L870) | [4.5](general-space.tex#L915) | 余极限与更一般的索引范畴 | 修订 | 明确候选余锥的分量及全局点特例对严格终对象的依赖。 |
| [4.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L896) | [4.6](general-space.tex#L941) | 模、截面与高阶极限 | 沿用 | 检查模的限制标量、截面的逐点假设及同伦相容锥的适用范围。 |

### 第 5 章　截面范畴与系统变换

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [5.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L948) | [5.1](general-space.tex#L993) | 固定取值与广义点 | 沿用 | 按两个变量核对广义点的变性。改为各求值图表存在相应极限时逐点构造。 |
| [5.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L969) | [5.2](general-space.tex#L1014) | 一般取值系统与截面 | 沿用 | 检查收缩图等式。始对象只恢复余笛卡尔截面，一般截面可有额外数据。 |
| [5.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1000) | [5.3](general-space.tex#L1045) | 不同取值系统之间的态射 | 沿用 | 核对系统函子在基上严格交换，比较自然变换各分量垂直。 |
| [5.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1033) | [5.4](general-space.tex#L1078) | 总范畴与态射分解 | 沿用 | 核对两级换基及标准分解，区分换代数和换系统。 |
| [5.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1062) | [5.5](general-space.tex#L1107) | 消去律、伴随与共同取值 | 修订 | 补明行走箭头测试可用的原因。此处系统允许任意到基的函子。 |
| [5.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1085) | [5.6](general-space.tex#L1130) | 二阶态射与多项式律 | 修订 | 改正横向复合的下标。展示两种复合次序并核对自然性。注明除幂表示的出处。 |
| [5.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1110) | [5.7](general-space.tex#L1160) | 理想、商代数与零点闭包 | 修订 | 系统变换还须保持所用的交，只有有限极限时不能直接推及无限方程族。 |
| [5.8](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1133) | [5.8](general-space.tex#L1183) | 射影化保留了哪些信息 | 沿用 | 逐点检验稳定子及次数，区分轨道集、作用群胚与叠化。 |
| [5.9](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1154) | [5.9](general-space.tex#L1204) | 切片中的带基点对象 | 沿用 | 在切片中展开全局点和松比较，核对其与截面定义一致。 |
| [5.10](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1174) | [5.10](general-space.tex#L1224) | 收缩图、幂等分裂与结构函子 | 修订 | 反例比较严格纤维，避免将其理解为同伦纤维。 |

### 第 6 章　从基箭头到截面分类

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [6.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1230) | [6.1](general-space.tex#L1280) | 从截面到普通函子 | 沿用 | 例 1–3 检验恒等系统、乘积系统与常值截面。 |
| [6.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1249) | [6.2](general-space.tex#L1299) | 基范畴中有多少箭头 | 沿用 | 例 4–7 对照单对象、离散、单箭头及偏序基的相容条件。 |
| [6.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1276) | [6.3](general-space.tex#L1326) | 群作用、群表示与分裂 | 沿用 | 例 8–10 检查群作用、表示与扩张分裂，区分截面与同构类。 |
| [6.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1301) | [6.4](general-space.tex#L1351) | 开集、模层与平行移动 | 沿用 | 例 11–14 检查限制方向及路径反演，保留局部系统对应所需的局部条件。 |
| [6.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1323) | [6.5](general-space.tex#L1373) | 交换代数与仿射开集 | 沿用 | 例 15–19 检查扩标量及局部化，区分余笛卡尔与一般比较。 |
| [6.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1350) | [6.6](general-space.tex#L1400) | 线性映射决定哪些关联得以保持 | 沿用 | 例 20–23 用非单射检验相关性、零轨道和秩变化，用全体线性映射检验刚性。 |
| [6.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1369) | [6.7](general-space.tex#L1419) | 从基范畴自身出发 | 沿用 | 例 24–26 核对可表函子的方差、箭头投影与子对象的两个传递方向。 |
| [6.8](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1398) | [6.8](general-space.tex#L1448) | 以广义空间为基的函子 | 修订 | 补交核沿后续换环仍满足包含的证明。 |
| [6.9](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1432) | [6.9](general-space.tex#L1482) | 截面的存在、分类、恢复、延拓与刚性 | 沿用 | 分别检验存在、唯一和延拓。核对两端点延拓到单箭头的例子。 |

### 第 7 章　点函子与仿射测试

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [7.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1493) | [7.1](general-space.tex#L1543) | 广义点与万有元 | 沿用 | 用恒等测试恢复万有元，检查模结构所需线性条件。 |
| [7.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1513) | [7.2](general-space.tex#L1563) | 仿射生成、映射空间与仿射化 | 沿用 | 区别自然变换集与内部映射对象。限制仿射化的测试范围，核对余极限指标的反向。 |
| [7.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1537) | [7.3](general-space.tex#L1587) | 态射、纤维与无穷小结构 | 修订 | 区分原基上的带结构映射的点和给定代数结构后的纤维。补像保持拉回的逐点理由。 |
| [7.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1561) | [7.4](general-space.tex#L1611) | 全局方程与相对零点闭包 | 修订 | 使用商同态作见证之前限定商代数的大小。 |
| [7.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1585) | [7.5](general-space.tex#L1635) | 在每个仿射测试空间上恢复理想 | 沿用 | 由商映射检测定义理想，反向用严格扩张等式验证每个拉回可表。 |
| [7.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1610) | [7.6](general-space.tex#L1660) | 基变换与三重伴随 | 修订 | 仿射基变换的右端也写成点函子，避免混同概形与预层。 |
| [7.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1640) | [7.7](general-space.tex#L1690) | 全局函数的比较与忠实平坦下降 | 修订 | 把比较映射推广至模变量再取直和因子。区分预层余极限和仿射范畴余极限。 |

### 第 8 章　代数值函子与自然标量

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [8.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1693) | [8.1](general-space.tex#L1743) | 固定取值与内部代数 | 修订 | 限制自由代数构造的集合大小，避免把外层集合误作内层代数的生成族。 |
| [8.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1713) | [8.2](general-space.tex#L1763) | 广义点与逐点构造 | 修订 | 把空指标余积与空笛卡尔积区分开，前者在此为底环。 |
| [8.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1748) | [8.3](general-space.tex#L1798) | 子代数、相容理想与商 | 沿用 | 检查扩张包含、商映射与逐点像。理想作为加法子函子处理。 |
| [8.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1770) | [8.4](general-space.tex#L1820) | 自然标量与扩张标量 | 修订 | 删除重复的张量平方反例，改以恒等函子的两种自然标量检验余笛卡尔性。 |
| [8.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1797) | [8.5](general-space.tex#L1847) | 由一个泛元素分类结构映射 | 沿用 | 比较乘法系数得正交幂等元，再用中间二项式系数排除非素数幂和更高特征。 |
| [8.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1820) | [8.6](general-space.tex#L1870) | 复合、迭代与单子 | 沿用 | 核对复合、单位和乘法所在范畴，分别检查幂等与过滤条件。 |
| [8.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1843) | [8.7](general-space.tex#L1893) | 可表示性与几何变换 | 沿用 | 用逆向代数箭头读取余运算，区分底层可表与附加代数结构。 |

### 第 9 章　局部几何与消失理想

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [9.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1910) | [9.1](general-space.tex#L1960) | 覆盖、筛与局部成员关系 | 沿用 | 检验成员筛沿基变换拉回及局部闭包幂等性。核对主开覆盖换环计算。 |
| [9.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1937) | [9.2](general-space.tex#L1987) | 广义点附近的开集、芽与无穷小邻域 | 修订 | 局部环判据同时列出环境和子函子保持滤过余极限的假设。 |
| [9.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1964) | [9.3](general-space.tex#L2014) | 逐点交核与零元检测 | 沿用 | 分别检查零元检测的充分性和由覆盖筛反推必要性的论证。 |
| [9.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L1993) | [9.4](general-space.tex#L2043) | 相容理想系统与三个闭包 | 修订 | 仿射测试上由恒等点唯一决定只对严格系统作此断言。幂零根给出弱系统的反例。 |
| [9.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2026) | [9.5](general-space.tex#L2076) | 商环上的局部恢复判据 | 沿用 | 由全体商环点而非源点本身检验局部隶属，再回推严格相容性。 |
| [9.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2052) | [9.6](general-space.tex#L2102) | 四个例子分辨不同的障碍 | 沿用 | 对照变覆盖、开条件、全局函数与无穷小四种信息损失。 |
| [9.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2074) | [9.7](general-space.tex#L2124) | 层化、理想下降与闭包交换 | 沿用 | 检查理想下降、层化左正合性及交换闭包所需条件。 |
| [9.8](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2094) | [9.8](general-space.tex#L2144) | 反向构造：能够检测零元的最细拓扑 | 沿用 | 验证筛的任意基变换与传递性。单次共同核为零不足以充当覆盖。 |

### 第 10 章　理想空间与自然运算

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [10.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2179) | [10.1](general-space.tex#L2229) | 闭子空间的分类对象 | 沿用 | 从严格理想系统到零点，再用万有商取回原系统。 |
| [10.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2204) | [10.2](general-space.tex#L2254) | 运算、生成族与仿射测试 | 修订 | 要求换元为底环代数自同构。任意环自同构未必属于测试范畴。 |
| [10.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2227) | [10.3](general-space.tex#L2277) | 可表开子空间与两个截面 | 修订 | 分开剩余域和任意测试环。对偶数环上的例子说明为什么需要后者。 |
| [10.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2243) | [10.4](general-space.tex#L2293) | 全局函数与概形值态射 | 修订 | 用闭点逆像包含稠密开集补出特化论证。 |
| [10.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2265) | [10.5](general-space.tex#L2315) | 特征零域上的自然理想运算 | 沿用 | 在有限变量支撑上反演 Vandermonde，再投影到每组一变量确定唯一上集。 |
| [10.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2283) | [10.6](general-space.tex#L2333) | 闭子空间链与正特征的分歧 | 修订 | 重写 B01，新增引理 4B 和唯一性。统一自然数、普通幂零点、Frobenius 零点的符号。 |
| [10.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2346) | [10.7](general-space.tex#L2454) | 平方零扩张上的切函子 | 沿用 | 由平方零理想取垂直核及模商中的图，反向检查乘法封闭。 |
| [10.8](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2374) | [10.8](general-space.tex#L2482) | 形式邻域与仿射直线收缩 | 修订 | 使用分类将两种邻域的系统闭包结论推广到任意域。截断多项式环检测最小总次数。 |
| [10.9](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2402) | [10.9](general-space.tex#L2510) | 平坦下降与朴素射影化 | 沿用 | 核对局部主理想的生成元差一个单位的条件及高维幺模轨道的层化。 |

### 第 11 章　朴素射影化与齐次方程

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [11.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2451) | [11.1](general-space.tex#L2559) | 朴素射影化与轨道商 | 沿用 | 按单位作用的轨道验证商泛性质。核对线包含对偶满射的源、靶与生成元。 |
| [11.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2472) | [11.2](general-space.tex#L2580) | 齐次函数与射影闭子空间 | 修订 | 明确由常数性推出的是从轨道商出发的映射分解。原锥本身可有非常值函数。 |
| [11.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2485) | [11.3](general-space.tex#L2593) | 齐次零点定理与通常射影空间 | 沿用 | 用齐次商环检测原理想，比较饱和；核对局部等价例中非零幂零项。 |
| [11.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2505) | [11.4](general-space.tex#L2613) | 射影态射的提升、分类与恢复 | 沿用 | 在整环上比较 Laurent 多项式两端次数，再用复合次数证明可逆态射为一次。保留含幂零元的边界。 |

### 第 12 章　线性关联与高阶构造

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [12.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2561) | [12.1](general-space.tex#L2669) | 对象与测试范围 | 沿用 | 分别检验零轨道、自由生成线和局部直和因子之间的映射。 |
| [12.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2583) | [12.2](general-space.tex#L2691) | 固定子空间与一次零点闭包 | 沿用 | 固定子空间由线性形式截出，核对一次闭包在扩域后的意义。 |
| [12.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2611) | [12.3](general-space.tex#L2719) | 变动子空间、对偶与经典构型 | 沿用 | 检查关联条件和对偶方向，按坐标代入 Desargues 与 Pappus 构型。 |
| [12.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2644) | [12.4](general-space.tex#L2752) | 交、联结与共线的退化 | 修订 | 写出剩余域秩为零、矩阵仍有非零一阶子式的例子。 |
| [12.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2675) | [12.5](general-space.tex#L2783) | 从两束直线到有理正规曲线 | 修订 | 补行列式方程到非零参数的反向推导，限于域值点。 |
| [12.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2703) | [12.6](general-space.tex#L2811) | 投影、扫掠与高维线性化 | 沿用 | 无公共零点按几何点解释。核对三次卷轴由秩一矩阵反向求参数的步骤。 |
| [12.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2723) | [12.7](general-space.tex#L2831) | 公共截线与行列式方程 | 修订 | 把非幺模核向量的重复例子并入末段图子模计算。 |
| [12.8](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2744) | [12.8](general-space.tex#L2852) | 实际像、局部像与代数闭包 | 沿用 | 检验消元刻画闭包时的测试范围以及实际辅助解缺失的情形。 |
| [12.9](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2768) | [12.9](general-space.tex#L2876) | 底域、特征与维数的交叉分类 | 修订 | 加上点数下界和无附加关联条件，避免把标架后的参数计数用于受约束构型。 |
| [12.10](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2789) | [12.10](general-space.tex#L2897) | 有限域上的检测、极值与恢复 | 沿用 | 检查评价核维数和弧的计数。核对偶特征核点处直线限制的平方计算。 |

### 第 13 章　相交、重数与参数退化

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [13.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2831) | [13.1](general-space.tex#L2939) | 公共点的泛性质 | 沿用 | 展开纤维积的两个投影与唯一因子，区分公共点和附带见证的解。 |
| [13.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2848) | [13.2](general-space.tex#L2956) | 在哪些测试对象上存在交点 | 修订 | 统一代表函子的代数同态记号。 |
| [13.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2871) | [13.3](general-space.tex#L2979) | 定义理想相加，消失理想如何恢复 | 沿用 | 用商代数检测理想和，检查非仿射时何处需要严格系统。 |
| [13.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2897) | [13.4](general-space.tex#L3005) | 相交与局部闭包 | 沿用 | 利用共同加细证明局部闭包保有限交，核对其余闭包的反例。 |
| [13.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2921) | [13.5](general-space.tex#L3029) | 期望维数与横截性 | 修订 | 解释对角方程的微分为何来自切映射之差的对偶，再应用局部参数论证。 |
| [13.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2945) | [13.6](general-space.tex#L3053) | 高阶接触与相交重数 | 修订 | 标明喷射测试使用了给定坐标，区分它与内在长度。 |
| [13.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2969) | [13.7](general-space.tex#L3077) | 参数族、判别轨迹与基变换 | 沿用 | 检验移动直线、判别条件和维数跳跃，区分特征相关的重根现象。 |
| [13.8](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2984) | [13.8](general-space.tex#L3092) | 射影相交与锥顶 | 沿用 | 在共同作用环境中证明稳定子集的交与商交换，处理锥顶及饱和。 |
| [13.9](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L2999) | [13.9](general-space.tex#L3107) | 自相交与同调信息 | 沿用 | 核对 Tor 与正则序列，核对 Koszul 正次同调消失时长度等于交数的理由。 |
| [13.10](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3021) | [13.10](general-space.tex#L3129) | 计数与取值变换 | 修订 | 标明从代数闭域转到一般域的步骤，再计入闭点剩余域次数。 |

### 第 14 章　同伦截面与导出几何

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [14.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3073) | [14.1](general-space.tex#L3181) | 全局点与松保点态射 | 沿用 | 以第 3 章严格模型为起点，核对松比较的方向和二阶复合。 |
| [14.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3094) | [14.2](general-space.tex#L3202) | 从基对象恢复截面 | 修订 | 改用节号回指严格切片定义，防止页码变化后失效。 |
| [14.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3121) | [14.3](general-space.tex#L3229) | 高阶态射与可变取值 | 修订 | 修正充分条件被写作必要条件的问题。指向固定终对象的箭头给出反例。 |
| [14.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3145) | [14.4](general-space.tex#L3253) | 截断、重构与群上同调 | 沿用 | 收敛限定于同伦类型值。用周期分解复算循环群例的分支与环路。 |
| [14.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3171) | [14.5](general-space.tex#L3279) | 射影化的零轨道能看见什么 | 修订 | 说明普通环对应的基环谱，补纤维搬移如何决定半直积作用。 |
| [14.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3200) | [14.6](general-space.tex#L3308) | 零点、相交与局部粘合 | 修订 | 明确由预拓扑覆盖族检验下降时对纤维积的假设。 |

### 附录 A　定义与记号速查

| v2 | v3 | 节名 | 处理 | 核验要点 |
| --- | --- | --- | --- | --- |
| [A.1](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3278) | [A.1](general-space.tex#L3386) | 空间与广义点 | 沿用 | 对照第 7 章的点、映射、像与拉回定义。 |
| [A.2](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3304) | [A.2](general-space.tex#L3412) | 函数与映射空间 | 沿用 | 同步自然变换记号及全局函数环的大小条件。 |
| [A.3](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3326) | [A.3](general-space.tex#L3434) | 方程与理想空间 | 修订 | 与正文统一普通幂和 Frobenius 幂的零点记号。 |
| [A.4](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3352) | [A.4](general-space.tex#L3460) | 覆盖与局部成员关系 | 沿用 | 核对筛的方向、成员条件及零元检测。 |
| [A.5](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3378) | [A.5](general-space.tex#L3486) | 开闭浸入与三种几何闭包 | 沿用 | 按第 9 章检查三种闭包的比较与严格化。 |
| [A.6](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3406) | [A.6](general-space.tex#L3514) | 芽与无穷小结构 | 沿用 | 核对芽、喷射、平方零扩张及两类形式邻域。 |
| [A.7](https://github.com/iH-3/General-Space/blob/19f05d4fe1907212daf655eff422787f9b0765ed/reading/v2/general-space.tex#L3427) | [A.7](general-space.tex#L3535) | 朴素射影化与齐次方程 | 沿用 | 按标准坐标核对单位轨道、齐次权重与可逆商模。 |
