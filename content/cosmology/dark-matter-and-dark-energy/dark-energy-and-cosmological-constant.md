---
id: cosmology/dark-matter-and-dark-energy/dark-energy-and-cosmological-constant
title: Dark energy and the cosmological constant
summary: The unknown component driving cosmic acceleration, modeled by a cosmological constant or dynamical fields.
prerequisites: [cosmology/dark-matter-and-dark-energy/accelerating-expansion]
tags: [cosmology, dark-energy, cosmological-constant, vacuum-energy, equation-of-state, quintessence]
aliases: [energia oscura, costante cosmologica]
references:
  - title: "DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints"
    author: DESI Collaboration
    url: https://arxiv.org/abs/2503.14738
    license: CC-BY-4.0
    note: "Abstract: preference for varying dark energy 3.1 sigma with the CMB, 2.8 to 4.2 sigma with supernovae."
  - title: "The Dark Energy Survey Supernova Program: A Reanalysis Of Cosmology Results"
    author: Popovic et al.
    url: https://arxiv.org/abs/2511.07517
    license: CC-BY-SA-4.0
    note: "Abstract: recalibrated sample, w0 = -0.803 +/- 0.054, wa = -0.72 +/- 0.21, significance 3.2 sigma instead of 4.2."
  - title: "DESI DR2 Results IV: Alcock-Paczynski Measurements from the Lyman Alpha Forest and Cosmological Constraints"
    author: DESI Collaboration
    url: https://arxiv.org/abs/2607.27410
    license: CC-BY-4.0
    note: "Abstract: varying dark energy preferred at 2.7 sigma with the CMB, 3.2 sigma with supernovae added; effective redshift 2.33."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Compress a gas and it pushes back; let it expand and it cools and thins out. Now imagine something that does not thin out at all. Double the volume, and there is twice as much of it, at the same density. Space filled with such a substance behaves strangely: its gravity does not pull things together but drives them apart. The [accelerating expansion](accelerating-expansion.md) of the universe says that something close to this makes up about $70\%$ of the present energy budget.

The general name is **dark energy**. The simplest version is the **cosmological constant** $\Lambda$, a term that general relativity allows and that Einstein introduced in 1917 for a different purpose. It may be a constant of nature, the energy of empty space, or an approximation to something that changes slowly. This page explains what each possibility means, why the measured value is so puzzling, and how the possibilities can be told apart.

## The cosmological constant

Conventions: metric signature $(-,+,+,+)$, coordinate $x^0 = ct$. With $G_{\mu\nu}$ the Einstein tensor, which measures curvature, and $T_{\mu\nu}$ the energy-momentum tensor of matter, the field equations with a cosmological term are

$$
G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4}\,T_{\mu\nu},
$$

where $\Lambda$ is a constant in $\mathrm{m^{-2}}$. Now move the term to the right, and compare it with the tensor of a uniform fluid of mass density $\rho$, pressure $p$ and four-velocity $U_\mu$ (with $U_\mu U^\mu = -c^2$):

$$
T_{\mu\nu} = \left(\rho + \frac{p}{c^2}\right)U_\mu U_\nu + p\,g_{\mu\nu} .
$$

On the right the term is $-\Lambda g_{\mu\nu}$. It equals $8\pi G/c^4$ times such a tensor if the part with $U_\mu$ vanishes, that is $\rho = -p/c^2$, and if $p = -\Lambda c^4/8\pi G$. So

$$
\boxed{\;\rho_\Lambda = \frac{\Lambda c^2}{8\pi G},\qquad p_\Lambda = -\rho_\Lambda c^2\;}
$$

A cosmological constant is indistinguishable from a fluid with $w = p/\rho c^2 = -1$. The four-velocity has dropped out, so this fluid has no rest frame. Every observer sees the same density. That is what one expects of empty space, and the energy of the vacuum must have this form for the same reason.

**Why negative pressure goes with constant density.** Let a volume $V$ of the substance grow by $\dd V$. If the density is constant, its energy increases by $\rho c^2\,\dd V$. By the [first law](../../thermodynamics/first-law/first-law-of-thermodynamics.md), without heat, the change is $-p\,\dd V$. The two agree only for $p = -\rho c^2$.

**Why it repels.** In the acceleration equation $\ddot a/a = -\frac{4\pi G}{3}(\rho + 3p/c^2)$ the bracket is $-2\rho_\Lambda$. The contribution is $\ddot a/a = +\Lambda c^2/3$. A uniform pressure exerts no force by itself, since there is no gradient. The effect is purely gravitational.

## How big is it?

Take $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_\Lambda = 0.69$. Then

$$
\Lambda = \frac{3H_0^2\,\Omega_\Lambda}{c^2} = 1.2\times10^{-52}\unit{m^{-2}},\qquad
\rho_\Lambda = 6.4\times10^{-27}\unit{kg/m^3},
$$

an energy density of $5.7\times10^{-10}\unit{J/m^3}$. A cubic kilometre of space contains $0.57\unit J$. The length $1/\sqrt\Lambda$ is about $10$ billion light-years, so its effects are cosmological.

**Around a mass.** For slow motion in a weak field, a body at distance $r$ from a mass $M$ has the acceleration

$$
\ddot r = -\frac{GM}{r^2} + \frac{\Lambda c^2}{3}\,r .
$$

The first term is the usual attraction, the second is the repulsion found above. They balance at $r_0 = (3GM/\Lambda c^2)^{1/3}$. For the Sun this is $108\unit{pc}$. At the distance of the Earth the second term is $10^{-22}$ of the first. For a cluster of $10^{15}$ solar masses $r_0 = 11\unit{Mpc}$, much larger than the cluster itself. This is why dark energy does not tear bound systems apart, and why it limits how large a bound system can become.

## The cosmological constant problem

Quantum mechanics gives a field a zero-point energy, $\frac12\hbar\omega$ for each mode. Add these for a massless field, up to a maximum wavenumber $k_\text{max}$. With $\omega = ck$ and $4\pi k^2\,\dd k/(2\pi)^3$ modes per unit volume,

$$
u = \int_0^{k_\text{max}}\frac{\hbar ck}{2}\,\frac{4\pi k^2\,\dd k}{(2\pi)^3} = \frac{\hbar c\,k_\text{max}^4}{16\pi^2} .
$$

If the theory were valid up to the Planck energy, $1.2\times10^{19}\unit{GeV}$, then $k_\text{max} = 6\times10^{34}\unit{m^{-1}}$ and $u = 3\times10^{111}\unit{J/m^3}$: larger than the observed value by a factor of about $10^{121}$. Stopping at $100\unit{GeV}$, an energy where the theory has been tested, still gives a factor of $10^{52}$. To obtain the observed density the cut-off would have to be near $0.01\unit{eV}$, an energy at which we know physics very well.

This is a rough estimate, not a prediction. A sharp cut-off is not invariant under changes of observer, and the number depends on the method. More careful treatments give contributions of the order of the fourth power of the masses of the known particles, still far too large. And $\Lambda$ in the field equations is a free constant, to which the vacuum energy is added, so only the sum is observable. The problem is that the sum is so much smaller than its known parts. No accepted explanation exists.

**The coincidence.** The ratio $\rho_\Lambda/\rho_m$ grows as $a^3$. It was about $2\times10^{-9}$ when the microwave background was released, and it is about 2 now. Why we live near the time of equality is a second question, on which opinions differ as to whether it needs an answer.

## If it is not constant

Let the equation of state $w(a)$ be a function of the scale factor. Energy conservation, $\dd\rho/\rho = -3(1 + w)\,\dd a/a$, holds if dark energy exchanges no energy with matter. A common trial form is linear in $a$, with $w_0$ the present value:

$$
w(a) = w_0 + w_a(1 - a) .
$$

Substituting, $\dd\ln\rho = -3(1 + w_0 + w_a)\,\dd\ln a + 3w_a\,\dd a$, and integrating from $a = 1$,

$$
\rho(a) = \rho_0\,a^{-3(1 + w_0 + w_a)}\,e^{-3w_a(1 - a)} .
$$

For $w_0 = -1$, $w_a = 0$ it is constant. The formula is a convenient description of data, not a theory.

**A field.** The natural physical model is a scalar field $\phi$ like the one used for *slow-roll inflation*, at an enormously lower energy. It is called **quintessence**. In units with $\hbar = c = 1$,

$$
w = \frac{\frac12\dot\phi^2 - V(\phi)}{\frac12\dot\phi^2 + V(\phi)} .
$$

For $V \ge 0$, $w$ lies between $-1$ and $1$. It is close to $-1$ when the field rolls slowly. That requires a mass not much above $\hbar H_0/c^2$, about $10^{-33}\unit{eV}/c^2$. Such a field does not solve the cosmological constant problem. It assumes that the vacuum energy is zero for some other reason. A value $w < -1$, called *phantom*, is impossible for it, and would need more unusual physics.

**Changed gravity.** Acceleration might also mean that general relativity fails at the largest distances. Models of this kind usually also change the growth of structure. They are tested by comparing growth with expansion.

![(a) Density of dark energy divided by its present value against redshift. It is constant for w = -1 (thick), grows slowly into the past for constant w = -0.9 (dashed), and rises and then falls for the varying form with present value -0.803 and slope parameter -0.72 (dotted), fitted to data in 2025. The thin curve is the density of matter in units of the present dark energy density. (b) Change of comoving distance relative to w = -1, with the same matter density and expansion rate today. The differences are one or two per cent.](../../../figures/cosmology/dark-matter-and-dark-energy/dark-energy-density-and-distances.svg)

## Worked example: what must be measured

Suppose $w = -0.9$ instead of $-1$, with $H_0$ and $\Omega_m = 0.31$ unchanged. At redshift 1, $a = \frac12$, the density of dark energy would be higher by $2^{0.3} = 1.23$. Dark energy was then only about a quarter of the total, so $H$ changes little, and the comoving distance decreases by $2.0\%$. The change in the brightness of a supernova is twice that, $4\%$ or $0.04$ magnitudes. A single supernova scatters by about $0.15$ magnitudes. Hundreds are needed for a clear result, and the calibration between near and far samples must be good to about a hundredth of a magnitude. This is why claims about $w$ depend so much on systematic errors.

## What the data say

Assuming a constant $w$, combinations of the microwave background, supernovae and galaxy clustering have given values close to $-1$, with uncertainties of a few per cent: $-0.981 \pm 0.022$ in an analysis led by the Dark Energy Survey in January 2026.

Allowing $w$ to vary has given a more interesting result. In March 2025 the DESI collaboration published distances from the clustering of millions of galaxies and quasars. Combined with the microwave background and supernovae, they fit better with $w_0 > -1$ and $w_a < 0$. The preference over a constant $\Lambda$ was $2.8$, $3.8$ or $4.2$ standard deviations, depending on which of three supernova collections was used. In November 2025 the Dark Energy Survey recalibrated its supernovae, the collection with the strongest signal. Its value fell from $4.2$ to $3.2$, with $w_0 = -0.803 \pm 0.054$ and $w_a = -0.72 \pm 0.21$. In July 2026 DESI added a new measurement from hydrogen absorption at redshift $2.3$ and found $2.7$ standard deviations with the microwave background alone, and $3.2$ with supernovae.

At the end of 2026 this is a hint, not a discovery. It appears only when different kinds of data are combined, each with its own systematic errors, and the fitted curve passes through $w = -1$ at a redshift a little below $0.4$, which simple quintessence cannot do. More data are coming from DESI, the Euclid satellite, whose first products for cosmological analysis are planned for June 2027, and the Rubin Observatory.

## The future

With a true cosmological constant, matter thins out and $H$ tends to $H_0\sqrt{\Omega_\Lambda} = 58\unit{km\,s^{-1}\,Mpc^{-1}}$. Distances between unbound galaxies then double every $11.7$ billion years. Light emitted now from beyond a certain distance will never reach us. If dark energy fades, this need not happen.

## Checks

- **Dimensions.** $\Lambda c^2/G$ is $\mathrm{m^{-2}\,(m/s)^2/(m^3\,kg^{-1}\,s^{-2}) = kg/m^3}$. $\hbar ck^4$ is $\mathrm{J\,m\cdot m^{-4} = J/m^3}$.
- **No dark energy.** For $\Lambda \to 0$, $r_0 \to \infty$ and Newton's law is recovered.
- **Early universe.** For $w$ near $-1$ dark energy is negligible at high redshift, and nucleosynthesis is unaffected.

## Common mistakes

- **Saying that negative pressure pushes space outwards.** Pressure acts here through gravity. Mechanically, negative pressure is tension.
- **Using dark energy and cosmological constant as synonyms.** The second is one model of the first.
- **Quoting "120 orders of magnitude" as a failed prediction.** It is an estimate that depends on an assumed cut-off.
- **Looking for lost energy.** The energy in an expanding volume of vacuum grows. In general relativity an expanding universe has no conserved total energy, only the local law used above.
- **Mixing sign conventions.** With signature $(+,-,-,-)$ the term is written $-\Lambda g_{\mu\nu}$. The physics is the same.

## Connections

The page interprets the observations described in [accelerating expansion](accelerating-expansion.md). The densities enter the *Friedmann equations* and the *cosmological parameters*. Nearly the same equation of state, at an enormously larger energy density, is thought to have driven *inflationary expansion*.
