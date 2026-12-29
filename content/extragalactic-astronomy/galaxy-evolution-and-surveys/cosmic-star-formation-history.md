---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/cosmic-star-formation-history
title: The cosmic star formation history
summary: How the star formation rate density of the universe rose to a peak near redshift two and declined since, how it is measured from ultraviolet, infrared and radio light, and what it adds up to in stars.
prerequisites: [extragalactic-astronomy/galaxy-evolution-and-surveys/high-redshift-galaxies, extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-luminosity-function]
tags: [extragalactic-astronomy, galaxy-evolution, star-formation, cosmology]
aliases: [storia cosmica della formazione stellare, densità del tasso di formazione stellare, mezzogiorno cosmico]
references:
  - title: Cosmic Star-Formation History Measured at 1.4 GHz
    author: A. M. Matthews, J. J. Condon, W. D. Cotton, T. Mauch
    url: https://arxiv.org/abs/2104.11756
    license: CC-BY-4.0
    note: Checked the double power law for UV and infrared data, the radio decline law, conversion factors from infrared light to star formation, local radio density, and the obscured share at redshift 2.
  - title: High-redshift star formation in the Atacama large millimetre/submillimetre array era
    author: J. A. Hodge, E. da Cunha
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7813222/
    license: CC-BY-4.0
    note: Checked the peak epoch, the main sequence, the evolution of gas content and depletion time, and the rise of the molecular gas density by a factor of 3 to 7.
  - title: Evolution of the infrared luminosity function and its corresponding dust-obscured star formation rate density out to z ~ 6
    author: M. P. Koprowski et al.
    url: https://arxiv.org/abs/2509.12922
    license: CC-BY-4.0
    note: Checked that dusty star formation dominates at cosmic noon, falls below 25% by redshift 6, and the disagreement between studies beyond redshift 4.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

No telescope can follow one galaxy through its life. But light from distant galaxies left them long ago, so a survey that reaches far enough contains samples of the universe at many ages. Take all the galaxies in a large box at one redshift, add up the mass of stars they form each year, and divide by the volume of the box. Repeat for other redshifts. The result is a single curve, the **cosmic star formation history**. It tells when the universe made its stars without asking which galaxy made which.

The curve has a simple shape. Star formation grew for the first three billion years or so, reached a broad maximum around redshift two, a period nicknamed *cosmic noon*, and has been fading ever since. Today the universe forms stars at roughly a tenth of its peak rate.

## What is being measured

The quantity is the **star formation rate density** $\psi$, the mass of gas turned into stars per unit time and per unit *comoving* volume. The usual unit is $M_\odot\unit{yr^{-1}\,Mpc^{-3}}$. A comoving box expands with the universe and keeps on average the same matter inside it, so $\psi$ changes only if the matter forms stars faster or slower, not because space stretches.

At each redshift the work starts from a [luminosity function](galaxy-luminosity-function.md) $\phi(L)$ in a waveband where light traces young stars. Its integral gives a luminosity density, $j = \int L\,\phi(L)\,\dd L = \phi^*L^*\,\Gamma(\alpha+2)$ for a Schechter function, and a conversion factor $K$ turns light into star formation:

$$
\psi = K\,j .
$$

Why should such a factor exist? Consider a galaxy that forms stars at a constant rate $\dot M_*$. Stars massive enough to shine strongly in the ultraviolet live for a time that is short compared with the age of the galaxy. Soon as many die as are born, and the number alive settles at a value proportional to the birth rate. Their light is then proportional to $\dot M_*$ too. The factor $K$ comes from a [stellar population model](../galaxy-types/stellar-population-synthesis.md). It includes an extrapolation, because only massive stars are seen while most of the mass forms as small ones. That step needs the [initial mass function](../../stellar-astronomy/clusters-and-populations/initial-mass-function.md) (IMF), the distribution of masses at birth.

## Three windows and the problem of dust

**Ultraviolet.** Light near $150\unit{nm}$ comes directly from hot young stars, and for galaxies beyond $z\approx1.4$ it is shifted into the range visible from the ground. Dust absorbs much of it. At $z\approx2$ more than $80$ percent of star formation is hidden in this way, so ultraviolet results need a large correction.

**Infrared.** The absorbed energy is not lost. Dust re-emits it between about $8$ and $1000\unit{\mu m}$. If dust captures nearly all the starlight, the infrared luminosity measures the total output of the young stars. For one common IMF (Kroupa's) the calibration is

$$
\frac{\dot M_*}{M_\odot\unit{yr^{-1}}} = 3.88\times10^{-37}\,\frac{L_\text{IR}}{\mathrm{W}} .
$$

A Salpeter IMF, which contains more small and dim stars, multiplies the result by $1.52$. The infrared fails where dust is scarce. Adding the ultraviolet light that escapes to the infrared light that is re-emitted covers both cases.

**Radio.** Supernovae of short-lived massive stars accelerate electrons, which emit synchrotron radiation. Radio waves cross dust freely. The physics linking their strength to star formation is complicated, but an empirical and very tight correlation between infrared and radio luminosity supplies the calibration.

The share of hidden star formation changes with time. Dusty galaxies dominate at cosmic noon. According to a study of submillimetre sources, ultraviolet light that escapes accounts for most star formation beyond $z\approx4$, and the obscured part is under a quarter by $z\approx6$, when less dust had formed. Other studies find more, and at these redshifts published values of the dusty part differ by over a factor of ten.

## The shape of the curve

A widely used fit to ultraviolet and infrared data, for a Salpeter IMF, is a double power law:

$$
\psi(z) = 0.015\,\frac{(1+z)^{2.7}}{1+\left[(1+z)/2.9\right]^{5.6}}\ M_\odot\unit{yr^{-1}\,Mpc^{-3}} .
$$

For small $z$ the second term of the denominator is negligible and $\psi$ grows as $(1+z)^{2.7}$ when we look back in time. For $1+z\gg2.9$ it dominates, and $\psi\propto(1+z)^{2.7-5.6} = (1+z)^{-2.9}$. The peak lies where the logarithmic derivative vanishes. With $u = [(1+z)/2.9]^{5.6}$,

$$
\frac{\dd\ln\psi}{\dd\ln(1+z)} = 2.7-5.6\,\frac{u}{1+u} = 0
\quad\Rightarrow\quad u = \frac{2.7}{2.9} = 0.931,
$$

so $1+z = 2.9\times0.931^{1/5.6} = 2.86$. The maximum is at $z = 1.86$, where $\psi = 0.133$, nearly nine times the present value.

To convert redshift into time we use the result for a flat universe of matter and a cosmological constant, derived as in the [Friedmann equations](../../cosmology/homogeneous-universe/friedmann-equations.md) but stopping at $a = 1/(1+z)$:

$$
t(z) = \frac{2}{3H_0\sqrt{\Omega_\Lambda}}\operatorname{arsinh}\!\left[\sqrt{\frac{\Omega_\Lambda}{\Omega_m}}\,(1+z)^{-3/2}\right].
$$

With $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$ and $\Omega_m = 0.3$ the present age is $13.5$ billion years (Gyr) and the peak falls at $3.5\unit{Gyr}$.

| $z$ | age of the universe (Gyr) | $\psi$ ($M_\odot\unit{yr^{-1}\,Mpc^{-3}}$) |
|---|---|---|
| 0 | 13.5 | 0.015 |
| 0.5 | 8.4 | 0.044 |
| 1 | 5.7 | 0.087 |
| 2 | 3.2 | 0.132 |
| 4 | 1.5 | 0.052 |
| 6 | 0.9 | 0.020 |

![Two panels against the time since the Big Bang, with redshift on the upper axis. Left: the rate density from ultraviolet and infrared data (solid) rises quickly, peaks and then falls almost exponentially, and radio data (dashed, shown after 5 Gyr) give a steeper fall. Right: adding up the solid curve, half of all stars had formed by redshift 1.3, when the universe was about a third of its present age.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/cosmic-star-formation-history-curves.svg)

The left panel uses a logarithmic scale, and there the decline is almost a straight line. That is an exponential in time. The radio data after $5\unit{Gyr}$ are described by $\log_{10}\psi = -0.0529-0.1373\,t/\mathrm{Gyr}$, which falls by a factor $e$ every $1/(0.1373\ln10) = 3.2\unit{Gyr}$. The ultraviolet and infrared fit falls more slowly, by $e$ in about $4.4\unit{Gyr}$ on average since $z=1$. At $z=1$ the two differ by a factor of $1.7$, a fair picture of the systematic uncertainty.

## Worked example: today's rate from the radio sky

Nearby star-forming galaxies produce a density of $1.54\times10^{19}\unit{W\,Hz^{-1}\,Mpc^{-3}}$ at $1.4\unit{GHz}$. The infrared–radio correlation is expressed by a number $q$, defined so that the far-infrared luminosity is $3.75\times10^{12}\unit{Hz}\times10^{q}$ times the radio one. Averaged over the local population $q = 2.30$. The far-infrared density is

$$
3.75\times10^{12}\times1.54\times10^{19}\times10^{2.30} = 1.15\times10^{34}\unit{W\,Mpc^{-3}} .
$$

The far-infrared band used here holds only part of the dust emission, and allowing for that raises the calibration factor from $3.88$ to $7.39\times10^{-37}$. Then $\psi = 8.5\times10^{-3}$ for a Kroupa IMF, and $\times1.52 = 0.013\,M_\odot\unit{yr^{-1}\,Mpc^{-3}}$ for a Salpeter one. The published radio value is $0.0128$, and the ultraviolet and infrared value is $0.015$. A cube of side $10\unit{Mpc}$ thus makes some 13 solar masses of stars a year.

## Adding up the stars

Integrating the curve over time gives the mass of stars ever formed, and this is a strong check, because the stars should still be there.

```python
import numpy as np
H0 = 70 / 977.8                                 # per Gyr
t = lambda z: 2/(3*H0*0.7**0.5) * np.arcsinh((0.7/0.3)**0.5 * (1+z)**-1.5)
psi = lambda z: 0.015 * (1+z)**2.7 / (1 + ((1+z)/2.9)**5.6)
def formed(z1, z2):                             # solar masses per Mpc^3
    z = np.linspace(z1, z2, 100001)
    return -np.trapezoid(psi(z), t(z)) * 1e9
total = formed(0, 15)
print(f"formed in total: {total:.2e}")
for z in (0.7, 1.3, 2, 6):
    print(f"before z = {z}: {formed(z, 15)/total:.1%}")
```

```output
formed in total: 7.89e+08
before z = 0.7: 75.0%
before z = 1.3: 49.2%
before z = 2: 25.2%
before z = 6: 0.8%
```

The mean rate, $7.9\times10^8/13.5\times10^9 = 0.058$, lies between the present and peak values, as it must. Not all this mass remains in stars. Massive stars explode and lighter ones shed their envelopes, returning part of the gas. For a Salpeter IMF between $0.1$ and $100\,M_\odot$, suppose that every star above $1\,M_\odot$ has died, leaving $0.7\,M_\odot$ if it began below $8\,M_\odot$ and $1.4\,M_\odot$ otherwise. The returned fraction is then $R\approx0.30$, and about $5.5\times10^8\,M_\odot\unit{Mpc^{-3}}$ should survive as stars and remnants. Counting the stellar mass in galaxies tests this number independently.

## Why it rose and fell

Stars form from cold gas, so write $\psi = \rho_\text{gas}/t_\text{dep}$, where $\rho_\text{gas}$ is the comoving density of molecular gas and $t_\text{dep}$ the **depletion time**, the time in which present star formation would use it up. Millimetre surveys find that $\rho_\text{gas}$ peaked between $z\approx1$ and $3$ as well, at three to seven times its value today. Since $\psi$ was about nine times higher, most of the change is a change of fuel. The remaining factor, between $9/7 = 1.3$ and $9/3 = 3$, would be a shorter depletion time. How large it really is remains debated.

At a given epoch most star-forming galaxies follow a **main sequence**, a correlation between stellar mass and star formation rate whose level rises with redshift. The peak therefore reflects ordinary galaxies that all worked harder, fed by gas flowing in from their surroundings. Bursts caused by mergers were once thought responsible, but outliers far above the sequence are only about 2 percent of galaxies in samples selected by mass.

## Common mistakes and limits

- **Reading the curve as the life of a typical galaxy.** It is a sum. Massive ellipticals formed most of their stars early, while many dwarfs are still active.
- **Mixing initial mass functions.** Salpeter and Kroupa values of $\psi$ differ by about $1.5$ with no difference in the data.
- **Forgetting "comoving".** Per *proper* volume $\psi$ is multiplied by $(1+z)^3$, and the fit no longer has a peak at cosmic noon: it keeps rising with $z$.
- **Trusting the fit everywhere.** At high redshift it rests on few galaxies and on an assumed contribution from those too faint to see. The luminosity limit of the integral should always be quoted.

## Connections

Finding the galaxies on the rising side is the subject of [high-redshift galaxies](high-redshift-galaxies.md). Their ultraviolet light also matters for [cosmic reionization](observations-of-cosmic-reionization.md). The physics of a single stellar nursery is in [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md). *Galaxy evolution and quenching* takes the falling side apart, galaxy by galaxy, and *starburst galaxies* describes the outliers.
