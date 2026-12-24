---
id: condensed-matter-physics/crystal-structure/crystal-lattices
title: "Crystal lattices and the unit cell"
summary: "A crystal as a periodic arrangement of atoms described by a lattice plus a basis, with primitive and conventional unit cells."
prerequisites: []
tags: [condensed-matter, crystallography, lattice, basis, unit-cell, wigner-seitz]
aliases: [reticoli cristallini, cella elementare]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Primitive cell"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Primitive_cell"
    license: "CC-BY-SA-4.0"
    note: "Primitive cell as a cell with one lattice point; shared points counted as 1/n; non-unique choice with fixed volume; Wigner-Seitz cell; conventional cell volume an integer multiple."
  - title: "Crystal structure"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Crystal_structure"
    license: "CC-BY-SA-4.0"
    note: "Lattice plus basis; non-orthogonal primitive vectors of fcc and bcc and use of the cubic cell; packing fractions and coordination numbers of sc, bcc, fcc."
  - title: "Copper"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Copper"
    license: "CC-BY-SA-4.0"
    note: "Face-centred cubic structure, lattice constant 361.50 pm and density 8.935 g/cm3 at 20 C, atomic weight 63.546."
  - title: "Graphene"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Graphene"
    license: "CC-BY-SA-4.0"
    note: "Honeycomb as two interleaved triangular lattices with a two-atom basis; lattice constant 2.46 angstrom; C-C bond length 0.142 nm."
---

A crystal is a solid whose atoms repeat in a regular pattern in every direction, like the tiles of a floor or the motif of a wallpaper. The key idea is to separate *where* the pattern repeats from *what* is repeated. The "where" is a **lattice**: an infinite array of points, each with exactly the same surroundings as every other. The "what" is the **basis**: the atom or group of atoms attached to every lattice point. Lattice plus basis gives the crystal. A **unit cell** is a piece of space that, copied to every lattice point, fills space without gaps or overlaps; it is the single tile from which the whole floor is built.

## Lattice and basis

A three-dimensional lattice is the set of points

$$
\vec R = n_1\vec a_1 + n_2\vec a_2 + n_3\vec a_3, \qquad n_1, n_2, n_3 \in \mathbb{Z},
$$

where $\vec a_1, \vec a_2, \vec a_3$ are three [vectors](../../geometry/vector-algebra/vectors.md) that do not lie in one plane, called **primitive vectors**, each with units of length (in practice ångströms, $1\unit{\mathring{A}} = 10^{-10}\unit{m}$, or nanometres). Every $\vec R$ is a **lattice vector**, and translating the infinite crystal by any lattice vector leaves it unchanged. The vectors must be chosen so that *every* point with identical surroundings is reached with integer $n_i$; this is what makes them primitive.

The **basis** lists the atoms belonging to one lattice point by their positions $\vec d_1, \dots, \vec d_p$ relative to it. The crystal is then the set of atomic positions

$$
\vec r = \vec R + \vec d_j, \qquad j = 1, \dots, p,
$$

for all lattice vectors $\vec R$. A crystal of a single element can still need $p > 1$: what matters is whether two atoms have identical *surroundings*, not whether they are the same chemical element. Lattice points are mathematical bookkeeping; there need not be an atom at a lattice point at all.

## Primitive cells and why their volume is fixed

A **primitive cell** contains exactly one lattice point. The simplest is the parallelepiped spanned by $\vec a_1, \vec a_2, \vec a_3$; it has lattice points only at its eight corners, each shared by eight cells, so it holds $8\times\tfrac18 = 1$. Its volume is the [scalar triple product](../../geometry/vector-algebra/triple-products.md)

$$
V_\text{p} = \left|\vec a_1\cdot(\vec a_2\times\vec a_3)\right| .
$$

The choice of primitive vectors is not unique, but $V_\text{p}$ is. *Proof:* if $\{\vec a_i\}$ and $\{\vec a_i'\}$ are both primitive, each $\vec a_i'$ is a lattice vector, so $\vec a_i' = \sum_j M_{ij}\vec a_j$ with an integer matrix $M$; for the same reason $\vec a_j = \sum_k N_{jk}\vec a_k'$ with an integer matrix $N$. Substituting gives $MN = I$, so $\det M\,\det N = 1$. Both determinants are integers, hence $\det M = \pm1$, and since the triple product of the new vectors equals $\det M$ times that of the old ones, $V_\text{p}' = V_\text{p}$. Physically, $V_\text{p}$ is the volume per lattice point: in a large sample of volume $V$ with $N$ lattice points, $V_\text{p} = V/N$ whatever cell is used to count.

A particularly symmetric primitive cell is the **Wigner-Seitz cell**: the set of points closer to a given lattice point than to any other. It is built by drawing the segments from one lattice point to its neighbours and cutting each with the plane that bisects it perpendicularly; the smallest region enclosed is the cell. It has the full point symmetry of the lattice and contains its lattice point at the centre.

## Conventional cells and counting atoms

A primitive cell often hides the symmetry of the lattice: the primitive vectors of a face-centred cubic (fcc) lattice, $\tfrac a2(0,1,1)$, $\tfrac a2(1,0,1)$, $\tfrac a2(1,1,0)$, are at $60^\circ$ to one another even though the lattice is cubic. One therefore often uses a **conventional cell**, chosen to show the symmetry: for fcc, the cube of side $a$ (the **lattice constant**) with points at its corners and face centres. A conventional cell can contain several lattice points, and its volume is that whole number times $V_\text{p}$. The count uses the sharing rule: a point at a corner of a parallelepiped cell counts $\tfrac18$, on an edge $\tfrac14$, on a face $\tfrac12$, inside $1$. For the fcc cube, $8\times\tfrac18 + 6\times\tfrac12 = 4$ lattice points; for the body-centred cubic (bcc) cube, $8\times\tfrac18 + 1 = 2$.

*Check:* the fcc primitive vectors give $V_\text{p} = (a/2)^3\left|\det\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix}\right| = (a/2)^3\times2 = a^3/4$, exactly the cube volume divided by its 4 points. The bcc vectors $\tfrac a2(-1,1,1)$, $\tfrac a2(1,-1,1)$, $\tfrac a2(1,1,-1)$ have determinant $4$ in units of $(a/2)^3$, giving $a^3/2$, again the cube divided by 2. *Dimensional check:* a triple product of three lengths is a volume, $[L]^3$.

![Graphene's honeycomb drawn as a triangular lattice (filled circles, one choice of lattice points) plus a two-atom basis (filled and open circles). Solid: primitive vectors $\vec a_1$, $\vec a_2$ and the primitive cell they span; dashed: the hexagonal Wigner-Seitz cell; dotted: a rectangular conventional cell holding two lattice points and four atoms](../../../figures/condensed-matter-physics/crystal-structure/honeycomb-lattice-and-cells.svg)

## Worked examples: graphene and copper

**Graphene** is a single sheet of carbon atoms in a honeycomb. The honeycomb is *not* a lattice: an atom marked by a filled circle in the figure has its three neighbours pointing up-left, up-right and down, while an open-circle atom has them pointing down-left, down-right and up, so the two kinds have different surroundings. The structure is a triangular lattice with $\vec a_1 = a(1, 0)$ and $\vec a_2 = a(\tfrac12, \tfrac{\sqrt3}{2})$, $a = 2.46\unit{\mathring{A}}$, and a two-atom basis $\vec d_1 = 0$, $\vec d_2 = (\vec a_1 + \vec a_2)/3$. The bond length is $|\vec d_2| = a/\sqrt3 = 1.42\unit{\mathring{A}}$, the known carbon-carbon distance. The primitive cell area is $|\vec a_1\times\vec a_2| = \tfrac{\sqrt3}{2}a^2 = 5.24\times10^{-20}\unit{m^2}$, holding two atoms, so graphene has $3.82\times10^{19}$ atoms per square metre and, with $12.011\unit{g/mol}$ for carbon, a mass of $7.6\times10^{-7}\unit{kg/m^2}$: a square metre weighs less than a milligram. The figure checks the counting: the Wigner-Seitz hexagon holds one filled atom at its centre and three open atoms on its corners, each shared by three hexagons, so $1 + 3\times\tfrac13 = 2$ atoms, the same as the parallelogram.

**Copper** has an fcc lattice with a one-atom basis and $a = 3.615\unit{\mathring{A}}$. Its conventional cube holds 4 atoms, so the density is

$$
\rho = \frac{4M}{N_\text{A}a^3} = \frac{4\times63.546\unit{g/mol}}{(6.022\times10^{23}\unit{mol^{-1}})(3.615\times10^{-8}\unit{cm})^3} = 8.93\unit{g/cm^3},
$$

which matches the measured $8.935\unit{g/cm^3}$. This is a real test of the picture: had we counted 1 atom per cube (a common slip), we would have predicted a quarter of the true density. The nearest-neighbour distance, half a face diagonal, is $a/\sqrt2 = 2.56\unit{\mathring{A}}$.

## Common mistakes and where this leads

- **Calling every regular pattern a lattice.** The honeycomb, the diamond structure and hexagonal close packing all need a basis of two atoms; only the points with identical surroundings form the lattice.
- **Assuming lattice points are atoms.** The lattice can be shifted by any constant vector; only the combination with the basis fixes where the atoms are.
- **Treating the conventional cell as the smallest.** The fcc cube is four times the primitive cell; using it as primitive multiplies densities, numbers of electronic bands and phonon branches by the wrong factor.
- **Mis-counting shared points.** Corners, edges and faces contribute $\tfrac18$, $\tfrac14$ and $\tfrac12$ only for parallelepiped cells; for a hexagonal prism or a Wigner-Seitz cell, count how many cells actually share each point.
- **Forgetting that real crystals are finite and imperfect.** Perfect periodicity is an idealisation: surfaces, vacancies and dislocations break it, and thermal vibrations displace atoms from their ideal positions.

This page sets up the language for classifying lattices by symmetry into the **Bravais lattices** (five in two dimensions, fourteen in three), and for describing **crystal defects** as departures from the perfect lattice-plus-basis arrangement. The Wigner-Seitz construction reappears in reciprocal space, where it defines the Brillouin zone used for electrons and lattice vibrations.
