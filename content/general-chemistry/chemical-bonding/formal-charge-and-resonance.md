---
id: general-chemistry/chemical-bonding/formal-charge-and-resonance
title: "Formal charge and resonance"
summary: "How formal charges rank alternative Lewis structures, and how several structures together describe delocalised electrons."
prerequisites: [general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures]
tags: [formal-charge, resonance, delocalisation, lewis-structures, bond-order]
aliases: ["Carica formale", "Risonanza", "Strutture limite di risonanza"]
references:
  - title: "Chemistry 2e, Formal Charges and Resonance"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68740/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of formal charge, guidelines for ranking structures, resonance forms and hybrid, equal bonds in nitrite and carbonate."
  - title: "Resonance (chemistry)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Resonance_(chemistry)"
    license: "CC-BY-SA-4.0"
    note: "Bond lengths in nitrite (125 pm) and benzene (139 pm), resonance energy of benzene, rules for contributing forms."
  - title: "Hypervalent molecule"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hypervalent_molecule"
    license: "CC-BY-SA-4.0"
    note: "Sulfate described as not truly hypervalent, because strongly ionic bonding withdraws electrons from sulfur."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The rules for drawing [Lewis structures](covalent-bonding-and-lewis-structures.md) often allow more than one answer. Sometimes one of the drawings is clearly better than the others, and we need a way to pick it. Sometimes two or three drawings are equally good, and then the interesting conclusion is that none of them is right on its own.

**Formal charge** deals with the first situation. It asks a simple bookkeeping question: if every bond were split exactly in half, how many electrons would each atom have gained or lost compared with the free atom? Structures that ask atoms to gain or lose little are usually the better ones. **Resonance** deals with the second. When the electrons are spread over more bonds than one drawing can show, we use several drawings together and read the molecule as their combination.

## Definition of formal charge

For an atom in a Lewis structure, let $V$ be the number of valence electrons of the free neutral atom, $L$ the number of electrons in its lone pairs (or unpaired), and $B$ the number of bonds it forms, counting a double bond as two and a triple bond as three. Each bond contains two electrons and the atom is given one of them, so it owns $L + B$ electrons. Its formal charge, in units of the elementary charge, is

$$
F = V - L - B
$$

The formal charges of all atoms must add up to the total charge $q$ of the species. To see why, sum over the atoms. Each bond appears in the count of two atoms, so $\sum B = 2N_\text{bonds}$, and

$$
\sum F = \sum V - \left(\sum L + 2N_\text{bonds}\right)
$$

The bracket is the number of electrons in the drawing, and $\sum V$ minus the number of electrons present is by definition $q$. If your formal charges do not add up to the charge of the ion, an electron has been lost or invented.

A pattern worth remembering follows from the formula. Nitrogen with three bonds and one lone pair has $F = 5-2-3 = 0$; with four bonds it has $+1$, as in $\mathrm{NH_4^+}$. Oxygen has $0$ with two bonds and two lone pairs, $-1$ with one bond and three lone pairs, $+1$ with three bonds and one lone pair, as in $\mathrm{H_3O^+}$.

## Ranking structures: the cyanate ion

Among structures that obey the octet rule, prefer in this order:

1. those with the smallest formal charges, ideally all zero;
2. those without charges of the same sign on neighbouring atoms;
3. those with negative charge on the more [electronegative](../atoms-and-amounts/electronegativity.md) atom and positive charge on the less electronegative one.

The cyanate ion $\mathrm{OCN^-}$ has $6+4+5+1 = 16$ valence electrons. Three atoms with full octets would need 24, so there are $(24-16)/2 = 4$ bonds and four lone pairs. The four bonds can be shared out in three ways:

| | Structure | $F$ on N | $F$ on C | $F$ on O |
|---|---|---|---|---|
| A | N≡C–O | $5-2-3 = 0$ | $4-0-4 = 0$ | $6-6-1 = -1$ |
| B | N=C=O | $5-4-2 = -1$ | $0$ | $6-4-2 = 0$ |
| C | N–C≡O | $5-6-1 = -2$ | $0$ | $6-2-3 = +1$ |

Structure C is poor: it has the largest charges, and puts a positive one on oxygen, the most electronegative of the three atoms. A and B both have a single charge of $-1$. Oxygen is more electronegative than nitrogen, so A is ranked first. B is close behind, and both matter for the real ion.

Formal charges also help to choose the skeleton. With nitrogen in the middle, the best octet structure would be $\mathrm{C{\equiv}N{-}O}$ with charges $-1$, $+1$ and $-1$: three charged atoms instead of one, and a negative charge on carbon. This agrees with the arrangement of the cyanate ion, which has carbon at the centre.

![Top: three octet structures of the cyanate ion with the formal charge under each atom. A has minus one on oxygen, B has minus one on nitrogen, C has minus two on nitrogen and plus one on oxygen. Bottom: the two resonance forms of the ethanoate ion, related by moving two electron pairs (curved arrows), and the hybrid with two equal carbon-oxygen bonds of order one and a half and half a negative charge on each oxygen.](../../../figures/general-chemistry/chemical-bonding/formal-charges-and-resonance-forms.svg)

## Resonance: when one drawing is not enough

The nitrite ion $\mathrm{NO_2^-}$ has 18 valence electrons and an octet structure with one N=O bond, one N–O bond and a lone pair on nitrogen. That drawing predicts a short bond and a long one. Measurements find two identical bonds of $125\unit{pm}$. Nothing in the ion distinguishes the two oxygen atoms, so there is a second structure, just as good, with the double bond on the other side.

The way out is to use both. If several Lewis structures can be drawn for the same arrangement of atoms, the actual distribution of electrons is a combination of them, the **resonance hybrid**. The single drawings are **resonance forms**, joined by a double-headed arrow $\leftrightarrow$. That arrow is not the $\rightleftharpoons$ of an equilibrium: the ion does not switch between the forms. It has one structure all the time, and it is our notation, with its lines standing for whole pairs between two atoms, that cannot show it in one picture. Electrons spread over three or more atoms in this way are called **delocalised**.

Valid resonance forms obey three conditions:

- the nuclei stay where they are; only lone pairs and electrons in multiple bonds are redistributed;
- all forms have the same number of electrons, and so the same total charge;
- all forms have the same number of unpaired electrons.

The forms need not contribute equally. Those ranked higher by formal charge count more; equivalent forms count the same.

## Bond order and charge by averaging

With $n$ equivalent forms, properties of the hybrid are estimated by the average. In the ethanoate ion $\mathrm{CH_3COO^-}$ (figure, lower part) each C–O bond is double in one form and single in the other, so its order is $(2+1)/2 = 1.5$, and each oxygen has a charge of $(0-1)/2 = -\tfrac12$.

**Worked example: nitrate.** $\mathrm{NO_3^-}$ has $5 + 18 + 1 = 24$ valence electrons and needs $32$, hence $(32-24)/2 = 4$ bonds over three N–O links. One link is double, and it can be any of the three, so there are three equivalent forms. Then

$$
\text{bond order} = \frac{2+1+1}{3} = \frac43, \qquad F_\mathrm{N} = 5 - 0 - 4 = +1, \qquad F_\mathrm{O} = \frac{0-1-1}{3} = -\frac23
$$

Check: $+1 + 3\times(-\tfrac23) = -1$, the charge of the ion. The three bonds must be equal, and their order lower than the $1.5$ of nitrite.

**Forms that are not equivalent.** In an amide, such as ethanamide $\mathrm{CH_3CONH_2}$, the main form has a C=O double bond and a lone pair on nitrogen, with no formal charges. A second form has $\mathrm{C{=}N}$ with $F = +1$ on nitrogen, and a single C–O bond with $F = -1$ on oxygen. The second counts less, because it separates charges, but enough to give the C–N bond some double-bond character. This makes it shorter than an ordinary C–N single bond and hard to twist, which has large consequences for the shape of proteins.

## Comparison with measured values

Benzene, $\mathrm{C_6H_6}$, has two equivalent forms with alternating single and double bonds, so every C–C bond should have order $1.5$. An average C–C single bond is $154\unit{pm}$ long and a double bond $133\unit{pm}$. All six bonds of benzene measure about $139\unit{pm}$: they are equal, and lie between the two values, as predicted.

Delocalisation also lowers the energy. Benzene is more stable, by about $150\unit{kJ/mol}$, than expected for a hypothetical ring with three fixed double bonds. This difference is called the **resonance energy**. It compares a real molecule with an imaginary one, so its value depends on how the reference is chosen.

## Common mistakes and limits

- **Taking formal charges for real charges.** In $\mathrm{NH_4^+}$ the formal $+1$ sits on nitrogen, yet nitrogen is more electronegative than hydrogen, and much of the positive charge is really on the hydrogen atoms. Carbon monoxide, $\mathrm{C{\equiv}O}$, has formal charges $-1$ on C and $+1$ on O, but its electrons are shared unevenly in favour of oxygen, and the two effects nearly cancel.
- **Confusing formal charge with oxidation number.** Formal charge splits each bond equally; the *oxidation number* gives both electrons to the more electronegative atom. For carbon in $\mathrm{CO}$ the first is $-1$ and the second $+2$. Real charges are described exactly by neither.
- **Moving atoms.** Two structures that differ in the position of a hydrogen atom are different molecules (tautomers), not resonance forms.
- **Pushing formal charges to zero at any price.** In $\mathrm{SO_4^{2-}}$ two S=O double bonds bring sulfur from $+2$ to $0$, but give it twelve electrons. Calculations suggest that the version with four single bonds and separated charges is closer to the real electron distribution. The ranking rules are guides, not laws.
- **Drawing five bonds on carbon, nitrogen or oxygen.** No resonance form may break the octet of a second-period atom by excess.

## Connections

The page extends the counting of electron pairs of Lewis structures. *VSEPR theory* can start from any one resonance form, since a single and a multiple bond count alike. *Valence bond theory* describes delocalised electrons through parallel $p$ orbitals. In *acid strength and molecular structure* the spreading of charge over several oxygen atoms explains why some acids are strong, *peptide bond* builds on the resonance of amides, and *aromaticity* asks when a ring of delocalised electrons is unusually stable.
