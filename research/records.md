# 广义空间研究问题 · 逐题记录

[总表与关系图](../QUESTIONS.md) · [v5 分卷与审计](../reading/v5/README.md) · [版本纲领](../reading/v4/RESEARCH.md) · [维护说明](README.md)

状态按每道题的具体范围判断。原题、边界和延伸沿用 v4 的区分，专题归纳已入稿的结果或其明确提出的后续问题，讨论项包括纯净映射问题 C、D 和参数族问题 A–E 及其分支。讨论项所列文献是出发点。关联链接表示可对照阅读，严格的推导方向另见总表。

## A　测试代数、消失理想与局部化

<a id="a01"></a>

### A01　足够的测试族

**已证** · 边界 · [原稿 01 §4–5](../raw/01-foundations/general-spaces.tex#L109) · [原稿 37 命题 1](../raw/37-local-tests/local-tests.tex#L55) · [推论 3](../raw/37-local-tests/local-tests.tex#L91) · [定理 4](../raw/37-local-tests/local-tests.tex#L109) · [定理 7](../raw/37-local-tests/local-tests.tex#L141) · [定理 8](../raw/37-local-tests/local-tests.tex#L158) · [命题 9](../raw/37-local-tests/local-tests.tex#L180)

对有限表示的 $B$ 和有限生成 $I$，商环测试可直接恢复 $I$。若只准有限维局部代数或固定阶 Artin 代数，分别计算交核。给出次数或长度有界时的有效阶数和超界反例。

**结论**　设 $C=B/I$ 是域 $k$ 上的非零有限型代数。有限维局部测试能恢复 $I$。限制目标极大理想的 $N$ 次幂为零时，在 $C$ 中的交核为所有极大理想的 $N$ 次幂之交。交核为零当且仅当每个伴随素点处的局部环底层与其极大理想的 $N$ 次幂交为零。零维时最小指数为最大局部 Loewy 长度。若方程次数至多 $D$、无嵌入分量且最大余维为 $h$，最优通界为 $D^h$；一般情形有变量数与次数的显式递推界。可统一限制测试环的 $k$-维数当且仅当 $k$ 无限或 $C$ 有限维。

关联　[A09](#a09) · [C07](#c07) · [D04](#d04) · [J09](#j09) · [K05](#k05) · [K06](#k06)

<a id="a02"></a>

### A02　全局理想恢复

**已证** · 边界 · [原稿 01 §4–5](../raw/01-foundations/general-spaces.tex#L109) · [原稿 36 定理 2](../raw/36-global-recovery/global-recovery.tex#L65) · [推论 3](../raw/36-global-recovery/global-recovery.tex#L74) · [命题 4](../raw/36-global-recovery/global-recovery.tex#L86)

穿孔平面说明全局函数不足。对有限仿射覆盖的拟仿射对象，把 $\Gamma(\widetilde I)=I$ 改写成可由覆盖及交叠环计算的条件，区分单个理想与所有理想同时成立。

**结论**　拟紧拟仿射概形 $X$ 在全局环 $B$ 的谱中典范地写成 $D(J)$，其中 $J$ 有限生成。有限覆盖的等化子给出 $\Gamma(\widetilde I)=I:J^\infty$。单个理想可恢复当且仅当 $B/I$ 无非零 $J$-幂挠元；全部理想均可恢复当且仅当 $X$ 仿射，仅要求全部有限生成理想也等价。式 (3) 给出饱和与任意换环的比较。

关联　[A09](#a09) · [H02](#h02) · [H05](#h05) · [A03](#a03)

<a id="a03"></a>

### A03　换环与仿射化

**已证** · 边界 · [原稿 01 §6–7](../raw/01-foundations/general-spaces.tex#L185) · [原稿 36 定理 5](../raw/36-global-recovery/global-recovery.tex#L110) · [推论 6 与例 7–8](../raw/36-global-recovery/global-recovery.tex#L127) · [几何实现](../raw/36-global-recovery/global-recovery.tex#L158) · [定理 10](../raw/36-global-recovery/global-recovery.tex#L180)

无限余积已排除只靠忠实平坦的结论。找出有限表示条件，使 $S\otimes_R\mathcal O(V)\to\mathcal O(V_S)$ 为同构；分别测试单射性、满射性和非平坦换环。

**结论**　拟紧拟分离概形和有限仿射图的预层余极限均可用两个短正合列检验。平坦概形族在此范围内的核、余核分别为同一差映射余核的二阶、一阶 Tor。固定 $R\to S$ 时，对所有有限表示概形均单射或均满射各自等价于 $S$ 平坦。对全部广义空间，均单射等价于平坦且满足 Mittag-Leffler 条件；均满射等价于有限投射，也等价于均为同构。仅用全部概形作测试，结论不变。

关联　[A10](#a10) · [A13](#a13) · [A02](#a02) · [F39](#f39)

<a id="a04"></a>

### A04　严格相容的有限检验

**部分** · 延伸 · [02](../raw/02-local-geometry/local-geometry.tex) §3–5 · [卷 02 §3](../reading/v5/02-tests.tex#L61)

最大严格系统与逐点交核未必相同。对由有限个仿射对象及关系给出的预层，能否只在生成图和有限个交叠上求最大系统？给出终止证明或反例。

**进展**　有限仿射图的逐点余极限只需在生成图上求满足扩张等式且落在交核内的最大理想元组。各环为 Artin 环时，给定交核后的双向收紧有限步稳定。[余等化子反例](../reading/v5/02-tests.tex#L71)在有限表示环上给出严格降链 $(u^nt)$。这排除了该迭代的一般终止性，仍缺一般求解算法或不可判定性证明。

关联　[A11](#a11) · [G05](#g05)

<a id="a05"></a>

### A05　局部闭包的有效计算

**部分** · 边界 · [02](../raw/02-local-geometry/local-geometry.tex) §4–6 · [卷 02 §2](../reading/v5/02-tests.tex#L56)

第 9 章已有逐点商环判据。对有限表示的成员条件，给出能验证全部商环点局部隶属的有限证书；分别考察 Zariski 与 fppf 覆盖。

**进展**　若有有限个仿射点逐点覆盖环境，检验这些点的商环点就足够。覆盖后在每个测试上由拉回得到全部商环判据。若子函子也有这样的表示，Zariski 或 fppf 局部隶属可用有限覆盖和局部提升见证。一般表示下交核的有效计算、等式与覆盖的判定仍待解决。

关联　[A11](#a11) · [G06](#g06)

<a id="a06"></a>

### A06　零元检测与理想下降

**反例** · 延伸 · [02](../raw/02-local-geometry/local-geometry.tex) §7–8 · [原稿 15 §6–7](../raw/15-purity/purity.tex#L195)

最细检测拓扑已构造。判定理想函子在该拓扑下能否下降。若不能，给出具体覆盖筛与不能粘合的相容理想，比较 fpqc 与检测拓扑。

**进展**　一般命题已否定。整数环上由所有素数局部化生成的筛能普遍检测零元，局部理想却不下降。原稿 15 §6–7 还给出 fpqc ⊆ 理想下降拓扑 ⊆ 零元检测拓扑，后一个包含一般严格。[原稿 26 §6–8](../raw/26-pure-topology/pure-topology.tex#L170) 对每个非零基环证明 fpqc ⊊ 纯净拓扑 ⊊ 理想下降拓扑 ⊊ 零元检测拓扑。单点族的反例见[定理 9](../raw/26-pure-topology/pure-topology.tex#L223)。

关联　[A12](#a12) · [G07](#g07) · [A17](#a17) · [A18](#a18)

<a id="a07"></a>

### A07　统一的闭包比较

**已证** · 延伸 · [02](../raw/02-local-geometry/local-geometry.tex) §4、[09](../raw/09-intersection-geometry/intersection.tex) §4 · [原稿 15 §4–5](../raw/15-purity/purity.tex#L146) · [原稿 16 §2](../raw/16-pure-generation/generation.tex#L104) · [卷 02 §3](../reading/v5/02-tests.tex#L73) · [统一判据](../reading/v5/02-tests.tex#L80) · [概形分类](../reading/v5/02-tests.tex#L90)

对给定对象，刻画何时每个子函子的局部闭包、系统闭包和全局闭包都相等。分别给出每对相等的可检验条件，保留开子函子与射影点作为反例。

**结论**　固定检测零元的拓扑。全部子函子上系统闭包等于全局闭包，当且仅当每个严格理想系统由全局截面生成。局部闭包等于系统闭包，当且仅当任意点沿任一共同核为零的族取得的像能在覆盖上生成该点。两条件合取即三者相等。Zariski、étale 和 fppf 下同时相等恰要求每个非零环上的值为空。标准仿射 fpqc 下，概形的三闭包对全部子函子相等恰当且仅当它是若干域谱的不交并。两处严格包含分别由主开和射影直线上的有理点见证。

关联　[A11](#a11) · [H02](#h02) · [G05](#g05)

<a id="a08"></a>

### A08　广义点如何恢复空间与态射？

**已证** · 专题 · [原稿 01 §1–3](../raw/01-foundations/general-spaces.tex#L43) · [原稿 72 定理 1](../raw/72-geometric-realization/geometric-realization.tex#L74)

以仿射测试和万有元描述广义点，按元素范畴作仿射余极限；与全局函数给出的仿射化区分。

关联　[A03](#a03) · [B07](#b07) · [A22](#a22)

<a id="a09"></a>

### A09　在全部仿射测试上能恢复定义理想吗？

**已证** · 专题 · [原稿 01 §4–5](../raw/01-foundations/general-spaces.tex#L109) · [原稿 72 定理 5](../raw/72-geometric-realization/geometric-realization.tex#L251) · [原稿 73 命题 7.3](../raw/73-abstract-geometry/abstract-geometry.tex#L318)

商环点检测任意理想；严格相容理想系统与可表闭子空间反序对应。一般测试中，闭结构能从嵌入的零子预层恢复，当且仅当不同闭结构的零筛互异。只用约化仿射测试时，此条件已在一元多项式环上失效。

关联　[A01](#a01) · [A02](#a02) · [G04](#g04) · [K02](#k02) · [K18](#k18) · [A24](#a24) · [F37](#f37)

<a id="a10"></a>

### A10　忠实平坦换环总与取全局函数交换吗？

**反例** · 专题 · [原稿 01 §6–7](../raw/01-foundations/general-spaces.tex#L157)

无限余积给出反例；这不否定理想或截面的忠实平坦下降。

关联　[A03](#a03)

<a id="a11"></a>

### A11　局部成员关系何时给出可表闭包？

**已证** · 专题 · [原稿 02 §1–5](../raw/02-local-geometry/local-geometry.tex#L56)

在零元检测条件下用商环点的局部隶属检验；比较逐点交核和最大严格消失系统。

关联　[A05](#a05) · [A07](#a07) · [G05](#g05)

<a id="a12"></a>

### A12　怎样构造能检测零元的最细拓扑？

**已证** · 专题 · [原稿 02 §7–8](../raw/02-local-geometry/local-geometry.tex#L221)

要求筛在每次换环后共同核为零。理想能否下降是另一个问题。

关联　[A06](#a06) · [G07](#g07) · [A15](#a15) · [K07](#k07)

<a id="a13"></a>

### A13　基变换有哪些伴随与保持性？

**已证** · 专题 · [原稿 01 §6–7](../raw/01-foundations/general-spaces.tex#L157)

在取点函子范畴中给出三重伴随及传递性；全局函数比较的额外条件另列。

关联　[A03](#a03) · [F07](#f07) · [K17](#k17)

<a id="a14"></a>

### A14　如何描述点附近的芽与无穷小邻域？

**已证** · 专题 · [原稿 02 §1–2](../raw/02-local-geometry/local-geometry.tex#L56) · [原稿 72 定理 2](../raw/72-geometric-realization/geometric-realization.tex#L97) · [内在结构层](../raw/72-geometric-realization/geometric-realization.tex#L122)

沿测试仿射开集取芽，分别使用局部环、剩余域和无穷小测试；有限表示性控制与滤过余极限的比较。

关联　[B04](#b04) · [D03](#d03) · [A22](#a22) · [A25](#a25)

<a id="a15"></a>

### A15　有限覆盖下怎样刻画纯净拓扑？

**已证** · 专题 · [原稿 26 定理 2、推论 4](../raw/26-pure-topology/pure-topology.tex#L74)

普遍零元检测、理想粘合与模有效下降在有限生成筛上选出同一类覆盖。模的部分引用 Joyal–Tierney 定理。有限性指支数。

关联　[A12](#a12) · [A16](#a16) · [A18](#a18) · [D13](#d13) · [A23](#a23)

<a id="a16"></a>

### A16　非平坦覆盖下怎样下降理想与子模？

**已证** · 专题 · [原稿 26 定理 5](../raw/26-pure-topology/pure-topology.tex#L118)

对任意使模有效下降的筛，下降商映射再取核。子模换环取像。纯净层化保持全局函数、严格相容理想系统及两种零点闭包，见[命题 6](../raw/26-pure-topology/pure-topology.tex#L155)。

对有限纯净覆盖，[原稿 33 命题 5](../raw/33-orbit-sheaves/orbit-sheaves.tex#L128) 直接用余核上的单射性下降子模，无须先调用模的有效下降。

关联　[A06](#a06) · [A07](#a07) · [A15](#a15) · [G07](#g07) · [C29](#c29)

<a id="a17"></a>

### A17　纯净覆盖总有 fpqc 细化吗？

**反例** · 专题 · [原稿 26 定理 7](../raw/26-pure-topology/pure-topology.tex#L170)

任意特征下，二次锥面的有限参数化有模左逆。平坦换环保持冒号理想，排除了忠实平坦细化。

关联　[A15](#a15) · [A06](#a06)

<a id="a18"></a>

### A18　理想下降覆盖总能细化为有限纯净覆盖吗？

**反例** · 专题 · [原稿 26 定理 8](../raw/26-pure-topology/pure-topology.tex#L201)

不可数代数闭域上，用所有至多可数点集的局部化覆盖仿射直线。任意换环后理想均可粘合，有限多支却漏掉闭点。

关联　[A06](#a06) · [A15](#a15) · [A19](#a19)

<a id="a19"></a>

### A19　无限覆盖上的普遍理想粘合是否推出模有效下降？

**反例** · 专题 · [原稿 27 定理 2](../raw/27-module-descent/module-descent.tex#L91)

原稿 26 定理 8 的可数点集局部化族已经给出反例：对任意不可数代数闭域 $k$，在 $k[t]$ 上以模有限相容而不可全局提升的函数族扭转局部模的首分量分裂，构造满足余循环却不有效的下降数据。该覆盖仍可在任意换环后粘合理想。局部模未要求有限生成，有限表示情形不在本结论范围内。

关联　[A16](#a16) · [A18](#a18) · [E12](#e12)

<a id="a20"></a>

### A20　仿射可表性是否纯净局部？

**已证** · 专题 · [原稿 26 §8](../raw/26-pure-topology/pure-topology.tex#L234)

对纯净层，利用模下降的对称幺半结构下降交换代数，再粘合表示同构。

关联　[A15](#a15) · [A21](#a21)

<a id="a21"></a>

### A21　一般概形的下降数据何时对纯净覆盖有效？

**已证** · 专题 · [原稿 28 定理 3](../raw/28-scheme-descent/scheme-descent.tex#L93) · [例 4](../raw/28-scheme-descent/scheme-descent.tex#L102)

沿有限纯净仿射覆盖，一般概形下降数据有效当且仅当具有不变仿射开覆盖。[引理 1](../raw/28-scheme-descent/scheme-descent.tex#L59) 直接证明普遍商拓扑，命题 2 下降已有概形之间的态射。二次 Galois 扩张的双原点直线给出经典非有效数据（Stacks Tag 03FN），说明普通仿射开覆盖不足。此结论不涉及任意无限理想下降覆盖。

关联　[A20](#a20) · [A19](#a19) · [A23](#a23)

<a id="a22"></a>

### A22　全部测试谱怎样实现为局部环化空间，何时恢复概形？

**已证** · 专题 · [原稿 72 定理 2](../raw/72-geometric-realization/geometric-realization.tex#L97) · [定理 3](../raw/72-geometric-realization/geometric-realization.tex#L122) · [定理 4](../raw/72-geometric-realization/geometric-realization.tex#L149) · [推论 4.1](../raw/72-geometric-realization/geometric-realization.tex#L170) · [定理 7](../raw/72-geometric-realization/geometric-realization.tex#L418)

对任意广义 $R$-空间 $X$，用域值点对扩域取商，按全部测试谱给终拓扑。开集与可表开子函子对应。相容正则截面构成结构层，茎的单位由域值求值检测。内在局部环到测试局部环的典范同态未必可逆。

**结论**　实现 $\rho X$ 是全部测试谱在局部环化空间中的余极限。对任意局部环化空间 $T/R$，有 $\operatorname{Hom}(\rho X,T)\simeq\operatorname{Nat}(X,h_T)$。对有小坐标环仿射开覆盖的概形，余单位是同构。由这类概形表示的充要条件是 Zariski 层性及配有小截面环、评价为同构的开覆盖。

关联　[A08](#a08) · [A14](#a14) · [A23](#a23) · [A27](#a27) · [A28](#a28) · [F26](#f26) · [F27](#f27) · [F65](#f65) · [F66](#f66)

<a id="a23"></a>

### A23　纯净层化是否保持局部环化空间实现？

**已证** · 专题 · [原稿 72 商拓扑](../raw/72-geometric-realization/geometric-realization.tex#L186) · [结构层等化子](../raw/72-geometric-realization/geometric-realization.tex#L201) · [推论 4.3](../raw/72-geometric-realization/geometric-realization.tex#L212)

沿原稿 26 的有限纯净覆盖，任意局部环化空间 $T/R$ 的受限点函子都是层。用商拓扑下降连续映射，再在任意开集上用环层等化子下降截面拉回，沿满射检验茎的局部性。目标无需有仿射开覆盖。

**结论**　若 $J\subseteq J_{\rm pur}$，层化单位诱导 $\rho X\simeq\rho(a_J X)$。包含 Zariski、fpqc 与有限纯净层化。此结论不涉及概形对象下降数据的有效性。

关联　[A15](#a15) · [A21](#a21) · [A22](#a22) · [A27](#a27) · [F31](#f31) · [F66](#f66)

<a id="a24"></a>

### A24　每个拓扑闭集都能作为可表闭子空间的支集吗？

**反例** · 专题 · [原稿 72 定理 5](../raw/72-geometric-realization/geometric-realization.tex#L251) · [反例 5.1](../raw/72-geometric-realization/geometric-realization.tex#L261)

根理想系统在换环后要再取根，而可表闭浸入要求理想严格扩张。在域上把仿射直线按 $a\sim a^2$ 生成的关系取商。零类是闭点。若有可表闭结构，其在仿射直线上的理想须满足 $(t^d)=(t^{2d})$，其中 $d\ge1$，矛盾。沿层化单位拉回表明 Zariski 层化后反例仍成立。

关联　[A09](#a09) · [A22](#a22) · [A23](#a23) · [A29](#a29) · [F65](#f65)

<a id="a25"></a>

### A25　平方零拉回条件如何给出切模、换基和提升之间的差？

**已证** · 专题 · [原稿 72 定理 6](../raw/72-geometric-realization/geometric-realization.tex#L314) · [边界例](../raw/72-geometric-realization/geometric-realization.tex#L389) · [张量换基反例](../raw/72-geometric-realization/geometric-realization.tex#L398)

若 $X$ 保持沿平方零满射的拉回，$D_x(M)$ 为 $X(A\ltimes M)\to X(A)$ 在 $x$ 处的纤维，则它对 $M$ 加性。对 $A\to B$ 和 $B$-模 $N$ 有 $D_x(\operatorname{Res}_A N)\simeq D_{x_B}(N)$。这不保证切模直接张量换基。

**结论**　核为 $I$ 的平方零扩张上的提升集若非空，是 $D_x(I)$ 的主齐性集。双重拉回给出唯一差向量，三重拉回给出加法公式。提升存在性还需另外检验。

关联　[A14](#a14) · [A26](#a26) · [A30](#a30) · [B10](#b10)

<a id="a26"></a>

### A26　平方零拉回条件下，小余切模存在的充要条件是什么？

**已证** · 专题 · [原稿 72 余切换基](../raw/72-geometric-realization/geometric-realization.tex#L337) · [命题 6.1](../raw/72-geometric-realization/geometric-realization.tex#L345) · [有限支撑序列](../raw/72-geometric-realization/geometric-realization.tex#L408)

在 A25 的假设下，$D_x$ 由小 $A$-模表示当且仅当它保所有小积且在余生成元 $E=\operatorname{Hom}_{\mathbb Z}(A,\mathbb Q/\mathbb Z)$ 处的取值小。先由平方零拉回得到保核，再在 $E$ 的幂中取承载通用元的最小子模。各测试均可表时，余切模满足张量换基。有限支撑序列给出满足平方零拉回却不保无限积的例子。

关联　[A25](#a25) · [A30](#a30)

<a id="a27"></a>

### A27　几何实现对纯净层总能恢复原函子并保持曲线与闭子空间的拉回吗？

**反例** · 专题 · [原稿 72 第 11 节](../raw/72-geometric-realization/geometric-realization.tex#L359) · [曲线拉回](../raw/72-geometric-realization/geometric-realization.tex#L381) · [例 7.1](../raw/72-geometric-realization/geometric-realization.tex#L443)

取域上 Zariski 局部主理想的纯净层 $X$。两点底空间的两个茎都是 $k$，恢复映射逐测试为 $I\mapsto D(I)$。它在双数环上不单，在二元多项式环上不满。

**结论**　$I^m=0$ 给出的闭子空间都实现为指向同一零点的 $\operatorname{Spec}k$，而沿 $t\mapsto(t)$ 的拉回分别有长度 $m$。所以即使对纯净层，几何实现也会丢失厚度，且一般不保持纤维积。

关联　[A22](#a22) · [A23](#a23) · [A28](#a28) · [C29](#c29) · [I01](#i01) · [D14](#d14) · [F65](#f65)

<a id="a28"></a>

### A28　有限型仿射图生成的纯净层何时由几何实现恢复？

**部分** · 专题 · [原稿 72 第 14 节](../raw/72-geometric-realization/geometric-realization.tex#L454) · [原稿 74 定理 7](../raw/74-internal-geometry/internal-geometry.tex#L356) · [零类判据](../raw/74-internal-geometry/internal-geometry.tex#L369)

对有限型仿射概形的有限图，先取点函子的余极限再作纯净层化。寻求只用图中代数与关系判定 $X\to h_{\rho X}$ 单射、满射的条件，并在实现固定时区分所得纯净层。A22 处理有可表仿射开覆盖的情形，A27 说明仅凭层条件不够。

**进展**　F45 给出三个有限表示仿射对象构成的有限图。其纯净层到实现的点函子为分裂满射，在多项式环上不单射，且全部零维测试无法区分该层与终层。一般有限图的单射性和满射性判据仍待研究。

关联　[A22](#a22) · [A23](#a23) · [A27](#a27) · [F36](#f36) · [F45](#f45)

<a id="a29"></a>

### A29　有限型仿射图上哪些相容根理想系统能提升为严格理想系统？

**待研究** · 讨论 · [原稿 72 闭支集问题](../raw/72-geometric-realization/geometric-realization.tex#L456)

给定有限图上的根理想，沿每条箭头扩张后取根相容。要求选取同根的理想，使全部箭头同时满足严格扩张等式。求可检验的存在判据，尤其要处理同一对对象间两条不同箭头造成的约束。

关联　[A09](#a09) · [A24](#a24)

<a id="a30"></a>

### A30　何时底空间局部维数、茎的 Krull 维数与切空间维数相等？

**待研究** · 讨论 · [原稿 72 维数与正则性](../raw/72-geometric-realization/geometric-realization.tex#L458)

在域上考虑满足 A25 假设且余切模有限局部自由的纯净层。先固定有理闭点，比较底空间上过该点的不可约闭集链、内在茎的素理想链及双数测试给出的切空间维数。求维数相等的条件，并在茎为 Noether 局部环时比较正则性与平方零提升存在性。

关联　[A22](#a22) · [A25](#a25) · [A26](#a26)

## B　理想运算、代数值与截面

<a id="b01"></a>

### B01　正特征自然理想运算

**已证** · 原题 · [03](../raw/03-ideal-space/ideal-space.tex) §5–6 · [v4 审校](../reading/v4/AUDIT.md)

见[定理 4A](../reading/v4/general-space.tex#L2368)与[引理 4B](../reading/v4/general-space.tex#L2415)，PDF 第 84–88 页。对特征为素数的任意域、有限元数、任意生成族且沿全部代数同态严格自然的理想运算，有限和与积及各阶 Frobenius 幂连同零、单位已足够。引理 4B 判定普遍包含，规范形由上集的极小元唯一确定。

**进展**　按 v4 的普遍证明结题，有限程序仅作辅助核验。

关联　[B09](#b09) · [B02](#b02) · [B03](#b03)

<a id="b02"></a>

### B02　一般底环的系数理想

**已证** · 原题 · [03](../raw/03-ideal-space/ideal-space.tex) §6 · [原稿 16 §6](../raw/16-pure-generation/generation.tex#L189) · [原稿 20 定理 3](../raw/20-ideal-operations/ideal-operations.tex#L104) · [命题 4](../raw/20-ideal-operations/ideal-operations.tex#L143) · [定理 5](../raw/20-ideal-operations/ideal-operations.tex#L171)

分类任意交换底环上的自然理想运算。先对含平方零元的环和混合特征商环，判定系数理想加权的幂和能描述哪些运算；给出所需附加生成元或反例。

**结论**　任意交换幺环上，固定有限个输入，要求沿全部代数同态与理想扩张严格交换。以泛线性式的 $d$ 次幂的所有系数生成 $D_d$。每个运算都可写成底环理想加权的 $D_d$ 的有限积之和。分拆上的系数表唯一，表间的包含与换环可逐格检验。式 (7) 给出整数权重的素数赋值公式。

关联　[B01](#b01) · [B03](#b03) · [B15](#b15) · [B16](#b16) · [B17](#b17) · [H07](#h07) · [K03](#k03)

<a id="b03"></a>

### B03　小测试与全部生成族

**已证** · 边界 · [03](../raw/03-ideal-space/ideal-space.tex) §2、5 · [原稿 16 §6](../raw/16-pure-generation/generation.tex#L189) · [原稿 20 定理 9](../raw/20-ideal-operations/ideal-operations.tex#L258) · [定理 10](../raw/20-ideal-operations/ideal-operations.tex#L281) · [命题 11](../raw/20-ideal-operations/ideal-operations.tex#L305)

特征零域上，主理想测试足够。正特征域上，第 89 页给出[两式的最小区分规模](../reading/v4/general-space.tex#L2492)，第 90 页给出[固定生成元数的恢复判据](../reading/v4/general-space.tex#L2515)。一般底环上，哪些运算可由有限生成元测试唯一确定？

**结论**　全部有限生成输入总能恢复运算。固定每个输入至多有 $m$ 个生成元时，式 (8)、(9) 由可见系数给出最小和最大延拓，二者相等恰好刻画唯一恢复。对给定有限表达式，式 (10) 判定是否存在统一有限上界，式 (11) 将寻找最小规模化为有限次底环理想运算与包含判断。

关联　[B01](#b01) · [B02](#b02) · [B16](#b16) · [B17](#b17) · [H07](#h07)

<a id="b04"></a>

### B04　理想空间的高阶邻域

**已证** · 延伸 · [原稿 32 定理 1](../raw/32-ideal-lifts/ideal-lifts.tex#L48) · [推论 2 与三阶反例](../raw/32-ideal-lifts/ideal-lifts.tex#L71) · [平坦商](../raw/32-ideal-lifts/ideal-lifts.tex#L104) · [相容塔](../raw/32-ideal-lifts/ideal-lifts.tex#L129) · [邻域比较](../raw/32-ideal-lifts/ideal-lifts.tex#L163)

从 [原稿 03 §7–8](../raw/03-ideal-space/ideal-space.tex#L192) 的平方零方向出发，描述三阶截断环中理想提升的存在、纤维和迭代相容性，并比较两类幂零邻域。

**结论**　将 $K\subseteq A[t]/(t^r)$ 提升至模 $t^{r+1}$ 时，不限垂直核总有完整逆像。指定核 $Dt^r$ 后，先要求 $D$ 包含 $K$ 中纯最高次项的系数理想，再检验唯一的障碍类是否在 $\operatorname{Ext}^1_A(K/tK,A/D)$ 中消失；非空纤维上 $\operatorname{Hom}_A(K/tK,A/D)$ 的作用自由且传递。相容塔与 $A[[t]]$ 的 $t$-进闭理想一一对应。两种邻域在 $A$ 上相等恰当且仅当幂零根为幂零理想；有限生成情形有最优指数界。

关联　[B10](#b10) · [B06](#b06) · [D03](#d03)

<a id="b05"></a>

### B05　自然标量的分类

**已证** · 延伸 · [原稿 29 定理 1](../raw/29-tensor-scalars/tensor-scalars.tex#L52) · [定理 2](../raw/29-tensor-scalars/tensor-scalars.tex#L99) · [定理 3](../raw/29-tensor-scalars/tensor-scalars.tex#L109)

对 $A\mapsto A^{\otimes_R n}$，任意自然标量由有限正交幂等分量分别选择一个槽位和允许的恒等/Frobenius 幂唯一决定。置换轨道由槽多项式的无序多重集分类；若 $k$ 个非空槽，轨道大小为 $n!/(n-k)!$。非零底环上所有扩张标量比较均为同构仅在 $n=1$ 且标量为恒等时成立。

关联　[B11](#b11) · [B06](#b06)

<a id="b06"></a>

### B06　代数值函子的迭代

**已证** · 延伸 · [原稿 30 定理 1](../raw/30-idempotent-iteration/idempotent-iteration.tex#L55) · [定理 2](../raw/30-idempotent-iteration/idempotent-iteration.tex#L101) · [定理 3 与推论 4](../raw/30-idempotent-iteration/idempotent-iteration.tex#L117)

指定自然同构 $\mu:T^2\simeq T$ 后，存在唯一单子单位当且仅当乘法两侧相容、$T$ 在 $\Hom(X,TY)$ 上单射且 $\mu_X^{-1}$ 可逐点沿 $T$ 提升。Frobenius 像的严格幂等性不足以保证单位存在；有界 Frobenius 幂零性下有限步稳定恰等价于约化环完美，最早指标为杀掉幂零根的最小 Frobenius 指数。固定指数的相应全子范畴上稳定像自然同构于约化，并具有单位；逐点有限稳定不保证统一有限步。

关联　[B11](#b11) · [B05](#b05)

<a id="b07"></a>

### B07　从少量基箭头恢复截面

**部分** · 延伸 · [06](../raw/06-value-systems/systems.tex) §2、[07](../raw/07-base-examples/examples.tex) §9 · [卷 01 §1](../reading/v5/01-indexed.tex#L29)

超出余笛卡尔截面的情形，寻找限制函子全忠实或本质满的具体假设。对有限维向量空间比较只准同构、单射与增加一种降秩映射后的自然子空间。

**进展**　对有限维向量空间，保留全部单射后，指定非零箭头 $k^n\to k^m$ 恰好排除 $m<d\le n$ 的阈值。零映射不加限制。一般系统上限制函子的全忠实性与本质满性仍待研究。

关联　[B12](#b12) · [B13](#b13) · [F08](#f08)

<a id="b08"></a>

### B08　理想空间的开子空间和概形值态射由什么决定？

**已证** · 专题 · [原稿 03 §3–4](../raw/03-ideal-space/ideal-space.tex#L113)

可表开集对应基底上一对包含的开集；概形值态射由单位理想截面决定。非零底环上理想空间不可由概形表示。

关联　[H07](#h07) · [H08](#h08)

<a id="b09"></a>

### B09　特征零域上的有限元自然理想运算如何分类？

**已证** · 专题 · [原稿 03 §5](../raw/03-ideal-space/ideal-space.tex#L150)

指数上集给出规范描述；主理想输入已能检测。这里允许输入理想无限生成。

关联　[B01](#b01) · [B03](#b03)

<a id="b10"></a>

### B10　平方零扩张中的理想提升保留哪些数据？

**已证** · 专题 · [原稿 03 §7–8](../raw/03-ideal-space/ideal-space.tex#L192) · [v4 §10.8](../reading/v4/general-space.pdf)

用垂直核与商模中的图描述提升；形式邻域的比较另见阅读稿 §10.8。

关联　[B04](#b04) · [D03](#d03)

<a id="b11"></a>

### B11　代数值恒等函子的自然自态射有哪些？

**已证** · 专题 · [原稿 08 §1–5](../raw/08-algebra-valued/algebra.tex#L51)

比较泛元素的加法与乘法系数，按正交幂等元分量分类；自然标量不自动给出扩张标量相容性。

关联　[B05](#b05) · [B06](#b06)

<a id="b12"></a>

### B12　改变允许的基箭头会怎样改变自然子空间？

**已证** · 专题 · [原稿 07 §2–9](../raw/07-base-examples/examples.tex#L72)

在文中线性空间模型中分别得到任意维数子集、上闭子集、零与全空间两种选择。混合箭头的恢复另列。

关联　[B07](#b07) · [E03](#e03)

<a id="b13"></a>

### B13　如何统一固定取值与可变取值、描述截面间态射？

**已证** · 专题 · [原稿 06 §1–5](../raw/06-value-systems/systems.tex#L48)

用投影的截面和跨系统的比较映射描述；先换系统再作垂直比较。

关联　[B07](#b07) · [F08](#f08)

<a id="b14"></a>

### B14　收缩图能否从幂等算子恢复？

**已证** · 专题 · [原稿 06 §9–10](../raw/06-value-systems/systems.tex#L252)

严格幂等自函子还配有从基到其像的指定同构，以此恢复收缩图；需保留该识别数据。

关联　[E06](#e06) · [F11](#f11)

<a id="b15"></a>

### B15　一般底环上哪些幂运算不可省？

**已证** · 专题 · [原稿 20 定理 6](../raw/20-ideal-operations/ideal-operations.tex#L197) · [§7](../raw/20-ideal-operations/ideal-operations.tex#L225)

允许系数理想、任意和与有限积时，在非零底环上只需且不能删去 $D_1$ 及所有在底环中不可逆的素数 $p$ 对应的 $D_{p^j}$，其中 $j\ge1$。一个给定运算可写成加权普通幂和，当且仅当每个行和向量下的全一次分拆与单部件分拆的系数理想相同。

关联　[B01](#b01) · [B02](#b02) · [B09](#b09)

<a id="b16"></a>

### B16　何时每个自然理想运算都有有限表达式？

**已证** · 专题 · [原稿 20 定理 7](../raw/20-ideal-operations/ideal-operations.tex#L233)

固定任意正的有限元数，全部运算都可写为有限个系数理想加权的分拆乘积之和，当且仅当底环为 Noether 环。必要性在主理想上由严格递增的理想列检出。

关联　[B02](#b02) · [B03](#b03) · [H07](#h07)

<a id="b17"></a>

### B17　定义在生成元数有界的理想上的运算总能延拓吗？

**已证** · 专题 · [原稿 20 定理 12](../raw/20-ideal-operations/ideal-operations.tex#L328) · [泛环判据](../raw/20-ideal-operations/ideal-operations.tex#L342)

每个输入至多由 $m\ge1$ 个元素生成，或 Zariski 局部满足这个界时，严格自然运算都能延拓到任意理想。证明使用独立的泛可逆矩阵和行列式消去。可能的延拓有最大元与最小元。

关联　[B02](#b02) · [B03](#b03) · [H07](#h07)

<a id="b18"></a>

### B18　哪些射影态射给出自然理想运算的生成元？

**已证** · 专题 · [原稿 25 命题 8](../raw/25-projective-descent/projective-descent.tex#L365) · [组合](../raw/25-projective-descent/projective-descent.tex#L380)

在有限自由源上，对称代数中的 $x^d$ 保留多项式系数，输出坐标理想为 $D_d(I)$。全体单项式给出 $I^d$。输出张量积实现理想积，再取系数理想加权的和与有限输入的有向并，得到 B02 的所有运算。

关联　[B02](#b02) · [B15](#b15) · [C26](#c26)

<a id="b19"></a>

### B19　两条理想运算都有次数界时，最少需要几个生成元？

**已证** · 专题 · [原稿 25 定理 9](../raw/25-projective-descent/projective-descent.tex#L394) · [下界](../raw/25-projective-descent/projective-descent.tex#L406)

非零底环上，固定正的有限元数。两条严格自然运算都能按式 (12) 表示，且每项每个输入的总次数至多 $D\ge1$。若 $p$ 是最小不可逆素数，统一最小生成元数为 $\lceil D/(p-1)\rceil$，否则主理想足够。下界由 $I^D$ 和 $D_p(I)I^{D-p}$ 在 $D\ge p$ 时给出。只知其中一条有界时回到 B03。

关联　[B02](#b02) · [B03](#b03) · [B15](#b15) · [B18](#b18) · [B20](#b20)

<a id="b20"></a>

### B20　无次数界时能否用一组可数泛理想作测试？

**已证** · 专题 · [原稿 25 定理 10](../raw/25-projective-descent/projective-descent.tex#L416)

为每个输入取一行可数多个变量。取泛值给出全部严格自然运算与在每行有限块的独立泛可逆线性替换下不变的理想之间的保序同构。这一次求值可携带无穷信息。

关联　[B02](#b02) · [B03](#b03) · [B17](#b17) · [B19](#b19)

## C　朴素射影化与关联几何

<a id="c01"></a>

### C01　有幂零元的射影态射

**已证** · 边界 · [01](../raw/01-foundations/general-spaces.tex) §11 · [原稿 21 定理 3](../raw/21-projective-morphisms/projective-morphisms.tex#L81) · [推论 4](../raw/21-projective-morphisms/projective-morphisms.tex#L131)

整环上的齐次分类已知。对 $k[\epsilon]/(\epsilon^2)$，模掉多项式单位的作用，分类可沿缩放下降的向量多项式，给出齐次代表存在与唯一的障碍。

**结论**　对偶数环上，能下降的非零向量多项式必有齐次代表，次数唯一，两个齐次代表相差常数单位。式 (4) 逐次判别可下降性，式 (5) 给出非零约化类上的提升纤维。对任意交换幺环和零次部分等于底环的非负分次仿射锥，结论推广为在底环谱的有限开闭分片上齐次。

关联　[C10](#c10) · [C22](#c22) · [C23](#c23) · [C24](#c24) · [B02](#b02) · [K04](#k04)

<a id="c02"></a>

### C02　由轨道恢复模

**已证** · 边界 · [01](../raw/01-foundations/general-spaces.tex) §11、[03](../raw/03-ideal-space/ideal-space.tex) §9 · [原稿 18 §1–4](../raw/18-orbit-reconstruction/orbit-reconstruction.tex#L140)

非零有限维域情形成立。对有限生成投射模和有挠模分别考察 $X\mapsto\mathbb P_{0,X}$ 反映同构的范围；再加入坐标理想或稳定子，比较恢复能力。

**结论**　对给定的线性映射，轨道函子总反映其可逆性。若只给定轨道函子间的自然同构，则任意交换幺环上的可数生成模均可恢复，有限生成时线性提升唯一到整体单位倍。第 4 节给出一般提升判据及可数生成时的非唯一性例子。无生成元限制的反例与附加数据的作用见 C13、C15。

关联　[C10](#c10) · [C08](#c08) · [C13](#c13) · [C14](#c14) · [C15](#c15) · [C16](#c16) · [K08](#k08) · [K12](#k12)

<a id="c03"></a>

### C03　局部生成元与层化

**已证** · 延伸 · [01](../raw/01-foundations/general-spaces.tex) §10、[03](../raw/03-ideal-space/ideal-space.tex) §9、[06](../raw/06-value-systems/systems.tex) §8 · [原稿 16 §6–7](../raw/16-pure-generation/generation.tex#L189) · [原稿 25 定理 1](../raw/25-projective-descent/projective-descent.tex#L106) · [换环](../raw/25-projective-descent/projective-descent.tex#L118) · [证明](../raw/25-projective-descent/projective-descent.tex#L130)

一维层化与幺模部分已经辨认。对不生成单位理想的多列坐标，描述轨道预层的层化及其到坐标理想空间的纤维，检验哪些局部向量可粘合。

**结论**　对 $n\ge1$ 个坐标，Zariski、étale、fppf、fpqc 四种集合层化一致。非有限生成理想上方为空。对有限生成的 $I\subseteq A$，取 $B=A/\operatorname{Ann}_A(I)$，纤维由可逆 $B$-模 $L$ 及满射 $B^n\to I\otimes_B L$ 的同构类给出。换环后须重取像理想和消去子。局部轨道何时可由全局元组表示见 C25。

关联　[C09](#c09) · [C25](#c25) · [C26](#c26) · [I01](#i01) · [I03](#i03)

<a id="c04"></a>

### C04　极值构型的轨道

**待研究** · 原题 · [05](../raw/05-incidence-geometry/incidence.tex) §9–10

有限射影平面的最大弧大小已知。按 $q$ 及特征列出达到上界的构型在射影线性群下的等价类，再比较半线性群。先核对已有分类，再计算小域的代表和稳定子。

关联　[C12](#c12) · [C07](#c07)

<a id="c05"></a>

### C05　从关联像恢复见证

**已证** · 原题 · [原稿 05 §5–8、10](../raw/05-incidence-geometry/incidence.tex#L169) · [原稿 58 两束直线](../raw/58-witness-recovery/witness-recovery.tex#L52) · [定理 1](../raw/58-witness-recovery/witness-recovery.tex#L79) · [局部存在](../raw/58-witness-recovery/witness-recovery.tex#L110) · [唯一性](../raw/58-witness-recovery/witness-recovery.tex#L129) · [双数](../raw/58-witness-recovery/witness-recovery.tex#L154) · [通用矩阵](../raw/58-witness-recovery/witness-recovery.tex#L167) · [两种吹起](../raw/58-witness-recovery/witness-recovery.tex#L183)

固定关联图和遗忘投影。何时由实际像恢复辅助对象、何时仅恢复消去理想？分别要求逐点唯一、局部唯一和自然截面，以直线束及退化秩为测试。

**结论**　设遗忘投影为 $q:C\to Y$。对域上的分离有限型概形，全部仿射测试上的见证至多一个，当且仅当每个几何纤维至多一个几何点且相对切空间为零。两个已给见证在 Zariski 或 fpqc 覆盖后相等即相等。自然选择等价于存在 $Y$ 上的自映射 $e:C\to C$ 使它与核对两投影的复合相等；此条件也适用于集合值广义空间。若 $q$ 固有，自然选择恰为从概形论像到 $C$ 的截面。相同实际像未必有相同的选择性质。

对 $n$ 行矩阵，含其像的秩 $r<n$ 直和因子 fpqc 局部存在，当且仅当其行模局部至多由 $r$ 元生成，亦即 Zariski 局部存在。已知存在时，固定环上唯一等价于 $r$ 阶子式理想的零化子为零；任意换环后唯一则要求该理想为单位理想。通用行列式概形的低秩点附近，平坦换基也不能选取见证。吹起固定一组列的子式理想保留像见证，吹起全部同阶子式理想还保留核见证。

关联　[C11](#c11) · [D02](#d02) · [J05](#j05) · [C07](#c07)

<a id="c06"></a>

### C06　线性作图的最少辅助对象

**已证** · 原题 · [05](../raw/05-incidence-geometry/incidence.tex) §10 · [原稿 62 模型](../raw/62-linear-constructions/linear-constructions.tex#L75) · [五步下界](../raw/62-linear-constructions/linear-constructions.tex#L110) · [公式下界](../raw/62-linear-constructions/linear-constructions.tex#L137) · [深度](../raw/62-linear-constructions/linear-constructions.tex#L164) · [临界构造](../raw/62-linear-constructions/linear-constructions.tex#L175) · [扭三次](../raw/62-linear-constructions/linear-constructions.tex#L204) · [电路下界](../raw/62-linear-constructions/linear-constructions.tex#L234) · [分块上界](../raw/62-linear-constructions/linear-constructions.tex#L256) · [换环](../raw/62-linear-constructions/linear-constructions.tex#L281) · [原稿 66 分类](../raw/66-conic-cost/conic-cost.tex#L47) · [五步图判据](../raw/66-conic-cost/conic-cost.tex#L74) · [共用首线](../raw/66-conic-cost/conic-cost.tex#L147) · [七步构造](../raw/66-conic-cost/conic-cost.tex#L173) · [八步下界](../raw/66-conic-cost/conic-cost.tex#L206)

固定标架、系数域、允许的交与联结及退化规则。对圆锥曲线、有理正规曲线给出构造上界和相同模型下的下界，区分辅助对象数与步骤数。

**结论**　任意域上取一个标准输入 $[s:w:0:\cdots:0]$ 和目标 $[s^n:s^{n-1}w:\cdots:w^n]$，预置常量子空间免费，每次二元交或联结算一步，输出计入。下界只需泛点正确，上界逐步分裂且可任意换环。圆锥曲线最少五步、四个不同的非常量辅助对象、四轮；扭三次曲线最少六步。

**高维界**　不复用中间结果时，最少步数 $F_n=2n+1$。最少并行轮数为 $\max\{4,1+\lceil\log_2(n+2)\rceil\}$。允许复用时，最少步数 $S_n$ 为对数阶，最少不同的非常量辅助对象数为 $S_n-1$。下界用逐门 Plücker 次数，上界用加法链复制坐标块。例如 $13\le S_{64}\le23$。此处解决上下界问题，未给出所有 $n\ge4$ 的逐维精确电路规模，也不计制作常量标架的成本。

**指定参数**　同一平面内给定一次输入与二次型基目标，允许复用。恰需五步当且仅当泛点的输入输出连线通过定点，且在某个有理参数处输入与输出重合。有中心而无重合恰需六步。无中心时，命题 5 的两对参数判据决定能否六步完成；若域至少有五个元素，判据自动满足。其余情形需七步，唯一例外是二元域上交换割线两交点，恰需八步。这里计算泛点作图，不是拟合有限值表。

关联　[C11](#c11) · [C05](#c05)

<a id="c07"></a>

### C07　有限域上的检测层次

**已证** · 延伸 · [原稿 05 §8–10](../raw/05-incidence-geometry/incidence.tex#L237) · [原稿 59 定理 1](../raw/59-finite-detection/finite-detection.tex#L81) · [有限 étale 反例](../raw/59-finite-detection/finite-detection.tex#L103) · [有限二次构型](../raw/59-finite-detection/finite-detection.tex#L136) · [闭方程维数界](../raw/59-finite-detection/finite-detection.tex#L174) · [重数递推](../raw/59-finite-detection/finite-detection.tex#L195) · [整除公式](../raw/59-finite-detection/finite-detection.tex#L212) · [方向域](../raw/59-finite-detection/finite-detection.tex#L244) · [混合扩域](../raw/59-finite-detection/finite-detection.tex#L258)

单个齐次形式的临界次数已知。对多方程关联像，比较有限扩域点、有限阶无穷小点和全部代数点。给出限制维数和次数下的检测界或不可区分的构型。

**实际像**　有限域上取有限型概形间的投影 $f:X\to Y$、$g:Z\to Y$。在全部有限扩域上有实际像包含，等价于 $X$ 的各闭点能在自身剩余域上提升到 $X\times_Y Z$；换成所有有限环，等价于每个闭点的完备局部概形都能提升。即使八个变量、二次方程、秩六有限 étale 投影，也可与恒等投影在所有有限环上有相同实际像，却在函数域上漏掉泛点。另有七个变量的有限二次构型在所有局部环上都与全底一致，却在整曲线的坐标环上不同。

**闭方程组**　不遗忘辅助元时，全部有限扩域决定根理想，全部有限环决定理想本身。给定变量数和次数，定理 4 给出有限局部测试环的显式维数界。单参数喷射即使测遍扩域与阶数也可能遗漏非零元。

**带标记的取值**　对 $\mathbf P^n(\mathbf F_Q)$ 的全部中心要求消失阶至少为 $s$，从大到小用 $1+Q+\cdots+Q^{j-1}$（$j=n,\ldots,1$）对剩余量依次作整除，商为 $c_j$。最小不可见次数恰为 $Qs+\sum c_j$。方向域大小至少为 $s-1$ 时，测至 $s-1$ 阶即可判定这一重数条件。混合扩域在射影直线上有精确闭式，高维给出有限矩阵法。

关联　[C12](#c12) · [A01](#a01) · [C05](#c05) · [J09](#j09)
<a id="c08"></a>

### C08　轨道商如何处理函数与闭子空间？

**已证** · 专题 · [原稿 01 §8–10](../raw/01-foundations/general-spaces.tex#L206)

商上函数对应不变量，严格理想系统按单位作用不变性下降；齐次方程在保留锥顶和去顶后有不同的恢复规则。

关联　[C01](#c01) · [C03](#c03) · [H10](#h10) · [K21](#k21)

<a id="c09"></a>

### C09　逐点单位轨道总构成 Zariski 层吗？

**反例** · 专题 · [原稿 01 §10](../raw/01-foundations/general-spaces.tex#L239)

含幂零元的测试环中两条不同轨道局部相等。幺模部分层化可恢复通常射影空间。

关联　[C03](#c03) · [E01](#e01)

<a id="c10"></a>

### C10　域上有限维朴素射影空间的态射如何提升？

**已证** · 专题 · [原稿 01 §11](../raw/01-foundations/general-spaces.tex#L259)

非零态射由同次齐次多项式组给出，模非零常数倍；非零有限维空间间的同构来自线性同构。

关联　[C01](#c01) · [C02](#c02)

<a id="c11"></a>

### C11　从直线束、公共截线如何得到高阶关联方程？

**已证** · 专题 · [原稿 05 §2–7](../raw/05-incidence-geometry/incidence.tex#L77) · [卷 06 §2](../reading/v5/06-families.tex#L46)

在所列构型给出带辅助对象的方程、遗忘投影及秩条件，计算圆锥曲线与有理正规曲线模型。

**结论**　在域上，两条射影直线有公共点等价于两组 Plücker 坐标外积为零。[原稿 05 第 222 行](../raw/05-incidence-geometry/incidence.tex#L222)在一般测试环上只给行列式退化条件。双数环的两直和因子外积为零，交却仅为 $\varepsilon U$，不含幺模向量。要断言实际关联需保留见证或另加假设。

关联　[C05](#c05) · [C06](#c06) · [C31](#c31) · [C32](#c32)

<a id="c12"></a>

### C12　有限域中单个齐次方程的检测与平面弧极值怎样计算？

**已证** · 专题 · [原稿 05 §8–10](../raw/05-incidence-geometry/incidence.tex#L237)

原稿按评价核和域的奇偶性给出次数与大小的界；不含一般极值轨道分类。

关联　[C04](#c04) · [C07](#c07)

<a id="c13"></a>

### C13　任意有挠模都能从轨道、坐标理想和稳定子恢复吗？

**反例** · 边界 · [原稿 18 §5–6](../raw/18-orbit-reconstruction/orbit-reconstruction.tex#L169) · [§7](../raw/18-orbit-reconstruction/orbit-reconstruction.tex#L250)

同一整环上两个被同一非零元消去的模各恰需 $\aleph_1$ 个生成元。轨道函子自然同构，且保留商环零点检测理想、对偶求值理想及逐点稳定子，原模之间却没有从第一个到第二个的线性单射。

关联　[C02](#c02) · [C15](#c15) · [C16](#c16) · [C18](#c18) · [K12](#k12)

<a id="c14"></a>

### C14　平方零测试能决定全部轨道同构吗？

**已证** · 专题 · [原稿 18 §2](../raw/18-orbit-reconstruction/orbit-reconstruction.tex#L74) · [§3](../raw/18-orbit-reconstruction/orbit-reconstruction.tex#L117)

对任意模，轨道函子间的同构与零纤维 $X^n/R^\times$ 之间相容于所有矩阵的同构一一对应。利用逆同构和 Laurent 单位的一次项修正，排除高阶歧义。一般态射不满足同一结论。

关联　[C02](#c02) · [C01](#c01) · [C15](#c15) · [C16](#c16) · [K12](#k12)

<a id="c15"></a>

### C15　单位作用群胚能否恢复任意模？

**已证** · 专题 · [原稿 18 §7](../raw/18-orbit-reconstruction/orbit-reconstruction.tex#L269)

给定轨道同构，它能提升为单位作用群胚函子的伪自然等价，当且仅当它能线性提升。零向量处的同伦纤维保留约化识别，能从同构类恢复 $X^n$ 及矩阵作用。

关联　[C02](#c02) · [C13](#c13) · [C14](#c14) · [E09](#e09)

<a id="c16"></a>

### C16　怎样分类具有同一轨道函子的所有模？

**已证** · 延伸 · [原稿 18 §4](../raw/18-orbit-reconstruction/orbit-reconstruction.tex#L148) · [原稿 19 定理 2](../raw/19-orbit-forms/orbit-forms.tex#L102) · [定理 3](../raw/19-orbit-forms/orbit-forms.tex#L120)

固定 $X$，从有限生成子模上的单位倍差异构造分类不变量。先分类带指定轨道同构的模，再忘掉指定同构。区分给定同构不能提升与两个模本身不同构。

**结论**　以有限生成子模的逐点稳定子 $K$ 为指标，按逆包含排序，取系数群 $G_K=R^\times/K$。局部线性代表之间的单位倍给出类 $\delta(F)\in H_X=H^1(\mathcal K_X,G_\bullet)$。带标记的实现 $(Y,F:Q_X\simeq Q_Y)$ 由 $H_X$ 分类，每一类都由扭转构造实现。给定的 $F$ 能线性提升当且仅当它的类为零。令 $D_X=\delta(\operatorname{Aut}(Q_X))$，则忘掉标记后的模同构类由 $H_X/D_X$ 分类。

关联　[C02](#c02) · [C13](#c13) · [C14](#c14) · [C17](#c17) · [C18](#c18) · [C19](#c19) · [C20](#c20)

<a id="c17"></a>

### C17　同时对模和测试代数自然的轨道同构能决定哪些函子？

**已证** · 专题 · [原稿 19 定理 4](../raw/19-orbit-forms/orbit-forms.tex#L151) · [定理 5](../raw/19-orbit-forms/orbit-forms.tex#L193)

设 $\mathcal C_X$ 由满足 $M=\bigcup_{K\in\mathcal K_X} M^K$ 的模组成。若普通函子 $E:\mathcal C_X\to R\text{-}\mathrm{Mod}$ 附有对两个变量都自然的同构 $Q_M\simeq Q_{E(M)}$，则 $E$ 与同一个余循环给出的扭转函子自然同构，自动成为 $R$-线性正合自等价。在 $X$ 处求值给出带标记的函子群胚与带标记的模实现群胚之间的等价。

关联　[C14](#c14) · [C16](#c16) · [C19](#c19)

<a id="c18"></a>

### C18　C13 反例中的轨道函子有多少个模实现，彼此能否嵌入？

**已证** · 专题 · [原稿 19 定理 7](../raw/19-orbit-forms/orbit-forms.tex#L258) · [推论 8](../raw/19-orbit-forms/orbit-forms.tex#L272) · [定理 9](../raw/19-orbit-forms/orbit-forms.tex#L280)

以支撑有界的有理阶梯函数模 $M_0$ 为基准。$Q_{M_0}$ 恰有 $2^{\aleph_1}$ 个模同构类的实现，均为同一整环上恰需 $\aleph_1$ 个生成元的有挠模。不同类的两个实现之间，任一方向的线性映射都在某个尾段上为零，因而没有线性单射。这里 $D_{M_0}=0$。

关联　[C13](#c13) · [C16](#c16) · [C19](#c19) · [C21](#c21)

<a id="c19"></a>

### C19　在 C18 的整环和稳定子族上，哪些子群能由轨道自同构实现？

**已证** · 专题 · [原稿 19 §6](../raw/19-orbit-forms/orbit-forms.tex#L211) · [重数公式](../raw/19-orbit-forms/orbit-forms.tex#L311) · [定理 10](../raw/19-orbit-forms/orbit-forms.tex#L325)

固定 C18 的整环和 $\mathcal K_{M_0}$，记 $H=H_{M_0}$。以 $a\in H$ 标记各实现 $M_a$。对重数函数 $\mu$ 给出的非零直和 $X_\mu$，可从模自身读出各重数，$D_{X_\mu}$ 恰是保持 $\mu$ 的平移子群。取任意子群的指示函数作重数就实现该子群。特别地，$D_X=H\ne0$ 时模同构类唯一，仍存在不能线性提升的轨道自同构。

关联　[C16](#c16) · [C17](#c17) · [C18](#c18) · [C20](#c20) · [C21](#c21)

<a id="c20"></a>

### C20　固定 C18 的整环和稳定子族，轨道函子的模实现数可取哪些基数？

**已证** · 专题 · [原稿 19 定理 11](../raw/19-orbit-forms/orbit-forms.tex#L339) · [有限与无限指数](../raw/19-orbit-forms/orbit-forms.tex#L369)

让 $X$ 遍历满足 $\mathcal K_X=\mathcal K_{M_0}$ 的模，记 $n(X)$ 为满足 $Q_Y\simeq Q_X$ 的模 $Y$ 的同构类数。则 $1\le n(X)\le 2^{\aleph_1}$，区间内每个基数都能达到。证明用到 $H$ 无挠以及各素数 $p$ 下 $H/pH$ 的维数为 $2^{\aleph_1}$。这里没有限制生成元数。

关联　[C16](#c16) · [C19](#c19) · [C21](#c21)

<a id="c21"></a>

### C21　固定生成元数为 $\aleph_1$ 时，能否出现中间的实现数？

**待研究** · 延伸 · [原稿 19 §7 直和例子](../raw/19-orbit-forms/orbit-forms.tex#L268) · [§8](../raw/19-orbit-forms/orbit-forms.tex#L280) · [§9 生成元限制](../raw/19-orbit-forms/orbit-forms.tex#L335)

在 C20 的条件下，要求 $X$ 恰需 $\aleph_1$ 个生成元。循环层的外直和与递增并分别给出 $n(X)=1$ 和 $n(X)=2^{\aleph_1}$。C19 中由各个实现 $M_a$ 构成的直和在此限制下只能达到上端点。是否存在满足 $1<n(X)<2^{\aleph_1}$ 的模，特别是能否恰有两个模同构类？

关联　[C18](#c18) · [C19](#c19) · [C20](#c20)

<a id="c22"></a>

### C22　有限生成的非自由源模上，轨道态射能否由齐次律表示？

**已证** · 专题 · [原稿 21 定理 5](../raw/21-projective-morphisms/projective-morphisms.tex#L164) · [循环模公式](../raw/21-projective-morphisms/projective-morphisms.tex#L196)

任意交换幺环上，源模有限生成、目标模任意时，轨道态射由分片齐次多项式律模常数单位分类。对 $X=R/I$，单个生成元上的 $x^d y$ 能下降当且仅当 $\sum_{j=1}^d\binom dj D_j(I)$ 消去 $y$，其中 $D_j$ 为 B02 中的幂展开系数运算。

关联　[C01](#c01) · [C02](#c02) · [C23](#c23) · [B02](#b02) · [K08](#k08)

<a id="c23"></a>

### C23　一般轨道态射的局部代表何时粘合为实际的自然提升？

**已证** · 专题 · [原稿 21 定理 7](../raw/21-projective-morphisms/projective-morphisms.tex#L226) · [反例](../raw/21-projective-morphisms/projective-morphisms.tex#L260)

在每个有限生成子模上取分片齐次代表。其限制差给出式 (9) 的单位余循环。即使允许任意自然提升，存在提升仍等价于这个类为零。可数生成源模总可提升。对不连通底环，各局部次数可无统一有限上界。

关联　[C01](#c01) · [C02](#c02) · [C16](#c16) · [C22](#c22) · [C24](#c24)

<a id="c24"></a>

### C24　次数有界的轨道态射由几阶零点邻域决定？

**已证** · 专题 · [原稿 21 命题 8](../raw/21-projective-morphisms/projective-morphisms.tex#L248)

各有限生成子模上的分片次数均不超过 $D$ 时，全部有限元组给出的以零为中心的 $D$ 阶泛点决定该态射。源有限生成时只需一组生成元。非零底环且 $D\ge1$ 时，$D-1$ 阶测试无法统一区分 $D$ 次幂与零态射。

关联　[C01](#c01) · [C14](#c14) · [C23](#c23)

<a id="c25"></a>

### C25　局部轨道在何时能粘成线丛截面或实际向量？

**已证** · 专题 · [原稿 25 定理 2](../raw/25-projective-descent/projective-descent.tex#L137) · [延拓分类](../raw/25-projective-descent/projective-descent.tex#L145) · [反例](../raw/25-projective-descent/projective-descent.tex#L155)

沿用 C03 的 $B,L$。有全局线丛及截面当且仅当 $L$ 可延拓到 $A$，延拓同构类一旦非空就是相对 Picard 群的主齐性集。有实际元组当且仅当 $L$ 平凡，此时全局轨道由 $B^\times/\operatorname{im}(A^\times)$ 自由传递地作用。实圆上的投影矩阵分别给出两步失败的例子。

关联　[C03](#c03) · [C09](#c09) · [C26](#c26) · [I03](#i03) · [I04](#i04) · [C30](#c30) · [C33](#c33)

<a id="c26"></a>

### C26　允许线丛下降后，如何分类两个保留零向量的射影商栈之间的态射？

**已证** · 专题 · [原稿 25 定理 3](../raw/25-projective-descent/projective-descent.tex#L206) · [引理 4](../raw/25-projective-descent/projective-descent.tex#L228) · [关系下降](../raw/25-projective-descent/projective-descent.tex#L255)

保留零向量，不预设保指定点。对任意 $R$-模，态射由可逆模 $N$、底环谱上的局部常值整数权 $d$ 与取值于 $N\otimes_R Y$ 的分片齐次律给出。负权部分为零，零权部分为常值。同构由交织截面的线模同构给出。非平坦换环下比较不同表示须允许扩大元组。

关联　[C01](#c01) · [C15](#c15) · [C23](#c23) · [C25](#c25) · [C27](#c27) · [C28](#c28) · [D05](#d05)

<a id="c27"></a>

### C27　商栈需要哪一级标记才能恢复任意模？

**已证** · 专题 · [原稿 25 定理 5](../raw/25-projective-descent/projective-descent.tex#L270) · [必要性例子](../raw/25-projective-descent/projective-descent.tex#L291)

无标记的商栈等价当且仅当 $X\simeq N\otimes_R Y$ 对某个可逆模 $N$ 成立。指定平凡线模的零点 $(R,0)$ 即恢复模的同构类。再要求态射带与线丛忘却函子的相容识别，则态射群胚等价于离散集合 $\operatorname{Hom}_R(X,Y)$。

关联　[C02](#c02) · [C13](#c13) · [C15](#c15) · [C16](#c16) · [C26](#c26)

<a id="c28"></a>

### C28　旧轨道态射何时可由商栈态射实现？

**已证** · 专题 · [原稿 25 命题 6](../raw/25-projective-descent/projective-descent.tex#L295) · [独立性反例](../raw/25-projective-descent/projective-descent.tex#L301)

要求平凡线模上的对象仍送到线模可平凡化的对象。实现存在当且仅当有实际自然提升，并且所有有限生成限制可采用同一开闭分片和同一组次数。原稿 18 的例子使第一项失败。最终恒定序列环上的奇偶次例子有提升且次数不超过二，却没有统一分片。

关联　[C13](#c13) · [C23](#c23) · [C24](#c24) · [C26](#c26)

<a id="c29"></a>

### C29　朴素射影化的 fpqc 与纯净集合层化何时相同？

**已证** · 专题 · [原稿 26 §8](../raw/26-pure-topology/pure-topology.tex#L239) · [原稿 33 定理 1](../raw/33-orbit-sheaves/orbit-sheaves.tex#L55) · [定理 3 与推论 4](../raw/33-orbit-sheaves/orbit-sheaves.tex#L107) · [证明与例子](../raw/33-orbit-sheaves/orbit-sheaves.tex#L159)

比较任意模的单位轨道在两种拓扑下的集合层化。线模及截面的群胚下降不能直接判定同构类的粘合。

**结论**　对任意 $R$-模 $M$，映射 $[x]\mapsto Ax$ 把 Zariski、fpqc 及有限纯净拓扑下的集合层化典范地识别为 $M\otimes_R A$ 中 Zariski 局部循环的子模，换环取像。更一般地，$d$ 元组按 $\operatorname{GL}_d$ 换基的轨道层对应局部至多有 $d$ 个生成元的子模。不能仅以每个茎循环替代开覆盖上的局部循环。

关联　[C03](#c03) · [C25](#c25) · [C26](#c26) · [A16](#a16) · [K16](#k16) · [A27](#a27)

<a id="c30"></a>

### C30　光滑射影曲线怎样表示为自然变换，有限参数子空间有哪些？

**已证** · 专题 · [原稿 67 命题 1](../raw/67-real-projective-curves/real-projective-curves.tex#L95) · [喷射核](../raw/67-real-projective-curves/real-projective-curves.tex#L124) · [命题 2](../raw/67-real-projective-curves/real-projective-curves.tex#L127) · [形式参数](../raw/67-real-projective-curves/real-projective-curves.tex#L138)

设 $M$ 是非空、Hausdorff、第二可数的无边界光滑一维流形。取 $B=C^\infty(M,\mathbb R)$，把参数函子取为 $\operatorname{Hom}_{\mathbb R\text{-alg}}(B,-)$，射影点取秩一直和因子。

**结论**　自然变换恰给出光滑射影曲线，非平凡的像线丛也允许。每个非零有限维商的核唯一写成不同实点处极大理想正幂的交。选定局部参数后，商为截断一元环的直积。要保留商映射，任意同维代数上的点可能只沿常数取值。

关联　[C25](#c25) · [C31](#c31) · [C32](#c32) · [C33](#c33) · [D12](#d12)

<a id="c31"></a>

### C31　无穷小关联怎样读出接触重数并从密切超平面族恢复曲线？

**已证** · 专题 · [原稿 67 定理 1](../raw/67-real-projective-curves/real-projective-curves.tex#L153) · [参数重数](../raw/67-real-projective-curves/real-projective-curves.tex#L173) · [定理 2](../raw/67-real-projective-curves/real-projective-curves.tex#L190) · [退化例](../raw/67-real-projective-curves/real-projective-curves.tex#L209)

固定实超平面，沿光滑参数计算拉回方程的消失阶。密切对偶保留各超平面的参数标记。

**结论**　接触重数至少为 $m$ 等价于长度 $m$ 的单点喷射落在该超平面内。若齐次提升到第 $n$ 阶的导数列连同零阶处处满秩，对偶曲线也非退化，两条曲线的密切旗标按逆序互为零化子，二次对偶恢复原曲线。拐点处对偶可能失去正则性。

关联　[C30](#c30) · [C11](#c11) · [D03](#d03) · [C32](#c32) · [C34](#c34) · [C40](#c40) · [D13](#d13) · [C41](#c41)

<a id="c32"></a>

### C32　实射影闭曲线的整体凸性可以用哪些有限参数子空间检验？

**已证** · 专题 · [原稿 67 定理 3](../raw/67-real-projective-curves/real-projective-curves.tex#L220) · [三维分拆](../raw/67-real-projective-curves/real-projective-curves.tex#L235) · [命题 3](../raw/67-real-projective-curves/real-projective-curves.tex#L268) · [二重绕行](../raw/67-real-projective-curves/real-projective-curves.tex#L280)

对光滑参数化闭曲线，要求每个实超平面的相交总重数至多为 $n$。同一像点的不同参数原像分别计数。

**结论**　等价于每个长度 $n+1$ 的有限参数子空间的像都张成整个实射影空间，也等价于任意非空有效除子 $D$ 的向量张成维数为 $\min\{|D|,n+1\}$。要遍历各分拆及各参数位置。有理正规曲线满足判据，改作二重绕行后仍局部非退化却不再射影凸。

关联　[C30](#c30) · [C31](#c31) · [C11](#c11) · [C33](#c33) · [C34](#c34) · [C35](#c35) · [C36](#c36) · [C42](#c42)

<a id="c33"></a>

### C33　实超平面相交的奇偶性如何决定闭曲线的提升与收缩？

**已证** · 专题 · [原稿 67 定理 4](../raw/67-real-projective-curves/real-projective-curves.tex#L289) · [推论 1](../raw/67-real-projective-curves/real-projective-curves.tex#L296) · [推论 2](../raw/67-real-projective-curves/real-projective-curves.tex#L301)

设参数是圆周，所取实超平面只有有限多个交点原像且接触重数均有限。

**结论**　总重数模二等于像线丛的第一 Stiefel–Whitney 类在圆周上的取值，检测单位提升绕一周是否变号。对射影凸曲线，该值为 $n\bmod 2$。当 $n\ge2$ 时，值为零等价于闭路可缩。在偶数维中，提升变号迫使至少一个退化点。射影直线中只读出绕数的奇偶。

关联　[C25](#c25) · [C30](#c30) · [C32](#c32) · [C35](#c35)

<a id="c34"></a>

### C34　保留全部次数和全部有限参数子空间的张成维数能恢复射影等价类吗？

**反例** · 专题 · [原稿 67 命题 4](../raw/67-real-projective-curves/real-projective-curves.tex#L319) · [齐次理想](../raw/67-real-projective-curves/real-projective-curves.tex#L329) · [五重接触](../raw/67-real-projective-curves/real-projective-curves.tex#L340) · [反例 5](../raw/67-real-projective-curves/real-projective-curves.tex#L350) · [排除射影等价](../raw/67-real-projective-curves/real-projective-curves.tex#L362)

对每个 $d\ge1$ 和带标记的非空有限参数除子 $D$，仅记录 Veronese 提升后喷射系数张成的维数。允许光滑开弧，等价时允许重参数化和固定射影变换。

**结论**　在 $t>0$ 上取 $[1:t:t^\alpha]$，分别令 $\alpha=\sqrt2,\sqrt3$。两条开弧的秩均为 $\min\{\binom{d+2}{2},|D|\}$，但端点与极限割线排除了像集间的射影变换。若保留实际子空间，取零化子可以得到满足各项接触条件的全部方程。这个反例本身不涉及闭曲线。仅限射影凸闭曲线时的反例见 [C36](#c36)。

关联　[C31](#c31) · [C32](#c32) · [D03](#d03) · [C36](#c36) · [C37](#c37)

<a id="c35"></a>

### C35　固定四个条件后，闭凸曲线上还能同时实现共圆锥与不共圆锥吗？

**已证** · 延伸 · [原稿 68 定理 1](../raw/68-oval-ranks/oval-ranks.tex#L87) · [Pascal 行列式](../raw/68-oval-ranks/oval-ranks.tex#L121) · [尖锐性](../raw/68-oval-ranks/oval-ranks.tex#L137) · [循环符号](../raw/68-oval-ranks/oval-ranks.tex#L146)

设光滑射影凸平面闭曲线不包含在圆锥曲线内。预定长度四的任意有效参数除子，允许重数。只在支撑以外增添两个互异参数。

**结论**　二次秩五、六均可实现。秩五可取非退化圆锥曲线，指定处恰有给定接触阶，其余交点全横截。互异六点时等价于检验 Pascal 三交点是否共线。不能一般地预定第五个不同的点，也不能强求额外横截点恰为两个。

关联　[C31](#c31) · [C32](#c32) · [C33](#c33) · [C36](#c36) · [C37](#c37)

<a id="c36"></a>

### C36　限定为射影凸实解析闭曲线，全部带标记的秩能恢复射影等价类吗？

**反例** · 延伸 · [原稿 68 构造](../raw/68-oval-ranks/oval-ranks.tex#L154) · [引理 2](../raw/68-oval-ranks/oval-ranks.tex#L172) · [定理 3](../raw/68-oval-ranks/oval-ranks.tex#L178) · [定理 5](../raw/68-oval-ranks/oval-ranks.tex#L246) · [不等价证明](../raw/68-oval-ranks/oval-ranks.tex#L289)

对同一参数圆周的全部非空有效除子、全部正次数记录秩，允许同一点的高阶喷射。比较像集时允许重参数化与固定射影变换。

**结论**　对每个 $n\ge2$ 都有连续统多个两两不等价的例子。取 $m=n+1$，在椭圆曲线的卵形分支上用实群参数标记。秩为 $\min(md,|D|)$，仅当 $|D|=md$、$d$ 偶且各参数按重数之和为零时减一。公式不含 $j$ 不变量。另在 $n\ge3$ 给出共用同一实射影直线参数的有理曲线族，从二次开始限制空间就完全相同。

关联　[C32](#c32) · [C34](#c34) · [C35](#c35) · [C37](#c37) · [C38](#c38) · [C39](#c39)

<a id="c37"></a>

### C37　在平面三次曲线的卵形分支上，一个圆锥曲线束交比能否补回模参数？

**已证** · 延伸 · [原稿 68 重标记](../raw/68-oval-ranks/oval-ranks.tex#L207) · [命题 4](../raw/68-oval-ranks/oval-ranks.tex#L213) · [反算](../raw/68-oval-ranks/oval-ranks.tex#L230)

限于 $y^2=x(x-1)(x-\lambda)$、$\lambda>1$ 和原稿 68 的圆周标记。过参数 $\pm1/6,\pm1/3$ 对应的四点，取剩余交点标号为 $t,-t$ 的束成员，重合时按二重计。

**结论**　将 $t=0,1/2,1/4$ 的三个成员依次归一到 $0,\infty,1$。只需再记录 $t=1/8$ 的坐标，就能恢复 $\lambda$。后续 [C38](#c38) 证明只需相容标记，不依赖相容标记的选择。这里不主张对任意闭曲线的恢复。

关联　[C34](#c34) · [C35](#c35) · [C36](#c36) · [J08](#j08) · [C38](#c38) · [C39](#c39)

<a id="c38"></a>

### C38　椭圆模型的全秩表可以用一种二点测试校准吗？

**已证** · 延伸 · [原稿 69 定理 1](../raw/69-sextactic-points/sextactic-points.tex#L96) · [等分与单点](../raw/69-sextactic-points/sextactic-points.tex#L109) · [最佳误差常数](../raw/69-sextactic-points/sextactic-points.tex#L115) · [交比不变性](../raw/69-sextactic-points/sextactic-points.tex#L138)

限于原稿 68 第 4 节的实椭圆模型。取 $N=2(n+1)$，在所有参数对上读取二次秩，固定两重数之和为 $N$。比较圆周同胚保持的降秩关系。

**结论**　任一非等分正重数配置均足够，允许的重标记恰为 $t\mapsto\pm t+c$、$Nc=0$。平分或只看单点不够。对重数 $a\ne b$ 的连续关系，模误差小于半周时一致误差界的最优系数为 $1/|a-b|$。平面中相容标记的歧义保持二次线丛，故 C37 的束交比无须外定原点与方向。仅凭秩表仍得不到交比的数值。

关联　[C36](#c36) · [C37](#c37) · [C39](#c39)

<a id="c39"></a>

### C39　卵形上的六重接触点只剩无标号位置，最少几个能恢复三次曲线？

**已证** · 延伸 · [原稿 69 引理 4](../raw/69-sextactic-points/sextactic-points.tex#L147) · [定理 5](../raw/69-sextactic-points/sextactic-points.tex#L175) · [定理 6](../raw/69-sextactic-points/sextactic-points.tex#L206) · [例外参数](../raw/69-sextactic-points/sextactic-points.tex#L213)

给定实射影平面的点集，保证来自 $y^2=x(x-1)(x-\lambda)$、$\lambda>1$ 的卵形分支或其射影像。点是与某条不可约圆锥曲线有六重接触的点。不给循环顺序、接触方程或原曲线切线。

**结论**　任意五个足以恢复实射影等价类；四点只是标架。用过五点的圆锥曲线及点集对合确定标号，线束交比给出正规方程。要求原平面中恢复至常数倍时，除射影正五边形外均唯一；正五边形恰有五个彼此射影等价的答案，例外参数为 $(5-\sqrt5)/2$。

关联　[C35](#c35) · [C36](#c36) · [C37](#c37) · [C38](#c38) · [C40](#c40)

<a id="c40"></a>

### C40　已知六重接触圆锥曲线及接触点，还需多少个普通位置或喷射条件？

**已证** · 延伸 · [原稿 70 定理 1](../raw/70-mixed-contact/mixed-contact.tex#L76) · [喷射插值](../raw/70-mixed-contact/mixed-contact.tex#L99) · [定理 2](../raw/70-mixed-contact/mixed-contact.tex#L122) · [唯一例外](../raw/70-mixed-contact/mixed-contact.tex#L149) · [跨分支反例](../raw/70-mixed-contact/mixed-contact.tex#L154)

已知实光滑平面三次曲线与给定光滑圆锥曲线在卵形分支的给定点 $P$ 六重接触。另给相容的嵌入有限实除子 $D$，允许两分支及重复支撑。

**结论**　从 $D$ 中扣除在 $P$ 已给的至多六个条件得 $D'$。归一化后只须插值一次式，方程唯一当且仅当没有直线包含 $D'$。若全部数据在卵形上，额外有效长度至少三即充分必要；不足时有连续统多个射影类。一般情形下，方程不唯一而射影类仍唯一，恰在 $P$ 的切线剩余交点 $R$ 的拐切线与给定圆锥曲线相切，且 $D'=2[R]$ 或 $3[R]$ 时发生。

关联　[C31](#c31) · [C35](#c35) · [C39](#c39) · [C43](#c43)

<a id="c41"></a>

### C41　任意特征下何时能从密切超平面族逐阶反推原旗标？

**已证** · 延伸 · [原稿 71 定理 2](../raw/71-general-curves/general-curves.tex#L229) · [系数配对](../raw/71-general-curves/general-curves.tex#L242) · [推论 2.1](../raw/71-general-curves/general-curves.tex#L258) · [反例 2.2](../raw/71-general-curves/general-curves.tex#L280) · [二次式检验](../raw/71-general-curves/general-curves.tex#L287)

在光滑源的几何点处取 Hasse 展开。假设零阶至第 $n$ 阶的系数列满秩，保持参数标记。问题针对同阶密切旗标的零化子公式。

**结论**　截至第 $i<n$ 阶反转旗标，恰好要求 $\binom n0,\ldots,\binom ni$ 在底域均非零。整条旗标反转等价于对偶非退化。特征零总成立，特征 $p>0$ 时恰当 $n+1=ap^r$，其中 $1\le a<p$、$r\ge0$。任一缺项都能在仿射参数线上给出两条处处非退化、密切超平面族相同而几何像闭包不射影等价的曲线。

关联　[C31](#c31) · [C42](#c42) · [D13](#d13)

<a id="c42"></a>

### C42　有限子空间的一次评价满秩能否刻画有理正规曲线？

**已证** · 延伸 · [原稿 71 评价映射](../raw/71-general-curves/general-curves.tex#L197) · [奇点](../raw/71-general-curves/general-curves.tex#L211) · [定理 3](../raw/71-general-curves/general-curves.tex#L292) · [次数一的态射](../raw/71-general-curves/general-curves.tex#L303)

设 $k$ 代数闭，$C$ 为整射影曲线，给定到 $\mathbb P^n_k$ 的态射，$n\ge1$。检验 $C$ 中所有长度 $n+1$ 的有限闭子概形，不限于单参数喷射或实分支。

**结论**　对每个长度 $n+1$ 的子概形，一次评价均为同构，等价于 $C$ 为射影直线且给定态射射影等价于有理正规嵌入，也等价于任意有限 $D$ 的一次评价秩为 $\min(n+1,\operatorname{length}D)$。整性已经足够，无须预设光滑性。只在指定实分支上检验的 C32 不给出这一分类。

关联　[C32](#c32) · [C36](#c36) · [C41](#c41)

<a id="c43"></a>

### C43　已知平面完整交概形和额外有限子空间，何时能恢复高次方程？

**已证** · 延伸 · [原稿 71 定理 4](../raw/71-general-curves/general-curves.tex#L322) · [低次方程](../raw/71-general-curves/general-curves.tex#L329) · [剩余理想](../raw/71-general-curves/general-curves.tex#L347) · [尖点](../raw/71-general-curves/general-curves.tex#L359) · [推论 4.1](../raw/71-general-curves/general-curves.tex#L366)

任意域上给定类型 $(e,d)$ 的嵌入完全交 $Z_0=V(F,q)$，$\deg F=d>e=\deg q\ge1$，无公共分量。另给 $D\subset V(F)$，按方程模非零标量判定唯一性。

**结论**　$Z_0$ 确定 $q$ 至标量。置 $r=d-e$、$I_{D'}=(I_D:q)$。归一化后解为 $F+q(I_{D'})_r$，方程唯一恰当 $D'$ 不在任何 $r$ 次曲线上。奇点处不能直接相减局部长度。若 $V(F)$ 几何整，剩余测试的一般几何点数阈值为 $\binom{r+2}{2}$，任意位置的最优统一充分长度为 $dr+1$。不由此判定射影等价类的个数。

关联　[C40](#c40) · [D07](#d07) · [D03](#d03)

<a id="c44"></a>

### C44　线丛的有限组生成截面何时给出到通常射影空间的闭浸入？

**待研究** · 讨论 · [原稿 72 测试上的模](../raw/72-geometric-realization/geometric-realization.tex#L271) · [射影嵌入问题](../raw/72-geometric-realization/geometric-realization.tex#L460)

在线丛逐测试可逆且换基相容的前提下，有限组生成截面给出秩一商，因而定义到通常射影空间的映射。寻求在测试上的截面与关系中识别可表闭浸入的判据，区分域值点分离和任意测试上的闭结构。

关联　[A09](#a09) · [A22](#a22) · [C25](#c25) · [H05](#h05)

## D　相交、退化与取值变化

<a id="d01"></a>

### D01　维数跳跃轨迹

**已证** · 原题 · [原稿 09 §7](../raw/09-intersection-geometry/intersection.tex#L178) · [原稿 40 定理 2](../raw/40-dimension-jumps/dimension-jumps.tex#L68) · [广义参数](../raw/40-dimension-jumps/dimension-jumps.tex#L84) · [命题 4](../raw/40-dimension-jumps/dimension-jumps.tex#L93) · [定理 5](../raw/40-dimension-jumps/dimension-jumps.tex#L121) · [定理 6](../raw/40-dimension-jumps/dimension-jumps.tex#L143) · [例 7](../raw/40-dimension-jumps/dimension-jumps.tex#L166)

给定有限表示的参数族，指定纤维维数的阈值。确定何种有限性或适当性保证跳跃轨迹由严格理想系统切出，并比较闭集与带重数的闭子空间。

**结论**　有限表示概形族的维数阈值集局部可构造，适当时闭。只要求在域值点上相符，存在严格理想系统当且仅当阈值集闭；要求在每个测试谱上逐点成立的子函子本身为严格闭子空间，则当且仅当阈值集既开又闭。对一般广义参数，后一判据逐仿射测试应用。对 $\mathbb P^N$ 中次数至多 $D$ 的有限齐次表示，取 $D\ge1$、$0\le d\le N$。检测维数至少 $d$ 时，通用切片满行子式法的最优统一次数为 $(N+1-d)(D-1)+1$；不切片时，定理 6 给出单次 Hilbert 函数阈值的充要条件。两种方程均可任意换环，不能只凭支集唯一指定厚度。

关联　[D09](#d09) · [D02](#d02)

<a id="d02"></a>

### D02　重合与包含的参数

**已证** · 原题 · [09](../raw/09-intersection-geometry/intersection.tex) §7

对两个平坦闭子族构造表示纤维包含或相等的参数子函子；检验任意换环相容性，指出只在域点逐点比较会遗漏的无穷小条件。

**进展**　[原稿 17 §5](../raw/17-families/families.tex#L127) 对全部扩张环比较子函子，重合由分类态射的等化子给出。任意换基保持该构造，域点不能区分 V(t) 与 V(t²)。原题的子函子构造不要求概形可表，闭性另见 J03、J04。

关联　[D01](#d01) · [C05](#c05) · [J02](#j02) · [J03](#j03) · [J04](#j04)

<a id="d03"></a>

### D03　奇异与高阶接触

**已证** · 原题 · [原稿 09 §5–7](../raw/09-intersection-geometry/intersection.tex#L139) · [原稿 35 命题 1](../raw/35-contact-loci/contact-loci.tex#L67) · [定理 2](../raw/35-contact-loci/contact-loci.tex#L83) · [定理 5](../raw/35-contact-loci/contact-loci.tex#L127) · [定理 6](../raw/35-contact-loci/contact-loci.tex#L144) · [命题 7 与例 8–10](../raw/35-contact-loci/contact-loci.tex#L162)

对两个变动超曲面，区分指定交点处与存在某交点处的退化。用喷射和行列式理想写出参数方程，检验正特征下普通导数失效时的替代式。

**结论**　在光滑分离环境中，标记点处用相对微分的二阶子式检测非横截，用 Hasse 展开及截断乘法矩阵检测平面孤立交数。对预期维数的高维交，通用切片的子式系数理想检测 Hilbert–Samuel 重数阈值；超额维数另按无穷计。一支光滑时，该理想等于另一方限制后的主部系数理想。标记方程与任意换基相容。适当投影给出闭的几何存在集；概形像未必与任意换基相容，几何交点也未必是有理交点。

关联　[D09](#d09) · [D04](#d04) · [B04](#b04) · [D01](#d01) · [C31](#c31) · [C34](#c34)

<a id="d04"></a>

### D04　有限阶喷射恢复重数

**已证** · 原题 · [原稿 09 §6](../raw/09-intersection-geometry/intersection.tex#L155) · [原稿 34 定理 1](../raw/34-jet-multiplicity/jet-multiplicity.tex#L55) · [整闭包判据](../raw/34-jet-multiplicity/jet-multiplicity.tex#L104) · [秩公式及次数界](../raw/34-jet-multiplicity/jet-multiplicity.tex#L124) · [单边长度界](../raw/34-jet-multiplicity/jet-multiplicity.tex#L149) · [阶集判据](../raw/34-jet-multiplicity/jet-multiplicity.tex#L178)

对孤立完全交，在给定次数或局部长度上界时，求足以恢复重数的喷射阶数。先给出平面曲线的界，再构造去掉界后任意固定阶均失效的族。

**结论**　代数闭域、任意特征、光滑环境中同一标记点的嵌入单参数喷射集合，逐阶给到 $L-1$ 阶可恢复长度至多 $L$ 的完全交的整闭包与重数，且此界最优。平面曲线次数至多 $p,q$ 时可取 $L=pq$，高维可取方程次数上界之积。只对一方有长度界时最优逐阶界为 $L$。只给第 $n$ 阶且有共同长度界时，充要条件是 $\lfloor n/b\rfloor$ 在 $b=1,\ldots,L$ 上严格递减。去掉上界后无固定有限阶可用；[第 7 节](../raw/34-jet-multiplicity/jet-multiplicity.tex#L208) 说明不能据此恢复原理想或省去几何点与完全交假设。

关联　[D09](#d09) · [A01](#a01) · [J09](#j09)

<a id="d05"></a>

### D05　保持相交的取值变换

**已证** · 原题 · [06](../raw/06-value-systems/systems.tex) §7、[09](../raw/09-intersection-geometry/intersection.tex) §10 · [原稿 25 命题 7](../raw/25-projective-descent/projective-descent.tex#L314) · [严格拉回](../raw/25-projective-descent/projective-descent.tex#L336) · [§12](../raw/25-projective-descent/projective-descent.tex#L339)

把保持所有拉回、只保持闭浸入的拉回、仅保持某个零纤维分开。对取轨道、取连通分支、层化与换标量给出判据及最小反例。

**结论**　等变集合逐点取轨道的比较总满，纤维由稳定子的双陪集给出。等变单射和固定点的拉回均保留。对同伦拉回取连通分支，使用两端自同构群的像，指定一个点与取整个零截面子栈有别。严格群胚拉回另需分支内对象满性与箭头满性。集合层化保有限极限，限制测试代数保极限。模张量用式 (11) 检验单个拉回，保全部单射的拉回等价于平坦。两种群胚比较、二阶群轨道与模换环各有小反例。

关联　[D08](#d08) · [E09](#e09) · [F07](#f07) · [C26](#c26) · [C27](#c27)

<a id="d06"></a>

### D06　非横截与高阶同调

**已证** · 边界 · [原稿 09 §9](../raw/09-intersection-geometry/intersection.tex#L209) · [原稿 38 定理 1](../raw/38-excess-intersection/excess-intersection.tex#L68) · [命题 2](../raw/38-excess-intersection/excess-intersection.tex#L89) · [定理 5](../raw/38-excess-intersection/excess-intersection.tex#L121) · [定理 6](../raw/38-excess-intersection/excess-intersection.tex#L149) · [定理 9](../raw/38-excess-intersection/excess-intersection.tex#L218)

相切曲线的正次 Tor 可全为零。对正则嵌入的非正常相交，列出何种条件下由过剩法丛的外幂恢复各阶 Tor，区分逐层同构与复形分裂。

**结论**　在诺特概形上，设 $X\hookrightarrow S$ 为正则闭浸入，$Y\to S$ 任意，$W=X\times_S Y$。若 $W\hookrightarrow Y$ 也是正则闭浸入，则分次 Tor 代数典范同构于过剩余法丛的外代数。若普通交在 $Y$ 中的余法层局部自由，第一层比较同构也反推正则性。在 $Y$ 上，头两层分裂等价于过剩余法短正合列分裂；有整体正则截面表示时，这也等价于整个复形及其 Koszul 代数分裂。一般复形的完整判据见式 (7)。固定普通交与全部 Tor 层及乘法，分裂条件仍可实现仿射参数空间中任意有限个方程定义的闭子概形。

关联　[D10](#d10) · [E02](#e02)

<a id="d07"></a>

### D07　从局部重数到交数

**已证** · 延伸 · [原稿 09 §8–10](../raw/09-intersection-geometry/intersection.tex#L194) · [原稿 41 定理 1](../raw/41-projective-length/projective-length.tex#L58) · [命题 3 与例 4](../raw/41-projective-length/projective-length.tex#L107) · [定理 5](../raw/41-projective-length/projective-length.tex#L139) · [推论 6 与定理 7](../raw/41-projective-length/projective-length.tex#L157) · [命题 10](../raw/41-projective-length/projective-length.tex#L221)

对参数化的射影完全交，给出长度总和在基变换下不变的条件。分别计算保留锥顶、去掉锥顶与层化后的结果，追踪无穷远处的贡献。

**结论**　在 $\mathbb P^N$ 中由 $N$ 个固定正次数方程定义、几何纤维均为非空零维的交族有限局部自由，任意换基保持秩 $D=\prod d_i$。锥顶轨道不增加射影交数，幺模向量的单位轨道层化后才给出全部射影点。无穷远处的完整算术长度等于纤维上乘 $h^D$ 的余核维数；仅判定是否至少为 $q$ 时用 $h^q$ 即可，两种指数均最优。仿射部分有限当且仅当无穷远贡献局部常值。移动多重点的各个 Fitting 理想见第 7 节。

关联　[D11](#d11) · [D04](#d04) · [D01](#d01) · [C43](#c43)

<a id="d08"></a>

### D08　相交如何改变定义理想与局部闭包？

**已证** · 专题 · [原稿 09 §1–4](../raw/09-intersection-geometry/intersection.tex#L42)

相交由拉回给出，严格定义理想取和；局部闭包保有限交，须与全局方程闭包区分。

关联　[A09](#a09) · [D05](#d05)

<a id="d09"></a>

### D09　移动直线与幂曲线如何显示重数和退化？

**已证** · 专题 · [原稿 09 §5–7](../raw/09-intersection-geometry/intersection.tex#L132)

在带坐标的平面模型中用局部长度和喷射比较接触，追踪移动参数与特征导致的重根。

关联　[D03](#d03) · [D04](#d04) · [D07](#d07)

<a id="d10"></a>

### D10　相切是否迫使正次 Tor 非零？

**反例** · 专题 · [原稿 09 §9](../raw/09-intersection-geometry/intersection.tex#L209)

相切曲线可有全部正次 Tor 消失。另用自相交区分普通纤维积和导出相交。

关联　[D06](#d06)

<a id="d11"></a>

### D11　射影相交如何处理公共锥顶？

**已证** · 专题 · [原稿 09 §8–10](../raw/09-intersection-geometry/intersection.tex#L194)

共同作用下比较稳定子集的交和轨道商，区分保留锥顶、去顶及饱和。

关联　[C08](#c08) · [D07](#d07)

<a id="d12"></a>

### D12　一般广义空间的幂级数点与相容的各阶喷射总是等价吗？

**反例** · 专题 · [原稿 71 第 2 节](../raw/71-general-curves/general-curves.tex#L93) · [形式参数的泛性质](../raw/71-general-curves/general-curves.tex#L102) · [两个方向的反例](../raw/71-general-curves/general-curves.tex#L109) · [原稿 73 截断长度](../raw/73-abstract-geometry/abstract-geometry.tex#L322)

比较 $\mathbb X(A[[t]])$ 与 $\varprojlim_m\mathbb X(A[t]/(t^m))$。后者由带参数的幂零元函子到 $\mathbb X$ 的自然变换描述。

**结论**　仿射可表时比较映射是双射。取域作底环和系数环，对幂零元函子，相容的 $t$ 没有提升。对约化环的底集函子，比较映射只取常数项。一般情形既不保证满射，也不保证单射。

关联　[C30](#c30) · [D13](#d13) · [J09](#j09) · [F36](#f36)

<a id="d13"></a>

### D13　分歧换参后接触重数何时精确相乘，忠实平坦下降允许多少误差？

**已证** · 专题 · [原稿 71 定理 1](../raw/71-general-curves/general-curves.tex#L134) · [模分裂](../raw/71-general-curves/general-curves.tex#L141) · [纯净反映与平方像](../raw/71-general-curves/general-curves.tex#L165) · [推论 1.1](../raw/71-general-curves/general-curves.tex#L170) · [全部误差值](../raw/71-general-curves/general-curves.tex#L179)

对相容弧与目标子函子，按落在子函子内的最大截断长度定义接触重数。允许一般底环，换参为 $t=u^e$ 乘幂级数单位，$e\ge1$。反映成员资格指一个广义点换环后属于子函子即可推出它在换环前也属于该子函子。

**结论**　总有 $\mu'\ge e\mu$。若沿纯净扩张反映成员资格，等号成立。仅沿忠实平坦扩张反映时，对 $1\le m=\mu<\infty$ 恰有 $em\le\mu'\le e(m+1)-1$。固定 $e,m$ 和仿射直线上的标准弧，改变子函子即可实现区间内每一个整数。没有反映性时，平方像例使有限重数变成无穷。

关联　[D12](#d12) · [A15](#a15) · [A17](#a17) · [C31](#c31) · [C41](#c41) · [D14](#d14)

<a id="d14"></a>

### D14　几何实现何时保持曲线与可表闭子空间的有限长度拉回？

**已证** · 专题 · [原稿 72 接触子空间](../raw/72-geometric-realization/geometric-realization.tex#L288) · [反例](../raw/72-geometric-realization/geometric-realization.tex#L381) · [相交问题](../raw/72-geometric-realization/geometric-realization.tex#L462) · [原稿 78 引理 5](../raw/78-base-change/base-change.tex#L293) · [命题 5.1](../raw/78-base-change/base-change.tex#L306) · [定理 6](../raw/78-base-change/base-change.tex#L323) · [推论 6.1](../raw/78-base-change/base-change.tex#L339) · [例 6.2](../raw/78-base-change/base-change.tex#L348)

给定广义空间、映入它的概形曲线和一个可表闭子空间，假设曲线上的拉回有限长。求使实现后的方块仍为局部环化空间拉回的条件。在概形情形可以直接计算，局部主理想层上已有同一实现对应任意接触长度的反例。

**结论**　在通常仿射测试模型中，逐个交点记环境与闭子空间实现的茎为 $S,B$，曲线与交的局部环为 $A,A/I$。写 $\mathfrak m=\mathfrak m_A$。若 $I$ 有限生成且含 $\mathfrak m$ 的某次幂，比较为同构当且仅当每个典范映射 $(A/\mathfrak m I)\otimes_S B\to A/I$ 都是同构。这包括 Noether 曲线上的有限长度相交。在离散赋值环上若 $I=(t^n)$，等价于 $S/\mathfrak m_S\to B/\mathfrak m_SB$ 同构且给定的 $B\to A/I$ 不能作为 $S$-代数映射提升到 $A/(t^{n+1})$。

不加长度或有限生成条件时，先验同一个剩余纤维环条件，再令 $F=A\otimes_S B$，检验 $F_{\mathfrak m F}\to A/I$ 是否为同构。前一条件保证 $\mathfrak m F$ 为极大理想。

关联　[A27](#a27) · [D08](#d08) · [D13](#d13) · [D15](#d15) · [F37](#f37) · [F62](#f62) · [F65](#f65)

<a id="d15"></a>

### D15　允许有限局部系数时，单参数截断测试要多高的系数幂零阶才能检测闭结构？

**待研究** · 讨论 · [原稿 72 曲线检测问题](../raw/72-geometric-realization/geometric-realization.tex#L462)

先固定域 $k$ 上的有限局部代数 $H$，考察所有 $H\to B[t]/(t^n)$ 的共同核，其中 $n\ge1$，$B$ 遍历有限局部 $k$-代数且 $\mathfrak m_B^e=0$。求共同核为零所需的最小 $e$。取 $B=H$ 给出上界，$e=1$ 只使用域系数。对照 D04 中恢复重数与恢复定义理想的差别。

关联　[A01](#a01) · [A09](#a09) · [D04](#d04) · [D13](#d13) · [D14](#d14)

## E　高阶截面与导出零点

<a id="e01"></a>

### E01　导出射影化的重构

**已证** · 原题 · [10](../raw/10-higher-spaces/higher.tex) §5–6 · [原稿 64 相对纤维](../raw/64-projective-action/projective-action.tex#L81) · [一阶子群](../raw/64-projective-action/projective-action.tex#L95) · [重构](../raw/64-projective-action/projective-action.tex#L104) · [逐层输入](../raw/64-projective-action/projective-action.tex#L132) · [零点识别](../raw/64-projective-action/projective-action.tex#L135) · [作用差](../raw/64-projective-action/projective-action.tex#L168) · [完美模](../raw/64-projective-action/projective-action.tex#L176) · [稳定等价](../raw/64-projective-action/projective-action.tex#L209) · [全测试反例](../raw/64-projective-action/projective-action.tex#L224) · [混合项](../raw/64-projective-action/projective-action.tex#L266) · [非零分支](../raw/64-projective-action/projective-action.tex#L289)

给定轨道函子和零点处各阶同伦群系统，哪些稳定子作用与 Postnikov 连接数据可恢复整个同伦商？先对平方零底环计算首个可能非平凡的不变量。

**重构**　固定普通交换环，取原稿 10 的连通模与未叠化的标量同伦商。对所有有限自由模 $M$，在普通平方零扩张 $R\oplus M$ 上取约化到零的同伦纤维。保留它们关于矩阵的相容截断图，并在 $M=R$ 处标出纤维基本群与环境交换子群的交。对 $d\ge1$，这份 $d$ 阶数据等价当且仅当两个模的 $d$ 阶截断等价；保留整塔可重构原模及整个射影化。只给平坦普通代数上的未标点空间值函子也足够。若模有次数在 $[0,j]$ 的有限投射模型，$j\ge2$，则各测试上相容的基本群及其对第 $j$ 阶群的作用就够。

**为什么需要相容信息**　对每个 $n\ge2$，存在两完美模，射影化的前 $n-1$ 阶截断自然等价，且在所有连通导出代数上的轨道集合及各阶零点群分别自然同构，但整个空间值函子不等价。这里不要求逐阶同构保持作用或指定直和分解。另在 $A=\mathbb Q\oplus\mathbb Q[1]$、$X=\mathbb Q[2]$ 上，单连通覆盖的首个连接类为 $\pm ab$，这是独立的单点计算。

关联　[E09](#e09) · [E03](#e03) · [C27](#c27)

<a id="e02"></a>

### E02　高阶零点恢复关系

**已证** · 原题 · [原稿 10 §6](../raw/10-higher-spaces/higher.tex#L169) · [原稿 39 命题 1](../raw/39-derived-equations/derived-equations.tex#L61) · [推论 4](../raw/39-derived-equations/derived-equations.tex#L130) · [定理 5](../raw/39-derived-equations/derived-equations.tex#L146) · [关系模](../raw/39-derived-equations/derived-equations.tex#L168) · [例 6–7](../raw/39-derived-equations/derived-equations.tex#L198) · [冗余方程与截断](../raw/39-derived-equations/derived-equations.tex#L228)

保留所有测试对象上的提升空间及其到环境的映射，确定能恢复哪些方程、关系模与高阶协同关系。比较添加冗余零方程前后的同伦纤维，明确允许的表示等价。

**结论**　固定环境，一般空间值测试恢复支集与相容的零同伦族；保留目标环路作用可恢复支集上的方程。对普通环 $A$ 上投射模给出的方程 $f:F\to A$，令 $I=\operatorname{im} f$。表示等价当且仅当理想相同且到 $I/I^2$ 的满射 $F/IF\to I/I^2$ 在固定余法模上同构。一阶截断的导出测试已足以判等价，有限标量组在非空零点概形上添加零方程可被检出。第一同伦模是原始关系模除以 Koszul 关系；原始关系模本身一般不能恢复。判据在单纯交换代数与连通交换代数谱中均成立，两种约定的高阶同伦模可不同。

关联　[E11](#e11) · [D06](#d06)

<a id="e03"></a>

### E03　固定零阶空间的提升

**已证** · 延伸 · [原稿 10 §4](../raw/10-higher-spaces/higher.tex#L115) · [原稿 43 定理 2](../raw/43-postnikov-lifts/postnikov-lifts.tex#L73) · [命题 3 与例 4](../raw/43-postnikov-lifts/postnikov-lifts.tex#L100) · [命题 5 与例 6](../raw/43-postnikov-lifts/postnikov-lifts.tex#L122) · [系数检验](../raw/43-postnikov-lifts/postnikov-lifts.tex#L150) · [定理 10](../raw/43-postnikov-lifts/postnikov-lifts.tex#L178) · [定理 11 与例 12](../raw/43-postnikov-lifts/postnikov-lifts.tex#L191) · [等价与重构](../raw/43-postnikov-lifts/postnikov-lifts.tex#L223)

固定集合值函子及各阶局部系数系统，构造逐阶提升的障碍与等价关系。先在群作用基上检验，区分逐点可提升与自然相容的提升。

**结论**　对小 $\infty$-范畴上的空间值预层，先在零阶函子的元素范畴上求解首层的共轭与四面体方程，并让各阶系数同时满足搬运方程。不指定逐点粘合类时，这就是整塔存在的充要条件。群作用基上按稳定子分解，首层的外作用有中心系数的三阶障碍；一般指标上即使所有对象都没有非平凡自同构，首层仍可能无解。固定前层 $Y$ 和实际系数 $A$ 后，第 $r\ge2$ 层的带标识等价类由 $H^{r+1}(\int Y;A)$ 分类。指定逐点粘合类时，延拓障碍落在相对 $H^{r+2}$。仅固定限制类与还固定限制等价的答案可不同。整塔判等须保留逐阶比较的相容性。

关联　[E08](#e08) · [E07](#e07)

<a id="e04"></a>

### E04　截断与截面交换

**已证** · 边界 · [原稿 10 §4](../raw/10-higher-spaces/higher.tex#L115) · [原稿 42 定理 5](../raw/42-section-truncation/section-truncation.tex#L139) · [定理 6](../raw/42-section-truncation/section-truncation.tex#L171) · [例 7](../raw/42-section-truncation/section-truncation.tex#L192) · [推论 8–9](../raw/42-section-truncation/section-truncation.tex#L218) · [零阶端点](../raw/42-section-truncation/section-truncation.tex#L239)

已知群基反例。给出保证某一阶截断与取截面交换的有限维或连通性假设，并在临界阶算出比较映射的纤维。

**结论**　固定小指标 $\mathcal I$ 和 $n\ge 1$、$0\le m\le n$。对所有空间值图，先逐点截到 $n$ 阶再取相容截面保留 $m$ 型，当且仅当所有阿贝尔系数图在 $n-m$ 以上的上同调为零。临界阶的提升空间与截断后比较映射的纤维不同：正阶要取连接映射的余核，零阶要取环路作用的轨道。对 CW 底，普遍同阶交换等价于各分量可缩；普通小范畴则等价于每个分量的幂等完备化有始对象。一般高阶指标的零阶情形还须检验连通群胚图。

关联　[E08](#e08) · [E05](#e05) · [E07](#e07)

<a id="e05"></a>

### E05　高阶下降与收敛

**已证** · 边界 · [原稿 02 §7](../raw/02-local-geometry/local-geometry.tex#L221) · [原稿 10 §6](../raw/10-higher-spaces/higher.tex#L187) · [原稿 49 命题 1](../raw/49-postnikov-descent/postnikov-descent.tex#L67) · [例 2](../raw/49-postnikov-descent/postnikov-descent.tex#L75) · [引理 3](../raw/49-postnikov-descent/postnikov-descent.tex#L107) · [定理 4](../raw/49-postnikov-descent/postnikov-descent.tex#L119) · [逆向与例 5](../raw/49-postnikov-descent/postnikov-descent.tex#L145) · [命题 6](../raw/49-postnikov-descent/postnikov-descent.tex#L174)

对选定覆盖拓扑，区分普通下降、超下降和 Postnikov 塔收敛。先核验有一致截断界的空间，再给出能够推广到无界情形的具体条件。

**结论**　在小 Zariski 站点上，层内 Postnikov 塔收敛推出超下降，超下降推出普通下降；两逆命题在仿射情形均有反例。有一致有限截断界的普通层自动满足其余条件，有限维谱空间上任意普通层均收敛。对可数列非空有限偏序集的开闭分块加一个尾部极限点，所有普通层都超完备；所有层的塔收敛等价于所有相容塔有效，也等价于各块对全部阿贝尔系数图的上同调维数一致有界。无界时可在极限点的茎上检出乘积模直和。该判据不外推到一般站点。

关联　[E04](#e04) · [A06](#a06)

<a id="e06"></a>

### E06　高阶松比较的选择

**待研究** · 延伸 · [10](../raw/10-higher-spaces/higher.tex) §3、[11](../raw/11-abstract-morphisms/properties.tex) §6、[12](../raw/12-limits-colimits/limits.tex) §6

固定松比较方向及模型，刻画高阶系统的映射对象与加权极限。明确底层无穷范畴的完备性结论能否提升到所选加权极限。

关联　[E10](#e10) · [F12](#f12)

<a id="e07"></a>

### E07　截面上同调与局部系数

**已证** · 延伸 · [原稿 07 §3](../raw/07-base-examples/examples.tex#L99) · [原稿 10 §4](../raw/10-higher-spaces/higher.tex#L115) · [原稿 42 命题 1](../raw/42-section-truncation/section-truncation.tex#L63) · [连接映射](../raw/42-section-truncation/section-truncation.tex#L80) · [例 2–3](../raw/42-section-truncation/section-truncation.tex#L93) · [一般图的截面群](../raw/42-section-truncation/section-truncation.tex#L120)

从平凡群作用系数推广到非平凡作用及可变纤维，计算截面空间的同伦群，构造短正合系数列诱导的连接映射并核对自然性。

**结论**　对任意小指标上的阿贝尔系数图 $M$，$\pi_i\Gamma K(M,r)=H^{r-i}(\mathcal I;M)$（$0\le i\le r$），更高次为零。短正合系数列的连接映射来自截面谱的边界，对系数列映射和指标限制自然。符号作用与变纤维图分别给出显式计算。一般空间值图按实际截面拉回各层系数，逐层用提升纤维的长正合列，并在极限处保留 $\lim^1$ 项。

关联　[E03](#e03) · [E08](#e08) · [E04](#e04)

<a id="e08"></a>

### E08　截断是否总与取截面交换？

**反例** · 专题 · [原稿 10 §4](../raw/10-higher-spaces/higher.tex#L115)

循环群基上的截面同伦群给出反例，逐点截断会漏掉群上同调数据。

关联　[E03](#e03) · [E04](#e04)

<a id="e09"></a>

### E09　高阶射影商在零轨道上能读出什么？

**已证** · 专题 · [原稿 10 §5](../raw/10-higher-spaces/higher.tex#L141)

计算零点处的稳定子及同伦群，区分一阶半直积和高阶直和。这些群不附带作用和分解标记时不足以恢复同伦商，反例与补充数据见 [E01](#e01)。

关联　[E01](#e01) · [C09](#c09) · [C15](#c15)

<a id="e10"></a>

### E10　怎样从基对象与映射空间描述高阶截面？

**已证** · 专题 · [原稿 10 §1–3](../raw/10-higher-spaces/higher.tex#L43)

给出取同伦纤维的截面描述，区分严格、松与余笛卡尔条件。一般加权极限另列。

关联　[E06](#e06) · [F08](#f08)

<a id="e11"></a>

### E11　高阶零点中的零同伦有何作用？

**已证** · 专题 · [原稿 10 §6](../raw/10-higher-spaces/higher.tex#L169)

同伦拉回保留到零的路径，给定自然零同伦后可作路径平移；仅取集合值零点会丢失这项数据。

关联　[E02](#e02) · [D06](#d06)

<a id="e12"></a>

### E12　哪些纯净扩张能有效下降导出模？

**已证** · 专题 · [原稿 27 定理 5](../raw/27-module-descent/module-descent.tex#L191)

任意普通交换环的纯净同态均有效下降无界导出模（使用导出张量幂的模范畴全极限）；有限纯净族通过有限积展开也成立。关键是纯净性反映同调像，[引理 4](../raw/27-module-descent/module-descent.tex#L150) 给出扩张后分裂塔的统一有限阶段像公式，再用 Barr–Beck–Lurie 定理。不要求平坦或有限 Tor 维数，不声称厚张量理想意义的 descendability。

关联　[E05](#e05) · [A15](#a15) · [A19](#a19)

## F　索引系统、正则性、正合性与抽象几何

<a id="f01"></a>

### F01　使 C 成立的基变换条件

**已证** · 原题 · [14](../raw/14-regularity/regularity.tex) §5、8 · [原稿 22 定理 1](../raw/22-regular-quotients/regular-quotients.tex#L99) · [§3](../raw/22-regular-quotients/regular-quotients.tex#L122)

从 Beck–Chevalley 比较与 Frobenius 互反律出发，找出保证第 2 章条件 C 的充分条件。写出比较箭头的分解，并用三直线例检查删去某项假设后的结论。

**结论**　条件 C 等价于两项正则满性。第一项是沿基正则满态射作任意基变换的 Beck–Chevalley 比较，第二项是沿基正则满态射的切片 Frobenius 比较。式 (3) 给出分解。三直线例表明普通乘积检验不够，带色三元组表明不能省去第一项。再加 V 即得到总范畴正则的充要条件。

关联　[F09](#f09) · [F10](#f10) · [F02](#f02) · [F14](#f14)

<a id="f02"></a>

### F02　有效商与下降

**已证** · 原题 · [14](../raw/14-regularity/regularity.tex) §6、8 · [原稿 22 定理 2](../raw/22-regular-quotients/regular-quotients.tex#L153) · [§5](../raw/22-regular-quotients/regular-quotients.tex#L176)

沿基有效商 $e$ 比较 $e^*$ 的下降数据与纤维关系。找出保证关系比较为同构的假设，并解释指定子集系统中的失效；单独检验纤维余等化子存在性。

**结论**　设总范畴正则，基及纤维 Barr 正合。取基商 $e$，则关系 $(R,S)$ 有效当且仅当它包含余笛卡尔箭头 $(e,1)$ 的核对。此时沿该箭头取关系的正则像，再在靶纤维内取商即可。指定子集例中对象下降有效，但核对只能恢复 $R$ 在指定子集上的限制，可能严格大于 $S$。

关联　[F01](#f01) · [F03](#f03) · [F04](#f04) · [F10](#f10) · [F14](#f14)

<a id="f03"></a>

### F03　余等化子的存在

**已证** · 边界 · [14](../raw/14-regularity/regularity.tex) §4、6 · [原稿 22 命题 3](../raw/22-regular-quotients/regular-quotients.tex#L210) · [定理 4](../raw/22-regular-quotients/regular-quotients.tex#L235) · [命题 6](../raw/22-regular-quotients/regular-quotients.tex#L287) · [§10](../raw/22-regular-quotients/regular-quotients.tex#L311)

基与纤维均正合但纤维不假设余完备时，描述由总等价关系诱导的箭头对。何时能在纤维内生成有效等价关系并取商？给出构造或明确的失败例。

**结论**　总商存在当且仅当诱导箭头对的共同像 $H$ 在靶纤维中生成最小等价关系。第 6–7 节给出稳定幂、递增可数并与有限指标族三种构造。仅假设基和纤维正合不能保证取商。第 9–10 节的带色三元组例中，若总商存在，就能为整数平面上的恒等与同时平移构造余等化子，而其所需核对在给定语言中不可定义。该系统不满足 C。[F15](#f15) 另给出满足 C 和 V 的反例。

关联　[F01](#f01) · [F02](#f02) · [F04](#f04) · [F14](#f14) · [F15](#f15)

<a id="f04"></a>

### F04　正合完备化

**已证** · 延伸 · [14](../raw/14-regularity/regularity.tex) §7–8 · [原稿 22 定理 7](../raw/22-regular-quotients/regular-quotients.tex#L335) · [§12](../raw/22-regular-quotients/regular-quotients.tex#L358) · [§13](../raw/22-regular-quotients/regular-quotients.tex#L382)

为指定子集范畴构造 Barr 正合完备化的具体模型，比较它与集合箭头范畴。必须验证普遍性质，再考察逐纤维正合完备化能否给出同一结果。

**结论**　指定子集范畴的正合完备化（ex/reg）等价于集合箭头范畴。关系 $(R,S)$ 的商是箭头 $X/S\to B/R$，核对两端分别恢复 $S,R$。逐纤维作正合完备化保持原有的子集偏序，无法得到这个模型。定理 7 对有二元余积且余积入射为单态射的 Barr 正合范畴证明了相应的正则函子延拓及自然变换的唯一延拓。

关联　[F02](#f02) · [F03](#f03) · [F09](#f09) · [F10](#f10)

<a id="f05"></a>

### F05　子对象格的逻辑结构

**已证** · 延伸 · [13](../raw/13-indexed-spaces/indexed.tex) §5、[14](../raw/14-regularity/regularity.tex) §2 · [卷 01 §3](../reading/v5/01-indexed.tex#L75) · [带参数互反](../reading/v5/01-indexed.tex#L104)

在已得完备格上，判定有限交何时分配于任意并，直接像何时满足带参数的互反律。用基上分配律和跨纤维逆像的保并性分开检验。

**结论**　在基、纤维正则，纤维有始对象，传递有右伴随且相应子对象格完备的范围内，给出总子对象格分配律的充要条件。除基及纤维分配、逆像保非空并外，还需检验含底项的二元比较和基上并覆盖的底项条件。对任意基箭头，直接像的带参数互反等价于从交的正向传递到转置像与参数之交的比较为正则满。四元素布尔格反例和链例区分了底项条件与保底。

关联　[F08](#f08) · [F06](#f06)

<a id="f06"></a>

### F06　总范畴的拓扑斯条件

**已证** · 延伸 · [12](../raw/12-limits-colimits/limits.tex) §5、[13](../raw/13-indexed-spaces/indexed.tex) §3、[14](../raw/14-regularity/regularity.tex) §5–8 · [原稿 24 定理 7](../raw/24-effective-quotients/effective-quotients.tex#L366) · [证明续](../raw/24-effective-quotients/effective-quotients.tex#L383) · [§15](../raw/24-effective-quotients/effective-quotients.tex#L437)

以基和纤维均为 Grothendieck 拓扑斯为起点，逐项检验小生成族、余积不交与稳定性及等价关系有效性。给出可验证的充分条件和必要性反例。

**结论**　设基和各纤维为同一宇宙中的 Grothendieck 拓扑斯，有 $f_!\dashv f^*$ 且总范畴局部小。总范畴为 Grothendieck 拓扑斯，当且仅当 F01、F02 的全部检验通过，总余积入射单且两两不交，余积拉回比较式 (10) 可逆，并有一小集基对象，从这些对象出发的全部箭头的逆像联合检测纤维单态射是否可逆。原稿 24 用带色三元组、无序二元组与非空性分别检验正则性、关系有效性和余积稳定性。

关联　[F01](#f01) · [F02](#f02) · [F05](#f05) · [F14](#f14) · [F23](#f23) · [F24](#f24)

<a id="f07"></a>

### F07　系统改变与像分解

**待研究** · 延伸 · [13](../raw/13-indexed-spaces/indexed.tex) §6、[14](../raw/14-regularity/regularity.tex) §3

对松系统态射，判定基函子、纤维函子与比较变换分别需保持什么，才能传递强像、正则商及有效关系。先处理比较可逆的情形，再构造不可逆比较的反例。

关联　[F08](#f08) · [F09](#f09)

<a id="f08"></a>

### F08　一般索引系统的单满态射和子对象偏序如何计算？

**已证** · 专题 · [原稿 13 §1–7](../raw/13-indexed-spaces/indexed.tex#L59)

用两种分解和基因子的比较得到判据，子对象包含需跨纤维比较。

关联　[F05](#f05) · [F07](#f07)

<a id="f09"></a>

### F09　强商必为正则商吗？

**反例** · 专题 · [原稿 14 §3–4](../raw/14-regularity/regularity.tex#L113)

平面中三条直线的例子给出强满而非正则满的箭头；核对不足以恢复该商。

关联　[F01](#f01) · [F04](#f04)

<a id="f10"></a>

### F10　总范畴正则性与正合性有哪些纤维判据？

**已证** · 专题 · [原稿 14 §5–8](../raw/14-regularity/regularity.tex#L160)

在原稿假设下用 V、C 与关系有效性检验；偏序基有完整判据，更一般的充分条件另列。

关联　[F01](#f01) · [F02](#f02) · [F03](#f03)

<a id="f11"></a>

### F11　抽象广义空间的伴随、等价与单态射如何检验？

**已证** · 专题 · [原稿 11 §1–6](../raw/11-abstract-morphisms/properties.tex#L50)

在给定严格模型中分别比较基箭头和二阶数据；遗忘后的单性需要额外测试对象。

关联　[B13](#b13) · [E06](#e06) · [F25](#f25) · [F32](#f32)

<a id="f12"></a>

### F12　抽象广义空间何时完备或余完备？

**已证** · 专题 · [原稿 12 §1–6](../raw/12-limits-colimits/limits.tex#L56)

在相应底层完备性假设下由全局点范畴的离散性判定，并给出指定底层锥的提升判据。

关联　[F03](#f03) · [E06](#e06)

<a id="f13"></a>

### F13　底层有余积就能在带点模型取二元余积吗？

**反例** · 专题 · [原稿 12 §3](../raw/12-limits-colimits/limits.tex#L109)

在以 Cat 为底层的原稿模型中，单位对象与自身的余积不存在。

关联　[F12](#f12)

<a id="f14"></a>

### F14　有限指标族系统如何检验正则性和正合性？

**已证** · 专题 · [原稿 22 定理 4](../raw/22-regular-quotients/regular-quotients.tex#L235) · [定理 5](../raw/22-regular-quotients/regular-quotients.tex#L271) · [幂集例](../raw/22-regular-quotients/regular-quotients.tex#L281)

基取有限集，纤维为 $\mathcal E^{T(B)}$，其中 $T$ 是有限集的自函子，$\mathcal E$ 非平凡、Barr 正合，有限余积不交且沿拉回稳定。总范畴正则当且仅当 $T$ 将沿满射的拉回送到弱拉回。此时每个等价关系都有商。对每个基满射 $e$，从对角指标出发作对称和合成闭包，有限步得到 $J_e$。总范畴正合当且仅当每次都覆盖两端投影相同的全部指标。幂集函子给出有商而未必有效的例子。

关联　[F01](#f01) · [F02](#f02) · [F03](#f03) · [F06](#f06) · [F15](#f15)

<a id="f15"></a>

### F15　再假设总范畴正则，任一内部等价关系都有商吗？

**反例** · 延伸 · [原稿 22 §6](../raw/22-regular-quotients/regular-quotients.tex#L227) · [§7](../raw/22-regular-quotients/regular-quotients.tex#L234) · [§9](../raw/22-regular-quotients/regular-quotients.tex#L284) · [原稿 23 定理 1](../raw/23-marked-families/marked-families.tex#L68) · [命题 4](../raw/23-marked-families/marked-families.tex#L115) · [命题 8](../raw/23-marked-families/marked-families.tex#L202) · [§7](../raw/23-marked-families/marked-families.tex#L215)

在 F03 的正合基与正合纤维上再要求 V 和 C，不假设纤维余完备。能否总为 $H$ 构造最小等价关系，或给出保持总范畴正则的失败例？原稿 22 第 7 节涵盖一类有限指标族，第 9 节反例不满足 C。这里只要求商存在，允许核对扩大原关系。

**结论**　答案是否定的。原稿 23 以有限集为基，各纤维 Barr 正合且有有限余积，全部基拉回方块的 Beck–Chevalley 比较可逆，切片 Frobenius 比较正则满。两指标关系若有商，就能为恒等与平移构造余等化子。所有轨道的示性函数迫使其核对恰为轨道关系，但引理 6 排除了该关系的可定义性。

关联　[F01](#f01) · [F02](#f02) · [F03](#f03) · [F14](#f14) · [F16](#f16) · [F17](#f17) · [F18](#f18)

<a id="f16"></a>

### F16　在每个指标上至多有一个标记的有限族中，何时所有内部等价关系都有商？

**已证** · 专题 · [原稿 23 定理 5](../raw/23-marked-families/marked-families.tex#L139) · [推论 12](../raw/23-marked-families/marked-families.tex#L311)

设 $\mathcal E$ 正合，有限余积不交且沿拉回稳定，标记均由固定的 $U$ 发出。所有关系都有商当且仅当 $\mathcal E$ 中每对 $U\rightrightarrows V$ 都有余等化子。只需检验两份 $V$ 各带一个标记、跨指标关系是无标记恒等图的情形。这还等价于到正合完备化的包含函子有左伴随。

关联　[F03](#f03) · [F15](#f15) · [F17](#f17)

<a id="f17"></a>

### F17　带标记有限族的正合完备化保留哪些数据？

**已证** · 专题 · [原稿 23 命题 10](../raw/23-marked-families/marked-families.tex#L249) · [定理 11](../raw/23-marked-families/marked-families.tex#L271) · [§10](../raw/23-marked-families/marked-families.tex#L289)

在 F16 的假设下，放宽每个指标上至多一个标记的限制，允许任意有限多个带编号的标记，即得正合完备化（ex/reg）。标记集、指标集与底层总值分别取商。原关系有效当且仅当商标记集到商指标集的映射为单射。

关联　[F02](#f02) · [F04](#f04) · [F15](#f15) · [F16](#f16)

<a id="f18"></a>

### F18　总范畴正则时，怎样用一次核对比较保证关系有商？

**已证** · 专题 · [原稿 23 定理 13](../raw/23-marked-families/marked-families.tex#L320) · [§12](../raw/23-marked-families/marked-families.tex#L348) · [非必要性](../raw/23-marked-families/marked-families.tex#L371)

在 F15 的假设下，取基商 $e$，将关系第二腿沿基关系第二投影转置成分裂满态射 $v:Y\to X$。若 $e_!(Y\times_XY)\to e_!Y\times_{e_!X}e_!Y$ 正则满，则 F03 中的 $H$ 已经传递，可直接在纤维内取有效商。对所有分裂满态射作此要求足以保证全部总商存在。将 F15 的底层范畴换成集合，所有商都存在，比较仍可失败。

关联　[F01](#f01) · [F02](#f02) · [F03](#f03) · [F14](#f14) · [F15](#f15)

<a id="f19"></a>

### F19　补入有效商后能保留基与逆像吗？

**已证** · 专题 · [原稿 24 定理 1](../raw/24-effective-quotients/effective-quotients.tex#L153) · [定理 2](../raw/24-effective-quotients/effective-quotients.tex#L187)

沿用原稿 22 的假设，基和纤维正合，总范畴正则。正合完备化（ex/reg）有唯一到相容同构的正则投影延拓。各纤维正合，嵌入保持逆像，旧对象的子对象格不变。若还要求保留全部基正则满态射上的旧余笛卡尔箭头，则任何固定基、全忠实且保持有限极限的正合扩充都迫使旧总范畴已经正合。

关联　[F01](#f01) · [F02](#f02) · [F04](#f04) · [F17](#f17) · [F20](#f20) · [F23](#f23)

<a id="f20"></a>

### F20　如何计算补商后的正向传递？

**已证** · 专题 · [原稿 24 定理 3](../raw/24-effective-quotients/effective-quotients.tex#L217) · [两组实例](../raw/24-effective-quotients/effective-quotients.tex#L288)

在 F19 的完备化中，取 $Q=JA/JD$，表示的基商为 $d:pA\to B$。沿基正则满态射 $e:B\to C$ 的余笛卡尔提升存在，当且仅当包含 $D$ 且基为 $ed$ 的核对的旧等价关系有最小元 $M$。新值为 $JA/JM$。指定子集例保留两个见证，带标记族例保留两个不同的标记编号。

关联　[F02](#f02) · [F04](#f04) · [F15](#f15) · [F17](#f17) · [F19](#f19) · [F21](#f21) · [F22](#f22)

<a id="f21"></a>

### F21　哪些新商可以普遍地映回旧对象？

**已证** · 专题 · [原稿 24 定理 4](../raw/24-effective-quotients/effective-quotients.tex#L240) · [比较公式](../raw/24-effective-quotients/effective-quotients.tex#L252) · [反例](../raw/24-effective-quotients/effective-quotients.tex#L308)

$JA/JD$ 到旧对象有普遍箭头，等价于 $D$ 在旧范畴有余等化子，也等价于包含 $D$ 的旧有效等价关系有最小元。对旧对象沿基正则满态射的新传递，若存在，它到旧传递的比较就是这种普遍箭头，比较的核对由式 (7) 给出。原稿 23 的平移例没有普遍箭头。

关联　[F03](#f03) · [F15](#f15) · [F16](#f16) · [F19](#f19) · [F20](#f20)

<a id="f22"></a>

### F22　正合完备化何时仍有全部基箭头上的正向传递？

**已证** · 专题 · [原稿 24 定理 5](../raw/24-effective-quotients/effective-quotients.tex#L268)

在 F19 的假设下，若各纤维子对象成集且有任意小交，始对象截面保持基正则满态射的核对，总范畴有不交且拉回稳定的有限余积，则全部提升均存在。第一项也可换为 F20 中所需的最小元总存在。证明先添加目标指标的始对象，再沿分裂满态射传递。这组条件只断言充分性。

关联　[F14](#f14) · [F18](#f18) · [F19](#f19) · [F20](#f20) · [F23](#f23)

<a id="f23"></a>

### F23　总范畴尚不正则时怎样在固定基上补商？

**已证** · 专题 · [原稿 24 定理 6](../raw/24-effective-quotients/effective-quotients.tex#L323) · [代价与比较](../raw/24-effective-quotients/effective-quotients.tex#L337) · [三直线](../raw/24-effective-quotients/effective-quotients.tex#L347)

基正合，投影 $p$ 左正合且有全忠实右伴随 $t$。设总范畴有有限极限，取它到正合范畴 $\mathcal H$ 的全忠实左正合嵌入 $y$，可用预层。以 $\mathcal H/y(tB)$ 为新纤维，正向用后复合，逆向用拉回，所得总范畴正合。保留旧箭头、有限极限与逆像，可能增加子对象。三直线例的新像只收录经某一条线分解的映射。

关联　[F06](#f06) · [F09](#f09) · [F19](#f19) · [F22](#f22) · [F24](#f24)

<a id="f24"></a>

### F24　什么时候可由终指标的纤维重建整个拓扑斯？

**已证** · 专题 · [原稿 24 推论 8](../raw/24-effective-quotients/effective-quotients.tex#L389) · [可达性](../raw/24-effective-quotients/effective-quotients.tex#L403) · [定理 9](../raw/24-effective-quotients/effective-quotients.tex#L417)

在 F06 的假设下，另设到终指标的逆像保持始对象。令 $\mathcal H=\mathcal F(1)$，$\Sigma_B$ 为沿 $B\to1$ 的正向传递，$TB=\Sigma_B1_B$。总范畴是 Grothendieck 拓扑斯，当且仅当 $T$ 左正合且可达，所有 $X\mapsto(\Sigma_BX\to TB)$ 给出到 $\mathcal H/TB$ 的等价。可达性又等价于式 (11) 的小集联合满检验。

关联　[F05](#f05) · [F06](#f06) · [F19](#f19) · [F23](#f23)

<a id="f25"></a>

### F25　允许全部松保点态射时，能否同时实现空空间和非空空间？

**反例** · 专题 · [原稿 73 命题 1](../raw/73-abstract-geometry/abstract-geometry.tex#L72) · [定理 1](../raw/73-abstract-geometry/abstract-geometry.tex#L74)

严格终对象给出任意两空间之间的常值系统箭头和恒等比较，两个方向都存在。因此任何取值于拓扑空间的普通函子要么处处取空空间，要么处处取非空空间。广义点组成的切片仍给出筛格，但含泛点的筛已经是全筛。

关联　[F11](#f11) · [F26](#f26) · [F32](#f32)

<a id="f26"></a>

### F26　从抽象测试预层如何构造局部环化空间，何时能恢复原范畴的态射？

**已证** · 专题 · [原稿 73 定理 2](../raw/73-abstract-geometry/abstract-geometry.tex#L91) · [定理 3](../raw/73-abstract-geometry/abstract-geometry.tex#L104) · [命题 8.2](../raw/73-abstract-geometry/abstract-geometry.tex#L355)

测试函子 $i$ 稠密恰当且仅当每个对象为其测试图的典范余极限。给定局部环化空间模型 $S$，对任意预层 $P$，按测试图作点商、终拓扑与相容截面层。截面芽的可逆性沿局部同态双向传递，可逆域在点商上开，由此证明每个茎局部。实现满足 $\operatorname{Hom}(\rho_S P,Z)\simeq\operatorname{Nat}(P,h_Z^S)$。

**结论**　若 $i$ 全忠实且稠密，对固定目标 $y$，所有源的态射在实现后可区分（分别可唯一恢复全部几何态射），当且仅当 $Ny\to h_{\rho y}^S$ 逐项单射（分别为同构）。

关联　[A22](#a22) · [A28](#a28) · [F25](#f25) · [F27](#f27) · [F31](#f31) · [F33](#f33) · [F36](#f36) · [F38](#f38) · [F41](#f41) · [F60](#f60)

<a id="f27"></a>

### F27　何时几何实现与所有预层的开限制交换？

**已证** · 专题 · [原稿 73 定理 4](../raw/73-abstract-geometry/abstract-geometry.tex#L140) · [推论 4.1](../raw/73-abstract-geometry/abstract-geometry.tex#L163) · [开基判据](../raw/73-abstract-geometry/abstract-geometry.tex#L168) · [线性测试反例](../raw/73-abstract-geometry/abstract-geometry.tex#L176)

充要条件是每个模型的每个开集都由像落入其中的测试筛实现，即条件 (L)。按测试分解开子预层，沿等价链、相对拓扑和相容截面逐项限制。只需在任选开基上验证，不要求开基对交或逆像封闭。开集上的函数由开子预层到标量预层的自然变换给出。仅用线性箭头时，去原点直线对应空筛，稠密性不能推出 (L)。

关联　[A22](#a22) · [F26](#f26) · [F28](#f28) · [F30](#f30) · [F31](#f31) · [F34](#f34) · [F42](#f42) · [F43](#f43) · [F49](#f49)

<a id="f28"></a>

### F28　模型上的开集何时由原取值系统的开子对象实现？

**已证** · 专题 · [原稿 73 定理 5](../raw/73-abstract-geometry/abstract-geometry.tex#L186) · [开拉回](../raw/73-abstract-geometry/abstract-geometry.tex#L196) · [去原点平面](../raw/73-abstract-geometry/abstract-geometry.tex#L198) · [稠密但非全忠实](../raw/73-abstract-geometry/abstract-geometry.tex#L204)

在 $i$ 全忠实且稠密及 (L) 下，具有唯一分解性质的开子对象存在，恰当且仅当对应的开子预层在 $N$ 的本质像中。由测试像联合满检验分解。存在所需开子对象时，开限制可沿任意箭头拉回。去原点平面无法由仿射对象表示。只假设稠密也不足以识别测试对象的实现。

关联　[F27](#f27) · [F29](#f29) · [F30](#f30) · [F37](#f37)

<a id="f29"></a>

### F29　怎样自由补入形式开限制，重复扩充会保留哪些信息？

**已证** · 专题 · [原稿 73 定理 6](../raw/73-abstract-geometry/abstract-geometry.tex#L216) · [二点反例](../raw/73-abstract-geometry/abstract-geometry.tex#L225) · [两个伴随](../raw/73-abstract-geometry/abstract-geometry.tex#L232) · [命题 6.2](../raw/73-abstract-geometry/abstract-geometry.tex#L241)

以对象及其实现的一个开集组成新对象，保留将源开集送入目标开集的全局箭头。全开嵌入全忠实，开拉回按逆像计算。向沿开包含有笛卡尔提升的系统延拓并保持指定开限制，等价于在原范畴上给出实现之上的函子。连续限制可以合并，但从二次扩充遗忘中间开集的函子虽有左右伴随，通常不满。

关联　[F08](#f08) · [F28](#f28) · [F30](#f30) · [F35](#f35) · [F44](#f44)

<a id="f30"></a>

### F30　一般对象上的态射粘合何时可归结到测试对象？

**已证** · 专题 · [原稿 73 定理 7](../raw/73-abstract-geometry/abstract-geometry.tex#L268) · [空覆盖](../raw/73-abstract-geometry/abstract-geometry.tex#L284) · [生成拓扑](../raw/73-abstract-geometry/abstract-geometry.tex#L289)

在 F28 的假设下再设所有开限制均存在。任意源的开覆盖上能唯一粘合态射，等价于只对源 $iT$ 检验，也等价于每个 $Ny$ 是由开覆盖筛生成的拓扑的层。筛取各开集对应筛的逐对象并。拉回覆盖后逐测试延拓，唯一性保证自然性，再由稠密性粘合。空覆盖要求空实现对象为始对象，单项空开覆盖不能代替它。

关联　[F27](#f27) · [F28](#f28) · [F29](#f29) · [F31](#f31) · [F35](#f35) · [F44](#f44) · [F51](#f51)

<a id="f31"></a>

### F31　哪些测试拓扑的层化对所有预层保持几何实现？

**已证** · 专题 · [原稿 73 命题 7.2](../raw/73-abstract-geometry/abstract-geometry.tex#L297) · [开覆盖拓扑](../raw/73-abstract-geometry/abstract-geometry.tex#L305)

要求层化单位在实现后总是同构，等价于每个覆盖筛的包含在实现后给出同构，也等价于对所有局部环化空间 $Z$，$h_Z^S$ 为层。在 (L) 下，模型的开覆盖生成的拓扑满足此条件。这里不保证层化后仍由原系统中的对象表示。

关联　[A23](#a23) · [F26](#f26) · [F27](#f27) · [F30](#f30) · [F42](#f42) · [F48](#f48) · [F49](#f49)

<a id="f32"></a>

### F32　固定系统的几何实现如何延拓到指定的取值系统变化？

**已证** · 专题 · [原稿 73 定理 8](../raw/73-abstract-geometry/abstract-geometry.tex#L332) · [测试上构造](../raw/73-abstract-geometry/abstract-geometry.tex#L348) · [换环截面](../raw/73-abstract-geometry/abstract-geometry.tex#L350)

对含恒等且对复合封闭的一类系统箭头，保留其上全部比较。延拓等价于给出满足单位律与复合律的自然比较 $\lambda_f:\rho_X\to\rho_Y f_!$，若保二阶结构还要检验二阶相容。左 Kan 扩张将比较的构造归结到源测试。沿 $R\to B$ 换基的自然投影，其自然截面与 $R$-代数收缩 $B\to R$ 一一对应。

关联　[A13](#a13) · [F07](#f07) · [F11](#f11) · [F25](#f25) · [F26](#f26)

<a id="f33"></a>

### F33　开限制和态射粘合能否保证实现忠实、反映同构或保持拉回？

**反例** · 专题 · [原稿 73 命题 8.2](../raw/73-abstract-geometry/abstract-geometry.tex#L355) · [反例 8.3](../raw/73-abstract-geometry/abstract-geometry.tex#L376) · [例 8.4](../raw/73-abstract-geometry/abstract-geometry.tex#L384)

对同一个二阶循环群的作用集，常值实点模型只见轨道，既不能区分非平凡平移与恒等，也把自由轨道到单点实现为同构。自由轨道在单点上的自拉回实现为两个点，两个实现的拉回只有一个点。

**对照**　取带共轭的复点模型，底拓扑和开覆盖不变，但两种实代数自同态区分自由轨道的元素，且 $\mathbb C\otimes_{\mathbb R}\mathbb C\simeq\mathbb C\times\mathbb C$ 区分两条轨道。此实现全忠实且保持拉回。

关联　[A27](#a27) · [F26](#f26) · [F34](#f34) · [F36](#f36) · [F37](#f37) · [F63](#f63)

<a id="f34"></a>

### F34　给定生成元与覆盖，还需哪些内在数据才能确定测试模型？

**已证** · 专题 · [原稿 73 测试的选择](../raw/73-abstract-geometry/abstract-geometry.tex#L401) · [模型对照](../raw/73-abstract-geometry/abstract-geometry.tex#L366) · [原稿 74 定理 5](../raw/74-internal-geometry/internal-geometry.tex#L266) · [反例 5.1](../raw/74-internal-geometry/internal-geometry.tex#L279) · [原稿 76 定理 5](../raw/76-partial-geometry/partial-geometry.tex#L212) · [反向构造](../raw/76-partial-geometry/partial-geometry.tex#L226) · [普通模型](../raw/76-partial-geometry/partial-geometry.tex#L266) · [仅假定 (L)](../raw/76-partial-geometry/partial-geometry.tex#L268)

固定范畴、生成元和允许的覆盖，寻找能把满足开限制条件的几何模型确定到自然同构的条件。应能区分相同底空间与不同结构层作用，并说明模型变化对开子对象的影响。

**结论**　固定站点时，满足开限制、开覆盖给出覆盖筛、覆盖筛实现为原模型这三条条件的无点模型，恰由内部标量环和满足开集及可逆域公理的嵌入 $\Sigma\hookrightarrow\Omega_J$ 确定到自然同构。固定标量环时，扩大开集分类子对象会增加允许的开集，旧开集的截面环不变。F43 说明只给标量与覆盖一般不够。

只假定 (L) 的普通模型可直接由开筛族、标量预层和到开框架点集的自然标记恢复。开集上的环由沿开筛的相容截面给出，点标记的像须分离开集，清醒时可用全部点。由无点模型构造普通模型另须作 F49 的提升检验。这里给出充分的恢复数据，未主张它们最少。

关联　[F26](#f26) · [F27](#f27) · [F33](#f33) · [F42](#f42) · [F43](#f43) · [F46](#f46) · [F48](#f48) · [F49](#f49) · [F50](#f50) · [F61](#f61)

<a id="f35"></a>

### F35　补入开限制之后，能否全忠实地补入局部态射与粘合？

**已证** · 专题 · [原稿 73 局部几何的完备化](../raw/73-abstract-geometry/abstract-geometry.tex#L403) · [形式延拓](../raw/73-abstract-geometry/abstract-geometry.tex#L241) · [空覆盖](../raw/73-abstract-geometry/abstract-geometry.tex#L284) · [原稿 74 定理 6](../raw/74-internal-geometry/internal-geometry.tex#L290) · [泛性质](../raw/74-internal-geometry/internal-geometry.tex#L323) · [原稿 76 定理 7](../raw/76-partial-geometry/partial-geometry.tex#L324) · [充分性](../raw/76-partial-geometry/partial-geometry.tex#L333) · [推论 7.1](../raw/76-partial-geometry/partial-geometry.tex#L345)

形式扩充保留原全局箭头。若识别几何上相同的局部限制，并要求开覆盖上的局部态射可唯一粘合，求具有相应泛性质的扩充及其全忠实性判据。区分空覆盖、局部相等与原有拉回的保持。

**结论**　固定本质小的原范畴与需要保留的原开图族，要求扩充具有忠实实现、全部开限制和任意开覆盖上的唯一粘合。全忠实扩充存在，当且仅当原实现忠实，且用原箭头和指定开图的局部逆作有限复合再逐片粘成的每支全域几何箭头都来自原范畴。粘合须计入空覆盖，原开图无须成基。按实际几何态射识别局部表示，得到最小扩充及保开限制的延拓泛性质。保指定拉回另用 F52 检验，F53 排除了自动保持。

关联　[F29](#f29) · [F30](#f30) · [F37](#f37) · [F44](#f44) · [F51](#f51) · [F52](#f52) · [F53](#f53)

<a id="f36"></a>

### F36　在几何实现上补充哪些无穷小测试及换参能恢复原对象？

**部分** · 专题 · [原稿 73 无穷小恢复](../raw/73-abstract-geometry/abstract-geometry.tex#L405) · [喷射与长度](../raw/73-abstract-geometry/abstract-geometry.tex#L322) · [逐目标判据](../raw/73-abstract-geometry/abstract-geometry.tex#L355) · [原稿 74 定理 7](../raw/74-internal-geometry/internal-geometry.tex#L356) · [任意底环的平方零测试](../raw/74-internal-geometry/internal-geometry.tex#L426) · [原稿 76 向量丛检验](../raw/76-partial-geometry/partial-geometry.tex#L528)

在指定的平方零扩张和有限阶加厚系统上，研究实现连同各阶测试值与换参何时反映同构，何时能恢复原对象。需区分仅保留各阶集合、保留相容箭头和保留全部测试预层。A28 对有限型仿射图另有范围限制。

**进展**　F45 排除了全部零维测试连同换参的充分性。另一端若允许所有 $A[\epsilon]/(\epsilon^2)$、杀掉 $\epsilon$ 的自映射和所有底环换参，取不动点即可恢复任意原函子。两者之间哪些测试族足够仍待研究。即使给 F45 的两个层都附加几何开覆盖上局部有限自由的内部模及其张量结构，按 F55 得到的也都是有限维向量空间的张量范畴，仍无法区分它们。

关联　[A28](#a28) · [D12](#d12) · [F26](#f26) · [F33](#f33) · [F40](#f40) · [F45](#f45) · [F55](#f55) · [F57](#f57)

<a id="f37"></a>

### F37　如何由测试数据判定实现保持沿闭浸入或有限态射的拉回？

**部分** · 专题 · [原稿 73 相交问题](../raw/73-abstract-geometry/abstract-geometry.tex#L407) · [开拉回](../raw/73-abstract-geometry/abstract-geometry.tex#L196) · [闭结构的检测](../raw/73-abstract-geometry/abstract-geometry.tex#L318) · [轨道反例](../raw/73-abstract-geometry/abstract-geometry.tex#L376) · [原稿 74 推论 7.2–7.3](../raw/74-internal-geometry/internal-geometry.tex#L413) · [原稿 78 引理 1](../raw/78-base-change/base-change.tex#L107) · [定理 2](../raw/78-base-change/base-change.tex#L117) · [定理 3](../raw/78-base-change/base-change.tex#L136) · [推论 3.1](../raw/78-base-change/base-change.tex#L144)

已知开子空间在推论 5.1 的条件下可作任意拉回。对给定闭浸入或有限态射类，求测试模型上的判据，说明哪些闭结构能在实现后保持相交。D14 另问与概形曲线相交且拉回有限长的情形。

**范围**　F45 中比较态射不是同构，但所用零截面不具可表性，因而未回答指定态射类的问题。F52、F53 研究扩充后保留极限的问题。F53 中原实现已经保持相应拉回，故没有给出本题的反例。

**进展**　对全部仿射测试和通常谱模型，量化一切广义源的拉回保持已有两类充要条件。可表闭浸入逐测试看是否由单个幂等元生成（F65）。概形之间的有限态射看有限局部自由性、剩余域与幂等分解（F66、F67）。固定概形源与可表闭浸入的单次比较另见 D14。一般抽象测试模型、非概形目标上的一般有限态射仍待研究。

关联　[A09](#a09) · [A27](#a27) · [D14](#d14) · [F28](#f28) · [F33](#f33) · [F35](#f35) · [F45](#f45) · [F52](#f52) · [F53](#f53) · [F62](#f62) · [F65](#f65) · [F66](#f66) · [F67](#f67)

<a id="f38"></a>

### F38　稠密测试能否恢复有限积代数理论的运算和同态？

**已证** · 专题 · [原稿 74 定理 1](../raw/74-internal-geometry/internal-geometry.tex#L93) · [切片的基底](../raw/74-internal-geometry/internal-geometry.tex#L88) · [带参数的模](../raw/74-internal-geometry/internal-geometry.tex#L103)

原范畴有有限积且测试稠密时，测试预层函子保有限积且全忠实。任一单类 Lawvere 代数理论的自然运算、恒等式和同态均可唯一提升。传到层范畴时假定原测试预层已是层。在固定基底上可由切片投影的逆像左伴随恢复底对象，遗忘投影后两个不同构对象的环化切片可以等价。

关联　[F26](#f26) · [F39](#f39) · [F41](#f41) · [F64](#f64)

<a id="f39"></a>

### F39　内部标量环的仿射谱与坐标代数的恢复如何计算？

**已证** · 专题 · [原稿 74 定理 2](../raw/74-internal-geometry/internal-geometry.tex#L131) · [推论 2.1](../raw/74-internal-geometry/internal-geometry.tex#L137) · [定理 3](../raw/74-internal-geometry/internal-geometry.tex#L149)

对层拓扑斯中的交换幺 $R$-代数 $\mathcal A$，用积和等化子表示外部代数 $B$ 到标量环的同态。所得谱与全局函数反变伴随，张量积对应拉回，商代数对应方程的共同零子对象。在谱上取函数，得到全部 $B\to\mathcal A(T)$ 的相容族极限。典范映射对所有 $B$ 同构，等价于标量函子余稠密。

关联　[A03](#a03) · [F38](#f38) · [F40](#f40) · [F41](#f41)

<a id="f40"></a>

### F40　有限型域代数何时能由全部有限维局部测试的函数恢复？

**已证** · 专题 · [原稿 74 推论 3.1](../raw/74-internal-geometry/internal-geometry.tex#L159) · [推论 3.2](../raw/74-internal-geometry/internal-geometry.tex#L170)

对任意域 $k$ 和有限型交换 $k$-代数 $B$，取全部非零有限维交换局部 $k$-代数及其全部同态。测试谱上的自然函数环是各闭点处完备化的直积。不同中心之间无换参，同一中心处由局部幂次商计算极限。典范恢复映射为同构当且仅当 $B$ 有限维。此处检验从自然函数环的典范恢复，未断言其他恢复途径也有同样限制。

关联　[F36](#f36) · [F39](#f39) · [F45](#f45) · [K06](#k06) · [F64](#f64)

<a id="f41"></a>

### F41　哪些开子对象和标量数据足以构造局部环化的无点空间？

**已证** · 专题 · [原稿 74 定义 2](../raw/74-internal-geometry/internal-geometry.tex#L179) · [定理 4](../raw/74-internal-geometry/internal-geometry.tex#L187) · [点与茎](../raw/74-internal-geometry/internal-geometry.tex#L197)

选取子对象分类器的子对象 $\Sigma$。若所分类的开单态射满足 G1–G4，包括有限交、任意外部并、复合、单位开子对象与局部环条件，则开子对象构成框架。用开子对象到标量环的态射作截面，经有效满态射下降得到局部环层。取点空间时用逆像层，不能假定点已分离所有开集。

关联　[F26](#f26) · [F38](#f38) · [F39](#f39) · [F42](#f42) · [F46](#f46) · [F47](#f47) · [F48](#f48) · [F50](#f50) · [F54](#f54) · [F55](#f55) · [F61](#f61)

<a id="f42"></a>

### F42　何时内部的环化框架与外部几何实现相符？

**已证** · 专题 · [原稿 74 命题 4.1](../raw/74-internal-geometry/internal-geometry.tex#L232) · [开筛与层中的并](../raw/74-internal-geometry/internal-geometry.tex#L245) · [环层比较](../raw/74-internal-geometry/internal-geometry.tex#L256)

假设 F27 的开限制条件 (L) 成立，拓扑含模型的开覆盖拓扑，且每个覆盖筛实现为对应模型。全局截面预层及开集预层均为层，开集以闭筛编码，满足 G1–G4。开子层在层中的并由覆盖给出，结构层由相容截面计算，所得环化框架与外部实现一致。取点后一般只得到清醒化。

关联　[F27](#f27) · [F31](#f31) · [F34](#f34) · [F41](#f41) · [F43](#f43) · [F49](#f49)

<a id="f43"></a>

### F43　全局可逆域成基时，怎样由标量预层及覆盖恢复清醒模型？

**已证** · 专题 · [原稿 74 定理 5](../raw/74-internal-geometry/internal-geometry.tex#L266) · [反例 5.1](../raw/74-internal-geometry/internal-geometry.tex#L279)

在 (L) 下，假定各模型清醒、全局截面可逆域成基，且拓扑包含模型的开覆盖拓扑、每个覆盖筛在点上联合满射。各开筛是主开筛之并的覆盖闭包，沿筛取自然函数恢复开集上的环及限制。与 F42 不同，这里不要求截面预层本身为层。去掉成基性后，单点模型与两点模型可有相同标量预层与覆盖。

关联　[F27](#f27) · [F33](#f33) · [F34](#f34) · [F42](#f42) · [F50](#f50)

<a id="f44"></a>

### F44　忠实实现且原开图成基时，何时能全忠实地补入开限制与粘合？

**已证** · 专题 · [原稿 74 定理 6](../raw/74-internal-geometry/internal-geometry.tex#L290) · [构造与极限](../raw/74-internal-geometry/internal-geometry.tex#L299) · [命题 6.1](../raw/74-internal-geometry/internal-geometry.tex#L323) · [反例 6.2](../raw/74-internal-geometry/internal-geometry.tex#L337)

原范畴本质小，开图要求实现为开浸入且满足像落入时的唯一分解。对保持原图、带忠实实现的扩充，充要条件是原开图拓扑次典范。以带标记的开子层构造扩充，可保留原有小极限。到另一个可粘合、具有全部开限制的忠实实现中的保图函子，可在基底上延拓且唯一到唯一同构。空覆盖包含在条件中。

关联　[F29](#f29) · [F30](#f30) · [F35](#f35) · [F51](#f51) · [F52](#f52)

<a id="f45"></a>

### F45　几何实现加全部零维测试及换参，能否区分有限仿射图生成的纯净层？

**反例** · 专题 · [原稿 74 定理 7](../raw/74-internal-geometry/internal-geometry.tex#L356) · [引理 7.1](../raw/74-internal-geometry/internal-geometry.tex#L369) · [任意截面](../raw/74-internal-geometry/internal-geometry.tex#L392) · [推论 7.2](../raw/74-internal-geometry/internal-geometry.tex#L413) · [推论 7.3](../raw/74-internal-geometry/internal-geometry.tex#L422)

任意域上，以两份仿射直线和一份乘法群组成有限图，对点函子施加 $a\sim a^2$ 以及单位与零等价的关系，再作纯净层化得 $P$。层化后 $[b]=0$ 当且仅当 $D(b)$ 开闭。对任意代数 $A$，$P(A)$ 为单点恰当谱上没有严格素链。实现为 $\operatorname{Spec}k$，但 $[t]\ne 0$ 于 $P(k[t])$。零截面沿仿射直线的拉回不能由概形表示，故没有否定 F37 对可表闭浸入或有限态射的专门问题。

关联　[A23](#a23) · [A28](#a28) · [F36](#f36) · [F37](#f37) · [F40](#f40) · [F55](#f55) · [F57](#f57)

<a id="f46"></a>

### F46　怎样在层范畴内分类部分映射，并从部分函数恢复开集与标量？

**已证** · 专题 · [原稿 76 定理 1](../raw/76-partial-geometry/partial-geometry.tex#L96) · [推论 1.1](../raw/76-partial-geometry/partial-geometry.tex#L119)

沿通用开子对象在切片中取指数对象，得到部分映射的分类对象。复合取下一定义域的逆像，相容族在定义域的并上唯一粘合。目标取标量环时，加法幂等元给出开集，每个幂等元与全域零元的等化子正是它所表示的开子对象。定义域为顶的元素组成原标量环。

关联　[F34](#f34) · [F41](#f41) · [F47](#f47) · [F48](#f48) · [F61](#f61) · [F62](#f62)

<a id="f47"></a>

### F47　什么样的部分函数代数及其同态刻画局部环化的无点空间及其态射？

**已证** · 专题 · [原稿 76 定理 2](../raw/76-partial-geometry/partial-geometry.tex#L137) · [局部性检验](../raw/76-partial-geometry/partial-geometry.tex#L145) · [定理 3](../raw/76-partial-geometry/partial-geometry.tex#L150) · [相容族的上确界](../raw/76-partial-geometry/partial-geometry.tex#L168)

从加法逆幺半群的幂等元恢复开框架，从各定义域的纤维恢复截面环。再要求相容族唯一粘合、最大可逆域上的求逆运算与局部环等式。逆向的同态保加、负、乘、零、幺与部分求逆，并在幂等元上保任意并。清醒时可还原通常几何态射。一般有 $0a=d(a)$。

关联　[F41](#f41) · [F46](#f46) · [F54](#f54)

<a id="f48"></a>

### F48　无点几何实现是否保持小余极限，如何检验到固定目标的态射恢复？

**已证** · 专题 · [原稿 76 定理 4](../raw/76-partial-geometry/partial-geometry.tex#L180) · [伴随单位](../raw/76-partial-geometry/partial-geometry.tex#L197)

开集沿余极限取相容族，开子对象由沿余锥拉回的各分量作余极限，截面环取极限。实现的右伴随在测试上由从层化可表对象的实现出发的几何态射给出。到固定层的全部态射可以唯一恢复，当且仅当该层的伴随单位为同构。

关联　[F26](#f26) · [F31](#f31) · [F34](#f34) · [F41](#f41)

<a id="f49"></a>

### F49　在无点模型上取点以后，开限制与覆盖的余极限何时仍然正确？

**已证** · 专题 · [原稿 76 命题 5.1](../raw/76-partial-geometry/partial-geometry.tex#L255) · [反例 5.2](../raw/76-partial-geometry/partial-geometry.tex#L272) · [变例 5.3](../raw/76-partial-geometry/partial-geometry.tex#L285)

在定理 5 的三条条件下，假设每个测试的点能分离开集。普通余极限的比较在每一点上的纤维是相应提升范畴的连通分支集，故须且只须这些范畴非空且连通。有限偏序例中提升存在但不连通，尾集例中有点无法提升。

关联　[F27](#f27) · [F31](#f31) · [F34](#f34) · [F42](#f42)

<a id="f50"></a>

### F50　给定标量和指定子对象，怎样生成最小的开结构？

**已证** · 专题 · [原稿 76 定理 6](../raw/76-partial-geometry/partial-geometry.tex#L292) · [例 6.1](../raw/76-partial-geometry/partial-geometry.tex#L302) · [细化比较](../raw/76-partial-geometry/partial-geometry.tex#L309)

假定标量的两个可逆域等式已在子对象中成立。合格开结构构成完备格。在层化可表测试上，从顶、底、可逆域及指定子对象的测试拉回出发，对拉回、有限交、层中的并、覆盖局部判定和开复合取闭包。三点链上全局主开不能生成全部开集，先在开子空间上取可逆域可补足。

关联　[F34](#f34) · [F41](#f41) · [F43](#f43)

<a id="f51"></a>

### F51　原开图不成基时，开图拓扑次典范与全忠实扩充仍然等价吗？

**反例** · 专题 · [原稿 76 有基情形](../raw/76-partial-geometry/partial-geometry.tex#L361) · [反例 7.2](../raw/76-partial-geometry/partial-geometry.tex#L365) · [反例 7.3](../raw/76-partial-geometry/partial-geometry.tex#L367)

取全部原开图并要求保图。离散二点之间的两个常值箭头可按单点粘出新箭头，原开图拓扑却次典范。反向例子在二点对象上取两张单点图，加入三点对象到它的满射。覆盖筛拉回为空，破坏次典范性，但局部复合与粘合没有增加全域箭头。

关联　[F30](#f30) · [F35](#f35) · [F44](#f44)

<a id="f52"></a>

### F52　全忠实扩充何时能同时保持指定的一族小极限？

**已证** · 专题 · [原稿 76 命题 7.4](../raw/76-partial-geometry/partial-geometry.tex#L372) · [定理 8](../raw/76-partial-geometry/partial-geometry.tex#L408) · [推论 8.1](../raw/76-partial-geometry/partial-geometry.tex#L419)

对忠实实现，最小扩充保极限可在每个原对象上检验部分态射层的比较同构。若原实现保持指定极限，把各锥的唯一几何提升也加入闭包运算，全域上仍由原箭头给出是所求扩充存在的充要条件。一般情形改用部分指定的提升，检验闭包的全域满射性、每个入选锥的可提升性和提升唯一性。

关联　[F35](#f35) · [F37](#f37) · [F44](#f44) · [F53](#f53)

<a id="f53"></a>

### F53　原实现保持拉回且存在全忠实扩充，是否总能选取保持该拉回的全忠实扩充？

**反例** · 专题 · [原稿 76 反例 7.5](../raw/76-partial-geometry/partial-geometry.tex#L378) · [强制提升](../raw/76-partial-geometry/partial-geometry.tex#L432)

在五个有限局部环化空间上，原实现同时保持指定等化子与拉回。若扩充保留其中任一个极限，单点开闭分量上的限制就必须经等值子空间分解。与另一分量的常值映射粘合后多出原范畴没有的全域箭头，与全忠实性矛盾。

关联　[F33](#f33) · [F35](#f35) · [F37](#f37) · [F52](#f52)

<a id="f54"></a>

### F54　怎样用部分函数描述模层、导子及余切模？

**已证** · 专题 · [原稿 76 定理 9](../raw/76-partial-geometry/partial-geometry.tex#L437) · [推论 9.1](../raw/76-partial-geometry/partial-geometry.tex#L444)

在各加法幂等元对应的截面环上给出模、相容的半线性限制和唯一粘合。部分函数的作用在定义域的交上计算。固定基环后，保定义域与限制的加性映射杀掉常量并满足乘积法则，恰给出层导子。逐开取 Kähler 微分再层化得到表示对象。

关联　[F41](#f41) · [F47](#f47) · [F55](#f55) · [F61](#f61)

<a id="f55"></a>

### F55　几何开覆盖上可平凡化的有限秩内部模与实现上的向量丛是否等价？

**已证** · 专题 · [原稿 76 定理 10](../raw/76-partial-geometry/partial-geometry.tex#L469) · [全忠实性](../raw/76-partial-geometry/partial-geometry.tex#L476) · [下降](../raw/76-partial-geometry/partial-geometry.tex#L487) · [张量与换参](../raw/76-partial-geometry/partial-geometry.tex#L500)

在指定开子对象的覆盖上局部有限自由时，取截面给出张量等价。自由模之间的矩阵逐开唯一提升，过渡矩阵由切片中等价关系的有效性下降。比较保有限直和、对偶并与换参相容，特别得到按该开覆盖定义的 Picard 群同构。

关联　[F36](#f36) · [F41](#f41) · [F54](#f54) · [F56](#f56) · [F57](#f57) · [F59](#f59)

<a id="f56"></a>

### F56　允许任意满射上的平凡化时，几何实现还能恢复可逆内部模并保持张量与换参吗？

**反例** · 专题 · [原稿 76 反例 10.1](../raw/76-partial-geometry/partial-geometry.tex#L512) · [比较映射](../raw/76-partial-geometry/partial-geometry.tex#L521)

在二阶群作用的集合拓扑斯中，取特征异于二且带平凡作用的域。一维符号表示沿正则作用对象到终对象的满射变成自由模，在终对象的实现上却给出零层。其张量平方与上述拉回的实现均非零，两种比较都失效。

关联　[F55](#f55) · [F57](#f57) · [F63](#f63)

<a id="f57"></a>

### F57　切片中的全部内部模连同张量和基底作用何时能够恢复原层？

**已证** · 专题 · [原稿 76 恢复问题](../raw/76-partial-geometry/partial-geometry.tex#L530) · [几何向量丛的局限](../raw/76-partial-geometry/partial-geometry.tex#L528) · [原稿 77 定理 1](../raw/77-module-reconstruction/module-reconstruction.tex#L106) · [定理 2](../raw/77-module-reconstruction/module-reconstruction.tex#L129) · [定理 4](../raw/77-module-reconstruction/module-reconstruction.tex#L174) · [定理 5](../raw/77-module-reconstruction/module-reconstruction.tex#L199)

固定基底层范畴与内部标量环，记录切片的内部模范畴、张量积以及沿投影拉回的基底模作用。研究保这些数据的等价何时诱导原层的同构。切片拓扑斯与投影本身不作为输入。只保留几何开覆盖上局部有限自由的部分已受 F45 的反例限制。

**结论**　固定 Grothendieck 拓扑斯及满足原稿 76 公理的内部局部环 $\mathcal A$。以基底拉回 $b_P$ 为强对称幺半标记。保标记的张量等价由唯一空间同构的拉回给出，比较同构也唯一。恢复对象时，只须保留随基底模 $N$ 变化的截面函子 $S_P(N)=\operatorname{Hom}(\mathbf 1_P,b_PN)$ 及其张量配对和单位。它由自由模 $\mathcal A[P]$ 表示，配对与单位恢复余乘法和余单位，取群状元层即得 $P$。

关联　[F36](#f36) · [F38](#f38) · [F45](#f45) · [F55](#f55) · [F56](#f56) · [F58](#f58) · [F59](#f59) · [F60](#f60) · [F61](#f61) · [F62](#f62) · [F63](#f63) · [F64](#f64)

<a id="f58"></a>

### F58　哪种标量条件使自由余代数的群状元恢复每个原层？

**已证** · 专题 · [原稿 77 定理 1](../raw/77-module-reconstruction/module-reconstruction.tex#L106) · [定理 2](../raw/77-module-reconstruction/module-reconstruction.tex#L129) · [推论 2.1](../raw/77-module-reconstruction/module-reconstruction.tex#L144)

对内部交换幺环 $\mathcal A$，记 $C_P=\mathcal A[P]$，生成元满足 $\Delta[x]=[x]\otimes[x]$、$\varepsilon[x]=1$。对所有 $P$ 都有 $P\simeq\operatorname{Gr}(C_P)$ 的充要条件是 $0,1$ 诱导的 $1\amalg1\to\operatorname{Idem}(\mathcal A)$ 为同构。必要性用二点对象。充分性将群状等式局部化为自由模上的等式，系数形成有限正交幂等分解，局部唯一留下一个指标。在此条件下，空间态射也恰好对应余代数同态。

关联　[F57](#f57) · [F59](#f59) · [F60](#f60) · [F63](#f63) · [F64](#f64)

<a id="f59"></a>

### F59　如何用基底上的余模与余张量积描述切片模及其张量积？

**已证** · 专题 · [原稿 77 引理 3](../raw/77-module-reconstruction/module-reconstruction.tex#L151) · [典范等化子](../raw/77-module-reconstruction/module-reconstruction.tex#L162) · [定理 4](../raw/77-module-reconstruction/module-reconstruction.tex#L174)

任意内部交换幺环上，基底拉回的左伴随由逐测试按指标求直和再层化得到，正合且反映同构。它配上伴随单位诱导的余作用，给出切片模与 $C_P$ 的余模之间的张量等价。逆函子取典范等化子。余张量积只保留两个指标一致的张量分量，基底拉回对应 $N\mapsto C_P\otimes N$。

关联　[F55](#f55) · [F57](#f57) · [F58](#f58) · [F60](#f60) · [F62](#f62)

<a id="f60"></a>

### F60　基底相容的强张量函子如何确定抽象广义空间的态射？

**已证** · 专题 · [原稿 77 典范等化子](../raw/77-module-reconstruction/module-reconstruction.tex#L162) · [定理 5](../raw/77-module-reconstruction/module-reconstruction.tex#L199) · [对角线可补时](../raw/77-module-reconstruction/module-reconstruction.tex#L216)

在 F57 的标量假设下，考虑从 $Q$ 上的模到 $P$ 上的模的强对称幺半函子，带指定的幺半自然同构 $F b_Q\simeq b_P$，允许不可逆的相容幺半自然变换。连通分支集自然对应于 $P\to Q$ 的态射集，每个分支以相应拉回函子为终对象。限于保持典范等化子的函子后，整个范畴等价于该态射集的离散范畴。若 $Q$ 的对角线可补，该等化子分裂，保持条件自动成立。

关联　[F26](#f26) · [F57](#f57) · [F58](#f58) · [F59](#f59)

<a id="f61"></a>

### F61　怎样在内部模范畴中辨认子对象并复原几何开集的截面环？

**已证** · 专题 · [原稿 77 定理 6](../raw/77-module-reconstruction/module-reconstruction.tex#L221) · [推论 7.1](../raw/77-module-reconstruction/module-reconstruction.tex#L268) · [指定开集](../raw/77-module-reconstruction/module-reconstruction.tex#L278)

在内部局部环条件下，$U\hookrightarrow P$ 对应切片张量单位的纯子模 $I_U=\mathcal A_P[U]$。纯性要求与任意模张量后仍为单态射。逆向取单位截面落入该子模的部分。二元交对应张量积，任意并对应子模和。由指定的 $\Sigma\hookrightarrow\Omega$ 选出几何开集。截面环既可由 $I_U$ 的自同态环给出，也可由 $\operatorname{Hom}(C_U,\mathcal A)$ 的卷积给出。

关联　[F34](#f34) · [F41](#f41) · [F46](#f46) · [F54](#f54) · [F57](#f57) · [F62](#f62)

<a id="f62"></a>

### F62　如何用余张量积计算原层中的相交及关系复合？

**已证** · 专题 · [原稿 77 定理 7](../raw/77-module-reconstruction/module-reconstruction.tex#L241) · [线性等化子的局限](../raw/77-module-reconstruction/module-reconstruction.tex#L252) · [关系的复合](../raw/77-module-reconstruction/module-reconstruction.tex#L254) · [接触长度](../raw/77-module-reconstruction/module-reconstruction.tex#L261)

对任意内部交换幺环，$C_{P\times_S Q}\simeq C_P\square_{C_S} C_Q$。两支插入中间指标时保留首末两项，逐项等化后只有中间指标相同的项留下，避免普通线性等化子中的跨指标抵消。复合关系再取向两个端点投影的像。该公式在原层范畴中计算，几何实现是否保持所得拉回须另验。

关联　[D14](#d14) · [F37](#f37) · [F46](#f46) · [F57](#f57) · [F59](#f59) · [F61](#f61) · [F65](#f65)

<a id="f63"></a>

### F63　能否省略基底标记，或只检查全局标量环没有非平凡幂等元？

**反例** · 专题 · [原稿 77 例 8.1](../raw/77-module-reconstruction/module-reconstruction.tex#L289) · [例 8.2](../raw/77-module-reconstruction/module-reconstruction.tex#L293)

二阶群直积的两个坐标子群给出不同构的传递集，几何均为一点，抽象切片模张量范畴等价，基底的符号表示却在两侧限制不同。另取二阶群置换域直积的两个因子，全局标量为域，但内部有额外幂等元。正则与平凡二点集的模范畴连同基底标记都张量等价，仍不能恢复群作用。第二例在内部局部环假设之外。

关联　[F33](#f33) · [F56](#f56) · [F57](#f57) · [F58](#f58)

<a id="f64"></a>

### F64　仅在有限表示基底模上保留截面函子及其张量配对，何时还能恢复原层？

**部分** · 专题 · [原稿 77 有限表示模测试](../raw/77-module-reconstruction/module-reconstruction.tex#L300) · [原稿 79 定理 1](../raw/79-finite-probes/finite-probes.tex#L87) · [有限范畴](../raw/79-finite-probes/finite-probes.tex#L122) · [偏序判据](../raw/79-finite-probes/finite-probes.tex#L130) · [反例](../raw/79-finite-probes/finite-probes.tex#L167) · [超滤子](../raw/79-finite-probes/finite-probes.tex#L178)

有限表示按 $\operatorname{Hom}(N,-)$ 保滤过余极限定义。设这类模构成含单位且对张量封闭的满子范畴。固定 F57 的基底与标量，研究限制后的 $S_P$ 连同配对和单位何时确定 $P$。F57 的证明使用所有基底模，限制后能否唯一确定表示对象需要另证。

**进展**　常值非零交换局部环上，若各态射集有限且各余诱导函数模有限表示，则由函数代数的原子恢复任意预层，数据同构来自唯一的预层同构。有限范畴自动满足。在偏序上，仍假定有限表示模含单位且对张量封闭，能识别全部预层当且仅当每个主上集的补都是有限个主下集的并。自然数链加最大元给出失败例子。即使对象可恢复，在域上保配对与单位的自然变换也可能来自非主超滤子。

**剩余问题**　一般环化站点上的充要条件。若比较双方的自由模都有限表示，可直接在有限表示子范畴用 Yoneda 引理，再取群状元；只限制一方并不足够。

关联　[F38](#f38) · [F40](#f40) · [F57](#f57) · [F58](#f58)

<a id="f65"></a>

### F65　哪些可表闭浸入对任意广义源都使几何实现保持拉回？

**已证** · 专题 · [原稿 78 引理 1](../raw/78-base-change/base-change.tex#L107) · [定理 2](../raw/78-base-change/base-change.tex#L117)

在通常仿射测试模型中，恰须沿每个仿射测试拉回得到的闭理想为 $eA$，其中 $e^2=e$。充分性用开浸入。必要性对全部 $a\in I$ 同时施加 $\epsilon\mapsto0$ 与 $\epsilon\mapsto a\epsilon$ 的余等化关系。实现若保持拉回，则在每个包含 $I$ 的素点附近，整个理想在同一邻域上消失。无需假定 $I$ 有限生成。

关联　[A22](#a22) · [A24](#a24) · [A27](#a27) · [D14](#d14) · [F37](#f37) · [F62](#f62) · [F66](#f66)

<a id="f66"></a>

### F66　沿哪些概形间的有限态射，对所有广义源取实现都保持拉回？

**已证** · 专题 · [原稿 78 定理 3](../raw/78-base-change/base-change.tex#L136) · [推论 3.1](../raw/78-base-change/base-change.tex#L144) · [有限投射性](../raw/78-base-change/base-change.tex#L151) · [幂等分解](../raw/78-base-change/base-change.tex#L171) · [剩余域](../raw/78-base-change/base-change.tex#L197) · [邻域基](../raw/78-base-change/base-change.tex#L219) · [截面与泛性质](../raw/78-base-change/base-change.tex#L243)

在通常仿射测试模型中，逐目标仿射开写有限代数 $A\to B$。三个条件合在一起必要且充分。$B$ 为有限投射 $A$-模，每个剩余域扩张纯不可分，且每个 $B\otimes_A A_{\mathfrak p}$ 是有限个局部环的直积（允许零环）。平方零测试的无限族检测有限表示与幂等分解，泛点上的关系检测剩余域。反向以局部分量的整支逆像取邻域基，有限投射保证截面张量与极限交换。

关联　[A22](#a22) · [A23](#a23) · [F37](#f37) · [F65](#f65) · [F67](#f67)

<a id="f67"></a>

### F67　在有限自由条件下，剩余域纯不可分与局部幂等分解能否互相替代？

**反例** · 专题 · [原稿 78 例 4.1](../raw/78-base-change/base-change.tex#L264) · [例 4.2](../raw/78-base-change/base-change.tex#L270) · [例 4.3](../raw/78-base-change/base-change.tex#L281)

把多项式直线上的 $0,1$ 两点粘合后在该点局部化，取稿中二次自由代数。各剩余域不变，闭纤维的两点却不能由局部底上的幂等元分开。反向，$\mathbb R\to\mathbb C$ 已是局部环之间的有限自由扩张，剩余域条件失败。允许分支合并的 $k[x,t]/(t(t-x))$ 则通过全部检验，F66 仅要求逐底点分开该条纤维的各点。

关联　[F37](#f37) · [F66](#f66)

## G　纯净映射与闭浸入

<a id="g01"></a>

### G01　格值空间如何分解纯净态射、描述正合列？

**已证** · 专题 · [原稿 15 §1–2](../raw/15-purity/purity.tex#L67)

核弱相容即可构造商并自然同构于像；中间纤维为模格时纯净复合封闭。

关联　[G02](#g02) · [G03](#g03)

<a id="g02"></a>

### G02　原初性与完全纯净性何时能从纤维提升到自然态射？

**部分** · 专题 · [原稿 15 §2](../raw/15-purity/purity.tex#L96)

自然纯净收缩和截面给出充分条件。待刻画相容选补或无须选补的延拓条件。

关联　[G01](#g01) · [I05](#i05)

<a id="g03"></a>

### G03　子函子直接像的普遍纯净性识别什么？

**已证** · 专题 · [原稿 15 §3](../raw/15-purity/purity.tex#L123)

沿自身拉回并测试对角，得到恰好是单态射；单凭此条件无法识别闭性。

关联　[G04](#g04) · [F08](#f08)

<a id="g04"></a>

### G04　纯净映射问题 A · 理想拉回普遍纯净是否推出可表闭浸入？

**反例** · 专题 · [原稿 15 §3–6](../raw/15-purity/purity.tex#L123)

否。存在负一平方根的子函子在任意基变换后诱导理想系统同构，却非可表闭。修正刻画见 G06、G08。

关联　[G05](#g05) · [G06](#g06) · [G07](#g07)

<a id="g05"></a>

### G05　所有仿射测试上的第一条恒等式等价于什么？

**已证** · 专题 · [原稿 15 §4](../raw/15-purity/purity.tex#L146)

恰好等价于逐点交核严格相容。商环检验理想，多项式扩张自动相容。

关联　[A04](#a04) · [A11](#a11) · [G06](#g06)

<a id="g06"></a>

### G06　饱和单态射怎样用纯净性刻画闭性？

**已证** · 专题 · [原稿 15 §5](../raw/15-purity/purity.tex#L172)

在零元检测拓扑下饱和时，所有仿射测试的第一条恒等式等价于可表闭浸入。

关联　[G05](#g05) · [A07](#a07)

<a id="g07"></a>

### G07　完整普遍纯净性是否有唯一的几何分解？

**已证** · 专题 · [原稿 15 §6–7](../raw/15-purity/purity.tex#L195)

理想下降拓扑下稠密的单态射后接可表闭浸入，中间子空间是两种局部闭包及最小可表闭包。

关联　[A06](#a06) · [G04](#g04) · [H01](#h01)

<a id="g08"></a>

### G08　仿射可表单态射可以去掉饱和性吗？

**已证** · 专题 · [原稿 15 §8](../raw/15-purity/purity.tex#L234)

可以。平方零扩张测试给出模上的单射性，与环满态射的张量判据合用即得商环。

关联　[G05](#g05) · [G06](#g06)

<a id="g09"></a>

### G09　何时理想作用到子模格的映射纯净？

**已证** · 专题 · [原稿 15 §9](../raw/15-purity/purity.tex#L257)

当且仅当模有限生成且局部循环。对理想得到有限生成局部主判据。

关联　[G10](#g10) · [I05](#i05)

<a id="g10"></a>

### G10　如何分类任意底空间上的相对逐点纯净算子？

**已证** · 专题 · [原稿 15 §10](../raw/15-purity/purity.tex#L274)

用多项式特化证明必为理想乘法，由严格相容的有限生成局部主系统唯一参数化。

关联　[G09](#g09) · [G11](#g11) · [H01](#h01) · [I01](#i01)

<a id="g11"></a>

### G11　何时纯净算子的右伴随也自然？

**已证** · 专题 · [原稿 15 §11](../raw/15-purity/purity.tex#L297)

等价于核严格相容，也等价于由唯一幂等全局函数相乘给出。

关联　[G10](#g10) · [I02](#i02)

## H　纯净生成性与闭包

<a id="h01"></a>

### H01　纯净映射问题 B · 哪些广义空间具有纯净生成性？

**已证** · 专题 · [原稿 16 §1–2](../raw/16-pure-generation/generation.tex#L78)

一般判据为局部主闭子空间能分离可表闭子空间与其外的任意广义点。拟紧概形的覆盖判据见 H03；寻求别的有效判据见 H09。

关联　[G10](#g10) · [H02](#h02) · [H03](#h03) · [H09](#h09)

<a id="h02"></a>

### H02　纯净生成性如何遗传，又对应哪种闭包相等？

**已证** · 专题 · [原稿 16 §2](../raw/16-pure-generation/generation.tex#L104)

沿严格理想拉回满射的态射传给源，特别传给可表闭子空间。等价于可表闭包与纯净闭包处处相等。

关联　[G07](#g07) · [A07](#a07) · [H08](#h08)

<a id="h03"></a>

### H03　拟紧概形的纯净生成性如何检验？

**已证** · 专题 · [原稿 16 §3–4](../raw/16-pure-generation/generation.tex#L127)

当且仅当有限个局部主理想层的单位开集仿射且覆盖；该覆盖本身保证拟分离。

关联　[H04](#h04) · [H05](#h05) · [H06](#h06)

<a id="h04"></a>

### H04　如何在理想层内延拓局部方程？

**已证** · 专题 · [原稿 16 §4](../raw/16-pure-generation/generation.tex#L144)

在拟紧拟分离概形上，从局部主理想层的单位开集延拓为局部主子理想，清分母时允许零因子。

关联　[H03](#h03)

<a id="h05"></a>

### H05　纯净生成性与丰沛线丛族有何关系？

**已证** · 专题 · [原稿 16 §5](../raw/16-pure-generation/generation.tex#L168)

除子型概形满足；对拟紧整概形等价。域上的正维射影空间说明全局函数生成更强。非整情形的维数界与反例见 [H10](#h10)。

关联　[H03](#h03) · [H10](#h10)

<a id="h06"></a>

### H06　纯净生成性是 Zariski 局部性质吗？

**反例** · 专题 · [原稿 16 §5](../raw/16-pure-generation/generation.tex#L168)

该性质蕴含半分离。两张仿射平面沿去原点平面粘合给出反例。

关联　[H03](#h03)

<a id="h07"></a>

### H07　主理想与有限生成局部主理想空间是否纯净生成？

**已证** · 专题 · [原稿 16 §6](../raw/16-pure-generation/generation.tex#L189)

两者都满足。任意基环上的严格理想系统由递增系数理想列唯一描述，输入范围限于这两个空间。

关联　[B02](#b02) · [B03](#b03) · [I01](#i01)

<a id="h08"></a>

### H08　允许两个生成元后还能自然生成泛理想吗？

**反例** · 专题 · [原稿 16 §7–8](../raw/16-pure-generation/generation.tex#L213)

任意非零基环上，至多 n 个生成元（n 至少为 2）和全部理想两种空间的泛理想纯净生成部分均为零。

关联　[B08](#b08) · [H07](#h07) · [H02](#h02)

<a id="h09"></a>

### H09　非概形函子能否用局部覆盖有效检验纯净生成性？

**待研究** · 专题 · [原稿 16 §8](../raw/16-pure-generation/generation.tex#L239)

先在朴素射影轨道、商函子和关联像上测试局部主理想延拓，明确哪些覆盖可替代逐点分离。

关联　[H01](#h01) · [H03](#h03) · [C03](#c03)

<a id="h10"></a>

### H10　可约或非既约拟紧概形上的逆命题是否成立？

**反例** · 专题 · [原稿 16 §5、8](../raw/16-pure-generation/generation.tex#L168) · [原稿 63 定理 1](../raw/63-picard-lifting/picard-lifting.tex#L54) · [提升障碍](../raw/63-picard-lifting/picard-lifting.tex#L94) · [低维下界](../raw/63-picard-lifting/picard-lifting.tex#L105) · [分支交](../raw/63-picard-lifting/picard-lifting.tex#L117) · [六个仿射开集](../raw/63-picard-lifting/picard-lifting.tex#L157) · [平移判据](../raw/63-picard-lifting/picard-lifting.tex#L172) · [次数计算](../raw/63-picard-lifting/picard-lifting.tex#L222) · [分别与同时可解](../raw/63-picard-lifting/picard-lifting.tex#L249) · [不可约反例](../raw/63-picard-lifting/picard-lifting.tex#L268)

**否定结论**　在 Noether 概形中，纯净生成而无丰沛线丛族的最小维数为 2，要求不可约时为 3。两例都在复数域上固有。指定的局部主理想能否来自线丛，取决于它作为零化子所定闭子概形上的可逆模能否延拓；反例还须排除更换全部开集的可能。

**既约曲面**　在射影三角形上沿平移粘合椭圆曲线族。轮流在相邻两条边的闭并上选方程，乘以第三条边的方程后得到仿射单位开覆盖。若平移点为无限阶，所有全局线丛在闭纤维上的次数都为零，非空的截面开集必含一条完整的闭椭圆曲线。

**不可约三维概形**　在三个射影直线的乘积上作平方零加厚。两处闭纤维分别要求双次数满足 $a=b$ 与 $a=2b$。两个正解可分别用于局部主理想，任何全局线丛却要同时满足两式。这与从约化向加厚传递纯净生成性是两个问题。

关联　[H02](#h02) · [H03](#h03) · [H05](#h05)

## I　纯净参数空间与子模空间

<a id="i01"></a>

### I01　纯净映射问题 C · 局部主理想参数空间的几何是什么？

**已证** · 讨论 · [原稿 15 §10](../raw/15-purity/purity.tex#L274) · [原稿 16 §6](../raw/16-pure-generation/generation.tex#L189) · [原稿 25 定理 1](../raw/25-projective-descent/projective-descent.tex#L106) · [定理 11](../raw/25-projective-descent/projective-descent.tex#L433) · [开子层](../raw/25-projective-descent/projective-descent.tex#L454) · [命题 13](../raw/25-projective-descent/projective-descent.tex#L474)

已知乘法、参数化和理想系统分类。局部结构、可表性和除子关系分别跟踪。

**结论**　就已列的 I02–I04，参数函子等于一维轨道层，开子层恰由底空间一对嵌套开集给出。非零底环上，能由代数空间表示的最大开子层为单位理想截面。除子与截面分别用消去子与可逆模延拓检验。乘法纤维由式 (15) 计算。

关联　[G10](#g10) · [H07](#h07) · [C03](#c03) · [I02](#i02) · [I03](#i03) · [I04](#i04)

<a id="i02"></a>

### I02　如何描述幂等子空间与乘法纤维？

**已证** · 讨论 · [原稿 15 §11](../raw/15-purity/purity.tex#L297) · [原稿 25 命题 13](../raw/25-projective-descent/projective-descent.tex#L474) · [局部解与退化](../raw/25-projective-descent/projective-descent.tex#L487)

幂等生成的理想与自然右伴随已对应。描述乘法纤维在换环下的变化及退化。

**结论**　幂等子函子由幂等元方程表示。对 $K\subseteq I$ 取 $B=A/\operatorname{Ann}_A(I)$，则 $IH=K$ 等价于 $HB=(K:I)/\operatorname{Ann}_A(I)$。右侧在新的消去子商上直接扩张。乘 $I$ 在本环上可消去当且仅当消去子为零，在任意换环后都可消去当且仅当 $I=A$。取 $I=(t),K=(t^2)$ 得到退化例。

关联　[G11](#g11) · [I01](#i01) · [I04](#i04)

<a id="i03"></a>

### I03　如何判断局部主理想空间的可表性与覆盖结构？

**已证** · 讨论 · [原稿 15 §10](../raw/15-purity/purity.tex#L274) · [原稿 03 §9](../raw/03-ideal-space/ideal-space.tex#L248) · [原稿 25 定理 11](../raw/25-projective-descent/projective-descent.tex#L433) · [保留箭头后的覆盖](../raw/25-projective-descent/projective-descent.tex#L448)

区分函子表示相对算子与概形表示该函子。核对一维轨道层化和仿射图的关系。

**结论**　一维轨道层由仿射直线局部满射覆盖，非零底环上这支覆盖及层的对角都不能由代数空间表示。对任意 $n\ge1$，轨道层的最大代数空间开子层为幺模部分 $\mathbb P_R^{n-1}$。保留缩放箭头后，仿射 $n$ 维空间给出商栈的可表光滑满射，且对角仿射。

关联　[C03](#c03) · [C25](#c25) · [B08](#b08) · [I01](#i01) · [I04](#i04)

<a id="i04"></a>

### I04　局部主理想何时来自带截面的线丛或有效 Cartier 除子？

**已证** · 讨论 · [原稿 16 §5](../raw/16-pure-generation/generation.tex#L168) · [原稿 25 推论 12](../raw/25-projective-descent/projective-descent.tex#L457) · [平方零扩张](../raw/25-projective-descent/projective-descent.tex#L470)

区分像理想与可逆理想，检验任意换环中零因子的影响及所需附加数据。

**结论**　有限生成局部主理想 $I$ 在 $B=A/\operatorname{Ann}_A(I)$ 上可逆。它是某个线丛截面的像理想，当且仅当 $[I]$ 来自 $\operatorname{Pic}(A)$。平方零扩张给出不延拓例。它定义有效 Cartier 除子恰在消去子为零时，此时换环后仍是有效 Cartier 除子恰在 $\operatorname{Tor}_1^A(A/I,A^\prime)=0$ 时。

关联　[I01](#i01) · [I02](#i02) · [I03](#i03) · [I06](#i06) · [C25](#c25) · [H05](#h05)

<a id="i05"></a>

### I05　纯净映射问题 D · 如何分类两个子模空间间的逐点纯净自然变换？

**部分** · 讨论 · [原稿 15 §9–10](../raw/15-purity/purity.tex#L257)

秩一自由模之间已有完整分类；一般模的分类仍缺。先处理有限自由模，再考虑投射模与挠模。

关联　[G09](#g09) · [G10](#g10) · [I06](#i06)

<a id="i06"></a>

### I06　何时可由一个模同态或线丛扭转诱导这些变换？

**部分** · 讨论 · [原稿 15 §9–10](../raw/15-purity/purity.tex#L257) · [原稿 25 §17](../raw/25-projective-descent/projective-descent.tex#L470)

秩一时单个线性自映射只能给出主理想乘法。需给出实现条件与扭转后仍不实现的障碍。

**进展**　对秩一自由模上的纯净自映射，允许线丛扭转的实现恰由 I04 的可逆模延拓条件刻画，已有扭转仍不实现的例子。一般源、靶模的实现判据仍待研究。

关联　[I05](#i05) · [I04](#i04)

## J　参数化广义空间族

<a id="j01"></a>

### J01　怎样由广义纤维与相容换基同构重构族？

**已证** · 专题 · [原稿 17 §2](../raw/17-families/families.tex#L64)

元素范畴上的函子与切片等价。纤维的换基同构须满足单位和复合条件。一般取值可沿元素范畴投影拉回截面系统。

关联　[F08](#f08) · [J06](#j06)

<a id="j02"></a>

### J02　如何分类嵌入族并消去重复参数？

**已证** · 专题 · [原稿 17 §4](../raw/17-families/families.tex#L113)

幂对象以全部扩张环上的子函子分类嵌入族。分类态射的核对商给出实际像及其万有分解。

关联　[J01](#j01) · [D02](#d02) · [J05](#j05) · [J09](#j09) · [J10](#j10)

<a id="j03"></a>

### J03　有限局部自由源族的包含轨迹是否闭？

**已证** · 专题 · [原稿 17 §5](../raw/17-families/families.tex#L133)

目标为闭子概形时，限制其理想并取局部基下的坐标理想，所得闭子概形与任意换基相容。双向应用得到重合轨迹。

关联　[D02](#d02) · [J04](#j04)

<a id="j04"></a>

### J04　两个平坦有限表示闭子族的重合轨迹总是闭子概形吗？

**反例** · 专题 · [原稿 17 §5](../raw/17-families/families.tex#L139)

仿射直线内 tx=1 与空族重合当且仅当 t 幂零。所有幂零阶没有统一上界，任何切出该函子的理想都只能是零理想。

关联　[D02](#d02) · [J03](#j03)

<a id="j05"></a>

### J05　参数族问题 A · 有效参数何时可表？

**已证** · 专题 · [原稿 17 §4、6](../raw/17-families/families.tex#L122) · [原稿 58 引理 7](../raw/58-witness-recovery/witness-recovery.tex#L205) · [三种像](../raw/58-witness-recovery/witness-recovery.tex#L216) · [可表性](../raw/58-witness-recovery/witness-recovery.tex#L233) · [固有情形](../raw/58-witness-recovery/witness-recovery.tex#L246) · [严格包含](../raw/58-witness-recovery/witness-recovery.tex#L252) · [一般参数](../raw/58-witness-recovery/witness-recovery.tex#L264) · [仿射可表](../raw/58-witness-recovery/witness-recovery.tex#L282)

平方族的实际像不满足 fpqc 下降，fpqc 局部像与全局方程闭包均为全直线。一般平坦射影族的实际像何时可表，各像何时一致？

**结论**　取落入固定 Hilbert 概形的平坦射影嵌入族，比较全部仿射测试上的实际像、Zariski 或 fpqc 局部像与概形论像。对分离有限型参数 $q:C\to Y$ 和拟射影分类目标，取两次拉回到核对相同的函数所成的相对谱 $H$，记 $V$ 为 $C\to H$ 有局部截面的开集之并。Zariski 局部像可表当且仅当 $C$ 映入 $V$，此时由 $V$ 表示。实际像可表还须且只须文中构造的仿射测试 $J(V)\to V$ 可提升到 $C$。

若 $q$ 固有，实际像可表等价于它就是概形论像的点函子。一般情形下，比较实际或局部像与拟射影闭包 $W$，分别检验 $J(W)$ 的整体或局部提升。参数无需可表时，定理 11 用分类值的粘合和仿射图册给出充要条件；末节另列仿射可表及实际像等于 fpqc 局部像的判据。

关联　[J02](#j02) · [I03](#i03) · [C03](#c03) · [C05](#c05)

<a id="j06"></a>

### J06　参数族问题 B · 仅给定抽象纤维同构类时如何分类相容选择？

**待研究** · 讨论 · [原稿 17 §9](../raw/17-families/families.tex#L206)

固定各纤维后研究换基同构的复合条件与改变识别的作用。抽象族同构而嵌入不同的例子没有解决抽象分类。

关联　[J01](#j01) · [J02](#j02)

<a id="j07"></a>

### J07　参数族问题 C · 哪些分类空间的保关联自同构由环境诱导？

**部分** · 专题 · [原稿 17 §9](../raw/17-families/families.tex#L208) · [原稿 60 引理 3](../raw/60-pencils/pencils.tex#L122) · [三角形](../raw/60-pencils/pencils.tex#L216) · [定理 8](../raw/60-pencils/pencils.tex#L248) · [点与线](../raw/60-pencils/pencils.tex#L271) · [环境延拓](../raw/60-pencils/pencils.tex#L300) · [全局矩阵](../raw/60-pencils/pencils.tex#L309)

先比较有限维射影空间的点、直线与超平面，分别检验域值关联和所有测试环上的关联。

**进展**　固定类型的完整点线关联在单个域上给出半线性射影变换；在所有交换 $A$-代数上，自然保关联双射给出 $\mathrm{PGL}_n(A)$。局部矩阵未必有全局可逆代表。对 $1<r<n-1$ 的完整 Grassmann 函子，仅双向保持分裂邻接即可逐秩下降到点线关联；$n=2r$ 时另可在底的开闭部分复合对偶。单个域上的邻接图允许域自同构，交比也随之变换。

**尚缺**　对射影子族，已给出线性约束和局部可逆代表的粘合检验；一般广义环境中，哪些子族自身的关联足以强制环境延拓，仍待分类。

关联　[C05](#c05) · [J02](#j02) · [J08](#j08) · [K14](#k14)

<a id="j08"></a>

### J08　参数族问题 D · 能否由万有族的关联恢复内蕴交比？

**已证** · 专题 · [原稿 17 §9](../raw/17-families/families.tex#L210) · [原稿 60 反例 1](../raw/60-pencils/pencils.tex#L70) · [切向检验](../raw/60-pencils/pencils.tex#L89) · [双邻域](../raw/60-pencils/pencils.tex#L136) · [最少探针](../raw/60-pencils/pencils.tex#L161) · [标架唯一](../raw/60-pencils/pencils.tex#L185) · [完整截线](../raw/60-pencils/pencils.tex#L206) · [仿射截线](../raw/60-pencils/pencils.tex#L321) · [两图判据](../raw/60-pencils/pencils.tex#L346)

寻找能恢复射影直线结构的截线或相交条件，证明不同恢复给出相同交比。已有交比下降只处理已给定的参数量。

**一般判据**　给定在所有域值测试下都不同的两个标记。成员函子可恢复为以二者为互补线的秩二射影丛，当且仅当它是 Zariski 层、分别避开两个标记的子函子覆盖且在底上局部各为仿射直线，并且对所有域值点，$k[[z]]$ 上的成员由 $k((z))$ 上的限制决定。完整恢复经三标记规范化后唯一，故给出相同交比。相交若与整条截线逐环一一对应便给出这种恢复。若只扫过标准仿射图，定理 10 给出坐标变换可延拓的有限系数判据；双数环上两条截线可给出 $4/3$ 与 $4(1+\varepsilon)/3$。

**同秩构型**　一般交换环上，$1<r<n-1$，若 $U,V$ 的和映射有局部分裂秩 $r+1$，则在所有换环上取两次公共闭邻域，恰得 $\mathbf P((U+V)/(U\cap V))$。只用固定闭邻域取交、允许局部选取，最少需要三个探针，唯 $(n,r)=(4,2)$ 需四个。抽象的四成员与扫过点的隶属关系则不足以恢复交比，即使测遍所有代数。

关联　[J07](#j07) · [J10](#j10) · [C11](#c11)

<a id="j09"></a>

### J09　参数族问题 E · 多少阶无穷小测试足以判定常值？

**已证** · 专题 · [原稿 17 §7](../raw/17-families/families.tex#L178) · [原稿 57 定理 1](../raw/57-family-jets/family-jets.tex#L82) · [射影界](../raw/57-family-jets/family-jets.tex#L102) · [定理 6](../raw/57-family-jets/family-jets.tex#L163) · [定理 7](../raw/57-family-jets/family-jets.tex#L184) · [推论 8](../raw/57-family-jets/family-jets.tex#L223) · [一般判据](../raw/57-family-jets/family-jets.tex#L238) · [定理 10](../raw/57-family-jets/family-jets.tex#L241) · [次数界与反例](../raw/57-family-jets/family-jets.tex#L256)

按原稿 17 比较嵌入成员。每个无穷小参数与其中心的常值提升比较，阶数 $N$ 表示测试环的极大理想满足 $\mathfrak n^{N+1}=0$。取代数闭底域和同剩余域的测试。分支不连通时另比各连通分支的常值。

**概形分类映射**　正规整有限型参数到分离有限型概形的非常值态射，特征零时首阶为一，特征 $p>0$ 时为可提出的最大相对 Frobenius 幂 $p^e$。整射影源上该幂整除拉回超平面类与丰沛类的相应交数；非正规奇点可提前变化。

**方程定义的闭族**　连通仿射参数 $X=\mathrm{Spec}(R)$，$R=k[t_1,\ldots,t_r]/I$。族方程的参数次数至多 $d$，正维参数分量的最大次数为 $\delta$（无则取零）。若参数既约，单阶 $d\delta$ 喷射足够；一般局部 Artin 测试到 $\max\{d\delta,\nu(R)-1\}$ 阶足够，其中 $\nu$ 取 [A01](#a01) 的最小指数。若 $I$ 由次数至多 $D\ge1$ 的方程生成，单参数喷射从零逐阶测至 $D^r-1$ 已恢复整闭包，界最优。逐阶喷射能判定所有闭族常值当且仅当 $I$ 整闭；此时测至 $\max\{d\delta,D^r-1\}$ 即可。

**任意嵌入族**　有基点时，指定测试对所有环境足够当且仅当将各测试与中心在全部换环后逐点等同所得的商为一点。对非空有限型概形参数，局部 Artin 测至 $N$ 阶统一足够当且仅当参数本身是极大理想的 $N+1$ 次幂为零的局部 Artin 概形；逐阶喷射还要求余切维数至多一。

关联　[A01](#a01) · [D04](#d04) · [J02](#j02) · [C07](#c07)

<a id="j10"></a>

### J10　射影参数交比何时下降为嵌入成员交比？

**已证** · 专题 · [原稿 17 §8](../raw/17-families/families.tex#L189)

两两横截保证行列式交比可换环。下降至允许构型的实际像等价于在每个测试环上对同一成员四元组的所有提升取值相同。

关联　[J02](#j02) · [J08](#j08) · [C11](#c11)

<a id="j11"></a>

### J11　二阶空间何时整体可表？

**已证** · 专题 · [原稿 31 命题 1](../raw/31-tensor-lift/tensor-lift.tex#L55)

允许零环。两条零环限制均可表，且到它们外积的典范比较逐点为双射，当且仅当整体可表。若再要求所有单变量切片可表，则只能得到终对象。

关联　[A08](#a08) · [B13](#b13) · [J12](#j12)

<a id="j12"></a>

### J12　如何刻画张量升阶的本质像？

**已证** · 专题 · [原稿 31 定理 4](../raw/31-tensor-lift/tensor-lift.tex#L89)

张量因子可在两个变量间自然转移是充要条件，原空间由单位限制恢复。也可检验[定理 5](../raw/31-tensor-lift/tensor-lift.tex#L123) 的单变量合并映射。[定理 10](../raw/31-tensor-lift/tensor-lift.tex#L183) 推广到有限多个变量。

关联　[J11](#j11) · [J13](#j13) · [J14](#j14) · [J16](#j16) · [K01](#k01)

<a id="j13"></a>

### J13　对称性、单位限制、零环吸收性和典范单射能否保证张量降阶？

**反例** · 专题 · [原稿 31 反例 6](../raw/31-tensor-lift/tensor-lift.tex#L133)

有限域上的纯张量子空间满足上述条件，包括到对角升阶的典范映射逐点单射。两个测试代数都取二元域的二重直积时只有 10 个纯张量，而由单位限制预测有 16 个点。

关联　[J12](#j12) · [J14](#j14)

<a id="j14"></a>

### J14　哪些升阶空间之间的态射来自普通态射？

**已证** · 专题 · [原稿 31 命题 7 与定理 8](../raw/31-tensor-lift/tensor-lift.tex#L147)

伴随映射须在乘法诱导的映射的每条纤维上为常值，等价于保持典范平衡。降阶唯一。[平衡恢复定理](../raw/31-tensor-lift/tensor-lift.tex#L159) 给出范畴等价。忘掉平衡后，对任意非零基环，张量升阶忠实但不全。

关联　[J12](#j12) · [J15](#j15) · [J16](#j16) · [B13](#b13)

<a id="j15"></a>

### J15　如何分类固定二阶空间上的平衡结构？

**已证** · 专题 · [原稿 31 推论 9](../raw/31-tensor-lift/tensor-lift.tex#L171)

平衡结构与归一化恢复同构一一对应。非空时它们构成单位限制为恒等的自同构群的主齐性集。素域上利用单侧 Frobenius 构造不同选择；两结构之间保持归一化的平衡同构唯一。

关联　[J12](#j12) · [J14](#j14)

<a id="j16"></a>

### J16　仅凭张量升阶的对角能否恢复普通空间的同构类？

**反例** · 专题 · [原稿 31 提问](../raw/31-tensor-lift/tensor-lift.tex#L190) · [原稿 47 定理 2](../raw/47-tensor-diagonal/tensor-diagonal.tex#L70) · [带标记的恢复](../raw/47-tensor-diagonal/tensor-diagonal.tex#L219)

任意非零交换底环上都有一列两两不同构的 Zariski 层，对每个固定的 $n\ge 2$，其 $n$ 阶张量对角均自然同构。这里不要求各阶同构彼此相容。[引理 2](../raw/47-tensor-diagonal/tensor-diagonal.tex#L102) 处理任意换环，[引理 3](../raw/47-tensor-diagonal/tensor-diagonal.tex#L136) 构造测试域，[式 (9) 的固定点](../raw/47-tensor-diagonal/tensor-diagonal.tex#L184) 区分原空间。保留乘法诱导的纤维等价关系后可通过商恢复。零底环上对角函子自然同构于恒等函子。

关联　[J12](#j12) · [J14](#j14) · [J15](#j15) · [J17](#j17) · [J18](#j18) · [J19](#j19) · [J20](#j20)

<a id="j17"></a>

### J17　张量对角能否恢复仿射可表空间？

**反例** · 专题 · [原稿 48 定理 3](../raw/48-affine-diagonal/affine-diagonal.tex#L209) · [定理 2 的分解](../raw/48-affine-diagonal/affine-diagonal.tex#L147) · [原稿 47 命题 6](../raw/47-tensor-diagonal/tensor-diagonal.tex#L264)

一般不能。对每个有限域 $k=\mathbb F_q$，有一列两两不同构的 $k$-代数，对每个固定 $n\ge 2$，其仿射点函子的 $n$ 阶张量对角自然同构。这些代数都是有限 étale 代数的滤过余极限。[式 (11)](../raw/48-affine-diagonal/affine-diagonal.tex#L228) 以到四次扩域的满同态数 $8j$ 区分原代数。由[定理 4](../raw/48-affine-diagonal/affine-diagonal.tex#L237)，有有限剩余域的底环均有仿射反例。有限 étale 情形见 J21，加入有限表示或改变底域见 J22、J23。

关联　[J11](#j11) · [J16](#j16) · [J20](#j20) · [J21](#j21) · [J22](#j22) · [J23](#j23) · [J24](#j24) · [A08](#a08)

<a id="j18"></a>

### J18　保持滤过余极限能否保证张量对角恢复？

**反例** · 专题 · [原稿 47 命题 5](../raw/47-tensor-diagonal/tensor-diagonal.tex#L243) · [滤过余极限的检验](../raw/47-tensor-diagonal/tensor-diagonal.tex#L251)

一般不能。有有限剩余域的底环上，在到该剩余域的四次扩域的同态集上取逐点收敛拓扑，改用连续等变映射。所得 Zariski 层保持小滤过余极限，对每个固定的 $n\ge 2$，其 $n$ 阶对角仍自然同构，原空间仍两两不同构。该构造用到了测试域有限。

关联　[J16](#j16) · [J20](#j20) · [J22](#j22) · [A14](#a14)

<a id="j19"></a>

### J19　要求对角同构保持张量因子置换能否恢复原空间？

**待研究** · 专题 · [原稿 47 第 9 节末](../raw/47-tensor-diagonal/tensor-diagonal.tex#L283)

固定 $n\ge 2$，要求自然同构还与对称群作用交换。在四阶循环群的二阶对角例子中，若式 (5) 的配对同构与换位交换，取配对双射及其逆的第一分量将得到两个自由轨道数不同的 $G$-集合之间的等变双射，矛盾。这只排除了这类配对同构，尚未判定一般情形。

关联　[J13](#j13) · [J16](#j16)

<a id="j20"></a>

### J20　étale、fppf 或 fpqc 层能否由张量对角恢复？

**反例** · 专题 · [原稿 48 第 8 节](../raw/48-affine-diagonal/affine-diagonal.tex#L249) · [仿射反例](../raw/48-affine-diagonal/affine-diagonal.tex#L209) · [原稿 47 第 6 节](../raw/47-tensor-diagonal/tensor-diagonal.tex#L209)

对三种拓扑，若只给原层的张量对角作为集合值函子的同构，恢复一般均失败。原稿 47 的例子不满足 étale 分离性。原稿 48 给出的仿射可表反例本身满足 fpqc 下降，因而也满足 fppf 和 étale 下降。

关联　[J16](#j16) · [J17](#j17) · [J18](#j18) · [A06](#a06)

<a id="j21"></a>

### J21　任意交换底环上的有限 étale 代数能否由张量对角恢复？

**已证** · 专题 · [原稿 48 定理 1](../raw/48-affine-diagonal/affine-diagonal.tex#L70) · [开闭分划与拼合](../raw/48-affine-diagonal/affine-diagonal.tex#L109) · [原稿 47 域上情形](../raw/47-tensor-diagonal/tensor-diagonal.tex#L264)

任一固定 $n\ge 2$ 均可恢复。连通情形把两个有限 étale 概形放到同一有限群作用下，由正则作用和右平移得到共轭作用下的函数集，再逐个子群恢复不动点数与轨道重数。一般底环先取连通的商，借有限表示把互逆同构降到开闭邻域，再在不交分划上拼合。

关联　[J17](#j17) · [J22](#j22) · [J23](#j23)

<a id="j22"></a>

### J22　有限表示的仿射可表空间能否由张量对角恢复？

**部分** · 专题 · [原稿 48 定理 1](../raw/48-affine-diagonal/affine-diagonal.tex#L70) · [原稿 48 命题 5](../raw/48-affine-diagonal/affine-diagonal.tex#L254) · [原稿 50 引理 1](../raw/50-finite-presentation/finite-presentation.tex#L72) · [定理 1](../raw/50-finite-presentation/finite-presentation.tex#L98) · [定理 2](../raw/50-finite-presentation/finite-presentation.tex#L151) · [定理 3](../raw/50-finite-presentation/finite-presentation.tex#L174) · [定理 4](../raw/50-finite-presentation/finite-presentation.tex#L216) · [原稿 52 定理 1](../raw/52-artin-diagonal/artin-diagonal.tex#L68) · [推论 11](../raw/52-artin-diagonal/artin-diagonal.tex#L364) · [定理 12](../raw/52-artin-diagonal/artin-diagonal.tex#L385) · [定理 13](../raw/52-artin-diagonal/artin-diagonal.tex#L416) · [原稿 53 引理 2](../raw/53-finite-residue/finite-residue.tex#L79) · [推论 10](../raw/53-finite-residue/finite-residue.tex#L344) · [定理 11](../raw/53-finite-residue/finite-residue.tex#L348) · [定理 12](../raw/53-finite-residue/finite-residue.tex#L388) · [原稿 54 定理 1](../raw/54-global-diagonal/global-diagonal.tex#L70) · [定理 7](../raw/54-global-diagonal/global-diagonal.tex#L295) · [原稿 54 定理 9](../raw/54-global-diagonal/global-diagonal.tex#L343) · [原稿 55 定理 1](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L71) · [定理 5](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L136) · [稠密性论证](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L200)

有限 étale 或底环值点分离元素时可恢复。若有截面，张量对角决定 $n!$ 重直积。若底环为 Jacobson 环且所有极大理想的剩余域代数闭，有限型代数无需截面即可恢复，见 J43。任意域上有限维代数可恢复，完美域上光滑几何整仿射曲线可恢复。任意底环上，有限表示性本身由张量对角决定。绝对平坦底环上有限纤维的情形见 J32。任意 Artin 环、优秀 Hensel 局部环上只需一边模有限即可恢复。一般 Noether 环上有限代数的完备局部恢复与整体问题见 J37、J38。特别地，有限型 $\mathbb Z$-代数或完美域上的有限型代数作底环时，一边模有限即可整体恢复。在这两类有限型底环上，J45 只要求一边有限型，且其关联素理想收缩得到的闭点上整个纤维有限。其余纤维可以正维，特别涵盖无整数挠元的有限型 $\mathbb Z$-代数。J17 的反例不满足有限生成，J18 的反例未给出仿射表示。一般底环上的有限表示问题仍未解决。

关联　[A09](#a09) · [J17](#j17) · [J18](#j18) · [J21](#j21) · [J23](#j23) · [J25](#j25) · [J26](#j26) · [J27](#j27) · [J29](#j29) · [J32](#j32) · [J33](#j33) · [J34](#j34) · [J35](#j35) · [J36](#j36) · [J37](#j37) · [J38](#j38) · [J41](#j41) · [J43](#j43) · [J44](#j44) · [J45](#j45)

<a id="j23"></a>

### J23　代数闭域上的任意仿射可表空间能否由张量对角恢复？

**部分** · 专题 · [原稿 48 末节](../raw/48-affine-diagonal/affine-diagonal.tex#L278) · [原稿 50 定理 1](../raw/50-finite-presentation/finite-presentation.tex#L98) · [混合切方向](../raw/50-finite-presentation/finite-presentation.tex#L126) · [引理 2](../raw/50-finite-presentation/finite-presentation.tex#L136) · [原稿 54 定理 9](../raw/54-global-diagonal/global-diagonal.tex#L343)

对任意特征的代数闭域，有限型情形已证，包括含幂零元的坐标代数。用分别自然的多变量双射控制切映射，限制到对角后再由闭点与切空间判据得同构。有限 étale 代数的滤过余极限也能恢复。任意代数情形仍待研究。

关联　[A14](#a14) · [J17](#j17) · [J21](#j21) · [J22](#j22) · [J24](#j24) · [J25](#j25) · [J43](#j43)

<a id="j24"></a>

### J24　哪些交换幺环上的全部仿射可表空间都能由张量对角恢复？

**部分** · 专题 · [原稿 48 定理 4](../raw/48-affine-diagonal/affine-diagonal.tex#L237) · [有限剩余域推论](../raw/48-affine-diagonal/affine-diagonal.tex#L247) · [分类问题](../raw/48-affine-diagonal/affine-diagonal.tex#L280)

固定 $n\ge 2$。若底环具有普遍恢复性，所有商环也具有该性质。因此有有限剩余域的环都不满足要求，包括任意非零有限生成 $\mathbb Z$-代数。尚未得到完整的底环分类。

关联　[J17](#j17) · [J23](#j23)

<a id="j25"></a>

### J25　任意域上的有限维交换代数能否由张量对角恢复？

**已证** · 专题 · [原稿 50 定理 3](../raw/50-finite-presentation/finite-presentation.tex#L174) · [原稿 51 定理 1](../raw/51-fields-curves/fields-curves.tex#L71) · [原稿 52 定理 1](../raw/52-artin-diagonal/artin-diagonal.tex#L68) · [命题 3](../raw/52-artin-diagonal/artin-diagonal.tex#L128) · [命题 6](../raw/52-artin-diagonal/artin-diagonal.tex#L218) · [引理 8](../raw/52-artin-diagonal/artin-diagonal.tex#L263) · [恢复重数](../raw/52-artin-diagonal/artin-diagonal.tex#L344) · [原稿 53 引理 2](../raw/53-finite-residue/finite-residue.tex#L79)

任意域上，固定 $n\ge 2$，只需一边的坐标代数有限维（另一边由原稿 53 引理 2 自动有限表示），则张量对角自然同构推出原代数同构。允许不可分剩余域、非平凡幂零加厚及有限多个局部因子。保留乘法所在的整个局部分量，通过可提升点恢复带局部参数的环标记，再调整截面，按最小收缩对象的偏序恢复每种局部因子的重数。

关联　[J21](#j21) · [J22](#j22) · [J23](#j23) · [J26](#j26) · [J28](#j28) · [J30](#j30) · [J32](#j32) · [J33](#j33) · [J34](#j34) · [J35](#j35) · [J37](#j37)

<a id="j26"></a>

### J26　有限域上的正维有限型仿射空间能否由张量对角恢复？

**部分** · 专题 · [原稿 50 定理 3](../raw/50-finite-presentation/finite-presentation.tex#L174) · [相容有限商](../raw/50-finite-presentation/finite-presentation.tex#L201) · [有限测试的局限](../raw/50-finite-presentation/finite-presentation.tex#L211) · [原稿 51 定理 2](../raw/51-fields-curves/fields-curves.tex#L73) · [例 1](../raw/51-fields-curves/fields-curves.tex#L258)

已恢复有限商完备化。光滑几何整仿射曲线可完全恢复。原稿 50 的两条开曲线在全部有限代数上有自然同构的点函子，但以第一条曲线的坐标环测试张量对角时，两边分别有无穷多个点和 4 个点。一般奇异、非几何整及更高维情形仍待研究。

关联　[A01](#a01) · [J17](#j17) · [J22](#j22) · [J25](#j25) · [J29](#j29)

<a id="j27"></a>

### J27　混合方向给出的微分模比较映射何时可逆，是否等于诱导同态的微分？

**部分** · 专题 · [原稿 50 定理 4](../raw/50-finite-presentation/finite-presentation.tex#L216) · [有限维分解](../raw/50-finite-presentation/finite-presentation.tex#L257) · [对偶检测](../raw/50-finite-presentation/finite-presentation.tex#L268) · [原稿 51 命题 5](../raw/51-fields-curves/fields-curves.tex#L263) · [原稿 54 引理 2](../raw/54-global-diagonal/global-diagonal.tex#L102) · [例 8](../raw/54-global-diagonal/global-diagonal.tex#L317)

一般底环上得到满射，张量任意底环剩余域后是同构。目标微分模有限投射时也可逆。比较映射可以不同于通常微分，见 J31。一般底环上核是否消失仍待研究。J39 比较有理点处的通常微分，J42 说明小剩余域处这一微分可以为零。它们不将混合比较等同于通常微分。

关联　[J16](#j16) · [J22](#j22) · [J25](#j25) · [J30](#j30) · [J31](#j31) · [J39](#j39) · [J42](#j42)

<a id="j28"></a>

### J28　剩余域均可分的有限维代数能否由张量对角恢复？

**已证** · 专题 · [原稿 51 定理 1](../raw/51-fields-curves/fields-curves.tex#L71) · [乘法分量](../raw/51-fields-curves/fields-curves.tex#L116) · [完备局部环](../raw/51-fields-curves/fields-curves.tex#L132) · [重数](../raw/51-fields-curves/fields-curves.tex#L168) · [维数比较](../raw/51-fields-curves/fields-curves.tex#L173)

任意域上，若一边为有限维代数且所有剩余域可分，另一边只要求有限型。无限域上先恢复各有限可分扩域点的局部代数标记，再按剩余域次数扣除已配对的因子。有限域情形用原稿 50 定理 3。允许非约化代数。

关联　[J21](#j21) · [J22](#j22) · [J25](#j25) · [J30](#j30)

<a id="j29"></a>

### J29　完美域上的光滑几何整仿射曲线能否由张量对角恢复？

**已证** · 专题 · [原稿 51 定理 2](../raw/51-fields-curves/fields-curves.tex#L73) · [几何性质](../raw/51-fields-curves/fields-curves.tex#L183) · [引理 4](../raw/51-fields-curves/fields-curves.tex#L194) · [式 (8)](../raw/51-fields-curves/fields-curves.tex#L221) · [亏格零的例外](../raw/51-fields-curves/fields-curves.tex#L238)

另一边只要求有限型仿射可表。先由有限 Galois 扩域上的直积同构传递光滑性、几何整性及维数。对补全亏格 $g$ 与几何边界点数 $r$ 满足 $2g-2+r>0$ 的曲线，证明乘积上的态射只依赖一个坐标。其余情形用点数、点的稠密性和二次扩域范数处理。

关联　[J22](#j22) · [J26](#j26) · [J28](#j28)

<a id="j30"></a>

### J30　单个有限扩域允许不可分时能否由张量对角恢复？

**已证** · 专题 · [原稿 51 定理 6](../raw/51-fields-curves/fields-curves.tex#L280) · [分离域因子](../raw/51-fields-curves/fields-curves.tex#L282) · [测试域的张量幂](../raw/51-fields-curves/fields-curves.tex#L306) · [多项式族计数](../raw/51-fields-curves/fields-curves.tex#L315)

另一边为有限型代数即可。先由互为截面的同态和微分模维数比较分离该域因子，再选含足够多纯不可分根的有限扩域，以多项式族两端所生成的等价类数排除其余因子。

关联　[J25](#j25) · [J27](#j27) · [J28](#j28)

<a id="j31"></a>

### J31　混合方向比较映射是否总是通常的微分？

**反例** · 专题 · [原稿 51 命题 5](../raw/51-fields-curves/fields-curves.tex#L263) · [原稿 50 的比较映射](../raw/50-finite-presentation/finite-presentation.tex#L216)

在有理数域的仿射直线上，以第一因子和乘法的复合为投影，在其核上乘以 2。压缩后的坐标同态为恒等，混合比较却把 $dt$ 送到 $2dt$。这不否定比较映射的可逆性。

关联　[J22](#j22) · [J27](#j27)

<a id="j32"></a>

### J32　绝对平坦底环上，有限表示且各纤维有限维时能否恢复？

**已证** · 专题 · [原稿 52 推论 11](../raw/52-artin-diagonal/artin-diagonal.tex#L364) · [局部化与拼合](../raw/52-artin-diagonal/artin-diagonal.tex#L374)

两边都有限表示，一边在每个素点的纤维有限维即可。剩余域限制和 J25 给出纤维同构。绝对平坦性使局部环都是域，同构与逆同时下降到开闭邻域，再作有限不交分划。

关联　[J21](#j21) · [J22](#j22) · [J25](#j25)

<a id="j33"></a>

### J33　剩余域都无限的交换 Artin 底环上，有限代数能否恢复？

**已证** · 专题 · [原稿 52 定理 12](../raw/52-artin-diagonal/artin-diagonal.tex#L385) · [有限 étale 提升与矩阵调整](../raw/52-artin-diagonal/artin-diagonal.tex#L399) · [原稿 53 推论 10](../raw/53-finite-residue/finite-residue.tex#L344)

一边模有限时可恢复，允许混合特征。结合 J35 和原稿 53 引理 2，任意交换 Artin 环上均成立，另一边可为任意交换幺代数。切映射在闭纤维上比较，局部环标记则保留完整参数环。可分子域及其自同构以有限 étale 代数和同态提升，不要求底环含有剩余域的副本。

关联　[J22](#j22) · [J25](#j25) · [J34](#j34) · [J35](#j35) · [J36](#j36)

<a id="j34"></a>

### J34　剩余域无限的优秀 Hensel 局部环上，有限代数能否恢复？

**已证** · 专题 · [原稿 52 定理 13](../raw/52-artin-diagonal/artin-diagonal.tex#L416) · [有限方程组](../raw/52-artin-diagonal/artin-diagonal.tex#L431) · [强逼近](../raw/52-artin-diagonal/artin-diagonal.tex#L441) · [Rond 定理 3.16 与注 3.17](https://www.journalofsing.org/volume17/rond.pdf#page=39) · [原稿 53 定理 11](../raw/53-finite-residue/finite-residue.tex#L348)

原稿 52 处理一边模有限、另一边有限型的情形。J36 已去掉剩余域限制及另一边的有限型假设。先分离拟有限代数的有限部分，用 J33 得到各阶商上的同构。把有限模的代数同构写成有限组多项式方程，强 Artin 逼近给出实际同构。最后用逐纤维维数排除闭纤维外的额外分量。

关联　[J22](#j22) · [J25](#j25) · [J33](#j33) · [J35](#j35) · [J36](#j36)

<a id="j35"></a>

### J35　剩余域有限的非域 Artin 局部环上，有限代数能否恢复？

**已证** · 专题 · [原稿 53 定理 1](../raw/53-finite-residue/finite-residue.tex#L64) · [引理 3–5](../raw/53-finite-residue/finite-residue.tex#L147) · [乘法分量上的投影](../raw/53-finite-residue/finite-residue.tex#L184) · [命题 6](../raw/53-finite-residue/finite-residue.tex#L205) · [式 (9)](../raw/53-finite-residue/finite-residue.tex#L228) · [命题 8](../raw/53-finite-residue/finite-residue.tex#L292) · [局部因子配对](../raw/53-finite-residue/finite-residue.tex#L335) · [推论 10](../raw/53-finite-residue/finite-residue.tex#L344)

任一固定 $n\ge 2$ 均可恢复。只需一边模有限，另一边可为任意交换幺代数。在各变量的多项式环上提取共同的可逆一次项。选足够大的有限测试域，在输入和输出两端取乘法分量，消去所有非零指标的 Frobenius 项。由有限 étale 下降回到参数环，再按可提升点恢复带参数的局部环及因子重数。与 J33 合并即得所有交换 Artin 环的结论。

关联　[J21](#j21) · [J22](#j22) · [J25](#j25) · [J33](#j33) · [J34](#j34) · [J36](#j36) · [J37](#j37)

<a id="j36"></a>

### J36　任意优秀 Hensel 局部环上，只假设一边模有限能否恢复？

**已证** · 专题 · [原稿 53 定理 11](../raw/53-finite-residue/finite-residue.tex#L348) · [共同的逼近步骤](../raw/53-finite-residue/finite-residue.tex#L354) · [各阶同构与逼近](../raw/53-finite-residue/finite-residue.tex#L371) · [Rond 定理 3.16 与注 3.17](https://www.journalofsing.org/volume17/rond.pdf#page=39)

可以，完备 Noether 局部环也适用。由引理 2 先传递有限表示性，在各阶 Artin 商上恢复后对有限部分的同构方程使用强逼近。完备且剩余域有限时也可直接选取相容的同构列。逐纤维比较维数排除闭纤维外的额外分量。

关联　[J22](#j22) · [J33](#j33) · [J34](#j34) · [J35](#j35) · [J37](#j37) · [J38](#j38)

<a id="j37"></a>

### J37　Noether 环上一边模有限时，能否恢复模有限性与各点的完备局部代数？

**已证** · 专题 · [原稿 53 定理 12](../raw/53-finite-residue/finite-residue.tex#L388) · [式 (14) 的适用条件](../raw/53-finite-residue/finite-residue.tex#L354) · [局部完备化忠实平坦](https://stacks.math.columbia.edu/tag/00MC) · [原稿 54 局部与整体的区别](../raw/54-global-diagonal/global-diagonal.tex#L359)

若 $B$ 模有限且两张量对角自然同构，则 $C$ 模有限，并且对每个素理想 $\mathfrak p$，两代数在 $\widehat{R_{\mathfrak p}}$ 上的标量扩张同构。只沿局部化和商限制张量对角。对完备局部环上的纤维，用相应收缩点处已得到的代数同构作域扩张。仅凭局部完备化同构不能拼合，具体例子见原稿 54 第 14 节。

关联　[J22](#j22) · [J25](#j25) · [J35](#j35) · [J36](#j36) · [J38](#j38) · [J41](#j41)

<a id="j38"></a>

### J38　一般 Noether 环上的有限代数能否由张量对角整体恢复？

**部分** · 专题 · [原稿 53 定理 12](../raw/53-finite-residue/finite-residue.tex#L388) · [原稿 54 定理 1](../raw/54-global-diagonal/global-diagonal.tex#L70) · [纤维上的幂零性](../raw/54-global-diagonal/global-diagonal.tex#L165) · [稳定的商](../raw/54-global-diagonal/global-diagonal.tex#L182) · [定理 6](../raw/54-global-diagonal/global-diagonal.tex#L257) · [有理点稠密性](../raw/54-global-diagonal/global-diagonal.tex#L280) · [适用边界](../raw/54-global-diagonal/global-diagonal.tex#L359) · [原稿 55 定理 2](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L77) · [命题 7](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L231) · [定理 8](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L244)

底环是有限型 $\mathbb Z$-代数或完美域上的有限型代数时，只须一边模有限即可整体恢复，不要求截面或平坦性。一般 Noether 底环上，非闭纤维的点均在相应剩余域上有理时也成立。由给定的自然同构和逆得到两个全局同态，使复合与恒等的差在有限个闭点外逐纤维幂零。取稳定商后，用一个 Artin 商上的保图同构拼合。另有 J41 的独立判据。若所有极大理想的剩余域无限，$X=\operatorname{Spec}B$ 非空连通且各闭点在像点上的剩余域扩张可分，则由 J46 和连通性得到整体恢复。若底环半局部，且 $X$ 在每条闭纤维上至多有一个闭点，则由 J47 恢复，允许有限或不可分剩余域。一般情形尚未解决，局部同构本身不足以拼合。

关联　[J22](#j22) · [J36](#j36) · [J37](#j37) · [J39](#j39) · [J40](#j40) · [J41](#j41) · [J42](#j42) · [J44](#j44) · [J46](#j46) · [J47](#j47)

<a id="j39"></a>

### J39　由第一因子和乘法得到的映射在足够大的有理剩余域点上有可逆微分吗？

**已证** · 专题 · [原稿 54 引理 2](../raw/54-global-diagonal/global-diagonal.tex#L102) · [统一次数界](../raw/54-global-diagonal/global-diagonal.tex#L111) · [分开各位无穷小方向](../raw/54-global-diagonal/global-diagonal.tex#L137) · [原稿 55 引理 6](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L212)

对任意交换底环和两个有限型代数，有统一的 $N$。若 $k=\kappa(s)$ 满足 $|k|>N$，在任意 $k$-值点处，各个张量位置给出的通常微分相同，且与逆自然变换对应的微分互逆。通用导子给出多项式次数界，再用乘积为零的多个无穷小元分离不同位置。没有假设原自然变换与乘法相容。无限剩余域上的有限可分扩张点见 J46，结论是单射。

关联　[J27](#j27) · [J38](#j38) · [J42](#j42) · [J43](#j43) · [J46](#j46)

<a id="j40"></a>

### J40　Artin 环上的恢复同构能否保留由张量对角指定的分裂商映射？

**已证** · 专题 · [原稿 54 命题 5](../raw/54-global-diagonal/global-diagonal.tex#L203) · [保留正向的图](../raw/54-global-diagonal/global-diagonal.tex#L214) · [消去参数](../raw/54-global-diagonal/global-diagonal.tex#L234) · [纤维积拼合](../raw/54-global-diagonal/global-diagonal.tex#L256)

设两个有限代数到公共代数 $D$ 的满射 $a,a'$ 均分裂，且 $a'=\mu_D\Theta_D(s_{1,D}a)$。则存在同构 $\lambda$ 使 $a\lambda=a'$。先取保图的局部分量同构，反向重选提升只用于比较长度。消去参数时，每个候选态射在指定图上的作用都不变。

关联　[J33](#j33) · [J35](#j35) · [J38](#j38)

<a id="j41"></a>

### J41　一般 Noether 环上，有限代数有截面且自同态集有限时能否整体恢复？

**已证** · 专题 · [原稿 54 定理 7](../raw/54-global-diagonal/global-diagonal.tex#L295) · [原稿 50 引理 1](../raw/50-finite-presentation/finite-presentation.tex#L72)

可以。截面给出 $n!$ 重直积同构。在所有实际出现的像子代数上计数，按包含逐层相减得到满射，再用 J37 排除核。幂零根为有限集合时自同态集自动有限，特别包括有截面的约化有限代数。

关联　[J22](#j22) · [J37](#j37) · [J38](#j38)

<a id="j42"></a>

### J42　第一因子与乘法给出的映射在所有有限剩余域的有理点处是否必有可逆微分？

**反例** · 专题 · [原稿 54 例 8](../raw/54-global-diagonal/global-diagonal.tex#L317) · [引理 2 的假设](../raw/54-global-diagonal/global-diagonal.tex#L102)

在 $k=\mathbb F_q$ 上取 $B=C=k[z]/(z^q)$，$n=2$。令 $N=(F_q\otimes 1)\tau$，其中 $F_q$ 表示 $q$ 次幂同态，$\tau$ 交换张量因子。在 $w^q=0$ 的加法子群上 $N^2=0$，故 $1-N$ 自然可逆。沿第一位嵌入再乘回得到零点常值映射，沿第二位得到恒等。两代数相同，此例不反驳 J38。

关联　[J27](#j27) · [J38](#j38) · [J39](#j39)

<a id="j43"></a>

### J43　极大理想剩余域均代数闭的 Jacobson 环上，能否去掉有限型恢复的截面假设？

**已证** · 专题 · [原稿 54 定理 9](../raw/54-global-diagonal/global-diagonal.tex#L343) · [引理 2](../raw/54-global-diagonal/global-diagonal.tex#L102) · [原稿 50 定理 2](../raw/50-finite-presentation/finite-presentation.tex#L151)

可以。对两个有限型代数，各闭点在其像上有理且剩余域无限。J39 直接给出两复合固定闭点、在相对切空间上为恒等。逐闭纤维用 Nakayama 引理证明满性，再把有限组生成元和原像降到 Noether 子环验证单射性。若一边有限表示，另一边可任意。

关联　[J22](#j22) · [J23](#j23) · [J39](#j39)

<a id="j44"></a>

### J44　两有限型代数的张量对角同构时，分裂满射是否必为同构？

**已证** · 专题 · [原稿 55 引理 3](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L107)

任意交换底环上成立。域上甚至无需分裂条件。取一个有限扩域上的点，固定遗漏某个直积因子的张量坐标，得到两有限型仿射概形的同构。所给满射在这两个概形间诱导闭浸入，故由 Noether 性可逆。回到一般底环，用代数截面使核与取纤维相容，再用有限生成性消去核。

关联　[J22](#j22) · [J38](#j38) · [J45](#j45)

<a id="j45"></a>

### J45　有正维纤维时，能否仍用非闭点处的值与微分恢复有限型代数？

**已证** · 专题 · [原稿 55 定理 1](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L71) · [引理 4](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L130) · [定理 5](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L136) · [统一指数](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L148) · [拼合](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L177)

设 $R$ 为 Noether 环，$B$ 有限型。在每个收缩自 $B$ 的关联素理想的底环闭点要求整个纤维有限。若第一因子所得复合在非闭底点上方的各点保持取值和相对微分，则可整体恢复。先将误差的幂零指数统一，再用 J44 控制另一边的核，最后用 J40 拼合。若底环是有限型整数代数或完美域上的有限型代数，则值与微分条件自动成立。这里只在指定闭纤维上要求有限，尚未去掉此条件。

关联　[J22](#j22) · [J39](#j39) · [J40](#j40) · [J44](#j44)

<a id="j46"></a>

### J46　无限底域上的有限可分扩张点处，第一因子给出的通常微分是否单射？

**已证** · 专题 · [原稿 55 引理 6](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L212) · [命题 7](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L231) · [定理 2 第一项](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L241)

成立。在完整的张量基点处比较各位置的一次项，利用可分性使张量乘法成为直积投影，再在像点处应用逆变换。所得单射性不要求点在底域上有理。对有限代数，若复合在各闭点相对切映射单射且源非空连通，则其适当幂在约化概形上的不动点集非空且开闭，从而得到整体同构。若每个连通分支各有一个几何周期点，则无需连通性。例如各分支在底环上的像两两互不包含时即如此。

关联　[J38](#j38) · [J39](#j39) · [J42](#j42) · [J47](#j47)

<a id="j47"></a>

### J47　半局部 Noether 环上，闭纤维的几何点置换能否保证有限代数整体恢复？

**已证** · 专题 · [原稿 55 定理 8](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L244) · [引理 9](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L248) · [分裂代数与下降](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L263) · [偏微分](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L282) · [同构的构造](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L334)

若第一因子和乘法所得复合在每条闭纤维上置换几何点，则可恢复。一边模有限即可。由有序根的分裂代数构造二元态射，第二个变量的偏微分在闭点单射。用 J48 在所有闭纤维上同时得到切映射可逆的整体态射。每条闭纤维至多有一个闭点时，置换条件自动成立，允许有限剩余域和不可分扩张。

关联　[J35](#j35) · [J37](#j37) · [J38](#j38) · [J46](#j46) · [J48](#j48)

<a id="j48"></a>

### J48　两个方向的偏微分运算能否用同一复合同时得到可逆矩阵？

**已证** · 专题 · [原稿 55 式 (13) 的来源](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L297) · [引理 10](../raw/55-nonclosed-fibers/nonclosed-fibers.tex#L317)

给定有限多组域上方阵 $a,b,c$，每组同阶且 $c$ 可逆。从第一类单位矩阵出发，用 $(a-1)U+V$ 生成第二类，用 $(b-c)P+cQ$ 生成第一类。存在一项第二类表达式在各组上同时可逆。先将矩阵约化到有限域，在有限集合的共同平移稳定子中构造校正项，再在合成因子上同时选取可逆算子。

关联　[J47](#j47)

## K　非交换广义空间

本组固定交换幺环 $k$ 与结合幺 $k$-代数 $R$，测试全部带 $R\to A$ 的结合幺 $k$-代数，允许零环。只要求 $k$ 的像落在中心，结构同态和测试同态均保幺。涉及域或 $R=k$ 时另行标明。

<a id="k01"></a>

### K01　怎样把非交换底代数解释为参数空间，并恢复由自由积升阶的空间？

**已证** · 专题 · [原稿 44 定理 1](../raw/44-noncommutative/noncommutative.tex#L73) · [换底](../raw/44-noncommutative/noncommutative.tex#L123) · [式 (3)](../raw/44-noncommutative/noncommutative.tex#L133)

带 $R$-结构的测试等价地给出仿射点函子 $h_R^k$ 上的空间族。仿射纤维积和换底的表示环由融合自由积计算。二阶空间来自自由积升阶，当且仅当因子可以在两个变量间自然转移，原空间由在 $R$ 处的限制恢复。

关联　[A13](#a13) · [J01](#j01) · [J12](#j12) · [K02](#k02) · [K07](#k07) · [K17](#k17)

<a id="k02"></a>

### K02　双边定义理想如何恢复？哪些系统分类可表闭子空间？

**已证** · 专题 · [原稿 44 定理 2](../raw/44-noncommutative/noncommutative.tex#L154) · [一般子空间的交核](../raw/44-noncommutative/noncommutative.tex#L174)

仿射零点的商映射是核恰为定义理想的万有点。换环后商环仍由扩张双边理想给出，故一般空间的可表闭子空间与严格相容双边理想系统反序一一对应。任意子空间的交核只自动给出包含关系。

关联　[A09](#a09) · [A11](#a11) · [K01](#k01) · [K03](#k03) · [K05](#k05) · [K10](#k10) · [K18](#k18) · [K19](#k19)

<a id="k03"></a>

### K03　域上任意底代数的自然双边理想运算有哪些？

**已证** · 专题 · [原稿 44 定理 3](../raw/44-noncommutative/noncommutative.tex#L183) · [矩阵比较](../raw/44-noncommutative/noncommutative.tex#L207) · [双模系数的判定](../raw/44-noncommutative/noncommutative.tex#L221) · [系数环的区别](../raw/44-noncommutative/noncommutative.tex#L233)

设 $k$ 为域，$R$ 可非交换。有限元自然运算恰为固定双边理想 $D$ 的扩张加若干输入之和。除 $D=R$ 外，所选输入集合唯一。证明先用平方零扩张分离分量，再用矩阵环得到式 (6)，最后在常数商上收缩式 (7)。当 $R=k$ 为域时恰有 $2^n+1$ 种。仅假设 $R=k$ 为交换环时，输入可再乘系数理想。

关联　[B02](#b02) · [B15](#b15) · [K02](#k02) · [K04](#k04)

<a id="k04"></a>

### K04　全部结合代数测试下，域上有限自由模的朴素射影态射有哪些？

**已证** · 专题 · [原稿 44 定理 4](../raw/44-noncommutative/noncommutative.tex#L272) · [万有代表](../raw/44-noncommutative/noncommutative.tex#L282) · [单位引理](../raw/44-noncommutative/noncommutative.tex#L292) · [唯一性](../raw/44-noncommutative/noncommutative.tex#L307)

设 $R=k$ 为域，保留零轨道，源、目标秩均为正。逐点左单位轨道之间的自然变换为零态射、非零常值态射或非零线性映射诱导的态射。非零线性代表唯一到整体非零标量倍，自同构群为 $\operatorname{PGL}_n(k)$。取反环给出右轨道结论。证明只由轨道相等取得万有单位，不预设齐次权重。

关联　[C01](#c01) · [C08](#c08) · [K03](#k03) · [K08](#k08) · [K11](#k11) · [K12](#k12) · [K20](#k20)

<a id="k05"></a>

### K05　所有有限阶矩阵值点及其直和、共轭和交织映射能恢复任意结合代数吗？

**反例** · 专题 · [原稿 44 反例 5](../raw/44-noncommutative/noncommutative.tex#L320) · [原稿 61 定理 5](../raw/61-commutator-towers/commutator-towers.tex#L181) · [非既约参数](../raw/61-commutator-towers/commutator-towers.tex#L193) · [逐表示检验](../raw/61-commutator-towers/commutator-towers.tex#L292)

域上的 $k\langle x,y\rangle/(xy-1)$ 与它的 Laurent 商具有相同的全部有限阶矩阵表示，允许所有交换参数代数。方阵的单侧逆必为双侧逆，无穷维移位却检测到 $yx-1$ 非零。两个代数甚至在交换性上有别。

**加强**　即使两边都是两生成元、有限表示、左右 Noether 的无零因子代数，且各自的有限维表示都能分离元素，全部矩阵表示仍未必能区分代数。原稿 61 的对应保留任意交换参数、直和、换基和交织映射。若有限生成代数的域值表示分离元素，保持底空间与直和的表示对应来自原代数同构，当且仅当双向逐表示能用一致有界字长表示各生成元的像。

关联　[A01](#a01) · [K02](#k02) · [K06](#k06) · [K09](#k09) · [K24](#k24)

<a id="k06"></a>

### K06　有限维表示及其遗忘函子的自然自同态环能恢复什么？

**已证** · 专题 · [原稿 44 命题 6](../raw/44-noncommutative/noncommutative.tex#L338) · [多项式环的例子](../raw/44-noncommutative/noncommutative.tex#L349) · [原稿 61 定理 6](../raw/61-commutator-towers/commutator-towers.tex#L201) · [共同字长](../raw/61-commutator-towers/commutator-towers.tex#L304)

域上保留有限维左模、全部交织映射和到底层向量空间的遗忘函子，其自然自同态代数是所有有限维商代数的逆极限。作用映射的核是有限维表示的交核，有限维底代数可恢复。即使交核为零，典范映射也可能不满。这里仅取域值表示，未把任意交换参数上的表示数据等同于此极限。

**检测阶数**　对原稿 61 的 $H_p$，域值表示若使 $t$ 有幂零指数 $m$，Jordan 块必须含从一到 $m$ 的每种尺寸。恰落在 $C^j\setminus C^{j+1}$ 的元可被某个 $(j+1)(j+2)/2$ 维表示检测，且不能再小。这个界不适用于非既约交换参数。

关联　[A01](#a01) · [A08](#a08) · [K05](#k05) · [K24](#k24) · [F40](#f40)

<a id="k07"></a>

### K07　怎样用模性质刻画任意推出后仍单射的结合代数同态？

**已证** · 专题 · [原稿 44 第 11 节末](../raw/44-noncommutative/noncommutative.tex#L351) · [原稿 56 引理 2](../raw/56-pushout-tests/pushout-tests.tex#L63) · [一般判据](../raw/56-pushout-tests/pushout-tests.tex#L93) · [域上判据](../raw/56-pushout-tests/pushout-tests.tex#L110) · [反例 7](../raw/56-pushout-tests/pushout-tests.tex#L133) · [核公式](../raw/56-pushout-tests/pushout-tests.tex#L163) · [正则情形](../raw/56-pushout-tests/pushout-tests.tex#L185) · [例 11](../raw/56-pushout-tests/pushout-tests.tex#L214)

给定 $A\to B$，要求对每个 $A\to C$，从 $C$ 到融合自由积 $C*_A B$ 的同态都单射。寻求左右模或双模上的充要条件，以判别单箭头生成的筛在每次换底后能否检测零元。交换测试中关于张量积的判据不能直接用于该推出。

**结论**　线性蕴含指同一组自由变量上两个有限齐次线性方程组的投影解群之间的包含。若 $k$ 是域，充要条件是：每份有限清单在任意左 $A$ 模上实现的真假组合，都能在某个左 $B$ 模限制到 $A$ 后同时实现。一般交换幺环 $k$ 上，对每个左 $A$ 模 $M$、非零 $t\in\mathrm{End}_k(M)$ 及每份清单，改为要求 $M$ 某直积中有在全部逐坐标对角 $k$ 线性自同态下稳定的两个子模 $U\subseteq V$，使 $tV\not\subseteq U$，且 $V/U$ 在清单上的真假组合能由左 $B$ 模重现。两侧的模可分别选取。有限清单不意味着有限维测试，也不主张算法可判定性。

单个推出两侧的核由线性蕴含闭包的最小公共不动点给出。当 $A$ 为 von Neumann 正则环时，普遍单射等价于每个双边理想 $I$ 在 $B$ 中扩张后收缩仍得 $I$。一般情形下，这个条件与左右模纯净即使同时成立也不够。

关联　[A12](#a12) · [A15](#a15) · [K01](#k01)

<a id="k08"></a>

### K08　非交换底代数上有限生成模的保零轨道态射何时有线性提升？

**已证** · 专题 · [原稿 44 第 8 节](../raw/44-noncommutative/noncommutative.tex#L252) · [第 11 节末](../raw/44-noncommutative/noncommutative.tex#L352) · [原稿 45 定理 4](../raw/45-nc-projective/nc-projective.tex#L169) · [定理 5](../raw/45-nc-projective/nc-projective.tex#L195) · [定理 6](../raw/45-nc-projective/nc-projective.tex#L206) · [定理 9](../raw/45-nc-projective/nc-projective.tex#L299) · [式 (10)](../raw/45-nc-projective/nc-projective.tex#L314)

取全部带 $R\to A$ 的结合 $k$-代数测试，$k$ 为交换幺环，$X$ 有有限生成元组 $e$，$Y$ 任意。保零态射在万有元组上的代表 $p$ 与其一次项 $p_1$ 生成同一左循环子模。若 $p_1=0$，态射为零。否则可线性提升当且仅当 $p_1=r\otimes y$ 的左因子可取单位，且写 $p=hp_1$ 后，$h$ 模掉 $p_1$ 的左零化子所得的单位能提升为自由坐标代数中的单位。第一条成立时该零化子是双边理想。

两线性映射 $f,g$ 诱导同一态射恰当且仅当 $1\otimes(g(e_i))_i=u\otimes(f(e_i))_i$ 在 $R\otimes_k Y^n$ 中对某个 $u\in R^\times$ 成立。域上单位提升条件自动满足，非零提升唯一到 $k^\times$ 倍。只在 $R$ 处比较轨道不够。

关联　[C02](#c02) · [C22](#c22) · [K04](#k04) · [K11](#k11) · [K12](#k12) · [K13](#k13)

<a id="k09"></a>

### K09　矩阵环上的左单位轨道怎样按秩分层？

**已证** · 专题 · [原稿 45 定理 2](../raw/45-nc-projective/nc-projective.tex#L85) · [最高秩](../raw/45-nc-projective/nc-projective.tex#L92)

对除环 $D$、指定的结构 $R\to M_d(D)$ 和任意左模 $X$，矩阵值点对应于 $D^{1\times d}\otimes_R X$ 中维数至多 $d$ 的左 $D$-子空间。取 $X=R^n$ 时，维数为 $d$ 的部分恰对应右模满射 $A_A^n\to A_A$ 模去目标自同构。秩零部分仍保留。

关联　[K05](#k05) · [K14](#k14) · [K16](#k16)

<a id="k10"></a>

### K10　全部左单位作用下，有限生成模的射影可表闭子空间由哪些方程定义？

**已证** · 专题 · [原稿 45 沿轨道投影下降](../raw/45-nc-projective/nc-projective.tex#L102) · [定理 3](../raw/45-nc-projective/nc-projective.tex#L104) · [迭代切分](../raw/45-nc-projective/nc-projective.tex#L130) · [有限生成左模](../raw/45-nc-projective/nc-projective.tex#L145)

设 $k$ 为域。自由模情形的不变双边理想恰由 $D\trianglelefteq R$ 和右子模 $R^nD\subseteq N\subseteq R_R^n$ 对应的线性式 $\sum x_i v_i$ 生成，$v\in N$。只对最左因子切分 $d$ 次，次数 $d$ 的字恰好留下一个张量，系数为一。域上的张量单射排除了额外高次关系。对有限生成左模 $X$，数据变成 $D$ 和 $\operatorname{Hom}_R(X,R/D)$ 的右子模。允许零环测试，$D=R$ 给出只在零环上有点的子空间。

关联　[K02](#k02) · [K15](#k15) · [K21](#k21)

<a id="k11"></a>

### K11　哪类底代数上任意模之间的保零轨道态射都能线性提升？

**已证** · 专题 · [原稿 45 分裂引理](../raw/45-nc-projective/nc-projective.tex#L188) · [拼合引理](../raw/45-nc-projective/nc-projective.tex#L215) · [定理 7](../raw/45-nc-projective/nc-projective.tex#L219) · [逆向证明](../raw/45-nc-projective/nc-projective.tex#L229) · [移位例子](../raw/45-nc-projective/nc-projective.tex#L242)

设 $k$ 为域。充要条件是 $R$ 直接有限，即 $ab=1$ 蕴含 $ba=1$。在此条件下，一次项的非零最短分解只有一个可逆左系数。在固定的非零限制上归一化后，有限生成子模上的提升相容，无须假定张量扩张保持单射。反向只需检验 $Q_R$ 的保零自态射。若 $sr=1$ 且 $rs\ne1$，则 $[x]\mapsto[rx]$ 自然保零却无法线性提升。

关联　[K04](#k04) · [K08](#k08) · [K12](#k12) · [K13](#k13)

<a id="k12"></a>

### K12　全部结合代数测试下，未标记零截面的轨道同构能否恢复任意左模？

**已证** · 专题 · [原稿 45 定理 8](../raw/45-nc-projective/nc-projective.tex#L255) · [平方零纤维](../raw/45-nc-projective/nc-projective.tex#L261) · [截断复合](../raw/45-nc-projective/nc-projective.tex#L277) · [分裂族中的单位](../raw/45-nc-projective/nc-projective.tex#L292)

当 $k$ 为域、$R$ 为任意结合幺 $k$-代数时，$\operatorname{Iso}_R(X,Y)/k^\times\to\operatorname{Iso}(Q_X,Q_Y)$ 是双射。比较平方零纤维上的缩放作用可辨认零截面。截断后，互逆态射的一次项系数相乘得到分裂族，其线性包中含单位，迫使每组系数都只剩一个单位。无需直接有限性或有限生成性。C13 只在交换代数上测试。

关联　[C02](#c02) · [C13](#c13) · [C14](#c14) · [K04](#k04) · [K08](#k08) · [K11](#k11) · [K14](#k14)

<a id="k13"></a>

### K13　固定万有代表的一次项轨道后，还能有多少个保零态射？

**待研究** · 讨论 · [原稿 45 第 12 节](../raw/45-nc-projective/nc-projective.tex#L332)

设 $k$ 为域，$R$ 不直接有限，固定源模的有限生成元组。对给定的一次项 $R^\times$-轨道，分类具有该一次项轨道的保零自然变换。特别要检验在轨道相容性约束下，生成同一左循环子模的代表能否相差一个单位。

关联　[K08](#k08) · [K11](#k11)

<a id="k14"></a>

### K14　矩阵点上保持秩与包含关系的双射族何时可延拓为轨道自同构？

**待研究** · 讨论 · [原稿 45 第 12 节](../raw/45-nc-projective/nc-projective.tex#L333)

设 $k$ 为域。在所有带 $R$ 结构的 $M_d(k)$ 上，以行空间的包含定义关联，要求双射与这些测试对象间的箭头相容。求仅用矩阵点数据即可检验的延拓条件，并确定延拓的唯一性范围。

关联　[J07](#j07) · [K09](#k09) · [K12](#k12)

<a id="k15"></a>

### K15　只按指定中心子环的单位缩放时，能否从射影零点函子恢复高次方程？

**待研究** · 讨论 · [原稿 45 第 12 节](../raw/45-nc-projective/nc-projective.tex#L334)

在每个测试代数上指定中心子环，箭头保持指定子环。对固定自由坐标代数中的齐次双边理想，求忘掉环境嵌入后仍可由抽象射影零点函子恢复到线性换元的条件。[原稿 46 的中心缩放例](../raw/46-operatorization/operatorization.tex#L348) 给出保留嵌入时的逐式提升。K21 使用全部左单位，无法直接回答这里的抽象恢复问题。

关联　[K02](#k02) · [K10](#k10) · [K21](#k21)

<a id="k16"></a>

### K16　单侧单位轨道的集合层化何时由局部循环子模描述？

**已证** · 讨论 · [原稿 45 第 12 节](../raw/45-nc-projective/nc-projective.tex#L335) · [原稿 65 覆盖](../raw/65-central-orbits/central-orbits.tex#L72) · [统一判据](../raw/65-central-orbits/central-orbits.tex#L104) · [茎判据](../raw/65-central-orbits/central-orbits.tex#L116) · [最小生成元数](../raw/65-central-orbits/central-orbits.tex#L155) · [三种层化](../raw/65-central-orbits/central-orbits.tex#L191) · [Weyl 代数](../raw/65-central-orbits/central-orbits.tex#L216) · [复化](../raw/65-central-orbits/central-orbits.tex#L225) · [幺模行](../raw/65-central-orbits/central-orbits.tex#L236) · [全局代表反例](../raw/65-central-orbits/central-orbits.tex#L257)

寻找使 $[x]\mapsto Ax$ 在层化后成为局部循环左子模分类的非交换测试拓扑。对幺模行，还需比较局部自由秩一的右模商与目标逐点自由的右模商。

**中心覆盖**　标记交换标量环 $C\to Z(A)$，要求箭头保持标记。对全部左模统一成立的充要条件是：凡 $Aa+Ab=A$，在覆盖上可选 $c$ 使 $a+cb$ 为单位。对中心 Zariski，这等价于各中心局部化 $A_{\mathfrak p}$ 都有左稳定秩一（测试类对素点局部化封闭）。对固定源模，只检验其测试模中的同一循环子模的生成元能否局部相差单位。

**三种层化**　若 $A$ 在 $C$ 上模有限，则中心 Zariski、中心 fpqc 与中心有限纯净层化一致；$d$ 元组按左可逆行变换取商后，层化分类 Zariski 局部至多有 $d$ 个生成元的左子模。纯净换标量时取扩张像而非抽象张量。非有限情形中即使两元生成同一主左理想，也可能经任何非零中心扩张都不单位等价。

**幺模行**　无须稳定秩条件，层化总分类目标在相应覆盖上同构于右正则模的右模商。中心有限时三种局部条件相同，但不能把局部自由改为整体自由。三阶矩阵代数的反例由圆周线模给出。

关联　[C29](#c29) · [K09](#k09) · [K25](#k25)

<a id="k17"></a>

### K17　交换限制有哪些典范延拓？算符化范畴有始对象和终对象吗？

**已证** · 专题 · [原稿 46 定义](../raw/46-operatorization/operatorization.tex#L79) · [定理 1](../raw/46-operatorization/operatorization.tex#L91) · [比较映射](../raw/46-operatorization/operatorization.tex#L112) · [矩阵检验](../raw/46-operatorization/operatorization.tex#L141)

设 $R$ 为交换 $k$-代数，仍允许 $R\to A$ 的像不在中心。算符化是带指定交换限制同构的延拓。左伴随在所有交换测试对象到 $A$ 的箭头上取余极限，右伴随在 $A$ 的交换子理想商上求值。两者分别给出始、终对象。任意算符化都有来自始对象和到终对象的唯一保标记态射，前者可能不单射，后者可能不满射。

关联　[A13](#a13) · [K01](#k01) · [K18](#k18) · [K19](#k19) · [K25](#k25)

<a id="k18"></a>

### K18　仿射可表算符化与固定坐标下的方程提升分别由什么数据刻画？

**已证** · 专题 · [原稿 46 定理 2](../raw/46-operatorization/operatorization.tex#L121) · [自由坐标](../raw/46-operatorization/operatorization.tex#L125) · [定理 3](../raw/46-operatorization/operatorization.tex#L155) · [次序例子](../raw/46-operatorization/operatorization.tex#L163)

设 $R$ 交换。由 $B$ 表示的交换空间的仿射可表算符化，与带指定同构 $H_{\mathrm{ab}}\simeq B$ 的结合代数反向对应。若固定自由坐标及其交换化 $q$，双边理想 $J$ 提升交换定义理想 $I$ 恰当且仅当 $q(J)=I$。用两个商环的万有点得到理想相等。关系 $XY=0$ 与 $YX=0$ 给出抽象同构、但无保标记同构的两个提升。

关联　[A09](#a09) · [K02](#k02) · [K17](#k17) · [K20](#k20) · [K21](#k21) · [K22](#k22) · [K24](#k24)

<a id="k19"></a>

### K19　固定环境的算符化后，一个交换子空间有哪些子函子提升？

**已证** · 专题 · [原稿 46 定理 4](../raw/46-operatorization/operatorization.tex#L174) · [闭性检验](../raw/46-operatorization/operatorization.tex#L192)

设 $R$ 交换。最小提升由所有交换点换环后的像生成，最大提升沿 $A\to A_{\mathrm{ab}}$ 检验成员条件。两者之间的全部子函子构成完备格，空并与空交分别取两个端点。在域上自由仿射直线内，零截面的最大提升是交换子生成的双边理想子函子。用到二阶矩阵环的标量嵌入可见它不可表闭。

关联　[A11](#a11) · [K02](#k02) · [K17](#k17) · [K21](#k21)

<a id="k20"></a>

### K20　自由坐标下，同时保持多项式复合的障碍最早在哪一阶出现？

**已证** · 专题 · [原稿 46 定理 5](../raw/46-operatorization/operatorization.tex#L201) · [平移与截断](../raw/46-operatorization/operatorization.tex#L203) · [坐标投影](../raw/46-operatorization/operatorization.tex#L216) · [三次系数](../raw/46-operatorization/operatorization.tex#L224) · [二次界限](../raw/46-operatorization/operatorization.tex#L241)

设 $R=k\ne0$ 为任意交换幺环。即使只取维数 1、2、3 的仿射空间及其保原点多项式态射，也无法在自由坐标上同时提升并保持复合。允许任意交换标记。先移动原点，再在三次截断中归一化坐标投影。乘法二次项 $aXY+bYX$ 需要 $a+b=1$、$a=b$，结合律的 $YXZ$ 系数又迫使 $ab=0$。一次截断可直接提升。两侧均作二次截断时，相容提升存在当且仅当 $2$ 可逆，充分性由二次对称化给出。

**缺次截断**　[原稿 75 定理 6](../raw/75-free-lifts/free-lifts.tex#L199) 令 $d\ge2$，取各维所有仅含一次及 $d$ 至 $N$ 次项的保零元组。复合和自由提升均截断到 $N$ 阶。相容提升存在当且仅当 $N<d$，或 $d\le N\le2d-2$ 且 $N!$ 可逆。

关联　[K04](#k04) · [K18](#k18) · [K23](#k23)

<a id="k21"></a>

### K21　交换射影零点函子何时有标准左单位轨道内的可表闭算符化？

**已证** · 专题 · [原稿 46 定理 7](../raw/46-operatorization/operatorization.tex#L282) · [轨道拉回](../raw/46-operatorization/operatorization.tex#L293) · [循环置换矩阵](../raw/46-operatorization/operatorization.tex#L308) · [构造与唯一性](../raw/46-operatorization/operatorization.tex#L326) · [幂零例子](../raw/46-operatorization/operatorization.tex#L346)

对交换幺环 $k$ 及交换幺 $k$-代数 $R$，允许 $R$ 的像非中心。固定标准左单位轨道、保留零轨道和环境嵌入。由真齐次理想 $I$ 定义的子空间有可表闭提升，当且仅当 $I=(I_0,I_1)$，此时提升作为子函子唯一。若 $R=k$ 为域，这恰为一次式生成判据。

拉回整个仿射锥，用商环的万有点恢复 $I$。通过带独立平方零变量的循环置换矩阵，证明不变双边理想由其零次、一次部分生成。再用平方零双模扩张及张量积的商性质，证明一次关系恰可由右侧系数线性式给出。无需平坦性。一般子函子提升仍见 K19，指定中心缩放下的抽象恢复另见 K15。

关联　[C08](#c08) · [K10](#k10) · [K15](#k15) · [K18](#k18) · [K19](#k19)

<a id="k22"></a>

### K22　固定交换化后，如何分类有限表示的仿射算符化？

**部分** · 专题 · [原稿 46 第 12 节](../raw/46-operatorization/operatorization.tex#L352) · [原稿 61 定理 2](../raw/61-commutator-towers/commutator-towers.tex#L100) · [中心交换子族](../raw/61-commutator-towers/commutator-towers.tex#L320)

给定有限表示的交换 $R$-代数 $B$，按保标记同构分类有限表示的结合代数 $H$ 及 $H_{\mathrm{ab}}\simeq B$。K18 判定某组关系是否给出提升，还需判定换生成元和换关系后的提升是否同构。

**进展**　在 $k=\mathbf Q$ 上以 $[u,v]=t,\ [v,t]=0,\ [u,t]=t^2p(t)$ 定义 $H_p$，其中 $p(0)\ne0$。固定交换化 $k[u,v]$，则 $H_p,H_q$ 保标记同构当且仅当 $p=q$。忘掉标记后同构当且仅当存在非零标量 $a,c$ 使 $cq(t)=ap(at)$。证明从交换子理想的右生成元与其中心化子出发，不预设同构保持坐标。

对交换整环 $A\supset\mathbf Q$ 和中心非零非单位元 $t$，另有 $W(A,t)$ 的分类，取决于中心、主理想与标记下的生成元一阶数据。任意有限表示交换化上的一般分类仍未完成。

关联　[K18](#k18) · [K24](#k24)

<a id="k23"></a>

### K23　哪些包含线性映射的多项式子范畴允许相容的自由算符化？

**部分** · 专题 · [原稿 46 第 12 节](../raw/46-operatorization/operatorization.tex#L354) · [定理 6](../raw/46-operatorization/operatorization.tex#L257) · [原稿 75 定理 1](../raw/75-free-lifts/free-lifts.tex#L68) · [单变量分解](../raw/75-free-lifts/free-lifts.tex#L70) · [加法校正](../raw/75-free-lifts/free-lifts.tex#L100) · [差分与字](../raw/75-free-lifts/free-lifts.tex#L112) · [定理 4](../raw/75-free-lifts/free-lifts.tex#L153) · [定理 5](../raw/75-free-lifts/free-lifts.tex#L174)

固定 $R=k$，在保原点的多项式态射中寻找可逐箭头提升并保持恒等与复合的子范畴。全部线性映射可以相容提升，K20 的乘法及三元复合已经给出障碍。希望刻画加入非线性态射后仍允许提升的条件。

**进展**　取各维标准仿射空间并保留所有线性映射。若任意有限个同源箭头都能并成元组，则在约化环上可提升当且仅当只有线性箭头。这包括有限域，比较的是多项式而非域上点值。不要求并置时，域上可加入通过单个线性形式分解的一元多项式元组。

在允许并置的范围内，某个可提升的非线性例子存在，当且仅当有非零平方零元 $b$ 使乘 $2$ 在 $kb$ 上单射。对 Noether 环，这等价于 $k[1/2]$ 非约化。对给定的并置子范畴，若底环加法无挠，判据是所有非线性系数生成平方零理想，且每个非线性单项的系数都能被相应的排列数 $|\alpha|!/\prod_i\alpha_i!$ 整除。

**剩余问题**　不假设并置时的一般分类，以及有加法挠元时给定并置子范畴的完整判据。

关联　[K04](#k04) · [K20](#k20)

<a id="k24"></a>

### K24　交换子理想的全部逐阶商在什么条件下能恢复原算符化？

**部分** · 讨论 · [原稿 46 第 12 节](../raw/46-operatorization/operatorization.tex#L356) · [卷 09 §8](../reading/v5/09-noncommutative.tex#L159) · [分离反例](../reading/v5/09-noncommutative.tex#L168) · [原稿 61 截断分类](../raw/61-commutator-towers/commutator-towers.tex#L136) · [中心](../raw/61-commutator-towers/commutator-towers.tex#L166) · [双向有界](../raw/61-commutator-towers/commutator-towers.tex#L237) · [分次](../raw/61-commutator-towers/commutator-towers.tex#L251) · [单向反例](../raw/61-commutator-towers/commutator-towers.tex#L255) · [线性代价](../raw/61-commutator-towers/commutator-towers.tex#L266) · [中心形式邻域](../raw/61-commutator-towers/commutator-towers.tex#L320) · [曲线例](../raw/61-commutator-towers/commutator-towers.tex#L334)

记 $C_H$ 为交换子生成的双边理想，固定标记 $H/C_H\simeq B$。在何种有限性与分离条件下，系统 $H/C_H^m$ 的保标记相容同构足以推出原代数的保标记同构？由逆极限先得到的是相应完备化。

**进展**　双方完备分离，或一方的交换子理想幂零而另一方分离，足以恢复。双方分离且一方为左或右 Artin 环时也足够。取 $H=k\langle x,y,t\rangle/(tx-xt,ty-yt,xy-yx-t)$ 与 $H[(1+t)^{-1}]$，两者均有限表示、无零因子、交换子进分离且各阶商相容同构，但单位群中的非常数单位将二者区分。仍缺一般恢复判据。

**固定更多不变量仍不足**　原稿 61 的带标记 $H_p$ 由整个 $p$ 分类，带标记相容塔却只由 $p(0)$ 分类。同一常数项时可逐层固定 $t$。取 $p=1+t+ct^2$ 得到无穷多个即使忘标记也两两不同构的例子，均左右 Noether、有限表示、无零因子、交换子进分离，原中心和完备中心都是 $\mathbf Q$，单位只有非零标量。对中心交换子族 $W(A,t)$，塔从下一层中心的像恢复 $A/t^m A$，但不一定恢复 $A$。

**恢复条件**　域上有限生成且分离时，原代数保标记同构等价于在任意高的层上能找到双向字长一致有界的保标记同构，不要求各层预先相容。对指定相容塔，同样的界等价于该塔同构可代数化，且提升唯一。单向有界仍可能失败。另若保留非负分次、交换子理想只含正次项，则保次相容同构总能唯一代数化。仅由一般有限性与分离条件保证恢复的范围仍待研究。

关联　[K06](#k06) · [K18](#k18) · [K22](#k22) · [K05](#k05)

<a id="k25"></a>

### K25　交换限制和两种典范算符化何时与层化相容？

**待研究** · 讨论 · [原稿 46 第 12 节](../raw/46-operatorization/operatorization.tex#L358)

在两种测试范畴的对偶上分别指定 Grothendieck 拓扑。先判定交换限制能否保持层并与层化交换，再判定 K17 的左右延拓何时把层送到层且恢复指定交换限制。逐点的单位轨道层化另见 K16。

关联　[A12](#a12) · [K16](#k16) · [K17](#k17)
