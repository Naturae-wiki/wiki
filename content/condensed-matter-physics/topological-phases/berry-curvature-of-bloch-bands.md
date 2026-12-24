---
id: condensed-matter-physics/topological-phases/berry-curvature-of-bloch-bands
title: Berry curvature of Bloch bands
summary: Geometric phase acquired by a quantum state following a closed path in parameter space, with Berry curvature in Bloch bands.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/blochs-theorem
tags: [condensed-matter, berry-curvature, bloch-states, anomalous-velocity, valley]
aliases: [curvatura di Berry delle bande, curvatura di Berry]
references:
  - title: "Kähler geometry and Chern insulators: Relations between topology and the quantum metric"
    author: B. Mera and T. Ozawa
    url: https://arxiv.org/abs/2103.11583
    license: CC-BY-4.0
    note: Checked the relation between the phase of a loop in the Brillouin zone and the flux of the Berry curvature, and that the zone of a two-dimensional insulator is a torus.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A band structure $E_n(\vec k)$ gives the energy of every Bloch state, but it does not say everything about them. The states themselves change with the wave vector, and the way they change has a geometry. Two crystals with identical bands can push their electrons in different directions when an electric field is applied. The quantity that makes the difference is the Berry curvature. It acts on an electron somewhat like a magnetic field, except that it lives in the space of wave vectors instead of ordinary space.

## The idea in words

Apply a weak electric field to a crystal. The wave vector of an electron drifts slowly, and the electron follows the state of its band. The cell-periodic part of the wave function, which describes how the electron is distributed inside a cell, is therefore carried along a path in $\vec k$ space.

This is the setting of the *Berry phase*: a state is transported slowly while a parameter changes. Here the parameter is $\vec k$. If the path closes, the state may come back with an extra phase that depends only on the path. The **Berry curvature** is this phase per unit of enclosed area, for a very small loop. It is a local property of a band, one number at each $\vec k$ in two dimensions.

## Precise statement

Write the Bloch states as $\psi_{n\vec k}(\vec r) = e^{\mathrm i\vec k\cdot\vec r}u_{n\vec k}(\vec r)$, as in [Bloch's theorem](../electrons-in-solids/blochs-theorem.md). The function $u_{n\vec k}$ is an eigenstate of

$$
H_{\vec k} = e^{-\mathrm i\vec k\cdot\vec r}He^{\mathrm i\vec k\cdot\vec r},\qquad H_{\vec k}|u_n\rangle = E_n(\vec k)\,|u_n\rangle ,
$$

normalized over one cell: $\langle u|u'\rangle$ is the integral of $u^*u'$ over a cell. Assume that band $n$ does not touch any other band. Then

$$
\vec A_n(\vec k) = \mathrm i\,\langle u_n|\nabla_{\vec k}u_n\rangle,\qquad \vec F_n(\vec k) = \nabla_{\vec k}\times\vec A_n(\vec k)
$$

are the **Berry connection**, in metres, and the **Berry curvature**, in $\mathrm{m^2}$. For a closed loop $C$ around a surface $S$ in $\vec k$ space, on which $u_n$ is smooth, [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) gives the Berry phase

$$
\gamma_n(C) = \oint_C\vec A_n\cdot\dd\vec k = \int_S\vec F_n\cdot\dd\vec S .
$$

Multiplying $u_{n\vec k}$ by a phase $e^{\mathrm i\chi(\vec k)}$ changes $\vec A_n$ into $\vec A_n-\nabla_{\vec k}\chi$. The curl of a gradient is zero, so $\vec F_n$ does not change. The connection depends on a choice, the curvature does not.

A form without derivatives of states is best for computation:

$$
\vec F_n = -\,\mathrm{Im}\sum_{m\neq n}\frac{\langle u_n|\nabla_{\vec k}H_{\vec k}|u_m\rangle\times\langle u_m|\nabla_{\vec k}H_{\vec k}|u_n\rangle}{(E_m-E_n)^2} .
$$

To prove it, differentiate $H_{\vec k}|u_n\rangle = E_n|u_n\rangle$ and project on $\langle u_m|$ with $m\ne n$. This gives $\langle u_m|\nabla u_n\rangle = \langle u_m|\nabla H_{\vec k}|u_n\rangle/(E_n-E_m)$. Then insert $\sum_m|u_m\rangle\langle u_m| = \mathbb 1$ in $\nabla\times\vec A_n = \mathrm i\langle\nabla u_n|\times|\nabla u_n\rangle$. The term $m = n$ is the product of two imaginary vectors that are parallel, and it vanishes. The denominator shows that the curvature is large where two bands come close. Exchanging $n$ and $m$ reverses the sign of a term, so the sum of $\vec F_n$ over all bands is zero.

## What it does: the anomalous velocity

In a uniform electric field $\vec E$, an electron of charge $-e$ has $\hbar\dot{\vec k} = -e\vec E$. The state does not follow $u_n$ exactly. To first order in $\dot{\vec k}$ it acquires small amplitudes $c_m$ of the other bands. Inserting $|u_n\rangle+\sum_mc_m|u_m\rangle$ in the Schrödinger equation, with the common phase removed, and projecting on $\langle u_m|$ gives $\mathrm i\hbar\langle u_m|\dot u_n\rangle+E_nc_m = E_mc_m$, so

$$
c_m = \frac{\mathrm i\hbar\,\langle u_m|\nabla_{\vec k}u_n\rangle\cdot\dot{\vec k}}{E_m-E_n} .
$$

The velocity operator is $\nabla_{\vec k}H_{\vec k}/\hbar$. In the unperturbed state its mean is the group velocity. The mixing adds $\frac1\hbar\sum_m c_m\langle u_n|\nabla_{\vec k}H_{\vec k}|u_m\rangle$ plus its complex conjugate. The matrix element equals $(E_n-E_m)\langle\nabla_{\vec k}u_n|u_m\rangle$, so the energy denominators cancel. Component $a$ of the correction is

$$
-\mathrm i\sum_b\big(\langle\partial_au_n|\partial_bu_n\rangle-\langle\partial_bu_n|\partial_au_n\rangle\big)\dot k_b = -(\dot{\vec k}\times\vec F_n)_a ,
$$

where $\partial_a$ means $\partial/\partial k_a$. The full velocity is

$$
\vec v_n = \frac1\hbar\nabla_{\vec k}E_n-\dot{\vec k}\times\vec F_n = \frac1\hbar\nabla_{\vec k}E_n+\frac e\hbar\,\vec E\times\vec F_n .
$$

The second term is the **anomalous velocity**. It is perpendicular to the electric field, and no magnetic field is needed. Compare it with the magnetic force $-e\vec v\times\vec B$, which gives $\hbar\dot{\vec k}$ from $\dot{\vec r}$: the curvature gives $\dot{\vec r}$ from $\dot{\vec k}$ in the same way.

## When symmetry forbids it

Leave the spin aside. If the crystal is symmetric under time reversal, complex conjugation of $u_{\vec k}$ gives a state at $-\vec k$ with the same energy, and $\vec F_n(-\vec k) = -\vec F_n(\vec k)$. If it is symmetric under inversion, $u_{-\vec k}(\vec r) = u_{\vec k}(-\vec r)$ and $\vec F_n(-\vec k) = +\vec F_n(\vec k)$. With both symmetries the curvature is zero at every $\vec k$ where the band is isolated. To find it one must look at crystals without an inversion centre, or at magnetic ones.

## Worked example: a gapped valley

In a single layer of $\mathrm{MoS_2}$, which has no inversion centre, the bands come closest at two inequivalent corners of the hexagonal Brillouin zone, $K$ and $K'$, called valleys. Let $\vec k$ be measured from a corner, and let $\tau = +1$ or $-1$ label the valley. Two states per cell are enough near the gap, and

$$
H_{\vec k} = \begin{pmatrix}M&\hbar v(\tau k_x-\mathrm ik_y)\\ \hbar v(\tau k_x+\mathrm ik_y)&-M\end{pmatrix},\qquad E_\pm = \pm\varepsilon,\quad \varepsilon=\sqrt{M^2+\hbar^2v^2k^2} .
$$

**Curvature.** Take $\tau = 1$. The energy does not depend on the direction of $\vec k$, so evaluate at $\vec k = (k,0)$. With $\cos\theta = M/\varepsilon$, the eigenvectors are $|+\rangle = (\cos\frac\theta2,\sin\frac\theta2)$ and $|-\rangle = (-\sin\frac\theta2,\cos\frac\theta2)$. The needed elements are $\langle+|\partial_xH|-\rangle = \hbar v\cos\theta$ and $\langle-|\partial_yH|+\rangle = \mathrm i\hbar v$. The $z$ component of the cross product is $2\mathrm i\hbar^2v^2\cos\theta$. Dividing by $(2\varepsilon)^2$ and restoring $\tau$,

$$
F_{\pm,z}(\vec k) = \mp\,\tau\,\frac{\hbar^2v^2M}{2\,(M^2+\hbar^2v^2k^2)^{3/2}} .
$$

**Numbers.** Band-structure calculations for $\mathrm{MoS_2}$ give a gap $2M = 1.66\unit{eV}$ and $\hbar v = 0.351\unit{eV\,nm}$. At the corner $|F_z| = \hbar^2v^2/2M^2 = 0.0894\unit{nm^2}$. At $k = 1\unit{nm^{-1}}$ it is $0.0699\unit{nm^2}$. Spin-orbit coupling, left out here, changes the gap and hence these values by about ten per cent.

In a field of $10^6\unit{V/m}$ an electron at the bottom of the conduction band, where the group velocity is zero, moves sideways at $eEF_z/\hbar = 136\unit{m/s}$. Electrons of the two valleys go to opposite sides. This *valley Hall effect* was reported in 2014, in transistors where circularly polarized light puts more electrons in one valley than in the other.

**Berry phase of a circle.** Integrating over a disc of radius $k$ gives $\gamma_\pm = \mp\tau\pi(1-M/\varepsilon)$. For $k = 1\unit{nm^{-1}}$, $\varepsilon = 0.901\unit{eV}$ and $\gamma_+ = -0.2481\unit{rad}$ in the valley $\tau = 1$.

![Left: Brillouin zone of a honeycomb lattice with a gap; circles whose area is proportional to the Berry curvature of the conduction band, filled where it is positive and open where negative, cluster at the corners with alternating signs. Right: curvature along the line through K′, Γ and K; the conduction band, solid, and the valence band, dashed, have opposite values, with peaks of 0.09 square nanometres](../../../figures/condensed-matter-physics/topological-phases/valley-berry-curvature.svg)

The figure extends the example to the whole zone, with a honeycomb lattice model that has the same $M$ and $v$ near the corners. The curvature is odd in $\vec k$, as time reversal requires, and its integral over the zone is zero.

## Computing it, and the Zak phase

A computer returns eigenvectors with random phases, so $\vec A_n$ cannot be found by differences. Products of overlaps around a closed chain of points $\vec k_1,\dots,\vec k_N$ are safe, because each vector appears once as a ket and once as a bra:

$$
\gamma_n = -\arg\big(\langle u_1|u_2\rangle\langle u_2|u_3\rangle\cdots\langle u_N|u_1\rangle\big) .
$$

For neighbouring points $\langle u_j|u_{j+1}\rangle\approx1-\mathrm i\vec A_n\cdot\Delta\vec k$, which explains the minus sign. For the circle above with 2,000 points the formula gives $-0.2481$, in agreement with the integral.

A loop can also cross the whole zone, from $\vec k$ to $\vec k+\vec G$ with $\vec G$ a vector of the [reciprocal lattice](../crystal-structure/reciprocal-lattice.md). The end states must then be related by $u_{\vec k+\vec G} = e^{-\mathrm i\vec G\cdot\vec r}u_{\vec k}$. The result is the **Zak phase**, which exists even in one dimension, where there is no curvature. It depends on where the origin of the cell is placed; differences between two crystals described with the same origin do not.

## Checks

**Dimensions.** $\hbar v$ is an energy times a length, so $F$ is an area. $eEF/\hbar$ has units $\mathrm{(J/m)\,m^2/(J\,s)} = \mathrm{m/s}$.

**Limits.** For $M\to\infty$ the two states no longer mix and $F\to0$. For $M\to0$ the curvature vanishes at every $k\neq0$ and concentrates at the corner, while a circle keeps a phase of modulus $\pi$. This is the case of *graphene*.

## Common mistakes and limits

- **Using $\psi$ in place of $u$.** Bloch functions with different $\vec k$ are orthogonal, so overlaps of $\psi$ are useless. The curvature is that of $u$.
- **Forgetting atomic positions.** In lattice models with several atoms per cell, the phases $e^{\mathrm i\vec k\cdot\vec d}$, with $\vec d$ the position in the cell, belong in the Bloch sums if $F$ is to give the velocity. Leaving them out changes $F$ locally, though not its integral over the zone.
- **Comparing signs between books.** The opposite sign of $\vec A$ is also in use, and it reverses $\vec F$ and the formula for the velocity.
- **Applying the formulas where bands touch.** There a single band is not well defined. In strong fields, tunnelling between bands also spoils the adiabatic picture.

## Connections

The integral of $F$ over a full Brillouin zone is $2\pi$ times an integer, the *Chern number*, which fixes the quantized Hall conductance of an insulator. The Zak phase distinguishes the two phases of the *SSH model*. Points where bands touch act as sources of curvature, which in three dimensions leads to *Weyl semimetals*.
