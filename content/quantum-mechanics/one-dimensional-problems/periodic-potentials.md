---
id: quantum-mechanics/one-dimensional-problems/periodic-potentials
title: Periodic potentials
summary: Motion in a lattice of identical wells, giving Bloch states and energy bands separated by gaps.
prerequisites:
  - quantum-mechanics/one-dimensional-problems/potential-barrier-and-tunneling
tags: [quantum-mechanics, bloch-states, energy-bands, kronig-penney-model]
aliases: [potenziali periodici, modello di Kronig-Penney]
references:
  - title: Particle in a one-dimensional lattice
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Particle_in_a_one-dimensional_lattice
    license: CC-BY-SA-4.0
    note: Checked the Bloch form, the ring condition that quantizes the wavenumber, and that gaps occur where the right side leaves the range from -1 to 1.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An electron in a crystal meets the same potential again and again, once for each atom. One might expect it to be scattered at every atom and to make little progress. Quantum mechanics gives a different answer. In a perfectly regular lattice there are states that extend through the whole crystal and carry a current without decaying. They exist only in certain intervals of energy, the **bands**, separated by forbidden intervals, the **gaps**. A one-dimensional row of barriers is enough to show how both arise.

## The idea in words

There are two ways to picture the origin of bands.

**From separate wells.** Take $N$ identical wells far apart. Each has the same bound levels. Bring them closer until the particle can [tunnel](potential-barrier-and-tunneling.md) between neighbours. The $N$ equal levels combine and split into $N$ slightly different ones. For large $N$ they fill an interval so densely that it can be treated as continuous: a band. Easier tunneling makes a wider band.

**From a free particle.** Take a free wave and add weak barriers with spacing $d$. Each reflects a small part of the wave. The reflections usually have different phases and cancel. If the wavelength $\lambda$ satisfies $n\lambda = 2d$ with $n$ a whole number, reflections from successive barriers add up. A travelling wave cannot survive, and a gap opens near that energy.

## Precise statement

Let the potential have **period** $d$ (metres): $V(x+d) = V(x)$ for every $x$. The stationary states that remain bounded at infinity can be chosen in the **Bloch form**
$$
\psi_q(x+d) = e^{\mathrm iqd}\,\psi_q(x)
$$
with a real **Bloch wavenumber** $q$, in $\mathrm{m^{-1}}$. Equivalently $\psi_q(x) = e^{\mathrm iqx}u(x)$, where $u$ has the period of the lattice. The probability density is the same in every cell. Changing $q$ by $2\pi/d$ leaves $e^{\mathrm iqd}$ unchanged, so it is enough to take $-\pi/d<q\le\pi/d$, an interval called the first **Brillouin zone**.

For identical barriers, let $\tau = t\,e^{\mathrm ikb}$ be the transmitted wave at the far edge of one barrier of width $b$, as on the [barrier page](potential-barrier-and-tunneling.md). Here $t$ is the transmission amplitude and $k = \sqrt{2mE}/\hbar$ is the wavenumber in the flat regions, of width $w$, between the barriers. The period is $d = b+w$. The energy $E$ is allowed if and only if
$$
\cos qd = D(E),\qquad D(E) = \mathrm{Re}\,\frac{e^{-\mathrm ikw}}{\tau}
$$
has a real solution $q$, that is if $|D(E)|\le1$. For rectangular barriers of height $V_0>E$, with $\kappa = \sqrt{2m(V_0-E)}/\hbar$, this is the **Kronig-Penney** condition
$$
\cos qd = \cosh\kappa b\,\cos kw+\frac{\kappa^2-k^2}{2k\kappa}\,\sinh\kappa b\,\sin kw
$$

## Derivation

**Two solutions for one barrier.** The stationary equation is of second order, so at each energy every solution is a combination of two independent ones. The first is the wave arriving from the left: $e^{\mathrm ikx}+r\,e^{-\mathrm ikx}$ before the barrier, where $r$ is the reflection amplitude, and $\tau\,e^{\mathrm ik(x-b)}$ after it, with $x$ measured from the left edge. The potential is real, so the complex conjugate of this solution is also a solution, and it is the second one.

**One step along the lattice.** Before a barrier write $\psi = A\,e^{\mathrm ikx}+B\,e^{-\mathrm ikx}$. Before the next one use $x' = x-d$ and write $\psi = A'e^{\mathrm ikx'}+B'e^{-\mathrm ikx'}$. Since $x-b = x'+w$, the first solution has $(A,B) = (1,r)$ and $(A',B') = (s,0)$, where $s = \tau e^{\mathrm ikw}$. The conjugate has $(A,B) = (r^*,1)$ and $(A',B') = (0,s^*)$.

**States that repeat up to a factor.** Look for a combination $c_1$(first)$\,+\,c_2$(second) for which $(A',B') = \lambda\,(A,B)$, where the number $\lambda$ is not the wavelength used above. The two components give
$$
c_1s = \lambda(c_1+c_2r^*),\qquad c_2s^* = \lambda(c_1r+c_2)
$$
A nonzero solution exists if $(\lambda-s)(\lambda-s^*)-\lambda^2|r|^2 = 0$. Use $|s|^2 = |\tau|^2 = 1-|r|^2$ and divide by $\lambda|s|^2$:
$$
\lambda+\frac1\lambda = \frac{2\,\mathrm{Re}\,s}{|s|^2} = 2\,\mathrm{Re}\,\frac1s = 2D(E)
$$
The equation is quadratic in $\lambda$ and the product of its two roots is $1$. If $|D|\le1$ the roots are $e^{\pm\mathrm iqd}$ with $\cos qd = D$: these are the Bloch states, moving to the right and to the left. If $|D|>1$ the roots are real, one larger and one smaller than $1$ in absolute value. Such solutions grow without limit in one direction, so no state of an infinite lattice has that energy.

**Rectangular barriers.** The barrier page found $1/\tau = \cosh\kappa b+\tfrac{\mathrm i}{2}\big(\tfrac\kappa k-\tfrac k\kappa\big)\sinh\kappa b$. Multiplying by $e^{-\mathrm ikw} = \cos kw-\mathrm i\sin kw$ and taking the real part gives the Kronig-Penney condition. Above the barrier $\kappa = \mathrm i\sqrt{2m(E-V_0)}/\hbar$, and the hyperbolic functions become trigonometric.

**Why there are gaps.** Write $\tau = |t|\,e^{\mathrm i\varphi}$. Then
$$
D(E) = \frac{\cos(kw+\varphi)}{|t|}
$$
Where the cosine reaches $\pm1$, $|D| = 1/|t|$, which exceeds $1$ whenever the barrier reflects at all. Each of these points lies inside a gap.

## Worked example: barriers 2 eV high

An electron moves among barriers with $V_0 = 2\unit{eV}$ and $b = 0.2\unit{nm}$, separated by wells with $w = 0.8\unit{nm}$, so $d = 1\unit{nm}$.

At $E = 0.32\unit{eV}$, $k = 2.898\unit{nm^{-1}}$ and $\kappa = 6.640\unit{nm^{-1}}$. Then $kw = 2.318$, $\kappa b = 1.328$ and
$$
D = 2.019\times(-0.680)+0.927\times1.754\times0.733 = -0.18
$$
The energy is allowed, with $qd = \arccos(-0.18) = 1.75$ and $q = 1.75\unit{nm^{-1}}$. At $E = 0.6\unit{eV}$ the same calculation gives $D = -1.85$, and the energy is forbidden. Solving $D = \pm1$ numerically gives the band edges.

| Band | From (eV) | To (eV) | Gap above (eV) |
|---|---|---|---|
| 1 | $0.243$ | $0.398$ | $0.578$ |
| 2 | $0.976$ | $1.590$ | $0.641$ |
| 3 | $2.231$ | $3.563$ | $0.512$ |

![Left: the function D of the energy, with the limits −1 and 1 dashed; energies where it lies outside the limits are shaded and are gaps. Right: the resulting energies against the Bloch wavenumber, solid, with the folded parabola of the free electron dotted. The first gap extends from 0.40 to 0.98 eV](../../../figures/quantum-mechanics/one-dimensional-problems/kronig-penney-bands.svg)

One well of width $0.8\unit{nm}$ and depth $2\unit{eV}$ has levels at $0.320$ and $1.207\unit{eV}$. Each lies inside one of the first two bands. The third band is above the barriers, and gaps persist there because the waves are still partly reflected.

## Counting states, velocity and effective mass

**How many states.** Close a row of $N$ cells into a ring. The wave function must return to itself after $N$ periods, so $e^{\mathrm iqNd} = 1$ and $q = 2\pi j/(Nd)$ with $j$ an integer. The first Brillouin zone contains exactly $N$ such values. Each band therefore holds $N$ states, or $2N$ electrons when the two spin directions are counted.

**Velocity.** A packet of Bloch states moves with the group velocity $v = \tfrac1\hbar\,\dd E/\dd q$. It is zero at the band edges, where the states are standing waves.

**Effective mass.** Near a band edge at $q_0$ the energy is approximately $E_\text{edge}+\hbar^2(q-q_0)^2/2m^*$. This defines the **effective mass** $m^*$. Expanding $\cos qd = D(E)$ around the bottom of the first band gives $m^* = 1.37\,m$ in the example. At the top of a band $m^*$ is negative: the energy decreases as $q$ moves away from the edge.

## Checks

**Dimensions.** $kw$, $\kappa b$ and $qd$ are pure numbers, and so is $D$.

**No barriers.** For $V_0\to0$, $\tau = e^{\mathrm ikb}$ and $D = \cos kd$. Then $q = \pm k$ up to multiples of $2\pi/d$, every positive energy is allowed, and the free parabola returns.

**Weak barriers.** First-order perturbation theory predicts a first gap of $\tfrac{2V_0}{\pi}\sin\tfrac{\pi b}{d}$. For $V_0 = 0.1\unit{eV}$ this is $0.0374\unit{eV}$, and the exact condition gives $0.0370\unit{eV}$.

**Thick barriers.** With $b = 0.8\unit{nm}$ the first band extends from $0.3186$ to $0.3215\unit{eV}$. It is $2.9\unit{meV}$ wide, against $156\unit{meV}$ before, and closes around the level of the isolated well.

## Common mistakes and limits

- **Treating $\hbar q$ as the momentum.** A Bloch state is not a momentum eigenstate, and $q$ is defined only up to $2\pi/d$. The quantity $\hbar q$ is called crystal momentum.
- **Thinking that gaps need energies below the barriers.** Any reflection is enough, as the third gap shows.
- **Taking $\psi_q$ to be periodic.** Only $u(x)$ and $|\psi_q|^2$ are. The state itself gains the phase $e^{\mathrm iqd}$ in each cell.
- **Expecting gaps to be strictly empty in a real sample.** Surfaces and impurities break the periodicity and can place localized states inside a gap.

The model has one dimension, one electron and a rigid lattice. It leaves out the repulsion between electrons and the vibrations of the atoms. In three dimensions bands of different directions can overlap, so a gap at one $q$ does not guarantee a gap in the whole spectrum.

## Connections

The calculation uses only the amplitudes $r$ and $t$ of a single [barrier](potential-barrier-and-tunneling.md) and the levels of a single [finite well](finite-square-well.md). In solid-state physics the periodic structure comes from [crystal lattices](../../condensed-matter-physics/crystal-structure/crystal-lattices.md). There *Bloch's theorem* extends the first result to three dimensions, and the *Tight-binding model* develops the picture of coupled wells. The electrons of the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md) fill the bands from below. A crystal with only full and empty bands is an insulator or a semiconductor, and one with a partly filled band is a metal, the subject of *Metals, insulators and semiconductors*.
