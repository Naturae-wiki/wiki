---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/photometric-redshifts
title: Photometric redshifts
summary: Estimating galaxy redshifts from broadband colours with templates or machine learning, and their errors and outliers.
prerequisites: [extragalactic-astronomy/galaxy-types/stellar-population-synthesis, observational-astronomy/photometry-astrometry-and-spectroscopy/photometric-systems]
tags: [extragalactic-astronomy, redshift, photometry, galaxy-surveys, machine-learning]
aliases: [redshift fotometrici, redshift fotometrico, photo-z]
references:
  - title: The Spectral Energy Distributions of Galaxies
    author: K. G. Iyer, C. Pacifici, G. Calistro-Rivera, C. C. Lovell
    url: https://arxiv.org/abs/2502.17680
    license: CC-BY-4.0
    note: Checked the section on photometric redshifts, i.e. the cost of spectra, template fitting with chi-squared and priors, machine learning and its dependence on the training set.
  - title: "COSMOS2020: A panchromatic view of the Universe to z ~ 10 from two complementary catalogs"
    author: J. R. Weaver et al.
    url: https://arxiv.org/abs/2110.13923
    license: CC-BY-4.0
    note: Checked the definitions of the normalised scatter, bias and outlier fraction, the precision and outliers at bright and faint magnitudes, and the band set.
  - title: "A Review of Galaxy Quenching, Part I: Defining the Problem and Observational Results"
    author: A. F. L. Bluck
    url: https://arxiv.org/abs/2608.07221
    license: CC-BY-4.0
    note: Checked that confusing Balmer and Lyman breaks, or emission lines with breaks, gives catastrophic redshift errors, and the wavelength of the Balmer break.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spectrum gives a galaxy's redshift precisely, because its lines can be recognised and their shift measured. But spreading the light over thousands of wavelengths takes long exposures, and most galaxies in a deep image are too faint or too many. A **photometric redshift**, or *photo-z*, uses the image itself. Brightness through a handful of filters is a spectrum of extremely low resolution. Lines are lost in it, but large steps in the spectrum survive, and as the redshift grows they move from one filter to the next and change the colours in a predictable way.

The price is precision. A spectroscopic redshift is typically good to better than one part in a thousand of $1+z$, a photometric one to a few parts in a hundred, and sometimes it is completely wrong. Understanding those errors matters as much as making the estimate.

## The steps that carry the information

Light emitted at wavelength $\lambda_\text{em}$ arrives at $\lambda_\text{obs} = (1+z)\,\lambda_\text{em}$. A smooth, featureless power-law spectrum would keep the same colours at every redshift, so the information lies in features strong enough to change the average flux through a filter. Three are important.

- The **400 nm break**: in old stellar populations many metal lines crowd together below this wavelength and depress the flux.
- The **Balmer break** at $365\unit{nm}$: hydrogen in its second level absorbs shorter wavelengths. It is strongest in populations dominated by A-type stars.
- The **Lyman breaks**: hydrogen between us and a distant galaxy absorbs part of the light emitted below $121.6\unit{nm}$, and hydrogen in and around the galaxy nearly all of it below $91.2\unit{nm}$.

## From one colour to a redshift

An idealised case shows the principle. Let the spectrum be flat, with flux $1$ per unit wavelength above $400\unit{nm}$ and $f = 0.5$ below. Take flat-topped filters: $g$ from $400$ to $550\unit{nm}$ and $r$ from $550$ to $700\unit{nm}$. (Real filters have sloping, unequal edges.) The break is observed at $400(1+z)$ nm. As long as it lies inside $g$, that is for $0<z<0.375$, the part of the filter below the break is $400z$ wide out of $150\unit{nm}$, and the mean fluxes are in the ratio

$$
\frac{F_g}{F_r} = 1-(1-f)\,\frac{400\,z}{150} = 1-1.333\,z .
$$

The colour on a scale where a flat spectrum gives zero is $c = -2.5\log_{10}(F_g/F_r)$. Solving for the redshift,

$$
z = \frac{1-10^{-0.4c}}{1.333} .
$$

**Worked example.** Suppose $c = 0.55$ with an error $\sigma_c = 0.05$. Then $10^{-0.22} = 0.603$ and $z = 0.397/1.333 = 0.30$. Differentiating,

$$
\sigma_z = \frac{0.4\ln 10\;10^{-0.4c}}{1.333}\,\sigma_c = \frac{0.921\times0.603}{1.333}\times0.05 = 0.021 ,
$$

or $0.016$ when divided by $1+z$. An error of about five percent in the flux ratio becomes a redshift error of about two hundredths.

**Limits.** For $c = 0$ the formula gives $z = 0$, with the break at the edge of the filter. At $z = 0.375$ the colour reaches its maximum, $0.75$. Beyond that the break moves into $r$, the flux there falls too, and $c$ decreases again. The same $c = 0.55$ returns when $F_r = 0.5/0.603 = 0.83$, which means $0.5\,[400(1+z)-550]/150 = 0.17$, or $z = 0.50$. One colour therefore allows two redshifts. The next pair of bands separates them: $r-i$ is zero in the first case and $-2.5\log_{10}0.83 = 0.20$ in the second. The example also assumed that $f$ was known. A galaxy with a different break can have the same $c$ at another redshift, and again only further bands can tell.

## Fitting templates

In general one compares the observed fluxes $F_b$, with errors $\sigma_b$, to a library of template spectra. They can come from [stellar population synthesis](../galaxy-types/stellar-population-synthesis.md) or from observed galaxies. Each template $T$ is shifted to redshift $z$ and passed through the filters, giving model fluxes $M_b(z,T)$. With a free amplitude $a$,

$$
\chi^2(z,T,a) = \sum_b\frac{\left(F_b-a\,M_b\right)^2}{\sigma_b^2} .
$$

Setting $\partial\chi^2/\partial a = 0$ gives the best amplitude,

$$
a = \frac{\sum_b F_bM_b/\sigma_b^2}{\sum_b M_b^2/\sigma_b^2} ,
$$

and for Gaussian errors the likelihood is $\propto e^{-\chi^2/2}$. By [Bayes' theorem](../../probability-and-statistics/probability/bayes-theorem.md) it is multiplied by a prior $p(z,T\mid m)$, the redshifts and types expected for a galaxy of apparent magnitude $m$, and summed over templates. The result is a probability distribution $p(z)$, not just a number.

The code finds the lowest $\chi^2$ for each of two templates, without a prior: the old galaxy above, and a young one that is flat but loses half its light below $121.6\unit{nm}$ and all of it below $91.2\unit{nm}$. The "observed" galaxy is the old one at $z = 0.35$, with errors of $0.08$ in every band.

```python
import numpy as np
BANDS = {"u": (320, 400), "g": (400, 550), "r": (550, 700), "i": (700, 820)}
TEMPLATES = {
    "old": lambda x: np.where(x < 400, 0.5, 1.0),
    "young": lambda x: np.where(x < 91.2, 0.0, np.where(x < 121.6, 0.5, 1.0)),
}
def fluxes(kind, z, names):
    return np.array([TEMPLATES[kind](np.linspace(*BANDS[b], 600) / (1 + z)).mean() for b in names])

grid = np.arange(0, 5.001, 0.01)
for names in ("gri", "ugri"):
    data = fluxes("old", 0.35, names)
    for kind in TEMPLATES:
        chi2 = []
        for z in grid:
            m = fluxes(kind, z, names)
            a = data @ m / (m @ m)
            chi2.append((((data - a * m) / 0.08) ** 2).sum())
        k = int(np.argmin(chi2))
        print(f"{names:4} {kind:5} best z = {grid[k]:.2f}  chi2 = {chi2[k]:.1f}")
```
```output
gri  old   best z = 0.35  chi2 = 0.0
gri  young best z = 3.42  chi2 = 0.0
ugri old   best z = 0.35  chi2 = 0.0
ugri young best z = 2.75  chi2 = 13.4
```

With three bands both templates fit almost perfectly. A break observed near $540\unit{nm}$ may be the $400\unit{nm}$ break at $z = 540/400-1 = 0.35$ or the Lyman-alpha step at $z = 540/121.6-1 = 3.44$. (The code finds $3.42$, because the second Lyman break just enters $g$.) The $u$ band decides, because the young galaxy would be almost invisible in it. Even at its best redshift that template now has $\chi^2 = 13.4$, a likelihood lower by $e^{-6.7}\approx 0.001$.

![Left: two idealised spectra that look alike in the g, r and i bands (shaded), an old galaxy at redshift 0.35 and a young one at redshift 3.42; they differ strongly in the u band. The young one is drawn slightly lower so that both lines can be seen. Right: likelihood against redshift. With g, r and i alone (dashed) there are two practically equal peaks; adding u (solid) leaves only the one at low redshift.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/photometric-redshift-two-solutions.svg)

A prior can also help. In a standard cosmological model with $H_0 = 70\unit{km/s/Mpc}$ and matter density parameter $0.3$, the luminosity distances are about $1860$ and $29\,700\unit{Mpc}$. To look equally bright, the distant galaxy would have to be $(29\,700/1860)^2\approx 260$ times more luminous. For a bright image that is very unlikely; for a faint one it is not.

## Learning from examples

If many galaxies have both photometry and a spectroscopic redshift, the relation between colour and redshift can be learned from them without templates, by [nearest neighbours](../../machine-learning/classical-models/k-nearest-neighbours.md), [random forests](../../machine-learning/classical-models/decision-trees-and-random-forests.md) or [neural networks](../../machine-learning/neural-networks/multilayer-neural-networks.md). Such methods absorb calibration errors automatically and can use shapes and sizes as well as fluxes. Where examples are plentiful they can be more precise than templates.

Their weakness is **representativeness**. Spectra are obtained more easily for bright galaxies and for those with strong lines, so the training set differs from the faint sample to which the method is applied. A test on galaxies drawn from the training set will not reveal the problem. Templates can be extended to fainter and more distant galaxies, but they fail when the library lacks the right kind of galaxy or the fluxes are poorly calibrated.

## Measuring the errors

Quality is judged on galaxies with known spectroscopic redshifts, using $\Delta z = z_\text{phot}-z_\text{spec}$. Errors are divided by $1+z$ because a fixed fractional error in the wavelength of a break produces an error proportional to it. Three numbers are customary: the *bias*, which is the median of $\Delta z$, often also divided by $1+z_\text{spec}$; the scatter

$$
\sigma_\text{NMAD} = 1.48\,\operatorname{median}\left(\frac{|\Delta z-\operatorname{median}(\Delta z)|}{1+z_\text{spec}}\right),
$$

where the factor makes it equal to the standard deviation for a Gaussian; and the fraction of **catastrophic outliers**, commonly those with $|\Delta z|>0.15\,(1+z_\text{spec})$. The false solution above, with $\Delta z = 3.07$ against a limit of $0.20$, is one. The median hardly notices outliers, so both numbers must be quoted.

The COSMOS2020 catalogue shows what very good data achieve, with many broad, medium and narrow bands from the ultraviolet to the mid-infrared. For galaxies brighter than $i = 22.5$ scatter and outlier fraction are both below one percent. At $25<i<27$ the scatter is about $4$ percent and the outliers about $20$ percent. Surveys with only a few broad bands usually do worse at the same signal-to-noise ratio.

## What they are good for, and misconceptions

At $z = 0.3$ an error of $0.05\,(1+z) = 0.065$ corresponds to $c\,\sigma_z/H(z)\approx 240\unit{Mpc}$ of comoving distance along the line of sight in the same cosmological model. That erases the cosmic web, whose maps need [redshift surveys](galaxy-redshift-surveys.md). It matters little for studies that sort millions of galaxies into broad slices, such as [gravitational lensing](../../cosmology/large-scale-structure/gravitational-lensing.md), provided that the *mean* redshift of each slice is known accurately.

- **"A photo-z is a poor spectroscopic redshift with a larger error bar."** Its distribution can have several peaks, and the best value may lie far from the truth.
- **"Averaging many galaxies removes the error."** It reduces random scatter, not a bias shared by all.
- **"Red colour means high redshift."** Old stars and dust redden too. It is the pattern over several bands that counts.

## Connections

The page combines model spectra with [photometric systems](../../observational-astronomy/photometry-astrometry-and-spectroscopy/photometric-systems.md). Photometric redshifts feed [luminosity functions](galaxy-luminosity-function.md) of faint galaxies, and the Lyman step used on purpose, to select distant objects, is the basis of the search for *high-redshift galaxies*.
