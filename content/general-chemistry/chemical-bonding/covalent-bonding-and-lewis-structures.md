---
id: general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures
title: "Covalent bonding and Lewis structures"
summary: "Shared electron pairs, the octet rule and its exceptions, and a step-by-step method for drawing Lewis structures."
prerequisites: [general-chemistry/atoms-and-amounts/electronegativity]
tags: [covalent-bond, lewis-structures, octet-rule, lone-pairs, chemical-bonding]
aliases: ["Legame covalente", "Strutture di Lewis", "Regola dell'ottetto"]
references:
  - title: "Chemistry 2e, Lewis Symbols and Structures"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68739/index.cnxml"
    license: "CC-BY-4.0"
    note: "Octet rule, procedure for drawing the structures, the three classes of exceptions, bonding in boron trifluoride."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bond energy of hydrogen; average lengths and energies of single, double and triple bonds."
  - title: "Hypervalent molecule"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hypervalent_molecule"
    license: "CC-BY-SA-4.0"
    note: "Small role of d orbitals in species such as sulfur hexafluoride; three-centre four-electron and ionic descriptions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Two hydrogen atoms that meet can stay together as a molecule, although neither has any reason to hand its electron to the other: they are identical. What holds them is a pair of electrons that belongs to both. In a **covalent bond** the electrons of the shared pair are attracted by two nuclei at once, and the energy of the pair of atoms is lower than when they are far apart.

A **Lewis structure** is a map of where the valence electrons go under this picture. Each valence electron is either in a pair shared between two atoms, drawn as a line, or stays on one atom, drawn as a dot. The map is crude, since real electrons are spread out in space, but it says in a few seconds which atoms are joined, by how many bonds, and which electrons are left over to react. Most of the language of chemistry is written in it.

## Why sharing lowers the energy

Bring two hydrogen atoms together from far away. The electron of each atom begins to feel the nucleus of the other, and electron density builds up in the region between the nuclei, where it attracts both. The energy falls. At very short distances the repulsion between the two nuclei wins and the energy rises steeply. Between these two regimes there is a minimum: its position is the **bond length**, and its depth is close to the **bond energy**, the energy needed to separate the atoms again.

For $\mathrm{H_2}$ the bond length is $74\unit{pm}$ and the bond energy is $436\unit{kJ/mol}$. For a single molecule this is

$$
\frac{436\times10^{3}\unit{J/mol}}{6.022\times10^{23}\unit{mol^{-1}}} = 7.24\times10^{-19}\unit{J}
$$

or about $4.5\unit{eV}$. Forming the bond releases this energy; breaking it costs the same amount.

Sharing need not be equal. If the two atoms differ in [electronegativity](../atoms-and-amounts/electronegativity.md), the pair lies closer to the more electronegative one and the bond is polar. As the difference grows the description passes gradually into that of *ionic bonding*; there is no sharp border. A Lewis structure does not show polarity: a line means two shared electrons, however unevenly.

## Bonding pairs, lone pairs and the octet

A pair shared by two atoms is a **bonding pair**. One pair makes a single bond, two pairs a double bond and three pairs a triple bond; the number of pairs is the **bond order**. A pair that remains on one atom is a **lone pair**.

The **octet rule** says that main-group atoms in molecules tend to be surrounded by eight valence electrons, counting every bonding pair in full for both atoms that share it. Hydrogen is satisfied with two. The number eight comes from the valence shell: one $s$ and three $p$ orbitals, each holding two electrons at most (see [valence electrons and electron configurations](../atoms-and-amounts/valence-electrons-and-electron-configurations.md)). For carbon, nitrogen, oxygen and fluorine there are no other orbitals of similar energy, so eight is a real upper limit. This also explains the usual number of bonds of a neutral atom: carbon, with four valence electrons, needs four more and forms four bonds; nitrogen forms three, oxygen two, fluorine one.

The octet is a rule of counting that summarises experience, not a force. Atoms do not "want" eight electrons: molecules form because their energy is lower than that of the separated atoms, and for many light elements the lowest energy happens to go with a full valence shell.

## A method for drawing the structure

1. **Count the valence electrons.** Add those of all atoms, add one for each negative charge and subtract one for each positive charge. Call the total $A$.
2. **Draw the skeleton.** Join the atoms with single bonds. Hydrogen and fluorine sit at the ends; the central atom is usually the least electronegative of the others.
3. **Complete the end atoms** (not hydrogen) with lone pairs, then put any electrons left over on the central atom.
4. **Repair the central atom.** If it has fewer than eight electrons, turn lone pairs of neighbouring atoms into bonding pairs.
5. **Recount.** The drawing must contain exactly $A$ electrons.

A short argument tells in advance how many bonds to expect. Let $N$ be the number of electrons needed to fill all the shells separately: eight for each atom, two for each hydrogen. If every shell is full, adding up the electrons seen by each atom gives $N$. In that sum the lone pairs are counted once, but the $B$ bonding pairs are counted twice, once for each partner. The sum therefore exceeds the true number $A$ by $2B$:

$$
N = A + 2B \quad\Rightarrow\quad B = \frac{N - A}{2}
$$

The number of lone pairs is then $(A - 2B)/2$. The formula assumes that every atom reaches its octet and every bond is an ordinary shared pair, so a nonsensical answer is a warning that the octet rule cannot hold.

## Worked example: ethanenitrile

Ethanenitrile (acetonitrile), $\mathrm{CH_3CN}$, has the skeleton $\mathrm{H_3C{-}C{-}N}$. The valence electrons are $3\times1 + 2\times4 + 5 = 16$, and the shells need $N = 3\times2 + 3\times8 = 30$. So

$$
B = \frac{30-16}{2} = 7, \qquad \text{lone pairs} = \frac{16 - 14}{2} = 1
$$

The skeleton contains five bonds: three C–H, one C–C and one C–N. The two missing ones must go between carbon and nitrogen, because the $\mathrm{CH_3}$ carbon already has four bonds. The result is a triple bond, $\mathrm{H_3C{-}C{\equiv}N}$, with one lone pair on nitrogen. The upper row of the figure reaches the same structure by moving electrons.

![Top: ethanenitrile built in three steps. The skeleton uses 10 of the 16 valence electrons; the other 6 complete nitrogen but leave the middle carbon with 4; turning two lone pairs into bonds gives both atoms 8. Bottom: nitrogen monoxide has 7 electrons around N, boron trifluoride 6 around B, and the dichloroiodate ion 10 around I. Lines are shared pairs, dots are unshared electrons.](../../../figures/general-chemistry/chemical-bonding/lewis-structure-steps.svg)

**What the method cannot decide.** Take $\mathrm{C_2H_6O}$: $A = 8 + 6 + 6 = 20$ and $N = 36$, so $B = 8$. Both ethanol, $\mathrm{CH_3CH_2OH}$, and methoxymethane, $\mathrm{CH_3OCH_3}$, have eight bonds and full shells. They are different substances, and only experiment tells which one is in the bottle. The count gives the number of bonds, not the order in which atoms are connected.

## Check against bond lengths and energies

If a double bond really is two shared pairs, it should hold the atoms more tightly than a single bond. Average values confirm it:

| Bond | Length / pm | Energy / (kJ/mol) |
|---|---|---|
| C–C | 154 | 345 |
| C=C | 134 | 611 |
| C≡C | 120 | 837 |

Between the same two elements, a higher bond order goes with a shorter and stronger bond. The energy is not simply proportional to the order, though. For carbon the triple bond is worth about $2.4$ single bonds; for nitrogen, with $160\unit{kJ/mol}$ for N–N and $946\unit{kJ/mol}$ for N≡N, it is worth almost six. The lines of a Lewis structure count pairs, not units of energy.

## When the octet rule fails

The lower row of the figure shows the three kinds of exception. The counting formula gives an impossible answer for the first and the third, but not for the second.

- **Odd number of electrons.** Nitrogen monoxide, $\mathrm{NO}$, has $5 + 6 = 11$ valence electrons. The formula gives $B = (16-11)/2 = 2.5$: no arrangement of pairs can fill both shells. The usual drawing has a double bond and seven electrons on nitrogen. Species with unpaired electrons are called **radicals**.
- **Too few electrons.** In $\mathrm{BF_3}$, $A = 24$ and $N = 32$ give $B = 4$, a structure with one B=F double bond. Measured lengths are closer to single bonds, and the molecule readily accepts a lone pair from ammonia, so it is usually drawn with three single bonds and six electrons on boron. The bonds are slightly shorter than normal single bonds, a hint that the double-bonded drawing is not entirely wrong.
- **More than eight around the centre.** The ion $\mathrm{ICl_2^-}$ has $A = 3\times7 + 1 = 22$, so $B = (24-22)/2 = 1$, but two bonds are needed to hold three atoms. Completing the chlorine atoms uses $4 + 12 = 16$ electrons and leaves three lone pairs on iodine, which ends with ten. Such **hypervalent** species, like $\mathrm{PCl_5}$ and $\mathrm{SF_6}$, have a central atom from the third period or below.

Many textbooks explain the last case with empty $d$ orbitals that take the extra electrons. Calculations assign those orbitals only a small part. The larger size of the central atom, strongly polar bonds, and electron pairs spread over three atoms account better for these molecules. The structure with ten or twelve electrons remains a useful way of counting.

## Common mistakes

- **Forgetting the charge of an ion.** $\mathrm{ClO_3^-}$ has $7 + 18 + 1 = 26$ valence electrons, not 25.
- **Changing the number of electrons to complete an octet.** Electrons can be moved, never added.
- **Halving the bonding pairs in the octet count.** Both electrons count for both atoms here. They are split in half only for the *formal charge*, a different calculation.
- **Reading geometry from the drawing.** Lewis structures are flat diagrams; an angle on paper means nothing.
- **Trusting one drawing in every case.** When electrons are spread over several bonds, one structure is not enough. And for $\mathrm{O_2}$ the obvious structure, a double bond with all electrons paired, disagrees with experiment, which finds two unpaired electrons.

## Connections

This page uses the valence electrons of the elements and their electronegativity. *Formal charge and resonance* compares alternative structures for the same molecule. *VSEPR theory* turns the count of electron pairs into a three-dimensional shape, and *valence bond theory* describes the shared pair with orbitals. The paramagnetism of oxygen is explained by the *molecular orbitals of diatomic molecules*. *Bond enthalpies* puts the energies used here to work, and *Lewis acids and bases* builds on the lone pairs and the electron-poor atoms found in these drawings.
