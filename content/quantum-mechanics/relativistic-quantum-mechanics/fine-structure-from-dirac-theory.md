---
id: quantum-mechanics/relativistic-quantum-mechanics/fine-structure-from-dirac-theory
title: Fine structure from Dirac theory
summary: Exact hydrogen energy levels from the Dirac equation, reproducing spin-orbit and relativistic corrections.
prerequisites:
  - quantum-mechanics/relativistic-quantum-mechanics/dirac-equation
  - quantum-mechanics/three-dimensional-problems/hydrogen-atom
tags: [quantum-mechanics, relativistic-quantum-mechanics, hydrogen-atom, fine-structure, dirac-equation]
aliases: [struttura fine dalla teoria di Dirac]
references:
  - title: Hydrogen-like atom
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hydrogen-like_atom
    license: CC-BY-SA-4.0
    note: "Checked the sign convention of kappa (called k there), |k| = j + 1/2, the dependence of the energy on n and |k|, the 2n^2 degeneracy and the breakdown above Z = 137."
  - title: Fine structure
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fine_structure
    license: CC-BY-SA-4.0
    note: Checked Sommerfeld's 1916 formula and the three perturbative corrections, and that the Lamb shift and hyperfine structure are left out.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Schrödinger equation gives hydrogen levels that depend only on the principal quantum number $n$. Relativity and spin split them slightly, and the page on [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) finds the splitting by adding three small corrections one at a time. The Dirac equation already contains spin and relativity. Here we solve it for the Coulomb potential without approximation. All three corrections come out of a single formula, which also holds for heavy ions, where the corrections are no longer small.

## The idea in words

In the Schrödinger atom an electron with angular momentum is kept away from the nucleus by the centrifugal barrier. A relativistic electron close to the nucleus feels an extra attraction, which competes with the barrier because both vary as $1/r^2$. The effect is that of a slightly smaller angular momentum. The number that counts radial nodes stays an integer, but the angular part of $n$ is lowered by a small amount, and the level sinks.

The size of this reduction depends on the *total* angular momentum $j$, orbital plus spin. States with the same $n$ and $j$ therefore share one energy, even if their orbital quantum numbers $\ell$ differ.

## Precise statement

An electron of mass $m$ moves around a fixed point nucleus of charge $Ze$, with potential energy

$$
V(r)=-\frac{Ze^2}{4\pi\varepsilon_0r}=-\frac{Z\alpha\,\hbar c}{r},\qquad \alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137.036} .
$$

We use the [Dirac equation](dirac-equation.md) in the Dirac representation, with metric $(+,-,-,-)$:

$$
H\psi=E\psi,\qquad H=c\,\vec\alpha\cdot\hat{\vec p}+\beta mc^2+V(r),
$$

where the matrices $\vec\alpha$ are not to be confused with the number $\alpha$. The bound states with $n=1,2,3,\dots$ and $j=\tfrac12,\tfrac32,\dots,n-\tfrac12$ have the energies

$$
E_{nj}=mc^2\left[1+\left(\frac{Z\alpha}{n-(j+\frac12)+\gamma}\right)^2\right]^{-1/2},\qquad
\gamma=\sqrt{\left(j+\tfrac12\right)^2-Z^2\alpha^2} .
$$

$E_{nj}$ includes the rest energy $mc^2$, so the binding energy is $mc^2-E_{nj}$. The number $\gamma$ is slightly smaller than $j+\tfrac12$. This is the reduced angular momentum of the previous section.

## Derivation

**Angular part.** Let $\varphi$ and $\chi$ be the upper and lower pairs of components. $H$ commutes with $\vec J=\vec L+\vec S$, and we need the spin-angle functions $\Omega$, which are combinations of spherical harmonics and spin states with definite $j$ and $\ell$. From $\vec J^2=\vec L^2+\vec S^2+2\vec L\cdot\vec S$ they are eigenfunctions of $\vec\sigma\cdot\vec L$. We label them by an integer $\kappa$:

$$
\left(\frac{\vec\sigma\cdot\vec L}{\hbar}+1\right)\Omega_\kappa=-\kappa\,\Omega_\kappa,\qquad
\kappa=\begin{cases}-(\ell+1)&j=\ell+\frac12\\ \ell&j=\ell-\frac12\end{cases}
$$

So $|\kappa|=j+\tfrac12$ always, and the sign of $\kappa$ tells which of the two possible $\ell$ is meant. With $\sigma_r=\vec\sigma\cdot\vec r/r$, the Pauli product rule gives

$$
\vec\sigma\cdot\hat{\vec p}=-\mathrm i\hbar\,\sigma_r\left(\frac{\partial}{\partial r}-\frac{\vec\sigma\cdot\vec L}{\hbar r}\right),\qquad \sigma_r\Omega_\kappa=-\Omega_{-\kappa} .
$$

The second relation holds, with the usual phases, because $\sigma_r$ keeps $j$ and reverses parity.

**Radial equations.** Insert $\varphi=\frac{G(r)}r\Omega_\kappa$ and $\chi=\frac{\mathrm iF(r)}r\Omega_{-\kappa}$. The angles cancel:

$$
\hbar c\left(\frac{\dd G}{\dd r}+\frac\kappa rG\right)=(E+mc^2-V)F,\qquad
\hbar c\left(\frac{\dd F}{\dd r}-\frac\kappa rF\right)=-(E-mc^2-V)G .
$$

**Behaviour at the ends.** For large $r$ we may drop $V$ and $\kappa/r$. The solutions behave as $e^{\pm\lambda r}$ with $\hbar c\lambda=\sqrt{m^2c^4-E^2}$, and a bound state needs the decaying one. Near the origin $V$ dominates over $E$ and $mc^2$. Trying $G=a_0r^s$, $F=b_0r^s$ gives $(s+\kappa)a_0=Z\alpha\,b_0$ and $(s-\kappa)b_0=-Z\alpha\,a_0$. The product of the two is $s^2=\kappa^2-Z^2\alpha^2$, so the acceptable exponent is $s=\gamma$.

**Series.** Let $x=\lambda r$ and define the ratio $\eta=\sqrt{(mc^2+E)/(mc^2-E)}$. Write $G=e^{-x}x^\gamma\sum_ka_kx^k$ and $F=e^{-x}x^\gamma\sum_kb_kx^k$. Comparing the powers $x^{\gamma+k-1}$,

$$
(\gamma+k+\kappa)a_k-a_{k-1}=Z\alpha\,b_k+\eta\,b_{k-1},\qquad
(\gamma+k-\kappa)b_k-b_{k-1}=-Z\alpha\,a_k+\frac1\eta\,a_{k-1} .
$$

Multiply the second by $\eta$. Both equations then give an expression for $a_{k-1}+\eta b_{k-1}$, and equating the two yields

$$
(\gamma+k+\kappa-\eta Z\alpha)\,a_k=\left[\eta(\gamma+k-\kappa)+Z\alpha\right]b_k .
$$

**Quantization.** As for the Schrödinger [hydrogen atom](../three-dimensional-problems/hydrogen-atom.md), an endless series would grow like $e^{2x}$ and spoil the decay. Let the last nonzero terms have $k=N$. The recursion at $k=N+1$ then requires $a_N=-\eta b_N$. Insert this in the last relation; the terms with $\kappa$ cancel and

$$
2\eta(\gamma+N)=Z\alpha(\eta^2-1),\qquad\text{so}\qquad
\frac{\gamma+N}{Z\alpha}=\frac12\left(\eta-\frac1\eta\right)=\frac{E}{\sqrt{m^2c^4-E^2}} .
$$

Solving for $E$ gives the stated formula with $n=N+|\kappa|$.

**Counting.** For $N=0$, the relation $(\gamma+\kappa)a_0=Z\alpha b_0$ together with $a_0=-\eta b_0$ requires $\gamma+\kappa<0$, that is $\kappa<0$. So for given $n$, $\kappa$ takes the values $-1,\dots,-n$ and $1,\dots,n-1$. Each has $2j+1=2|\kappa|$ orientations, and the total is $n(n+1)+n(n-1)=2n^2$ states, as in the Schrödinger atom with spin.

![Left: energy in units of the rest energy against nuclear charge for a point nucleus; the 1s level reaches zero where Z equals one over the fine-structure constant. Right: levels sorted by the quantum number κ, with shifts below the Bohr value enlarged separately for each n; dotted links join states of equal n and j](../../../figures/quantum-mechanics/relativistic-quantum-mechanics/dirac-coulomb-levels.svg)

## Recovering the three corrections

For small $Z\alpha$ write $k=j+\tfrac12$. Then $\gamma\approx k-Z^2\alpha^2/2k$, and the denominator is $n-\delta$ with $\delta=Z^2\alpha^2/2k$. Expand $E=mc^2[1-\tfrac12u+\tfrac38u^2-\dots]$ with

$$
u=\frac{Z^2\alpha^2}{(n-\delta)^2}\approx\frac{Z^2\alpha^2}{n^2}+\frac{Z^4\alpha^4}{n^3k} .
$$

Collecting the powers of $Z\alpha$,

$$
E_{nj}=mc^2-\frac{mc^2Z^2\alpha^2}{2n^2}-\frac{mc^2Z^4\alpha^4}{2n^3}\left(\frac1{j+\frac12}-\frac3{4n}\right)+\dots
$$

The second term is the Bohr energy. For $Z=1$ the third is exactly the sum of the relativistic kinetic, spin-orbit and Darwin terms. In the perturbative calculation $\ell$ disappears only after adding the three pieces. Here it never enters, since the energy depends on $|\kappa|$ alone.

## Worked example: hydrogen and uranium

**Hydrogen, $n=2$.** With $mc^2=510\,999\unit{eV}$ the exact formula places $2\mathrm p_{3/2}$ above $2\mathrm s_{1/2}$ and $2\mathrm p_{1/2}$ by $4.5284\times10^{-5}\unit{eV}$, or $10.950\unit{GHz}$ after division by Planck's constant. The expansion gives $mc^2\alpha^4/32=4.5283\times10^{-5}\unit{eV}$. The two differ by 3 parts in $10^5$.

**Uranium with one electron, $Z=92$.** Now $Z\alpha=0.6714$, and for the ground state $\gamma=\sqrt{1-0.4507}=0.7411$. With $n=1$, $j=\tfrac12$ the formula reduces to $E=mc^2\gamma$, so the binding energy is $511.0\times(1-0.7411)=132.3\unit{keV}$. The Bohr term alone gives $115.2\unit{keV}$, and with the $\alpha^4$ correction $128.1\unit{keV}$. The $n=2$ splitting is $4.57\unit{keV}$, against $3.24\unit{keV}$ from the expansion. For heavy ions the expansion is not good enough.

## Checks

- **Dimensions.** $Z\alpha$, $\gamma$ and $n$ are pure numbers, so $E_{nj}$ has the units of $mc^2$.
- **Free electron.** For $Z\to0$ or $n\to\infty$, $E\to mc^2$: an electron at rest, with no binding.
- **Numerical test.** Integrating the radial equations from the origin at $Z=92$ and looking for solutions that decay reproduces the four energies of $1\mathrm s_{1/2}$, $2\mathrm s_{1/2}$, $2\mathrm p_{1/2}$ and $2\mathrm p_{3/2}$ to better than one part in $10^9$.

## Common mistakes and limits

- **Comparing $E_{nj}$ directly with $-13.6\unit{eV}$.** Subtract the rest energy first. On a computer, subtracting two numbers that agree to five digits also loses precision.
- **Taking $\ell$ as a good quantum number.** The upper and lower components have different $\ell$. The letters s, p, d refer to the upper pair, which dominates in light atoms. Only $j$, its projection and parity are exact.
- **Trusting the formula near $Z=137$.** For $j=\tfrac12$, $\gamma$ becomes imaginary when $Z\alpha>1$. The failure belongs to the point nucleus: a nucleus of finite size cuts off the potential and moves the limit to larger $Z$.
- **Expecting a perfect match with experiment.** The $2\mathrm s_{1/2}$ and $2\mathrm p_{1/2}$ levels are degenerate here, but in nature they are about $1\unit{GHz}$ apart. This [Lamb shift](../../atomic-molecular-optical-physics/one-electron-atoms/lamb-shift.md) comes from the quantized electromagnetic field.

The nucleus is also taken as infinitely heavy and without a magnetic moment. Its recoil and the hyperfine structure must be added separately.

## Connections

Arnold Sommerfeld had obtained the same formula in 1916 from relativistic electron orbits, long before spin was known. Its agreement with the Dirac result is a famous coincidence of the old quantum theory. The derivation follows the same path as the non-relativistic hydrogen atom: separate the angles, factor out both ends, stop the series. The other side of the Dirac equation, its negative-energy solutions in strong potentials, is the subject of the *Klein paradox*.
