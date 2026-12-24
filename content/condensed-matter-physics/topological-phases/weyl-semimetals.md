---
id: condensed-matter-physics/topological-phases/weyl-semimetals
title: Weyl semimetals
summary: Three-dimensional band structures with nondegenerate linear crossings acting as monopoles of Berry curvature, with Fermi arc surface states.
prerequisites:
  - condensed-matter-physics/topological-phases/topological-insulators
tags: [condensed-matter, weyl-semimetal, berry-curvature, fermi-arcs, chiral-anomaly]
aliases: [semimetalli di Weyl, semimetallo di Weyl]
references:
  - title: Weyl semimetal
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Weyl_semimetal
    license: CC-BY-SA-4.0
    note: Checked nodes as monopoles of Berry curvature, disjoint Fermi arcs on the surface, Herring's 1937 work, TaAs without inversion symmetry and the 2015 observations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two energy bands of a crystal usually avoid each other. In three dimensions they can nevertheless touch at isolated points, and such a contact is hard to remove. Near it the energy grows linearly with the distance in $\vec k$ space, as in the equation that Hermann Weyl wrote in 1929 for massless particles of spin one half. A crystal whose Fermi energy lies at or near these points is a Weyl semimetal. The points are sources and sinks of Berry curvature, and they leave a trace on the surface: lines of states that begin and end in the middle of the Brillouin zone.

## The idea in words

Making two levels coincide requires tuning three quantities. A Hamiltonian of two states has the form $E_0+\vec d\cdot\vec\sigma$, with $\vec\sigma$ the three Pauli matrices, and its levels are $E_0\pm|\vec d|$. They meet only if all three components of $\vec d$ vanish. In a three-dimensional crystal there are three adjustable quantities available, the components of $\vec k$. Contacts can therefore occur without any special symmetry. A small change of the crystal shifts the point where $\vec d = 0$ but does not eliminate it. In two dimensions there are only two components of $\vec k$, and a contact, like that of graphene, needs a symmetry to be stable.

There is also a topological reason. Surround the contact with a small sphere. On the sphere the bands are separated, so the lower band has a [Chern number](chern-number.md) there. It is an integer, and it cannot change while the sphere stays free of contacts. If it is not zero, the contact cannot disappear by itself. It can only meet another with the opposite integer and annihilate.

## Precise statement

Let two non-degenerate bands touch at $\vec k_0$, and let $\vec q = \vec k-\vec k_0$. To first order

$$
H = E_0+\hbar\vec q\cdot\vec w+\sum_{i,j}\hbar v_{ij}\,q_j\,\sigma_i ,
$$

where $E_0$ is the energy of the contact, $v_{ij}$ is a matrix of velocities in $\mathrm{m/s}$ and $\vec w$ is a velocity that tilts the cone. The point is a **Weyl node** if $\det v\neq0$. Its **chirality** is

$$
\chi = \mathrm{sgn}\,\det v = \pm1 .
$$

In the simplest case $\vec w = 0$ and $H = E_0+\chi\hbar v\,\vec q\cdot\vec\sigma$, with energies $E_0\pm\hbar v|\vec q|$. With the sign conventions of the page on [Berry curvature](berry-curvature-of-bloch-bands.md), the lower band has

$$
\vec F_-(\vec q) = \chi\,\frac{\vec q}{2|\vec q|^3},\qquad \frac1{2\pi}\oint_S\vec F_-\cdot\dd\vec S = \chi
$$

for any closed surface $S$ that encloses this node and no other, with normal pointing outwards. The upper band has the opposite field.

## Derivation of the monopole field

Consider $\chi = 1$ and a wave vector $\vec q$ along $z$, $\vec q = (0,0,q)$. In a plane of fixed $q_z$, the Hamiltonian $\hbar v\,(q_x\sigma_x+q_y\sigma_y+q_z\sigma_z)$ is that of a gapped valley with $\tau = 1$ and $M = \hbar vq_z$. The curvature found on the [Berry curvature](berry-curvature-of-bloch-bands.md) page for the lower band is

$$
F_{-,z} = +\frac{\hbar^2v^2M}{2\,(M^2+\hbar^2v^2q_\perp^2)^{3/2}} = \frac{q_z}{2\,(q_z^2+q_\perp^2)^{3/2}},\qquad q_\perp^2 = q_x^2+q_y^2 .
$$

This is the $z$ component of $\vec q/2|\vec q|^3$. A rotation of $\vec q$, together with the same rotation of the spin matrices, leaves $H$ unchanged, so the other components have the same form. The flux through a sphere of radius $q$ is $4\pi q^2\cdot1/(2q^2) = 2\pi$. For $\chi = -1$, $H$ changes sign: the lower band of one is the upper band of the other, and the field is reversed.

The field is like that of a point electric charge. It has zero divergence except at the node, so the flux does not depend on the surface.

## The charges add up to zero

Cut the Brillouin zone with planes of fixed $k_z$. Each plane without nodes is a closed torus and has a Chern number $C(k_z)$. When the plane crosses a node, the flux through it changes by $2\pi\chi$, so $C$ jumps by $\chi$. After $k_z$ has crossed the whole zone, the plane is back where it started and $C$ has its original value. The sum of the jumps is zero:

$$
\sum_\text{nodes}\chi = 0 .
$$

This is the crystal version of the Nielsen-Ninomiya theorem. Nodes come in pairs of opposite chirality.

**Symmetry fixes the minimum.** Time reversal sends a node at $\vec k_0$ to a node at $-\vec k_0$ of the *same* chirality, because $\vec F(-\vec k) = -\vec F(\vec k)$ and the outward normal is reversed as well. The total can vanish only with two more nodes, so a crystal with time reversal has at least four nodes, if none sits at a point where $\vec k$ and $-\vec k$ coincide. Inversion gives a partner of *opposite* chirality, and two nodes suffice. With both symmetries every band is doubly degenerate, by Kramers' theorem combined with inversion, and Weyl nodes are excluded. A Weyl semimetal must break at least one of them.

## Worked example: a model with two nodes

Take a cubic lattice of side $a$, an energy $\varepsilon$, and

$$
H_{\vec k} = \varepsilon\,\vec d\cdot\vec\sigma,\qquad \vec d = \big(\sin k_xa,\ \sin k_ya,\ \cos k_xa+\cos k_ya+\cos k_za-2-\cos k_0a\big) ,
$$

with $k_0a = \pi/2$. At fixed $k_z$ this is the square-lattice model of the [Chern number](chern-number.md) page with $m = \cos k_za-2$. There $C = 1$ for $-2<m<0$ and $C = 0$ for $m<-2$. Hence

$$
C(k_z) = 1\ \text{ for }|k_z|<k_0,\qquad C(k_z) = 0\ \text{ for }|k_z|>k_0 .
$$

The gap closes at $(0,0,\pm k_0)$. The derivatives of $\vec d$ along the axes are $a$, $a$ and $-a\sin k_za$, so $\chi = -\mathrm{sgn}(\sin k_za)$. The node at $-k_0$ has $\chi = +1$ and the one at $+k_0$ has $\chi = -1$. The jumps of $C$ agree. A computer sum of Berry phases over a small sphere around each node gives $+1$ and $-1$ to rounding error.

**Fermi arc.** Let the crystal occupy $x>0$. Each plane with $C(k_z) = 1$ has an edge state, whose energy was found for [topological insulators](topological-insulators.md): $E = \varepsilon\sin k_ya$, whatever $k_z$. At $E = 0$ the surface states fill the segment $k_y = 0$, $-k_0<k_z<k_0$. It ends where the edge states merge with the bulk, at the projections of the two nodes. This is a **Fermi arc**. The Fermi line of an ordinary two-dimensional metal is closed or reaches the border of the zone. This one is open, and the opposite face of the crystal holds another arc between the same end points.

![Left: arrows show the direction of the Berry curvature of the lower band in the plane of wave vectors x and z. They leave the node marked plus at −π/2 and enter the node marked minus at π/2. Right: on the face normal to x, the states at zero energy form a segment that joins the two projected nodes, solid. At energy 0.3 ε the segment, dashed, is shifted and touches the shaded projections of the bulk pockets](../../../figures/condensed-matter-physics/topological-phases/weyl-nodes-and-arc.svg)

**Hall conductivity.** A plane of given $k_z$ contributes $C(k_z)\,e^2/h$, and there are $\dd k_z/2\pi$ planes per unit thickness. With the Fermi energy at the nodes,

$$
\vec j = -\frac{e^2}h\,\frac{2k_0}{2\pi}\,\vec E\times\vers z,\qquad |\sigma| = \frac{e^2}{h}\,\frac{k_0}\pi .
$$

For $a = 0.4\unit{nm}$, $k_0 = 3.93\unit{nm^{-1}}$ and $|\sigma| = 4.84\times10^4\unit{S/m}$. The result measures the separation of the nodes and is not quantized. With time reversal the contributions of the planes cancel.

**Few electrons.** Take $v = 3\times10^5\unit{m/s}$, so $\hbar v = 0.197\unit{eV\,nm}$, and a Fermi energy $20\unit{meV}$ above the node. Then $k_\text F = 0.101\unit{nm^{-1}}$, and each node holds $k_\text F^3/6\pi^2 = 1.8\times10^{22}$ electrons per cubic metre, several million times less than copper. The density of states per node is $E^2/(2\pi^2\hbar^3v^3)$ and vanishes at $E = 0$. This is why the material is called a semimetal.

## The chiral anomaly

Apply a field $B$ along $z$. The states form *Landau levels* that disperse with $q_z$. With the kinetic momentum $\vec\pi$ of a charge $-e$, $[\pi_x,\pi_y] = -\mathrm i\hbar eB$, so

$$
(\sigma_x\pi_x+\sigma_y\pi_y)^2 = \pi_x^2+\pi_y^2+\hbar eB\,\sigma_z .
$$

The lowest value of $\pi_x^2+\pi_y^2$ is $\hbar eB$. The expression vanishes for $\sigma_z = -1$, and one level remains with

$$
E = -\chi\hbar v\,q_z .
$$

It moves in one direction only, set by the chirality. The others come in pairs, $\pm\hbar v\sqrt{q_z^2+2neB/\hbar}$ with $n\ge1$. Add an electric field $E_z$ along $z$: $\hbar\dot q_z = -eE_z$. For $\chi = +1$ the electrons of this level climb, and states above the Fermi energy fill at a rate $eE_z/h$ per unit length. Multiplying by the $eB/h$ states per unit area gives

$$
\frac{\dd n_\chi}{\dd t} = \chi\,\frac{e^2}{h^2}\,\vec E\cdot\vec B .
$$

Electrons pass from the nodes of one chirality to those of the other through the bottom of the bands. The total is conserved. For $E_z = 10^3\unit{V/m}$ and $B = 1\unit T$ the rate is $5.8\times10^{31}\unit{m^{-3}\,s^{-1}}$. Scattering between nodes limits the imbalance. A slow relaxation makes the current along $\vec B$ grow with the field, a decrease of resistance that has been sought as a sign of the anomaly.

## Checks

**Dimensions.** $e^2EB/h^2$ has units $\mathrm{C^2\,(V/m)\,T/(J\,s)^2}$. With $\mathrm{C\,V} = \mathrm J$ and $\mathrm{C\,T} = \mathrm{J\,s/m^2}$ this is $\mathrm{m^{-3}\,s^{-1}}$.

**Merging nodes.** For $k_0\to0$ the arc and the Hall conductivity vanish, and the two charges annihilate. In a general model the nodes can instead meet at the border of the zone, $k_0 = \pi/a$. If a gap then opens, $C = 1$ in every plane, and $|\sigma| = e^2/(ha)$ is one quantum per layer.

## Real materials and common mistakes

Conyers Herring studied accidental contacts between bands in 1937. Tantalum arsenide, $\mathrm{TaAs}$, was the first material identified as a Weyl semimetal, in 2015, when photoemission experiments showed the arcs. It is not magnetic and has no inversion centre. Calculations give $24$ nodes.

- **Confusing Weyl and Dirac points.** A Dirac point has four states and contains two Weyl nodes of opposite chirality. Its total charge is zero, and it needs a symmetry to be stable.
- **Assuming the nodes are at the Fermi energy.** Topology fixes their existence, not their energy.
- **Reading a decreasing resistance as proof of the anomaly.** Uneven current distribution in the sample can imitate it.
- **Forgetting the tilt.** If $\vec w$ is large enough the cone tips over, and electron and hole pockets meet at the node (type II). The chirality is unchanged.

## Connections

The construction uses [Chern numbers](chern-number.md) of planes and spheres, and the edge states of [topological insulators](topological-insulators.md). If translational symmetry is spoiled by strong disorder, $\vec k$ is no longer defined and nodes of opposite chirality can be mixed. The equation of a single node is the one used in particle physics for *Weyl spinors*.
