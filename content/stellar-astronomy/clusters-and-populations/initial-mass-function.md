---
id: stellar-astronomy/clusters-and-populations/initial-mass-function
title: The initial mass function
summary: The distribution of stellar masses at birth, how it is measured from star counts in clusters and the field, the Salpeter, Kroupa and Chabrier forms, and the evidence for and against a universal shape.
prerequisites: [stellar-astronomy/clusters-and-populations/open-clusters, astrophysics/interstellar-medium-and-star-formation/star-formation]
tags: [stellar-astronomy, star-formation, stellar-populations, star-clusters]
aliases: [funzione di massa iniziale, IMF]
references:
  - title: "The IMF package: a toolkit implementing mass functions and statistical tools to analyze them"
    author: Richardson, Ginsburg, Koposov
    url: https://arxiv.org/abs/2607.26007
    license: CC-BY-4.0
    note: Checked Salpeter's slope 2.35, Kroupa's 1.3 and 2.3 with breaks at 0.08 and 0.5, Chabrier's system log-normal (0.22, 0.575) joined at 1, bottom- or top-heavy forms, turbulence and Jeans mass.
  - title: "Evolution of Massive Stars: An Explosive Finish"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59933/index.cnxml
    license: CC-BY-4.0
    note: Checked that stars born with more than about 8 to 10 solar masses end in core collapse, while lighter ones become white dwarfs.
  - title: "Globular cluster"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Globular_cluster
    license: CC-BY-SA-4.0
    note: Checked mass segregation, with heavy objects sinking to the centre, and the tidal loss of stars from globular clusters.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

When a molecular cloud turns into stars, it does not make them all alike. It makes a few massive stars, more of intermediate mass, and a great many small ones. The **initial mass function** (IMF) is the recipe: the number of stars born per unit mass interval, as a function of mass. It is one of the most used ingredients in astrophysics, because a star's mass decides almost everything about its life, so the IMF decides how bright a young population is, how much of its gas comes back as supernova ejecta and heavy elements, and how much of its mass ends up locked in long-lived dwarfs and remnants. The remarkable observation is that the shape seems to be much the same wherever it can be measured.

## Definition

Write the number of stars born with masses between $m$ and $m+\dd m$ as

$$
\dd N = \xi(m)\,\dd m ,
$$

where $\xi(m)$, with units of stars per solar mass, is the IMF. It is often written per unit logarithm of mass instead, $\dd N/\dd\log_{10} m = (\ln 10)\,m\,\xi(m)$. For a power law $\xi(m)\propto m^{-\alpha}$, the logarithmic form goes as $m^{1-\alpha}$, so a slope quoted for one form differs by one from the slope of the other, a frequent source of confusion.

The IMF is normalised to the population being studied, so only its shape is universal, if anything is. Two integrals of it matter most: the total number of stars, $N = \int \xi\,\dd m$, and the total mass formed, $M = \int m\,\xi\,\dd m$.

## The standard forms

In 1955 Edwin Salpeter described the masses of stars near the Sun with a single power law of slope $\alpha = 2.35$. The **Salpeter IMF** remains the reference slope above about one solar mass. Extending it to low masses overpredicts the number of faint dwarfs: the IMF flattens below roughly half a solar mass.

Two descriptions of that turnover are widely used. The **Kroupa IMF** is a broken power law, with $\alpha = 1.3$ between $0.08$ and $0.5\,M_\odot$ and $\alpha = 2.3$ above, close to Salpeter. The **Chabrier IMF** replaces the low-mass part with a log-normal in $\log_{10} m$, joined to a power law with $\alpha = 2.3$ at one solar mass. In its version for stellar systems, counting an unresolved binary as one object, the log-normal peaks at $0.22\,M_\odot$ with a width of $0.575$ dex. Above one solar mass the Kroupa and Chabrier forms are nearly identical; below it they differ by up to a factor of about three at the lowest masses, partly because the system version merges binaries, as the figure shows.

![The initial mass function in three forms, plotted as the number of stars per unit logarithm of mass against mass, on logarithmic axes and normalised to agree at one solar mass. The dashed Salpeter power law keeps rising towards low masses; the solid Kroupa broken power law flattens below half a solar mass, and the dotted Chabrier system log-normal turns over near 0.2 solar masses, so both predict far fewer low-mass stars. A vertical line marks 8 solar masses, roughly the lower limit for core-collapse supernovae.](../../../figures/stellar-astronomy/clusters-and-populations/imf-forms.svg)

## Where the shape comes from, as far as is known

The IMF is a product of [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md), and no single theory derives it. A power-law tail arises naturally from scale-free processes: turbulence in molecular clouds produces density structures of all sizes, and gravitational collapse with competitive accretion tends to give power-law mass distributions. The peak near a few tenths of a solar mass suggests a characteristic mass, and the [Jeans mass](../../astrophysics/interstellar-medium-and-star-formation/jeans-instability.md) of cold, dense cloud cores, together with the way fragments heat up when they become opaque, is the leading candidate for setting it. That the peak lies close to the typical Jeans mass in nearby clouds is suggestive, but a quantitative explanation of why it varies so little remains an open problem.

## How it is measured

Masses at birth are never observed directly. In the solar neighbourhood one counts stars by luminosity, converts luminosity to mass with a mass-luminosity relation, and corrects for the stars that have already died, which matters for masses above about one solar mass, and for unresolved binaries, which hide companions. Young [open clusters](open-clusters.md) are better laboratories: their stars are coeval, so few have died, and they lie at one distance. But they bring their own problems: mass segregation hides low-mass stars in the outskirts, brown dwarfs and pre-main-sequence stars need models of their contraction, and small clusters have very few massive stars, so the upper slope is noisy. Globular clusters, once dynamically evolved, have lost many of their low-mass stars, so their present-day mass function is not the IMF.

## Worked example: what a population makes

Take the Kroupa form from $0.08$ to $120\,M_\odot$, continuous at $0.5\,M_\odot$, and integrate each power-law segment analytically, using $\int m^{p-\alpha}\dd m = m^{p-\alpha+1}/(p-\alpha+1)$ with $p = 0$ for numbers and $p = 1$ for mass.

```python
def seg(k, a, m1, m2, p):            # integral of k * m**(p - a) from m1 to m2
    return k * (m2**(p - a + 1) - m1**(p - a + 1)) / (p - a + 1)
k1, k2 = 0.5**-1.0, 1.0              # xi = k1 m^-1.3 below 0.5, k2 m^-2.3 above (continuous)
N  = seg(k1, 1.3, 0.08, 0.5, 0) + seg(k2, 2.3, 0.5, 120, 0)
M  = seg(k1, 1.3, 0.08, 0.5, 1) + seg(k2, 2.3, 0.5, 120, 1)
N8, M8 = seg(k2, 2.3, 8, 120, 0), seg(k2, 2.3, 8, 120, 1)
print(f"mean mass {M/N:.2f} M_sun")
print(f"stars above 8 M_sun: {100*N8/N:.2f}% of stars, {100*M8/M:.0f}% of mass")
print(f"per 100 M_sun formed: {100*N8/M:.2f} stars above 8 M_sun")
```

```output
mean mass 0.58 M_sun
stars above 8 M_sun: 0.63% of stars, 22% of mass
per 100 M_sun formed: 1.09 stars above 8 M_sun
```

The continuity constant $k_1 = 0.5^{-1}$ comes from requiring $k_1\,0.5^{-1.3} = 0.5^{-2.3}$. The typical star is about half a solar mass, fewer than one star in a hundred is massive enough to explode as a core-collapse supernova, yet those few carry about a fifth of the mass formed. For every hundred solar masses of new stars, about one supernova follows within some tens of millions of years. This number links a galaxy's star formation rate to its supernova rate and its production of oxygen and other heavy elements.

## A check on the slopes

The mass in a power-law segment is $\int m^{1-\alpha}\dd m$. For $\alpha > 2$ this integral is dominated by its lower limit, and for $\alpha < 2$ by its upper limit. With the Salpeter slope above half a solar mass, the mass is concentrated towards the low end of that range, not in the rare giants, which is why the mean mass sits near the break. And if the Salpeter law continued down to $0.08\,M_\odot$, the integral of $m^{-2.35}$ would be dominated by the smallest stars, giving many more faint dwarfs than are counted near the Sun; the observed flattening is required by the data, not merely convenient.

## Is it universal?

Within the Milky Way and its neighbours, from dense clusters to sparse associations, the IMF measured from resolved stars is consistent with a single shape within the errors. That is the basis of the working assumption of universality. Challenges come from unresolved populations: some massive galaxies show spectral features and mass-to-light ratios that some studies interpret as an excess of low-mass stars (a *bottom-heavy* IMF), and some starbursts and the early universe may have formed relatively more massive stars (*top-heavy*). These inferences depend on models of stellar populations and are debated, so the honest summary is that the IMF looks universal where it can be counted star by star, and possible variations appear in extreme environments where it cannot.

## Common misconceptions

The IMF is not the present-day distribution of stars: massive stars have died, and in old systems the present-day mass function is truncated at the turnoff. A steeper slope does not mean more mass in massive stars; it means fewer of them. And the slope of $\xi(m)$ differs by one from the slope of $\dd N/\dd\log m$, so values must be compared in the same form.

## Connections

The IMF depends on star formation in molecular clouds and is measured most cleanly in clusters. It feeds the pages on *stellar populations*, on chemical evolution, and on the rates of [core-collapse supernovae](../evolved-stars/core-collapse-supernovae.md), and it underlies every conversion of a galaxy's light into a stellar mass.
