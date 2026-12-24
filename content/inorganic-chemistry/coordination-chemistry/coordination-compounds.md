---
id: inorganic-chemistry/coordination-chemistry/coordination-compounds
title: "Coordination compounds"
summary: "Metal ions surrounded by ligands, coordination number and geometry, denticity, and how to name complexes and count their charges."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases, general-chemistry/chemical-reactions/oxidation-numbers]
tags: [inorganic-chemistry, coordination-compounds, ligands, coordination-number, denticity, nomenclature]
aliases: ["Composti di coordinazione", "Complessi metallici", "Numero di coordinazione"]
references:
  - title: "Chemistry 2e, Coordination Chemistry of Transition Metals"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68843/index.cnxml"
    license: "CC-BY-4.0"
    note: "Coordination sphere, coordination number, denticity and chelates, geometries for each coordination number, rules for names."
  - title: "Coordination complex"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coordination_complex"
    license: "CC-BY-SA-4.0"
    note: "Current names of anionic ligands (chlorido, cyanido), bis and tris prefixes, geometries for coordination numbers 2 to 9."
  - title: "Alfred Werner"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Alfred_Werner"
    license: "CC-BY-SA-4.0"
    note: "Proposal of 1893, hexaamminecobalt(III) chloride, test with silver nitrate and conductivity."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Cobalt(III) chloride combines with ammonia in several fixed proportions, and the products are different substances with different colours. Two of them can be written $\mathrm{CoCl_3\cdot6NH_3}$ and $\mathrm{CoCl_3\cdot5NH_3}$. Dissolve one mole of each in water and add silver nitrate in the cold: the first gives three moles of silver chloride, the second only two. One chloride of the second compound has stopped behaving like a free chloride ion. It must be held somewhere.

In 1893 Alfred Werner proposed where. A metal ion gathers a definite number of partners directly around itself, in definite directions, and carries them along as a unit. The other ions are merely neighbours in the crystal and float away in water. The unit of metal and partners is a **complex**; a compound that contains one is a **coordination compound**. The picture to keep is a small body with its own shape and charge, not a loose heap of ions.

## Metal, ligands and coordination sphere

The bond between the metal and each partner is a [Lewis acid-base](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md) bond. The metal atom or ion, called the **central atom**, accepts electron pairs; a **ligand** is a molecule or ion that donates one or more pairs. The atom of the ligand that carries the shared pair is the **donor atom**: N in $\mathrm{NH_3}$, O in $\mathrm{H_2O}$, C in $\mathrm{CN^-}$.

The central atom and its ligands form the **coordination sphere**, written inside square brackets. Whatever stands outside is a **counter-ion**. The two cobalt compounds become

$$
\mathrm{[Co(NH_3)_6]Cl_3 \rightarrow [Co(NH_3)_6]^{3+} + 3\,Cl^-}
$$

$$
\mathrm{[CoCl(NH_3)_5]Cl_2 \rightarrow [CoCl(NH_3)_5]^{2+} + 2\,Cl^-}
$$

when they dissolve, which explains the silver chloride. A metal ion in water is normally a complex too: $\mathrm{Ni^{2+}(aq)}$ is mostly $\mathrm{[Ni(H_2O)_6]^{2+}}$, and what is called "forming a complex" in water is usually the replacement of water by another ligand.

## Counting: coordination number and charge

Two counts describe a complex. Let it contain $n_j$ ligands of type $j$, each with charge $q_j$ (in units of $e$) and attached through $\kappa_j$ donor atoms.

The **coordination number** is the number of donor atoms bonded to the metal,

$$
\mathrm{CN} = \sum_j n_j\,\kappa_j .
$$

The **charge** of the complex is the oxidation number $z$ of the metal plus the charges of the ligands,

$$
q = z + \sum_j n_j\,q_j .
$$

The second formula is the sum rule of [oxidation numbers](../../general-chemistry/chemical-reactions/oxidation-numbers.md), applied with each ligand kept whole and left with its electron pairs. That is a convention of counting. In the real complex the pairs are shared, and the metal carries much less charge than $z$ suggests.

Both numbers are pure integers and are independent of each other. In $\mathrm{[Fe(CN)_6]^{4-}}$ and $\mathrm{[Fe(CN)_6]^{3-}}$ the coordination number is 6, while $z$ is $-4+6=+2$ and $-3+6=+3$.

## Denticity and chelates

A ligand that binds through one donor atom is **monodentate**. Some ligands have two or more donor atoms placed so that they can reach the same metal. Their **denticity** is the number of donor atoms used, the $\kappa$ above. Common examples:

| Ligand | Symbol | Charge | Usual denticity | Donor atoms |
|---|---|---|---|---|
| ammonia, water, chloride | | $0,\,0,\,-1$ | 1 | N, O, Cl |
| ethane-1,2-diamine (ethylenediamine) | en | $0$ | 2 | N, N |
| oxalate, $\mathrm{C_2O_4^{2-}}$ | ox | $-2$ | 2 | O, O |
| ethylenediaminetetraacetate | $\mathrm{edta^{4-}}$ | $-4$ | up to 6 | 2 N, 4 O |

When a ligand grips the metal through two donor atoms, metal and ligand close a ring. The ligand is then called **chelating**, from the Greek word for claw, and the complex is a **chelate**. The ring formed by en has five members: the metal, two nitrogen atoms and two carbon atoms. Rings of five or six members are the most favourable, because they need little strain. Having two donor atoms is not enough to chelate. In $\mathrm{SCN^-}$ the ends point in opposite directions, so the ion binds one metal through S or through N, or else it bridges two metals.

## Shapes

![Six panels. Coordination number 2, linear: diamminesilver(I). Coordination number 4, tetrahedral: tetrachloridocobaltate(II), and square planar: tetrachloridoplatinate(II). Coordination number 5, trigonal bipyramidal: pentacarbonyliron(0). Coordination number 6, octahedral: hexaamminecobalt(III). Last panel: ethylenediamine closes a five-membered ring with a metal M. Wedges point toward the reader, hashed bonds away.](../../../figures/inorganic-chemistry/coordination-chemistry/coordination-geometries.svg)

**Coordination number 6** is the most common for ions of the first d series, almost always as an **octahedron**: six equivalent corners, with $90^\circ$ between neighbours and $180^\circ$ between opposite positions. The name counts the eight faces, not the ligands.

**Coordination number 4** comes in two shapes. The **tetrahedron** ($109.5^\circ$) keeps the ligands as far apart as possible and is favoured by large ligands and by ions without a strong electronic preference, such as $\mathrm{Zn^{2+}}$. The **square plane** is typical of $\mathrm{d^8}$ ions, especially $\mathrm{Pt^{2+}}$, $\mathrm{Pd^{2+}}$ and $\mathrm{Au^{3+}}$. **Coordination number 2** gives a straight line and is found for $\mathrm{d^{10}}$ ions such as $\mathrm{Ag^+}$ and $\mathrm{Au^+}$. **Coordination number 5** has two shapes, the trigonal bipyramid and the square pyramid, which differ little in energy. Large ions, among them those of the lanthanides, often reach 8 or 9.

What decides the number? Three things pull in different directions: a small, highly charged metal attracts donors strongly; large or negatively charged ligands repel each other; and the d electrons may prefer some directions. Cobalt(II) binds six water molecules but only four of the larger, charged chloride ions.

The familiar VSEPR rule fails here. It would count the non-bonding d electrons as lone pairs with a place in space, but $\mathrm{[Fe(CN)_6]^{4-}}$, with six d electrons, is as octahedral as a complex with none. How d electrons influence shape is a question for *Crystal field theory*.

## Names

The rules follow the IUPAC recommendations of 2005; older books write chloro and cyano for chlorido and cyanido.

1. The cation is named before the anion, as in any salt.
2. Inside the complex, ligands come first, in alphabetical order, then the metal.
3. Anionic ligands end in *-o*: chlorido, cyanido, hydroxido, oxalato. Neutral ligands keep their name, with four exceptions: **aqua** ($\mathrm{H_2O}$), **ammine** ($\mathrm{NH_3}$, with double m), **carbonyl** ($\mathrm{CO}$), **nitrosyl** ($\mathrm{NO}$).
4. The number of ligands is given by di, tri, tetra, penta, hexa, or by bis, tris, tetrakis when the ligand name is complicated or already contains such a prefix. These prefixes are ignored in the alphabetical order.
5. The oxidation number of the metal follows in Roman numerals. If the complex is an **anion**, the metal ends in *-ate*, often on the Latin root: ferrate, cuprate, argentate.

In formulas the metal is written first and the ligands follow in alphabetical order of their symbols.

## Worked example 1: from formula to name and back

**$\mathrm{[RuCl(NH_3)_5]Cl_2}$.** The two chlorides outside require a complex of charge $+2$. Inside there is one $\mathrm{Cl^-}$, so $+2 = z + 5\times0 + 1\times(-1)$ and $z=+3$. The coordination number is $5+1=6$. Ammine comes before chlorido: *pentaamminechloridoruthenium(III) chloride*.

**$\mathrm{K_3[Cr(C_2O_4)_3]}$.** The complex has charge $-3$, and three oxalates bring $-6$, hence $z=+3$. The coordination number is $3\times2=6$, not 3. The complex is an anion: *potassium tris(oxalato)chromate(III)*.

**Potassium aquapentachloridoferrate(III).** Iron is $+3$, five chlorides bring $-5$ and water $0$: the charge is $-2$, which needs two potassium ions. The formula is $\mathrm{K_2[FeCl_5(H_2O)]}$.

## Worked example 2: a formula from a precipitate

A sample of $0.500\unit{g}$ of a cobalt(III) compound of composition $\mathrm{CoCl_3\cdot4NH_3}$ is dissolved in cold water. An excess of silver nitrate quickly precipitates $0.307\unit{g}$ of $\mathrm{AgCl}$. What is the complex?

The molar mass is $58.93 + 3\times35.45 + 4\times17.03 = 233.4\unit{g/mol}$, so the sample contains $2.142\unit{mmol}$. The precipitate contains $0.307/143.32 = 2.142\unit{mmol}$ of chloride. Exactly one chloride per cobalt is free. The other two are in the coordination sphere with the four ammonia molecules, and the compound is $\mathrm{[CoCl_2(NH_3)_4]Cl}$, tetraamminedichloridocobalt(III) chloride.

**Check.** The coordination number is $4+2=6$, the same as in the two compounds of the introduction. The charge is $+3-2=+1$, balanced by one $\mathrm{Cl^-}$. The formula also predicts two ions per formula unit, so at equal concentration its solution should conduct less than those of $\mathrm{[Co(NH_3)_6]Cl_3}$, with four ions, and Werner's conductivity measurements used this second, independent argument.

The experiment works because cobalt(III) exchanges its ligands slowly. Given time or heat, water replaces the bound chloride and more silver chloride appears.

## Common mistakes and limits

- **Counting ligands instead of donor atoms.** $\mathrm{[Co(en)_3]^{3+}}$ has three ligands and coordination number 6.
- **Confusing the coordination number with the oxidation number.** The first counts bonds to donor atoms, the second is a charge count.
- **Writing "amine" for "ammine".** An amine is an organic molecule; $\mathrm{NH_3}$ as a ligand is ammine.
- **Taking every formula in brackets literally.** Solid $\mathrm{CuSO_4\cdot5H_2O}$ has only four water molecules bound to each copper; the fifth is held by hydrogen bonds. Structures must be measured.
- **Assuming that a double salt is a complex.** Alums such as $\mathrm{KAl(SO_4)_2\cdot12H_2O}$ give in water the ordinary reactions of potassium, aluminium and sulfate ions.
- **Unclear oxidation numbers.** Some ligands, NO for instance, can be counted in more than one way, and then the Roman numeral is partly a choice.

## Connections

The page extends [Lewis acids and bases](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md) to a centre that accepts several pairs. Fixed positions around the metal make *Isomerism in complexes* possible: the compound of example 2 exists in two forms of different colour. *Crystal field theory* explains what the ligands do to the d electrons, and *Stability constants and the chelate effect* measures how strongly they are held and why chelates win. *Ligand substitution reactions* takes up the slow exchange that made Werner's experiment possible.
