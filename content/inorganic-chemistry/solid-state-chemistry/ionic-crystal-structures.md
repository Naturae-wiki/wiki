---
id: inorganic-chemistry/solid-state-chemistry/ionic-crystal-structures
title: "Ionic crystal structures"
summary: "The rock salt, caesium chloride, zinc blende and fluorite structures, coordination numbers, and the radius-ratio rule with its limits."
prerequisites: [general-chemistry/chemical-bonding/ionic-bonding, condensed-matter-physics/crystal-structure/crystal-lattices]
tags: [solid-state-chemistry, crystal-structure, coordination-number, radius-ratio, ionic-crystals]
aliases: ["strutture dei cristalli ionici", "regola del rapporto dei raggi"]
references:
  - title: "Chemistry 2e, Lattice Structures in Crystalline Solids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68773/index.cnxml"
    license: "CC-BY-4.0"
    note: "Holes in close-packed arrays, the four structures with their unit-cell contents, antifluorite examples, radii of Na, Cs and Cl ions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Pour marbles of two sizes into a box, give the large ones a negative charge and the small ones a positive charge, and let them settle. Each ion wants as many opposite charges around it as possible, and as few like charges as possible. How many neighbours it gets is partly a matter of space: a small cation offers little room, and if too many anions crowd around it they touch one another before they touch the cation. The simple ionic structures are the few regular arrangements that solve this problem.

Four of them describe a surprising number of compounds, and they are named after typical representatives: rock salt, caesium chloride, zinc blende and fluorite. This page builds them, counts their ions and tests a famous rule for predicting which one a compound chooses.

## Coordination number and formula

The **coordination number** of an ion is the number of nearest neighbours of opposite charge. A structure is often labelled with two numbers, that of the cation first: in rock salt, $6{:}6$.

The two numbers are tied to the formula. In $\mathrm{M}_a\mathrm{X}_b$ let the cation have $C_+$ anion neighbours and the anion $C_-$ cation neighbours. Count the contacts per formula unit from both sides: from the cations there are $a\,C_+$, from the anions $b\,C_-$, and they are the same contacts, so

$$
a\,C_+ = b\,C_- .
$$

If the formula is $\mathrm{MX}$ the numbers are equal. In $\mathrm{CaF_2}$ calcium has twice as many neighbours as fluoride.

## Building the structures from an array of spheres

A good way to see three of the four is to start from one kind of ion on a face-centred cubic (fcc) [lattice](../../condensed-matter-physics/crystal-structure/crystal-lattices.md) and put the other in the gaps. Such an array has two kinds of gap, or *holes*:

- **octahedral holes**, surrounded by six spheres, one hole for each sphere;
- **tetrahedral holes**, surrounded by four spheres, two holes for each sphere.

In the cubic cell of side $a$ there are four spheres, hence four octahedral holes (at the centre and the edge midpoints) and eight tetrahedral holes (at the centres of the eight small cubes of side $a/2$).

**Rock salt, NaCl.** Chloride ions form the fcc array and sodium ions fill all the octahedral holes. Coordination is $6{:}6$. The cell contains four $\mathrm{Na^+}$ and four $\mathrm{Cl^-}$, and the nearest distance is $r_0 = a/2$. Most alkali halides and many oxides, among them $\mathrm{MgO}$ and $\mathrm{NiO}$, have this structure.

**Zinc blende, ZnS.** Sulfur forms the fcc array and zinc fills every second tetrahedral hole. Coordination is $4{:}4$, and $r_0 = \sqrt3\,a/4$, a quarter of the body diagonal. Replace both atoms by carbon and the result is the diamond structure.

**Fluorite, CaF₂.** Now the *cations* form the fcc array and fluoride fills all eight tetrahedral holes. Each fluoride has four calcium neighbours, each calcium eight fluorides: coordination $8{:}4$, four formula units in the cell. Exchanging the roles gives **antifluorite**, with cations in all the tetrahedral holes of an anion array, as in $\mathrm{Na_2O}$ and $\mathrm{Li_2O}$.

**Caesium chloride, CsCl.** This one starts from a simple cubic array of chloride, with a caesium ion at the centre of each cube. Coordination is $8{:}8$, the cell contains one ion of each kind, and $r_0 = \sqrt3\,a/2$. It is often called body-centred cubic, wrongly: the centre and the corners are occupied by different ions. The lattice is simple cubic, with a basis of two ions.

![Top: unit cells of rock salt, caesium chloride, zinc blende and fluorite, with lines drawn from some ions to their nearest neighbours. Bottom: electrostatic energy against radius ratio for hard spheres, with coordination numbers in brackets. Each curve is flat while the anions touch one another, then falls. Zinc blende is best at small ratios, rock salt in the middle, caesium chloride above about 0.72 but only by 0.9 per cent.](../../../figures/inorganic-chemistry/solid-state-chemistry/ionic-structures-and-radius-ratio.svg)

## The radius-ratio rule and where its numbers come from

Treat ions as hard spheres with radii $r_+$ and $r_-$, the cation being the smaller. The argument has two parts: more neighbours give more attraction, but a cation too small for its hole would "rattle", with the anions touching each other and not the cation. The limit for each structure is the ratio at which both contacts exist at once.

**Octahedral.** In the plane through the cation and four of its anions, the anions sit at the corners of a square. If they touch, the side of the square is $2r_-$. If they also touch the cation, half the diagonal is $r_++r_-$. The diagonal of a square is $\sqrt2$ times its side:

$$
2(r_++r_-) = \sqrt2\cdot 2r_- \quad\Rightarrow\quad \frac{r_+}{r_-} = \sqrt2-1 = 0.414 .
$$

**Cubic.** The anions form a cube of side $2r_-$, and the body diagonal, $\sqrt3$ times the side, equals $2(r_++r_-)$. So $r_+/r_- = \sqrt3-1 = 0.732$.

**Tetrahedral.** Put the four anions on alternate corners of a cube of side $s$. They touch along a face diagonal, $\sqrt2\,s = 2r_-$. The cation at the centre touches them along half the body diagonal, $\tfrac{\sqrt3}{2}s = r_++r_-$. Dividing, $(r_++r_-)/r_- = \sqrt{3/2}$, and the limit is $0.225$.

The **radius-ratio rule** predicts the largest coordination number that still allows contact:

| $r_+/r_-$ | Coordination of the smaller ion | Structure for MX |
|---|---|---|
| $0.225$ to $0.414$ | 4 | zinc blende |
| $0.414$ to $0.732$ | 6 | rock salt |
| $0.732$ to $1$ | 8 | caesium chloride |

If the anion is the smaller ion, the inverse ratio is used.

## Testing the rule

Take the radii usually tabulated for coordination number six, $102\unit{pm}$ for $\mathrm{Na^+}$ and $181\unit{pm}$ for $\mathrm{Cl^-}$. The ratio is $0.56$: rock salt, correct. For $\mathrm{Cs^+}$, $167\unit{pm}$, the ratio with chloride is $0.92$: coordination eight, correct. For zinc sulfide $60/184 = 0.33$: four, correct again. So far the rule looks excellent.

Now test it without choosing the examples. The five alkali metals from lithium to caesium and the four halogens from fluorine to iodine give twenty salts. At ordinary conditions seventeen have the rock salt structure and three ($\mathrm{CsCl}$, $\mathrm{CsBr}$, $\mathrm{CsI}$) that of caesium chloride. With the same set of radii the rule is right for eleven of the twenty. It fails at both ends:

- $\mathrm{LiI}$ has $76/220 = 0.35$ and "should" have four neighbours, but it has six;
- $\mathrm{KCl}$, with $138/181 = 0.76$, and $\mathrm{RbCl}$, with $0.84$, "should" have eight, but they too have six.

**Why it fails.** The lower part of the figure shows the electrostatic energy itself. For contact between cation and anion it is proportional to $M/(r_++r_-)$, with $M$ the Madelung constant: $1.638$ for zinc blende, $1.748$ for rock salt and $1.763$ for caesium chloride. Once anions touch, the distance cannot shrink further and the energy stays constant. Two lessons follow.

1. Where ions are in contact, going from six to eight neighbours gains only $0.9\%$. A real ion is not a hard sphere, and eight neighbours repel a little more than six, so $r_0$ becomes slightly longer, enough to cancel the gain.
2. Zinc blende keeps the lead beyond its geometrical limit, up to a ratio of about $0.33$ and not $0.225$, because rock salt is held apart by its anions. The thresholds of geometry are not the thresholds of energy.

With differences so small, everything the model omits becomes important: dispersion forces, which favour many neighbours and help caesium chloride, and covalent bonding, which favours four directed bonds and helps zinc sulfide. The choice also depends on conditions. Under high pressure several rock salt halides change to the denser caesium chloride structure, and caesium chloride itself changes to that of rock salt when strongly heated.

## Worked example: density as a test of structure

A structure can be checked with a balance. If a cell of volume $a^3$ contains $Z$ formula units of molar mass $M_\mathrm{m}$, the density is

$$
\rho = \frac{Z M_\mathrm{m}}{N_\mathrm{A}a^3} .
$$

**Sodium chloride.** With $r_0 = 102+181 = 283\unit{pm}$, rock salt has $a = 2r_0 = 566\unit{pm}$ and $Z=4$:

$$
\rho = \frac{4\times58.44\unit{g/mol}}{6.022\times10^{23}\unit{mol^{-1}}\times(5.66\times10^{-8}\unit{cm})^3} = 2.14\unit{g/cm^3} .
$$

The measured density is about $2.17\unit{g/cm^3}$. Had we assumed the caesium chloride structure with the same distance, $a = 2r_0/\sqrt3 = 327\unit{pm}$ and $Z=1$ would give $2.78\unit{g/cm^3}$, clearly wrong.

**Caesium chloride.** The radius of $\mathrm{Cs^+}$ with eight neighbours is larger, $174\unit{pm}$. Then $r_0 = 355\unit{pm}$, $a = 2r_0/\sqrt3 = 410\unit{pm}$, $Z=1$, and with $168.36\unit{g/mol}$ the density is $4.06\unit{g/cm^3}$, against a measured value of about $3.99$. The agreement within $2\%$ confirms both structures, and shows the accuracy to expect from tabulated radii.

## Common mistakes and limits

- **Counting ions without sharing them.** In the rock salt cell the edge midpoints count $\tfrac14$ and the centre $1$: $12\times\tfrac14+1 = 4$.
- **Taking a drawing literally.** Structures are drawn with small, separate spheres to make them visible; in the model the ions touch.
- **Treating ionic radii as fixed.** They depend on the coordination number and on the convention used to divide $r_0$ between the two ions. Do not mix tables.
- **Using the radius ratio as a law.** It is a guide to what fits. It is most useful for understanding why very small cations have few neighbours.
- **Calling every compound with these structures ionic.** Zinc sulfide and many semiconductors with the zinc blende structure have largely covalent bonds.
- **Expecting only four structures.** Zinc sulfide also has a hexagonal form, wurtzite, with the same $4{:}4$ coordination, and other formulas such as $\mathrm{TiO_2}$ and $\mathrm{Al_2O_3}$ need other arrangements.

## Connections

The page gives a chemical content to the lattices and bases of [crystal lattices](../../condensed-matter-physics/crystal-structure/crystal-lattices.md), and shows where the Madelung constants used in [ionic bonding](../../general-chemistry/chemical-bonding/ionic-bonding.md) belong. *Lattice energy and the Born-Haber cycle* turns these constants into energies. The zinc blende arrangement returns, with one kind of atom, in the *allotropes of carbon*, and tetrahedra sharing corners in *silicates and glass*. The structures themselves are measured by X-ray diffraction.
