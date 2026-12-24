---
id: organic-chemistry/functional-group-chemistry/acetals-and-imines
title: "Acetals and imines"
summary: "Reversible reactions of aldehydes and ketones with alcohols and amines, their acid catalysis and how the equilibrium is driven."
prerequisites: [organic-chemistry/functional-group-chemistry/carbonyl-group-and-nucleophilic-addition, organic-chemistry/functional-group-chemistry/amines, general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle]
tags: [organic-chemistry, acetals, hemiacetals, imines, acid-catalysis, chemical-equilibrium]
aliases: ["Acetali e immine", "Emiacetali", "Basi di Schiff"]
references:
  - title: "Acetal"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acetal"
    license: "CC-BY-SA-4.0"
    note: "Definitions of acetal, ketal and hemiacetal, acid mechanism, removal of water, entropy cost and advantage of diols, glycosidic bonds. Imines are not covered by this source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
When a strong nucleophile such as hydride adds to a carbonyl group, the story ends with an alcohol. With alcohols and amines it goes on. The first adduct has an OH group and, on the *same* carbon, an oxygen or nitrogen atom with a lone pair. In acid that lone pair helps to push the OH out as water, and the vacancy is filled in a new way. An alcohol leads to an **acetal**, a primary amine to an **imine**.

Every step is reversible. The same mixture of substances can be turned into product or back into the starting materials, and the chemist decides by adding or removing water. This makes both reactions models for the control of an equilibrium, and living cells use them for the same reason.

## The compounds

| Name | Structure | Made from |
|---|---|---|
| hemiacetal | $\mathrm{R_2C(OH)(OR')}$ | carbonyl compound and one alcohol |
| acetal | $\mathrm{R_2C(OR')_2}$ | carbonyl compound and two alcohols |
| hemiaminal | $\mathrm{R_2C(OH)(NHR')}$ | carbonyl compound and one amine |
| imine (Schiff base) | $\mathrm{R_2C{=}NR'}$ | the same, after loss of water |

Each R may be hydrogen or a carbon group. An acetal derived from a ketone is also called a *ketal*. The mark of an acetal is one carbon bonded to **two** oxygen atoms, each of which carries a carbon group. It looks like two ethers, but it reacts quite differently.

The overall equations are

$$
\mathrm{R_2C{=}O + 2\,R'OH \rightleftharpoons R_2C(OR')_2 + H_2O}
$$

$$
\mathrm{R_2C{=}O + R'NH_2 \rightleftharpoons R_2C{=}NR' + H_2O}
$$

Neither changes the oxidation level of the carbonyl carbon: a bond to oxygen has been exchanged for another bond to oxygen or nitrogen.

## The two pathways side by side

![Two rows of structures joined by equilibrium arrows. Upper row: carbonyl compound plus alcohol and a proton gives the protonated hemiacetal, which loses water with the help of the lone pair of the neighbouring oxygen to form an oxocarbenium ion; a second alcohol adds and a proton is lost to give the acetal. Lower row: carbonyl compound plus primary amine gives the protonated hemiaminal, which loses water to form an iminium ion; loss of the proton on nitrogen gives the imine.](../../../figures/organic-chemistry/functional-group-chemistry/acetal-and-imine-pathways.svg)

**To the acetal**, in acid:

1. The carbonyl oxygen is protonated and the alcohol [adds to the carbon](carbonyl-group-and-nucleophilic-addition.md). Loss of a proton gives the **hemiacetal**.
2. The OH group of the hemiacetal is protonated and becomes a good leaving group, water.
3. Water leaves, while the lone pair of the remaining oxygen forms a π bond. The result is an **oxocarbenium ion**, $\mathrm{R_2C{=}O^+R'}$. It is far more stable than an ordinary carbocation, because in this form every second-period atom has an octet.
4. A second alcohol adds to the carbon, and loss of a proton gives the acetal.

**To the imine**, the first three steps are analogous, except that the amine is nucleophilic enough to add without previous activation of the carbonyl. Nitrogen is less electronegative than oxygen and gives up its lone pair more readily, so the **iminium ion** forms easily. The fourth step differs. The iminium nitrogen of a primary amine carries a hydrogen, and losing it as a proton gives a neutral, stable product.

A *secondary* amine has no such hydrogen left at the iminium stage. If a neighbouring carbon has one, that is lost instead, and the product is an **enamine**, with a C=C bond next to nitrogen. Tertiary [amines](amines.md) cannot form a stable neutral adduct at all.

## Why acid is needed, and what base does

In base a hemiacetal can form, since an alkoxide adds to C=O. There the reaction stops: going further would require $\mathrm{OH^-}$ to leave, which it hardly does. The same reasoning, read backwards, says that an acetal survives in base. To react it would have to expel $\mathrm{RO^-}$, and it has no proton to lose from oxygen. Only acid can open it, by turning OR′ into a neutral alcohol that leaves.

This pair of properties is valuable: *stable to bases and nucleophiles, removed by aqueous acid*. A carbonyl group turned into an acetal is hidden from reagents that would attack it, and can be recovered later.

## Driving the equilibrium

With concentrations divided by $c^\circ=1\unit{mol/L}$,

$$
K = \frac{[\text{acetal}][\mathrm{H_2O}]}{[\text{carbonyl}][\mathrm{R'OH}]^2}
$$

The constant is often of moderate size. Three molecules become two, which costs entropy, and little is gained in bond energy. The catalyst cannot help here, because it accelerates both directions equally. What can be used is [Le Châtelier's principle](../../general-chemistry/equilibrium-acids-and-bases/le-chateliers-principle.md).

**Worked example.** Take $K=1$ (a round value for illustration) and $1.0\unit{mol/L}$ of carbonyl compound in an inert solvent. Let $x$ be the concentration of acetal at equilibrium, in $\mathrm{mol/L}$.

*Exact amounts.* With $2.0\unit{mol/L}$ of alcohol and no water at the start,

$$
\frac{x\cdot x}{(1-x)(2-2x)^2} = 1 \quad\Rightarrow\quad x = 0.57
$$

*Excess alcohol.* With $10\unit{mol/L}$ of alcohol, $x^2 = (1-x)(10-2x)^2$ gives $x = 0.985$.

*Removing water.* With $2.0\unit{mol/L}$ of alcohol, but water held at $0.010\unit{mol/L}$, $0.010\,x = (1-x)(2-2x)^2$ gives $x = 0.87$.

*Check of the first:* $0.57^2=0.32$ and $(0.43)(0.86)^2=0.32$, as required.

In practice the alcohol often serves as solvent, and water is distilled off with a solvent that carries it, or trapped by a drying agent. Hydrolysis uses the opposite condition: a large amount of water and a trace of acid return the acetal to the carbonyl compound.

A **diol** improves matters. One molecule of ethane-1,2-diol brings both OH groups and closes a five-membered ring,

$$
\mathrm{R_2C{=}O + HOCH_2CH_2OH \rightleftharpoons R_2C(OCH_2)_2 + H_2O}
$$

Two molecules become two, and much of the entropy cost disappears. Cyclic acetals are therefore the usual choice for ketones, whose equilibria are the least favourable. For the same reason, a molecule that contains both C=O and OH at the right distance closes to a cyclic hemiacetal by itself. Glucose in water is almost entirely in this form, with a six-membered ring.

## Imine formation needs the right pH

Acid plays two opposite parts here. It is needed to remove water from the hemiaminal. But it also protonates the amine, and $\mathrm{R'NH_3^+}$ has no lone pair with which to attack. A simple model shows the compromise.

Let the free amine add with constant $k_\mathrm f$, let the hemiaminal revert with $k_\mathrm r$, and let it lose water at a rate $k_2[\mathrm{H^+}]$ per unit of its concentration. If the hemiaminal stays scarce, a balance of its formation and loss gives the rate

$$
v = k_\mathrm f[\text{carbonyl}][\text{amine}]_\text{free}\;\frac{k_2[\mathrm{H^+}]}{k_\mathrm r + k_2[\mathrm{H^+}]}
$$

Write $h=[\mathrm{H^+}]$, $K_\mathrm m = k_\mathrm r/k_2$, and $K_\mathrm a$ for the acid constant of $\mathrm{R'NH_3^+}$. The free share of the amine is $K_\mathrm a/(K_\mathrm a+h)$, so at fixed total amounts

$$
v \propto \frac{K_\mathrm a}{K_\mathrm a + h}\cdot\frac{h}{K_\mathrm m + h}
= \frac{K_\mathrm a}{h + K_\mathrm aK_\mathrm m/h + K_\mathrm a + K_\mathrm m}
$$

The rate is greatest when $h + K_\mathrm aK_\mathrm m/h$ is smallest. Two positive numbers with a fixed product, here $K_\mathrm aK_\mathrm m$, have the smallest sum when they are equal. Hence $h^2=K_\mathrm aK_\mathrm m$, or

$$
\mathrm{pH_{opt}} = \tfrac12\left(\mathrm pK_\mathrm a + \mathrm pK_\mathrm m\right)
$$

![Bell-shaped curve of the rate of imine formation against pH from 1 to 9, with a maximum at pH 5. A dotted curve, the share of adduct that loses water, falls from 1 to 0 around pH 4. A dashed curve, the share of amine that is not protonated, rises from 0 to 1 around pH 6. The rate is small where either share is small.](../../../figures/organic-chemistry/functional-group-chemistry/imine-rate-against-ph.svg)

The figure uses $\mathrm pK_\mathrm a = 6$, typical of weakly basic amines such as hydroxylamine, and an illustrative $\mathrm pK_\mathrm m = 4$. The maximum is at pH 5. Two units away, at pH 3 or 7, the rate has dropped to 11% of it. In strong acid the attack is the slow step, near neutrality the loss of water. Measured curves for weakly basic amines have this shape, usually with a maximum in mildly acidic solution. The model leaves out catalysis by other acids present and the uncatalysed loss of water, which flatten the curve.

## Uses and occurrence

- **Sugars.** The bond between two sugar units in starch and cellulose is part of an acetal. It resists neutral and basic water and is cleaved by acid or by enzymes that supply a proton in the right place.
- **Enzymes and vision.** The $\mathrm{NH_2}$ group of the amino acid lysine forms imines with substrates and cofactors. In the retina, the light-absorbing aldehyde retinal is bound to its protein in this way.
- **Amine synthesis.** A mild hydride reagent reduces an iminium ion faster than the parent carbonyl, which joins an amine to a carbonyl compound (*reductive amination*).
- **Oximes and hydrazones.** With hydroxylamine or hydrazines the product is $\mathrm{R_2C{=}N{-}OH}$ or $\mathrm{R_2C{=}N{-}NHR'}$. The lone pair next to nitrogen is conjugated with C=N, lowers its electrophilicity, and makes these compounds more resistant to hydrolysis than simple imines.

## Common mistakes

- **Closing an acetal in base.** The mechanism halts at the hemiacetal.
- **Letting the second alcohol displace water by SN2.** The carbon is crowded, and the neighbouring oxygen offers an easier path through the oxocarbenium ion.
- **Confusing an acetal with a diether.** In $\mathrm{CH_3OCH_2CH_2OCH_3}$ the oxygens are on *different* carbons. No oxocarbenium ion can help, and dilute acid leaves it intact.
- **Saying that the acid drives the reaction.** It sets the speed. The amounts of alcohol and water set the position.
- **Adding more acid to accelerate an imine.** Beyond the optimum it slows the reaction.

## Connections

The page continues [nucleophilic addition](carbonyl-group-and-nucleophilic-addition.md) into its reversible cases and uses the basicity of [amines](amines.md). *Protecting groups* exploits the stability of acetals in base, *enols and enolates* meets the enamines again, and the *monosaccharides* and *polysaccharides* of biochemistry are the natural chemistry of hemiacetals and acetals.
