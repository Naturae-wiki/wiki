---
id: geology/minerals/crystal-systems-of-minerals
title: "Crystal systems and symmetry of minerals"
summary: "The seven crystal systems, point groups and crystal forms as they appear in minerals, and the link to the Bravais lattices."
prerequisites: [geology/minerals/what-is-a-mineral, condensed-matter-physics/crystal-structure/bravais-lattices]
tags: [crystal-systems, symmetry, point-groups, crystal-habit, mineralogy]
aliases: ["sistemi cristallini", "simmetria dei minerali", "classi cristalline"]
references:
  - title: "Crystal system"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Crystal_system
    license: CC-BY-SA-4.0
    note: "Checked: seven systems with their numbers of point groups, seven lattice systems, six families, trigonal against rhombohedral."
  - title: "Crystallographic point group"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Crystallographic_point_group
    license: CC-BY-SA-4.0
    note: "Checked: symbols and orders of the 32 groups, chiral and polar groups, derivations by Hessel (1830) and Gadolin (1867)."
  - title: "Crystal habit"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Crystal_habit
    license: CC-BY-SA-4.0
    note: "Checked: definition of habit, euhedral to anhedral terms, factors that change habit, pseudomorphs such as goethite after pyrite."
  - title: "Quartz"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Quartz
    license: CC-BY-SA-4.0
    note: "Checked: cell a = 4.9133 and c = 5.4053 angstroms, class 32, Steno's constant angles, piezoelectricity found by the Curie brothers in 1880."
  - title: "Calcite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Calcite
    license: CC-BY-SA-4.0
    note: "Checked: class, cell a = 4.9896 and c = 17.061 angstroms, cleavage rhombohedron with index (104) in the structural cell, over 1000 forms."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cube of salt, a six-sided prism of quartz and a twelve-sided crystal of garnet grew without anyone cutting them. Their flat faces are the outward sign of an ordered arrangement of atoms inside. In the seventeenth century Nicolas Steno noticed the first clue: quartz crystals may be long, short or lopsided, but the angles between corresponding faces are always the same. The sizes of the faces depend on how the crystal grew. The angles depend on its structure. So does symmetry, and symmetry is what we use to sort minerals into seven crystal systems and thirty-two classes.

## Symmetry operations and point groups

A **symmetry operation** moves a crystal so that all its face directions coincide with those it had before. For the outer shape, where one point stays fixed, the operations are:

- **rotation** by $360^\circ/n$ about an axis, with $n = 1, 2, 3, 4$ or $6$;
- **reflection** in a mirror plane, written $m$;
- **inversion** through the centre, written $\bar1$, which sends each face to a parallel one on the other side;
- **rotoinversion**, a rotation followed by inversion, written $\bar3$, $\bar4$, $\bar6$.

Fivefold axes are missing because no [lattice](../../condensed-matter-physics/crystal-structure/bravais-lattices.md) can repeat with them. The complete set of operations of a crystal is its **point group**, also called its **crystal class**. The number of operations is the *order* of the group. Combining the allowed operations in every consistent way gives exactly 32 groups; the counting is discussed under [point groups](../../algebra/group-theory/point-groups-and-space-groups.md). Johann Hessel derived them in 1830 from the possible shapes of crystals, long before atoms could be located.

The Hermann-Mauguin symbols list the main axes and mirrors. For instance $2/m$ is a twofold axis with a mirror perpendicular to it, and $m\bar3m$ is the full symmetry of a cube, with 48 operations.

## The seven systems

A crystal belongs to a **system** according to the symmetry it must at least have.

| System | Minimum symmetry | Classes | Minerals |
|---|---|---|---|
| Triclinic | none (rotations of order 1 only) | 2 | albite, kyanite |
| Monoclinic | one twofold axis or one mirror | 3 | gypsum, orthoclase, augite |
| Orthorhombic | three perpendicular directions with a twofold axis or mirror | 3 | olivine, aragonite |
| Tetragonal | one fourfold axis | 7 | zircon, rutile |
| Trigonal | one threefold axis | 5 | quartz, calcite, tourmaline |
| Hexagonal | one sixfold axis | 7 | beryl, apatite |
| Cubic (isometric) | four threefold axes | 5 | halite, garnet, pyrite |

"Axis" here includes the rotoinversion axis of the same order. The classes add up to $2+3+3+7+5+7+5 = 32$.

**What the cubic system requires.** Its mark is not three equal perpendicular edges or fourfold axes, but the four threefold axes along the diagonals of the cube. Pyrite shows this. Its cube faces often carry fine grooves that run in one direction on each face, and in perpendicular directions on neighbouring faces. A quarter turn would change the direction of the grooves on the face it leaves in place, so pyrite has no fourfold axis; its class is $m\bar3$, with 24 operations instead of 48.

**Link with the lattices.** The systems classify point groups, that is, the symmetry of the whole crystal. The 14 Bravais lattices are sorted by the symmetry of the lattice alone. The two agree in five cases. The exception is the trigonal system: some of its crystals have a rhombohedral lattice, as calcite does, and others a hexagonal one, as quartz does. Atoms attached to a hexagonal lattice can leave a threefold axis only. For this reason trigonal and hexagonal are often grouped in one *hexagonal family*, making six families in all.

## Forms: how symmetry makes faces

A face is labelled by its Miller indices $(hkl)$, whole numbers proportional to the reciprocals of its intercepts on the crystal axes, measured in units of the cell edges. An index of zero means that the face is parallel to that axis. If one face is present, symmetry requires all its equivalents. This set is a **form**, written $\{hkl\}$.

![Six crystal shapes calculated from face directions. The first four are single cubic forms with 6, 8, 12 and 12 faces. The calcite rhombohedron is the cleavage shape, and quartz combines a hexagonal prism with two sets of rhombohedron faces of unequal size](../../../figures/geology/minerals/crystal-forms.svg)

The number of faces cannot exceed the order of the group, and it is smaller when the face lies in a special position with respect to axes or mirrors. In class $m\bar3m$ the cube $\{100\}$ has 6 faces, the octahedron $\{111\}$ 8, the rhombic dodecahedron $\{110\}$ 12, and a general form 48. The form $\{210\}$ has 24 faces in $m\bar3m$ but only 12 in $m\bar3$: that is the *pyritohedron* of pyrite. Its faces are five-sided but not regular pentagons, so there are no fivefold axes.

Some forms do not enclose space. A prism is open at both ends and must be closed by another form, as quartz closes its prism with rhombohedra. In class $1$ each form is a single face.

## Worked example: from the cell to the angles

Quartz has a hexagonal lattice with $a = 0.49133$ and $c = 0.54053\unit{nm}$. The rhombohedron face $(101)$ cuts one horizontal axis at $a$ and the vertical axis at $c$, and is parallel to a second horizontal axis. It therefore meets the horizontal plane through the centre in a line at distance $a\sqrt3/2$ from the centre. Its steepness $\rho$, measured from the horizontal, is given by

$$
\tan\rho = \frac{c}{a\sqrt3/2} = \frac{2c}{\sqrt3\,a} = 1.270, \qquad \rho = 51.8^\circ .
$$

The prism face below it is vertical. The angle between the two, measured between their perpendiculars as mineralogists do, is $90^\circ - 51.8^\circ = 38.2^\circ$. It holds for a crystal of any size.

Calcite works in the same way. With $a = 0.49896$, $c = 1.7061\unit{nm}$ and the cleavage face $(104)$, the vertical intercept is $c/4$, so $\tan\rho = 2c/(4\sqrt3\,a) = 0.987$ and $\rho = 44.6^\circ$. Three such faces are arranged $120^\circ$ apart around the vertical axis. The angle $\theta$ between the perpendiculars to two of them follows from the scalar product:

$$
\cos\theta = \cos^2\rho + \sin^2\rho\cos120^\circ = 1 - \tfrac32\sin^2\rho = 0.260, \qquad \theta = 74.9^\circ .
$$

Broken calcite shows this angle on every fragment, along with its supplement, $105.1^\circ$. As a limiting case, $\theta = 90^\circ$ needs $\sin^2\rho = 2/3$, or $\rho = 54.7^\circ$: the rhombohedron is then a cube standing on a corner.

## How symmetry is observed

- **Measuring angles** with a goniometer, by contact or by reflecting light from the faces. Corresponding angles reveal equivalent faces even in a distorted crystal.
- **Physical effects.** A crystal with a centre of inversion cannot become electrically charged when squeezed. Quartz does, an effect found by Jacques and Pierre Curie in 1880, so its class ($32$) has no centre. In transmitted light, cubic crystals show no [birefringence](../../optics/wave-optics/birefringence.md) unless strained, while the other systems generally do.
- **X-ray diffraction**, which gives the cell and the atomic arrangement even for grains with no faces.

Most mineral grains in rocks are **anhedral**: they grew against their neighbours and have no faces of their own. A **euhedral** crystal is bounded by its own faces. The **habit**, the shape a crystal actually takes, also depends on temperature, impurities and space. Calcite combines more than a thousand forms, all within one class.

## Common mistakes and limits

- **Judging symmetry by equal face sizes.** Growth distorts sizes; angles are what count.
- **Taking a six-sided outline as proof of the hexagonal system.** Quartz is trigonal at room temperature. Mica plates look hexagonal but are monoclinic, and aragonite forms six-sided twins.
- **Reading the system from the cell lengths.** Equal edges may be accidental. The conditions on the cell follow from symmetry, not the reverse.
- **Forgetting replacement.** Goethite can take the place of pyrite and keep its cubic shape. The shape then records the earlier mineral.
- **Expecting every ordered solid to fit.** Quasicrystals such as the mineral icosahedrite are ordered but not periodic, and have axes forbidden here.

## Connections

The next step is to use symmetry in [physical properties](physical-properties-of-minerals.md), since cleavage planes come in symmetrical sets, and in [optical mineralogy](optical-mineralogy.md), where each system has its own behaviour under polarised light. The atoms behind the shapes appear in [silicate mineral structures](silicate-mineral-structures.md) and are located by [Bragg and Laue diffraction](../../condensed-matter-physics/crystal-structure/bragg-and-laue-diffraction.md).
