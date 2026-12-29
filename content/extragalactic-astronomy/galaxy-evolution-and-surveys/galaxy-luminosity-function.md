---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-luminosity-function
title: The galaxy luminosity function
summary: The number density of galaxies by luminosity, the Schechter function and its dependence on type and environment.
prerequisites: [extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-redshift-surveys]
tags: [astronomy, galaxies, luminosity-function, schechter-function, surveys]
aliases: [funzione di luminosità delle galassie, funzione di Schechter]
references:
  - title: "DESI DR2 Galaxy Luminosity Functions"
    author: S. G. Moore, S. Cole, M. Wilson et al.
    url: https://arxiv.org/abs/2511.01803
    license: CC-BY-4.0
    note: Checked the magnitude form, r-band parameters (Table 1), survey limit, 1/Vmax estimator, poor quality of the fit, red and blue functions, environment trends, feedback.
  - title: "Galaxy populations in groups and clusters - II. Conditional luminosity functions at redshifts from z ~ 1 to z ~ 0"
    author: C. Gao, C. Li, H. Mo et al.
    url: https://arxiv.org/abs/2604.04794
    license: CC-BY-4.0
    note: Checked the faint-end slopes of red and blue satellites in groups and clusters, and the two explanations of the red upturn.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How many galaxies are there? The question has no answer until one says how faint a galaxy may be and still count. A box of space that holds one galaxy as bright as the great spirals typically holds about a hundred fainter ones, if one counts down to a thousandth of that brightness. The **galaxy luminosity function** is the census that takes this into account: it gives, for each luminosity, the number of galaxies per unit volume. A theory of galaxy formation must reproduce it, and an observer needs it to predict what a survey will find.

The picture to keep in mind is a curve with two regimes. Among faint galaxies the numbers rise slowly and steadily towards lower luminosity. Among bright ones they collapse. The bend between the two defines a characteristic luminosity, written $L^*$, and most of the starlight in the universe comes from galaxies within a factor of ten or so of it.

## Definition and the Schechter form

Let $\phi(L)\,\dd L$ be the mean number of galaxies per unit volume with luminosity between $L$ and $L+\dd L$, measured in a stated wavelength band. The volume is comoving, so that expansion alone does not change $\phi$. In 1976 Paul Schechter proposed a formula with three parameters that is still the standard description:

$$
\phi(L)\,\dd L = \phi^*\left(\frac{L}{L^*}\right)^{\alpha}e^{-L/L^*}\,\frac{\dd L}{L^*} .
$$

The normalisation $\phi^*$ is a number per volume, $L^*$ is the luminosity of the bend or "knee", and $\alpha$ is the dimensionless faint-end slope. For $L\ll L^*$ the exponential is close to 1 and a power law remains. For $L\gg L^*$ the exponential wins.

Observers work with absolute [magnitudes](../../astrophysics/observational-foundations/magnitudes.md). Since $L/L^* = 10^{-0.4(M-M^*)}$, a step $\dd M$ corresponds to $|\dd L| = 0.4\ln10\;L\,\dd M$. Substituting,

$$
\Phi(M) = 0.4\ln10\;\phi^*\,x^{\alpha+1}e^{-x},\qquad x = 10^{-0.4(M-M^*)} .
$$

The exponent is now $\alpha+1$, because equal steps of magnitude are wider steps of luminosity for bright galaxies. A slope $\alpha=-1$ therefore appears *flat* in a plot against magnitude, and $\alpha<-1$ rises towards the faint side.

![The Schechter function for the parameters used on this page. (a) Number of galaxies per volume and magnitude (solid), compared with its power-law factor (dashed) and its exponential factor (dotted). (b) Share of the emitted light (dashed) and make-up of a catalogue limited by apparent brightness (solid), per magnitude. Faint galaxies win in number, but both curves on the right peak near the knee.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/schechter-function-and-flux-limit.svg)

## Counting galaxies and adding their light

The number density of galaxies brighter than $L_\text{min}$ follows by integrating with $x = L/L^*$:

$$
n(>L_\text{min}) = \phi^*\int_{x_\text{min}}^\infty x^{\alpha}e^{-x}\,\dd x = \phi^*\,\Gamma(\alpha+1,\,x_\text{min}),
$$

where the last symbol is the upper incomplete gamma function. Near $x=0$ the integrand is $x^\alpha$, so for $\alpha\le-1$ the integral grows without limit as $x_\text{min}\to0$. The formula then predicts infinitely many galaxies. Real galaxies need at least some stars, so the power law must stop somewhere. The divergence is a warning that "the number of galaxies" depends on the limit chosen.

The light behaves better. Weighting each galaxy by $L$ adds one power of $x$, and the **luminosity density** is

$$
j = \int_0^\infty L\,\phi(L)\,\dd L = \phi^*L^*\int_0^\infty x^{\alpha+1}e^{-x}\,\dd x = \phi^*L^*\,\Gamma(\alpha+2),
$$

finite for every $\alpha>-2$. The same integrand per logarithmic interval, $x^{\alpha+2}e^{-x}$, has its maximum where $(\alpha+2)/x = 1$, at $L = (\alpha+2)L^*$.

## Worked example: the DESI reference values

The Dark Energy Spectroscopic Instrument (DESI) has measured the function with its survey of bright galaxies. In the red $r$ band, the southern part of the survey gives $\alpha=-1.28$, $\log_{10}\phi^* = -2.06$ in units of $h^3\unit{Mpc^{-3}}$ and $M^* - 5\log_{10}h = -20.97$, where $h$ is the Hubble constant in units of $100\unit{km\,s^{-1}\,Mpc^{-1}}$. With $h = 0.7$,

$$
\phi^* = 10^{-2.06}\times0.7^3 = 2.99\times10^{-3}\unit{Mpc^{-3}},\qquad M^* = -20.97+5\log_{10}0.7 = -21.74 .
$$

The integrals can be done numerically on a logarithmic grid.

```python
import numpy as np
alpha, phi = -1.28, 10**-2.06 * 0.7**3          # phi* in Mpc^-3
x = np.logspace(-9, 2, 200001)                  # L / L*
total = np.trapezoid(x**(alpha + 2) * np.exp(-x), np.log(x))
for xmin in (1, 0.1, 0.01, 0.001):
    y = x[x >= xmin]
    n = phi * np.trapezoid(y**(alpha + 1) * np.exp(-y), np.log(y))
    light = np.trapezoid(y**(alpha + 2) * np.exp(-y), np.log(y)) / total
    print(f"L > {xmin} L*: {n:.5f} per Mpc^3, {light:.0%} of the light")
```

```output
L > 1 L*: 0.00058 per Mpc^3, 25% of the light
L > 0.1 L*: 0.00758 per Mpc^3, 80% of the light
L > 0.01 L*: 0.02536 per Mpc^3, 96% of the light
L > 0.001 L*: 0.06032 per Mpc^3, 99% of the light
```

A sphere of radius $10\unit{Mpc}$ has a volume of $4190\unit{Mpc^3}$. On average it should contain $2.4$ galaxies above $L^*$ and $32$ above $0.1\,L^*$, but $250$ above $0.001\,L^*$. The luminosity density is $\Gamma(0.72)\,\phi^*L^* = 1.27\,\phi^*L^*$, equivalent to a single $L^*$ galaxy in every $260\unit{Mpc^3}$, a cube with sides of $6.4\unit{Mpc}$.

Check by hand at the knee: $x=1$ gives $\Phi(M^*) = 0.921\times2.99\times10^{-3}\times e^{-1} = 1.0\times10^{-3}\unit{Mpc^{-3}}$ per magnitude. Two magnitudes brighter, $x = 6.31$ and the density is $3.0\times10^{-6}$, over 300 times smaller. Two magnitudes fainter it is only $3.9$ times larger.

## From a catalogue to the function

A survey does not deliver a fixed volume. It includes every galaxy above some *apparent* brightness, so luminous galaxies are caught at great distances and dwarfs only nearby. This is **Malmquist bias**, and it is strong. DESI's bright sample reaches $r = 19.5$. Neglecting corrections for redshift, a galaxy of magnitude $M^*$ is visible out to a distance modulus of $19.5+21.74 = 41.24$, about $1800\unit{Mpc}$, while one with $M=-14$ is lost beyond $33.5$, or $50\unit{Mpc}$. The two volumes differ by a factor of more than $40\,000$.

In static, uniformly filled space the limiting distance grows as $L^{1/2}$ and the volume as $L^{3/2}$. The catalogue then contains galaxies in proportion to $x^{\alpha+3/2}e^{-x}$. Per logarithmic interval this peaks at $x=\alpha+5/2 = 1.22$: the *catalogued* galaxies crowd around $L^*$, half of them brighter than $0.9\,L^*$, although in a fixed volume dwarfs are far more numerous. Panel (b) shows the result.

The simplest correction, the **$1/V_\text{max}$ estimator**, gives each galaxy a weight. If galaxy $i$ could have been detected anywhere inside a volume $V_{\text{max},i}$, then

$$
\Phi(M)\,\Delta M = \sum_i\frac{1}{V_{\text{max},i}},
$$

the sum running over galaxies in the magnitude bin. One galaxy found in the volume accessible to it is evidence for a density of about $1/V_\text{max}$. The method assumes that galaxies are spread evenly on average. They are not, and since dwarfs are seen only close by, a local excess of galaxies imitates a steep faint end.

Maximum-likelihood methods avoid this. They ask how probable it is that a galaxy *known* to be at redshift $z_i$ has the luminosity $L_i$:

$$
p_i = \frac{\phi(L_i)}{\int_{L_\text{min}(z_i)}^\infty\phi(L)\,\dd L} .
$$

If the shape of $\phi$ is the same everywhere, the local density multiplies numerator and denominator alike and cancels. The price is that $\phi^*$ cancels too and must be found separately.

## Type and environment

The total is a sum over different populations. When DESI galaxies are divided by colour, red ones, mostly early types, dominate beyond the knee, and their density falls gently over several magnitudes on the faint side before turning up again among the faintest dwarfs. Blue ones, mostly forming stars, have a fainter knee and a steep faint end, and they supply most of the dwarfs. This is the [red sequence and blue cloud](../galaxy-types/red-sequence-and-blue-cloud.md) seen through its numbers.

Since dense regions are richer in luminous red galaxies and sparse ones in star-forming galaxies, the total function changes with environment even if each type kept its own. The types also change. Among satellites in groups and clusters, blue galaxies follow one Schechter function with $\alpha$ between about $-1.25$ and $-1.2$. Red satellites show an upturn below a stellar mass of roughly $10^9$ solar masses, with a faint slope between $-1.8$ and $-1.7$. Whether these red dwarfs stopped forming stars after falling into the cluster or much earlier is debated. The study that measured these slopes favours the early origin, because the slope has hardly changed since $z\approx1$.

The shape carries physics. If every dark matter halo converted its gas into stars with equal efficiency, there would be far more galaxies at both ends than are observed. Models attribute the shortage of faint galaxies mainly to supernovae, which drive gas out of shallow potential wells, and the shortage of very bright ones to heating by active nuclei.

## Limits and common mistakes

- **Treating the Schechter function as a law.** It is a convenient fit. With DESI's tiny statistical errors it fails clearly: the bright end falls less steeply than an exponential, and the faint side dips and then turns up. The authors suspect that much of the upturn of the total at the faintest magnitudes is due to local overdensity and to large galaxies broken into pieces by the software.
- **Comparing parameters one at a time.** $M^*$, $\alpha$ and $\phi^*$ are correlated in a fit. Compare curves, in the same band and with the same $h$.
- **Confusing $\alpha$ with the slope against magnitude**, which involves $\alpha+1$.
- **Forgetting diffuse galaxies.** A survey can miss objects of low surface brightness even when their total light is above the limit.

## Connections

The distances come from [galaxy redshift surveys](galaxy-redshift-surveys.md). The faint end is the realm of [dwarf galaxies](../galaxy-types/dwarf-galaxies.md). *Galaxy evolution and quenching* explains the change of the function with time, and the *cosmic star formation history* integrates the ultraviolet version of $j$ at each redshift.
