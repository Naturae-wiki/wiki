---
id: organic-chemistry/functional-group-chemistry/wittig-reaction
title: "Wittig reaction"
summary: "Making an alkene at a defined position from a carbonyl compound and a phosphorus ylide, with its mechanism and stereochemistry."
prerequisites: [organic-chemistry/functional-group-chemistry/carbonyl-group-and-nucleophilic-addition, organic-chemistry/structure-of-organic-molecules/diastereomers-and-geometric-isomers]
tags: [organic-chemistry, wittig-reaction, phosphorus-ylides, alkene-synthesis, stereoselectivity]
aliases: ["Reazione di Wittig", "Ilidi di fosforo", "Olefinazione di Wittig"]
references:
  - title: "Wittig and Wittig–Horner Reactions under Sonication Conditions"
    author: "Gheorghe Ilia, Vasile Simulescu, Nicoleta Plesu, Vlad Chiriac, Petru Merghes"
    url: "https://doi.org/10.3390/molecules28041958"
    license: "CC-BY-4.0"
    note: "Ylides from phosphonium salts and base, oxaphosphetane intermediate, Z or E preference by type of ylide, effect of lithium salts, phosphonate variant, dates 1954 and 1979."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Eliminations make alkenes, but they often leave a choice open: the double bond may form on one side of the leaving group or on the other, and mixtures result. The **Wittig reaction** removes this uncertainty about position. It takes a carbonyl compound and replaces its oxygen by a carbon group, so that the new double bond stands exactly where C=O stood:

$$
\mathrm{R_2C{=}O + Ph_3P{=}CHR' \rightarrow R_2C{=}CHR' + Ph_3P{=}O}
$$

Here Ph is the phenyl group, $\mathrm{C_6H_5}$. The oxygen leaves on phosphorus, as **triphenylphosphine oxide**. Georg Wittig described the reaction in 1954, and shared the Nobel Prize in Chemistry in 1979.

## The ylide

An **ylide** is a neutral molecule with opposite charges on two neighbouring atoms, both with complete octets in that formula. The phosphorus ylide is described by two resonance forms:

$$
\mathrm{Ph_3P^+{-}CHR'^- \;\longleftrightarrow\; Ph_3P{=}CHR'}
$$

The first form explains the chemistry better. Carbon has a lone pair and behaves as a nucleophile, a carbanion tamed by the positive phosphorus next to it. The bond is shorter than a P–C single bond. This is attributed to electrostatic attraction and to donation from the carbon lone pair into antibonding P–C orbitals; the $3d$ orbitals of phosphorus have little part in it.

The ylide is assembled in two steps:

1. **Alkylation.** Triphenylphosphine is a good nucleophile and displaces a halide from a primary or methyl haloalkane by the [SN2 mechanism](../reaction-mechanisms/sn2-reaction.md). The product is a **phosphonium salt**, $\mathrm{Ph_3P^+{-}CH_2R'\ X^-}$. Secondary halides react slowly and tertiary ones do not substitute in this way.
2. **Deprotonation.** The positive charge makes the hydrogens on the neighbouring carbon acidic, and a base removes one.

How strong the base must be depends on $\mathrm{R'}$. If $\mathrm{R'}$ is an alkyl group the ylide is *non-stabilised*, and a very strong base such as an organolithium compound is commonly used. If $\mathrm{R'}$ is a group such as $\mathrm{COOR''}$, which spreads the negative charge by resonance, the ylide is *stabilised*. A mild base is then enough, and many such ylides can be isolated. An aryl or vinyl group gives an intermediate, *semi-stabilised* ylide.

## The mechanism

![Top: two resonance forms of the ylide, with charges on phosphorus and carbon and with a double bond. Middle: an alkyl-substituted ylide and ethanal give mostly the cis oxaphosphetane, a four-membered ring of P, O and two carbons with both substituents on wedges, which loses triphenylphosphine oxide and gives the Z alkene. Bottom: an ylide with an ester group gives mostly the trans ring, with one wedge and one hashed bond, and then the E alkene.](../../../figures/organic-chemistry/functional-group-chemistry/wittig-mechanism.svg)

1. **Ring formation.** The nucleophilic carbon of the ylide approaches the carbonyl carbon, and the carbonyl oxygen approaches phosphorus. A C–C bond and a P–O bond form and give a four-membered ring, the **oxaphosphetane**. In the absence of lithium salts, the two bonds are thought to form in one step, though not at the same pace.
2. **Ring opening.** The C–O and P–C bonds break together. The two carbons keep a double bond and phosphorus takes the oxygen away. The two groups on each carbon stay on the side where they were, so this step is a *syn* elimination.

Older descriptions begin with an open intermediate, the **betaine** $\mathrm{Ph_3P^+{-}CHR'{-}CR_2{-}O^-}$. For ordinary ylides without salts it has not been established as a necessary stage. With lithium ions, adducts of this kind matter and change the stereochemical result.

What drives the reaction? The bond between phosphorus and oxygen in the phosphine oxide is very strong, stronger than the bonds to carbon that phosphorus gives up. That gain more than pays for exchanging C=O for C=C.

## Which geometric isomer?

The position of the double bond is certain, its geometry is not. Since the ring opens with retention, the ratio of isomers reflects the ratio of rings, as long as ring formation is not reversed:

- *cis* substituents on the ring give the **Z** alkene;
- *trans* substituents give the **E** alkene.

(These correspondences hold when the two substituents have priority over the hydrogens, as they do in $\mathrm{RCH{=}CHR'}$.)

| Ylide | $\mathrm{R'}$ | Main product with an aldehyde |
|---|---|---|
| non-stabilised | alkyl | Z, best without lithium salts |
| semi-stabilised | aryl, vinyl | mixture |
| stabilised | $\mathrm{COOR''}$, $\mathrm{COR''}$ | E |

A reaction that ends mostly in the *less* stable Z isomer must be under kinetic control. Non-stabilised ylides are very reactive and meet the aldehyde in an early, crowded, puckered transition state, where the substituents avoid the phenyl groups best in the arrangement that leads to the *cis* ring. With stabilised ylides the transition state comes later and resembles the ring more closely; the *trans* arrangement is then the better one.

**How large must the preference be?** If two pathways start from the same reactants, the ratio of products is $\exp(\Delta\Delta G^\ddagger/RT)$, where $\Delta\Delta G^\ddagger$ is the difference between the Gibbs energies of activation. For a ratio of $95:5$ at $298\unit{K}$,

$$
\Delta\Delta G^\ddagger = RT\ln 19 = 2.48\times 2.94 = 7.3\unit{kJ/mol}
$$

This is less than half the strength of a typical hydrogen bond in water. It is no surprise that a change of solvent, salt or phosphine can alter the ratio. As a check, $\Delta\Delta G^\ddagger = 0$ gives a ratio of 1, a mixture in equal parts.

## Worked example: a double bond outside a ring

Consider methylidenecyclohexane, $\mathrm{C_7H_{12}}$, a six-membered ring with $\mathrm{{=}CH_2}$ attached. One could add a methylmagnesium halide to cyclohexanone and then remove water from the tertiary alcohol. But elimination has two directions, and the more substituted alkene, 1-methylcyclohexene, usually predominates. The Wittig reaction gives the desired isomer:

$$
\mathrm{C_6H_{10}O + Ph_3P{=}CH_2 \rightarrow C_7H_{12} + Ph_3P{=}O}
$$

*Atoms.* On the left $\mathrm{C_6H_{10}O + C_{19}H_{17}P}$, on the right $\mathrm{C_7H_{12} + C_{18}H_{15}OP}$: both sides have 25 C, 27 H, one O and one P.

*Mass.* The molar masses of the products are $96.2$ and $278.3\unit{g/mol}$. The alkene is only

$$
\frac{96.2}{96.2+278.3} = 0.26
$$

of the total. Three quarters of the mass formed is phosphine oxide, which must be separated and disposed of. This low atom economy is the main drawback of the method, above all on a large scale.

To plan a synthesis, cut the double bond in thought. One half was a carbonyl compound, the other an ylide, made from a haloalkane. There are two ways to divide the halves. The better one usually starts from the less hindered halide, because of the SN2 step.

## Common mistakes and limits

- **Expecting an alcohol.** An organomagnesium compound adds to C=O and leaves the oxygen in place. The ylide adds too, but phosphorus then removes the oxygen.
- **Making the phosphonium salt from a tertiary halide.** The SN2 step fails.
- **Claiming one pure isomer.** The rules give the main product. Position is controlled strictly, geometry only partly.
- **Speaking of E and Z when there is none.** With $\mathrm{Ph_3P{=}CH_2}$ one end of the alkene carries two hydrogens, and no geometric isomers exist.
- **Forgetting steric hindrance.** Aldehydes react faster than ketones, and tetrasubstituted alkenes are formed in lower yield. Stabilised ylides often fail with ketones.
- **Confusing the reaction with its relatives.** In the **Horner–Wadsworth–Emmons** variant the nucleophile is the anion of a phosphonate ester. It is more nucleophilic than a stabilised ylide, favours E alkenes, and gives a phosphate salt that washes out with water.

## Connections

The page adds an exchange of oxygen for carbon to the [addition reactions of the carbonyl group](carbonyl-group-and-nucleophilic-addition.md), and uses the descriptors of [geometric isomers](../structure-of-organic-molecules/diastereomers-and-geometric-isomers.md) for its products. The alkenes obtained can be *hydrogenated* or used in *electrophilic additions*. In *retrosynthetic analysis* the reaction is a standard way to disconnect a C=C bond.
