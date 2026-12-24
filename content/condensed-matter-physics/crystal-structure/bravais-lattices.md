---
id: condensed-matter-physics/crystal-structure/bravais-lattices
title: Bravais lattices
summary: The 14 distinct lattice types in three dimensions, classified by their point-group symmetry and centering.
prerequisites: [condensed-matter-physics/crystal-structure/crystal-lattices]
tags: [condensed-matter, crystallography, lattice, symmetry, centering]
aliases: [reticoli di Bravais, reticolo di Bravais]
references:
  - title: Bravais lattice
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bravais_lattice
    license: CC-BY-SA-4.0
    note: "Checked the 14 lattices and their Pearson symbols, the point group and cell constraints of each system, and the equivalence of monoclinic I and C."
  - title: Moritz Ludwig Frankenheim
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Moritz_Ludwig_Frankenheim
    license: CC-BY-SA-4.0
    note: Checked the count of 15 lattices in 1842, the repeated monoclinic lattice, and Bravais's work of 1848, published in 1850.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Every crystal is built on a [lattice](crystal-lattices.md), an infinite array of points with identical surroundings. There are infinitely many lattices, because the lengths of the primitive vectors and the angles between them can take any value. Yet they fall into a small number of kinds. Stretch a cubic lattice slightly along one edge and it stops being cubic: some of its rotations no longer map it onto itself. Stretch it a little more and nothing new happens. The **Bravais lattices** are the kinds that remain once such inessential changes of size are ignored. In three dimensions there are exactly fourteen of them, and every crystal has one of the fourteen underneath it.

## The idea in words

Two questions sort the lattices. The first is: which rotations and reflections about a lattice point leave the lattice unchanged? The answers give seven sets of symmetries, the seven **lattice systems**. For each one there is a convenient cell whose edges follow the symmetry axes, such as a cube or a rectangular box.

The second question is: does that convenient cell have lattice points only at its corners, or also at the centre of the body or of some faces? Adding such points, called **centring**, can preserve all the symmetry and still give a truly different lattice. The simple, body-centred and face-centred cubic lattices are the best-known case: all three have the full symmetry of a cube, but no smooth deformation that keeps this symmetry turns one into another. The symmetry and the centring together identify the Bravais lattice.

## Precise statement

The **point group** of a lattice is the set of all rotations, reflections and their products that keep one lattice point fixed and map the lattice onto itself. Two lattices belong to the same Bravais type if they have the same point group and one can be deformed continuously into the other without losing, at any stage, any of its operations. Equivalently, their full symmetry groups, translations included, have the same structure.

Let $a$, $b$, $c$ be the lengths of the edges of the conventional cell (in $\unit{nm}$), and $\alpha$, $\beta$, $\gamma$ the angles between $\vec b$ and $\vec c$, $\vec c$ and $\vec a$, $\vec a$ and $\vec b$. The centring symbols are P (primitive, corners only), I (one extra point at the body centre), F (extra points at all face centres), C (extra points on the two faces spanned by $\vec a$ and $\vec b$) and R (rhombohedral). A point group is written here in the Hermann-Mauguin notation used by crystallographers, and its *order* is the number of operations in it.

| Lattice system | Conditions on the cell | Point group (order) | Centrings |
|---|---|---|---|
| Triclinic | none | $\bar 1$ (2) | P |
| Monoclinic | $\alpha=\gamma=90^\circ$ | $2/m$ (4) | P, C |
| Orthorhombic | $\alpha=\beta=\gamma=90^\circ$ | $mmm$ (8) | P, C, I, F |
| Tetragonal | $a=b$, all angles $90^\circ$ | $4/mmm$ (16) | P, I |
| Rhombohedral | $a=b=c$, $\alpha=\beta=\gamma$ | $\bar 3m$ (12) | R |
| Hexagonal | $a=b$, $\alpha=\beta=90^\circ$, $\gamma=120^\circ$ | $6/mmm$ (24) | P |
| Cubic | $a=b=c$, all angles $90^\circ$ | $m\bar 3m$ (48) | P, I, F |

The last column has $1+2+4+2+1+1+3=14$ entries. The figure shows one cell of each.

![Conventional cells of the 14 Bravais lattices. Dots are the corner points, squares the extra centring points, dashed lines the hidden edges. The symbol in brackets combines the crystal family with the centring, where S means that one pair of faces is centred](../../../figures/condensed-matter-physics/crystal-structure/fourteen-bravais-lattices.svg)

## Why only seven systems

**Inversion is always present.** If $\vec R$ is a lattice vector, so is $-\vec R$. The operation $\vec r\to-\vec r$ therefore belongs to the point group of every lattice, even the least symmetric one. That is why the triclinic group has order 2 and not 1.

**Rotations are restricted.** Let a rotation by an angle $\theta$ map the lattice onto itself. In the basis of the primitive vectors, each of them goes to a lattice vector, which has integer coordinates, so the matrix of the rotation contains only integers and its trace is an integer. In an orthonormal basis with one axis along the rotation axis, the same rotation has trace $1+2\cos\theta$. The trace does not depend on the basis, hence

$$
2\cos\theta \in \{-2,-1,0,1,2\} \quad\Rightarrow\quad \theta = 180^\circ,\ 120^\circ,\ 90^\circ,\ 60^\circ,\ 0^\circ .
$$

Only axes of order 1, 2, 3, 4 and 6 are possible. This is the **crystallographic restriction**: no lattice has a fivefold axis. Combining the allowed axes with the inversion leaves only seven groups that are the *complete* symmetry of some lattice; the full enumeration belongs to the theory of [point groups and space groups](../../algebra/group-theory/point-groups-and-space-groups.md).

## Why only fourteen lattices

Now add centring points to each cell. Three requirements act as filters.

**The result must be a lattice.** Sums of lattice vectors must again be lattice vectors. Suppose the faces of type A and B are both centred, which adds $(\vec b+\vec c)/2$ and $(\vec c+\vec a)/2$. Their sum is $(\vec a+\vec b)/2+\vec c$, so the C faces are centred too. Centring exactly two pairs of faces is impossible: the options are one pair, all three pairs (F), or the body (I).

**The symmetry must survive.** Centring a single pair of faces of a cube destroys its threefold axes, because these exchange the three pairs. What results is a tetragonal lattice. In the same way, centring the C face or the body of a hexagonal cell destroys the sixfold axis and leaves an orthorhombic lattice.

**The lattice must be new.** Sometimes the centred cell is a poor choice of cell for a lattice already listed. Three cases matter:

- *Tetragonal C.* The vectors $(\vec a-\vec b)/2$ and $(\vec a+\vec b)/2$ are perpendicular, have equal length $a/\sqrt2$, and with $\vec c$ span a smaller tetragonal cell with points only at the corners. So tetragonal C is tetragonal P.
- *Tetragonal F.* The same smaller base turns the centres of the side faces into body centres, so tetragonal F is tetragonal I.
- *Monoclinic I.* Replacing $\vec a$ by $\vec a+\vec c$, both perpendicular to the twofold axis along $\vec b$, moves the body centre onto a face. So monoclinic I is monoclinic C.

In the orthorhombic system the first replacement fails. When $a\ne b$ the vectors $(\vec a\pm\vec b)/2$ still have equal lengths but are no longer perpendicular, so the C-centred lattice cannot be described by a smaller rectangular box. This is why the orthorhombic system keeps all four centrings.

The monoclinic case has a historical side. Moritz Frankenheim listed 15 lattices in 1842; two of his three monoclinic ones were the same lattice. Auguste Bravais gave the correct number, 14, in work presented in 1848 and published in 1850.

## Worked example: recognizing a lattice

Suppose a measurement yields three primitive vectors, all of length $0.34198\unit{nm}$, with one mutual angle of $86.05^\circ$ and two of $122.30^\circ$. Nothing in these numbers looks symmetric. The [scalar products](../../geometry/vector-algebra/dot-product.md), however, are revealing:

$$
\vec a_i\cdot\vec a_i = 0.11695\unit{nm^2},\quad \vec a_1\cdot\vec a_2 = 0.00805\unit{nm^2},\quad \vec a_1\cdot\vec a_3=\vec a_2\cdot\vec a_3=-0.06250\unit{nm^2}.
$$

Form the sums $\vec A=\vec a_2+\vec a_3$, $\vec B=\vec a_1+\vec a_3$ and $\vec C=\vec a_1+\vec a_2$. Then

$$
\vec A\cdot\vec B = 0.00805-0.06250-0.06250+0.11695 = 0,
$$

and $\vec A\cdot\vec C=\vec B\cdot\vec C= -0.06250-0.06250+0.00805+0.11695 = 0$ as well. The three sums are mutually perpendicular. Their lengths follow from $A^2=B^2=2(0.11695-0.06250)=0.1089\unit{nm^2}$ and $C^2=2(0.11695+0.00805)=0.2500\unit{nm^2}$, so $A=B=0.330\unit{nm}$ and $C=0.500\unit{nm}$: a tetragonal box.

Is it centred? Since $\vec a_1=(\vec B+\vec C-\vec A)/2$, there is a lattice point half-way along all three edges, that is at the body centre. The lattice is **tetragonal I**. The volumes confirm it. The primitive cell has volume $0.02722\unit{nm^3}$, exactly half of the box, $0.330^2\times0.500=0.05445\unit{nm^3}$, as a cell with two lattice points requires.

## Checks

**Limiting cases.** Changing $C/A$ in the tetragonal I lattice moves it through special points. At $C=A$ it is body-centred cubic. At $C=\sqrt2A$ the F description of the same lattice, with base edge $\sqrt2A$, becomes a cube, so the lattice is face-centred cubic. The rhombohedral lattice behaves in the same way: with $\alpha=90^\circ$ it is simple cubic, with $\alpha=60^\circ$ face-centred cubic and with $\alpha=\arccos(-1/3)\approx109.47^\circ$ body-centred cubic. At each of these values the order of the point group jumps from 16 or 12 to 48.

**Counting.** The number of operations was confirmed by listing all integer matrices that preserve the scalar products of the primitive vectors: one finds 2, 4, 8, 16, 12, 24 and 48, in agreement with the table.

**Two dimensions.** The same reasoning in the plane gives five lattices: oblique, rectangular, centred rectangular, square and hexagonal.

## Common mistakes

- **Calling every structure a Bravais lattice.** Diamond, hexagonal close packing and the honeycomb are not among the fourteen. They are lattices with a basis of two atoms: diamond sits on cubic F and hexagonal close packing on hexagonal P.
- **Reading the system from the cell lengths alone.** Conditions such as $a=b$ are necessary, not sufficient. A cell can have equal edges and right angles by accident, at one temperature, while the atoms have lower symmetry. The symmetry decides, not the numbers.
- **Mixing up the symmetry of the lattice and of the crystal.** The basis can lower the symmetry. A crystal with a cubic lattice may lack inversion or fourfold axes, which is why there are 32 crystallographic point groups but only 7 for lattices.
- **Taking the conventional cell for the primitive one.** Cells marked C or I contain two lattice points and those marked F contain four.
- **Counting rhombohedral as hexagonal.** The rhombohedral lattice can be described with a hexagonal cell holding three points, but its main axis is threefold, not sixfold, and it is a separate type.

## Connections

The classification refines the notions of lattice, primitive cell and conventional cell from [crystal lattices](crystal-lattices.md), and it is one half of the classification of crystals into 230 [space groups](../../algebra/group-theory/point-groups-and-space-groups.md); the other half is the symmetry of the basis. The next step is the *reciprocal lattice*, which is itself always one of the fourteen types: that of cubic F is cubic I, and vice versa. Centring then becomes visible in experiments, because it removes whole families of peaks in *Bragg and Laue diffraction*. The symmetry of the lattice also constrains the vibrations described by *phonons*.
