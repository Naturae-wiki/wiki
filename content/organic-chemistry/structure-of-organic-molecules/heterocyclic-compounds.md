---
id: organic-chemistry/structure-of-organic-molecules/heterocyclic-compounds
title: "Heterocyclic compounds"
summary: "Aromatic rings with nitrogen, oxygen or sulfur, such as pyridine, pyrrole and imidazole, and how the lone pair decides their basicity and reactivity."
prerequisites: [organic-chemistry/structure-of-organic-molecules/aromaticity, organic-chemistry/structure-of-organic-molecules/acidity-of-organic-compounds]
tags: [organic-chemistry, heterocycles, aromaticity, pyridine, pyrrole, imidazole]
aliases: ["Composti eterociclici", "Eterocicli aromatici"]
references:
  - title: "Pyridine"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pyridine"
    license: "CC-BY-SA-4.0"
    note: "Acid exponent of pyridinium, in-plane sp2 lone pair, resonance energies of pyridine and benzene, dipole moment, attack of electrophiles at C3 and of nucleophiles at C2 and C4."
  - title: "Chemistry 2e, Amines and Amides"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68849/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of a heterocyclic compound, with pyridine as the example; nitrogenous bases as parts of DNA."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A **heterocyclic compound** has a ring made of atoms of at least two elements. In organic chemistry this usually means carbon plus one or more **heteroatoms**: nitrogen, oxygen or sulfur. Saturated heterocycles, apart from the strained rings of three or four atoms, hold few surprises, since the heteroatom behaves much as it does in an open chain. This page is about the **aromatic** ones, where the heteroatom takes part in the closed loop of π electrons.

One question settles most of their chemistry: *where is the lone pair of the heteroatom?* If it lies in the plane of the ring, it is outside the π system and can bind a proton. If it stands in a $p$ orbital perpendicular to the ring, it is one of the pairs that make the ring aromatic, and it is not available. Pyridine and pyrrole both contain one nitrogen and six π electrons. The first is a base; the second is hardly basic at all.

## Two kinds of nitrogen

Apply the counting rules of [aromaticity](aromaticity.md) to each ring.

**Pyridine**, $\mathrm{C_5H_5N}$, is benzene with one CH replaced by N. The nitrogen is bonded to two neighbours and takes part in one double bond of each resonance form. Of its five valence electrons, two form σ bonds, one enters the π system, and two remain as a lone pair in an $sp^2$ orbital that points outward, in the plane. The count is $5 + 1 = 6$, without the lone pair. This is a **pyridine-type** nitrogen.

**Pyrrole**, $\mathrm{C_4H_5N}$, is a five-membered ring in which nitrogen has three neighbours: two carbons and a hydrogen. Three valence electrons form σ bonds, and the other two occupy a $p$ orbital parallel to those of the carbons. The count is $4 + 2 = 6$, *with* the lone pair. This is a **pyrrole-type** nitrogen.

![Pyridine, pyrrole, furan and imidazole with their lone pairs. In pyridine the pair of nitrogen is in a lobe pointing out of the ring. In pyrrole it is inside the ring, part of the pi system. Furan has one pair of each kind on oxygen. Imidazole has one nitrogen of each type. The net pi charges printed beside the atoms are negative on the nitrogen of pyridine and positive on carbons 2, 4 and 6, and negative on every carbon of pyrrole and furan.](../../../figures/organic-chemistry/structure-of-organic-molecules/lone-pairs-in-aromatic-heterocycles.svg)

**Furan**, $\mathrm{C_4H_4O}$, and **thiophene**, $\mathrm{C_4H_4S}$, resemble pyrrole. Their heteroatom has two lone pairs: one completes the six electrons, the other lies in the plane.

**Imidazole**, $\mathrm{C_3H_4N_2}$, has a five-membered ring with one nitrogen of each type, separated by a carbon. Its three carbons give $3$ electrons, the pyridine-type nitrogen $1$ and the NH nitrogen $2$: again $6$.

A practical test follows. In a neutral aromatic ring, a nitrogen drawn with a **double bond in the ring** is pyridine-type. A nitrogen drawn with **only single bonds** is pyrrole-type.

## Electron-poor and electron-rich rings

The two kinds of nitrogen change the ring in opposite directions.

In pyridine, six π electrons are shared by six atoms, as in benzene, but nitrogen is more electronegative than carbon and attracts them. Resonance forms with a negative nitrogen place a positive charge on C2, C4 or C6. The ring is **π-deficient**.

In pyrrole, six π electrons are spread over five atoms, and nitrogen has contributed two of them. Its resonance forms have a positive nitrogen and a negative charge on one of the carbons. The ring is **π-excessive**.

The figure puts numbers on this. They come from a simple Hückel calculation in which an electron on nitrogen or oxygen is given a lower energy than on carbon. The nitrogen of pyridine carries $-0.20e$ of π charge, and C2 and C4 are positive, $+0.08e$ and $+0.05e$. In pyrrole nitrogen carries $+0.28e$, and all four carbons are negative. These are π charges only. The σ electrons are also drawn toward nitrogen, so the total charge on the nitrogen of pyrrole need not be positive. The values depend on the chosen parameters; the signs and the order are the useful part.

In pyridine the σ and π shifts have the same direction, and together with the lone pair they give a dipole moment of about $2.2\unit{D}$, with nitrogen at the negative end.

## Basicity

Basicity is measured, as on the page on [acidity](acidity-of-organic-compounds.md), by the $\mathrm pK_\mathrm a$ of the conjugate acid, here in water. A *larger* value means a *stronger* base.

**Pyridine.** The proton binds to the lone pair in the plane:

$$
\mathrm{C_5H_5N + H^+ \rightleftharpoons C_5H_5NH^+}.
$$

The product, the pyridinium ion, still has six π electrons and is still aromatic. Nothing prevents the protonation, and pyridine is a base: $\mathrm pK_\mathrm a = 5.25$ for pyridinium. It is nevertheless much weaker than alkylamines, whose conjugate acids have exponents near $10$ to $11$. The reason is the orbital. An $sp^2$ pair has one third $s$ character against roughly one quarter for an $sp^3$ pair, so it is held closer to the nucleus and is less available.

**Pyrrole.** Here a proton on nitrogen would tie up two of the six π electrons. The ring would keep only four, on four carbons, and would no longer be aromatic. The price is so high that the protonated form exists in appreciable amounts only in strong acid: its $\mathrm pK_\mathrm a$ is negative. Even there the proton prefers C2, where at least some conjugation with the nitrogen survives.

**Imidazole.** The pyridine-type nitrogen accepts the proton, and the ion remains aromatic. The two nitrogens become equivalent, and the positive charge is shared between two identical resonance forms:

$$
\mathrm{H{-}N^+{=}CH{-}N{-}H \;\longleftrightarrow\; H{-}N{-}CH{=}N^+{-}H}.
$$

This extra stabilisation makes imidazole a stronger base than pyridine. The exponent of its conjugate acid is close to $7$, almost the pH of pure water.

**The other side: acidity of N–H.** Pyrrole and imidazole can also *lose* the proton on nitrogen. The pair left behind lies in the plane, so the anion is still aromatic, and the charge sits partly on an electronegative atom. These N–H bonds are therefore much more acidic than those of ordinary amines, though a strong base is still needed. Imidazole, which can both accept and donate a proton near neutral conditions, is well suited to pass protons along. The side chain of the amino acid histidine contains this ring.

## Worked example: who is protonated at pH 7?

Let $\mathrm B$ be the base and $\mathrm{BH^+}$ its conjugate acid. From $K_\mathrm a = [\mathrm{H^+}][\mathrm B]/[\mathrm{BH^+}]$,

$$
\frac{[\mathrm B]}{[\mathrm{BH^+}]} = \frac{K_\mathrm a}{[\mathrm{H^+}]} = 10^{\,\mathrm{pH}-\mathrm pK_\mathrm a},
\qquad
f = \frac{[\mathrm{BH^+}]}{[\mathrm B]+[\mathrm{BH^+}]} = \frac{1}{1+10^{\,\mathrm{pH}-\mathrm pK_\mathrm a}} .
$$

- Pyridine: $f = 1/(1+10^{1.75}) = 0.017$. Fewer than two molecules in a hundred carry the proton.
- Imidazole, with exponent $7.0$: $f = 1/2$. Half and half.

At pH 4 the values become $f = 1/(1+10^{-1.25}) = 0.95$ and $0.999$. Between pH 4 and pH 7 pyridine changes from almost fully charged to almost fully neutral. This matters in practice, because the ion stays in water, while the neutral molecule passes easily into organic solvents (pyridine itself mixes with both).

**A solution of pyridine.** For $0.10\unit{mol/L}$ in water at $25\unit{^\circ C}$, $K_\mathrm b = 10^{-(14.00-5.25)} = 1.8\times10^{-9}$. The hydroxide concentration is $x\approx\sqrt{K_\mathrm b\,c} = \sqrt{1.8\times10^{-10}} = 1.3\times10^{-5}\unit{mol/L}$, and the pH is $9.1$. The approximation is safe, since $x\ll c$.

## Where reagents attack

**Electrophiles on pyrrole.** The ring is rich in electrons, and pyrrole reacts with electrophiles far faster than benzene. Attack at C2 gives a cation with three resonance forms, attack at C3 one with only two. In both cases one form has the charge on nitrogen, and all atoms there have an octet. C2 is usually preferred. Furan and thiophene follow the same rule, and thiophene is the least reactive of the three toward electrophiles.

**Electrophiles on pyridine.** The ring is poor in electrons, and matters are made worse because the lone pair captures the acid or the electrophile first, which leaves a *positive* ring. Substitution is slow, needs harsh conditions, and goes mostly to C3. Attack at C2 or C4 would give a cation with one form that has a positive nitrogen with only six electrons, a very poor form. Attack at C3 avoids it.

**Nucleophiles on pyridine.** What discourages electrophiles attracts nucleophiles. An incoming pair at C2 or C4 can be pushed on to nitrogen, which carries negative charge well. Attack at C3 leaves the charge on carbons only. This opens the way to *nucleophilic aromatic substitution* when C2 or C4 bears a leaving group.

**A check by calculation.** In the Hückel model, take the attacked carbon out of the π system and sum the energies of the electrons in the atoms that remain (five for pyridine, four for pyrrole). With the same parameters as in the figure, the part multiplied by $|\beta|$ of the stabilisation is:

| Position of attack on pyridine | 2 | 3 | 4 |
|---|---|---|---|
| Electrophile (4 π electrons left) | $5.88$ | $6.01$ | $5.85$ |
| Nucleophile (6 π electrons left) | $6.20$ | $6.01$ | $6.18$ |

The larger number is the more stable intermediate: C3 for electrophiles, C2 and C4 for nucleophiles. For an electrophile on pyrrole the same calculation gives $6.32$ at C2 and $5.95$ at C3. The model agrees with the resonance argument in all three cases.

## How aromatic are they?

A heteroatom attracts electrons and makes delocalisation less even. Estimates of the resonance energy give about $117\unit{kJ/mol}$ for pyridine against $150$ for benzene. Among the five-membered rings furan is the least aromatic: oxygen, the most electronegative of the three heteroatoms, shares its pair least willingly. Furan accordingly behaves in part as a diene and takes part in additions that benzene resists.

## Common mistakes and limits

- **Counting the lone pair of pyridine.** This would give eight electrons and a false prediction of antiaromaticity. An atom already in a double bond of the ring contributes one electron, and its lone pair stays in the plane.
- **Calling every ring nitrogen basic.** In imidazole only one of the two is. The NH nitrogen has no free pair.
- **Reading an exponent the wrong way.** The value $5.25$ belongs to pyridinium. Pyridine itself has no N–H proton to lose.
- **Confusing π charge with basicity.** The nitrogen of pyridine is basic because of its in-plane pair, which the π charges in the figure do not include.
- **Treating a saturated ring as aromatic.** Piperidine, the fully hydrogenated pyridine, has an ordinary $sp^3$ nitrogen and behaves like any secondary amine.

## Connections

The page combines the counting rule of [aromaticity](aromaticity.md) with the reasoning on conjugate acids and bases from [acidity of organic compounds](acidity-of-organic-compounds.md). *Electrophilic aromatic substitution* and *nucleophilic aromatic substitution* treat the attack on the ring in general, and *amines* compares the basicity of nitrogen outside aromatic rings. In biochemistry, the bases of *nucleotides and nucleic acids* are heterocycles: pyrimidine is a six-membered ring with two pyridine-type nitrogens, and purine is a pyrimidine ring fused to an imidazole ring. The position of their nitrogens and N–H bonds decides which hydrogen bonds they form.
