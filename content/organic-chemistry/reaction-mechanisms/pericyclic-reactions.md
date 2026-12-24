---
id: organic-chemistry/reaction-mechanisms/pericyclic-reactions
title: "Pericyclic reactions"
summary: "Concerted reactions through a cyclic transition state, frontier orbitals, and the Woodward-Hoffmann rules for electrocyclic and cycloaddition reactions."
prerequisites: [organic-chemistry/reaction-mechanisms/conjugated-dienes, physical-chemistry/quantum-chemistry/huckel-method]
tags: [organic-chemistry, pericyclic-reactions, frontier-orbitals, woodward-hoffmann-rules, electrocyclic-reactions, cycloaddition]
aliases: ["Reazioni pericicliche", "Regole di Woodward-Hoffmann", "Orbitali di frontiera"]
references:
  - title: "Woodward-Hoffmann rules"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Woodward%E2%80%93Hoffmann_rules"
    license: "CC-BY-SA-4.0"
    note: "Rules for electrocyclic, cycloaddition and sigmatropic reactions, general rule, tetramethylcyclobutene experiments, Hückel-Möbius view, exceptions, dates and 1981 Nobel Prize."
  - title: "Chemistry 2e, Integrated Rate Laws"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68791/index.cnxml"
    license: "CC-BY-4.0"
    note: "First-order isomerisation of cyclobutene to butadiene, k = 2.0e-4 per second at 150 °C (exercise)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most organic mechanisms have a giver and a taker of electrons. Some reactions have neither. The bonds change all together round a ring, no intermediate is found, acids and solvents often have little influence, and yet the result is controlled in detail: with heat one stereoisomer forms, with light another. For a long time these were called reactions "with no mechanism".

The key turned out to be the *sign* of the orbitals. Where lobes of the same sign meet, a bond can grow. Where opposite signs meet, it cannot. In a ring this must work at every junction at the same time, and that condition can be checked with pencil and paper.

## What makes a reaction pericyclic

A **pericyclic reaction** is concerted, and in its transition state the bonds that change form a closed loop of overlapping orbitals. The main families are:

- **electrocyclic reactions**: the two ends of a conjugated chain join by a σ bond and close a ring, or the reverse. A π bond becomes a σ bond;
- **cycloadditions**: two π systems join at both ends, as in the *Diels-Alder reaction*. Two π bonds become two σ bonds;
- **sigmatropic shifts**: a σ bond moves to a new position along a π system.

Every step can also go backward through the same transition state. What decides the direction is the Gibbs energy, and the rules below say nothing about it.

## Frontier orbitals

When two orbitals approach, the electrons are stabilised if a filled orbital mixes with an empty one, and the more so the closer their energies. Kenichi Fukui therefore proposed to look first at the highest occupied orbital (**HOMO**) and the lowest unoccupied one (**LUMO**): the *frontier orbitals*. Inside one molecule, the HOMO alone tells which ends attract each other.

For a chain of $N$ conjugated carbons the [Hückel method](../../physical-chemistry/quantum-chemistry/huckel-method.md) gives the coefficients

$$
c_{jk} = \sqrt{\frac{2}{N+1}}\,\sin\frac{jk\pi}{N+1},
$$

where $j$ is the orbital and $k$ the carbon. With $N$ electrons the HOMO has $j=N/2$. Compare its two ends:

$$
\frac{c_{jN}}{c_{j1}} = \frac{\sin\left(j\pi-\frac{j\pi}{N+1}\right)}{\sin\frac{j\pi}{N+1}} = (-1)^{j+1}.
$$

For butadiene $j=2$ and the ends have *opposite* signs ($0.60$ and $-0.60$). For hexatriene $j=3$ and they have the *same* sign ($0.52$ and $0.52$). Each additional pair of electrons reverses the relation. All the alternation in the rules comes from this formula.

## Electrocyclic reactions

To close the ring, the $p$ orbitals at the two ends must turn by about $90^\circ$ and point at each other. They can do it in two ways.

- **Conrotatory**: both ends turn in the same sense, both clockwise or both anticlockwise.
- **Disrotatory**: they turn in opposite senses.

![Top: side view of the highest occupied orbitals of butadiene and hexatriene, positive lobes shaded. In butadiene the end lobes have opposite signs on the upper face, and rotation of both ends in the same sense brings equal signs together; in hexatriene they have the same sign, and opposite rotations are needed. Bottom: diene and alkene face to face match in phase at both ends, two alkenes at only one.](../../../figures/organic-chemistry/reaction-mechanisms/orbital-signs-in-pericyclic-reactions.svg)

**Four electrons, heat.** In $\psi_2$ the positive lobe is on top at C1 and below at C4. If both ends turn in the same sense, two lobes of equal sign meet: *conrotatory* motion makes a bond. Disrotatory motion would bring opposite signs together.

**Six electrons, heat.** In $\psi_3$ the ends have equal signs on the same face, and the motion must be *disrotatory*.

**Light.** Absorption of a photon lifts one electron from the HOMO to the next orbital, with $j$ larger by one. The factor $(-1)^{j+1}$ changes sign, and the rule is reversed.

| π electrons in the open chain | Heat | Light |
|---|---|---|
| $4n$ (4, 8, …) | conrotatory | disrotatory |
| $4n+2$ (2, 6, 10, …) | disrotatory | conrotatory |

The same rule holds for closing and for opening, because the transition state is the same.

## Worked example: opening a cyclobutene

Cyclobutene and buta-1,3-diene are isomers. Because of the strain in the small ring, the equilibrium favours the open form. The question is what happens to substituents on C3 and C4, the carbons whose σ bond breaks.

**Stereochemistry.** Take *trans*-3,4-dimethylcyclobutene, one methyl up and one down. Look at the C3–C4 bond from the front, C3 on the left, and turn both carbons anticlockwise. The upper methyl on C3 goes to the left, *outward*. The lower methyl on C4 goes to the right, also *outward*. The product is (2E,4E)-hexa-2,4-diene. Turning both clockwise is equally allowed by symmetry and would bring both methyls inward, giving the Z,Z isomer, but these would be very crowded. In the *cis* isomer, with both methyls up, the same rotation sends one outward and the other inward: the product is (2E,4Z).

Experiments with 1,2,3,4-tetramethylcyclobutene agree: the *trans* isomer gives only the E,E diene and the *cis* only the E,Z one. If the reaction passed through a diradical with free rotation, both would give the same mixture. In the opposite direction, (2E,4E)-hexa-2,4-diene closes in *light* to *cis*-3,4-dimethylcyclobutene, as expected for disrotatory motion.

**Rate.** For cyclobutene itself the first-order constant at $150\unit{^\circ C}$ is $2.0\times10^{-4}\unit{s^{-1}}$. The half-life is $\ln2/k = 3.5\times10^3\unit{s}$, about 58 minutes. The [Eyring equation](../../physical-chemistry/chemical-kinetics/transition-state-theory.md) gives the barrier:

$$
\Delta^\ddagger G^\circ = RT\ln\frac{k_\mathrm BT}{hk}
= 8.314\times423.15\times\ln\frac{8.82\times10^{12}}{2.0\times10^{-4}}
= 1.35\times10^{5}\unit{J/mol}.
$$

An *allowed* reaction can thus have a barrier of $135\unit{kJ/mol}$. If this value held also at $298\unit{K}$, the half-life would be of the order of a thousand years. "Allowed" does not mean fast.

## Cycloadditions

Let two π systems approach face to face, each using the same face at both ends. Such a component is called **suprafacial** (symbol $s$). If it used opposite faces at its two ends it would be **antarafacial** ($a$).

**[4+2].** The HOMO of the diene has ends of opposite sign, and so has the LUMO of the alkene. They match at both ends, and both bonds can form. The other pair works too: the HOMO of the alkene ($+,+$) and the LUMO of the diene, $\psi_3$, with ends $0.60$ and $0.60$. The reaction is allowed by heat.

**[2+2].** The HOMO of one alkene is $(+,+)$ and the LUMO of the other $(+,-)$. One end is in phase and the other out of phase. The face-to-face reaction is **forbidden** by heat, and two molecules of ethene do not simply combine on warming to give cyclobutane. In light, one partner has an electron in its π* orbital, which matches the LUMO of the other. The reaction becomes allowed, and it is a common route to four-membered rings.

For two suprafacial components with $m$ and $n$ π electrons: allowed by heat if $m+n = 4q+2$, by light if $m+n = 4q$, with $q$ a whole number.

## One rule for all

Robert Woodward and Roald Hoffmann published their first rules in 1965 and in 1969 a general form. Divide the electrons of the ring into components, and call each one $s$ or $a$. *A thermal pericyclic reaction is allowed if the total number of $(4q+2)_s$ and $(4r)_a$ components is odd.*

- Diels-Alder, $4_s+2_s$: the 2 counts, the 4 does not, because it is suprafacial. Total 1, allowed.
- Face-to-face $2_s+2_s$: total 2, forbidden.
- Conrotatory closing of butadiene, $4_a$: total 1, allowed.
- Disrotatory closing of hexatriene, $6_s$: total 1, allowed.

**A second view: aromatic transition states.** The ring of orbitals in the transition state can be treated like a ring molecule. If all junctions can be in phase it is an ordinary, *Hückel* ring. If there is one unavoidable change of sign it is a *Möbius* ring. With all resonance integrals equal to $\beta$, the levels are $\alpha+2\beta\cos(2\pi k/N)$ and $\alpha+2\beta\cos((2k+1)\pi/N)$. Filling them gives π energies, in units of $\beta$ and without $N\alpha$:

| Electrons | Open chain | Hückel ring (disrotatory) | Möbius ring (conrotatory) |
|---|---|---|---|
| 4 | $4.47$ | $4.00$ | $5.66$ |
| 6 | $6.99$ | $8.00$ | $6.93$ |

Since $\beta<0$, the larger number is the lower energy. With four electrons the Möbius ring is stabilised relative to the open chain and the Hückel ring destabilised; with six the order is reversed. This agrees with the rules obtained from the HOMO alone, and connects them with the count of $4n+2$ electrons for aromaticity.

## Sigmatropic shifts in brief

A hydrogen can move along a π system, for example from C5 to C1 of a (Z)-1,3-diene: a **[1,5] shift**. Six electrons take part, and hydrogen stays on one face: allowed, and frequently observed. A [1,3] shift by heat would involve four electrons, and hydrogen would have to pass to the other face, which is geometrically very difficult: it is generally not observed. The **[3,3] shifts** (Cope and Claisen rearrangements) join two three-carbon fragments, or a fragment with an oxygen, through a six-membered ring with six electrons, and are allowed by heat.

## Common mistakes and limits

- **Reading "forbidden" as impossible.** It means that the concerted path has a high barrier. The product may form by another mechanism, through diradicals, ions or a metal catalyst.
- **Counting atoms instead of electrons.** The allyl cation has three carbons and *two* π electrons.
- **Mixing up conrotatory with *cis* or *trans*.** The product depends on the rotation *and* on the starting isomer.
- **Applying the light rules without care.** Many photochemical reactions are not concerted, and pass through triplet states or diradicals.
- **Trusting frontier orbitals for everything.** They give the right signs, but the barrier depends on all the electrons, on strain and on repulsion.

## Connections

The page takes the orbitals of [conjugated dienes](conjugated-dienes.md) and the [Hückel method](../../physical-chemistry/quantum-chemistry/huckel-method.md), and explains why the *Diels-Alder reaction* is easy. The count of electrons is the one of *aromaticity*. In *retrosynthetic analysis* the rules allow the chemist to plan rings with known stereochemistry. Fukui and Hoffmann shared the Nobel Prize in Chemistry in 1981; Woodward was no longer alive.
