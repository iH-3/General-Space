# 卷 07 审计 · 相交、重数与过剩相交

[专题总稿](07-intersection.pdf) · [源文件](07-intersection.tex) · [逐题记录](../../research/records.md#d03) · [原稿基线](https://github.com/iH-3/General-Space/tree/c2044d62b7592fd0cd9b72ce4ec1ed42a87cea86)

D03–D11 共九项。D10 给出反例，其余八项在各自假设下保留已证状态。D01–D02 的参数判据在[卷 06](06-families.pdf)。本卷按证明依赖复算关键推导和极端例，区分普通拉回、零维局部长、分次同调和整体分裂。

## 原稿 09、25 · 从相交到保交条件

- [09 第 1–4 节](../../raw/09-intersection-geometry/intersection.tex#L42)　同一测试环上取拉回。若把允许零环和要求有非零测试见证混同，空函子与零环表示的函子会被混淆。严格理想系统取和由最小商核唯一确定，单位与零的交则说明一般方程闭包未必保有限交。
- [09 第 5–9 节](../../raw/09-intersection-geometry/intersection.tex#L132)　$y=0$ 与 $y=x^b$ 的平面交由乘 $x^b$ 的两项复形计算。对 $b>1$，交长为 $b$，切空间重合，正次 Tor 全零。这是 [D10](../../research/records.md#d10) 的反例，与 [D06](../../research/records.md#d06) 的外幂公式相符。移动至 $y=t$ 后，在特征 $p$ 把 $b=p^am$ 分解，非零几何纤维的 $m$ 个点各贡献 $p^a$。公共锥顶只能作为轨道计入，不能给通常射影交数额外加一。
- [25 第 11–12 节](../../raw/25-projective-descent/projective-descent.tex#L314)　轨道比较的纤维为稳定子双陪集。等变单射保交，任意取轨道则可能合并两个不同的提升。对群胚同伦拉回须记录两端的同构，严格拉回还要求对象相等。换环作预合成与模上作张量有不同的正合性要求，后者须同时检查[式 11](../../raw/25-projective-descent/projective-descent.tex#L351) 两端。

## 原稿 34 · 逐阶界中的量词

- [引理 2、3 与定理 4](../../raw/34-jet-multiplicity/jet-multiplicity.tex#L71)　参数理想使环境完备环在参数环上自由秩 $a$。取参数方向而非环境方向，每个剩余扩域次数至多 $a$，故分歧指数 $e\le a$，第 $e-1$ 阶即可测消失。局部 Artin 因子上乘法算子的特征值按维数计重，不用可分性。整方程反向用的是提升到环境的弧，未假设喷射能在交上延拓。
- [推论 5、命题 6](../../raw/34-jet-multiplicity/jet-multiplicity.tex#L124)　有限维秩式若出现更小余维，用 Nakayama 排除截断对该余维的影响，再比较幂次长度的首项。次数积上界只在多项式矩阵上专门化到 $s=1$，不在形式级数环上求值。次数积给出统一充分界，未断言逐个次数组合都最优。
- [定理 7、8 与推论 9](../../raw/34-jet-multiplicity/jet-multiplicity.tex#L149)　若长度界只给一方，额外第 $e$ 阶排除严格大于 $e$ 的消失阶。生成元线性组合可依方向选择，有限个特征根只排除有限个真子空间。任意阶集的判据恰保证 $D_b\hookrightarrow D_n$ 所需的 $sb\le n<s(b+1)$。共同长度界为四时，单阶六与八的商序列分别是 $(6,3,2,1)$ 与 $(8,4,2,2)$，与最小可行值和不单调现象一致。
- [第 7 节](../../raw/34-jet-multiplicity/jet-multiplicity.tex#L208)　$(x^2,y^2)$、$(x^2+xy,y^2)$、$(x,y)^2$ 在各弧上阶数相同，长度依次为四、四、三。前两例限制理想恢复，第三例限制完全交以外的长度恢复。

## 原稿 35 · 标记交点与投影

- [定理 2、引理 4、定理 5](../../raw/35-contact-loci/contact-loci.tex#L83)　核对多变量截断的秩为 $\binom{n+r-1}{n}$，子式阶数是该秩减 $r$ 加一。正维环须再用切片；达到预期维数时用完全交的参数理想和伴随分次环中的线性约化。超过预期维数时无穷是判别约定，不能视作实际的 Hilbert–Samuel 重数。
- [定理 6](../../raw/35-contact-loci/contact-loci.tex#L144)　光滑方程消元后，以整数上通用系数多项式恒等式证明一侧包含，故兼容非既约底。另一侧专门化到独立方向，比较各次系数即可。例 3 的两项挠因子在 $r=7$ 时贡献乘积 $b^7$，在 $r=8$ 时取条目理想 $(b^4)$，与不同厚度一致。
- [命题 7 与例 8–10](../../raw/35-contact-loci/contact-loci.tex#L162)　尖点像的方程在 $a=0$ 上拉回为 $(b^2)$，重新取像仅得 $(b)$。删去射影闭标记中的奇异点后投影未必适当。所有闭支集结论保留适当性或有限性假设。

## 原稿 38 · 过剩余法丛与高阶障碍

- [定理 1、命题 2](../../raw/38-excess-intersection/excess-intersection.tex#L68)　须检查 $X\hookrightarrow S$ 和 $W\hookrightarrow Y$ 的正则性。一次循环模交理想给出典范映射，局部换基后为冗余方向上的恒等。例 3 的 $X,Y$ 在 $S$ 中都正则嵌入，$W$ 在 $Y$ 中却由零因子切出。外幂作用于余法丛的核，无须再取对偶。
- [命题 4、定理 5、6](../../raw/38-excess-intersection/excess-intersection.tex#L112)　两层分裂的必要性用导出限制取负一次同调。整体 Koszul 模型可直接取收缩的外幂；一般正则嵌入需逐层检验截断连接。导出伴随后目标集中在 $-q$ 次，可先作 $\tau_{\ge-q}$；提升存在的障碍正是 $\rho_q[q+1]\partial_q$。此判据只在 $Y$ 上比较复形。
- [推论 7、例 8](../../raw/38-excess-intersection/excess-intersection.tex#L169)　维数至多二时所舍去层给出的 Ext 次数至少三。特征零自交例使用 [Arinkin–Căldăraru 命题 2.20](https://arxiv.org/pdf/1007.1671#page=22) 识别一次与二次同调之间的连接类。文献将其标为 $\delta_1$，原稿按目标层标为 $\delta_2$。伴随公式给行列式丛次数 $(-4,-10)$，与 $(1,2)$ 的行列式为 $-2$。该自交例保留特征假设。
- [定理 9](../../raw/38-excess-intersection/excess-intersection.tex#L218)　显式族的坐标 $x$ 对任意底仍为 Cartier 方程。从 $\mathcal O(-1)$ 到 $\mathcal O(-2)^3$ 无非零映射，唯一候选右逆迫使所有参数为零。固定的是普通交、一个投影的底及分次同调代数，未固定环境向量丛。

## 原稿 41 · 射影计数与无穷远

- [定理 1、推论 2](../../raw/41-projective-length/projective-length.tex#L58)　分次 Koszul 复形由最高次逐对消去，先得分次片局部自由，再由仿射标准图的平坦性、射影和拟有限性得有限局部自由。比较截面只在 $j\ge\sum(d_i-1)$ 后进行。非代数闭域的闭点按剩余域次数加权。
- [命题 3、例 4](../../raw/41-projective-length/projective-length.tex#L107)　去顶按坐标生成单位理想检验，层化才允许非平凡线丛。实圆的两条特征线绕一圈均反号，故均无全局幺模代表。
- [定理 5、7](../../raw/41-projective-length/projective-length.tex#L139)　无穷远处计整块局部因子。局部幂链给出 $\min(e,\lambda)\le b_e\le\lambda$。局部常值推出开闭分解时，先在既约底作特征多项式分解，恢复幂零结构只使用拓扑不变性。
- [命题 8 至 10](../../raw/41-projective-length/projective-length.tex#L184)　用秩 $e$ 的截断代数表示同一余核后，子式阶数变为 $e-q+1$。每个非零行列式展开项中 $t$ 的指数相同。末行组、首列组给最低权，特征零下不相交路径计数为正。正特征仍须检验整数系数在底域是否非零，不能套用特征零的最小指数。
