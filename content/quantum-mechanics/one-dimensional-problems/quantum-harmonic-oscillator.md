---
id: quantum-mechanics/one-dimensional-problems/quantum-harmonic-oscillator
title: Quantum harmonic oscillator
summary: A particle in a quadratic potential, with equally spaced energy levels and Hermite-function eigenstates.
prerequisites:
  - quantum-mechanics/one-dimensional-problems/finite-square-well
tags: [quantum-mechanics, harmonic-oscillator, zero-point-energy, hermite]
aliases: [oscillatore armonico quantistico]
references:
  - title: Quantum harmonic oscillator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_harmonic_oscillator
    license: CC-BY-SA-4.0
    note: Checked the half-integer levels, the zero-point energy, the Hermite-times-Gaussian states, the natural length and the minimum uncertainty of the ground state.
  - title: Carbon monoxide
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Carbon_monoxide
    license: CC-BY-SA-4.0
    note: Took the vibrational wavenumber 2143 cm^-1 and the bond length 112.8 pm used in the worked example.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Near a stable equilibrium almost every smooth potential energy looks like a parabola. The quantum harmonic oscillator is a particle in exactly that parabola, so it is the first description of anything that vibrates by a small amount: atoms in a molecule, ions in a crystal, a mode of the electromagnetic field. Its energies are equally spaced, and the lowest one is not zero.

## The idea in words

The classical [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) moves back and forth between two turning points, and its period does not depend on the amplitude. In the quantum problem the parabola plays the role of the walls of a [square well](finite-square-well.md). The wave function oscillates between the turning points and decays outside them, and only special energies allow it to decay on both sides.

There is one difference. In a square well the width available to the particle is the same at every energy, and the levels spread apart as $n^2$. In a parabola a particle with more energy also has more room. The additional room lowers the kinetic energy that confinement costs, by just enough to make the levels equally spaced.

The lowest energy results from a compromise. Sitting at the bottom would minimize the potential energy, but a sharply localized wave function has a large curvature and a large kinetic energy. Spreading out does the opposite. The ground state balances the two costs and keeps some of each.

## Precise statement

A particle of mass $m$ moves in $V(x)=\tfrac12m\omega^2x^2$, where $\omega$ is the angular frequency of the classical motion, in $\mathrm{rad/s}$. The spring constant is $m\omega^2$, in $\mathrm{N/m}$. The stationary states satisfy

$$
-\frac{\hbar^2}{2m}\psi''(x)+\frac12m\omega^2x^2\,\psi(x)=E\,\psi(x)
$$

The constants $\hbar$, $m$, $\omega$ define a natural length $x_0=\sqrt{\hbar/(m\omega)}$ and a natural energy $\hbar\omega$. The normalizable solutions are, for $n=0,1,2,\dots$,

$$
E_n=\hbar\omega\left(n+\tfrac12\right),\qquad
\psi_n(x)=\frac{1}{\sqrt{2^n\,n!\,\sqrt\pi\,x_0}}\;H_n\!\left(\frac x{x_0}\right)e^{-x^2/(2x_0^2)}
$$

where $H_n$ are the [Hermite polynomials](../../differential-equations/special-functions/hermite-polynomials.md): $H_0=1$, $H_1(\xi)=2\xi$, $H_2(\xi)=4\xi^2-2$, and so on. The state $\psi_n$ has $n$ nodes and is even or odd according to the parity of $n$. The energy $E_0=\tfrac12\hbar\omega$ is the **zero-point energy**.

![Left: the parabola with the five lowest levels, equally spaced, and the wave function of each state drawn on its level; each wave extends slightly beyond the parabola. Right: the density of the state n = 10 oscillates around the dashed classical density, which is largest near the dotted turning points](../../../figures/quantum-mechanics/one-dimensional-problems/harmonic-oscillator-states.svg)

## Derivation

**Dimensionless form.** Put $\xi=x/x_0$ and $\varepsilon=E/(\hbar\omega)$. Dividing the equation by $\tfrac12\hbar\omega$ gives

$$
\frac{\dd^2\psi}{\dd\xi^2}=(\xi^2-2\varepsilon)\,\psi
$$

**Behaviour far away.** For large $|\xi|$ the constant $2\varepsilon$ is negligible, and the functions $e^{\pm\xi^2/2}$ solve the equation to leading order. Only the decaying one is acceptable. We therefore write $\psi=h(\xi)\,e^{-\xi^2/2}$, which is a definition of $h$ and not an approximation. Differentiating twice, $\psi''=(h''-2\xi h'+(\xi^2-1)h)\,e^{-\xi^2/2}$, so

$$
h''-2\xi h'+(2\varepsilon-1)h=0
$$

**Power series.** Insert $h=\sum_ja_j\xi^j$ and collect the coefficient of $\xi^j$. The first term contributes $(j+2)(j+1)a_{j+2}$, the second $-2ja_j$ and the third $(2\varepsilon-1)a_j$. Their sum must vanish for every $j$:

$$
a_{j+2}=\frac{2j+1-2\varepsilon}{(j+1)(j+2)}\,a_j
$$

The coefficient $a_0$ generates an even solution and $a_1$ an odd one. Because $V$ is symmetric, we can treat the two separately.

**Quantization.** If the series never stops, then for large $j$ the ratio $a_{j+2}/a_j$ approaches $2/j$. The series of $e^{\xi^2}=\sum_i\xi^{2i}/i!$ has the same ratio. So $h$ grows like $e^{\xi^2}$, and $\psi$ like $e^{+\xi^2/2}$, which is not normalizable. The series must therefore stop. This happens when the numerator vanishes for some $j=n$, that is $\varepsilon=n+\tfrac12$, giving the energies. The other series, of opposite parity, does not stop at this $\varepsilon$, so its first coefficient must be zero. The function $h$ is then a polynomial of degree $n$ satisfying $h''-2\xi h'+2nh=0$, which is Hermite's equation, so $h$ is proportional to $H_n$.

**Normalization.** The orthogonality relation $\int H_n^2e^{-\xi^2}\dd\xi=\sqrt\pi\,2^nn!$ and $\dd x=x_0\,\dd\xi$ give the prefactor of $\psi_n$.

**Spread of the position.** The recurrence $2\xi H_n=H_{n+1}+2nH_{n-1}$, written for the normalized states, becomes

$$
\xi\,\psi_n=\sqrt{\tfrac{n+1}2}\,\psi_{n+1}+\sqrt{\tfrac n2}\,\psi_{n-1}
$$

The states are orthonormal, so $\langle\xi\rangle=0$ and $\langle\xi^2\rangle=\frac{n+1}2+\frac n2=n+\tfrac12$. Hence $\langle x^2\rangle=(n+\tfrac12)x_0^2$. The mean potential energy is $\tfrac12m\omega^2\langle x^2\rangle=\tfrac12E_n$, and the remaining half is kinetic, which gives $\langle p^2\rangle=(n+\tfrac12)\hbar^2/x_0^2$.

## Worked example: a carbon monoxide molecule

The two atoms of CO vibrate along their axis like one particle with the reduced mass $\mu=m_\text Cm_\text O/(m_\text C+m_\text O)$. For the isotopes of mass $12.000\unit{u}$ and $15.995\unit{u}$, $\mu=1.139\times10^{-26}\unit{kg}$. The molecule absorbs infrared light of wavenumber $2143\unit{cm^{-1}}$ (wavelength $4.67\unit{\mu m}$), which raises it from $n=0$ to $n=1$. The speed of light converts this to $\omega=2\pi c\,(2.143\times10^{5}\unit{m^{-1}})=4.037\times10^{14}\unit{rad/s}$. Then:

- the level spacing is $\hbar\omega=0.266\unit{eV}$ and the zero-point energy is $0.133\unit{eV}$;
- the spring constant is $\mu\omega^2=1.86\times10^3\unit{N/m}$;
- the natural length is $x_0=\sqrt{\hbar/(\mu\omega)}=4.79\unit{pm}$, and in the ground state the bond length has a spread $\sigma_x=x_0/\sqrt2=3.39\unit{pm}$, about $3\%$ of the $112.8\unit{pm}$ bond.

At $300\unit{K}$ the Boltzmann factor $e^{-\hbar\omega/(k_BT)}$, with $k_B$ the Boltzmann constant, is $3.4\times10^{-5}$. Nearly every molecule is in its vibrational ground state. This is why the vibration contributes almost nothing to the [heat capacity](../../thermodynamics/temperature-and-heat/heat-capacity.md) of the gas at room temperature, against the classical expectation.

## Checks

**Dimensions.** $\hbar/(m\omega)$ has units $\mathrm{J\,s/(kg\,s^{-1})=m^2}$, so $x_0$ is a length.

**Direct substitution.** For $\psi_0\propto e^{-\xi^2/2}$, $\psi_0''=(\xi^2-1)\psi_0$. Comparing with the dimensionless equation, $2\varepsilon=1$, as claimed.

**Uncertainty.** From the results above $\sigma_x\sigma_p=(n+\tfrac12)\hbar$. The ground state reaches $\hbar/2$, the smallest value that the *uncertainty principle* allows, and its density is a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md).

**Classical limit.** A classical oscillator of energy $E_n$ has amplitude $A=x_0\sqrt{2n+1}$ and spends most time near the turning points, where it is slow. Its density is $1/(\pi\sqrt{A^2-x^2})$. The figure shows that $|\psi_{10}|^2$ already follows this curve on average. The probability of being beyond the turning points is $15.7\%$ for $n=0$, $11.2\%$ for $n=1$ and $6.0\%$ for $n=10$, and it tends to zero as $n$ grows. For a macroscopic case, take a mass of $1\unit{g}$ on a spring, oscillating once per second with amplitude $1\unit{cm}$. Its energy is $2.0\times10^{-6}\unit{J}$, while $\hbar\omega=6.6\times10^{-34}\unit{J}$, so $n\approx3\times10^{27}$ and the steps between levels cannot be noticed.

## Common mistakes

- **Starting from $n=1$.** Here the ground state is $n=0$, unlike in the infinite well.
- **Dropping the zero-point energy because it is a constant.** It cancels in transitions of a single oscillator. It matters when $\omega$ changes, for example when an isotope is substituted in a molecule and the binding energy shifts.
- **Expecting a stationary state to swing.** The density $|\psi_n|^2$ is constant in time and $\langle x\rangle=0$. Oscillation at frequency $\omega$ appears only in superpositions that include neighbouring levels.
- **Confusing $x_0$ with the standard deviation.** The wave function contains $e^{-x^2/2x_0^2}$ and the density $e^{-x^2/x_0^2}$, so $\sigma_x=x_0/\sqrt2$.

## Limits and connections

A real bond is not a parabola: it can break. Higher vibrational levels of a molecule move closer together, and the harmonic model is good only for the lowest ones, as for classical [small oscillations](../../mechanics/oscillations/small-oscillations.md). The parabola itself has infinitely many bound states and no continuous spectrum.

The same spectrum can be obtained without solving a differential equation, by *Ladder operators for the harmonic oscillator*, which turn the recurrence above into algebra. *Landau levels* of a charge in a magnetic field are oscillator levels in disguise. In quantum field theory each mode of a [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md) is an oscillator, and the integer $n$ counts particles.
