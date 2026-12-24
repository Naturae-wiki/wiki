---
id: general-chemistry/atoms-and-amounts/chemical-formulas-and-nomenclature
title: "Chemical formulas and nomenclature"
summary: "How formulas encode composition, and the systematic names of ionic compounds, molecular compounds, acids and common polyatomic ions."
prerequisites: [general-chemistry/atoms-and-amounts/atoms-elements-and-isotopes]
tags: [general-chemistry, chemical-formulas, nomenclature, polyatomic-ions, oxoacids]
aliases: [formule chimiche e nomenclatura, nomenclatura chimica, nomenclatura inorganica]
references:
  - title: "Chemistry 2e, Chemical Nomenclature"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68698/index.cnxml"
    license: "CC-BY-4.0"
    note: "Rules for ionic compounds, Roman numerals, hydrates, Greek prefixes, binary acids and oxyacids."
  - title: "Chemistry 2e, Ionic and Molecular Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68696/index.cnxml"
    license: "CC-BY-4.0"
    note: "Common ion charges, table of polyatomic ions, charge balance, formula of sodium oxalate, aluminium chloride as an exception."
  - title: "Chemistry 2e, Chemical Formulas"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68693/index.cnxml"
    license: "CC-BY-4.0"
    note: "Meaning of molecular, empirical and structural formulas, subscripts and coefficients, isomers."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A chemical formula is a compact inventory: it lists which elements a substance contains and in what numbers. A systematic name carries the same information in words. The two should be interchangeable, so that anyone who reads "iron(III) sulfate" can write $\mathrm{Fe_2(SO_4)_3}$ without ever having seen the substance, and the other way round.

The rules look like a long list until one sees what they are for. A name only has to say what cannot be worked out. In a compound made of ions the charges fix the proportions, so naming the ions is enough. In a compound made of molecules nothing fixes the proportions in the same way, so the name must count the atoms. Most of this page follows from that difference.

## Reading a formula

A **subscript** gives the number of atoms of the element before it; one is left out. Brackets group atoms that act as a unit, and the subscript after them multiplies everything inside. A **coefficient** in front multiplies the whole formula: $\mathrm{2H_2}$ means two separate molecules with two atoms each, while $\mathrm{H_4}$ would be one molecule with four. A superscript on the right is the electric charge of the whole unit, in multiples of the elementary charge. So $\mathrm{Ca_3(PO_4)_2}$ contains three calcium, two phosphorus and $2\times4 = 8$ oxygen atoms.

What the formula describes depends on the structure of the substance.

- A **molecular formula** gives the actual number of atoms in one molecule: $\mathrm{H_2O_2}$ for hydrogen peroxide.
- An **empirical formula** gives only the simplest whole-number ratio: $\mathrm{HO}$ for the same compound.
- A **structural formula** shows in addition which atoms are bonded to each other.

An ionic solid such as sodium chloride contains no molecules, only a repeating array of ions. Its formula, $\mathrm{NaCl}$, is the ratio of the ions, and the group of ions it lists is called a **formula unit**. This is usually an empirical formula, but polyatomic ions are not broken up to simplify it: sodium ethanedioate (oxalate) is written $\mathrm{Na_2C_2O_4}$, because it contains $\mathrm{C_2O_4^{2-}}$ ions, and not $\mathrm{NaCO_2}$.

A formula does not identify a substance completely. Ethanol and methoxymethane are both $\mathrm{C_2H_6O}$, with atoms connected differently; such compounds are **isomers**.

## Ions and their charges

Which charge an ion carries can often be read from the periodic table. Metals of groups 1 and 2 form cations $1+$ and $2+$; aluminium forms $\mathrm{Al^{3+}}$. Non-metals of groups 17 and 16 usually form anions $1-$ and $2-$, and nitrogen in group 15 forms $\mathrm{N^{3-}}$. Most transition metals, and some others such as tin and lead, form cations of more than one charge, for instance $\mathrm{Fe^{2+}}$ and $\mathrm{Fe^{3+}}$.

A cation keeps the name of its metal. A monatomic anion takes the root of the element with the ending **-ide**: chloride $\mathrm{Cl^-}$, oxide $\mathrm{O^{2-}}$, sulfide $\mathrm{S^{2-}}$, nitride $\mathrm{N^{3-}}$.

**Polyatomic ions** are groups of bonded atoms with an overall charge. The common ones have to be learned.

| Ion | Name | Ion | Name |
|---|---|---|---|
| $\mathrm{NH_4^+}$ | ammonium | $\mathrm{SO_4^{2-}}$ | sulfate |
| $\mathrm{OH^-}$ | hydroxide | $\mathrm{SO_3^{2-}}$ | sulfite |
| $\mathrm{NO_3^-}$ | nitrate | $\mathrm{PO_4^{3-}}$ | phosphate |
| $\mathrm{NO_2^-}$ | nitrite | $\mathrm{CO_3^{2-}}$ | carbonate |
| $\mathrm{CH_3COO^-}$ | ethanoate (acetate) | $\mathrm{HCO_3^-}$ | hydrogencarbonate |
| $\mathrm{MnO_4^-}$ | permanganate | $\mathrm{Cr_2O_7^{2-}}$ | dichromate |

The endings carry a pattern. When an element forms two ions with oxygen, **-ate** is the one with more oxygen and **-ite** the one with less. Chlorine forms four, so two prefixes are added: perchlorate $\mathrm{ClO_4^-}$, chlorate $\mathrm{ClO_3^-}$, chlorite $\mathrm{ClO_2^-}$, hypochlorite $\mathrm{ClO^-}$. The ending says "more" or "less", not how many: nitrate has three oxygen atoms and sulfate four.

## From ions to the formula: charge balance

Bulk matter is neutral. Let the cation have charge $+z_+$ and the anion $-z_-$, in units of the elementary charge, and let the formula contain $x$ cations and $y$ anions. Neutrality requires

$$
x\,z_+ - y\,z_- = 0 \quad\Longrightarrow\quad \frac{x}{y} = \frac{z_-}{z_+} .
$$

The smallest whole numbers with this ratio are found by dividing both charges by their greatest common divisor $g$:

$$
x = \frac{z_-}{g}, \qquad y = \frac{z_+}{g} .
$$

For $\mathrm{Al^{3+}}$ and $\mathrm{O^{2-}}$, $g = 1$, so $x = 2$ and $y = 3$: $\mathrm{Al_2O_3}$, with charge $2(+3) + 3(-2) = 0$. For $\mathrm{Ca^{2+}}$ and $\mathrm{O^{2-}}$, $g = 2$ and $x = y = 1$: $\mathrm{CaO}$, not $\mathrm{Ca_2O_2}$. The popular rule "swap the charges and write them as subscripts" is this formula without the division by $g$, which is why it fails when the charges have a common factor.

## Three systems of names

![Decision tree. A compound made of ions is named as cation plus anion, with a Roman numeral if the metal can have more than one charge, as in iron(III) chloride. A compound not made of ions is named with counting prefixes, as in dinitrogen pentoxide, or as an acid if it is an acid dissolved in water, as in nitric acid.](../../../figures/general-chemistry/atoms-and-amounts/naming-decision-tree.svg)

**Ionic compounds** are named cation first, then anion, with no counting: $\mathrm{MgCl_2}$ is magnesium chloride, since $\mathrm{Mg^{2+}}$ and $\mathrm{Cl^-}$ leave no other possibility. If the metal can have several charges, its charge is given by a Roman numeral in brackets: $\mathrm{FeCl_2}$ is iron(II) chloride and $\mathrm{FeCl_3}$ iron(III) chloride. Older names, ferrous and ferric, mark the lower and the higher charge. Water held in the crystal in a fixed ratio is added after a dot and named with a prefix: $\mathrm{CuSO_4\cdot5H_2O}$ is copper(II) sulfate pentahydrate.

**Molecular compounds of two non-metals** use the prefixes *mono-, di-, tri-, tetra-, penta-, hexa-, hepta-, octa-, nona-, deca-*. The second element takes *-ide*, and *mono-* is dropped for the first. Thus $\mathrm{CO}$ is carbon monoxide, $\mathrm{CO_2}$ carbon dioxide, $\mathrm{SF_6}$ sulfur hexafluoride and $\mathrm{N_2O_5}$ dinitrogen pentoxide. A few old names are kept: water, ammonia.

**Acids** are named from the anion left when hydrogen ions are removed.

| Anion ending | Acid | Example |
|---|---|---|
| -ide | hydro…ic acid | chloride, $\mathrm{HCl(aq)}$: hydrochloric acid |
| -ate | …ic acid | nitrate, $\mathrm{HNO_3}$: nitric acid |
| -ite | …ous acid | nitrite, $\mathrm{HNO_2}$: nitrous acid |

The number of hydrogen ions follows from the charge: phosphate, $\mathrm{PO_4^{3-}}$, needs three, so phosphoric acid is $\mathrm{H_3PO_4}$. The "hydro…ic" names refer to solutions in water; the pure gas $\mathrm{HCl}$ is hydrogen chloride.

## Worked examples

**From formula to name.** Take $\mathrm{Fe_2(SO_4)_3}$. The anion is sulfate, charge $-2$, and there are three, for a total of $-6$. The two iron ions must supply $+6$, so each is $\mathrm{Fe^{3+}}$. The name is iron(III) sulfate. The numeral is the charge of the ion, not the subscript of iron.

**From name to formula.** Ammonium carbonate is made of $\mathrm{NH_4^+}$ and $\mathrm{CO_3^{2-}}$. Here $z_+ = 1$, $z_- = 2$ and $g = 1$, so $x = 2$, $y = 1$: $\mathrm{(NH_4)_2CO_3}$. The brackets are needed, because $\mathrm{NH_{42}}$ would mean forty-two hydrogen atoms.

**Same subscripts, different systems.** $\mathrm{Al_2O_3}$ is a compound of a metal and is named aluminium oxide. $\mathrm{N_2O_3}$ contains two non-metals and is named dinitrogen trioxide. The first name needs no numbers, since the charges give them; the second would be ambiguous without them, because nitrogen also forms $\mathrm{NO}$, $\mathrm{NO_2}$ and others.

A check that always applies to an ionic formula is to add up the charges: any total other than zero means a wrong subscript or a wrong ion.

## Common mistakes and limits

- **Prefixes in ionic names.** "Magnesium dichloride" is understood, but the *di-* is redundant and by this system not used.
- **Leaving out the Roman numeral.** "Copper oxide" could be $\mathrm{Cu_2O}$ or $\mathrm{CuO}$.
- **Mixing up sulfide, sulfite and sulfate.** One letter separates $\mathrm{S^{2-}}$, $\mathrm{SO_3^{2-}}$ and $\mathrm{SO_4^{2-}}$, three different ions.
- **Changing a subscript to balance something.** $\mathrm{H_2O}$ and $\mathrm{H_2O_2}$ are different substances.
- **Capital letters.** $\mathrm{Co}$ is cobalt, $\mathrm{CO}$ carbon monoxide.

"Metal with non-metal means ionic" is a guide with exceptions: aluminium chloride has a metal, yet its bonds have strong covalent character. The question matters for the bonding, less for the name. Likewise, a Roman numeral gives a real ionic charge only in simple salts. In a species such as permanganate it would be a formal number, the subject of *oxidation numbers*. Organic molecules and metal complexes have systems of their own.

## Connections

The ions used here were introduced in [atoms, elements and isotopes](atoms-elements-and-isotopes.md). *Empirical and molecular formulas* shows how a formula is found from measured masses, *chemical equations* uses formulas to express the conservation of atoms and charge, and *valence electrons and electron configurations* explains the ionic charges taken here as facts.
