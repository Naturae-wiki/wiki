---
id: condensed-matter-physics/crystal-structure/reciprocal-lattice
title: Reciprocal lattice
summary: The Fourier-space lattice of wave vectors that leave a lattice-periodic function unchanged, and the Brillouin zone built from it.
prerequisites:
  - condensed-matter-physics/crystal-structure/bravais-lattices
tags: [condensed-matter, crystallography, reciprocal-lattice, brillouin-zone, fourier-analysis]
aliases: [reticolo reciproco, zona di Brillouin]
references:
  - title: Reciprocal lattice
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Reciprocal_lattice
    license: CC-BY-SA-4.0
    note: "Checked the two conventions for the factor 2π, the fcc-bcc duality, the reciprocal of the reciprocal, the link with lattice planes and the Brillouin zone as a Wigner-Seitz cell."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A crystal repeats itself in space. Anything that shares this repetition, such as the density of its electrons, can be written as a sum of plane waves, but only very special waves are allowed: those that look the same from every lattice point. The wave vectors of these waves form a lattice of their own, the **reciprocal lattice**. It lives in the space of wave vectors, not in ordinary space. Diffraction experiments see this lattice directly, and the behaviour of electrons and of lattice vibrations in a crystal is described inside one of its cells.

## The idea in words

Start with one dimension. A function that repeats after a distance $a$ is a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) of waves whose wavelengths are $a, a/2, a/3,\dots$. Their wave numbers are the multiples of $2\pi/a$. They are equally spaced points on a line: a one-dimensional lattice, with spacing $2\pi/a$. A longer period gives a denser set of wave numbers.

In three dimensions a plane wave has flat wavefronts perpendicular to its wave vector $\vec G$, one wavelength apart. The wave has the same value at every lattice point if each lattice point lies on one of the wavefronts through the origin and its copies. So each allowed wave fits onto a family of parallel planes that together contain all the lattice points. A point of the reciprocal lattice stands for such a family: its direction gives the orientation of the planes, and its distance from the origin is inversely proportional to their spacing.

## Precise statement

Let $\vec R = n_1\vec a_1+n_2\vec a_2+n_3\vec a_3$, with integers $n_i$, be the vectors of a [Bravais lattice](bravais-lattices.md) with primitive vectors $\vec a_i$. The **reciprocal lattice** is the set of all wave vectors $\vec G$ for which

$$
e^{\mathrm i\vec G\cdot\vec R} = 1\qquad\text{for every }\vec R .
$$

The original lattice is then called the **direct lattice**. The vectors $\vec G$ have units of inverse length, such as $\mathrm{nm^{-1}}$. They are

$$
\vec G = m_1\vec b_1+m_2\vec b_2+m_3\vec b_3,\qquad m_i\in\mathbb Z,
$$

with primitive vectors

$$
\vec b_1 = 2\pi\,\frac{\vec a_2\times\vec a_3}{V_\text{p}},\quad
\vec b_2 = 2\pi\,\frac{\vec a_3\times\vec a_1}{V_\text{p}},\quad
\vec b_3 = 2\pi\,\frac{\vec a_1\times\vec a_2}{V_\text{p}},
\qquad V_\text{p} = \vec a_1\cdot(\vec a_2\times\vec a_3).
$$

Here $|V_\text{p}|$ is the volume of the primitive cell. The property that defines these vectors is

$$
\vec a_i\cdot\vec b_j = 2\pi\,\delta_{ij},
$$

where $\delta_{ij}$ is $1$ for $i=j$ and $0$ otherwise. The **first Brillouin zone** is the Wigner-Seitz cell of the reciprocal lattice: the set of wave vectors closer to the origin than to any other reciprocal lattice point.

![Left: an oblique plane lattice with primitive vectors a1 and a2; the dashed lines form one family of lattice lines, with spacing d. Right: its reciprocal lattice, drawn with the same axes. The vector G = b1 + b2 is perpendicular to the dashed lines and has length 2π/d. The shaded hexagon is the first Brillouin zone](../../../figures/condensed-matter-physics/crystal-structure/direct-and-reciprocal-lattice.svg)

## Where the formulas come from

**The primitive vectors.** The vector $\vec a_2\times\vec a_3$ is perpendicular to $\vec a_2$ and $\vec a_3$, so $\vec b_1\cdot\vec a_2 = \vec b_1\cdot\vec a_3 = 0$. Its product with $\vec a_1$ is the [triple product](../../geometry/vector-algebra/triple-products.md) $V_\text{p}$, so $\vec b_1\cdot\vec a_1 = 2\pi$. The other two follow by cyclic exchange.

**These vectors generate every $\vec G$.** The three $\vec b_j$ do not lie in one plane, so any vector can be written $\vec G = \sum_j x_j\vec b_j$ with real $x_j$. Then $\vec G\cdot\vec R = 2\pi(x_1n_1+x_2n_2+x_3n_3)$. The condition $e^{\mathrm i\vec G\cdot\vec R}=1$ requires this to be a multiple of $2\pi$ for all integers $n_i$. Choosing $\vec R = \vec a_j$ shows that $x_j$ must be an integer. Conversely, if all $x_j$ are integers the sum is an integer for every $\vec R$. So the allowed $\vec G$ are exactly the integer combinations.

**Periodic functions.** Let $f(\vec r+\vec R) = f(\vec r)$, and write $f$ as a sum of plane waves $f_{\vec q}\,e^{\mathrm i\vec q\cdot\vec r}$. Shifting $\vec r$ by $\vec R$ multiplies each term by $e^{\mathrm i\vec q\cdot\vec R}$. The expansion is unique, so $f_{\vec q}\,(e^{\mathrm i\vec q\cdot\vec R}-1) = 0$ for every $\vec R$, and only wave vectors of the reciprocal lattice can appear:

$$
f(\vec r) = \sum_{\vec G}f_{\vec G}\,e^{\mathrm i\vec G\cdot\vec r},\qquad
f_{\vec G} = \frac1{|V_\text{p}|}\int_\text{cell}f(\vec r)\,e^{-\mathrm i\vec G\cdot\vec r}\,\dd^3r .
$$

**Lattice planes.** Take $\vec G = m_1\vec b_1+m_2\vec b_2+m_3\vec b_3$ with $m_1,m_2,m_3$ having no common factor. Every lattice point satisfies $\vec G\cdot\vec R = 2\pi m$ with $m = \sum_i m_in_i$, so it lies on one of the planes $\vec G\cdot\vec r = 2\pi m$. These planes are perpendicular to $\vec G$. Since the $m_i$ have no common factor, a theorem of arithmetic (Bézout's identity) says that $m$ takes every integer value, so no plane is empty. The distance of plane $m$ from the origin is $2\pi m/|\vec G|$, and neighbouring planes are separated by

$$
d = \frac{2\pi}{|\vec G|}.
$$

The numbers $m_i$, usually written $(hkl)$, are the **Miller indices** of the family. (For cubic lattices they are normally referred to the cubic cell instead of the primitive one, as in the example below.) If they had a common factor $n$, the planes $\vec G\cdot\vec r=2\pi m$ would be $n$ times too dense, and only one in $n$ would carry lattice points.

## Volume and duality

The volume of the primitive cell of the reciprocal lattice is

$$
\left|\vec b_1\cdot(\vec b_2\times\vec b_3)\right| = \frac{(2\pi)^3}{|V_\text{p}|}.
$$

To see this, put the $\vec a_i$ in the rows of a matrix $A$ and the $\vec b_j$ in the rows of $B$. The defining property reads $AB^\mathsf T = 2\pi\,\mathbb 1$. Taking determinants gives $\det A\det B = (2\pi)^3$, and the determinants are the triple products.

The relation $\vec a_i\cdot\vec b_j = 2\pi\delta_{ij}$ treats the two sets alike, so the reciprocal of the reciprocal lattice is the direct lattice.

**Counting wave vectors.** In a crystal with $N$ primitive cells and periodic boundary conditions, the allowed wave vectors fill $\vec k$ space with density $V/(2\pi)^3$, where $V = N|V_\text{p}|$. A Brillouin zone therefore contains $N|V_\text{p}|/(2\pi)^3\times(2\pi)^3/|V_\text{p}| = N$ of them, one for each cell.

## Worked example: copper

Copper is face-centred cubic (fcc) with lattice constant $a = 0.3615\unit{nm}$. Its primitive vectors are $\vec a_1 = \tfrac a2(0,1,1)$, $\vec a_2 = \tfrac a2(1,0,1)$, $\vec a_3 = \tfrac a2(1,1,0)$, with $V_\text{p} = a^3/4$. The cross product $\vec a_2\times\vec a_3 = \tfrac{a^2}4(-1,1,1)$ gives

$$
\vec b_1 = \frac{2\pi}a(-1,1,1),\quad \vec b_2 = \frac{2\pi}a(1,-1,1),\quad \vec b_3 = \frac{2\pi}a(1,1,-1).
$$

Compare with the body-centred cubic (bcc) vectors $\tfrac{a'}2(-1,1,1)$ and so on. They agree if $a' = 4\pi/a$. The reciprocal lattice of fcc is therefore bcc, with a cube of side $4\pi/a = 34.76\unit{nm^{-1}}$. By duality the reciprocal of bcc is fcc.

**Planes.** The shortest $\vec G$ has length $2\pi\sqrt3/a = 30.10\unit{nm^{-1}}$ and corresponds to the planes perpendicular to a body diagonal of the cube, $(111)$. Their spacing is $d = 2\pi/30.10 = 0.2087\unit{nm}$. The next is $\tfrac{2\pi}a(2,0,0)$, of length $34.76\unit{nm^{-1}}$, with $d = 0.1808\unit{nm} = a/2$: planes of atoms perpendicular to a cube edge are indeed half a lattice constant apart, because of the atoms at the face centres.

**Brillouin zone.** Each face is half-way to a reciprocal lattice point. The nearest faces are at $15.05\unit{nm^{-1}}$ from the centre. Copper's conduction electrons, treated as a [free Fermi gas](../electrons-in-solids/free-fermi-gas.md), fill a sphere of radius $13.6\unit{nm^{-1}}$. The sphere fits inside the zone but reaches $90\%$ of the way to the nearest faces, where the crystal affects the electrons most. In the real metal the surface that bounds the filled states bulges out and touches them.

## Checks

**Dimensions.** $\vec b_1$ is an area divided by a volume, an inverse length.

**Volume.** A bcc cube of side $4\pi/a$ holds two points, so the cell has volume $(4\pi/a)^3/2 = 32\pi^3/a^3$. The general formula gives $(2\pi)^3/(a^3/4) = 32\pi^3/a^3$, the same.

**Limiting case.** For a rectangular box with edges $a$, $b$, $c$, the vectors $\vec b_j$ point along the edges with lengths $2\pi/a$, $2\pi/b$, $2\pi/c$. If $c\to\infty$, as in a stack of layers pulled apart, the points along $c$ merge into continuous lines. A single atomic layer has reciprocal rods instead of points.

## Common mistakes

- **Using $\vec b_j\parallel\vec a_j$.** This holds only when the axes are perpendicular. In the figure $\vec b_1$ is perpendicular to $\vec a_2$, not parallel to $\vec a_1$.
- **Mixing conventions.** Crystallographers often define the reciprocal lattice without the factor $2\pi$, so that $\vec a_i\cdot\vec b_j = \delta_{ij}$ and $d = 1/|\vec G|$. Both choices are consistent; combining them is not.
- **Building it from the conventional cell without care.** Using the cube of an fcc crystal gives a simple cubic set of vectors $\tfrac{2\pi}a(h,k,l)$. Only those with $h,k,l$ all even or all odd belong to the true reciprocal lattice.
- **Including the basis.** The reciprocal lattice depends only on the Bravais lattice. What sits in each cell changes the coefficients $f_{\vec G}$, some of which may vanish, but not the positions of the points.
- **Taking it as exact for a real sample.** A finite or unevenly strained crystal is not perfectly periodic, and its sharp points broaden.

## Connections

The construction rests on the [Bravais lattices](bravais-lattices.md) and on [Fourier analysis](../../analysis/fourier-analysis-and-transforms/fourier-series.md). In *Bragg and Laue diffraction* the vectors $\vec G$ are the changes of wave vector that a crystal can give to X-rays, neutrons or electrons, and the *Structure factor* supplies the intensities. In *Bloch's theorem* they explain why the wave vector of an electron is defined only up to a $\vec G$, so that the first Brillouin zone is enough. The same holds for *Phonon dispersion relations*. The faces of the zone are where the *Nearly free electron model* opens its energy gaps.
