---
id: organic-chemistry/reaction-mechanisms/hydrogenation-of-alkenes
title: "Hydrogenation of alkenes and alkynes"
summary: "Addition of hydrogen on a metal surface, its syn stereochemistry, partial reduction of alkynes, and heats of hydrogenation as a measure of stability."
prerequisites: [organic-chemistry/reaction-mechanisms/electrophilic-addition-to-alkenes, physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis]
tags: [organic-chemistry, hydrogenation, alkenes, alkynes, heterogeneous-catalysis, stereochemistry]
aliases: ["Idrogenazione degli alcheni", "Idrogenazione catalitica", "Calore di idrogenazione"]
references:
  - title: "Hydrogenation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrogenation"
    license: "CC-BY-SA-4.0"
    note: "Steps on the metal and their reversibility, syn addition, less hindered face, Z-alkenes from alkynes, Lindlar's catalyst, isomerisation, metals used."
  - title: "Hierarchical Study of the Reactions of Hydrogen Atoms with Alkenes"
    author: "Jennifer Power, Kieran P. Somers, Shashank S. Nagaraja, Henry J. Curran"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8279655/"
    license: "CC-BY-4.0"
    note: "Table 3: enthalpies of formation at 298 K of ethene, propene, but-1-ene and but-2-ene (Active Thermochemical Tables column)."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies and Gibbs energies of formation of ethyne, ethene, ethane and propane."
  - title: "Chemistry 2e, Enthalpy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68727/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpy of formation of gaseous butane, -126 kJ/mol (exercise)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An alkene and hydrogen can be kept together in a flask at room temperature for years without reacting, although the reaction would release a great deal of heat. Add a pinch of finely divided palladium, and the gas begins to disappear. The metal takes the hydrogen molecule apart, holds the alkene beside the pieces, and lets them join.

**Catalytic hydrogenation** is the addition of $\mathrm{H_2}$ to a multiple bond with the help of a metal:

$$
\mathrm{R_2C{=}CR_2 + H_2 \xrightarrow{\ \text{Pd, Pt or Ni}\ } R_2CH{-}CHR_2}.
$$

Two features make it more than a way to remove double bonds. The two hydrogens arrive on the *same face* of the molecule, so the product has a predictable shape. And the heat released can be measured precisely, which gives a scale for the stability of alkenes.

## Why a metal is needed

The addition is favourable. From tabulated Gibbs energies of formation, for ethene at $298\unit{K}$,

$$
\Delta_rG^\circ = -32.0-68.4 = -100.4\unit{kJ/mol},\qquad K = e^{100.4/(RT)} \approx 4\times10^{17}.
$$

The obstacle is kinetic. The $\mathrm{H{-}H}$ bond ($436\unit{kJ/mol}$) is strong and not polar. In the [electrophilic addition](electrophilic-addition-to-alkenes.md) of HBr the alkene takes a proton and leaves bromide behind; $\mathrm{H_2}$ does not offer such an easy exit, because hydride is a very poor leaving group. A direct meeting of the two molecules, with both new bonds forming at once, is also unfavourable, for reasons of orbital symmetry explained in *pericyclic reactions*.

A metal surface opens another path, in several steps with low barriers. This is an example of [heterogeneous catalysis](../../physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis.md). Platinum, palladium, rhodium and ruthenium are very active and work under mild conditions. Nickel is less active but much cheaper.

## The mechanism on the surface

The accepted scheme carries the names of Horiuti and Polanyi. Write $*$ for a free site.

1. **Hydrogen dissociates.** $\mathrm{H_2 + 2{*} \rightleftharpoons 2H{*}}$. Two metal-hydrogen bonds replace the $\mathrm{H{-}H}$ bond.
2. **The alkene is adsorbed.** It lies flat, and its π electrons bind to the metal.
3. **First hydrogen.** One $\mathrm{H{*}}$ moves to a carbon. The other carbon is now held to the metal by a σ bond. This *half-hydrogenated state* can go back to the alkene.
4. **Second hydrogen.** Another $\mathrm{H{*}}$ replaces the metal on the second carbon. The alkane has no π bond to hold it and leaves. Under ordinary conditions this step is practically irreversible.

![Top: an alkene with groups a and b on each carbon lies flat on a metal beside two hydrogen atoms; the first hydrogen is added while the other carbon stays bound to the metal; the second is added and the product leaves with both hydrogens on the same face. Bottom left: enthalpies of hydrogenation of three butenes to butane, minus 126, minus 119 and minus 115 kJ/mol for but-1-ene, cis- and trans-but-2-ene. Bottom right: ethyne to ethene, minus 175, and ethene to ethane, minus 136 kJ/mol.](../../../figures/organic-chemistry/reaction-mechanisms/syn-hydrogenation-and-enthalpy-levels.svg)

The reversibility of step 3 has a visible consequence. When the half-hydrogenated molecule returns to the alkene, it may lose a hydrogen different from the one it received. The double bond can then move along the chain or change from *cis* to *trans*. When vegetable oils are only partly hydrogenated, some *trans* double bonds are formed in this way.

## Syn addition

In the figure the metal lies below the alkene. Both hydrogens come from below, and the four groups are pushed up. This is **syn addition**, the opposite of the *anti* addition of bromine.

Ring compounds show it directly. 1,2-Dimethylcyclohexene gives mainly *cis*-1,2-dimethylcyclohexane, the (1R,2S) *meso* form, with the two new hydrogens on one face and the methyl groups on the other. The selectivity is not perfect, because isomerisation in step 3 can expose the other face.

If the two faces of the alkene are different, the less crowded one usually lies on the metal, and hydrogen is added there.

**Worked example: deuterium as a marker.** Ordinary hydrogen leaves no trace in $\mathrm{HO_2C{-}CH{=}CH{-}CO_2H}$. With $\mathrm{D_2}$ each carbon of the product, 2,3-dideuteriobutanedioic acid, becomes a stereocentre. Take the *cis* acid (maleic acid) and put the double bond in the plane of the page, with both $\mathrm{CO_2H}$ above and both H below. Add D from behind to both carbons. The mirror plane that passes between the two carbons, perpendicular to the bond, survives: it exchanges D with D, H with H and $\mathrm{CO_2H}$ with $\mathrm{CO_2H}$. The product is therefore achiral, the *meso* (2R,3S) form.

In the *trans* acid (fumaric acid) the substituents are related by a rotation of $180^\circ$ about the axis perpendicular to the page. After syn addition a twofold axis remains but no mirror plane. The product is chiral: (2R,3R) from one face and (2S,3S) from the other, in equal amounts. Anti addition would give the opposite results. The diastereomer obtained thus reveals the mechanism, provided that no isomerisation occurs.

## Alkynes: stopping halfway

An alkyne can take up two molecules of hydrogen. With the enthalpies of formation of ethyne ($227.4$), ethene ($52.4$) and ethane ($-84.0\unit{kJ/mol}$),

$$
\mathrm{C_2H_2 + H_2 \rightarrow C_2H_4}\quad \Delta_rH^\circ = 52.4-227.4 = -175.0\unit{kJ/mol},
$$

$$
\mathrm{C_2H_4 + H_2 \rightarrow C_2H_6}\quad \Delta_rH^\circ = -84.0-52.4 = -136.4\unit{kJ/mol}.
$$

Both steps go downhill, so with an ordinary active catalyst and enough hydrogen the reaction usually continues to the alkane. To stop at the alkene one needs a *selective* catalyst. **Lindlar's catalyst** is palladium on a solid support, made less active by lead and by quinoline, an aromatic nitrogen base. The alkyne binds to the metal more strongly than the alkene. As long as alkyne is present it occupies the sites, and the alkene formed is displaced before it can react again.

Since addition is syn, an internal alkyne gives the **Z alkene**: but-2-yne gives (Z)-but-2-ene. The less stable isomer is obtained, because the shape is decided by the mechanism and not by stability. The E alkene requires a different method, the reduction by an alkali metal dissolved in ammonia, which passes through radical anions in solution and not over a surface.

## Heats of hydrogenation and stability

The **enthalpy of hydrogenation** $\Delta_\text{hyd}H^\circ$ is the enthalpy change for the addition of hydrogen to one mole of the compound. The older term "heat of hydrogenation" often means the same number with a positive sign.

If two alkenes give *the same* alkane, the difference between their enthalpies of hydrogenation is the difference between their own enthalpies. The one that releases less heat was lower at the start. For the straight-chain butenes the product is butane:

| Alkene | Alkyl groups on C=C | $\Delta_\text{hyd}H^\circ$ ($\mathrm{kJ/mol}$, 298 K) |
|---|---|---|
| but-1-ene | 1 | $-126$ |
| *cis*-but-2-ene | 2 | $-119$ |
| *trans*-but-2-ene | 2 | $-115$ |

Two rules appear. More alkyl groups on the double bond mean greater stability, partly through [hyperconjugation](../structure-of-organic-molecules/electronic-effects-in-organic-molecules.md), partly because the bond between an $sp^2$ and an $sp^3$ carbon is stronger than that between two $sp^3$ carbons. And *trans* is more stable than *cis*, here by about $5\unit{kJ/mol}$, because the methyl groups are farther apart.

The first rule is also visible in alkenes with different products, with less rigour: $-136$ for ethene, with no alkyl group, and $-124\unit{kJ/mol}$ for propene, with one.

**What the differences mean for an equilibrium.** If only enthalpy mattered, $4.6\unit{kJ/mol}$ at $298\unit{K}$ would give a *trans*/*cis* ratio of $e^{4.6/2.48}\approx6$. The real ratio differs somewhat because the entropies are not equal.

The method becomes most useful when a molecule releases *less* heat than expected. A diene with conjugated double bonds, or benzene, shows by the missing heat how much delocalisation stabilises it.

## Worked example: counting double bonds with a gas burette

Limonene, $\mathrm{C_{10}H_{16}}$ ($M = 136.2\unit{g/mol}$), has $(2\times10+2-16)/2 = 3$ degrees of unsaturation. How many are double bonds? A sample of $1.36\unit{g}$, or $9.98\times10^{-3}\unit{mol}$, takes up $0.495\unit{L}$ of hydrogen at $298.15\unit{K}$ and $1.00\unit{bar}$ (an idealised result):

$$
n(\mathrm{H_2}) = \frac{pV}{RT} = \frac{(1.00\times10^{5})(4.95\times10^{-4})}{8.314\times298.15} = 2.00\times10^{-2}\unit{mol}.
$$

That is $2.0$ mol of hydrogen for each mole of limonene: two double bonds. Hydrogenation under mild conditions does not open an ordinary six-membered ring, so the third degree of unsaturation is a ring.

## Check: when the reaction turns round

Average bond energies give an independent estimate for ethene. One C=C ($611$) and one H–H ($436$) are lost, one C–C ($345$) and two C–H ($2\times415$) are gained: $1047-1175=-128\unit{kJ/mol}$, near the $-136$ from enthalpies of formation.

Two gas molecules become one, so the entropy falls: $\Delta_rS^\circ = 229.2-219.3-130.7 = -120.8\unit{J\,mol^{-1}\,K^{-1}}$. Treating both quantities as constant, $\Delta_rG^\circ$ vanishes at

$$
T = \frac{-136.4\times10^{3}}{-120.8} \approx 1.1\times10^{3}\unit{K}.
$$

Above about this temperature, at $1\unit{bar}$, ethane tends to lose hydrogen. This is why alkenes are made industrially from alkanes in very hot reactors, and why the *same* metals can catalyse dehydrogenation: a catalyst speeds up both directions.

## Common mistakes and limits

- **"More heat released means a more stable alkene."** It is the opposite: the unstable alkene starts higher.
- **Comparing alkenes that give different alkanes** as if the numbers measured the alkenes alone. The product also contributes.
- **Drawing a carbocation.** No free cation is formed, and Markovnikov's rule has no role.
- **Expecting perfect stereochemistry.** Syn addition is the main course, but the reversible third step can scramble it.
- **Forgetting other groups.** Alkynes and many nitro groups also react easily, C=O of aldehydes and ketones usually more slowly than C=C, and benzene rings need more drastic conditions. The order depends on the metal.
- **Thinking of solids only.** Some soluble complexes, such as Wilkinson's rhodium compound, also hydrogenate alkenes with syn addition, on a single metal atom.

## Connections

The page applies the surface steps of [heterogeneous catalysis](../../physical-chemistry/mixtures-and-interfaces/heterogeneous-catalysis.md) to organic molecules and contrasts syn addition with the anti addition of [electrophilic addition to alkenes](electrophilic-addition-to-alkenes.md). *Conjugated dienes* uses heats of hydrogenation to measure the energy of conjugation, and *aromaticity* does the same for benzene. *Homogeneous catalysis* and *asymmetric synthesis* develop hydrogenation on soluble chiral complexes, which can form one enantiomer in large excess.
