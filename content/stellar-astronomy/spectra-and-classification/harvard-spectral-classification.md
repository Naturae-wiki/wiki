---
id: stellar-astronomy/spectra-and-classification/harvard-spectral-classification
title: The Harvard spectral classification
summary: The OBAFGKM sequence of stellar spectral types, how it grew out of the Harvard photographic surveys, and the absorption lines and temperatures that define each class and subclass.
prerequisites: [astrophysics/observational-foundations/astronomical-spectroscopy, astrophysics/stars/stellar-atmospheres]
tags: [astrophysics, stars, spectroscopy, classification]
aliases: [classificazione spettrale di Harvard, classi spettrali, tipi spettrali]
references:
  - title: "The Spectra of Stars (and Brown Dwarfs), Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59892/index.cnxml
    license: CC-BY-4.0
    note: Checked the class temperature ranges, principal features and example stars, the roles of Fleming, Cannon and Pickering, the Sun as G2 and the B-or-G ambiguity.
  - title: "Colors of Stars, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59891/index.cnxml
    license: CC-BY-4.0
    note: Checked the temperature range of stars, from above 40 000 K to about 2000 K, and the example colours and temperatures.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Lay the spectra of a few hundred stars side by side and they look bewilderingly different: some show little but a few broad hydrogen lines, others are crowded with thousands of narrow metal lines, and the reddest are scored by wide molecular bands. The **Harvard spectral classification** puts this variety in order. It sorts stars into the classes O, B, A, F, G, K and M, each split into ten subclasses, purely by the pattern of their absorption lines. The classification was built before anyone knew what the lines meant, and only afterwards was it understood that the sequence is a sequence of surface temperature, from the hottest stars at O to the coolest at M.

## The sequence and what defines each class

A spectral type is assigned by comparing a spectrum with those of standard stars and matching the relative strengths of a few chosen lines. The classes, with the approximate temperatures given by OpenStax *Astronomy 2e*, are:

| Class | Approximate temperature | Defining features | Examples |
|---|---|---|---|
| O | above $30\,000\unit{K}$ | lines of ionized and neutral helium, weak hydrogen | 10 Lacertae |
| B | $10\,000$–$30\,000\unit{K}$ | neutral helium, strong hydrogen | Rigel, Spica |
| A | $7500$–$10\,000\unit{K}$ | hydrogen at its strongest, weak ionized calcium and metals | Sirius, Vega |
| F | $6000$–$7500\unit{K}$ | strong hydrogen and ionized calcium, many ionized metals | Canopus, Procyon |
| G | $5200$–$6000\unit{K}$ | weaker hydrogen, strong ionized calcium, neutral and ionized metals | Sun, Capella |
| K | $3700$–$5200\unit{K}$ | very weak hydrogen, strong neutral metals | Arcturus, Aldebaran |
| M | $2400$–$3700\unit{K}$ | neutral metals and bands of titanium oxide | Betelgeuse, Antares |

Each class is divided into subclasses 0 to 9, with 0 the hottest: a B0 star is the hottest kind of B star, and B9 is only a little hotter than A0. The Sun is G2. In practice a classifier uses line *ratios*, because a ratio of two lines in the same spectrum does not depend on the exposure, the distance or the dust in front of the star. Typical choices are the ratio of ionized to neutral helium among O stars, the strength of the hydrogen Balmer lines against the K line of ionized calcium among late A and F stars, and the growth of the titanium oxide bands through the M subclasses.

![The seven Harvard classes placed on a logarithmic temperature axis, hottest on the left, with the box widths showing each class's approximate temperature range and the labels below naming the absorption features that dominate it; the narrow F and G classes span little temperature but are full of metal lines, and the Sun at G2 sits near 5800 K.](../../../figures/stellar-astronomy/spectra-and-classification/harvard-sequence.svg)

## Why line strengths follow temperature

The spectra of most stars differ mainly because their temperatures differ, not because their compositions do; most stars have nearly the composition of the Sun, with hydrogen by far the most abundant element. A line appears only if many atoms sit in the right state, the right element in the right stage of ionization and in the lower level of the transition. Temperature controls both. The Boltzmann factor sets the population of excited levels, and the Saha equation sets the balance between ionization stages, as derived on the page on [stellar atmospheres](../../astrophysics/stars/stellar-atmospheres.md). Their product makes each kind of line rise to a maximum and fall again as the temperature increases.

Hydrogen is the clearest case. The visible Balmer lines start from the level $n = 2$, which is almost empty in cool atmospheres, so hydrogen lines are weak in K and M stars even though hydrogen dominates them. In O stars the hydrogen is almost wholly ionized and again cannot absorb. The Balmer lines peak in between, near $10\,000\unit{K}$, which is why they define the A class. The same reasoning places every other species. Neutral helium needs very high temperatures to populate its excited levels and peaks among B stars; ionized helium needs hotter gas still and marks the O stars. Ionized metals such as Ca II and Fe II peak in F and G stars, neutral metals in K stars, and molecules such as titanium oxide survive only in the coolest atmospheres, where collisions are too gentle to break them apart.

## How the classification arose

The scheme grew out of a project at Harvard College Observatory in the late nineteenth century. Its director, Edward C. Pickering, gathered a collection of nearly a million photographic spectra from Massachusetts and from stations in South America and South Africa, and hired a team of women, known as the Harvard Computers, to classify them. In the 1880s Williamina Fleming sorted spectra by the strength of their hydrogen lines, labelling the strongest A, the next B, and so on down the alphabet. Because hydrogen lines fade at both high and low temperatures, this order mixed hot and cool stars. In the 1890s Annie Jump Cannon kept only a few of the letters, A, B, F, G, K, M and O, and rearranged them into the order of decreasing temperature that is used today. She went on to classify roughly half a million stars, at times three a minute. The odd order of the letters is a fossil of that first, hydrogen-based ordering. The understanding that temperature lies behind it came later, once the theory of ionization equilibrium that leads to the Saha equation was applied to stellar atmospheres.

## A worked example: why the classes span such different colours

Wien's displacement law gives the wavelength at which a blackbody of temperature $T$ emits most strongly, $\lambda_\text{max} = b/T$, with $b = hc/(4.965\,k_B) = 2.898\times10^{-3}\unit{m\,K}$. The mean energy of a blackbody photon is about $2.70\,k_BT$. For representative temperatures of an O or early B star, an A star, the Sun and an M star:

```python
h, c, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
b = h * c / (4.965114 * k)            # Wien constant in m K
for T in (30000, 10000, 5800, 3000):
    print(T, "K:", round(b / T * 1e9), "nm,", round(2.70 * k * T / 1.602176634e-19, 2), "eV")
```

```output
30000 K: 97 nm, 6.98 eV
10000 K: 290 nm, 2.33 eV
5800 K: 500 nm, 1.35 eV
3000 K: 966 nm, 0.7 eV
```

The hottest stars emit most of their light in the far ultraviolet, where photons carry several electronvolts, enough on average to ionize many metals and, in the tail of the distribution, hydrogen ($13.6\unit{eV}$ needed from the ground state). The coolest emit mostly in the near infrared, with mean photon energies below $1\unit{eV}$, gentle enough for molecules to survive. This is only a rough guide: the thermal energy scale sweeps through the excitation and ionization energies of the common elements from O to M, but the actual populations need the Saha and Boltzmann equations.

The same table also shows how a spectrum is classified in practice. Suppose the Balmer lines of a star are about half as strong as in an A star. Hydrogen alone cannot decide between a B star and a G star, because the Balmer strength curve falls on both sides of A. If neutral helium lines are present the star is B; if instead the spectrum is full of lines of ionized iron and other metals, it is G.

## Checks and limiting cases

At the cool end the classification should run out of atoms and turn to molecules, and it does: M spectra are dominated by titanium oxide bands. Below about $2400\unit{K}$ new classes L, T and Y are needed, defined by metal hydrides, methane and ammonia; those are the subject of *Spectral types L, T and Y*. At the hot end the O class should be marked by ions that need the most energy, and ionized helium is the defining species: being hydrogen-like with nuclear charge $Z = 2$, it needs $Z^2\times13.6 = 54.4\unit{eV}$ to lose its last electron, four times what hydrogen needs.

## Common misconceptions

Weak hydrogen lines do not mean little hydrogen: they mean the wrong temperature, too hot or too cool. The letters are not a sequence of age or evolution; a star does not move from O to M as it ages on the main sequence, and the traditional terms "early type" for O, B and A and "late type" for K and M are names, not a statement about evolution. A spectral type alone is not a full description either. Stars of the same temperature can differ hugely in radius and luminosity, and their spectra differ in line widths; that second dimension is added by the Morgan–Keenan luminosity classes, treated in *Luminosity classes and the MK system*. Finally, the temperature ranges in the table are approximate, and the temperature that goes with a given type shifts somewhat with luminosity class.

## Connections

The classification rests on [astronomical spectroscopy](../../astrophysics/observational-foundations/astronomical-spectroscopy.md) and is explained by the physics of [stellar atmospheres](../../astrophysics/stars/stellar-atmospheres.md). Spectral type is one of the two axes of the [Hertzsprung–Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md). A cheaper thermometer, the colour index, is compared with it on the page on [colour indices and bolometric corrections](colour-indices-and-bolometric-corrections.md). Later pages extend the scheme to luminosity classes, to the cool L, T and Y types, to chemically peculiar stars and to precise methods of determining effective temperatures.
