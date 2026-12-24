---
id: condensed-matter-physics/magnetism/spin-waves
title: Spin waves
summary: Collective excitations of an ordered magnet whose quanta, magnons, modify its low-temperature magnetization and heat capacity.
prerequisites:
- condensed-matter-physics/magnetism/ferromagnetism-and-antiferromagnetism
tags: [magnetism, spin-waves, magnons, bloch-law, heisenberg-model]
aliases: [onde di spin, magnoni, legge di Bloch]
references:
  - title: Spin wave
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spin_wave
    license: CC-BY-SA-4.0
    note: Checked the ferromagnetic ground state for J > 0, the first excited state as a superposition of one reduced spin, and the parabolic dispersion of magnons.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At absolute zero all the spins of a ferromagnet are parallel. Warm it slightly, and mean-field theory predicts that almost nothing happens, because turning one spin against the field of its neighbours costs a large fixed energy. Experiment disagrees: the magnetization starts to fall at once. The reason is that a crystal has a much cheaper way to lose magnetization. Instead of reversing one spin, it can spread the reversal over very many of them. The result is a wave, and its quantum is called a magnon.

## The idea in words

Tilt every spin of a ferromagnet slightly away from the common direction, and let the direction of the tilt rotate gradually from site to site, as in the top row of the figure. Neighbours are then almost parallel, and the exchange energy rises only a little. The torque that each spin feels from its neighbours makes it precess about the common direction. The whole pattern moves through the crystal as a **spin wave**.

The longer the wavelength, the smaller the angle between neighbours and the lower the energy. In the limit of infinite wavelength all spins turn together, which costs nothing, because exchange has no preferred direction. There is therefore no minimum energy to pay, and without a field some spin waves are excited at any temperature above zero.

Quantum mechanics adds that a wave of given wavelength cannot have an arbitrary amplitude. Its excitation comes in units, **magnons**, each of which lowers the total spin component along the magnetization by exactly one. They are the magnetic counterpart of *phonons*.

![Top: transverse part of the spins in a ferromagnetic spin wave. Left: magnon energy of a chain; it starts as the square of the wave number in the ferromagnet (solid) and linearly in the antiferromagnet (dashed). Right: magnetization lost by europium oxide on warming, from Bloch's spin-wave law (solid) and from mean-field theory with the same exchange constants (dashed)](../../../figures/condensed-matter-physics/magnetism/spin-wave-dispersion-and-bloch-law.svg)

## Precise statement

Take the Heisenberg model of the previous pages, with $N$ spins of quantum number $S$, exchange constant $J$ (an energy, each pair counted once) between $z$ nearest neighbours, and a field $B$ along the $z$ axis:

$$
H = -J\sum_{\langle ij\rangle}\vec S_i\cdot\vec S_j-g\mu_\text{B}B\sum_iS_i^z
$$

For $J>0$ a magnon of wave vector $\vec k$ has the energy

$$
\varepsilon(\vec k) = g\mu_\text{B}B+JS\sum_{\vec\delta}\big[1-\cos(\vec k\cdot\vec\delta)\big]
$$

where $\vec\delta$ runs over the $z$ vectors from a site to its neighbours. At long wavelength in a cubic crystal this becomes

$$
\varepsilon\approx g\mu_\text{B}B+Dk^2,\qquad D = JSa^2
$$

with $a$ the edge of the cubic cell. The **spin-wave stiffness** $D$ is in $\mathrm{J\,m^2}$, usually quoted in $\mathrm{meV\,nm^2}$. At low temperature and $B = 0$ the magnetization $M$ falls according to **Bloch's law**:

$$
M(0)-M(T) = g\mu_\text{B}\,\zeta(\tfrac32)\left(\frac{k_\text{B}T}{4\pi D}\right)^{3/2}
$$

Here $\zeta$ is the Riemann zeta function, $\zeta(\frac32) = 2.612$.

## One reversed unit of spin

The ferromagnetic ground state $|F\rangle$, with $S_i^z = S$ on every site, is an exact eigenstate of energy $E_0$. Let $|j\rangle$ be the normalized state in which site $j$ has $S^z = S-1$ and all others are unchanged. Apply $H$, using $\vec S_i\cdot\vec S_l = S_i^zS_l^z+\frac12(S_i^+S_l^-+S_i^-S_l^+)$.

- *Diagonal part.* Each of the $z$ bonds of site $j$ changes from $-JS^2$ to $-JS(S-1)$, a cost of $JS$. The field adds $g\mu_\text{B}B$.
- *Exchange part.* The operators move the deficit from $j$ to a neighbour. Since $S^-$ takes $S^z = S$ to $S-1$ with the factor $\sqrt{2S}$, and $S^+$ brings it back with the same factor, the amplitude is $-\frac J2\cdot2S = -JS$.

Together,

$$
H|j\rangle = (E_0+g\mu_\text{B}B+zJS)|j\rangle-JS\sum_{\vec\delta}|j+\vec\delta\rangle
$$

So the reversed unit does not stay where it was created. The equation has the same form at every site, and it is solved by a plane wave, $|\vec k\rangle = N^{-1/2}\sum_je^{\mathrm i\vec k\cdot\vec r_j}|j\rangle$, where $\vec r_j$ is the position of site $j$. Each neighbour contributes a phase $e^{\pm\mathrm i\vec k\cdot\vec\delta}$. The vectors $\vec\delta$ come in opposite pairs, and the phases add up to $\sum_{\vec\delta}\cos\vec k\cdot\vec\delta$. The energy above $E_0$ is the $\varepsilon(\vec k)$ stated above, with no approximation.

**Small $k$.** Expanding the cosine gives $\frac12JS\sum_{\vec\delta}(\vec k\cdot\vec\delta)^2$. In a cubic crystal the average of $(\vec k\cdot\vec\delta)^2$ over the neighbours is $k^2\delta^2/3$, so $D = JSz\delta^2/6$. For the simple cubic, body-centred and face-centred lattices $z\delta^2$ is $6a^2$, $8\cdot\frac34a^2$ and $12\cdot\frac12a^2$: always $6a^2$, hence $D = JSa^2$.

## Bloch's law

With several magnons present, the energies no longer add exactly, because magnons on the same or neighbouring sites affect each other. When they are few, this correction is small and each wave vector behaves as an independent mode with energies $n\varepsilon$, $n = 0,1,2,\dots$ In equilibrium the mean of $n$ follows from the Boltzmann weights $q^n$, with $q = e^{-\varepsilon/k_\text{B}T}$:

$$
\langle n\rangle = \frac{\sum_nnq^n}{\sum_nq^n} = \frac q{1-q} = \frac1{e^{\varepsilon/k_\text{B}T}-1}
$$

At low temperature only small $k$ matters, so we use $\varepsilon = Dk^2$ and extend the integral over $k$ to infinity. The number of modes per unit volume is $\dd^3k/(2\pi)^3$, and the density of magnons is

$$
n_\text m = \frac1{2\pi^2}\int_0^\infty\frac{k^2\,\dd k}{e^{Dk^2/k_\text{B}T}-1} = \frac1{4\pi^2}\left(\frac{k_\text{B}T}D\right)^{3/2}\int_0^\infty\frac{\sqrt u\,\dd u}{e^u-1}
$$

with $u = Dk^2/k_\text{B}T$. The last integral equals $\frac{\sqrt\pi}2\zeta(\frac32)$, as one finds by expanding $1/(e^u-1) = \sum_{p\ge1}e^{-pu}$ and integrating term by term. Each magnon removes a moment $g\mu_\text{B}$, and Bloch's law follows. The same steps with an extra factor $\varepsilon$ give the energy density, and its derivative is the magnon heat capacity per unit volume,

$$
c = \tfrac{15}4\,\zeta(\tfrac52)\,k_\text{B}\left(\frac{k_\text{B}T}{4\pi D}\right)^{3/2}
$$

with $\zeta(\frac52) = 1.341$. Since lattice vibrations contribute as $T^3$, magnons win in an insulator at low temperature, as long as $k_\text{B}T$ stays above any small gap in $\varepsilon$.

## Antiferromagnets

Here $J<0$, and the Néel state is only an approximate ground state. For large $S$ one may treat small deviations by the equation of motion $\mathrm i\hbar\,\dd S_j^+/\dd t = [S_j^+,H]$. For one bond, $[S_j^+,\vec S_j\cdot\vec S_l] = S_j^zS_l^+-S_j^+S_l^z$. Replace $S^z$ by $+S$ on sublattice A and $-S$ on B. Let waves of amplitude $\alpha$ on A and $\beta$ on B oscillate as $e^{-\mathrm i\varepsilon t/\hbar}$, and write $\gamma = \frac1z\sum_{\vec\delta}\cos\vec k\cdot\vec\delta$:

$$
\varepsilon\alpha = z|J|S(\alpha+\gamma\beta),\qquad-\varepsilon\beta = z|J|S(\beta+\gamma\alpha)
$$

A non-zero solution requires

$$
\varepsilon = z|J|S\sqrt{1-\gamma^2}
$$

For a chain this is $2|J|S|\sin ka|$, the dashed curve of the figure. (The shape is instructive, but a real chain has no long-range order, and for $S = \frac12$ the exact lowest excitations lie higher by a factor $\pi/2$.) The energy is linear in $k$ at long wavelength, like sound. The sublattice magnetization therefore falls as $T^2$, not $T^{3/2}$, in three dimensions.

## Worked example: europium oxide

EuO is an insulating ferromagnet with $S = \frac72$, a face-centred cubic lattice of edge $a = 0.514\unit{nm}$ and $T_\text c = 69\unit K$. Neutron scattering gives exchange constants that in our convention are $J_1/k_\text{B} = 1.21\unit K$ for the $12$ nearest and $J_2/k_\text{B} = 0.24\unit K$ for the $6$ second neighbours. The second neighbours lie at distance $a$, so they too contribute $z\delta^2 = 6a^2$, and

$$
\frac D{k_\text{B}} = (1.21+0.24)\times3.5\times(0.514\unit{nm})^2 = 1.34\unit{K\,nm^2},\qquad D = 0.116\unit{meV\,nm^2}
$$

At $10\unit K$, $n_\text m = 2.612\,(10/(4\pi\times1.34))^{3/2} = 1.19\unit{nm^{-3}}$. There are $4/a^3 = 29.5\unit{nm^{-3}}$ ions, each with $\frac72$ units of spin, so the magnetization has fallen by $1.19/(29.5\times3.5) = 1.2\%$.

Mean-field theory with the same constants requires $(12J_1+6J_2)S/k_\text{B} = 56\unit K$ to lower one spin by one unit and predicts only $0.1\%$. At $5\unit K$ the two results are $0.4\%$ and $4\times10^{-4}\,\%$. Summing over the true dispersion instead of $Dk^2$ raises the spin-wave value at $10\unit K$ from $1.2\%$ to $1.4\%$, a measure of the error of the small-$k$ expansion.

## Checks

**Dimensions.** $k_\text{B}T/D$ is in $\mathrm{m^{-2}}$, and its power $\frac32$ in $\mathrm{m^{-3}}$, a density.

**Two dimensions.** With $k\,\dd k$ in place of $k^2\,\dd k$, the integrand behaves as $1/k$ for small $k$ and the integral diverges. The assumed order destroys itself at any $T>0$, in agreement with the Mermin–Wagner theorem. A gap at $k = 0$, from an anisotropy or a field, removes the divergence.

**Zero-point motion.** Antiferromagnetic spin waves are present even at $T = 0$. For $S = \frac12$ on the square lattice they reduce the mean spin from $0.5$ to $0.303$, close to the $0.307$ found in simulations.

## Common mistakes and limits

- **Picturing a magnon as one reversed spin.** The deficit of one unit is shared by the whole crystal.
- **Using Bloch's law near $T_\text c$.** It assumes few magnons and small $k$.
- **Forgetting the small gap.** Anisotropy and the magnetic forces between moments, both left out here, change the spectrum at the lowest energies.
- **Applying $D = JSa^2$ to iron.** In metals $Dk^2$ still holds at small $k$, but $D$ is a measured quantity, and at larger $k$ magnons can decay into excitations of the electrons.

## Connections

The page corrects the low-temperature part of [ferromagnetism and antiferromagnetism](ferromagnetism-and-antiferromagnetism.md), starting from the exact ground state of the [Heisenberg model](heisenberg-and-ising-models.md). The method follows that of *phonons*, and the integral is the one met in *Bose–Einstein condensation*. The stiffness that sets the cost of a slow twist also determines, together with the anisotropy, the thickness of the walls between *magnetic domains*.
