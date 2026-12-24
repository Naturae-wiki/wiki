---
id: quantum-mechanics/scattering/born-approximation
title: Born approximation
summary: First-order solution of the scattering problem, with amplitude given by the Fourier transform of the potential.
prerequisites:
  - quantum-mechanics/scattering/lippmann-schwinger-equation
tags: [quantum-mechanics, scattering, born-approximation, fourier-transform]
aliases: [approssimazione di Born]
references:
  - title: Born approximation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Born_approximation
    license: CC-BY-SA-4.0
    note: "Checked in words the replacement of the total by the incident field, the Fourier transform statement, the validity condition, the 1926 paper and the distorted-wave variant."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When a target disturbs an incoming wave only slightly, the scattering can be calculated by pretending that every point of the target sees the undisturbed wave. This is the Born approximation, introduced by Max Born in 1926. It gives a formula that can be used at once, and it has a clear meaning: the angular distribution of the scattered particles displays the Fourier transform of the potential.

## The idea in words

Each point of the target emits a small spherical wave, driven by the wave that reaches it. In a detector at a given angle, the contributions from different points arrive with different phases, because the paths have different lengths. The amplitude is the sum of all contributions, each weighted by the potential at the point it comes from.

If the momentum of the particle changes little, all contributions are nearly in phase and add up. If the change is large, waves from points a short distance apart cancel. Scattering at large angles is therefore sensitive to the fine details of the potential, and scattering at small angles only to its overall strength. This is the same principle by which the diffraction of X-rays reveals the arrangement of atoms.

What the approximation leaves out is multiple scattering: a wave emitted at one point and scattered again at another.

## Precise statement

A particle of mass $\mu$ arrives with wave vector $\vec k$ and is detected with wave vector $\vec k'$. The scattering is elastic, so $|\vec k'|=|\vec k|=k$. Define

$$
\vec q=\vec k'-\vec k,\qquad q=2k\sin\frac\theta2
$$

where $\theta$ is the scattering angle. The vector $\hbar\vec q$ is the **momentum transfer**, the change in the momentum of the particle. The length $q$ is the base of an isosceles triangle with two sides $k$ and the angle $\theta$ between them. The Born amplitude is

$$
f_\text{B}(\vec q)=-\frac{\mu}{2\pi\hbar^2}\int e^{-\mathrm i\vec q\cdot\vec r}\,V(\vec r)\,\dd^3r
$$

a length, and $\dd\sigma/\dd\Omega\approx|f_\text{B}|^2$. The integral is the three-dimensional [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the potential energy. For a central potential it reduces to one dimension:

$$
f_\text{B}(q)=-\frac{2\mu}{\hbar^2q}\int_0^\infty r\,V(r)\,\sin(qr)\,\dd r
$$

## Derivation

**First iteration.** The [Lippmann-Schwinger equation](lippmann-schwinger-equation.md) leads to the exact amplitude

$$
f=-\frac{\mu}{2\pi\hbar^2}\int e^{-\mathrm i\vec k'\cdot\vec r}\,V(\vec r)\,\psi(\vec r)\,\dd^3r
$$

where $\psi$ is the full wave with incident part $e^{\mathrm i\vec k\cdot\vec r}$. The Born approximation replaces $\psi$ by $e^{\mathrm i\vec k\cdot\vec r}$. The exponents combine into $e^{-\mathrm i(\vec k'-\vec k)\cdot\vec r}$, which gives $f_\text{B}$. Inserting the improved wave again gives the second Born term, with two factors of $V$, and so on. The result is a power series in the strength of the potential, the **Born series**.

**Central potential.** Choose the polar axis of the integration along $\vec q$. With $c$ the cosine of the angle between $\vec q$ and $\vec r$,

$$
\int e^{-\mathrm i\vec q\cdot\vec r}\,\dd\Omega=2\pi\int_{-1}^1e^{-\mathrm iqrc}\,\dd c=\frac{4\pi\sin qr}{qr}
$$

Multiplying by $r^2V(r)$ and by the prefactor gives the one-dimensional formula.

**When it is valid.** The replacement is good if the scattered part of $\psi$ is small compared with $1$ inside the target. Estimate it at the centre, where it is usually largest. From the integral equation, with the incident wave on the right,

$$
\psi_\text{sc}(0)\approx-\frac{\mu}{2\pi\hbar^2}\int\frac{e^{\mathrm ikr}}{r}V(r)\,e^{\mathrm i\vec k\cdot\vec r}\,\dd^3r
=-\frac{\mu}{\mathrm i\hbar^2k}\int_0^\infty V(r)\,(e^{2\mathrm ikr}-1)\,\dd r
$$

Let the potential have typical strength $V_0$ and range $R$.

- **Slow particles**, $kR\ll1$. Then $e^{2\mathrm ikr}-1\approx2\mathrm ikr$, and the condition is $\mu|V_0|R^2/\hbar^2\ll1$. An attractive potential that satisfies it is too weak to bind a particle.
- **Fast particles**, $kR\gg1$. The oscillating term averages out and the condition becomes $|V_0|R/\hbar v\ll1$, where $v=\hbar k/\mu$ is the speed. It says that the phase accumulated while crossing the target is small. For a given potential it improves as the speed grows.

## Worked example: a screened Coulomb potential

A nucleus of charge $Ze$ surrounded by the electrons of its atom acts on an incoming electron approximately as

$$
V(r)=-\frac Cr\,e^{-r/a},\qquad C=\frac{Ze^2}{4\pi\varepsilon_0}
$$

where $a$ is the screening length. A potential of this shape is called a Yukawa potential. The integral needed is

$$
\int_0^\infty e^{-r/a}\sin(qr)\,\dd r=\frac{q}{q^2+1/a^2}
$$

so that

$$
f_\text{B}=\frac{2\mu C}{\hbar^2}\,\frac{1}{q^2+1/a^2},\qquad
\sigma_\text{B}=\frac{16\pi\mu^2C^2a^4}{\hbar^4}\,\frac{1}{1+4k^2a^2}
$$

The total cross section follows from $\dd\Omega=(\pi/k^2)\,\dd(q^2)$, integrated from $q=0$ to $q=2k$.

**Numbers.** Take electrons of $10\unit{keV}$ on carbon, $Z=6$. A common estimate of the screening length is $a=0.885\,a_0Z^{-1/3}=0.0258\unit{nm}$, with $a_0$ the Bohr radius. Then $k=512\unit{nm^{-1}}$, $ka=13.2$ and $2\mu C/\hbar^2=227\unit{nm^{-1}}$. The approximation gives

- $f_\text{B}(0)=227\times0.0258^2=0.151\unit{nm}$, so $\dd\sigma/\dd\Omega=0.0227\unit{nm^2/sr}$ forwards;
- $5.72\times10^{-4}\unit{nm^2/sr}$ at $10°$, where $q=89.3\unit{nm^{-1}}$;
- $\sigma_\text{B}=4.08\times10^{-4}\unit{nm^2}$.

Most of the scattering lies within a few times $1/ka=0.076\unit{rad}=4.3°$.

**How good is it?** The parameter for fast particles, with $V_0R\sim C$, is $C/\hbar v=0.22$. The potential can also be treated exactly, by solving the radial equation numerically for 150 values of $\ell$. The exact total cross section is $4.01\times10^{-4}\unit{nm^2}$, so the Born value is 2% too high. At $90°$ it is 3% too low. The figure compares the two.

![Differential cross section of 10 keV electrons on screened carbon, on a logarithmic scale from 0 to 120 degrees. The Born curve passes through the circles of the exact calculation. The Rutherford curve without screening agrees with them beyond about 20 degrees and diverges towards zero angle](../../../figures/quantum-mechanics/scattering/born-screened-coulomb.svg)

## Checks

**Coulomb limit.** Let $a\to\infty$. Then $f_\text{B}\to2\mu C/\hbar^2q^2$. With $q^2=4k^2\sin^2(\theta/2)$ and $\hbar^2k^2=2\mu E$,

$$
\frac{\dd\sigma}{\dd\Omega}=\left(\frac{C}{4E}\right)^2\frac{1}{\sin^4(\theta/2)}
$$

This is the classical formula of [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md), and $\hbar$ has disappeared. The agreement is a peculiarity of the $1/r$ potential. It also hides an error: the exact Coulomb amplitude has an additional phase that the first Born term misses.

**Dimensions.** $\mu C/\hbar^2$ has units $\mathrm{kg\,J\,m/(J^2\,s^2)}=\mathrm{m^{-1}}$; divided by $q^2$ it gives a length.

**Large $q$.** For $qa\gg1$ the screening length drops out, and the amplitude is that of the bare nucleus. A collision with a large momentum transfer takes place deep inside the electron cloud, where screening has little effect. This is why the two curves in the figure merge.

**Small $q$.** For $qa\ll1$ the amplitude tends to $-(\mu/2\pi\hbar^2)\int V\,\dd^3r$. All directions with small $q$ see only the volume integral of the potential.

## Common mistakes

- **Expecting a check on the sign of $V$.** The cross section depends on $V^2$, so attraction and repulsion give the same result at this order.
- **Using the kinetic energy as the only criterion.** For slow particles the condition does not involve the energy: a weak potential can be treated at any energy, while a strong one requires fast particles.
- **Looking for conservation of probability.** For a real central potential $f_\text{B}$ is real. The *Optical theorem* requires a positive imaginary part of $f(0)$ whenever $\sigma>0$. There is no contradiction, because $\sigma$ is of second order in $V$ and the imaginary part appears in the second Born term.
- **Confusing $q$ and $k$.** At fixed angle, $q$ grows with $k$. Data taken at different energies fall on one curve when plotted against $q$, as long as the approximation holds.

## Limits and connections

The example ignores relativity, a correction of a few percent at $v/c=0.20$, and the fact that the projectile is identical to the atomic electrons. A potential that is infinite in some region, such as a hard sphere, cannot be treated at all: its Fourier integral diverges. When a strong part of the potential can be solved exactly, the *distorted-wave* version uses those exact waves in place of plane waves and treats only the rest to first order.

*Fermi's golden rule* with plane waves as final states gives the same cross section. The *Partial wave expansion* is complementary: it is most useful at low energy, where few values of $\ell$ contribute.
