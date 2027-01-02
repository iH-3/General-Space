# 广义空间研究问题总表

[v5 分卷](reading/v5/README.md) · [本轮审计](reading/v5/AUDIT.md) · [逐题记录](research/records.md) · [修订记录与维护方法](research/README.md) · [v4 历史纲领](reading/v4/RESEARCH.md) · [v4 逐节审校](reading/v4/AUDIT.md) · [研究结果与修复方案](research/REPAIRS.md)

这里跟踪项目内的研究结论与尚未完成的任务。点击题号可查看问题范围、证明或反例出处、剩余工作与相关题。旧版 A01–F07 保留原编号。纯净映射讨论中的 **A、B、C、D** 分别对应 [G04](research/records.md#g04)、[H01](research/records.md#h01)、[I01](research/records.md#i01)、[I05](research/records.md#i05)。

**已证** 表示题述范围内有证明。**反例** 表示原命题已被否定，修正命题另列。**部分** 表示原目标尚有明确缺口。**待研究** 表示尚未记录足以回答题述目标的结果。这些状态只描述仓库进度，不判断文献优先权。分支与总题分别跟踪，不把条目数换算为理论完成率。

## 问题之间的关系

以下各图只画出主要推导和应用。虚线表示启发或继续追问，不表示已推出结论。

**本次总稿中的判据与边界**

- [A04](research/records.md#a04) 在有限生成图上求最大严格系统，[A05](research/records.md#a05) 在生成点上检验商环点的局部隶属。[A07](research/records.md#a07) 量化所有子函子，以共同核为零的族和严格系统的全局生成性给出统一判据。
- [F05](research/records.md#f05) 使用 [F08](research/records.md#f08) 的跨纤维比较。总格分配律要检验额外的底项，单独要求基和纤维都分配还不够。改变整个系统时的像分解仍见 [F07](research/records.md#f07)。
- [B07](research/records.md#b07) 补足指定降秩箭头的例子。[C11](research/records.md#c11) 以双数环区分外积方程与公共点。[K24](research/records.md#k24) 用保交换化的中心局部化排除“有限表示加分离就足够”的猜想。

**理想运算与轨道态射**

```mermaid
flowchart TD
  B01["B01 正特征域"] -.-> B02["B02 一般底环上的分类"]
  B10["B10 平方零方向"] -.-> B04["B04 任意阶理想提升"]
  B02 --> B03["B03 有限测试与恢复"]
  B02 --> B15["B15 基本幂运算"]
  B03 --> B17["B17 受限运算的延拓"]
  B02 --> B19["B19 已知双边次数界"]
  B17 --> B20["B20 可数泛输入"]
  C01["C01 分片齐次代表"] --> C22["C22 有限生成源模"]
  B02 --> C22
  C22 --> C23["C23 一般提升障碍"]
  C22 --> C24["C24 截断检测"]
```

**轨道同构与模的恢复**

```mermaid
flowchart TD
  C14["C14 一阶测试"] --> C02["C02 轨道同构的线性提升"]
  C14 --> C15["C15 作用群胚恢复"]
  C14 --> C16["C16 带标记与无标记分类"]
  C16 --> C17["C17 保持轨道的函子"]
  C13["C13 不可数生成反例"] --> C18["C18 实现与嵌入"]
  C16 --> C18
  C18 --> C19["C19 重数与子群"]
  C19 --> C20["C20 实现数"]
  C20 -.-> C21["C21 固定生成元数"]
```

**射影化的下降与额外数据**

```mermaid
flowchart TD
  C03["C03 轨道层"] --> C25["C25 全局提升"]
  C03 -.-> C29["C29 任意模的轨道集合层化"]
  A16["A16 子模下降"] --> C29
  C03 --> I03["I03 可表开子层"]
  C25 --> I04["I04 截面与除子"]
  C15["C15 单位作用群胚"] -.-> C26["C26 商栈态射"]
  C26 --> C27["C27 由标记恢复模"]
  C26 --> C28["C28 实现旧轨道态射"]
  C23["C23 全局提升障碍"] --> C28
  C26 --> B18["B18 齐次态射的坐标理想"]
```

**闭浸入与纯净生成性**

```mermaid
flowchart TD
  A09["A09 商环恢复与闭子空间"] --> G05["G05 交核严格相容判据"]
  A09 -.-> A01["A01 有限局部测试"]
  D04["D04 单参数喷射"] -->|孤立交次数界| A01
  A09 -.-> A02["A02 全局理想与饱和"]
  A10["A10 无限余积反例"] -.-> A03["A03 仿射化与换环"]
  A02 -.-> A03
  A12["A12 零元检测拓扑"] --> G06["G06 饱和条件下的闭浸入"]
  G05 --> G06
  G06 --> G07["G07 普遍纯净分解"]
  A12 --> A15["A15 有限覆盖的刻画"]
  A15 --> A16["A16 子模下降"]
  A16 -.-> A19["A19 无限覆盖的逆向反例"]
  A15 -.-> E12["E12 无界导出模有效下降"]
  A15 --> A20["A20 仿射可表性"]
  A20 --> A21["A21 不变仿射开判据"]
  A06["A06 检测不足以下降"] -.-> G07
  G06 --> H02["H02 闭子空间上的遗传性"]
  G09["G09 局部循环模"] --> G10["G10 相对纯净算子"]
  G10 --> G11["G11 自然右伴随"]
  G10 --> H01["H01 纯净生成与分离"]
  H01 --> H02
  H01 --> H03["H03 拟紧概形覆盖判据"]
  H04["H04 局部主理想延拓"] --> H03
  H03 --> H05["H05 整概形与丰沛族"]
  H05 --> H10["H10 非整情形的反例与最小维数"]
  H03 -.-> H09["H09 非概形的覆盖检验"]
```

[原稿 63](raw/63-picard-lifting/picard-lifting.pdf) 回答 [H10](research/records.md#h10)。第 3–4 节给出纯净生成却没有丰沛线丛族的既约曲面；第 5–8 节在不可约情形把两个互不相容的次数条件分开处理。两类反例的维数都已最小。

**参数化广义空间族**

```mermaid
flowchart TD
  J01["J01 广义纤维重构"] --> J02["J02 嵌入族分类"]
  J02 --> D02["D02 包含与重合子函子"]
  D09["D09 重数与退化"] -.-> D01["D01 维数跳跃与参数方程"]
  D02 -.-> D01
  D01 -->|零维纤维检验| D07["D07 总交数与无穷远贡献"]
  D11["D11 射影交与锥顶"] -.-> D07
  D10["D10 相切与正次 Tor"] -.-> D06["D06 外幂公式与整体分裂"]
  D06 -.-> E02["E02 高阶零点恢复关系"]
  E11["E11 指定零同伦"] --> E02
  J02 -.-> D06
  C11["C11 保留关联对象"] --> C05["C05 恢复见证"]
  C11 -->|超平面束| C06["C06 线性作图复杂度"]
  J02 --> J05["J05 有效参数可表性"]
  C05 -->|分离概形投影的截面| J05
  J02 --> J09["J09 判定嵌入族常值"]
  A01["A01 有限局部测试"] -->|最小指数| J09
  D04["D04 单参数喷射"] -.-> J09
  A01 -->|控制选点域| C07["C07 有限域检测"]
  C12["C12 齐次取值"] --> C07
  C05 -.-> C07
  J02 --> J10["J10 成员交比下降"]
  J10 -.-> J08["J08 内蕴交比"]
  J08 -->|双邻域恢复射影束| J07["J07 保关联自同构"]
```

[原稿 57](raw/57-family-jets/family-jets.pdf) 区分 [J09](research/records.md#j09) 的三种测试。正规参数上的概形分类映射见第 2–3 节；直接由方程给出的闭族见第 4–7 节；任意子函子见第 8–9 节。

[原稿 58](raw/58-witness-recovery/witness-recovery.pdf) 给出 [C05](research/records.md#c05) 的唯一性和相容选择判据。若只关心有效参数是否可表，见 [J05](research/records.md#j05)；第 7 节的反例说明可表不保证有自然选择。

[原稿 59](raw/59-finite-detection/finite-detection.pdf) 回答 [C07](research/records.md#c07)。比较实际像时，所有有限环都可能不够；比较闭方程组与齐次式取值时，分别见第 5 节和第 6–8 节。

[原稿 60](raw/60-pencils/pencils.pdf) 回答 [J08](research/records.md#j08)：一般成员函子的两图判据见第 12 节，完整与不完整截线的区别见第 6、11 节。同秩邻接恢复射影束后，第 7–10 节处理 [J07](research/records.md#j07) 的射影情形。

[原稿 62](raw/62-linear-constructions/linear-constructions.pdf) 给出 [C06](research/records.md#c06) 的作图上下界。从第 1 页的五步作图读起；第 4–6 节计算公式步数与并行深度，第 7–9 节讨论复用中间结果能节省多少步。

若输入和目标的相对位置不能改，接读[原稿 66](raw/66-conic-cost/conic-cost.pdf)。第 2 节判定五步图是否退化，第 3–6 节把指定参数的圆锥曲线分为五、六、七、八步四档，第 7 节比较扩域前后的最优步数。

**实射影曲线的无穷小关联**

```mermaid
flowchart TD
  C30["C30 光滑参数与有限商"] --> C31["C31 接触与密切对偶"]
  C30 --> C32["C32 整体凸性"]
  C31 -->|多点同时接触| C32
  C32 -->|密切超平面| C33["C33 凸曲线的闭路类型"]
  C31 -->|高次方程的零化子| C34["C34 张成维数不足以恢复曲线"]
  C32 -.-> C34
  C32 --> C35["C35 固定四点的 Pascal 检验"]
  C33 -->|一周符号| C35
  C34 -.-> C36["C36 闭凸曲线的全次数秩反例"]
  C36 --> C37["C37 一个带标记的交比"]
  C35 -.-> C37
  C36 --> C38["C38 二点测试校准标记"]
  C38 -->|消除标记歧义| C37
  C38 -->|六重接触点| C39["C39 五点恢复三次曲线"]
  C31 -->|嵌入喷射| C40["C40 已知接触圆锥曲线的混合恢复"]
  C39 -.-> C40
```

[原稿 67](raw/67-real-projective-curves/real-projective-curves.pdf) 用割线的极限引入[有限参数子空间](research/records.md#c30)。第 4–5 节证明[密切对偶恢复](research/records.md#c31)，第 6–8 节由[整体凸性](research/records.md#c32)读出[闭路的奇偶性](research/records.md#c33)。第 9–10 节对照高次接触的方程空间与[只记维数的反例](research/records.md#c34)。

[原稿 68](raw/68-oval-ranks/oval-ranks.pdf) 第 2–3 节从[固定四点的 Pascal 检验](research/records.md#c35)读起。第 4–5 节说明[全部带标记的秩仍会遗漏闭凸曲线的模参数](research/records.md#c36)，第 6 节给出[平面模型的交比恢复公式](research/records.md#c37)。第 7–8 节的有理反例不依赖椭圆曲线。

[原稿 69](raw/69-sextactic-points/sextactic-points.pdf) 第 2–3 节证明[二点测试校准与最优误差界](research/records.md#c38)。第 4–6 节改用[五点的实际位置](research/records.md#c39)，恢复三次曲线的射影等价类，并区分原平面内的一解和五解。

[原稿 70](raw/70-mixed-contact/mixed-contact.pdf) 讨论[带标记的圆锥曲线与普通点、喷射的混合恢复](research/records.md#c40)。第 2 节直接解一次方程，第 3–4 节区分方程唯一与射影等价类唯一。

**广义空间的局部几何与无穷小结构**

```mermaid
flowchart TD
  A08["A08 仿射测试"] --> A22["A22 局部环化空间与泛性质"]
  A22 --> A23["A23 层化不变性"]
  A15["A15 有限纯净覆盖"] --> A23
  A22 --> A27["A27 同一实现与不同接触重数"]
  C29["C29 局部主理想层"] --> A27
  A27 -.-> A28["A28 恢复映射"]
  A27 -.-> D14["D14 保持曲线拉回的条件"]
  A09["A09 严格理想系统"] --> A24["A24 没有闭结构的闭集"]
  A24 -.-> A29["A29 同根理想的相容选择"]
  A25["A25 切模与提升"] --> A26["A26 余切模存在判据"]
  A26 -.-> A30["A30 维数与正则性"]
```

[原稿 72](raw/72-geometric-realization/geometric-realization.pdf) 第 3–6 节证明[几何实现的泛性质](research/records.md#a22)与[层化不变性](research/records.md#a23)。第 9–12 节区分[切方向的线性](research/records.md#a25)、[余切模存在](research/records.md#a26)和[接触重数的保持](research/records.md#a27)。另追问[截面能否给出闭浸入](research/records.md#c44)与[曲线测试需要多厚的系数环](research/records.md#d15)。

**一般曲线的接触与恢复**

```mermaid
flowchart TD
  A15["A15 纯净拓扑"] -->|成员资格下降| D13["D13 分歧换参与接触重数"]
  D12["D12 相容弧与幂级数点"] -.-> D13
  C31["C31 实密切对偶"] -.-> C41["C41 正特征对偶判据"]
  C32["C32 实射影凸性"] -.-> C42["C42 所有几何有限子空间"]
  C40["C40 三次曲线混合恢复"] -.-> C43["C43 平面方程的剩余插值"]
```

[原稿 71](raw/71-general-curves/general-curves.pdf) 第 2–4 节区分[相容弧](research/records.md#d12)与幂级数点，计算[分歧换参的精确重数和误差界](research/records.md#d13)。第 5–8 节讨论[正特征的密切对偶](research/records.md#c41)与[有理正规曲线的刻画](research/records.md#c42)。第 9–10 节用[剩余插值](research/records.md#c43)恢复平面方程，再由[完全交长度](research/records.md#d07)给出统一界。第 11 节说明换基可能改变评价映射的核。

**截面、系数与截断**

```mermaid
flowchart TD
  E08["E08 同阶截断反例"] -.-> E04["E04 截断阶差与临界纤维"]
  E07["E07 截面上同调"] --> E04
  E07 --> E03["E03 首层方程与高阶提升"]
  E09["E09 零轨道的分裂"] --> E01["E01 导出射影化的重构"]
  E03 -->|相容截断塔| E01
  E03 -.-> E05
  E04 --> E05["E05 超下降与截断塔收敛"]
```

[原稿 64](raw/64-projective-action/projective-action.pdf) 回答 [E01](research/records.md#e01)。第 1–3 节从普通平方零测试恢复连通模，第 4 节处理完美模的单阶作用，第 5–6 节解释为何所有导出测试上的逐阶群仍不够。单个测试上的混合项见第 7 节。

**二阶广义空间与张量升阶**

```mermaid
flowchart TD
  J11["J11 整体可表"] -.-> J12["J12 张量升阶判据"]
  J12 --> J13["J13 纯张量反例"]
  J12 --> J14["J14 平衡恢复"]
  J14 --> J15["J15 归一化选择"]
  J12 -.-> J16["J16 张量对角反例"]
  J16 -.-> J17["J17 仿射可表反例"]
  J16 --> J18["J18 保持滤过余极限的反例"]
  J16 -.-> J19["J19 因子置换"]
  J17 --> J20["J20 三种层条件下的反例"]
  J17 -.-> J21["J21 有限 étale 恢复"]
  J17 -.-> J24["J24 底环分类"]
  J21 --> J22["J22 有限表示"]
  J18 -.-> J22
  J22 -.-> J23["J23 代数闭域"]
  J25["J25 任意域上有限维"] -.-> J22
  J22 -.-> J26["J26 有限域上正维"]
  J22 -.-> J27["J27 微分模比较"]
  J25 --> J28["J28 可分剩余域"]
  J26 -.-> J29["J29 光滑几何整曲线"]
  J27 --> J30["J30 任意有限扩域"]
  J27 -.-> J31["J31 微分相等性反例"]
  J25 --> J32["J32 绝对平坦底环"]
  J25 --> J33["J33 无限剩余域的 Artin 环"]
  J33 --> J34["J34 无限剩余域的优秀 Hensel 环"]
  J33 -.-> J35["J35 有限剩余域的 Artin 局部环"]
  J25 --> J35
  J33 --> J36["J36 任意优秀 Hensel 局部环"]
  J35 --> J36
  J36 --> J37["J37 完备局部恢复"]
  J37 -.-> J38["J38 Noether 环上整体恢复"]
  J39["J39 通常微分"] --> J38
  J35 --> J40["J40 保留分裂商"]
  J33 --> J40
  J40 --> J38
  J37 --> J41["J41 有限自同态集"]
  J41 --> J38
  J39 -.-> J42["J42 小剩余域反例"]
  J39 --> J43["J43 Jacobson 环上去掉截面"]
  J43 -.-> J22
  J44["J44 分裂满射"] --> J45["J45 非闭点判据"]
  J40 --> J45
  J45 --> J22
  J39 -.-> J46["J46 可分扩张点的微分"]
  J46 --> J38
  J48["J48 同时可逆"] --> J47["J47 半局部恢复"]
  J47 --> J38
```

[原稿 47](raw/47-tensor-diagonal/tensor-diagonal.pdf) 区分了反映同构和恢复对象。[J16](research/records.md#j16) 的反例对所有非零交换底环成立。[J18](research/records.md#j18) 的连续映射构造适用于有有限剩余域的底环。

[原稿 48](raw/48-affine-diagonal/affine-diagonal.pdf) 在任意底环上证明[有限 étale 恢复](research/records.md#j21)。在有限域上，放宽到有限 étale 代数的滤过余极限就出现[仿射可表反例](research/records.md#j17)，同时回答了[层条件问题](research/records.md#j20)。[有限表示](research/records.md#j22)、[代数闭域](research/records.md#j23)和[底环分类](research/records.md#j24)已有部分结果。

[原稿 50](raw/50-finite-presentation/finite-presentation.pdf) 完成了 [J23 的有限型情形](research/records.md#j23)，允许非约化代数。另见[任意域上有限维](research/records.md#j25)、[有限域上正维](research/records.md#j26)及[微分模比较](research/records.md#j27)。

[原稿 51](raw/51-fields-curves/fields-curves.pdf) 证明完美域上[有限维代数](research/records.md#j28)与[光滑几何整仿射曲线](research/records.md#j29)均可恢复。另见[不可分扩域](research/records.md#j30)与[微分比较的反例](research/records.md#j31)。

[原稿 52](raw/52-artin-diagonal/artin-diagonal.pdf) 解决 [J25](research/records.md#j25)，去掉了剩余域可分的限制。推广见[绝对平坦底环](research/records.md#j32)、[Artin 底环](research/records.md#j33)及[优秀 Hensel 局部环](research/records.md#j34)。

[原稿 53](raw/53-finite-residue/finite-residue.pdf) 解决 [J35](research/records.md#j35)，将有限代数的恢复推广到所有交换 Artin 环和[任意优秀 Hensel 局部环](research/records.md#j36)。对一般 Noether 环，[各素点的完备局部恢复](research/records.md#j37)已证。

[原稿 54](raw/54-global-diagonal/global-diagonal.pdf) 在有限型 $\mathbb Z$-代数、完美域上的有限型底环等情形证明了[整体恢复](research/records.md#j38)。[通常微分](research/records.md#j39)控制非闭点，[保留分裂商](research/records.md#j40)处理例外闭点。另见[有限自同态集判据](research/records.md#j41)与[小剩余域上的微分反例](research/records.md#j42)。一般 Noether 环仍为部分结果。另见 [J43 的无截面有限型恢复](research/records.md#j43)。

[原稿 55](raw/55-nonclosed-fibers/nonclosed-fibers.pdf) 对 [J22](research/records.md#j22) 给出允许正维纤维的[恢复判据](research/records.md#j45)，特别解决无整数挠元的有限型 $\mathbb Z$-代数。对 [J38](research/records.md#j38)，一条路线用[可分扩张点处的微分](research/records.md#j46)和连通性，另一条路线在[半局部底环](research/records.md#j47)上用[同一复合](research/records.md#j48)调整所有闭点处的切映射。两题的一般情形仍待解决。

**非交换测试与恢复**

```mermaid
flowchart TD
  K01["K01 自由积换底与升阶"] --> K02["K02 双边理想与闭子空间"]
  K01 --> K07["K07 推出单射的模判据"]
  K02 -.-> K03["K03 自然双边理想运算"]
  K02 -.-> K05["K05 矩阵测试反例"]
  K05 -.-> K06["K06 有限维商的逆极限"]
  C01["C01 交换测试的齐次代表"] -.-> K04["K04 单位轨道的刚性"]
  K04 -.-> K08["K08 有限生成源模的线性提升"]
```

[原稿 56](raw/56-pushout-tests/pushout-tests.pdf) 用有限线性蕴含给出 [K07](research/records.md#k07) 的一般判据。域上直接比较两类左模；von Neumann 正则底代数上，双边理想扩张后收缩不变即为充要条件。

**非交换朴素射影空间**

```mermaid
flowchart TD
  K08["K08 一次项与提升判据"] --> K11["K11 直接有限性"]
  K08 --> K12["K12 任意模的同构恢复"]
  K11 -.-> K13["K13 固定一次项的态射"]
  K09["K09 矩阵点的秩分层"] -.-> K14["K14 保关联双射的延拓"]
  K12 -.-> K14
  K02["K02 可表闭子空间"] --> K10["K10 不变理想的线性生成"]
  K10 -.-> K15["K15 中心缩放与高次方程"]
  C29["C29 交换测试的轨道层化"] -.-> K16["K16 单侧轨道的层化"]
  K09 -->|幺模行| K16
```

[原稿 65](raw/65-central-orbits/central-orbits.pdf) 回答 [K16](research/records.md#k16)。先看第 2 节的统一判据和第 5 节的三种层化。第 6 节说明中心扩张何时仍不能合并轨道，第 7–8 节处理右模商与局部代表。

**交换空间的算符化**

```mermaid
flowchart TD
  K17["K17 交换限制的左右伴随"] --> K19["K19 子空间提升的区间"]
  K17 -.-> K25["K25 延拓与层化"]
  K18["K18 仿射与方程提升"] --> K21["K21 射影闭提升的判据"]
  K19 -.-> K21
  K21 -.-> K15["K15 改用中心缩放"]
  K18 -.-> K22["K22 保标记同构分类"]
  K22 -.-> K24["K24 逐阶商的恢复"]
  K24 -->|截断塔诱导表示对应| K05["K05 矩阵测试反例"]
  K06["K06 有限维表示的交核"] -.-> K24
  K18 -.-> K20["K20 保持复合的障碍"]
  K20 -.-> K23["K23 并置与可提升的态射"]
```

[原稿 61](raw/61-commutator-towers/commutator-towers.pdf) 在同一族中比较 [K22](research/records.md#k22) 和 [K24](research/records.md#k24)：原代数记住整个多项式，逐阶商只记住常数项。有限维表示虽能分离元素，也不能区分这族中的所有代数。检测维数见第 6 节，双向字长判据见第 7、9 节。

[原稿 75](raw/75-free-lifts/free-lifts.pdf) 比较同一对输出能否并置。[K23](research/records.md#k23) 在约化环上有并置时只允许线性映射；不要求并置时，域上有非线性例子。第 4 节问哪些底环允许例外，第 5 节判定加法无挠环上给定的并置子范畴。

**抽象广义空间的开限制与粘合**

```mermaid
flowchart TD
  F26["F26 测试与实现"] --> F27["F27 开限制判据"]
  F27 --> F28["F28 开子对象"]
  F28 --> F30["F30 态射粘合"]
  F27 --> F31["F31 层化不变性"]
  F29["F29 形式开限制"] -.-> F35["F35 局部几何的完备化"]
  F30 -.-> F35
  F44["F44 开图拓扑次典范"] --> F35
  F26 --> F33["F33 群作用的两个模型"]
  F33 -.-> F36["F36 无穷小恢复"]
  F33 -.-> F37["F37 保持相交"]
```

[原稿 73](raw/73-abstract-geometry/abstract-geometry.pdf) 先说明[允许所有系统箭头的限制](research/records.md#f25)，再刻画[指定箭头上的几何比较](research/records.md#f32)。[F34](research/records.md#f34) 追问怎样选取几何模型。[F33](research/records.md#f33) 的对照例说明开集与覆盖无法单独决定这个选择。

**内部代数与几何恢复**

```mermaid
flowchart TD
  F39["F39 仿射伴随与极限"] --> F40["F40 闭点完备化"]
  F41["F41 内部开集"] --> F42["F42 内外实现比较"]
  F27["F27 开限制"] --> F42
  F27 --> F43["F43 主开成基时恢复模型"]
  F43 --> F34["F34 模型选择"]
  F45["F45 零维测试反例"] --> F36["F36 无穷小恢复"]
  F45 --> A28["A28 有限图的恢复映射"]
```

[原稿 74](raw/74-internal-geometry/internal-geometry.pdf) 区分两种恢复。[F40](research/records.md#f40) 计算有限维局部测试上的自然函数环。[F45](research/records.md#f45) 则比较两个纯净层本身，它们在所有零维测试上完全相同，仿射直线上的取值却不同。反例中的零截面不具可表性。[F37](research/records.md#f37) 中可表闭浸入的判据见原稿 78。

**部分函数、测试模型与局部态射**

```mermaid
flowchart TD
  F46["F46 部分函数"] --> F47["F47 代数刻画"]
  F47 --> F54["F54 模与微分"]
  F41["F41 开结构"] --> F50["F50 最小开结构"]
  F41 --> F48["F48 实现伴随"]
  F48 --> F34["F34 模型分类"]
  F34 --> F49["F49 取点判据"]
  F35["F35 全忠实扩充"] --> F51["F51 次典范性反例"]
  F35 --> F52["F52 指定极限"]
  F35 --> F53["F53 拉回反例"]
  F53 -.-> F52
```

[原稿 76](raw/76-partial-geometry/partial-geometry.pdf) 中，[F34](research/records.md#f34) 用开筛、标量和必要的点标记恢复测试模型。[F35](research/records.md#f35) 去掉了原开图成基的假设。[F53](research/records.md#f53) 表明，即使原实现保持某个拉回，要求扩充保持同一拉回也可能迫使我们加入新的全域箭头。

**从模范畴恢复原层，再检验实现后的相交**

```mermaid
flowchart TD
  F58["F58 群状元"] --> F57["F57 模范畴恢复"]
  F59["F59 余模"] --> F60["F60 态射恢复"]
  F58 --> F60
  F57 -.-> F64["F64 有限模测试"]
  F63["F63 标记反例"] -.-> F64
  F62["F62 内部相交"] -.-> F37["F37 实现后的相交"]
  F65["F65 闭浸入"] --> F37
  F66["F66 有限态射"] --> F37
  F37 -.-> D14["D14 单次相交"]
```

[原稿 77](raw/77-module-reconstruction/module-reconstruction.pdf) 用余张量积保留相交的指标和厚度。[原稿 78](raw/78-base-change/base-change.pdf) 区分两种量词。对所有广义源保持相交的可表闭浸入逐测试由幂等元定义。固定曲线时，即使闭浸入不满足这个要求，比较仍可能成立。

[原稿 79](raw/79-finite-probes/finite-probes.pdf) 对 [F64](research/records.md#f64) 区分三件事：恢复对象、识别同构、辨认所有态射。第 4–5 节给出偏序上的充要条件，第 6 节在域上用超滤子描述额外的变换。

**商的存在与关系的恢复**

```mermaid
flowchart TD
  F10["F10 总范畴判据"] --> F01["F01 正则性"]
  F09["F09 三直线"] -.-> F01
  F01 --> F02["F02 关系有效性"]
  F03["F03 商的存在性"] --> F14["F14 有限指标族"]
  F02 --> F14
  F02 -.-> F04["F04 正合完备化"]
  F03 -.-> F15["F15 正则总范畴的反例"]
  F14 -.-> F15
  F16["F16 标记合并的判据"] --> F15
  F04 -.-> F17["F17 多标记的完备化"]
  F16 --> F17
  F01 --> F18["F18 核对比较充分条件"]
  F15 -.-> F18
```

**在固定基上补入有效商**

```mermaid
flowchart TD
  F02["F02 检验旧关系"] --> F19["F19 保留基与逆像"]
  F19 --> F20["F20 最小关系与正向传递"]
  F20 --> F21["F21 与旧商比较"]
  F20 --> F22["F22 全部基箭头上的传递"]
  F09["F09 三直线"] -.-> F23["F23 切片扩充"]
  F06["F06 拓扑斯判据"] --> F24["F24 终指标纤维重建"]
  F23 --> F24
```

| 研究线索 | 已有依据 | 接下来要区分的情形 |
| --- | --- | --- |
| 理想运算与有限测试 | [B02](research/records.md#b02) 给出分拆系数表，[B15](research/records.md#b15) 确定必要的素数幂，[B16](research/records.md#b16) 刻画有限性 | [B03](research/records.md#b03) 判定唯一恢复，[B17](research/records.md#b17) 保证受限运算能延拓。[H07](research/records.md#h07) 与 [H08](research/records.md#h08) 另行判定纯净生成性。 |
| 恢复定义理想 | [A01](research/records.md#a01) 给出有限局部测试的最小指数和次数界 | [原稿 37 例 5](raw/37-local-tests/local-tests.tex#L127) 说明幂零根平方为零时仍可需要任意高阶；[D04](research/records.md#d04) 的单参数测试一般不能恢复定义理想。 |
| 几何实现与恢复 | [A22](research/records.md#a22) 用相容截面构造内在局部环，[A23](research/records.md#a23) 证明纯净层化保持实现 | [A24](research/records.md#a24) 否定闭支集总能提升，[A27](research/records.md#a27) 用曲线区分局部环化空间遗失的厚度。分别追问[恢复条件](research/records.md#a28)、[同根理想提升](research/records.md#a29)和[保持拉回](research/records.md#d14)。 |
| 抽象几何与开限制 | [F27](research/records.md#f27) 可在开基检验模型，[F28](research/records.md#f28) 再检验开子预层是否由原对象表示 | [F29](research/records.md#f29) 自由补入形式开限制，[F30](research/records.md#f30) 检验态射粘合。[F31](research/records.md#f31) 处理层化是否改变实现。[F44](research/records.md#f44) 在忠实实现和开图成基时回答 [F35](research/records.md#f35)。 |
| 内部代数与几何 | [F38](research/records.md#f38) 从稠密测试恢复代数运算，[F39](research/records.md#f39) 从标量构造仿射谱，[F40](research/records.md#f40) 计算恢复极限 | [F41](research/records.md#f41) 构造局部环层，[F42](research/records.md#f42) 与外部实现比较，[F43](research/records.md#f43) 从主开筛恢复模型。[F45](research/records.md#f45) 给出 [A28](research/records.md#a28) 范围内的例子，排除 [F36](research/records.md#f36) 只用零维测试的方案。 |
| 部分函数与局部态射 | [F46](research/records.md#f46) 分类部分映射，[F47](research/records.md#f47) 恢复几何态射，[F49](research/records.md#f49) 检验普通点集 | [F52](research/records.md#f52) 判定能否保持指定极限。[F55](research/records.md#f55) 比较向量丛，[F56](research/records.md#f56) 说明任意满射上的平凡化不够。[F57](research/records.md#f57) 给出全部内部模带基底标记的恢复定理。 |
| 余代数与相交 | [F58](research/records.md#f58) 从群状元恢复对象，[F60](research/records.md#f60) 从张量函子恢复态射，[F62](research/records.md#f62) 计算原层中的相交 | [F65](research/records.md#f65)、[F66](research/records.md#f66) 分别处理闭浸入和有限态射的普遍比较。[D14](research/records.md#d14) 处理固定曲线。 |
| 全局函数与理想 | [A02](research/records.md#a02) 用开覆盖的饱和计算全局理想恢复，[A03](research/records.md#a03) 分别刻画换环单射和满射 | [A10](research/records.md#a10) 说明平坦性不足以处理任意余积；[原稿 36 例 8](raw/36-global-recovery/global-recovery.tex#L143) 区分函数换环与理想饱和换环。 |
| 理想空间的高阶邻域 | [B10](research/records.md#b10) 给出平方零图描述，[B04](research/records.md#b04) 以延拓障碍刻画任意阶提升 | 固定各层垂直核与只要求有提升不同。理想幂零也要与 [B06](research/records.md#b06) 的逐元 Frobenius 幂零区分。 |
| 轨道态射的分类 | [C01](research/records.md#c01) 从缩放中选出分片齐次代表，[C22](research/records.md#c22) 处理一般有限生成源模 | [C23](research/records.md#c23) 判定能否全局提升。[C24](research/records.md#c24) 对任意有次数界的态射给出截断检测，与 [C14](research/records.md#c14) 对同构的一阶检测分开。 |
| 由轨道恢复模 | [C14](research/records.md#c14) 将同构化为矩阵相容的一阶数据，[C02](research/records.md#c02) 给出提升判据，[C15](research/records.md#c15) 处理作用群胚 | [C16](research/records.md#c16) 区分给定同构可提升与模同构类唯一。[C17](research/records.md#c17) 对保持轨道的函子要求两个变量上的自然性。 |
| 同一轨道函子的模实现 | [C18](research/records.md#c18) 算出 [C13](research/records.md#c13) 反例的全部实现，[C19](research/records.md#c19) 由重数构造任意子群 | [C20](research/records.md#c20) 允许生成元数变化。[C21](research/records.md#c21) 追问恰需 $\aleph_1$ 个生成元时能否有中间值。 |
| 纯净拓扑 | [A15](research/records.md#a15) 刻画有限覆盖，[A16](research/records.md#a16) 下降子模，[A06](research/records.md#a06) 汇总严格包含；[A19](research/records.md#a19) 否定无限理想下降覆盖的模有效性，[E12](research/records.md#e12) 证明纯净同态的无界导出模下降 | [A21](research/records.md#a21) 给出概形下降的精确判据；[C29](research/records.md#c29) 证明任意模的单位轨道集合层化与 Zariski 层化一致。 |
| 射影化与下降 | [C03](research/records.md#c03) 和 [C25](research/records.md#c25) 区分局部轨道、线丛截面和实际元组。[C26](research/records.md#c26) 分类商栈态射 | [C27](research/records.md#c27) 比较标记的作用，[C28](research/records.md#c28) 检验旧态射的实现，[D05](research/records.md#d05) 检验相交是否保留。 |
| 理想测试与局部主理想 | [B18](research/records.md#b18) 由齐次态射生成理想运算。[B19](research/records.md#b19) 给出有界时的最优规模，[B20](research/records.md#b20) 处理无界情形 | [I01](research/records.md#i01) 的参数空间是一维轨道层。[I02](research/records.md#i02) 计算乘法纤维，[I03](research/records.md#i03) 检验可表性，[I04](research/records.md#i04) 区分截面与除子。 |
| 轨道、关联与交点 | [C10](research/records.md#c10) 给出域上提升，[C11](research/records.md#c11) 保留辅助对象 | [C05](research/records.md#c05) 研究遗忘后能否恢复见证，[D03](research/records.md#d03) 给出标记交点的退化方程并区分几何像与概形像，[D04](research/records.md#d04) 给出孤立完全交恢复重数的最优逐阶界和指定阶集判据。 |
| 从普通相交到同伦信息 | [D10](research/records.md#d10) 否定相切必有正次 Tor，[D06](research/records.md#d06) 区分分次同调与整体分裂，[E11](research/records.md#e11) 保留零同伦 | [原稿 38 检验二](raw/38-excess-intersection/excess-intersection.tex#L249) 给出逐几何纤维分裂而整体不分裂的例子；[E02](research/records.md#e02) 给出一阶导出测试的等价判据，[原稿 39 例 7](raw/39-derived-equations/derived-equations.tex#L208) 则说明等价表示的原始关系模可以不同。 |
| 截面与高阶提升 | [B13](research/records.md#b13) 建立截面语言，[E07](research/records.md#e07) 计算可变系数，[E04](research/records.md#e04) 给出精确阶差和临界纤维，[E03](research/records.md#e03) 解决固定零阶数据的逐阶提升 | [B07](research/records.md#b07) 改变基箭头。[E05](research/records.md#e05) 给出两类下降反例，并在开闭分块的谱空间上刻画截断塔收敛。 |
| 商能否恢复原关系 | [F01](research/records.md#f01) 分解正则性条件，[F02](research/records.md#f02) 判定关系有效性 | [F04](research/records.md#f04) 在完备化中保留指定子集商的两端。[F17](research/records.md#f17) 进一步保留同一指标上不同标记的身份。 |
| 商是否存在 | [F03](research/records.md#f03) 构造商并给出失败例。[F15](research/records.md#f15) 证明即使总范畴正则，基与纤维都正合，商仍可能不存在 | [F14](research/records.md#f14) 用不交且稳定的余积保证路径合成。[F16](research/records.md#f16) 对带标记的有限族给出充要条件。[F18](research/records.md#f18) 给出适用于一般索引系统的充分条件。 |
| 补商的代价 | [F19](research/records.md#f19) 保持逆像与旧子对象，[F20](research/records.md#f20) 计算新正向传递，[F21](research/records.md#f21) 刻画能否回到旧对象 | [F22](research/records.md#f22) 给出全部正向传递的充分条件。[F23](research/records.md#f23) 允许增加子对象。[F06](research/records.md#f06) 和 [F24](research/records.md#f24) 再检验拓扑斯与重建条件。 |
| 纯净性的两个推广 | [G10](research/records.md#g10) 的秩一分类 | [I01](research/records.md#i01) 研究参数空间，[I05](research/records.md#i05) 改变输入与输出的模，分别涉及 [I04](research/records.md#i04) 的线丛数据与 [I06](research/records.md#i06) 的实现问题。 |
| 参数化广义空间族 | [D02](research/records.md#d02) 构造重合轨迹，[J03](research/records.md#j03) 与 [J04](research/records.md#j04) 区分闭性条件 | 问题 A–E 依次为 [可表性](research/records.md#j05)、[纤维恢复](research/records.md#j06)、[关联自同构](research/records.md#j07)、[内蕴交比](research/records.md#j08)、[高阶刚性](research/records.md#j09)。 |
| 纤维维数 | [D01](research/records.md#d01) 区分适当族的闭支集与逐点维数条件，给出射影方程的次数界 | [原稿 40 例 7](raw/40-dimension-jumps/dimension-jumps.tex#L166) 在同一族上比较切片、包含关系和分次片秩条件。 |
| 射影交数 | [D07](research/records.md#d07) 证明长度守恒，给出无穷远全长与阈值判据 | [原稿 41 例 4](raw/41-projective-length/projective-length.tex#L111) 区分实际轨道与层化点；[例 9](raw/41-projective-length/projective-length.tex#L192) 区分超平面截长与整块重数。 |
| 非交换测试 | [K01](research/records.md#k01) 用融合自由积换底，[K02](research/records.md#k02) 恢复双边定义理想。[K03](research/records.md#k03) 与 [K04](research/records.md#k04) 分别分类理想运算与轨道态射 | [K07](research/records.md#k07) 已由模判据解决；只验左右纯净和双边理想收缩仍不够。[K10](research/records.md#k10) 分类全部单位作用下的射影闭子空间，[K15](research/records.md#k15) 考察中心缩放下的高次方程。 |
| 非交换轨道的线性提升 | [K08](research/records.md#k08) 给出有限生成源模的判据。[K11](research/records.md#k11) 刻画何时所有保零态射都能提升，[K12](research/records.md#k12) 在域上从轨道同构恢复任意模 | [K13](research/records.md#k13) 追问给定一次项后的歧义，[K16](research/records.md#k16) 考察轨道的集合层化。 |
| 矩阵环上的射影几何 | [K09](research/records.md#k09) 用行空间描述每个秩层，最高秩对应幺模行 | [K14](research/records.md#k14) 追问保持秩和包含关系的双射何时能延拓到所有测试代数。 |
| 矩阵表示能恢复什么 | [K05](research/records.md#k05) 给出全部有限阶矩阵测试都无法区分的代数 | [K06](research/records.md#k06) 计算有限维模遗忘函子的自然自同态环，区分分离元素与恢复代数。 |
| 交换空间的算符化 | [K17](research/records.md#k17) 给出典范延拓，[K18](research/records.md#k18) 刻画仿射提升。[K19](research/records.md#k19) 允许任意子函子，[K21](research/records.md#k21) 要求在指定射影空间内可表闭 | [K22](research/records.md#k22) 按标记分类，[K24](research/records.md#k24) 考察逐阶商，[K25](research/records.md#k25) 考察层化。 |
| 多项式的相容提升 | [K20](research/records.md#k20) 在三次截断中排除全部保原点多项式的相容提升，并判定二次情形 | [K23](research/records.md#k23) 对允许并置的情形给出约化环与加法无挠环上的判据。[原稿 75 定理 6](raw/75-free-lifts/free-lifts.tex#L199) 处理缺次截断。 |

<!-- index -->

## 按状态查找

共 **288** 项，其中 **35** 项仍有待完成的工作。

| 主题 | 部分 | 待研究 | 已证 | 反例 | 合计 |
| --- | ---: | ---: | ---: | ---: | ---: |
| [A　测试代数、消失理想与局部化](research/records.md#a01) | 3 | 2 | 18 | 7 | 30 |
| [B　理想运算、代数值与截面](research/records.md#b01) | 1 | 0 | 19 | 0 | 20 |
| [C　朴素射影化与关联几何](research/records.md#c01) | 0 | 3 | 37 | 4 | 44 |
| [D　相交、退化与取值变化](research/records.md#d01) | 0 | 1 | 12 | 2 | 15 |
| [E　高阶截面与导出零点](research/records.md#e01) | 0 | 1 | 10 | 1 | 12 |
| [F　索引系统、正则性、正合性与抽象几何](research/records.md#f01) | 3 | 1 | 52 | 11 | 67 |
| [G　纯净映射与闭浸入](research/records.md#g01) | 1 | 0 | 9 | 1 | 11 |
| [H　纯净生成性与闭包](research/records.md#h01) | 0 | 1 | 6 | 3 | 10 |
| [I　纯净参数空间与子模空间](research/records.md#i01) | 2 | 0 | 4 | 0 | 6 |
| [J　参数化广义空间族](research/records.md#j01) | 7 | 2 | 31 | 8 | 48 |
| [K　非交换广义空间](research/records.md#k01) | 3 | 4 | 17 | 1 | 25 |
| **合计** | 20 | 15 | 215 | 38 | 288 |

### 部分（20）

- [A04](research/records.md#a04)　严格相容的有限检验
- [A05](research/records.md#a05)　局部闭包的有效计算
- [A28](research/records.md#a28)　有限型仿射图生成的纯净层何时由几何实现恢复？
- [B07](research/records.md#b07)　从少量基箭头恢复截面
- [F36](research/records.md#f36)　在几何实现上补充哪些无穷小测试及换参能恢复原对象？
- [F37](research/records.md#f37)　如何由测试数据判定实现保持沿闭浸入或有限态射的拉回？
- [F64](research/records.md#f64)　仅在有限表示基底模上保留截面函子及其张量配对，何时还能恢复原层？
- [G02](research/records.md#g02)　原初性与完全纯净性何时能从纤维提升到自然态射？
- [I05](research/records.md#i05)　纯净映射问题 D · 如何分类两个子模空间间的逐点纯净自然变换？
- [I06](research/records.md#i06)　何时可由一个模同态或线丛扭转诱导这些变换？
- [J07](research/records.md#j07)　参数族问题 C · 哪些分类空间的保关联自同构由环境诱导？
- [J22](research/records.md#j22)　有限表示的仿射可表空间能否由张量对角恢复？
- [J23](research/records.md#j23)　代数闭域上的任意仿射可表空间能否由张量对角恢复？
- [J24](research/records.md#j24)　哪些交换幺环上的全部仿射可表空间都能由张量对角恢复？
- [J26](research/records.md#j26)　有限域上的正维有限型仿射空间能否由张量对角恢复？
- [J27](research/records.md#j27)　混合方向给出的微分模比较映射何时可逆，是否等于诱导同态的微分？
- [J38](research/records.md#j38)　一般 Noether 环上的有限代数能否由张量对角整体恢复？
- [K22](research/records.md#k22)　固定交换化后，如何分类有限表示的仿射算符化？
- [K23](research/records.md#k23)　哪些包含线性映射的多项式子范畴允许相容的自由算符化？
- [K24](research/records.md#k24)　交换子理想的全部逐阶商在什么条件下能恢复原算符化？

### 待研究（15）

- [A29](research/records.md#a29)　有限型仿射图上哪些相容根理想系统能提升为严格理想系统？
- [A30](research/records.md#a30)　何时底空间局部维数、茎的 Krull 维数与切空间维数相等？
- [C04](research/records.md#c04)　极值构型的轨道
- [C21](research/records.md#c21)　固定生成元数为 $\aleph_1$ 时，能否出现中间的实现数？
- [C44](research/records.md#c44)　线丛的有限组生成截面何时给出到通常射影空间的闭浸入？
- [D15](research/records.md#d15)　允许有限局部系数时，单参数截断测试要多高的系数幂零阶才能检测闭结构？
- [E06](research/records.md#e06)　高阶松比较的选择
- [F07](research/records.md#f07)　系统改变与像分解
- [H09](research/records.md#h09)　非概形函子能否用局部覆盖有效检验纯净生成性？
- [J06](research/records.md#j06)　参数族问题 B · 仅给定抽象纤维同构类时如何分类相容选择？
- [J19](research/records.md#j19)　要求对角同构保持张量因子置换能否恢复原空间？
- [K13](research/records.md#k13)　固定万有代表的一次项轨道后，还能有多少个保零态射？
- [K14](research/records.md#k14)　矩阵点上保持秩与包含关系的双射族何时可延拓为轨道自同构？
- [K15](research/records.md#k15)　只按指定中心子环的单位缩放时，能否从射影零点函子恢复高次方程？
- [K25](research/records.md#k25)　交换限制和两种典范算符化何时与层化相容？

### 已证（215）

- [A01](research/records.md#a01)　足够的测试族
- [A02](research/records.md#a02)　全局理想恢复
- [A03](research/records.md#a03)　换环与仿射化
- [A07](research/records.md#a07)　统一的闭包比较
- [A08](research/records.md#a08)　广义点如何恢复空间与态射？
- [A09](research/records.md#a09)　在全部仿射测试上能恢复定义理想吗？
- [A11](research/records.md#a11)　局部成员关系何时给出可表闭包？
- [A12](research/records.md#a12)　怎样构造能检测零元的最细拓扑？
- [A13](research/records.md#a13)　基变换有哪些伴随与保持性？
- [A14](research/records.md#a14)　如何描述点附近的芽与无穷小邻域？
- [A15](research/records.md#a15)　有限覆盖下怎样刻画纯净拓扑？
- [A16](research/records.md#a16)　非平坦覆盖下怎样下降理想与子模？
- [A20](research/records.md#a20)　仿射可表性是否纯净局部？
- [A21](research/records.md#a21)　一般概形的下降数据何时对纯净覆盖有效？
- [A22](research/records.md#a22)　全部测试谱怎样实现为局部环化空间，何时恢复概形？
- [A23](research/records.md#a23)　纯净层化是否保持局部环化空间实现？
- [A25](research/records.md#a25)　平方零拉回条件如何给出切模、换基和提升之间的差？
- [A26](research/records.md#a26)　平方零拉回条件下，小余切模存在的充要条件是什么？
- [B01](research/records.md#b01)　正特征自然理想运算
- [B02](research/records.md#b02)　一般底环的系数理想
- [B03](research/records.md#b03)　小测试与全部生成族
- [B04](research/records.md#b04)　理想空间的高阶邻域
- [B05](research/records.md#b05)　自然标量的分类
- [B06](research/records.md#b06)　代数值函子的迭代
- [B08](research/records.md#b08)　理想空间的开子空间和概形值态射由什么决定？
- [B09](research/records.md#b09)　特征零域上的有限元自然理想运算如何分类？
- [B10](research/records.md#b10)　平方零扩张中的理想提升保留哪些数据？
- [B11](research/records.md#b11)　代数值恒等函子的自然自态射有哪些？
- [B12](research/records.md#b12)　改变允许的基箭头会怎样改变自然子空间？
- [B13](research/records.md#b13)　如何统一固定取值与可变取值、描述截面间态射？
- [B14](research/records.md#b14)　收缩图能否从幂等算子恢复？
- [B15](research/records.md#b15)　一般底环上哪些幂运算不可省？
- [B16](research/records.md#b16)　何时每个自然理想运算都有有限表达式？
- [B17](research/records.md#b17)　定义在生成元数有界的理想上的运算总能延拓吗？
- [B18](research/records.md#b18)　哪些射影态射给出自然理想运算的生成元？
- [B19](research/records.md#b19)　两条理想运算都有次数界时，最少需要几个生成元？
- [B20](research/records.md#b20)　无次数界时能否用一组可数泛理想作测试？
- [C01](research/records.md#c01)　有幂零元的射影态射
- [C02](research/records.md#c02)　由轨道恢复模
- [C03](research/records.md#c03)　局部生成元与层化
- [C05](research/records.md#c05)　从关联像恢复见证
- [C06](research/records.md#c06)　线性作图的最少辅助对象
- [C07](research/records.md#c07)　有限域上的检测层次
- [C08](research/records.md#c08)　轨道商如何处理函数与闭子空间？
- [C10](research/records.md#c10)　域上有限维朴素射影空间的态射如何提升？
- [C11](research/records.md#c11)　从直线束、公共截线如何得到高阶关联方程？
- [C12](research/records.md#c12)　有限域中单个齐次方程的检测与平面弧极值怎样计算？
- [C14](research/records.md#c14)　平方零测试能决定全部轨道同构吗？
- [C15](research/records.md#c15)　单位作用群胚能否恢复任意模？
- [C16](research/records.md#c16)　怎样分类具有同一轨道函子的所有模？
- [C17](research/records.md#c17)　同时对模和测试代数自然的轨道同构能决定哪些函子？
- [C18](research/records.md#c18)　C13 反例中的轨道函子有多少个模实现，彼此能否嵌入？
- [C19](research/records.md#c19)　在 C18 的整环和稳定子族上，哪些子群能由轨道自同构实现？
- [C20](research/records.md#c20)　固定 C18 的整环和稳定子族，轨道函子的模实现数可取哪些基数？
- [C22](research/records.md#c22)　有限生成的非自由源模上，轨道态射能否由齐次律表示？
- [C23](research/records.md#c23)　一般轨道态射的局部代表何时粘合为实际的自然提升？
- [C24](research/records.md#c24)　次数有界的轨道态射由几阶零点邻域决定？
- [C25](research/records.md#c25)　局部轨道在何时能粘成线丛截面或实际向量？
- [C26](research/records.md#c26)　允许线丛下降后，如何分类两个保留零向量的射影商栈之间的态射？
- [C27](research/records.md#c27)　商栈需要哪一级标记才能恢复任意模？
- [C28](research/records.md#c28)　旧轨道态射何时可由商栈态射实现？
- [C29](research/records.md#c29)　朴素射影化的 fpqc 与纯净集合层化何时相同？
- [C30](research/records.md#c30)　光滑射影曲线怎样表示为自然变换，有限参数子空间有哪些？
- [C31](research/records.md#c31)　无穷小关联怎样读出接触重数并从密切超平面族恢复曲线？
- [C32](research/records.md#c32)　实射影闭曲线的整体凸性可以用哪些有限参数子空间检验？
- [C33](research/records.md#c33)　实超平面相交的奇偶性如何决定闭曲线的提升与收缩？
- [C35](research/records.md#c35)　固定四个条件后，闭凸曲线上还能同时实现共圆锥与不共圆锥吗？
- [C37](research/records.md#c37)　在平面三次曲线的卵形分支上，一个圆锥曲线束交比能否补回模参数？
- [C38](research/records.md#c38)　椭圆模型的全秩表可以用一种二点测试校准吗？
- [C39](research/records.md#c39)　卵形上的六重接触点只剩无标号位置，最少几个能恢复三次曲线？
- [C40](research/records.md#c40)　已知六重接触圆锥曲线及接触点，还需多少个普通位置或喷射条件？
- [C41](research/records.md#c41)　任意特征下何时能从密切超平面族逐阶反推原旗标？
- [C42](research/records.md#c42)　有限子空间的一次评价满秩能否刻画有理正规曲线？
- [C43](research/records.md#c43)　已知平面完整交概形和额外有限子空间，何时能恢复高次方程？
- [D01](research/records.md#d01)　维数跳跃轨迹
- [D02](research/records.md#d02)　重合与包含的参数
- [D03](research/records.md#d03)　奇异与高阶接触
- [D04](research/records.md#d04)　有限阶喷射恢复重数
- [D05](research/records.md#d05)　保持相交的取值变换
- [D06](research/records.md#d06)　非横截与高阶同调
- [D07](research/records.md#d07)　从局部重数到交数
- [D08](research/records.md#d08)　相交如何改变定义理想与局部闭包？
- [D09](research/records.md#d09)　移动直线与幂曲线如何显示重数和退化？
- [D11](research/records.md#d11)　射影相交如何处理公共锥顶？
- [D13](research/records.md#d13)　分歧换参后接触重数何时精确相乘，忠实平坦下降允许多少误差？
- [D14](research/records.md#d14)　几何实现何时保持曲线与可表闭子空间的有限长度拉回？
- [E01](research/records.md#e01)　导出射影化的重构
- [E02](research/records.md#e02)　高阶零点恢复关系
- [E03](research/records.md#e03)　固定零阶空间的提升
- [E04](research/records.md#e04)　截断与截面交换
- [E05](research/records.md#e05)　高阶下降与收敛
- [E07](research/records.md#e07)　截面上同调与局部系数
- [E09](research/records.md#e09)　高阶射影商在零轨道上能读出什么？
- [E10](research/records.md#e10)　怎样从基对象与映射空间描述高阶截面？
- [E11](research/records.md#e11)　高阶零点中的零同伦有何作用？
- [E12](research/records.md#e12)　哪些纯净扩张能有效下降导出模？
- [F01](research/records.md#f01)　使 C 成立的基变换条件
- [F02](research/records.md#f02)　有效商与下降
- [F03](research/records.md#f03)　余等化子的存在
- [F04](research/records.md#f04)　正合完备化
- [F05](research/records.md#f05)　子对象格的逻辑结构
- [F06](research/records.md#f06)　总范畴的拓扑斯条件
- [F08](research/records.md#f08)　一般索引系统的单满态射和子对象偏序如何计算？
- [F10](research/records.md#f10)　总范畴正则性与正合性有哪些纤维判据？
- [F11](research/records.md#f11)　抽象广义空间的伴随、等价与单态射如何检验？
- [F12](research/records.md#f12)　抽象广义空间何时完备或余完备？
- [F14](research/records.md#f14)　有限指标族系统如何检验正则性和正合性？
- [F16](research/records.md#f16)　在每个指标上至多有一个标记的有限族中，何时所有内部等价关系都有商？
- [F17](research/records.md#f17)　带标记有限族的正合完备化保留哪些数据？
- [F18](research/records.md#f18)　总范畴正则时，怎样用一次核对比较保证关系有商？
- [F19](research/records.md#f19)　补入有效商后能保留基与逆像吗？
- [F20](research/records.md#f20)　如何计算补商后的正向传递？
- [F21](research/records.md#f21)　哪些新商可以普遍地映回旧对象？
- [F22](research/records.md#f22)　正合完备化何时仍有全部基箭头上的正向传递？
- [F23](research/records.md#f23)　总范畴尚不正则时怎样在固定基上补商？
- [F24](research/records.md#f24)　什么时候可由终指标的纤维重建整个拓扑斯？
- [F26](research/records.md#f26)　从抽象测试预层如何构造局部环化空间，何时能恢复原范畴的态射？
- [F27](research/records.md#f27)　何时几何实现与所有预层的开限制交换？
- [F28](research/records.md#f28)　模型上的开集何时由原取值系统的开子对象实现？
- [F29](research/records.md#f29)　怎样自由补入形式开限制，重复扩充会保留哪些信息？
- [F30](research/records.md#f30)　一般对象上的态射粘合何时可归结到测试对象？
- [F31](research/records.md#f31)　哪些测试拓扑的层化对所有预层保持几何实现？
- [F32](research/records.md#f32)　固定系统的几何实现如何延拓到指定的取值系统变化？
- [F34](research/records.md#f34)　给定生成元与覆盖，还需哪些内在数据才能确定测试模型？
- [F35](research/records.md#f35)　补入开限制之后，能否全忠实地补入局部态射与粘合？
- [F38](research/records.md#f38)　稠密测试能否恢复有限积代数理论的运算和同态？
- [F39](research/records.md#f39)　内部标量环的仿射谱与坐标代数的恢复如何计算？
- [F40](research/records.md#f40)　有限型域代数何时能由全部有限维局部测试的函数恢复？
- [F41](research/records.md#f41)　哪些开子对象和标量数据足以构造局部环化的无点空间？
- [F42](research/records.md#f42)　何时内部的环化框架与外部几何实现相符？
- [F43](research/records.md#f43)　全局可逆域成基时，怎样由标量预层及覆盖恢复清醒模型？
- [F44](research/records.md#f44)　忠实实现且原开图成基时，何时能全忠实地补入开限制与粘合？
- [F46](research/records.md#f46)　怎样在层范畴内分类部分映射，并从部分函数恢复开集与标量？
- [F47](research/records.md#f47)　什么样的部分函数代数及其同态刻画局部环化的无点空间及其态射？
- [F48](research/records.md#f48)　无点几何实现是否保持小余极限，如何检验到固定目标的态射恢复？
- [F49](research/records.md#f49)　在无点模型上取点以后，开限制与覆盖的余极限何时仍然正确？
- [F50](research/records.md#f50)　给定标量和指定子对象，怎样生成最小的开结构？
- [F52](research/records.md#f52)　全忠实扩充何时能同时保持指定的一族小极限？
- [F54](research/records.md#f54)　怎样用部分函数描述模层、导子及余切模？
- [F55](research/records.md#f55)　几何开覆盖上可平凡化的有限秩内部模与实现上的向量丛是否等价？
- [F57](research/records.md#f57)　切片中的全部内部模连同张量和基底作用何时能够恢复原层？
- [F58](research/records.md#f58)　哪种标量条件使自由余代数的群状元恢复每个原层？
- [F59](research/records.md#f59)　如何用基底上的余模与余张量积描述切片模及其张量积？
- [F60](research/records.md#f60)　基底相容的强张量函子如何确定抽象广义空间的态射？
- [F61](research/records.md#f61)　怎样在内部模范畴中辨认子对象并复原几何开集的截面环？
- [F62](research/records.md#f62)　如何用余张量积计算原层中的相交及关系复合？
- [F65](research/records.md#f65)　哪些可表闭浸入对任意广义源都使几何实现保持拉回？
- [F66](research/records.md#f66)　沿哪些概形间的有限态射，对所有广义源取实现都保持拉回？
- [G01](research/records.md#g01)　格值空间如何分解纯净态射、描述正合列？
- [G03](research/records.md#g03)　子函子直接像的普遍纯净性识别什么？
- [G05](research/records.md#g05)　所有仿射测试上的第一条恒等式等价于什么？
- [G06](research/records.md#g06)　饱和单态射怎样用纯净性刻画闭性？
- [G07](research/records.md#g07)　完整普遍纯净性是否有唯一的几何分解？
- [G08](research/records.md#g08)　仿射可表单态射可以去掉饱和性吗？
- [G09](research/records.md#g09)　何时理想作用到子模格的映射纯净？
- [G10](research/records.md#g10)　如何分类任意底空间上的相对逐点纯净算子？
- [G11](research/records.md#g11)　何时纯净算子的右伴随也自然？
- [H01](research/records.md#h01)　纯净映射问题 B · 哪些广义空间具有纯净生成性？
- [H02](research/records.md#h02)　纯净生成性如何遗传，又对应哪种闭包相等？
- [H03](research/records.md#h03)　拟紧概形的纯净生成性如何检验？
- [H04](research/records.md#h04)　如何在理想层内延拓局部方程？
- [H05](research/records.md#h05)　纯净生成性与丰沛线丛族有何关系？
- [H07](research/records.md#h07)　主理想与有限生成局部主理想空间是否纯净生成？
- [I01](research/records.md#i01)　纯净映射问题 C · 局部主理想参数空间的几何是什么？
- [I02](research/records.md#i02)　如何描述幂等子空间与乘法纤维？
- [I03](research/records.md#i03)　如何判断局部主理想空间的可表性与覆盖结构？
- [I04](research/records.md#i04)　局部主理想何时来自带截面的线丛或有效 Cartier 除子？
- [J01](research/records.md#j01)　怎样由广义纤维与相容换基同构重构族？
- [J02](research/records.md#j02)　如何分类嵌入族并消去重复参数？
- [J03](research/records.md#j03)　有限局部自由源族的包含轨迹是否闭？
- [J05](research/records.md#j05)　参数族问题 A · 有效参数何时可表？
- [J08](research/records.md#j08)　参数族问题 D · 能否由万有族的关联恢复内蕴交比？
- [J09](research/records.md#j09)　参数族问题 E · 多少阶无穷小测试足以判定常值？
- [J10](research/records.md#j10)　射影参数交比何时下降为嵌入成员交比？
- [J11](research/records.md#j11)　二阶空间何时整体可表？
- [J12](research/records.md#j12)　如何刻画张量升阶的本质像？
- [J14](research/records.md#j14)　哪些升阶空间之间的态射来自普通态射？
- [J15](research/records.md#j15)　如何分类固定二阶空间上的平衡结构？
- [J21](research/records.md#j21)　任意交换底环上的有限 étale 代数能否由张量对角恢复？
- [J25](research/records.md#j25)　任意域上的有限维交换代数能否由张量对角恢复？
- [J28](research/records.md#j28)　剩余域均可分的有限维代数能否由张量对角恢复？
- [J29](research/records.md#j29)　完美域上的光滑几何整仿射曲线能否由张量对角恢复？
- [J30](research/records.md#j30)　单个有限扩域允许不可分时能否由张量对角恢复？
- [J32](research/records.md#j32)　绝对平坦底环上，有限表示且各纤维有限维时能否恢复？
- [J33](research/records.md#j33)　剩余域都无限的交换 Artin 底环上，有限代数能否恢复？
- [J34](research/records.md#j34)　剩余域无限的优秀 Hensel 局部环上，有限代数能否恢复？
- [J35](research/records.md#j35)　剩余域有限的非域 Artin 局部环上，有限代数能否恢复？
- [J36](research/records.md#j36)　任意优秀 Hensel 局部环上，只假设一边模有限能否恢复？
- [J37](research/records.md#j37)　Noether 环上一边模有限时，能否恢复模有限性与各点的完备局部代数？
- [J39](research/records.md#j39)　由第一因子和乘法得到的映射在足够大的有理剩余域点上有可逆微分吗？
- [J40](research/records.md#j40)　Artin 环上的恢复同构能否保留由张量对角指定的分裂商映射？
- [J41](research/records.md#j41)　一般 Noether 环上，有限代数有截面且自同态集有限时能否整体恢复？
- [J43](research/records.md#j43)　极大理想剩余域均代数闭的 Jacobson 环上，能否去掉有限型恢复的截面假设？
- [J44](research/records.md#j44)　两有限型代数的张量对角同构时，分裂满射是否必为同构？
- [J45](research/records.md#j45)　有正维纤维时，能否仍用非闭点处的值与微分恢复有限型代数？
- [J46](research/records.md#j46)　无限底域上的有限可分扩张点处，第一因子给出的通常微分是否单射？
- [J47](research/records.md#j47)　半局部 Noether 环上，闭纤维的几何点置换能否保证有限代数整体恢复？
- [J48](research/records.md#j48)　两个方向的偏微分运算能否用同一复合同时得到可逆矩阵？
- [K01](research/records.md#k01)　怎样把非交换底代数解释为参数空间，并恢复由自由积升阶的空间？
- [K02](research/records.md#k02)　双边定义理想如何恢复？哪些系统分类可表闭子空间？
- [K03](research/records.md#k03)　域上任意底代数的自然双边理想运算有哪些？
- [K04](research/records.md#k04)　全部结合代数测试下，域上有限自由模的朴素射影态射有哪些？
- [K06](research/records.md#k06)　有限维表示及其遗忘函子的自然自同态环能恢复什么？
- [K07](research/records.md#k07)　怎样用模性质刻画任意推出后仍单射的结合代数同态？
- [K08](research/records.md#k08)　非交换底代数上有限生成模的保零轨道态射何时有线性提升？
- [K09](research/records.md#k09)　矩阵环上的左单位轨道怎样按秩分层？
- [K10](research/records.md#k10)　全部左单位作用下，有限生成模的射影可表闭子空间由哪些方程定义？
- [K11](research/records.md#k11)　哪类底代数上任意模之间的保零轨道态射都能线性提升？
- [K12](research/records.md#k12)　全部结合代数测试下，未标记零截面的轨道同构能否恢复任意左模？
- [K16](research/records.md#k16)　单侧单位轨道的集合层化何时由局部循环子模描述？
- [K17](research/records.md#k17)　交换限制有哪些典范延拓？算符化范畴有始对象和终对象吗？
- [K18](research/records.md#k18)　仿射可表算符化与固定坐标下的方程提升分别由什么数据刻画？
- [K19](research/records.md#k19)　固定环境的算符化后，一个交换子空间有哪些子函子提升？
- [K20](research/records.md#k20)　自由坐标下，同时保持多项式复合的障碍最早在哪一阶出现？
- [K21](research/records.md#k21)　交换射影零点函子何时有标准左单位轨道内的可表闭算符化？

### 反例（38）

- [A06](research/records.md#a06)　零元检测与理想下降
- [A10](research/records.md#a10)　忠实平坦换环总与取全局函数交换吗？
- [A17](research/records.md#a17)　纯净覆盖总有 fpqc 细化吗？
- [A18](research/records.md#a18)　理想下降覆盖总能细化为有限纯净覆盖吗？
- [A19](research/records.md#a19)　无限覆盖上的普遍理想粘合是否推出模有效下降？
- [A24](research/records.md#a24)　每个拓扑闭集都能作为可表闭子空间的支集吗？
- [A27](research/records.md#a27)　几何实现对纯净层总能恢复原函子并保持曲线与闭子空间的拉回吗？
- [C09](research/records.md#c09)　逐点单位轨道总构成 Zariski 层吗？
- [C13](research/records.md#c13)　任意有挠模都能从轨道、坐标理想和稳定子恢复吗？
- [C34](research/records.md#c34)　保留全部次数和全部有限参数子空间的张成维数能恢复射影等价类吗？
- [C36](research/records.md#c36)　限定为射影凸实解析闭曲线，全部带标记的秩能恢复射影等价类吗？
- [D10](research/records.md#d10)　相切是否迫使正次 Tor 非零？
- [D12](research/records.md#d12)　一般广义空间的幂级数点与相容的各阶喷射总是等价吗？
- [E08](research/records.md#e08)　截断是否总与取截面交换？
- [F09](research/records.md#f09)　强商必为正则商吗？
- [F13](research/records.md#f13)　底层有余积就能在带点模型取二元余积吗？
- [F15](research/records.md#f15)　再假设总范畴正则，任一内部等价关系都有商吗？
- [F25](research/records.md#f25)　允许全部松保点态射时，能否同时实现空空间和非空空间？
- [F33](research/records.md#f33)　开限制和态射粘合能否保证实现忠实、反映同构或保持拉回？
- [F45](research/records.md#f45)　几何实现加全部零维测试及换参，能否区分有限仿射图生成的纯净层？
- [F51](research/records.md#f51)　原开图不成基时，开图拓扑次典范与全忠实扩充仍然等价吗？
- [F53](research/records.md#f53)　原实现保持拉回且存在全忠实扩充，是否总能选取保持该拉回的全忠实扩充？
- [F56](research/records.md#f56)　允许任意满射上的平凡化时，几何实现还能恢复可逆内部模并保持张量与换参吗？
- [F63](research/records.md#f63)　能否省略基底标记，或只检查全局标量环没有非平凡幂等元？
- [F67](research/records.md#f67)　在有限自由条件下，剩余域纯不可分与局部幂等分解能否互相替代？
- [G04](research/records.md#g04)　纯净映射问题 A · 理想拉回普遍纯净是否推出可表闭浸入？
- [H06](research/records.md#h06)　纯净生成性是 Zariski 局部性质吗？
- [H08](research/records.md#h08)　允许两个生成元后还能自然生成泛理想吗？
- [H10](research/records.md#h10)　可约或非既约拟紧概形上的逆命题是否成立？
- [J04](research/records.md#j04)　两个平坦有限表示闭子族的重合轨迹总是闭子概形吗？
- [J13](research/records.md#j13)　对称性、单位限制、零环吸收性和典范单射能否保证张量降阶？
- [J16](research/records.md#j16)　仅凭张量升阶的对角能否恢复普通空间的同构类？
- [J17](research/records.md#j17)　张量对角能否恢复仿射可表空间？
- [J18](research/records.md#j18)　保持滤过余极限能否保证张量对角恢复？
- [J20](research/records.md#j20)　étale、fppf 或 fpqc 层能否由张量对角恢复？
- [J31](research/records.md#j31)　混合方向比较映射是否总是通常的微分？
- [J42](research/records.md#j42)　第一因子与乘法给出的映射在所有有限剩余域的有理点处是否必有可逆微分？
- [K05](research/records.md#k05)　所有有限阶矩阵值点及其直和、共轭和交织映射能恢复任意结合代数吗？
