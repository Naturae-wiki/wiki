---
id: quantum-mechanics/scattering/phase-shifts
title: Phase shifts
summary: Phase changes of each partial wave caused by the potential, which determine the cross section.
prerequisites:
  - quantum-mechanics/scattering/partial-wave-expansion
tags: [quantum-mechanics, scattering, phase-shift, scattering-length]
aliases: [sfasamenti, spostamenti di fase]
references:
  - title: Partial-wave analysis
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Partial-wave_analysis
    license: CC-BY-SA-4.0
    note: "Checked in words that the phase shift is half the phase of S for each angular momentum, and that it is real when flux is conserved."
  - title: Scattering length
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Scattering_length
    license: CC-BY-SA-4.0
    note: "Checked in words the definition as a low-energy limit and the hard-sphere value a = R, which fixes the sign convention."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Far from the target a scattered particle is free again, and its radial wave is a sine, just as it would be without the target. The only trace that the potential can leave is a displacement of this sine. The displacement, measured as an angle for each angular momentum $\ell$, is the phase shift $\delta_\ell$. A set of real numbers thus contains everything that elastic scattering by a central potential can reveal at a given energy.

## The idea in words

Compare two waves with the same energy, one with the potential and one without. An attractive potential increases the kinetic energy near the centre. The wavelength is shorter there, the wave completes more of its oscillation inside, and outside it runs ahead: it looks like the free wave pulled towards the centre. A repulsive potential pushes the wave outwards, and it lags behind.

An experiment cannot follow the wave through the target, but the scattered wave is the difference between the displaced wave and the free one. A shift of zero, or of exactly half a wavelength, gives no scattering. A shift of a quarter of a wavelength gives the largest.

## Precise statement

A particle of mass $\mu$ and energy $E=\hbar^2k^2/2\mu$ is scattered by a localized central potential energy $V(r)$. Let $u_\ell(r)$ be the regular solution of the radial equation, with $u_\ell(0)=0$. At large $r$,

$$
u_\ell(r)\;\longrightarrow\;A\,\sin\!\left(kr-\frac{\ell\pi}{2}+\delta_\ell\right)
$$

with $A$ a constant. For $V=0$ the solution is $kr\,j_\ell(kr)$, with $j_\ell$ a spherical Bessel function, and $\delta_\ell=0$. The **phase shift** $\delta_\ell(k)$ is a dimensionless real angle, defined up to a multiple of $\pi$, because changing the sign of $u_\ell$ has no effect. In terms of it, the amplitude and cross section of the [partial wave expansion](partial-wave-expansion.md) are

$$
f(\theta)=\frac1k\sum_{\ell=0}^\infty(2\ell+1)\,e^{\mathrm i\delta_\ell}\sin\delta_\ell\,P_\ell(\cos\theta),\qquad
\sigma=\frac{4\pi}{k^2}\sum_{\ell=0}^\infty(2\ell+1)\sin^2\delta_\ell
$$

where $P_\ell$ are the Legendre polynomials and $\theta$ is the scattering angle.

## Derivation

**From the wave to the amplitude.** In the partial wave expansion the component $\ell$ of the full wave is, at large $r$, proportional to $S_\ell\,e^{\mathrm ikr}-(-1)^\ell e^{-\mathrm ikr}$, where $S_\ell=1+2\mathrm ikf_\ell$ and $f_\ell$ is the partial-wave amplitude. Write the shifted sine with exponentials:

$$
\sin\!\left(kr-\frac{\ell\pi}2+\delta_\ell\right)=\frac{e^{-\mathrm i\ell\pi/2}\,e^{-\mathrm i\delta_\ell}}{2\mathrm i}\left[e^{2\mathrm i\delta_\ell}\,e^{\mathrm ikr}-(-1)^\ell e^{-\mathrm ikr}\right]
$$

The two expressions agree if

$$
S_\ell=e^{2\mathrm i\delta_\ell},\qquad f_\ell=\frac{e^{2\mathrm i\delta_\ell}-1}{2\mathrm ik}=\frac{e^{\mathrm i\delta_\ell}\sin\delta_\ell}{k}
$$

The factor 2 has a simple origin: the wave is shifted once on the way in and once on the way out. Since $|f_\ell|^2=\sin^2\delta_\ell/k^2$, the formula for $\sigma$ follows.

**The sign.** Let $v=kr\,j_\ell(kr)$ be the free solution, and normalize $u_\ell$ with $A=1$. The two radial equations are $u_\ell''=[\ell(\ell+1)/r^2+2\mu V/\hbar^2-k^2]\,u_\ell$ and the same for $v$ without $V$. Therefore

$$
\frac{\dd}{\dd r}\left(u_\ell v'-u_\ell'v\right)=u_\ell v''-u_\ell''v=-\frac{2\mu}{\hbar^2}V\,u_\ell\,v
$$

Integrate from $0$ to $\infty$. At the origin both functions vanish. At infinity $u_\ell v'-u_\ell'v\to k\sin\delta_\ell$, from the two sines. So

$$
\sin\delta_\ell=-\frac{2\mu}{\hbar^2}\int_0^\infty V(r)\,u_\ell(r)\,r\,j_\ell(kr)\,\dd r
$$

This is exact. For a weak potential $u_\ell\approx kr\,j_\ell$ and the integrand has the sign of $V$. Attraction gives $\delta_\ell>0$, repulsion $\delta_\ell<0$.

**How to calculate it.** Suppose that $V=0$ for $r>R$. Outside, $u_\ell/r$ is proportional to $\cos\delta_\ell\,j_\ell(kr)-\sin\delta_\ell\,n_\ell(kr)$, where $n_\ell$ is the second, singular free solution. Let $j_\ell'$ and $n_\ell'$ be the derivatives with respect to the argument $kr$, and let $\beta$ be the value of $(u_\ell/r)'/(u_\ell/r)$ at $R$, found from the inside solution. Continuity gives

$$
\tan\delta_\ell=\frac{k\,j_\ell'(kR)-\beta\,j_\ell(kR)}{k\,n_\ell'(kR)-\beta\,n_\ell(kR)}
$$

**Low energy.** When $kR\ll1$ the solution just outside the potential is the zero-energy one, $r^{\ell+1}+c\,r^{-\ell}$, with a constant $c$ that does not depend on $k$. The free solutions behave there as $kr\,j_\ell\propto(kr)^{\ell+1}$ and $kr\,n_\ell\propto-(kr)^{-\ell}$. Comparing the ratios gives $\tan\delta_\ell\propto c\,k^{2\ell+1}$. High $\ell$ are suppressed: the centrifugal barrier keeps slow particles away. For $\ell=0$ the coefficient defines the **scattering length**

$$
a=-\lim_{k\to0}\frac{\tan\delta_0}{k},\qquad\sigma\to4\pi a^2
$$

## Worked example: neutron and proton

The deuteron, the bound state of a neutron and a proton with parallel spins, has a binding energy of $2.2246\unit{MeV}$. Model the force by a square well: $V=-V_0$ for $r<R$ and zero outside, with $R=2.10\unit{fm}$. The reduced mass gives $\hbar^2/2\mu=41.47\unit{MeV\,fm^2}$. Requiring the observed binding energy fixes $V_0=33.73\unit{MeV}$. We can now predict the scattering.

**Phase shift for $\ell=0$.** Inside, $u=\sin Kr$ with $K=\sqrt{k^2+2\mu V_0/\hbar^2}$. Outside, $u\propto\sin(kr+\delta_0)$. Continuity of $u'/u$ at $R$ gives

$$
\tan(kR+\delta_0)=\frac kK\tan KR
$$

At $E=10\unit{MeV}$ in the centre-of-mass frame, $k=0.4911\unit{fm^{-1}}$ and $K=1.0269\unit{fm^{-1}}$. Then $KR=2.157$, $\tan KR=-1.507$ and the right-hand side is $-0.721$. The sine inside has passed its maximum, so the angle lies in the second quadrant: $kR+\delta_0=144.2°$. Subtracting $kR=59.1°$ leaves $\delta_0=85.1°$. The cross section of this wave is

$$
\sigma_0=\frac{4\pi}{k^2}\sin^2\delta_0=51.7\unit{fm^2}=0.517\unit{b}
$$

close to the largest possible value. The same well gives $\delta_1=7.6°$ and $\sigma_1=0.027\unit{b}$, so $\ell=0$ dominates.

**Scattering length.** As $k\to0$, with $K_0=\sqrt{2\mu V_0}/\hbar=0.9019\unit{fm^{-1}}$,

$$
a=R-\frac{\tan K_0R}{K_0}=2.10+\frac{2.985}{0.9019}=5.41\unit{fm}
$$

The value extracted from experiments for parallel spins is about $5.42\unit{fm}$. The choice of $R$ matters little: $R=2.00\unit{fm}$, with $V_0$ adjusted to the same binding energy, gives $5.36\unit{fm}$. The cross section at zero energy is $4\pi a^2=3.68\unit{b}$ for this spin state. The antiparallel state has a negative scattering length, much larger in magnitude (about $-23.7\unit{fm}$), and an unpolarized beam measures a weighted average of the two.

![Left: radial function at 10 MeV with the well and without it; outside the shaded well both are sines of the same wavelength, and the first is pulled inwards by δ₀/k = 3.0 fm. Right: the phase shift for ℓ = 0 falls from 180 degrees at zero energy, crosses 90 degrees near 8 MeV and decreases slowly, while that for ℓ = 1 starts from zero](../../../figures/quantum-mechanics/scattering/square-well-phase-shift.svg)

## Checks

**Hard sphere.** With $u=0$ at $r=R$, the $\ell=0$ wave is $\sin(k(r-R))$, so $\delta_0=-kR$ and $a=R$. A repulsive potential has given a negative shift, and $\sigma\to4\pi R^2$.

**Dimensions.** In the integral formula, $2\mu V/\hbar^2$ is in $\mathrm{m^{-2}}$, $r\,\dd r$ in $\mathrm{m^2}$, and $u_\ell$ and $j_\ell$ are numbers. The result is a number, as a sine must be.

**High energy.** For a finite well $\delta_\ell\to0$ as $k\to\infty$, because the potential becomes negligible compared with $E$. If $\delta_0$ is followed continuously from there down to $k=0$, it reaches $180°$ in the example. This is an instance of **Levinson's theorem**: the total change $\delta_\ell(0)-\delta_\ell(\infty)$ is $\pi$ times the number of bound states with that $\ell$, apart from special cases with a state exactly at zero energy. The well has one bound state, the deuteron.

## Common mistakes

- **Reading a large phase shift as strong scattering.** The cross section contains $\sin^2\delta_\ell$. A potential with $\delta_0=180°$ is invisible in the $\ell=0$ wave. This explains the *Ramsauer-Townsend effect*, a deep minimum in the scattering of slow electrons by some noble gases.
- **Losing the branch of the arctangent.** A calculator would give $-35.8°$ for $kR+\delta_0$ in the example, and $\delta_0=-94.9°$. The cross section is the same, since the two differ by $180°$, but the continuity with energy and the link with bound states are lost.
- **Taking the sign of $a$ as the sign of the force.** The well is attractive, yet $a>0$. An attractive potential too weak to bind has $a<0$; when a bound state appears, $a$ jumps through infinity to positive values.
- **Forgetting $\sigma_\ell\propto1/k^2$.** The largest cross section allowed for each $\ell$ decreases with energy even if $\delta_\ell$ stays at $90°$.

## Limits and connections

Phase shifts are real only if no particles are absorbed; with absorption they acquire a positive imaginary part. A long-range $1/r$ potential shifts the phase by an amount that grows as $\ln r$, so there $\delta_\ell$ must be defined relative to Coulomb waves. The square well is a crude model of the nuclear force. It works at low energy because the wavelength is too long to resolve its shape.

The radial equation used here comes from [Central potentials](../three-dimensional-problems/central-potentials.md). A phase shift that rises quickly through $90°$ produces a sharp peak, the subject of *Scattering resonances*. The factors $e^{2\mathrm i\delta_\ell}$ are the elements of the *Scattering matrix*, and inserting $f(0)$ in terms of $\delta_\ell$ proves the *Optical theorem*.
