---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/m-sigma-relation
title: The black hole mass and bulge relations
summary: The tight correlations between black hole mass and bulge velocity dispersion or mass, and what they imply for coevolution.
prerequisites: [extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/black-hole-mass-measurement]
tags: [extragalactic-astronomy, supermassive-black-holes, scaling-relations, galaxy-evolution, agn-feedback]
aliases: [relazione M-sigma, relazione massa del buco nero e bulge]
references:
  - title: "Combining Direct Black Hole Mass Measurements and Spatially Resolved Stellar Kinematics to Calibrate the MBH-sigma Relation of Active Galaxies"
    author: Winkel et al.
    url: https://arxiv.org/abs/2411.02488
    license: CC-BY-4.0
    note: Source of the fits (table 5), the 44 active galaxies in the figure (tables 1 and 4), the predicted slopes 4 and 5, the merger argument, AGN lifetimes and selection effects.
  - title: "M–sigma relation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/M%E2%80%93sigma_relation
    license: CC-BY-SA-4.0
    note: Checked the history (1999 conference, 2000 papers), the normalisations of the two feedback models and the use of the relation to estimate masses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Weigh the black hole at the centre of a galaxy, then measure how fast the stars of the galaxy's bulge move. The two numbers need not have anything to do with each other. The hole rules only the innermost parsecs, and nearly all the stars of the bulge are far too distant to feel it individually. Yet the two quantities rise together, so closely that one can be predicted from the other to within a factor of about two. This is the **$M$–$\sigma$ relation**. It suggests that a black hole and the bulge around it have a common history, and much of the study of galaxy evolution in the last decades has been an attempt to say what that history is.

## The relations

The **velocity dispersion** $\sigma$ is the spread of the stars' velocities along the line of sight, obtained from the Doppler broadening of absorption lines in the light of the bulge. By *bulge* we mean here the whole of an elliptical galaxy, or the central rounded part of a disk galaxy. The relation was presented at a conference in 1999 and published by two groups in 2000. In logarithmic form

$$
\log_{10}\frac{M}{M_\odot} = \alpha+\beta\log_{10}\frac{\sigma}{200\unit{km/s}} .
$$

There is a companion relation with the mass $M_\text b$ of the bulge, in which $M_\text b/10^{11}\,M_\odot$ replaces $\sigma/200\unit{km/s}$. Fits to a standard sample of quiescent galaxies, those whose nucleus is not active, give the following values.

| Quantity | $\alpha$ | $\beta$ | scatter (dex) |
|---|---|---|---|
| velocity dispersion | $8.53\pm0.05$ | $4.53\pm0.32$ | $0.34$ |
| bulge dynamical mass | $8.78\pm0.07$ | $1.06\pm0.10$ | $0.45$ |

One *dex* is a factor of ten, so $0.34$ dex means a factor of $2.2$ either way. This is the **intrinsic scatter**, what remains after allowing for measurement errors. The exponents say that doubling $\sigma$ multiplies the hole's mass by $2^{4.53} = 23$, while the ratio of hole to bulge stays nearly fixed at $10^{8.78}/10^{11}$, about $0.6$ percent.

![Black hole mass against bulge velocity dispersion. The solid line with its band is the fit to quiescent galaxies and its intrinsic scatter. The dashed line is not a fit: it is the momentum-driven prediction derived on this page, with a gas fraction of 0.16. Dots are 44 active galaxies with masses obtained from their broad emission lines, which cover a narrower range and scatter more widely.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/m-sigma-relation.svg)

## Why it is surprising

Compare two scales. A hole of mass $M$ dominates the motion of stars within about $GM/\sigma^2$. For $\sigma = 200\unit{km/s}$ and $M = 3.4\times10^8\,M_\odot$, the value on the relation, this is $36\unit{pc}$, whereas a bulge of this kind is thousands of parsecs across. Gravity from the hole cannot set $\sigma$.

Energy tells another story. While growing, the hole released about $\eta Mc^2$, with an efficiency $\eta\approx0.1$. The energy that binds the bulge is of order $M_\text b\sigma^2$. Their ratio is

$$
\frac{\eta Mc^2}{M_\text b\sigma^2} \approx 0.1\times0.006\times\left(\frac{3.0\times10^5}{200}\right)^2 \approx 1300 .
$$

The hole is a dwarf by weight and a giant by energy. If even a thousandth of its output had reached the surrounding gas, the galaxy could not have ignored it.

## A hole that shuts off its own supply

Suppose the young bulge is a ball of gas and dark matter with density $\rho = \sigma^2/2\pi Gr^2$, the *isothermal sphere*, in which $\sigma$ is the same everywhere. The mass inside radius $r$ is $M(r) = 2\sigma^2r/G$, and a fraction $f_\text g$ of it is gas. A wind from the hole sweeps the gas inside $r$ into a shell. The weight of the shell is

$$
\frac{G\,M(r)\,f_\text gM(r)}{r^2} = \frac{4f_\text g\sigma^4}{G},
$$

the same at every radius. What pushes against it? Light of luminosity $L$ carries momentum at the rate $L/c$. The hole can shine at most at about the Eddington luminosity $L = 4\pi GMc/\kappa$, where $\kappa = 0.034\unit{m^2/kg}$ is the opacity for scattering by electrons in ionized gas of cosmic composition (it would be $0.040$ in pure hydrogen). If the wind takes up this momentum and radiates its heat away, the thrust is $4\pi GM/\kappa$. As the hole grows its thrust rises, until it equals the weight and the gas is driven out:

$$
M = \frac{f_\text g\kappa}{\pi G^2}\,\sigma^4 .
$$

With $f_\text g = 0.16$, roughly the cosmic share of ordinary matter, and $\sigma = 200\unit{km/s}$, this is $3.1\times10^8\,M_\odot$. Nothing was adjusted to fit the data, and the observed value is $3.4\times10^8$. **Dimensions:** $\mathrm{(m^2/kg)(m/s)^4/(m^3\,kg^{-1}\,s^{-2})^2 = kg}$.

If instead the wind keeps its heat, it pushes as an expanding hot bubble. A fraction $\epsilon$ of the luminosity then does work on the shell at the rate weight times speed, about $4f_\text g\sigma^5/G$, which gives

$$
M\approx\frac{f_\text g\kappa}{\pi G^2}\,\frac{\sigma^5}{\epsilon c}.
$$

The slope is now 5, but for $\epsilon = 0.05$ the mass at $200\unit{km/s}$ is only $4\times10^6\,M_\odot$, some eighty times too small. With $\epsilon = 1$ the shortfall exceeds a thousand, the factor often quoted. Such a wind would halt the hole far too early. The measured slope lies between 4 and 5, so slope alone does not decide between the two; the normalisation favours the first.

## Or only an average?

A tight relation can also arise without any physical contact between hole and galaxy. Large galaxies are assembled by mergers, and when galaxies merge their holes eventually merge too. Adding many random numbers evens out their differences. The program below starts from bulges and holes drawn independently, with no relation at all, and merges them in random pairs.

```python
import numpy as np
rng = np.random.default_rng(1)
n = 2**16
bulge = 10**rng.normal(9, 0.5, n)      # solar masses
hole = 10**rng.normal(6.8, 0.5, n)     # drawn independently
for generation in range(7):
    x, y = np.log10(bulge), np.log10(hole)
    if generation % 2 == 0:
        print(f"{2**generation:3d} progenitors: scatter of hole/bulge {np.std(y - x):.2f} dex")
    order = rng.permutation(bulge.size).reshape(2, -1)
    bulge, hole = bulge[order].sum(0), hole[order].sum(0)
```

```output
  1 progenitors: scatter of hole/bulge 0.70 dex
  4 progenitors: scatter of hole/bulge 0.41 dex
 16 progenitors: scatter of hole/bulge 0.23 dex
 64 progenitors: scatter of hole/bulge 0.13 dex
```

The ratio settles, with a scatter that roughly halves each time the number of progenitors grows fourfold. Galaxies built from different numbers of pieces then line up along $M\propto M_\text b$. But averaging does not explain why the common ratio has the value it has, and real galaxies also form stars and feed their holes between mergers. Feedback and averaging may both be at work, and their shares are still debated.

## Worked example: predicting a mass

**An elliptical with $\sigma = 250\unit{km/s}$ and $M_\text b = 3\times10^{11}\,M_\odot$** (invented values). From the dispersion, $\log M = 8.53+4.53\log1.25 = 8.97$, so $M = 9.3\times10^8\,M_\odot$, with a likely range from $4\times10^8$ to $2\times10^9$. From the bulge mass, $\log M = 8.78+1.06\log3 = 9.29$, so $M = 1.9\times10^9\,M_\odot$. The estimates differ by a factor of two, which is within the scatter. At a distance of $20\unit{Mpc}$ the hole's sphere of influence, $64\unit{pc}$, would span $0.7$ seconds of arc.

**A real check, NGC 3227.** This active spiral has $\sigma = 133\unit{km/s}$, for which the relation predicts $\log M = 7.73$. Modelling of its broad emission lines gives $7.04\pm0.11$, about five times less. A single galaxy can miss by two standard deviations. The relation is a statement about populations.

## Reading the relation with care

**Selection.** The 44 active galaxies in the figure, fitted directly, give a slope of only $2.5\pm0.7$. That does not show that active galaxies obey another law. Their holes were chosen by a method that favours a limited range of mass, and cutting a scattered relation in $M$ flattens the fitted line. After matching the mass ranges, the study that measured them finds no difference from quiescent galaxies. In quiescent galaxies too, the hole must be heavy enough for its sphere of influence to be resolved, which may bias the relation upwards.

**Which part of the galaxy?** The hole follows the bulge better than the galaxy as a whole. Disks, and the flattened *pseudobulges* that grow slowly out of them, follow the relation poorly or with larger scatter.

**Time.** An active phase is thought to last $10^4$ to $10^6$ years, while $\sigma$ changes over more than $10^7$. A present-day correlation is the sum of many episodes and does not say which grew first.

## Common mistakes

- **"The black hole's gravity sets the speed of the bulge stars."** It is negligible beyond tens of parsecs.
- **"The correlation proves feedback."** It is what feedback would produce, but not only feedback.
- **Counting circular evidence.** Many quoted masses of active galaxies use a scale factor for reverberation mapping that was itself calibrated on this relation. Such masses cannot test it. About ten of the 44 in the figure are of this kind; the others were modelled individually.
- **Ignoring the error of $\sigma$.** An error of 10 percent becomes one of about 50 percent in $M$.

## Connections

The direct masses behind the relation come from [measuring supermassive black hole masses](black-hole-mass-measurement.md), and the source of the energy is [accretion](../../astrophysics/compact-objects/accretion.md). *AGN feedback* follows the wind and the jets into the gas, *galaxy mergers* the assembly of bulges, and the *Faber-Jackson relation* links $\sigma$ to the luminosity of the same galaxies.
