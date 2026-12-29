---
id: extragalactic-astronomy/distances-and-scaling-relations/supernovae-as-standard-candles
title: Type Ia supernovae as standardisable candles
summary: How light-curve shape and colour corrections turn Type Ia supernovae into precise distance indicators out to high redshift.
prerequisites: [extragalactic-astronomy/distances-and-scaling-relations/extragalactic-distance-ladder, stellar-astronomy/evolved-stars/type-ia-supernovae]
tags: [extragalactic-astronomy, supernovae, standard-candles, light-curves, cosmology]
aliases: [supernovae Ia come candele standard, candele standardizzabili, relazione di Phillips]
references:
  - title: "The Pantheon+ Analysis: Cosmological Constraints"
    author: Brout et al.
    url: https://arxiv.org/abs/2202.04077
    license: CC-BY-4.0
    note: "Formula, alpha 0.148, beta 3.09, scatter 0.15 mag above z = 0.01, mass step, lensing term, 1550 supernovae, matter density 0.334, R_V = 3.1, systematic errors."
  - title: "The Hubble Constant (Living Reviews in Relativity 18, 2)"
    author: N. Jackson
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5253801/
    license: CC-BY-4.0
    note: "Correlation between peak brightness and fading in the 15 days after the peak; dependence on environment and host extinction."
  - title: "Status Report on the Chicago-Carnegie Hubble Program (CCHP)"
    author: Freedman et al.
    url: https://arxiv.org/abs/2408.06153
    license: CC-BY-4.0
    note: "Published values of the standardised blue absolute magnitude, about -19.25 to -19.40."
  - title: "Astronomy 2e, The Extragalactic Distance Scale"
    author: "Fraknoi, Morrison, Wolff et al. (OpenStax)"
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59960/index.cnxml
    license: CC-BY-4.0
    note: "Peak luminosity of about 4.5 billion Suns."
  - title: "Type Ia supernova progenitors: a contemporary view of a long-standing puzzle"
    author: A. J. Ruiter, I. R. Seitenzahl
    url: https://arxiv.org/abs/2412.01766
    license: CC-BY-4.0
    note: "Nickel-56 as power source, diffusion of light and width of the light curve, share of peculiar objects (15 to 35 percent), 1991T-like and 1991bg-like classes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A standard candle is a source whose luminosity is known in advance. Type Ia supernovae are often called that, but taken as they come they are rather poor ones: their peak brightness in blue light varies by several tenths of a magnitude from one to the next. What makes them valuable is that the variations are not random. A supernova that fades slowly was brighter, and one that looks red was fainter. Both properties can be read off the light curve without knowing the distance. Correct for them, and the remaining scatter is about $0.15$ magnitudes. The candle is not standard, but it is **standardisable**.

What explodes, and why the luminosities are similar, is the subject of [Type Ia supernovae](../../stellar-astronomy/evolved-stars/type-ia-supernovae.md). This page is about the measurement.

## Two trends in the light curve

**Shape.** The classical measure is $\Delta m_{15}$, the number of magnitudes by which the blue brightness falls in the 15 days after the peak. Supernovae with small $\Delta m_{15}$, that is with broad light curves, are intrinsically brighter. This is the **Phillips relation**.

The usual explanation starts from the energy source, the decay of radioactive nickel-56 made in the explosion. More nickel gives more light. It also keeps the debris hotter and more opaque, so photons take longer to diffuse out and the light curve is wider. The mass of the debris matters as well, since a larger mass also slows the escape of light, and the details are still debated. In practice the slope is measured, not calculated.

The relation describes normal Type Ia supernovae. Some 15 to 35 percent are peculiar, for instance the very faint, fast class named after SN 1991bg, and many of these fall off the relation and are left out of the usual distance samples.

**Colour.** Redder supernovae are fainter. Part of this is dust in the host galaxy, which removes more blue light than red. Part is a property of the explosions themselves.

Modern fits compress the light curves in several filters into three numbers: the apparent blue peak magnitude $m_B$, a **stretch** $x_1$ (zero for an average width, positive for a broad curve, with a typical spread of about 1) and a **colour** $c$ (near zero for an average supernova, positive for a red one, in magnitudes).

![(a) Schematic light curves of the same shape stretched in time by 0.8, 1 and 1.2. The wider the curve, the brighter the peak and the smaller the drop after 15 days, 1.5, 1.1 and 0.8 magnitudes here. (b) Simulated supernovae: peak magnitude minus the value expected at their redshift. As observed (open circles) they follow a trend with colour; after correction for stretch and colour (dots) the trend is gone and the scatter is three times smaller.](../../../figures/extragalactic-astronomy/distances-and-scaling-relations/supernova-standardisation.svg)

## The standardised distance modulus

If both trends are linear, the absolute magnitude of a supernova is $M-\alpha x_1+\beta c$, where $M$ belongs to an average one. The distance modulus $\mu$ is apparent minus absolute magnitude, so

$$
\mu = m_B+\alpha x_1-\beta c-M .
$$

The signs can be checked against the trends. A broad light curve ($x_1>0$) means a more luminous object, so for a given $m_B$ it must be farther: $\mu$ goes up. A red one ($c>0$) is dimmed, so it must be nearer than it seems: $\mu$ goes down.

The Pantheon+ compilation of 1550 supernovae finds $\alpha = 0.148\pm0.004$ and $\beta = 3.09\pm0.04$. For comparison, typical dust in our Galaxy dims visual light by $A_V = 3.1\,E(B-V)$, where $E(B-V) = A_B-A_V$ is the reddening. Blue light then loses $A_B = A_V+E(B-V) = 4.1\,E(B-V)$. If colour were due only to such dust, $\beta$ would be $4.1$. The smaller value indicates that other causes, or dust of another kind, contribute.

No absolute distance is needed to find $\alpha$ and $\beta$. Supernovae far enough away to follow the smooth expansion have relative distances given by their redshifts, and one looks for the coefficients that make the corrected magnitudes line up best. The code does this with invented supernovae in which the true values and an unexplained scatter of $0.12$ magnitudes have been put in.

```python
import numpy as np
rng = np.random.default_rng(1)
n = 400
x1 = rng.normal(0, 1, n)              # stretch
c = rng.normal(0, 0.1, n)             # colour
noise = rng.normal(0, 0.12, n)        # what no correction explains
resid = -0.148 * x1 + 3.09 * c + noise   # magnitude minus that expected at its redshift
A = np.column_stack([-x1, c, np.ones(n)])
alpha, beta, offset = np.linalg.lstsq(A, resid, rcond=None)[0]
corrected = resid + alpha * x1 - beta * c - offset
print(f"alpha = {alpha:.3f}, beta = {beta:.2f}")
print(f"scatter before {resid.std():.2f} mag, after {corrected.std():.2f} mag")
```

```output
alpha = 0.150, beta = 3.04
scatter before 0.36 mag, after 0.12 mag
```

The fit recovers the coefficients. The corrected scatter equals the noise that was put in: correction removes the predictable part and nothing else.

## Worked example

Two invented supernovae both peak at $m_B = 16.30$. Take $M = -19.25$, one of the published calibrations. Supernova P has a slightly broad curve, $x_1 = 0.5$, and is red, $c = 0.15$. Supernova Q fades fast, $x_1 = -0.8$, and is blue, $c = -0.05$.

$$
\begin{aligned}
\mu_\text P &= 16.30+0.148(0.5)-3.09(0.15)+19.25 = 35.16,\\
\mu_\text Q &= 16.30+0.148(-0.8)-3.09(-0.05)+19.25 = 35.59 .
\end{aligned}
$$

With $d = 10^{1+\mu/5}\unit{pc}$ the distances are $108$ and $131\unit{Mpc}$. The two look equally bright, and without corrections both would be put at $129\unit{Mpc}$. The scatter of $0.15$ magnitudes that remains leaves each distance uncertain by $0.461\times0.15 = 7$ percent.

**Check of the scale.** The Sun has absolute visual magnitude $4.83$. Near the peak an average Type Ia supernova is about equally bright in blue and visual magnitudes, so we may use $-19.25$ for both. It is then $10^{0.4(4.83+19.25)} = 4.3\times10^9$ times more luminous than the Sun, in agreement with the textbook figure of about 4.5 billion Suns.

## At high redshift

At redshift $z$ two effects of expansion must be removed before the formula is applied.

**The clock runs slow.** All intervals arrive stretched by $1+z$. At $z = 0.5$, 15 days in the supernova's frame take $22.5$ days here. Forgetting this would make every distant supernova look slow and therefore too luminous.

**The filter sees another colour.** Light received at wavelength $\lambda$ left at $\lambda/(1+z)$. The rest-frame blue band near $440\unit{nm}$ arrives at $660\unit{nm}$, in the red. Distant supernovae are therefore observed in redder filters, and a model of the spectrum translates the magnitudes to the common rest-frame band, the *K correction*.

Then $\mu$ is compared with $5\log_{10}(d_L/10\unit{pc})$, where $d_L$ is the luminosity distance of [cosmological distances](../../cosmology/homogeneous-universe/cosmological-distances.md). Every $d_L$ has the form $(c/H_0)\,\mathcal D(z)$, with $c$ here the speed of light and $\mathcal D$ a pure number that depends on the densities in the universe. So

$$
m = 5\log_{10}\mathcal D(z)+\left[M+5\log_{10}\frac{c/H_0}{10\unit{pc}}\right].
$$

The bracket is the same for all supernovae. Magnitudes alone fix the *shape* of $\mathcal D(z)$, and with it the matter density ($0.334\pm0.018$ from Pantheon+, for a flat universe with a cosmological constant). They cannot separate $M$ from $H_0$. This is why [accelerating expansion](../../cosmology/dark-matter-and-dark-energy/accelerating-expansion.md) could be discovered without a calibrated luminosity, and why the expansion rate needs the [distance ladder](extragalactic-distance-ladder.md).

## What limits the precision

Random scatter averages out: for 1550 objects it would leave $0.15/\sqrt{1550} = 0.004$ magnitudes. Other errors no longer average out in this way, and they become comparable with the statistical ones. In Pantheon+ the statistical part of the error on the cosmological parameters is still the larger.

- **Selection.** A survey that sees only objects brighter than some limit favours the luminous ones. Suppose supernovae fill space uniformly and their absolute magnitudes have a Gaussian spread $\sigma$ around $M_0$. The volume in which one of magnitude $M$ is visible grows as $10^{-0.6M} = e^{-sM}$, with $s = 0.6\ln10 = 1.38$. The detected ones follow $e^{-(M-M_0)^2/2\sigma^2-sM}$, and completing the square gives a Gaussian centred on $M_0-s\sigma^2$. With the corrected $\sigma = 0.15$ the bias is $0.03$ magnitudes, with the raw $0.36$ of the simulation it would be $0.18$. Real surveys estimate it by simulation.
- **Environment.** After correction, supernovae in galaxies of more than about $10^{10}$ solar masses still come out brighter by some $0.05$ magnitudes in many analyses. Recent work attributes much of this *mass step* to different dust.
- **Motions and lensing.** Nearby, a random velocity of $250\unit{km/s}$ shifts the expected magnitude by $0.18$ at $z = 0.01$, but by $0.02$ at $z = 0.1$. Far away, gravitational lensing by matter along the way adds a scatter of about $0.055\,z$ magnitudes.
- **Calibration and evolution.** Comparing near and far means comparing different filters and telescopes. It also assumes that supernovae with the same stretch and colour had the same luminosity billions of years ago. This can be tested, by comparing spectra and host galaxies, but not proved.

## Common misconceptions

- **"They all explode at the same mass, so they are identical."** Even if the masses were equal, the amount of nickel is not.
- **"The corrections assume a cosmology."** The fit of $\alpha$ and $\beta$ needs only a smooth relation between distance and redshift, and can be made in narrow redshift bins.
- **"Brighter means slower fading in the sky."** The relation concerns luminosity in the supernova's own frame, not apparent brightness.

## Connections

The [distance ladder](extragalactic-distance-ladder.md) supplies $M$, through galaxies that hosted both a supernova and measurable Cepheids. *Measuring the Hubble constant and the Hubble tension* combines $M$ with supernovae at $z$ between about $0.02$ and $0.15$, and shows how much an error of a tenth of a magnitude would matter.
