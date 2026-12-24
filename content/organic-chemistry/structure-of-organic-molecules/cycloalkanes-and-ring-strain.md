---
id: organic-chemistry/structure-of-organic-molecules/cycloalkanes-and-ring-strain
title: "Cycloalkanes and ring strain"
summary: "Angle and torsional strain in small rings, the chair form of cyclohexane, and axial and equatorial substituents."
prerequisites: [organic-chemistry/structure-of-organic-molecules/conformations-of-alkanes]
tags: [organic-chemistry, cycloalkanes, ring-strain, cyclohexane-chair, conformational-analysis]
aliases: ["Cicloalcani", "Tensione anulare", "Conformazione a sedia del cicloesano"]
references:
  - title: "Ring strain"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ring_strain"
    license: "CC-BY-SA-4.0"
    note: "Table of strain energies for 3 to 16 carbons, 658.6 kJ/mol per CH2 as strain-free reference, angles in cyclopropane and cyclobutane."
  - title: "Cyclohexane conformation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cyclohexane_conformation"
    license: "CC-BY-SA-4.0"
    note: "Order chair, twist-boat, boat, half-chair; twist-boat below 0.1% at room temperature; methyl 1.70 and tert-butyl about 5 kcal/mol; cis and trans patterns."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Join the two ends of an alkane chain and you get a ring. The formula loses two hydrogens, $\mathrm{C}_n\mathrm{H}_{2n}$ in place of $\mathrm{C}_n\mathrm{H}_{2n+2}$, and the molecule loses something less visible: freedom. In an open chain every carbon can keep its preferred bond angle and every C–C bond can turn to a staggered arrangement. In a ring the carbons must meet again, and the price of closing the circle is often paid in energy. This extra energy, compared with an open chain, is called **ring strain**.

Two results of this page are used everywhere in organic chemistry. Rings of three and four carbons are strongly strained, and that makes them reactive. The six-membered ring is almost free of strain, because it is not flat: it folds into a *chair*.

## Where the strain comes from

Three contributions add up.

- **Angle strain.** An $sp^3$ carbon prefers angles near $109.5^\circ$. The angle inside a flat regular ring with $n$ corners is $180^\circ - 360^\circ/n$: $60^\circ$ for $n=3$, $90^\circ$ for 4, $108^\circ$ for 5, $120^\circ$ for 6. In cyclopropane the hybrid orbitals cannot point straight at each other. They overlap outside the line between the nuclei, in *bent bonds*, which are weaker than normal C–C bonds.
- **Torsional strain.** In a flat ring all neighbouring C–H bonds are [eclipsed](conformations-of-alkanes.md). Each eclipsed H/H pair costs about $4.2\unit{kJ/mol}$.
- **Steric (transannular) strain.** In rings of about eight to eleven atoms, hydrogens on opposite sides point into the ring and press against each other.

Rings of four or more carbons can pucker out of the plane. Puckering relieves eclipsing, sometimes at the cost of a smaller angle. Three points always lie in a plane, so the ring of cyclopropane has no such escape.

## Measuring strain with heats of combustion

Strain is defined against a reference. In a long unbranched alkane, each extra $\mathrm{CH_2}$ group adds $658.6\unit{kJ/mol}$ to the heat released by combustion. A cycloalkane consists only of $\mathrm{CH_2}$ groups. If it releases more than this per group, the excess was stored in the ring:

$$
E_\text{strain} = n\left(\frac{q}{n} - 658.6\unit{kJ/mol}\right)
$$

Here $q$ is the heat released when one mole of the cycloalkane burns ($q=-\Delta_\text{c}H$, positive) and $n$ is the number of carbons. Both terms are in $\mathrm{kJ/mol}$. The products are identical for every $\mathrm{CH_2}$ group, one $\mathrm{CO_2}$ and one $\mathrm{H_2O}$, so differences in $q/n$ come from the starting ring.

![Bar chart of total strain energy in kJ/mol against ring size from 3 to 16 carbons. Values: 115 and 110 for the three- and four-membered rings, 26 for five, 0.4 for six, 26 for seven, a second maximum of about 53 at nine, then lower values, 17 at twelve and 22 at thirteen, and about 8 for fourteen to sixteen.](../../../figures/organic-chemistry/structure-of-organic-molecules/strain-energy-of-cycloalkanes.svg)

**Worked example.** Cyclopropane releases about $2091\unit{kJ/mol}$ on burning, that is $697.0\unit{kJ/mol}$ per $\mathrm{CH_2}$. The excess is $38.4$ per group, and $E_\text{strain} = 3\times38.4 = 115\unit{kJ/mol}$. How much of it is torsional? Each of the three C–C bonds has two eclipsed H/H pairs, so there are six pairs, worth about $6\times4.2=25\unit{kJ/mol}$. The remaining $90\unit{kJ/mol}$ or so must be charged to the bent bonds.

**The case of cyclopentane.** A flat pentagon would have angles of $108^\circ$, close to ideal, but ten eclipsed pairs, worth about $42\unit{kJ/mol}$. The measured strain is only $26\unit{kJ/mol}$. The ring lowers its energy by puckering, with one or two carbons out of the plane, and the pucker moves quickly round the ring. Cyclobutane does the same: its angle closes slightly further, to about $88^\circ$, in exchange for less eclipsing.

Values from different compilations differ by a few $\mathrm{kJ/mol}$, partly because the reference $\mathrm{CH_2}$ is chosen in different ways.

## The chair of cyclohexane

A flat hexagon would have angles of $120^\circ$ and twelve eclipsed pairs. Cyclohexane avoids both by moving its carbons alternately up and down. The result is the **chair**. For a regular chair with C–C–C angle $\theta$, geometry fixes the size of the ring dihedral angle $\phi$:

$$
\cos\phi = \frac{-\cos\theta}{1+\cos\theta}
$$

With $\theta = 109.5^\circ$, $\cos\theta = -\tfrac13$ and $\cos\phi = \tfrac12$, so $\phi = 60^\circ$: a ring with tetrahedral angles is perfectly staggered at the same time. *Check:* the flat ring, $\theta=120^\circ$, gives $\cos\phi=1$ and $\phi=0^\circ$, fully eclipsed. If the angle opens slightly, to $111^\circ$, the dihedral angle becomes $56^\circ$.

Each carbon of the chair has two different kinds of bond to substituents:

- **Axial** bonds are parallel to the axis of the ring, pointing up on the "up" carbons and down on the "down" carbons, alternately: three up and three down.
- **Equatorial** bonds point outward, roughly along the edge of the ring.

Other shapes exist. In the **boat**, two opposite carbons are on the same side; it has eclipsed bonds and a close contact between two hydrogens. A small twist gives the **twist-boat**, a true minimum of higher energy than the chair. At room temperature fewer than 0.1% of the molecules are twist-boats, which corresponds to a free energy at least $RT\ln 1000 = 17\unit{kJ/mol}$ above the chair.

## Ring flip and substituents

By turning about its C–C bonds, one chair changes into the other. The path passes through a strained **half-chair**, a twist-boat and a second half-chair. No bond is broken. The process is fast at room temperature, and it has one essential consequence: **every axial position becomes equatorial and every equatorial one becomes axial**. A group that points up stays up, because the flip does not move a group from one face of the ring to the other.

![Two chair forms of methylcyclohexane joined by equilibrium arrows. Left: methyl axial, parallel to two axial hydrogens on the same side, about 5 per cent. Right: methyl equatorial, pointing away from the ring, about 95 per cent and lower in free energy by 7.1 kJ/mol. Axial bonds are solid, equatorial bonds dashed.](../../../figures/organic-chemistry/structure-of-organic-molecules/chair-flip-of-methylcyclohexane.svg)

In cyclohexane the two chairs are identical. In methylcyclohexane they are not. An axial methyl group is close to the two axial hydrogens on the same side, on the carbons two places away, a repulsion called **1,3-diaxial interaction**. An equatorial methyl points away from the ring. In terms of butane, an axial methyl is gauche to two ring bonds, while an equatorial one is anti to them. Two gauche terms of $3.8\unit{kJ/mol}$ predict a cost of $7.6\unit{kJ/mol}$. The measured free energy difference, called the **A value** of the substituent, is $1.70\unit{kcal/mol} = 7.1\unit{kJ/mol}$: good agreement for so simple a model.

**Worked example.** At $298\unit{K}$, with $RT = 2.479\unit{kJ/mol}$,

$$
K = \frac{[\text{equatorial}]}{[\text{axial}]} = e^{A/RT} = e^{7.1/2.479} \approx 18
$$

so $18/19 \approx 95\%$ of the molecules have the methyl group equatorial. For *tert*-butyl, with $A \approx 21\unit{kJ/mol}$, $K$ is several thousand: the group is almost never axial and in practice locks the ring in one chair. In the limit $A\to0$, $K=1$ and both chairs are equally populated.

## Two substituents: cis and trans

Two substituents on a ring are ***cis*** if they are on the same face (both up or both down) and ***trans*** if they are on opposite faces. Since rotation cannot carry a group through the ring, *cis* and *trans* isomers are different compounds. Whether they are axial or equatorial follows from the alternation of the chair:

| Positions | *cis* | *trans* |
|---|---|---|
| 1,2 | one axial, one equatorial | both equatorial or both axial |
| 1,3 | both equatorial or both axial | one axial, one equatorial |
| 1,4 | one axial, one equatorial | both equatorial or both axial |

For *trans*-1,4-dimethylcyclohexane, the diaxial chair costs two A values, $14.2\unit{kJ/mol}$, and $e^{-14.2/2.479} = 0.003$: about 0.3% of the molecules. In *cis*-1,4-dimethylcyclohexane both chairs have one axial methyl and equal energy, so that isomer always pays one A value. The *trans* isomer is therefore the more stable of the two, by about $7\unit{kJ/mol}$. For the 1,3 compounds the order is reversed, and the *cis* isomer is the more stable.

Adding A values works when the groups are far apart. Neighbouring groups (1,2) are also gauche to each other unless both are axial, and two axial groups in positions 1 and 3 on the same side collide directly, which costs much more than the sum.

## Common mistakes

- **Reading "equatorial" as "in the plane" and "axial" as "up".** Each carbon has one axial and one equatorial bond, and either may point up or down.
- **Believing that a ring flip turns *cis* into *trans*.** It exchanges axial and equatorial only.
- **Drawing cyclohexane as flat and arguing from the drawing.** The hexagon is a skeletal formula, not a shape.
- **Comparing total strain where strain per atom matters.** Cyclononane has twice the total strain of cyclopentane, but per $\mathrm{CH_2}$ the figures are close: $5.9$ against $5.2\unit{kJ/mol}$.
- **Equating strain with speed.** Strain makes a ring-opening reaction more favourable, but a reaction also needs a path. Cyclopropane can be stored; a strained ring with a polar bond, as in an epoxide, is opened much more easily.

## Connections

The page extends [conformations of alkanes](conformations-of-alkanes.md) to chains with joined ends, and uses its eclipsing and gauche terms as building blocks. Ring strain drives the ring opening in *ethers and epoxides*. The difference between *cis* and *trans* rings belongs to *diastereomers and geometric isomers*. The chair, with its axial and equatorial places, returns in the six-membered rings of sugars.
