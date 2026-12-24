---
id: condensed-matter-physics/topological-phases/chern-number
title: Chern number
summary: Integer topological invariant obtained by integrating the Berry curvature over the Brillouin zone.
prerequisites:
  - condensed-matter-physics/topological-phases/berry-curvature-of-bloch-bands
tags: [condensed-matter, topological-invariant, berry-curvature, hall-conductance, chern-insulator]
aliases: [numero di Chern, invariante TKNN]
references:
  - title: "Kähler geometry and Chern insulators: Relations between topology and the quantum metric"
    author: B. Mera and T. Ozawa
    url: https://arxiv.org/abs/2103.11583
    license: CC-BY-4.0
    note: Checked the definition as the integral of the Berry curvature over the toroidal Brillouin zone divided by 2π, and its proportionality to the Hall conductivity.
  - title: Loop unitary and phase band topological invariant in generic multi-band Chern insulators
    author: X. Wu, Z. Yang and F. Li
    url: https://arxiv.org/abs/2406.09797
    license: CC-BY-4.0
    note: Checked the lattice coefficients of the two-band Qi-Wu-Zhang model used as the worked example. That text has the opposite sign of the z component.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most properties of a material change gradually when its composition, pressure or temperature changes. A few do not change at all until something drastic happens. The Chern number is of this second kind. It is a whole number attached to an energy band of a two-dimensional crystal, and small modifications of the crystal cannot alter it. In an insulator it appears directly in a measurement: the Hall conductance is this number times $e^2/h$.

## The idea in words

The Berry curvature of a band is defined at each wave vector $\vec k$. Add it up over the whole Brillouin zone. One would expect some arbitrary real number, dependent on every detail of the bands. The sum is instead always a multiple of $2\pi$.

The reason is that the Brillouin zone has no edge. Opposite sides represent the same states, so the zone is a closed surface, a torus. The total curvature of a closed surface is a count and not a measure. The same happens with ordinary surfaces: the curvature of a sphere integrates to $4\pi$, and denting the sphere moves curvature around without changing the total. That theorem is discussed in [topology for physicists](../../geometry/differential-geometry/topology-for-physicists.md).

What does the integer count? If it is not zero, the phases of the states cannot be chosen smoothly over the whole zone. It counts how many times the phase winds around the points where any such choice fails.

## Precise statement

Let $|u_n(\vec k)\rangle$ be the cell-periodic Bloch states of band $n$ in a two-dimensional crystal, and let the band be separated from all others by an energy gap at every $\vec k$. With the conventions of the page on the [Berry curvature of Bloch bands](berry-curvature-of-bloch-bands.md),

$$
F_n = \partial_{k_x}A_y-\partial_{k_y}A_x,\qquad \vec A = \mathrm i\,\langle u_n|\nabla_{\vec k}u_n\rangle ,
$$

the **Chern number** of the band is

$$
C_n = \frac1{2\pi}\int_\text{BZ}F_n(\vec k)\,\dd^2k\;\in\;\mathbb Z .
$$

$F_n$ is an area and $\dd^2k$ an inverse area, so $C_n$ has no units. If $N$ bands are filled, the Chern number of the insulator is $C = \sum_nC_n$. It remains an integer even if the filled bands cross one another, provided the gap to the empty bands stays open.

## Why it is an integer

Cover the zone with a grid of small cells. Number the corners of one cell anticlockwise $1,2,3,4$ and define the phase

$$
\Phi_p = -\arg\big(\langle u_1|u_2\rangle\langle u_2|u_3\rangle\langle u_3|u_4\rangle\langle u_4|u_1\rangle\big),\qquad -\pi<\Phi_p\le\pi .
$$

This is the Berry phase around the cell $p$. For a fine grid it is small and equals $F_n$ times the area of the cell, so $\sum_p\Phi_p\to2\pi C_n$.

Now multiply the products of overlaps of all the cells. Every side of the grid belongs to two cells, which run along it in opposite directions. It contributes $\langle u_i|u_j\rangle\langle u_j|u_i\rangle = |\langle u_i|u_j\rangle|^2$, a positive number. There are no unpaired sides, because the right edge of the zone is joined to the left one and the top to the bottom. The total product is therefore positive, and its argument is zero up to multiples of $2\pi$:

$$
\sum_p\Phi_p = 2\pi\times\text{integer} .
$$

This holds for every grid, so it holds in the limit. $\blacksquare$

**Consequence.** Change the crystal gradually. As long as the gap stays open, $F_n$ varies continuously and so does its integral. An integer that varies continuously is constant. A Chern number can change only when the gap closes.

**A second view.** Fix $k_y$ and take the Berry phase $\gamma(k_y)$ of the loop in which $k_x$ crosses the zone. By Stokes' theorem on a strip, the flux between $k_y$ and $k_y+\dd k_y$ is $-\dd\gamma$. When $k_y$ has crossed the zone, $\gamma$ returns to its value up to a multiple of $2\pi$. So $-C_n$ is the number of turns that $\gamma$ makes, as in the left panel of the figure.

![Left: Berry phase of the loop at fixed wave number in the y direction for the lower band of the model below; for m = −1, solid, it decreases by a full turn across the zone, with a jump that is only the choice of the interval from −π to π, while for m = −3, dashed, it returns without turning. Right: the gap against m closes at −2, 0 and 2, and the Chern number of the lower band is 0, 1, −1 and 0 in the intervals between](../../../figures/condensed-matter-physics/topological-phases/chern-number-winding.svg)

## The Hall conductance

An electron in a field $\vec E$ in the plane has the anomalous velocity $\tfrac e\hbar\vec E\times\vec F_n$. Each state in the area $\dd^2k$ counts $\dd^2k/(2\pi)^2$ per unit area of the crystal, for one spin direction. The group velocity averages to zero over a full band, because it is the gradient of a periodic function. The current density of the filled bands is then

$$
\vec j = -e\sum_n\int_\text{BZ}\frac{\dd^2k}{(2\pi)^2}\,\frac e\hbar\,\vec E\times\vec F_n = -\frac{e^2}{h}\,C\;\vec E\times\vers z .
$$

The current is perpendicular to the field and dissipates no energy. For $\vec E$ along $x$ it gives $j_y = +\tfrac{e^2}hC\,E$. The magnitude of the Hall conductance is $|C|\,e^2/h$, with $e^2/h = 38.74\unit{\mu S}$, whatever the material. Thouless, Kohmoto, Nightingale and den Nijs derived this result in 1982, and $C$ is also called the TKNN invariant.

**Check with Landau levels.** In a field $B$ along $+z$, free electrons drift with velocity $\vec E\times\vec B/B^2$. A full Landau level holds $eB/h$ electrons per unit area, so $\vec j = -e\,\tfrac{eB}h\,\vec E\times\vers z/B = -\tfrac{e^2}h\,\vec E\times\vers z$. Comparison gives $C = 1$ for each filled level.

## Worked example: two bands on a square lattice

Take a square lattice of side $a$ with two states per cell, an energy scale $\varepsilon$ and a number $m$:

$$
H_{\vec k} = \varepsilon\begin{pmatrix}d_z&d_x-\mathrm id_y\\ d_x+\mathrm id_y&-d_z\end{pmatrix},\qquad
\begin{aligned}d_x&=\sin k_xa\\ d_y&=\sin k_ya\\ d_z&=m+\cos k_xa+\cos k_ya\end{aligned}
$$

This is the Qi-Wu-Zhang model. The energies are $\pm\varepsilon|\vec d|$. The gap closes only where all three components vanish. The first two vanish at four points of the zone, and there $d_z$ is $m+2$ at $(0,0)$, $m$ at $(\pi/a,0)$ and at $(0,\pi/a)$, and $m-2$ at $(\pi/a,\pi/a)$. So the gap closes at $m = -2$, $0$ and $2$.

**Following the integer.** Near each point $H_{\vec k}$ has the form of a gapped valley, with $M = \varepsilon d_z$, $\hbar v = \varepsilon a$, and index $\tau = +1$ at $(0,0)$ and $(\pi/a,\pi/a)$, where the signs of the slopes of $d_x$ and $d_y$ are equal. At the other two points the slopes have opposite signs and $\tau = -1$. The flux of the lower band near such a point is $\tau\pi\,\mathrm{sgn}\,M$. When $M$ goes from negative to positive, it jumps by $2\pi\tau$ and $C$ by $\tau$.

For $m\to-\infty$ the states do not depend on $\vec k$ and $C = 0$. Crossing $m = -2$ adds $1$. Crossing $m = 0$ involves two points with $\tau = -1$ and adds $-2$. Crossing $m = 2$ adds $1$ again. For the lower band:

| Interval | $m<-2$ | $-2<m<0$ | $0<m<2$ | $m>2$ |
|---|---|---|---|---|
| $C$ | $0$ | $1$ | $-1$ | $0$ |

**By computer.** The sum of $\Phi_p$ gives these values directly from the eigenvectors, and the opposite ones for the upper band. For $m = -1$ compare it with a plain sum of $F$ over the same grid:

| Grid | $\sum\Phi_p/2\pi$ | sum of $F$ over the points$\,/2\pi$ |
|---|---|---|
| $4\times4$ | $1.000000$ | $1.2824$ |
| $6\times6$ | $1.000000$ | $1.0654$ |
| $10\times10$ | $1.000000$ | $1.0040$ |
| $20\times20$ | $1.000000$ | $1.000004$ |

The first column is an integer on any grid, as the proof requires. On a grid that is too coarse it can be the wrong integer: near a transition, at $m = -0.1$, a $3\times3$ grid gives $-1$ and a $4\times4$ grid gives $1$.

**Pumping.** We also solved the time-dependent Schrödinger equation for $m = -1$ with a slow field that carries $k_x$ once across the zone. The electrons of the filled band moved along $y$ by $1.0002$ lattice constants on average, in the direction given by the anomalous velocity.

## Consequences and limits

**Edge channels.** A vacuum has $C = 0$. At the border of a crystal with $C\neq0$ the integer must change, so the gap must close there. Conducting states run along the edge, and the numbers going the two ways differ by $|C|$. For a strip $30$ cells wide with $m = -1$ the computed spectrum has states at zero energy; with $m = -3$ nothing lies within $1.0\,\varepsilon$ of zero.

**Time reversal.** With time-reversal symmetry $F_n(-\vec k) = -F_n(\vec k)$ and the integral is zero. A nonzero $C$ requires that this symmetry be broken, usually by a magnetic field or by magnetic order. Duncan Haldane showed in 1988, with a honeycomb model, that no net magnetic field is needed. The quantized value without an applied field has been observed in thin films of $\mathrm{(Bi,Sb)_2Te_3}$ doped with chromium, where the Hall resistance reaches $h/e^2 = 25.8\unit{k\Omega}$.

**Temperature.** The conductance is quantized only if the bands are full. At a temperature where $k_\text{B}T$ is comparable with the gap, partly filled bands spoil it.

## Common mistakes

- **Concluding that a zero Chern number means zero curvature.** In a crystal with two opposite valleys the curvature is large and the integral vanishes.
- **Integrating over part of the zone.** The flux of a single valley is not an integer. For the conduction band of the lattice model of the previous page it is $-0.545\pi$ over the half of the zone around the corners $K$.
- **Quoting the sign without the convention.** It changes with the sign of $\vec A$, the orientation of the axes and the definition of $\sigma_{xy}$. Only relative signs and $|C|$ are universal.
- **Using it in the wrong dimension.** It needs a closed surface. In one dimension the Zak phase plays a different part, and its quantization requires a symmetry.

## Connections

The *Integer quantum Hall effect* is the best known realization, with a precision that comes from topology and not from the purity of the sample. *Topological insulators* have $C = 0$ and are classified by another invariant, protected by time reversal. In *Weyl semimetals* the Chern number of a small sphere around a band crossing counts the charge of a source of curvature.
