# 卷 01 审计 · 索引系统、正则商与正合完备化

[总稿](01-indexed.pdf) · [源码](01-indexed.tex) · [逐题记录](../../research/records.md) · [原稿基线 c2044d6](https://github.com/iH-3/General-Space/tree/c2044d62b7592fd0cd9b72ce4ec1ed42a87cea86)

本卷以普通范畴中的商为主线。核查把定义中的比较方向、各个存在性断言的假设、反例的失效步骤和完备化的普遍性质分开。下表列出复核的论证及范围。一般 ex/reg 完备化定理和 Giraud 判据沿用原稿所引标准定理。

## 逐篇证据

| 原稿与位置 | 复核结论 |
| --- | --- |
| [06 §2–4](../../raw/06-value-systems/systems.tex#L69)、[§9–10](../../raw/06-value-systems/systems.tex#L252) | B13、B14。将系统函子作用于余笛卡尔提升，唯一分解给出新传递到旧传递像的比较，方向与复合相符。严格幂等分裂恢复收缩图需指定固定范畴与基的同构，固定箭头不可遗漏。 |
| [07 §3](../../raw/07-base-examples/examples.tex#L99)、[§9](../../raw/07-base-examples/examples.tex#L257) | B07、B12。群扩张已给定后询问分裂，与卷 08 的外作用实现有别。有限维自然子空间由一般线性群的传递性和维数间可用的非零箭头决定。原稿末节只列三档，卷 01 补出混合情形。 |
| [11 定理 3](../../raw/11-abstract-morphisms/properties.tex#L99)、[定理 4–5](../../raw/11-abstract-morphisms/properties.tex#L127) | F11。按伴随转置分别得到右比较的左、右逆条件。拉回的比较族须可表。去掉 T 与终对象的余积假设，无法从带点测试推得遗忘后的单性。 |
| [12 引理 1、定理 2](../../raw/12-limits-colimits/limits.tex#L68)、[命题 3](../../raw/12-limits-colimits/limits.tex#L118)、[定理 4–6](../../raw/12-limits-colimits/limits.tex#L143) | F12、F13。每个对象有指定全局点，故两支不同的全局箭头不能等化。二元余积反例中的可达对象示性函子确实在入射上与常零函子一致。任意索引系统的充要检验针对指定底层锥或余锥，离散性只用于全局点模型。 |
| [13 定理 3–6](../../raw/13-indexed-spaces/indexed.tex#L112)、[定理 7](../../raw/13-indexed-spaces/indexed.tex#L194) | F08、F07。借始、终对象截面检验底层单、满，单性检查转置，满性检查正向比较。子对象不交并只给集合，包含关系必须跨纤维比较。系统比较可逆给出保余笛卡尔提升，尚不足以断言跨系统传递所有商。 |
| [14 §2–5](../../raw/14-regularity/regularity.tex#L82)、[§6–8](../../raw/14-regularity/regularity.tex#L182) | F05、F09、F10。直接像左伴随于逆像，交并公式的空族分别给顶、底。三直线的异指标核对为零，同指标为对角，不能消去三条线的线性关系。正则性充分性中，先证明基本商的拉回强满，再用两次拉回的满性证明复合余等化自身核对，未预设正则满闭于复合。 |
| [22 定理 1–2](../../raw/22-regular-quotients/regular-quotients.tex#L99)、[命题 3 至定理 5](../../raw/22-regular-quotients/regular-quotients.tex#L210)、[§9–13](../../raw/22-regular-quotients/regular-quotients.tex#L284) | F01–F04、F14。分别以恒等测试和逆像保拉回还原两项比较。关系推前用正则性，商的最小关系判据只要求基和纤维正合。弱拉回检验在非平凡纤维中可用始对象到终对象检测。带色三元组例失去基变换条件。核验箭头范畴中以单箭头覆盖一般箭头、共同覆盖比较核对和自然变换下降。 |
| [23 §2–4](../../raw/23-marked-families/marked-families.tex#L85)、[§5–7](../../raw/23-marked-families/marked-families.tex#L162)、[§8–12](../../raw/23-marked-families/marked-families.tex#L239) | F15–F18。底层余积到标记余积正则满，拉回后保留满性。消元后只可能有有限个非单点类，固定源推出可由两个核对的有限合并构造。反例须用每条轨道的示性函数共同逼出不可定义核对。仅凭有限步未稳定不能否定商。放宽标记编号得到正合扩充，分裂满的核对比较是充分条件。 |
| [24 定理 1–3](../../raw/24-effective-quotients/effective-quotients.tex#L153)、[定理 4–6](../../raw/24-effective-quotients/effective-quotients.tex#L240)、[定理 7–9](../../raw/24-effective-quotients/effective-quotients.tex#L366) | F19–F24、F06。旧子对象封闭由正则覆盖取像证明。最小关系判据的充分性必须先将复合箭头的核对限制到指定基核对。新旧正向传递比较是到旧对象的普遍箭头。切片扩充可增加子对象。拓扑斯判据另需小族检测，重建还用到终指标逆像保始对象。 |

## 本版补证与题录

- [B07](../../research/records.md#b07) 保留部分。在 [§1](01-indexed.tex#L29) 对全部单射及指定额外箭头给出充要阈值条件。一般系统上的限制函子是否全忠实、何时本质满仍未解决。
- [F05](../../research/records.md#f05) 依 [§3 的假设与交并公式](01-indexed.tex#L62)、[分配律充要判据](01-indexed.tex#L75)和[带参数互反](01-indexed.tex#L104) 改为已证。这里固定一个总对象，分别检验基和纤维的分配律、逆像保非空并、含底项的两对象比较及基覆盖下底项的相容性。必要性用一个对象和较大基上的底作并，充分性对任意族逐项分配后吸收公共底项。一般基箭头的互反检验以转置的像为目标，不能无理由把像换成整个源。四元素布尔格上的二元链纤维表明，保非空并与二元比较都成立仍可能缺最后一项。二元链基的例子则排除了强制保底的必要性。
- [F07](../../research/records.md#f07) 保留待研究。以上推导都在一个给定系统内完成。
