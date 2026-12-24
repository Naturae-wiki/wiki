---
id: quantum-mechanics/postulates-and-formalism/uncertainty-principle
title: Uncertainty principle
summary: Lower bound on the product of the spreads of two non-commuting observables, such as position and momentum.
prerequisites: [quantum-mechanics/postulates-and-formalism/commutators]
tags: [quantum-mechanics, uncertainty, commutators, wave-packets]
aliases: [principio di indeterminazione, principio di indeterminazione di Heisenberg]
references:
  - title: Uncertainty principle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Uncertainty_principle
    license: CC-BY-SA-4.0
    note: Checked the dates and names in the history, the distinction from the observer effect, the 1945 time-energy relation and the domain failure on a ring.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A quantum state assigns to each observable a probability distribution of results, and that distribution has a width. The uncertainty principle says that the widths belonging to two different observables cannot always be chosen freely. If the two operators do not commute, making one distribution narrow can force the other to be wide. For position and momentum the constraint holds in every state: the product of the two widths never falls below $\hbar/2$.

## The idea in words

Think of a wave on a line. A wave with a sharp wavelength must repeat itself many times, so it is spread over a long region and has no definite position. A short pulse has a fairly definite position, but it can only be built by adding waves of many different wavelengths. In quantum mechanics the wavelength $\lambda$ fixes the momentum, $p = h/\lambda$, so this property of waves becomes a statement about particles: a state localized in position is spread in momentum, and the reverse.

![Position densities on the left and momentum densities on the right for two Gaussian states: the solid state is narrow in position and broad in momentum, the dashed state is broad in position and narrow in momentum. In both, the product of the spreads is ħ/2](../../../figures/quantum-mechanics/postulates-and-formalism/uncertainty-gaussian-spreads.svg)

The widths are properties of the state, not of a clumsy instrument. To test the principle, prepare a very large number of systems in the same state. Measure position on half of them and momentum on the other half. Each system is measured once, so no measurement disturbs another, and still the two histograms have widths that obey the bound.

## Precise statement

Let $|\psi\rangle$ be a normalized state, in the [Dirac notation](dirac-notation.md), and let $A$ be a self-adjoint operator representing an [observable](observables-and-operators.md). The mean value is $\langle A\rangle = \langle\psi|A|\psi\rangle$, and the **uncertainty** or spread is the standard deviation of the results,
$$
\Delta A = \sqrt{\langle (A-\langle A\rangle)^2\rangle} = \sqrt{\langle A^2\rangle - \langle A\rangle^2}
$$
It has the same units as $A$, and it is zero exactly when $|\psi\rangle$ is an eigenket of $A$.

For two observables $A$ and $B$ with [commutator](commutators.md) $[A,B] = AB-BA$, the **Robertson relation** states
$$
\Delta A\,\Delta B \ge \tfrac12\,\big|\langle[A,B]\rangle\big|
$$
It holds for every state in which the products $AB|\psi\rangle$ and $BA|\psi\rangle$, and the squares, are defined. Position $\hat x$ and momentum $\hat p$ along the same axis satisfy $[\hat x,\hat p] = \mathrm i\hbar$, where $\hbar = h/2\pi = 1.0546\times10^{-34}\unit{J\,s}$ is the reduced Planck constant. The right-hand side is then the same for all states:
$$
\Delta x\,\Delta p \ge \frac{\hbar}{2}
$$
Here $\Delta x$ is in metres and $\Delta p$ in $\mathrm{kg\,m/s}$.

Heisenberg introduced the principle in 1927, and Kennard derived the inequality with standard deviations later that year. Robertson extended it to general pairs of observables in 1929.

## Derivation

Shift both operators by their mean values: $A' = A-\langle A\rangle$ and $B' = B-\langle B\rangle$. Numbers commute with everything, so $[A',B'] = [A,B]$. Define the two kets $|f\rangle = A'|\psi\rangle$ and $|g\rangle = B'|\psi\rangle$. Since $A'$ is self-adjoint, $\langle f|f\rangle = \langle\psi|A'^2|\psi\rangle = (\Delta A)^2$, and in the same way $\langle g|g\rangle = (\Delta B)^2$.

The Cauchy-Schwarz inequality, valid in any space with an [inner product](../../algebra/linear-algebra/inner-product.md), gives
$$
(\Delta A)^2(\Delta B)^2 = \langle f|f\rangle\langle g|g\rangle \ge |\langle f|g\rangle|^2
$$
Now $z = \langle f|g\rangle = \langle A'B'\rangle$ is a complex number whose conjugate is $z^* = \langle g|f\rangle = \langle B'A'\rangle$. Its real and imaginary parts are therefore
$$
\mathrm{Re}\,z = \tfrac12\langle A'B'+B'A'\rangle,\qquad \mathrm{Im}\,z = \tfrac{1}{2\mathrm i}\langle A'B'-B'A'\rangle = \tfrac{1}{2\mathrm i}\langle[A,B]\rangle
$$
Because $|z|^2 = (\mathrm{Re}\,z)^2+(\mathrm{Im}\,z)^2$, we obtain
$$
(\Delta A)^2(\Delta B)^2 \ge \Big(\tfrac12\langle A'B'+B'A'\rangle\Big)^2 + \Big(\tfrac{1}{2\mathrm i}\langle[A,B]\rangle\Big)^2
$$
This stronger form, which keeps the correlation between $A$ and $B$, was given by Schrödinger in 1930. Both terms are squares of real numbers, so dropping the first one can only weaken the bound. Taking the square root then gives the Robertson relation.

**States that reach the bound.** Equality needs two things. Cauchy-Schwarz must be an equality, which means that $|g\rangle$ is a multiple of $|f\rangle$, and the real part of $z$ must vanish, which makes the multiple purely imaginary: $B'|\psi\rangle = \mathrm i\lambda A'|\psi\rangle$ with $\lambda$ real. For $\hat x$ and $\hat p$, use the fact that $\hat p$ acts on a wave function as $-\mathrm i\hbar\,\dd/\dd x$, and call the mean values $x_0$ and $p_0$. The condition becomes
$$
\frac{\dd\psi}{\dd x} = \Big[\frac{\mathrm i p_0}{\hbar} - \frac{\lambda}{\hbar}(x-x_0)\Big]\psi
$$
whose solution is $\psi(x) \propto e^{\mathrm i p_0x/\hbar}\,e^{-\lambda(x-x_0)^2/2\hbar}$, normalizable for $\lambda>0$. Its probability density is a Gaussian with $(\Delta x)^2 = \hbar/2\lambda$, and $\Delta p = \lambda\,\Delta x$, so the product is exactly $\hbar/2$. Gaussian wave packets of this kind are the only states of minimum uncertainty.

## Worked examples

**An electron in an atom.** In the ground state of hydrogen each coordinate of the electron has a spread equal to the Bohr radius, $\Delta x = 0.05292\unit{nm}$. The principle requires
$$
\Delta p \ge \frac{\hbar}{2\,\Delta x} = \frac{1.0546\times10^{-34}\unit{J\,s}}{2\times0.05292\times10^{-9}\unit{m}} = 9.96\times10^{-25}\unit{kg\,m/s}
$$
The electron has mass $m = 9.109\times10^{-31}\unit{kg}$, so this is a spread in velocity of at least $1.09\times10^6\unit{m/s}$. The mean momentum of the bound electron is zero, hence $\langle p_x^2\rangle = (\Delta p)^2$, and the kinetic energy of motion along $x$ is at least
$$
\frac{(\Delta p)^2}{2m} = \frac{\hbar^2}{8m(\Delta x)^2} = 3.40\unit{eV}
$$
The three directions together give at least $10.2\unit{eV}$. The actual mean kinetic energy in this state is $13.6\unit{eV}$, above the bound as it must be, and of the same size. Squeezing the electron closer to the nucleus would raise this energy as $1/(\Delta x)^2$, faster than the electrostatic energy falls, and this is why the atom does not collapse.

**A grain.** For a mass of $1\unit{mg}$ located within $1\unit{\mu m}$, the bound is $\Delta v \ge 5.3\times10^{-23}\unit{m/s}$, far too small to observe. The principle holds for all bodies but matters only for light ones confined to small regions.

**A two-state system.** The state $\tfrac35|0\rangle+\tfrac{4\mathrm i}5|1\rangle$ of the page on Dirac notation has $\langle X\rangle = 0$, $\langle Y\rangle = 0.96$ and $\langle Z\rangle = -0.28$ for the three Pauli operators. Each of them squares to the identity, so $\Delta X = 1$, $\Delta Y = \sqrt{1-0.96^2} = 0.28$ and $\Delta Z = 0.96$. Since $[X,Y] = 2\mathrm iZ$, the bound on $\Delta X\,\Delta Y$ is $|\langle Z\rangle| = 0.28$, and the product is exactly $0.28$. Here the bound depends on the state.

## Checks

**Dimensions.** The product $[L]\cdot[M][L][T]^{-1}$ is an action, measured in $\mathrm{J\,s}$, like $\hbar$.

**Limiting cases.** If $A$ and $B$ commute the bound is zero, and both spreads can vanish together in a common eigenket. If $\hbar\to0$ the position-momentum bound disappears, as classical mechanics requires. If $\Delta x\to0$ the momentum spread grows without limit.

**A state above the bound.** For a particle between two impenetrable walls, the $n$-th stationary state has $\Delta x\,\Delta p = \tfrac{\hbar}{2}\sqrt{n^2\pi^2/3-2}$. This is $0.568\,\hbar$ for $n=1$ and $1.67\,\hbar$ for $n=2$, both above $0.5\,\hbar$.

## Common mistakes and limits

- **Blaming the disturbance caused by the measurement.** That disturbance, often called the observer effect, is real, but it is a different subject. The inequality proved here concerns spreads in a given state and mentions no apparatus.
- **Reading $\Delta x$ as the error of one reading.** It is the standard deviation over many identically prepared systems.
- **Applying the bound to any two observables.** The operators $\hat x$ and $\hat p_y$ commute, so position along $x$ and momentum along $y$ can both be sharp.
- **Concluding that a zero bound means zero spreads.** For non-commuting $A$ and $B$ the mean $\langle[A,B]\rangle$ may vanish in a particular state while both spreads are positive. Above, $\Delta Y\,\Delta Z = 0.27$ although $\langle X\rangle = 0$.
- **Ignoring domains.** On a ring, take the angle $\phi$ between $0$ and $2\pi$ and the angular momentum $L_z = -\mathrm i\hbar\,\dd/\dd\phi$. An eigenstate of $L_z$ has $\Delta L_z = 0$ and a finite $\Delta\phi$, so the product is zero, not $\hbar/2$. The theorem is not violated: multiplying by $\phi$ destroys the periodicity of the wave function, so $L_z\phi|\psi\rangle$ is undefined and a hypothesis fails. See [bounded and unbounded operators](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md).
- **Treating time as another observable.** In ordinary quantum mechanics $t$ is a parameter, not an operator. The relation $\Delta E\,\tau \ge \hbar/2$ found by Mandelstam and Tamm in 1945 has another meaning: $\tau$ is the time an observable's mean value needs to change by one spread.

## Connections

The proof uses only the [commutator](commutators.md) and the inner product. The special case of position and momentum can also be read as a theorem about the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md), as the page *Position and momentum representations* explains. The bound accounts for the non-zero ground-state energy of the *Infinite square well* and of the *Quantum harmonic oscillator*, whose ground state is a minimum-uncertainty Gaussian. Applied to angular momentum, whose components do not commute with each other, the Robertson relation limits how sharply two components can be known together.
