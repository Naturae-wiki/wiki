---
id: quantum-mechanics/scattering/lippmann-schwinger-equation
title: Lippmann-Schwinger equation
summary: Integral equation for scattering states that includes the outgoing boundary condition.
prerequisites:
  - quantum-mechanics/scattering/scattering-cross-section
  - quantum-mechanics/postulates-and-formalism/dirac-notation
tags: [quantum-mechanics, scattering, green-function, integral-equation]
aliases: [equazione di Lippmann-Schwinger]
references:
  - title: Lippmann–Schwinger equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lippmann%E2%80%93Schwinger_equation
    license: CC-BY-SA-4.0
    note: "Checked the 1950 origin, the split of H into free part and interaction, the complex shift of the denominator, and the role of in and out states."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Schrödinger equation is a differential equation, and it does not say by itself what the wave should do far away. In a scattering problem that information is essential: a plane wave comes in and only outgoing waves leave the target. The Lippmann-Schwinger equation, published by Bernard Lippmann and Julian Schwinger in 1950, is an integral equation that contains both the dynamics and this boundary condition. It is the usual starting point for approximations.

## The idea in words

Think of the potential as a set of small sources distributed over the target. The wave that arrives at a point $\vec r'$ inside the target makes that point emit a spherical wave, with a strength proportional to the local potential and to the local value of the wave. The total wave is the incident one plus the sum of all these emitted waves.

There is a complication. The wave that reaches $\vec r'$ is the total wave, which already includes what the other points have emitted. The unknown therefore appears on both sides of the equation. The equation demands that the wave be consistent with its own scattering. If the target is weak we can start from the incident wave and iterate, and each iteration adds one more scattering event.

## Precise statement

Write the Hamiltonian as $H=H_0+V$, with $H_0=\hat p^2/2\mu$ the kinetic energy of a particle of mass $\mu$ and $V$ a localized potential energy. Let $|\vec k\rangle$ be a plane-wave state with $H_0|\vec k\rangle=E|\vec k\rangle$ and $E=\hbar^2k^2/2\mu$. The **Lippmann-Schwinger equation** is

$$
|\psi^{(\pm)}\rangle=|\vec k\rangle+\frac{1}{E-H_0\pm\mathrm i\varepsilon}\,V\,|\psi^{(\pm)}\rangle
$$

in the limit $\varepsilon\to0^+$, where $\varepsilon$ is a positive energy. The fraction denotes the inverse operator, called the free **Green operator** or resolvent. The plus sign gives outgoing scattered waves and the minus sign gives incoming ones. The physical state of an experiment with a prepared beam is $|\psi^{(+)}\rangle$.

For a potential that depends on position, and with the incident wave normalized as $e^{\mathrm i\vec k\cdot\vec r}$, the outgoing equation reads

$$
\psi(\vec r)=e^{\mathrm i\vec k\cdot\vec r}-\frac{\mu}{2\pi\hbar^2}\int\frac{e^{\mathrm ik|\vec r-\vec r'|}}{|\vec r-\vec r'|}\,V(\vec r')\,\psi(\vec r')\,\dd^3r'
$$

## Derivation

**From the Schrödinger equation.** The equation $H|\psi\rangle=E|\psi\rangle$ can be rearranged as $(E-H_0)|\psi\rangle=V|\psi\rangle$. We want a solution that reduces to $|\vec k\rangle$ when $V=0$. Formally we divide by $E-H_0$ and add $|\vec k\rangle$, which is allowed because $(E-H_0)|\vec k\rangle=0$. The division is not defined as it stands, because $E$ belongs to the spectrum of $H_0$: there are free states with exactly this energy. Shifting the denominator by $\pm\mathrm i\varepsilon$ makes the inverse exist. The two signs give two different limits, and we must find out what each means.

**The Green function.** Let $\vec R=\vec r-\vec r'$. We need $G(\vec R)=\langle\vec r|(E-H_0+\mathrm i\varepsilon)^{-1}|\vec r'\rangle$. Inserting a complete set of plane waves,

$$
G=\int\frac{\dd^3k'}{(2\pi)^3}\,\frac{e^{\mathrm i\vec k'\cdot\vec R}}{E-\hbar^2k'^2/2\mu+\mathrm i\varepsilon}
=\frac{2\mu}{\hbar^2}\int\frac{\dd^3k'}{(2\pi)^3}\,\frac{e^{\mathrm i\vec k'\cdot\vec R}}{k^2-k'^2+\mathrm i\eta}
$$

with $\eta=2\mu\varepsilon/\hbar^2$. The integral over the directions of $\vec k'$ gives $4\pi\sin(k'R)/k'R$. The remaining integrand is even in $k'$, so we extend it to the whole real line and replace $\sin k'R$ by $e^{\mathrm ik'R}/\mathrm i=\sin k'R-\mathrm i\cos k'R$. The added cosine, multiplied by $k'$, is odd and integrates to zero:

$$
G=\frac{2\mu}{\hbar^2}\,\frac{1}{4\pi^2\mathrm iR}\int_{-\infty}^{\infty}\frac{k'\,e^{\mathrm ik'R}}{k^2-k'^2+\mathrm i\eta}\,\dd k'
$$

**Which pole counts.** The denominator vanishes at $k'=\pm(k+\mathrm i\eta/2k)$ for small $\eta$. Since $R>0$, the exponential decays in the upper half plane and the contour can be closed there. It encloses only the pole near $+k$, as the figure shows. By the [residue theorem](../../analysis/complex-analysis/residue-theorem.md) the integral equals $2\pi\mathrm i\times(-\tfrac12e^{\mathrm ikR})$, and

$$
G(\vec R)=-\frac{\mu}{2\pi\hbar^2}\,\frac{e^{\mathrm ikR}}{R}
$$

This is an outgoing wave. With $-\mathrm i\varepsilon$ the poles move to the other sides of the axis, the enclosed one is near $-k$, and the result contains $e^{-\mathrm ikR}$. The sign of $\varepsilon$ is therefore the boundary condition. Apart from the constant, $G$ is the outgoing solution for a point source of the [Helmholtz equation](../../differential-equations/partial-differential-equations/helmholtz-equation.md).

![Left: complex plane of the integration variable, with the pole near plus k lifted above the real axis and the pole near minus k pushed below it; a contour closed in the upper half plane encloses only the first. Right: wave function for a repulsive shell with g = 0.5; the iterations 0 to 3 alternate around the exact solution, which is 2/3 inside the shell](../../../figures/quantum-mechanics/scattering/green-function-and-iterations.svg)

**Reading off the amplitude.** Let $r\to\infty$, with $\vec r'$ inside the target, and let $\vers r$ be the direction of observation. Then $|\vec r-\vec r'|\approx r-\vers r\cdot\vec r'$ in the exponent and $|\vec r-\vec r'|\approx r$ in the denominator. Define $\vec k'=k\vers r$, the wave vector of the detected particle. The integral equation becomes $e^{\mathrm i\vec k\cdot\vec r}+f\,e^{\mathrm ikr}/r$ with

$$
f=-\frac{\mu}{2\pi\hbar^2}\int e^{-\mathrm i\vec k'\cdot\vec r'}\,V(\vec r')\,\psi(\vec r')\,\dd^3r'
$$

This is exactly the form required on the page [Scattering cross section](scattering-cross-section.md), and $\dd\sigma/\dd\Omega=|f|^2$. The formula is exact. It needs $\psi$ only where $V\neq0$.

## Worked example: a repulsive shell

Take $V(r)=\lambda\,\delta(r-R)$, a thin spherical shell of radius $R$. The strength $\lambda$ is an energy times a length. Let the energy be so low that $kR\ll1$; then every exponential can be replaced by $1$ near the target.

The delta fixes $r'=R$, and by symmetry $\psi$ has the same value $\psi(R)$ all over the shell. The average of $1/|\vec r-\vec r'|$ over a sphere of radius $R$ is $1/R$ inside and $1/r$ outside, as for the potential of a charged shell. Multiplying by the area $4\pi R^2$ gives

$$
\psi(r)=1-g\,\psi(R)\,\frac{R}{\max(r,R)},\qquad g=\frac{2\mu\lambda R}{\hbar^2}
$$

The number $g$ is dimensionless. Setting $r=R$ turns the integral equation into an algebraic one, $\psi(R)=1-g\,\psi(R)$. Therefore

$$
\psi(R)=\frac{1}{1+g},\qquad f=-\frac{gR}{1+g}
$$

**Numbers.** For a neutron on a heavy fixed target, $\hbar^2/2\mu=20.7\unit{MeV\,fm^2}$. With $R=2.00\unit{fm}$ and $\lambda=5.18\unit{MeV\,fm}$ we get $g=0.500$. Then $\psi(R)=0.667$, $f=-0.667\unit{fm}$ and $\sigma=4\pi f^2=5.59\unit{fm^2}$.

**Iterating instead.** Start with $\psi_0=1$ and insert it on the right. The values on the shell are $1,\ 0.5,\ 0.75,\ 0.625,\ 0.688,\dots$, which are the partial sums of $1-g+g^2-g^3+\dots$. They approach $0.667$. Using only the incident wave gives $f=-gR=-1.00\unit{fm}$ and $\sigma=12.6\unit{fm^2}$, more than twice the correct value.

## Checks

**Dimensions.** The factor $\mu/\hbar^2$ has units $\mathrm{J^{-1}\,m^{-2}}$. Multiplied by $V\,\dd^3r'$, in $\mathrm{J\,m^3}$, it gives metres, as needed for $f$.

**Hard shell.** For $g\to\infty$ the wave vanishes on the shell and $f\to-R$, so $\sigma=4\pi R^2$. This is the known low-energy result for an impenetrable sphere.

**Attraction.** For $g=-1$ the amplitude diverges. This is the strength at which the shell first acquires a bound state. At zero energy the radial function $u=r\psi$ is proportional to $r$ inside, and the delta changes its slope from $1$ to $1+g=0$ outside: it is on the point of bending down into a decaying exponential.

**Series.** The exact answer exists for every $g\neq-1$, but the iteration converges only for $|g|<1$. A finite solution does not guarantee a useful series.

## Common mistakes

- **Taking the equation as a solution.** It is an equation for $\psi$, not a formula. Replacing $\psi$ by the plane wave on the right is an approximation, the Born approximation.
- **Setting $\varepsilon=0$ too early.** Without the shift the integral over $k'$ is undefined, and the choice between incoming and outgoing waves is lost. The limit is taken after the integration.
- **Reading $\varepsilon$ as absorption.** It is a device that selects the boundary condition, and it goes to zero at the end.
- **Mixing normalizations.** With $\langle\vec r|\vec k\rangle=(2\pi)^{-3/2}e^{\mathrm i\vec k\cdot\vec r}$ the amplitude is $f=-(4\pi^2\mu/\hbar^2)\langle\vec k'|V|\psi^{(+)}\rangle$. With plane waves of unit amplitude the factor is $\mu/2\pi\hbar^2$, as above.

## Limits and connections

The derivation needs a potential that falls off faster than $1/r$. For a pure Coulomb potential the plane wave is not the correct starting point at any distance. Stationary states are also an idealization: a real particle is a wave packet, and the sign $+\mathrm i\varepsilon$ corresponds to a packet that was free in the distant past.

The notation is that of [Dirac notation](../postulates-and-formalism/dirac-notation.md), and the Green function is a case of the general method for [differential operators](../../differential-equations/greens-functions/greens-functions-for-differential-operators.md). The first iteration is the subject of the next page, *Born approximation*. The *Scattering matrix* relates the states with the two signs of $\varepsilon$.
