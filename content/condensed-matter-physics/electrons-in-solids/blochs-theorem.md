---
id: condensed-matter-physics/electrons-in-solids/blochs-theorem
title: Bloch's theorem
summary: Eigenstates of an electron in a periodic potential are plane waves modulated by a lattice-periodic function, labelled by crystal momentum.
prerequisites:
  - condensed-matter-physics/crystal-structure/reciprocal-lattice
  - condensed-matter-physics/electrons-in-solids/free-fermi-gas
tags: [condensed-matter, bloch-states, energy-bands, crystal-momentum, translation-symmetry]
aliases: [teorema di Bloch, funzioni di Bloch]
references:
  - title: Bloch's theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bloch%27s_theorem
    license: CC-BY-SA-4.0
    note: Checked the statement, the proof from commuting translations, the equivalence of k and k + G, the dates 1928-29 and the earlier work of Hill, Floquet and Lyapunov.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [free Fermi gas](free-fermi-gas.md) ignores the ions of a metal altogether. This looks indefensible: an electron crossing one millimetre of copper passes millions of them, and each attracts it strongly. One would expect it to be scattered at almost every step. Bloch's theorem explains why this does not happen. When the ions are arranged periodically, the stationary states of an electron are still waves that extend through the whole crystal. They are plane waves whose shape is modified inside each cell, in the same way in every cell. A perfect crystal offers no resistance to an electron; only departures from periodicity do.

## The idea in words

Move a perfect crystal by one lattice vector and nothing changes. The probability of finding the electron, in a state labelled by its behaviour under such shifts, must then be the same in every cell. This does not force the wave function itself to repeat. A wave function may be multiplied by a phase factor, a complex number of modulus one, without any change in the probability.

Two shifts in succession must give the product of their phases, so the phase has to grow in proportion to the distance, just as in a plane wave $e^{\mathrm i\vec k\cdot\vec r}$. The wave function is therefore a plane wave times a pattern that is identical in all cells. The plane wave tells how the phase advances from cell to cell; the pattern contains the atomic detail.

![Left: the three lowest bands of an electron in a cosine potential, solid, and the free-electron parabola folded into the first Brillouin zone, dashed; the shaded interval is a gap. Right: a state of the lowest band. Its real part, solid, follows a plane wave, dashed, but is enhanced near each minimum of the potential and reduced in between; the density below repeats in every cell](../../../figures/condensed-matter-physics/electrons-in-solids/bloch-bands-and-wave-function.svg)

## Precise statement

An electron of mass $m_e$ moves in a potential energy $V(\vec r)$ with the periodicity of a Bravais lattice: $V(\vec r+\vec R) = V(\vec r)$ for every lattice vector $\vec R$. Its Hamiltonian is

$$
H = -\frac{\hbar^2}{2m_e}\nabla^2+V(\vec r).
$$

**Bloch's theorem.** The eigenfunctions of $H$ can be chosen in the form

$$
\psi_{n\vec k}(\vec r) = e^{\mathrm i\vec k\cdot\vec r}\,u_{n\vec k}(\vec r),\qquad u_{n\vec k}(\vec r+\vec R) = u_{n\vec k}(\vec r),
$$

or, equivalently, so that

$$
\psi_{n\vec k}(\vec r+\vec R) = e^{\mathrm i\vec k\cdot\vec R}\,\psi_{n\vec k}(\vec r).
$$

Here $\vec k$ is the **Bloch wave vector**, in $\mathrm{m^{-1}}$, and $\hbar\vec k$ is the **crystal momentum**. The integer $n = 1,2,3,\dots$ is the **band index**, which distinguishes states with the same $\vec k$. The energies $E_n(\vec k)$, as functions of $\vec k$, are the **energy bands**. (This $n$ is not the electron density of the Fermi gas page.)

Vectors $\vec k$ and $\vec k+\vec G$, where $\vec G$ belongs to the [reciprocal lattice](../crystal-structure/reciprocal-lattice.md), give the same phase $e^{\mathrm i\vec k\cdot\vec R}$ for all $\vec R$. They label the same states, so it is enough to take $\vec k$ in the first Brillouin zone.

## Proof

**Translations commute with $H$.** Let $T_{\vec R}$ be the operator that shifts the argument of a function: $T_{\vec R}\psi(\vec r) = \psi(\vec r+\vec R)$. The kinetic energy does not depend on the origin and $V$ is periodic, so $T_{\vec R}(H\psi) = H(T_{\vec R}\psi)$. Translations also commute with one another, because $T_{\vec R}T_{\vec R'}\psi(\vec r) = \psi(\vec r+\vec R+\vec R')$ in either order:

$$
T_{\vec R}T_{\vec R'} = T_{\vec R'}T_{\vec R} = T_{\vec R+\vec R'} .
$$

**Common eigenfunctions.** Take a crystal with $N_1$, $N_2$, $N_3$ cells along the primitive vectors $\vec a_1$, $\vec a_2$, $\vec a_3$, and periodic boundary conditions, as for the free Fermi gas. The $T_{\vec R}$ preserve the normalization of $\psi$, so they are unitary. Commuting unitary operators that also commute with $H$ can be diagonalized together with it. Within each energy level we can therefore choose states with $T_{\vec R}\psi = c(\vec R)\psi$ for every $\vec R$.

**The eigenvalues.** Applying two translations gives $c(\vec R+\vec R') = c(\vec R)c(\vec R')$. For $\vec R = n_1\vec a_1+n_2\vec a_2+n_3\vec a_3$ this implies $c(\vec R) = c(\vec a_1)^{n_1}c(\vec a_2)^{n_2}c(\vec a_3)^{n_3}$. The boundary conditions require $c(\vec a_i)^{N_i} = 1$, so $c(\vec a_i) = e^{2\pi\mathrm i l_i/N_i}$ with $l_i$ an integer. Define

$$
\vec k = \frac{l_1}{N_1}\vec b_1+\frac{l_2}{N_2}\vec b_2+\frac{l_3}{N_3}\vec b_3 ,
$$

with $\vec b_j$ the primitive vectors of the reciprocal lattice. Since $\vec a_i\cdot\vec b_j = 2\pi\delta_{ij}$, we get $c(\vec R) = e^{\mathrm i\vec k\cdot\vec R}$. This is the second form of the theorem.

**The periodic factor.** Put $u(\vec r) = e^{-\mathrm i\vec k\cdot\vec r}\psi(\vec r)$. Then

$$
u(\vec r+\vec R) = e^{-\mathrm i\vec k\cdot\vec r}e^{-\mathrm i\vec k\cdot\vec R}\,e^{\mathrm i\vec k\cdot\vec R}\psi(\vec r) = u(\vec r),
$$

which is the first form. $\blacksquare$

**Counting.** Each $l_i$ has $N_i$ different values before $\vec k$ repeats by a $\vec b_i$. So there are $N = N_1N_2N_3$ wave vectors in the zone, one per primitive cell, and each band holds $2N$ electrons, including the two spin directions.

## Why there are bands

Insert the Bloch form in $H\psi = E\psi$. Each derivative acting on $e^{\mathrm i\vec k\cdot\vec r}u$ gives the same exponential times $(\nabla+\mathrm i\vec k)u$, so

$$
\left[\frac{\hbar^2}{2m_e}(-\mathrm i\nabla+\vec k)^2+V(\vec r)\right]u_{n\vec k} = E_n(\vec k)\,u_{n\vec k}.
$$

The unknown $u$ is periodic, so this is a problem in a single cell. A wave confined to a finite region has discrete energies: these are numbered by $n$. The wave vector enters as a parameter, and in a large crystal it varies almost continuously. Each level then spreads into a continuous band. Bands may overlap or leave gaps between them.

For computation, expand in plane waves: $\psi = \sum_{\vec G}c_{\vec G}\,e^{\mathrm i(\vec k+\vec G)\cdot\vec r}$ and $V = \sum_{\vec G}V_{\vec G}\,e^{\mathrm i\vec G\cdot\vec r}$. Matching the coefficient of each exponential gives

$$
\left[\frac{\hbar^2(\vec k+\vec G)^2}{2m_e}-E\right]c_{\vec G}+\sum_{\vec G'}V_{\vec G-\vec G'}\,c_{\vec G'} = 0 .
$$

The crystal mixes only plane waves whose wave vectors differ by a $\vec G$, the same rule as in *Bragg and Laue diffraction*.

**Velocity.** Differentiate $E_n(\vec k) = \langle u|H_{\vec k}|u\rangle$, where $H_{\vec k}$ is the operator in the square bracket above and $\langle\cdot\rangle$ means the integral with $u^*$ on the left. Because $u$ is a normalized eigenfunction, the changes of $u$ do not contribute, and $\nabla_{\vec k}H_{\vec k} = \tfrac{\hbar^2}{m_e}(-\mathrm i\nabla+\vec k)$. Its mean value is $\hbar/m_e$ times that of the momentum operator in $\psi$. So the mean velocity is

$$
\vec v_n(\vec k) = \frac{\langle\vec p\,\rangle}{m_e} = \frac1\hbar\nabla_{\vec k}E_n(\vec k).
$$

It does not change with time. An electron in a Bloch state keeps moving.

## Worked example: a cosine potential

Take one dimension with $V(x) = -2U\cos(2\pi x/a)$, $a = 0.4\unit{nm}$ and $U = 1\unit{eV}$. The only nonzero coefficients are $V_{\pm1} = -U$, for $G = \pm2\pi/a = \pm15.71\unit{nm^{-1}}$. Consider $k = 0.4\times2\pi/a = 6.28\unit{nm^{-1}}$.

**By hand.** Keep the two plane waves closest in energy, $k$ and $k-2\pi/a$. Their kinetic energies are $1.504$ and $3.384\unit{eV}$. The two equations have a solution if

$$
E = \frac{1.504+3.384}2\pm\sqrt{\left(\frac{3.384-1.504}2\right)^2+1^2} = 2.444\pm1.372\unit{eV}.
$$

The lower level is $1.07\unit{eV}$. With 17 plane waves a computer gives $1.016\unit{eV}$.

**Crystal momentum is not momentum.** In the computed state the probabilities of the wave numbers $k$, $k-2\pi/a$ and $k+2\pi/a$ are $84.1\%$, $15.6\%$ and $0.3\%$. The mean momentum is $\langle p\rangle/\hbar = 3.87\unit{nm^{-1}}$, well below $k = 6.28\unit{nm^{-1}}$. The velocity is $4.5\times10^5\unit{m/s}$, against $7.3\times10^5\unit{m/s}$ for a free electron with the same $k$. The slope of the computed band gives the same value.

**The gap.** At $k = \pi/a$ the first band ends at $1.300\unit{eV}$ and the second starts at $3.294\unit{eV}$. The gap is $1.99\unit{eV}$, close to $2U$, the result of the two-wave formula when the two kinetic energies are equal. There $\langle p\rangle = 0$: the state is a standing wave.

## Checks

**Dimensions.** $\tfrac1\hbar\nabla_{\vec k}E$ has units $\mathrm{J\,m/(J\,s)} = \mathrm{m/s}$.

**No potential.** For $V = 0$ the solution is $u = $ constant and $E = \hbar^2k^2/2m_e$. Restricting $\vec k$ to the first zone folds the parabola into many bands without gaps, as the dashed lines show, but the physics is that of free electrons.

**Large crystal.** The spacing of the allowed $\vec k$ goes to zero as $N_i\to\infty$, and the choice of boundary conditions ceases to matter in the bulk.

## Common mistakes

- **Saying that $\psi$ is periodic.** Only $u$ and $|\psi|^2$ are. The function $\psi$ gains a phase from cell to cell.
- **Reading $\hbar\vec k$ as the momentum of the electron.** A Bloch state is not an eigenstate of momentum, as the example shows.
- **Thinking that every eigenfunction has the Bloch form.** States with different $\vec k$ and equal energy can be combined, and the sum is still an eigenfunction. The theorem says that a Bloch basis *can be chosen*.
- **Believing that weak potentials are needed.** The theorem uses only periodicity. It holds for deep atomic wells as well.
- **Applying it to imperfect crystals.** Impurities, surfaces and *phonons* break the periodicity and cause scattering, hence electrical resistance.

The theorem treats one electron in a fixed potential. The repulsion between electrons can be included as an average periodic potential; when correlations are strong this fails, as in *Mott insulators*.

## Connections

Felix Bloch found the result in 1928 and published it in 1929. The mathematics of differential equations with periodic coefficients had been developed earlier by Hill, Floquet and Lyapunov. The page on *periodic potentials* derives the one-dimensional case explicitly for a row of barriers. From here the *Nearly free electron model* and the *Tight-binding model* calculate bands in the two opposite limits, the *Effective mass* describes $E_n(\vec k)$ near its extremes, and filling the bands with electrons distinguishes *Metals, insulators and semiconductors*. How $u_{n\vec k}$ changes with $\vec k$ leads to the *Berry curvature of Bloch bands*.
