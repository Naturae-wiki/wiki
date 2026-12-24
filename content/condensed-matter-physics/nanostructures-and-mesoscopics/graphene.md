---
id: condensed-matter-physics/nanostructures-and-mesoscopics/graphene
title: Graphene
summary: A one-atom-thick carbon honeycomb lattice with massless Dirac electrons and unusual transport properties.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/tight-binding-model
  - condensed-matter-physics/topological-phases/berry-curvature-of-bloch-bands
tags: [condensed-matter, graphene, dirac-electrons, honeycomb-lattice, berry-phase]
aliases: [grafene]
references:
  - title: Band-selective simulation of photoelectron intensity and converging Berry phase in trilayer graphene
    author: H. Im et al.
    url: https://arxiv.org/abs/2408.07557
    license: CC-BY-4.0
    note: Checked the pseudospin locked to the momentum, its single winding and the Berry phase π of one layer, and the size of the hopping energy (3.1 eV).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Graphene is a single layer of carbon atoms arranged in hexagons, like one sheet of a crystal of graphite. It is only one atom thick, and its electrons are not like those of an ordinary metal or semiconductor. Near the Fermi energy their energy is proportional to their momentum, as for light, instead of its square. They have no effective mass in the usual sense, and all move at the same speed, about $1/300$ of the speed of light. This follows from the geometry of the honeycomb and from one electron per atom.

## The idea in words

Each carbon atom uses three of its four outer electrons for strong bonds in the plane. The fourth occupies a $p$ orbital that points out of the plane, called $\pi$, and hops from atom to atom.

The honeycomb is not a Bravais lattice. As explained in [crystal lattices](../crystal-structure/crystal-lattices.md), it has two atoms per cell, $A$ and $B$, and every $A$ has three $B$ neighbours. Two orbitals per cell give two bands. For most wave vectors, hopping mixes $A$ and $B$ and separates the bands. At special wave vectors, however, the contributions of the three neighbours have phases $0$, $120^\circ$ and $240^\circ$, and their sum is zero. There the bands touch. With one electron per atom the lower band is full and the upper one empty, so the Fermi energy lies exactly at the contact points.

## Precise statement

The lattice constant is $a = 0.246\unit{nm}$ and the distance between neighbours $a/\sqrt3 = 0.142\unit{nm}$. The vectors from an $A$ atom to its three neighbours are $\vec\delta_{1,2} = a(\pm\tfrac12,\tfrac1{2\sqrt3})$ and $\vec\delta_3 = a(0,-\tfrac1{\sqrt3})$. Let the on-site energy be zero and the hopping energy $t\approx2.8\unit{eV}$. The [tight-binding](../electrons-in-solids/tight-binding-model.md) matrix is

$$
H_{\vec k} = -t\begin{pmatrix}0&f(\vec k)\\ f^*(\vec k)&0\end{pmatrix},\qquad f(\vec k) = \sum_{j=1}^3e^{\mathrm i\vec k\cdot\vec\delta_j},\qquad E_\pm = \pm t\,|f(\vec k)| .
$$

The bands touch at the corners of the hexagonal Brillouin zone. Only two corners are inequivalent, $K = (\tfrac{4\pi}{3a},0)$ and $K' = -K$. They are the **Dirac points**. Near them, with $\vec q$ the wave vector measured from the corner,

$$
E_\pm(\vec q) = \pm\hbar v_\text F|\vec q|,\qquad v_\text F = \frac{\sqrt3\,a\,t}{2\hbar} ,
$$

where $v_\text F$ is the **Fermi velocity**.

## Derivation

**The contact points.** At $K$ the phases $\vec K\cdot\vec\delta_j$ are $\tfrac{2\pi}3$, $-\tfrac{2\pi}3$ and $0$. The three exponentials are the cube roots of one, whose sum is zero, so $f(\vec K) = 0$.

**Expansion.** For small $\vec q$, $f(\vec K+\vec q)\approx\mathrm i\sum_j(\vec q\cdot\vec\delta_j)\,e^{\mathrm i\vec K\cdot\vec\delta_j}$. The $q_x$ part contains $\tfrac a2(e^{2\pi\mathrm i/3}-e^{-2\pi\mathrm i/3}) = \tfrac a2\,\mathrm i\sqrt3$. The $q_y$ part contains $\tfrac a{2\sqrt3}(e^{2\pi\mathrm i/3}+e^{-2\pi\mathrm i/3})-\tfrac a{\sqrt3} = -\tfrac{\sqrt3}2a$. Together

$$
f\approx-\frac{\sqrt3}2\,a\,(q_x+\mathrm iq_y) ,\qquad
H_{K+\vec q}\approx\hbar v_\text F\begin{pmatrix}0&q_x+\mathrm iq_y\\ q_x-\mathrm iq_y&0\end{pmatrix} .
$$

The eigenvalues are $\pm\hbar v_\text F|\vec q|$. Around $K'$ the same holds with $q_x$ replaced by $-q_x$. The matrix has the form of the Dirac equation for a particle without mass in two dimensions, with $v_\text F$ in place of the speed of light. The two components are not a real spin. They are the amplitudes on $A$ and $B$, and are called **pseudospin**.

**Berry phase.** Let $\theta$ be the direction of $\vec q$. Near $K$ the eigenstates are

$$
u_\pm = \frac1{\sqrt2}\begin{pmatrix}1\\ \pm e^{-\mathrm i\theta}\end{pmatrix},\qquad A_\theta = \mathrm i\,\langle u|\partial_\theta u\rangle = \frac12 .
$$

A turn around $K$ gives $\gamma = \oint A_\theta\,\dd\theta = \pi$. Around $K'$ one finds $-\pi$, which is the same phase. The [Berry curvature](../topological-phases/berry-curvature-of-bloch-bands.md) is zero everywhere away from the contact point, and yet the state changes sign in a turn. Computed from products of overlaps with the full $H_{\vec k}$, the phase is $\pi$ to machine precision, for circles of radius $0.1$ and $1\unit{nm^{-1}}$ alike. Around $\vec k = 0$ it is $0$.

![Left: the two bands of graphene along the path from Γ to K, M and Γ; they touch at K, where the dashed straight lines show the linear approximation. Right: contours of equal energy of the upper band around K, nearly circular at 0.5 eV and triangular at 2 eV; arrows on the middle contour show the relative phase of the amplitudes on the two sublattices, which turns once in a trip around K](../../../figures/condensed-matter-physics/nanostructures-and-mesoscopics/graphene-dirac-cones.svg)

## Worked example: numbers for a doped sheet

**Velocity.** With $t = 2.8\unit{eV}$, $\hbar v_\text F = 0.597\unit{eV\,nm}$ and $v_\text F = 9.1\times10^5\unit{m/s}$. Experiments give about $1.0\times10^6\unit{m/s}$, which corresponds to $t = 3.1\unit{eV}$. We use the measured value below.

**Filling.** A voltage on a nearby metal plate adds electrons. States have two spin directions and two valleys, so the density $n$ of added electrons per unit area satisfies $n = 4\,\pi k_\text F^2/(2\pi)^2$, and $k_\text F = \sqrt{\pi n}$. Here $k_\text F$ is measured from the corner. For $n = 10^{16}\unit{m^{-2}}$ (that is $10^{12}\unit{cm^{-2}}$), $k_\text F = 0.177\unit{nm^{-1}}$ and

$$
E_\text F = \hbar v_\text F\sqrt{\pi n} = 117\unit{meV} .
$$

This is well above $k_\text{B}T = 26\unit{meV}$ at room temperature. The energy grows as $\sqrt n$, whereas in an ordinary two-dimensional gas it grows as $n$. A negative voltage removes electrons, and the current is then carried by holes in the lower band.

**Mass.** The curvature of the band gives no useful mass here. The mass that sets the frequency of circular motion in a magnetic field is $m_\text c = \hbar k_\text F/v_\text F$, which for this density is $0.021\,m_e$. It depends on the density as $\sqrt n$. This dependence was observed in 2005 and is direct evidence of the linear bands.

**Density of states.** From $n = E^2/(\pi\hbar^2v_\text F^2)$ the number of states per unit energy and area is $g(E) = 2|E|/(\pi\hbar^2v_\text F^2)$. It vanishes at the Dirac point. Graphene is a semimetal: it has no gap, and no states exactly where the bands meet.

## Unusual transport

**Landau levels.** In a magnetic field $B$ perpendicular to the sheet, the area $S$ enclosed by an orbit in $\vec k$ space is quantized as $S = \tfrac{2\pi eB}\hbar\big(N+\tfrac12-\tfrac\gamma{2\pi}\big)$, with $N = 0,1,2,\dots$ In an ordinary gas $\gamma = 0$. Here $\gamma = \pi$ cancels the $\tfrac12$. With $S = \pi E^2/(\hbar v_\text F)^2$,

$$
E_N = \pm v_\text F\sqrt{2e\hbar BN} .
$$

This semiclassical argument happens to give the exact levels of the linear model. At $10\unit T$ the first level is at $115\unit{meV}$. In a semiconductor with $m^* = 0.067\,m_e$ the spacing would be $17\unit{meV}$. The large value is why quantized Hall conductance has been seen in graphene even at room temperature.

There is a level at zero energy, shared equally between electrons and holes. Each level has degeneracy $4eB/h$, so filling half of the zero level gives half a step, and the Hall conductance takes the values

$$
|\sigma_{xy}| = \frac{4e^2}h\left(N+\tfrac12\right) .
$$

Two groups reported this sequence in 2005 as the signature of massless electrons and of the Berry phase $\pi$.

**No backscattering.** A smooth disturbance does not distinguish $A$ from $B$ and does not mix the valleys. The probability that it turns an electron by an angle $\theta$ contains the factor $|\langle u(\theta)|u(0)\rangle|^2 = \cos^2(\theta/2)$, which is zero for $\theta = 180^\circ$. For the same reason an electron that meets a potential step head-on passes with certainty, the *Klein paradox* in a solid. Mobilities above $20\unit{m^2/(V\,s)}$ have been measured in suspended sheets.

**Light.** A sheet absorbs a fraction $\pi\alpha = 2.3\%$ of visible light, where $\alpha$ is the fine-structure constant. Neither $t$ nor $a$ appears in the result.

## Checks

**Dimensions.** $at/\hbar$ is a length times an energy over an action, which is a velocity.

**Range of the linear law.** At $q = 0.5\unit{nm^{-1}}$ the lattice energies along $q_x$ are $0.293$ and $0.303\unit{eV}$ on the two sides of $K$, against $0.298$ from the linear formula. At $1.7\unit{nm^{-1}}$ they are $0.95$ and $1.07\unit{eV}$ instead of $1.01$. The error is below $4\%$ up to $0.6\unit{eV}$ and reaches $7\%$ at $1\unit{eV}$.

**Extremes.** At $\vec k = 0$, $|f| = 3$ and the energies are $\pm3t = \pm8.4\unit{eV}$. The overlap of the orbitals, neglected here, makes the real bands asymmetric at such energies.

## Common mistakes and limits

- **Placing the Dirac points at the centre of the zone.** They are at the corners, and $\vec q$ is not the full wave vector.
- **Saying that the electrons are relativistic.** They are slow compared with light. Only the form of the equation is the same.
- **Confusing pseudospin with spin.** The real spin only doubles the number of states here.
- **Regarding the contact as accidental.** Leaving aside the very weak spin-orbit coupling, time reversal and inversion together protect it. If $A$ and $B$ become inequivalent, as in boron nitride, a gap opens and the curvature becomes nonzero.
- **Expecting a good transistor switch.** Without a gap the current cannot be turned off completely.
- **Trusting the model at the Dirac point.** Charged impurities in the support create puddles of electrons and holes, and the interaction between electrons changes the velocity.

## Connections

The page joins the [tight-binding model](../electrons-in-solids/tight-binding-model.md) with the geometry of [Bloch states](../electrons-in-solids/blochs-theorem.md). The half-integer sequence is a variant of the *Integer quantum Hall effect*. Rolled into a cylinder, the sheet becomes one of the *carbon nanotubes*. Adding spin-orbit coupling to the same lattice gave the first model of a *topological insulator* protected by time reversal.
