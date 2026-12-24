---
id: condensed-matter-physics/topological-phases/topological-insulators
title: Topological insulators
summary: Materials insulating in the bulk with protected conducting surface or edge states guaranteed by symmetry and topology.
prerequisites:
  - condensed-matter-physics/topological-phases/chern-number
tags: [condensed-matter, topological-insulator, time-reversal, edge-states, spin-orbit-coupling]
aliases: [isolanti topologici, isolante topologico]
references:
  - title: Topological insulator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Topological_insulator
    license: CC-BY-SA-4.0
    note: Checked the 2005 proposal of Kane and Mele, HgTe wells in 2007 as first two-dimensional case, Bi-Sb as first three-dimensional one, and the spin locked at right angles to the momentum.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An ordinary insulator has an energy gap everywhere. A topological insulator has a gap inside, but its boundary conducts. A two-dimensional one has conducting edges, a three-dimensional one a conducting surface. The boundary states are not due to impurities or to the way the crystal was cut. They are required by a property of the filled bands, and they survive as long as the gap stays open and the system is symmetric under time reversal.

## The idea in words

A crystal with a nonzero [Chern number](chern-number.md) has edge channels that run one way. It needs broken time-reversal symmetry, because reversing the motion would reverse the channels.

Now stack two such crystals. In the first, for electrons with spin up, the channel at a given edge runs upwards. In the second, for spin down, the parameters are the time-reversed ones, and the channel runs downwards. The pair is symmetric under time reversal. The total Chern number is zero, and with it the Hall conductance. Still, each edge carries two counter-propagating channels of opposite spin, called **helical** edge states. Spin-orbit coupling, which acts on opposite spins like opposite magnetic fields, can produce this situation without any magnet.

In a real crystal the spin along a fixed axis is not conserved, and the two copies mix. One would expect the two channels to mix too and open a gap. Time reversal prevents this for a single pair, but not for two pairs. What counts is therefore whether the number of pairs is odd or even. The invariant is not an integer but a parity, written $\mathbb Z_2$.

## Precise statement

For an electron with spin one half, time reversal is the operator $\Theta = \mathrm i\sigma_yK$, where $\sigma_y$ is a Pauli matrix acting on the spin and $K$ is complex conjugation. It is antiunitary, $\langle\Theta\phi|\Theta\chi\rangle = \langle\chi|\phi\rangle$, and

$$
\Theta^2 = -1 .
$$

It reverses the wave vector and the spin. A crystal is symmetric if $\Theta H_{\vec k}\Theta^{-1} = H_{-\vec k}$.

Consider non-interacting electrons in a two-dimensional crystal with this symmetry and a gap. Count the pairs of states, related by $\Theta$, that cross the gap along one edge. The number depends on the details of the edge, but its parity does not: it is fixed by the filled bands of the bulk. The invariant is $\nu = 0$ for an even number and $\nu = 1$ for an odd one. The crystal with $\nu = 1$ is a **two-dimensional topological insulator**, or quantum spin Hall insulator. Two special cases give $\nu$ directly from the bulk:

- if the spin component $s_z$ is conserved, $\nu = C_\uparrow \bmod 2$, with $C_\uparrow = -C_\downarrow$ the Chern number of the spin-up bands;
- if the crystal has an inversion centre, $(-1)^\nu$ is the product of the parities $\pm1$ of the filled bands, one factor for each pair of bands related by $\Theta$, over the four points with $\vec k$ equivalent to $-\vec k$. This is the criterion of Fu and Kane, which we quote without proof.

## Why a single pair is protected

**Kramers' theorem.** Let $|\psi\rangle$ be a state of energy $E$ of a symmetric Hamiltonian. Then $\Theta|\psi\rangle$ has the same energy. By antiunitarity with $\phi = \psi$ and $\chi = \Theta\psi$,

$$
\langle\Theta\psi|\Theta^2\psi\rangle = \langle\Theta\psi|\psi\rangle .
$$

The left side is $-\langle\Theta\psi|\psi\rangle$ because $\Theta^2 = -1$. So $\langle\Theta\psi|\psi\rangle = 0$: the two states are different, and the level is at least doubly degenerate.

Along an edge the wavenumber $k$ and $-k$ are exchanged by $\Theta$. At $k = 0$ and $k = \pi/a$ they coincide, so there the levels come in degenerate pairs. The two lines of a helical pair cross at such a point, and no symmetric change of the Hamiltonian can separate them there.

**No backscattering.** Let $V$ be any symmetric perturbation, for instance a non-magnetic impurity, so that $\Theta V = V\Theta$. The amplitude for turning $|\psi\rangle$ into its reversed partner is

$$
\langle\Theta\psi|V\psi\rangle = \langle\Theta V\psi|\Theta^2\psi\rangle = -\langle V\Theta\psi|\psi\rangle = -\langle\Theta\psi|V\psi\rangle = 0 .
$$

An electron in a single helical channel cannot be turned back elastically. With two pairs, a state may scatter into the reversed partner of the *other* pair. That amplitude is not forbidden, and a gap can open.

## Worked example: two copies of the lattice model

Take for spin up the matrix $h(\vec k) = \varepsilon\,\vec d\cdot\vec\sigma$ of the [Chern number](chern-number.md) page, where now $\vec\sigma$ acts on the two orbitals of a cell, with $d_x = \sin k_xa$, $d_y = \sin k_ya$, $d_z = m+\cos k_xa+\cos k_ya$. For spin down take $h^*(-\vec k)$:

$$
H_{\vec k} = \begin{pmatrix}h(\vec k)&0\\0&h^*(-\vec k)\end{pmatrix} .
$$

The filled spin-up band has $C_\uparrow = 1$ for $-2<m<0$, $-1$ for $0<m<2$, and $0$ outside. The invariant is $\nu = 1$ for $0<|m|<2$ and $\nu = 0$ for $|m|>2$.

**Check by parity.** Inversion exchanges the sign of one orbital: $\sigma_zh(-\vec k)\sigma_z = h(\vec k)$. At the four special points $h = \varepsilon d_z\sigma_z$, and the filled state has parity $-\mathrm{sgn}\,d_z$. The values of $d_z$ are $m+2$, $m$, $m$, $m-2$. The product of the parities is $\mathrm{sgn}[m^2(m^2-4)]$, negative exactly when $0<|m|<2$.

**Edge states.** Let the crystal occupy $x>0$. Near $k_x = 0$, for $m$ close to $-2$ and $k_y=0$, a spin-up state at zero energy obeys

$$
\big(-\mathrm i a\,\sigma_x\partial_x+M(x)\,\sigma_z\big)f = 0\quad\Longrightarrow\quad \partial_xf = -\frac{M(x)}a\,\sigma_yf ,
$$

with $M = m+2>0$ in the crystal and $M<0$ in the vacuum. The solution with $\sigma_yf = f$ decays on both sides. The term $\varepsilon\sin(k_ya)\,\sigma_y$ then gives the energy $E_\uparrow = +\varepsilon\sin k_ya$. For spin down the sign of $\sigma_x$ is reversed, the solution has $\sigma_yf = -f$, and $E_\downarrow = -\varepsilon\sin k_ya$. At this edge spin up moves towards $+y$ and spin down towards $-y$. On the lattice these energies are exact for a wide strip, and the states exist where $|m+\cos k_ya|<1$.

![Left: for m = −1 the shaded bulk energies leave a gap, crossed by an edge state with spin up, solid, and one with spin down, dashed, meeting at zero wave number. Centre: for m = −3 the gap is empty. Right: at each edge of the strip the two spins move in opposite directions, and the directions are exchanged between the two edges](../../../figures/condensed-matter-physics/topological-phases/helical-edge-spectrum.svg)

**A test of the protection.** We added to a strip with $m=-1$ a random coupling of strength $0.2\,\varepsilon$ that mixes orbitals and spins. When the coupling is symmetric under $\Theta$, the two edge levels at $k_y = 0$ still coincide within rounding errors. When it is odd under $\Theta$, as a magnetic perturbation would be, the levels of an edge are separated by a gap. Its size depends on the random numbers; in our sample it was about $0.25\,\varepsilon$.

**A real case.** Quantum wells of $\mathrm{HgTe}$ thicker than $6.3\unit{nm}$ have inverted bands. For a $7\unit{nm}$ well, calculations give $\hbar v = 0.365\unit{eV\,nm}$ and a half-gap $|M|$ of $10\unit{meV}$. The edge states move at $v = 5.5\times10^5\unit{m/s}$ and decay over $\hbar v/|M| = 36.5\unit{nm}$. Each of the two edges contributes one channel in the direction of the current, with conductance $e^2/h$. A two-terminal sample should show

$$
G = \frac{2e^2}h = 77.5\unit{\mu S},\qquad \frac1G = 12.9\unit{k\Omega} .
$$

A value close to this, independent of the width of the sample, was observed in 2007. Thinner wells were insulating. Kane and Mele had proposed the first model of this kind in 2005, for graphene with spin-orbit coupling.

## Three dimensions

In a three-dimensional crystal the same reasoning applies to a surface. The main $\mathbb Z_2$ invariant, called strong, is $1$ when the closed curves of surface states at the Fermi energy enclose an odd number of the points where $\vec k$ and $-\vec k$ coincide. The simplest case is a single cone,

$$
H_\text{surf} = \hbar v\,(\sigma_xk_y-\sigma_yk_x),\qquad E = \pm\hbar v|\vec k| .
$$

The spin is perpendicular to $\vec k$. Time reversal forbids a constant term proportional to $\sigma_z$, which would open a gap, because $\sigma_z$ is odd. Going around the cone the spin turns once and the [Berry phase](berry-curvature-of-bloch-bands.md) has modulus $\pi$.

The first example found was an alloy of bismuth and antimony. Bismuth selenide, $\mathrm{Bi_2Se_3}$, is simpler, with one cone and a gap of about $0.3\unit{eV}$. With the measured $v\approx5\times10^5\unit{m/s}$, a Fermi energy $0.2\unit{eV}$ above the crossing gives $k_\text F = 0.61\unit{nm^{-1}}$ and a density $k_\text F^2/4\pi = 2.9\times10^{16}\unit{m^{-2}}$. The factor is $4\pi$ and not $2\pi$ because each $\vec k$ holds one state, not two.

## Checks

**Dimensions.** $\hbar v/|M|$ is an energy times a length over an energy, a length. At the transition $M\to0$ it diverges: the edge states spread over the whole sample as the gap closes.

**Trivial limit.** For $|m|\to\infty$ every electron sits on one orbital, $\nu = 0$ and the edge has no states in the gap.

## Common mistakes and limits

- **Expecting conductance without resistance over any distance.** The proof covers elastic scattering of independent electrons. Inelastic processes and magnetic impurities can turn an electron back, and long edges have lower conductance than $2e^2/h$.
- **Saying that surface electrons in three dimensions cannot scatter.** Only the exact reversal $\vec k\to-\vec k$ is forbidden. Other angles are allowed.
- **Identifying the invariant with spin conservation.** The two copies are a convenient picture. The parity survives when $s_z$ is not conserved.
- **Assuming the bulk is a perfect insulator.** Crystals of $\mathrm{Bi_2Se_3}$ are often doped by defects, and the current in the bulk can hide that of the surface.

## Connections

The page extends the [Chern number](chern-number.md) to systems with time reversal. The *SSH model* is a one-dimensional relative, with a different protecting symmetry. If magnetic order opens a gap in the surface cone, that surface has half a quantum of Hall conductance. When time reversal or inversion is broken, the transition between ordinary and topological insulator can widen into an intermediate phase, a *Weyl semimetal*.
