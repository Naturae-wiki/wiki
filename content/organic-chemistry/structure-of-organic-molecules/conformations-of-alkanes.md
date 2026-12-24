---
id: organic-chemistry/structure-of-organic-molecules/conformations-of-alkanes
title: "Conformations of alkanes"
summary: "Rotation about carbon-carbon single bonds, Newman projections, staggered and eclipsed forms, and the energy profile of butane."
prerequisites: [organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups]
tags: [organic-chemistry, conformational-analysis, newman-projection, torsional-strain, alkanes]
aliases: ["Conformazioni degli alcani", "Analisi conformazionale", "Isomeria conformazionale"]
references:
  - title: "Rotamer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rotamer"
    license: "CC-BY-SA-4.0"
    note: "Ethane barrier 12.5 kJ/mol; butane gauche 3.8, eclipsed 16 and 19 kJ/mol; 31:69 gauche to anti at 298 K; origin of the barrier debated; Klyne-Prelog terms."
  - title: "Chemistry 2e, Hydrocarbons"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68846/index.cnxml"
    license: "CC-BY-4.0"
    note: "sp3 carbons and zigzag chains in alkanes; rotation about single but not about double bonds."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A skeletal formula looks rigid, but an alkane molecule is not. Its carbon-carbon single bonds act like axles, and the two ends of each bond keep turning relative to each other. The different shapes that a molecule takes by turning about single bonds, without breaking any bond, are called **conformations**. At room temperature a small alkane passes through all of them many billions of times a second, yet it does not spend equal time in each. Some shapes have a lower energy, and the molecule is found there most often.

This page shows how to draw these shapes, how their energies compare, and how to calculate the share of molecules in each. Ethane and butane are enough to learn the whole method.

## Why single bonds turn

In [valence bond language](../../general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation.md), a C–C single bond is a σ bond made by two $sp^3$ hybrids pointing at each other. The overlap is symmetric about the line joining the nuclei, so turning one carbon about that line leaves it unchanged. A π bond is different: it needs two parallel p orbitals, and a quarter turn destroys it. This is why some alkenes have separable *cis* and *trans* forms and why butane, normally, does not.

The rotation is described by a **dihedral angle** (or torsion angle) $\phi$. For four atoms A–B–C–D joined in a row, look along the B–C bond: $\phi$ is the angle between the projections of B–A and C–D. It is $0^\circ$ when A and D are on the same side and aligned, and $180^\circ$ when they point in opposite directions.

## Newman projections

A **Newman projection** draws the molecule as seen along one chosen C–C bond. The front carbon is the point where three lines meet. The rear carbon is hidden behind it and is drawn as a circle, with its three bonds starting from the edge. Bonds on the same carbon appear $120^\circ$ apart. The dihedral angle can be read directly from the page.

Two arrangements are special.

- **Staggered**: each bond of the rear carbon lies halfway between two bonds of the front one. Neighbouring dihedral angles are $60^\circ$.
- **Eclipsed**: each rear bond is behind a front bond, with dihedral angles of $0^\circ$. In a drawing the rear bonds are shifted a little to keep them visible.

## Ethane: torsional strain

All three staggered forms of ethane are identical, and so are the three eclipsed ones. The staggered form is a minimum of the energy. The eclipsed form is a maximum along the rotation, higher by $12.5\unit{kJ/mol}$. This extra energy is called **torsional strain**. Because the pattern repeats every $120^\circ$, a good approximation is

$$
E(\phi) = \frac{V_3}{2}\left(1 + \cos 3\phi\right), \qquad V_3 = 12.5\unit{kJ/mol}
$$

where $\phi$ is an H–C–C–H angle. *Check:* at $\phi=0^\circ$ the cosine is 1 and $E=V_3$; at $60^\circ$, $\cos 180^\circ=-1$ and $E=0$; at $120^\circ$, $E=V_3$ again.

The eclipsed form has three pairs of aligned C–H bonds, so it is customary to charge each H/H pair about $12.5/3 \approx 4.2\unit{kJ/mol}$.

What causes the barrier? It is tempting to say that the hydrogens bump into each other. The causes discussed are repulsion between the electrons of the C–H bonds on the two carbons and a stabilising interaction in the staggered form, in which a filled C–H bonding orbital overlaps with an empty C–H antibonding orbital on the other carbon (*hyperconjugation*). How much each contributes is still debated. The measured barrier does not depend on the explanation.

**Is the rotation free?** The thermal energy at $298\unit{K}$ is $RT = 2.48\unit{kJ/mol}$, about a fifth of the barrier, so ethane is not a free rotor: it rattles in one minimum and now and then jumps to the next. Transition state theory estimates the rate constant of these jumps:

$$
k \approx \frac{k_\mathrm{B}T}{h}\,e^{-V_3/RT} = (6.21\times10^{12}\unit{s^{-1}})\,e^{-5.04} \approx 4\times10^{10}\unit{s^{-1}}
$$

with $k_\mathrm{B}$ the Boltzmann constant and $h$ the Planck constant. A jump happens about every $25\unit{ps}$. Conformations of ethane cannot be put in separate bottles.

## Butane: gauche and anti

Look along the central bond of butane, $\mathrm{CH_3CH_2{-}CH_2CH_3}$. Each carbon now carries one methyl group and two hydrogens, and the forms are no longer equivalent. Let $\phi$ be the C–C–C–C angle.

![Energy of butane in kJ/mol against the C–C–C–C dihedral angle from 0 to 360 degrees, with a Newman projection above each special angle. Maxima of 19 at 0 degrees and 16 at 120 and 240 degrees; minima of 3.8 near 60 and 300 degrees (gauche) and 0 at 180 degrees (anti). Filled discs are front methyl groups, open discs rear methyl groups.](../../../figures/organic-chemistry/structure-of-organic-molecules/butane-torsional-energy.svg)

- **Anti**, $\phi=180^\circ$: staggered, methyl groups on opposite sides. The global minimum, set to zero.
- **Gauche**, $\phi\approx60^\circ$ and $300^\circ$: staggered, methyls side by side. Energy $3.8\unit{kJ/mol}$. There are two gauche forms, mirror images of each other.
- **Eclipsed with $\mathrm{CH_3/H}$**, $\phi=120^\circ$ and $240^\circ$: about $16\unit{kJ/mol}$.
- **Eclipsed with $\mathrm{CH_3/CH_3}$**, $\phi=0^\circ$: the highest point, about $19\unit{kJ/mol}$. It is also called *syn-periplanar*.

The gauche form has no eclipsed bonds. Its extra energy comes from **steric strain**: hydrogens on the two methyl groups come closer than their normal contact distance and repel. Torsional and steric strain are thus different things, and the form at $0^\circ$ suffers from both.

The figures can be split into contributions. At $120^\circ$ there are one H/H and two $\mathrm{CH_3/H}$ eclipsed pairs, so each $\mathrm{CH_3/H}$ pair costs $(16-4.2)/2 \approx 5.9\unit{kJ/mol}$. At $0^\circ$ there are two H/H pairs and one $\mathrm{CH_3/CH_3}$ pair, which must cost $19 - 2(4.2) = 10.6\unit{kJ/mol}$. Such increments allow quick estimates for other alkanes. The curve in the figure is a sum of cosines, $a_0+a_1\cos\phi+a_2\cos2\phi+a_3\cos3\phi$, made to pass through the four energies listed. Published values for the eclipsed forms differ by a few $\mathrm{kJ/mol}$.

## Worked example: how much butane is anti?

At equilibrium the populations follow the Boltzmann distribution. Assume that the three minima have the same vibrations, and use the energy difference $\Delta E = 3.8\unit{kJ/mol}$. There are two gauche wells for one anti well, so at $298\unit{K}$

$$
\frac{N_\text{gauche}}{N_\text{anti}} = 2\,e^{-\Delta E/RT} = 2\,e^{-3.8/2.479} = 2(0.216) = 0.43
$$

The anti fraction is $1/(1+0.43)=0.70$, and the gauche fraction $0.30$, close to the 69:31 ratio quoted for this temperature.

The factor 2 is an entropy effect. The free energy difference is only $-RT\ln(1/0.43) = -2.1\unit{kJ/mol}$ in favour of anti, less than the $3.8\unit{kJ/mol}$ of energy, because $RT\ln2 = 1.7\unit{kJ/mol}$ works the other way.

*Limits.* For $T\to0$ the exponential vanishes and all molecules are anti: at $150\unit{K}$ the formula already gives 91%. For $T\to\infty$ the exponential tends to 1 and the ratio tends to 2, so one third is anti, as expected if the three wells are equally likely.

## Longer chains

In a longer alkane each internal C–C bond has its own anti and gauche choices. With all bonds anti the chain is the flat zigzag used in skeletal formulas, and this is the lowest-energy shape for chains of ordinary length. In a liquid it is far from the only one. Pentane has two such bonds. If they were independent, with an anti probability of 0.70 each, only $0.70^2 \approx 0.49$ of the molecules would be fully extended. For decane, with seven bonds, $0.70^7 \approx 0.08$. Flexible chains are mostly coiled, and this disorder is part of what makes polymers such as polyethylene bend and stretch.

The bonds are not truly independent: two neighbouring gauche turns of opposite sense push the ends of the five-carbon unit into each other, and this combination is rare. The estimate therefore gives the trend and not exact numbers.

## Common mistakes

- **Treating conformations as isomers one can isolate.** They usually interconvert too quickly. Separation at room temperature needs a barrier roughly an order of magnitude higher than that of ethane, which very crowded single bonds can have.
- **Confusing staggered with anti.** Gauche is staggered too. "Staggered" describes the bonds, "anti" and "gauche" the relation of two chosen groups.
- **Thinking that the anti form is always best.** It is for butane. With electronegative substituents or internal hydrogen bonds the gauche form can win; 1,2-difluoroethane is a known case.
- **Forgetting the number of equivalent forms.** Leaving out the factor 2 would give 82% anti.
- **Calling an eclipsed form a conformer.** The word *conformer* is kept for energy minima; eclipsed forms are maxima along the rotation, which molecules only cross.

## Connections

The page adds motion to the static drawings of [organic molecules and functional groups](organic-molecules-and-functional-groups.md). In *cycloalkanes and ring strain* the ring limits rotation, and the same torsional and gauche terms explain why cyclohexane is a chair and why substituents prefer equatorial places. In *elimination reactions* the leaving group and a hydrogen usually have to be anti, so the conformation decides which product forms.
