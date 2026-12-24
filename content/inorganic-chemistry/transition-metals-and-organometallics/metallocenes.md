---
id: inorganic-chemistry/transition-metals-and-organometallics/metallocenes
title: "Metallocenes"
summary: "Ferrocene and related sandwich compounds, their structure, bonding, electron counts and redox behaviour."
prerequisites: [inorganic-chemistry/transition-metals-and-organometallics/eighteen-electron-rule]
tags: [inorganic-chemistry, organometallic-chemistry, sandwich-compounds, ferrocene, redox]
aliases: ["Metalloceni", "Ferrocene", "Composti a sandwich"]
references:
  - title: "Coexistence of Metallocene Cations and Anions"
    author: "Nico Gino Kub, Robin Sievers, Marc Reimann, Tim-Niclas Streit, Simon Steinhauer, Johanna Schlögl, Martin Kaupp, Moritz Malischewski"
    url: "https://doi.org/10.1021/jacs.5c09718"
    license: "CC-BY-4.0"
    note: "Ferrocene in 1951, ferrocenium/ferrocene as reference, decamethylcobaltocenium potential (-1.94 V), effect of ring substituents, ring slippage from 20 to 18 electrons."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In 1951 a compound of iron with two five-membered hydrocarbon rings, $\mathrm{C_{10}H_{10}Fe}$, was reported. Compounds of transition metals with simple hydrocarbon groups had a reputation for being fragile, but this orange solid was stable in air and could be sublimed. The structure explained why: the iron atom does not sit at the end of one bond to each ring. It lies *between* two parallel rings, at the same distance from all ten carbon atoms.

The compound is **ferrocene**, $\mathrm{[Fe(C_5H_5)_2]}$, and its discovery is often taken as the beginning of modern organometallic chemistry. A **metallocene** is a compound $\mathrm{[M(C_5H_5)_2]}$ of the same kind, a "sandwich" with the metal as the filling. The family shows, with one skeleton, what happens when the number of electrons goes from below eighteen to above it.

## The ring as a ligand

Cyclopentadiene, $\mathrm{C_5H_6}$, loses a proton from its $\mathrm{CH_2}$ group much more easily than most hydrocarbons do. The anion $\mathrm{C_5H_5^-}$, the **cyclopentadienyl** ion (abbreviated Cp), has five equivalent carbon atoms and six π electrons in a flat ring, the number typical of aromatic systems.

When all five carbon atoms are bound to the metal the ligand is written $\eta^5\mathrm{-C_5H_5}$. It counts $6$ electrons as an anion or $5$ as a neutral radical, as in the [eighteen-electron rule](eighteen-electron-rule.md). For ferrocene:

$$
\underbrace{6}_{\mathrm{Fe^{2+}}}+\underbrace{2\times6}_{\mathrm{C_5H_5^-}}=18,\qquad
\underbrace{8}_{\mathrm{Fe}}+\underbrace{2\times5}_{\mathrm{C_5H_5}}=18 .
$$

## The geometry in numbers

The iron-carbon distance is about $d=204\unit{pm}$ and the carbon-carbon distance in the ring about $a=142\unit{pm}$, between a single and a double bond and equal around the ring. How thick is the sandwich?

A regular pentagon of side $a$ has its corners at a distance $R$ from the centre. Half a side is $R\sin36^\circ$, so

$$
R=\frac a{2\sin36^\circ}=\frac{142}{2\times0.5878}=120.8\unit{pm}.
$$

Metal, ring centre and carbon form a right triangle with hypotenuse $d$, and the distance from the metal to the ring plane is

$$
h=\sqrt{d^2-R^2}=\sqrt{204^2-120.8^2}=164\unit{pm}.
$$

The rings are $2h\approx329\unit{pm}$ apart, close to the $335\unit{pm}$ between the layers of graphite. They are near enough to be in contact, not squeezed against each other.

The two rings may be **eclipsed**, with the carbon atoms of one above those of the other, or **staggered**, rotated by $36^\circ$. The energy difference is only a few kilojoules per mole, and in ferrocene the rings rotate easily. The figure shows the staggered form, which has a centre of inversion; isolated ferrocene molecules prefer the eclipsed one.

![Left: ferrocene in the staggered form, with the iron atom joined by dashed lines to the ten carbon atoms of two parallel rings. Right: occupation of the five frontier orbitals in the sandwiches of vanadium, chromium, iron (cation and neutral), cobalt and nickel. The totals run from 15 to 20 and the unpaired electrons are 3, 2, 1, 0, 1 and 2; only cobalt and nickel have electrons above the dashed line, in the antibonding pair.](../../../figures/inorganic-chemistry/transition-metals-and-organometallics/ferrocene-structure-and-frontier-electrons.svg)

## Bonding

Let the $z$ axis pass through the ring centres. Each ring brings five π orbitals, which differ in the number of nodal planes that contain the axis: one with none ($a_1$, filled), a pair with one ($e_1$, filled) and an empty pair with two ($e_2$). Metal orbitals can be sorted by the same property.

| Nodal planes through $z$ | Ring orbitals | Metal orbitals |
|---|---|---|
| 0 | $a_1$, filled | $4\mathrm s$, $4\mathrm p_z$, $3\mathrm d_{z^2}$ |
| 1 | $e_1$, filled | $3\mathrm d_{xz}$, $3\mathrm d_{yz}$, $4\mathrm p_x$, $4\mathrm p_y$ |
| 2 | $e_2$, empty | $3\mathrm d_{xy}$, $3\mathrm d_{x^2-y^2}$ |

Only orbitals of the same row mix. Taking the two rings in and out of phase, the $12$ π electrons fill six bonding combinations. The most important interaction is that of the $e_1$ pairs with $d_{xz}$ and $d_{yz}$: the energies are close and the lobes point towards the rings. The five orbitals of mainly d character that follow are:

- $a_1$ ($d_{z^2}$), almost non-bonding, because the rings lie near its nodal cone;
- $e_2$ ($d_{xy}$, $d_{x^2-y^2}$), slightly bonding through back-donation into the empty $e_2$ orbitals of the rings;
- $e_1^*$ ($d_{xz}$, $d_{yz}$), antibonding, the partners of the main bonding pair.

The first three hold $6$ electrons, so $12+6=18$ fills everything below the antibonding level. The splitting pattern differs from that of an octahedron, but the number is the same and for the same reason: a gap follows the ninth pair.

## One skeleton, different counts

| Compound | Electrons | Unpaired | Behaviour |
|---|---|---|---|
| $\mathrm{[V(C_5H_5)_2]}$ | $15$ | $3$ | reactive, adds ligands |
| $\mathrm{[Cr(C_5H_5)_2]}$ | $16$ | $2$ | reactive, adds ligands |
| $\mathrm{[Fe(C_5H_5)_2]}$ | $18$ | $0$ | stable in air |
| $\mathrm{[Co(C_5H_5)_2]}$ | $19$ | $1$ | strong reducing agent |
| $\mathrm{[Ni(C_5H_5)_2]}$ | $20$ | $2$ | oxidised easily |

Electrons missing from the lower set or present in $e_1^*$ both weaken the binding of the rings. The metal-carbon distance is therefore shortest at iron and grows on either side, although the metal ions themselves would suggest a smoother change. The manganese compound, with $17$ electrons, is a special case: the gap is small enough that it can be high spin, with five unpaired electrons, and its bonding is much more ionic.

**A check with magnetism.** The spin-only formula gives a moment $\sqrt{n(n+2)}$ in Bohr magnetons for $n$ unpaired electrons: $3.87$, $2.83$, $0$, $1.73$ and $2.83$ in the order of the table. Vanadocene and nickelocene are paramagnetic and ferrocene is diamagnetic, as the diagram requires.

## Redox behaviour

Ferrocene loses one electron, reversibly, to give the blue **ferrocenium** ion, with $17$ electrons:

$$
\mathrm{[Fe(C_5H_5)_2]\rightleftharpoons[Fe(C_5H_5)_2]^++e^-} .
$$

The electron comes from the weakly bonding set, so the structure hardly changes and the transfer is fast. For this reason the pair $\mathrm{Fc^+/Fc}$ is the usual **reference** for potentials in non-aqueous solvents, where the hydrogen electrode is inconvenient.

Cobaltocene has its nineteenth electron in $e_1^*$. Losing it removes an antibonding electron and leaves the $18$ of the **cobaltocenium** ion, which has the electron count of ferrocene and resists further oxidation.

**How strong a reductant?** Methyl groups on the rings push electron density to the metal and make it easier to oxidise. For decamethylcobaltocene, $\mathrm{[Co(C_5Me_5)_2]}$, the potential of the cation/neutral pair in dichloromethane is $-1.94\unit V$ against $\mathrm{Fc^+/Fc}$. The reaction with ferrocenium,

$$
\mathrm{[Co(C_5Me_5)_2]+Fc^+\rightarrow[Co(C_5Me_5)_2]^++Fc},
$$

transfers one electron with $E=0-(-1.94)=1.94\unit V$, and

$$
\Delta G^\circ\approx-FE=-96485\unit{C/mol}\times1.94\unit V=-187\unit{kJ/mol}
$$

(half-wave potentials are used here in place of standard ones). At $298\unit K$ this corresponds to an equilibrium constant of about $6\times10^{32}$. Electron-withdrawing groups act in the opposite direction: a fluorine atom on one ring of ferrocene raises its potential by about $0.14\unit V$.

## Reactivity and variations

The rings of ferrocene keep an aromatic character. They undergo electrophilic substitution, and faster than benzene, provided the reagent does not oxidise the iron. Substituted ferrocenes are used as ligands and as electron carriers.

- **Bent metallocenes.** In $\mathrm{[Ti(C_5H_5)_2Cl_2]}$ the rings are tilted to make room for other ligands. The count is $4+10+2=16$.
- **Other rings.** Bis(benzene)chromium, $\mathrm{[Cr(C_6H_6)_2]}$, has $6+2\times6=18$.
- **Ring slippage.** A ring can move sideways and bind through three carbon atoms, $\eta^3$, giving two electrons fewer. A rhodium sandwich anion that would have $20$ electrons with two $\eta^5$ rings has been found with one $\eta^3$ ring, and $18$.

## Common mistakes and limits

- **Drawing one bond from iron to each ring carbon as an electron pair.** Ten such bonds would need $20$ electrons. The bonding is spread over the whole ring.
- **Mixing the counts.** $\mathrm{Fe^{2+}}$ goes with two anions, neutral $\mathrm{Fe}$ with two radicals.
- **Assuming that all metallocenes are like ferrocene.** Its inertness belongs to the eighteen-electron member. Several others are attacked by air.
- **Taking the order of $a_1$ and $e_2$ as fixed.** They are close, and the order depends on the metal and on the charge. The number of unpaired electrons, not the drawing, is the experimental fact.

## Connections

The page tests the [eighteen-electron rule](eighteen-electron-rule.md) on one structure and uses orbital matching by symmetry as in [ligand field theory](../coordination-chemistry/ligand-field-theory.md). *Aromaticity* explains the six π electrons of the ring, and *metal carbonyls* give the parallel case of back-donation into $\pi^*$ orbitals. Bent metallocenes return among the catalysts for alkene polymerisation.
