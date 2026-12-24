---
id: organic-chemistry/structure-of-organic-molecules/electronic-effects-in-organic-molecules
title: "Inductive and resonance effects"
summary: "How substituents push or pull electron density through sigma bonds and conjugation, and how this changes stability and reactivity."
prerequisites: [organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups, general-chemistry/chemical-bonding/formal-charge-and-resonance]
tags: [organic-chemistry, inductive-effect, resonance-effect, substituents, conjugation, hyperconjugation]
aliases: ["Effetto induttivo", "Effetto mesomero", "Effetti elettronici dei sostituenti"]
references:
  - title: "Carbanion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbanion"
    license: "CC-BY-SA-4.0"
    note: "Acid exponents of carbon acids in dimethyl sulfoxide; inductive and resonance stabilisation of carbanions."
  - title: "Chemistry 2e, Ionization Constants of Weak Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68867/index.cnxml"
    license: "CC-BY-4.0"
    note: "Base constants of ammonia, methylamine and phenylamine at 25 °C."
  - title: "Haloacetic acid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Haloacetic_acid"
    license: "CC-BY-SA-4.0"
    note: "Halogens raise the acidity by stabilising the negative charge of the conjugate base (no numbers in the page)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A [functional group](organic-molecules-and-functional-groups.md) behaves in much the same way in different molecules, but not in exactly the same way. An amino group on a benzene ring is a million times less basic than one on a methyl group. An OH group next to a carbonyl is far more acidic than one in an alcohol. The group is the same; its neighbours are different. They pull electrons toward themselves or push them away, and the reactive atom feels the change.

There are two routes for this influence. Through **σ bonds** and through space, an electronegative atom attracts the electrons around it: this is the **inductive effect**. It works everywhere and fades quickly with distance. Through **π electrons and lone pairs**, charge can move along a chain of parallel $p$ orbitals: this is the **resonance** (or mesomeric) **effect**. It needs the right structure, and where it operates it reaches far, but only to certain atoms.

## The inductive effect

When two atoms of different [electronegativity](../../general-chemistry/atoms-and-amounts/electronegativity.md) are joined, the bond is polarised. In a C–F bond carbon has a partial charge $\delta+$. This carbon then attracts electrons from its other bonds a little more strongly, so the next carbon becomes slightly positive too, and so on along the chain.

The convention takes hydrogen as the reference.

- A group that withdraws electrons more than hydrogen has a **−I** effect: $\mathrm{F}$, $\mathrm{Cl}$, $\mathrm{OH}$, $\mathrm{NO_2}$, $\mathrm{C{\equiv}N}$, $\mathrm{C{=}O}$ and, strongest of all, groups with a full positive charge such as $\mathrm{NH_3^+}$.
- A group that releases electrons more than hydrogen has a **+I** effect: negatively charged groups, metals bound to carbon and, weakly and depending on the surroundings, alkyl groups.

**Why it fades.** A large part of the effect is simple electrostatics. Let the polar bond of the substituent be a pair of charges $+q$ (nearer) and $-q$ (farther) at a separation $d$, in line with a reaction centre of charge $Q$ at distance $r$ from the nearer one. The interaction energy is

$$
W = \frac{Qq}{4\pi\varepsilon_0}\left(\frac1r-\frac1{r+d}\right) = \frac{Qq}{4\pi\varepsilon_0}\,\frac{d}{r(r+d)} \approx \frac{Qq\,d}{4\pi\varepsilon_0\,r^2}\quad (d\ll r),
$$

where $\varepsilon_0$ is the vacuum permittivity. If the centre becomes negative ($Q<0$) while the near end of the bond is positive, $W$ is negative: the anion is stabilised. Because of the factor $1/r^2$, moving the substituent from $300$ to $430\unit{pm}$, roughly one more carbon in the chain, cuts the energy by a factor $(430/300)^2\approx2$. After three or four σ bonds little is left. The real geometry and the solvent change the numbers, but not the rapid decay.

**A measured case.** Acetylacetone, $\mathrm{CH_3COCH_2COCH_3}$, loses a proton from its central carbon with $\mathrm pK_\mathrm a = 13.3$ in dimethyl sulfoxide (DMSO). Replace the six hydrogens of the two methyl groups by fluorine and the value becomes $2.3$. The fluorine atoms are not attached to the carbon that carries the charge, yet together they lower the exponent by $11$ units. In energy, at $298\unit{K}$,

$$
\Delta\Delta G^\circ = 2.303\,RT\,\Delta \mathrm pK_\mathrm a = 5.71\unit{kJ/mol}\times11 \approx 63\unit{kJ/mol},
$$

about $10\unit{kJ/mol}$ for each fluorine: effects of this kind add up, at least approximately.

## The resonance effect

Resonance requires **conjugation**: an unbroken series of atoms, each with a $p$ orbital parallel to the next. In practice, a π bond or an atom with a lone pair, an empty orbital or a charge must be separated from the next π bond by exactly *one* single bond.

- A **+M** group (donor) has a lone pair on the atom attached to the π system: $\mathrm{NH_2}$, $\mathrm{OH}$, $\mathrm{OR}$, $\mathrm{O^-}$, halogens. It gives electron density to the system.
- A **−M** group (acceptor) has a multiple bond to an electronegative atom, with the *less* electronegative atom attached to the π system: $\mathrm{CHO}$, $\mathrm{COR}$, $\mathrm{CO_2R}$, $\mathrm{C{\equiv}N}$, $\mathrm{NO_2}$. It takes electron density.

To find where the charge goes, draw the [resonance forms](../../general-chemistry/chemical-bonding/formal-charge-and-resonance.md) with curved arrows. Each arrow begins at an electron pair, either a lone pair or a π bond, and ends where the pair goes.

![Top: aniline; the lone pair of nitrogen moves into the bond to the ring and a ring pair moves on to the ortho carbon, then on to the para carbon, which become negative while nitrogen becomes positive. Bottom: benzaldehyde; a ring pair moves toward the carbonyl group and its pi pair on to oxygen, leaving a positive charge first on the ortho and then on the para carbon. In neither series does the charge reach the meta carbons.](../../../figures/organic-chemistry/structure-of-organic-molecules/resonance-donors-and-acceptors.svg)

**Aniline, step by step.** The lone pair of nitrogen forms a C=N bond. The ring carbon would now have five bonds, so a π pair of the ring moves on to the neighbouring carbon, the *ortho* position, which becomes negative. That pair can form a new π bond with the next carbon, pushing another pair on to the *para* carbon. One more step brings the charge to the second *ortho* carbon. The charge falls on positions 2, 4 and 6 and never on 3 and 5, the *meta* positions. This alternation is the mark of resonance: it touches every second atom.

In benzaldehyde the arrows run the other way, and the same three carbons become partly *positive*.

These forms separate charges and contribute less than the main form, in which all atoms are neutral. They say where the density increases or decreases, not that a full charge sits there.

## Two effects in one group

Many groups act in both ways at once, sometimes in opposite directions.

| Group | Inductive | Resonance | Net effect on a π system |
|---|---|---|---|
| $\mathrm{O^-}$ | +I | +M | strong donor |
| $\mathrm{NH_2}$, $\mathrm{OH}$, $\mathrm{OCH_3}$ | −I | +M | donor: resonance prevails |
| $\mathrm{Cl}$, $\mathrm{Br}$ | −I | weak +M | weak acceptor: induction prevails |
| $\mathrm{CH_3}$ | weak +I | see below | weak donor |
| $\mathrm{NO_2}$, $\mathrm{CHO}$, $\mathrm{C{\equiv}N}$ | −I | −M | strong acceptor |
| $\mathrm{CF_3}$, $\mathrm{NH_3^+}$ | −I | none of the usual kind | acceptor |

Nitrogen and oxygen have $2p$ lone pairs, similar in size to the $2p$ orbitals of carbon, and overlap with them well. The lone pairs of chlorine are $3p$: larger and more diffuse, they overlap poorly. This is one reason why its electron-withdrawing side prevails.

Everything depends on the connection. In methoxymethane, or in an $\mathrm{OCH_3}$ group on a saturated chain, there is no π system next to the oxygen, and only the −I effect remains.

**Alkyl groups and hyperconjugation.** A methyl group has no lone pair, but its C–H σ bonds can overlap partially with a neighbouring empty or π orbital and lend it some density. This **hyperconjugation** is the main reason why alkyl groups stabilise positively charged carbon and double bonds.

## Consequences for stability and reactivity

The general rule fits in one sentence: **a site that is short of electrons is stabilised by donors, a site rich in electrons by acceptors.** The spreading of a charge over several atoms helps in both cases.

**Worked example: why aniline is a weak base.** At $25\unit{^\circ C}$ the base constants in water are $K_\mathrm b = 4.4\times10^{-4}$ for methylamine and $4.3\times10^{-10}$ for aniline. The ratio is

$$
\frac{4.4\times10^{-4}}{4.3\times10^{-10}} = 1.0\times10^{6},\qquad RT\ln(1.0\times10^{6}) \approx 34\unit{kJ/mol}.
$$

A base uses its lone pair to bind a proton. In aniline that pair is partly spread over the ring. When the proton binds, the pair is tied up in an N–H bond, and the stabilisation by resonance with the ring is lost. The ring carbon, $sp^2$ and more electronegative than $sp^3$ carbon, also withdraws by induction. In methylamine there is no such loss. Compared with ammonia ($K_\mathrm b = 1.8\times10^{-5}$) methylamine is even 24 times stronger, since the methyl group helps to stabilise the positive ion.

**Resonance on carbon.** The acid exponents of C–H bonds in DMSO are about $56$ for methane, $43$ for toluene, $32.3$ for diphenylmethane and $30.6$ for triphenylmethane. The first phenyl ring lowers the value by about $13$ units, the second by about $11$, the third by less than $2$. If resonance simply added up, the last step would be as large as the first. The explanation is geometric: three rings around one carbon bump into each other and must twist like the blades of a propeller. Their $p$ orbitals are no longer all parallel, and part of the conjugation is lost.

**Direction of attack.** The aniline ring is rich in electrons at the *ortho* and *para* positions, and reagents that seek electrons go there. In a compound such as propenal, $\mathrm{CH_2{=}CH{-}CHO}$, the acceptor makes the far end of the double bond positive, and reagents that bring electrons can attack it.

## Checks

The inductive picture has a simple limit: at large $r$ the energy $W$ tends to zero, and a remote substituent must have no effect. The resonance picture passes two tests. In each form the formal charges add up to the total charge of the molecule, $+1-1=0$ for aniline and for benzaldehyde. And removing the condition of parallel orbitals removes the effect, as the third phenyl ring shows.

## Common mistakes and limits

- **Reading resonance through an $sp^3$ carbon.** In benzylamine, $\mathrm{C_6H_5CH_2NH_2}$, a $\mathrm{CH_2}$ separates nitrogen from the ring, and the lone pair is not conjugated.
- **Giving electronegative atoms only a withdrawing role.** Oxygen in an OH group on a benzene ring withdraws through the σ bond and donates through the π system.
- **Looking at the starting material only.** Equilibria depend on both sides. Ask which of the two is stabilised more.
- **Forgetting other factors.** In DMSO trichloromethane ($\mathrm pK_\mathrm a = 24.4$) is a stronger acid than trifluoromethane ($30.5$), although fluorine is more electronegative. Larger, more polarisable chlorine atoms stabilise the neighbouring charge better, and the lone pairs of fluorine repel it.
- **Treating the division as a law of nature.** Only the total electron distribution can be observed. "Inductive" and "resonance" are two parts of a model, useful because one depends mostly on distance and the other on conjugation. Some −I effects act mostly through space (a *field effect*) rather than through the bonds.
- **Confusing electronic and steric effects.** A bulky group can slow a reaction merely by being in the way.

## Connections

The page applies [formal charge and resonance](../../general-chemistry/chemical-bonding/formal-charge-and-resonance.md) to substituents. The *acidity of organic compounds* uses both effects to compare conjugate bases, *aromaticity* treats a special case of cyclic conjugation, and *nucleophiles, electrophiles and curved arrows* turns partial charges into predictions of where bonds form. The *linear free-energy relationships* measure the effects of substituents with numbers.
