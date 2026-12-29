---
id: extragalactic-astronomy/galaxy-types/spiral-galaxies
title: Spiral galaxies
summary: Discs, bulges and halos of spiral galaxies, their gas content, star formation and rotation curves.
prerequisites: [extragalactic-astronomy/galaxy-types/surface-brightness-profiles, astrophysics/galaxies/galaxy-rotation-curves]
tags: [extragalactic-astronomy, galaxies, spiral-galaxies, star-formation]
aliases: [galassie a spirale, galassie spirali]
references:
  - title: "Astronomy 2e, The Architecture of the Galaxy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59948/index.cnxml
    license: CC-BY-4.0
    note: Checked masses, luminosities and ages of the Milky Way's thin disc, thick disc and halo, and the ratio of interstellar to stellar mass.
  - title: "Astronomy 2e, Types of Galaxies"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59958/index.cnxml
    license: CC-BY-4.0
    note: Checked the share of barred spirals, the Sa to Sc trends and the ranges of diameter, mass and luminosity.
  - title: "Star Formation Laws and Efficiencies across 80 Nearby Galaxies"
    author: Sun et al. (2023)
    url: https://arxiv.org/abs/2302.12267
    license: CC-BY-4.0
    note: Checked the near-linear molecular relation and the depletion time of 2.0 (+1.7, -1.0) billion years.
  - title: "The Star Formation Rate of the Milky Way as seen by Herschel"
    author: Elia et al. (2022)
    url: https://arxiv.org/abs/2211.05573
    license: CC-BY-4.0
    note: Checked the total rate of 2.0 ± 0.7 solar masses per year.
  - title: "MHONGOOSE: A MeerKAT Nearby Galaxy HI Survey"
    author: de Blok et al. (2024)
    url: https://arxiv.org/abs/2404.01774
    license: CC-BY-4.0
    note: Checked the argument that spirals need outside gas, the limited share supplied by mergers and the measured accretion of atomic gas.
  - title: "Spirals in galaxies"
    author: Sellwood and Masters (2022)
    url: https://arxiv.org/abs/2110.05615
    license: CC-BY-4.0
    note: Checked the trend of gas and star formation along the Hubble sequence, the arm contrast and the existence of red spirals.
  - title: "Galactic bulge"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Galactic_bulge
    license: CC-BY-SA-4.0
    note: Checked the two kinds of bulge, their shapes, stars and rotation, and the origins proposed for them.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spiral galaxy is a thin, rotating disc of stars and gas that is still making stars. The arms catch the eye, but they are a pattern *on* the disc, not what holds the galaxy together. The better picture is a set of nested parts with different shapes and histories: a flat disc, a central bulge, a sparse halo of old stars, and around them all a much larger halo of dark matter. Which part a star belongs to depends mostly on one thing: whether the gas it came from had time to radiate away its energy and settle before the star was born.

## The parts

The **disc** usually contains most of the stars and nearly all of the cold gas and dust. Its light usually falls off exponentially with a scale length $h$, as described in [surface brightness profiles](surface-brightness-profiles.md), and its stars move on almost circular orbits, with rare exceptions all in the same sense. The **bulge** is a thicker concentration in the middle. Some bulges are round, made of old stars and probably built by early mergers. Others are flatter and rotate like a disc, and seem to have grown slowly from disc material. Counting weak ones, about two thirds of nearby spirals also have a **bar**, an elongated body of stars running through the centre. The **stellar halo** is a faint, roughly spherical cloud of old stars and globular clusters. The **dark halo** outweighs everything else.

Our own Galaxy, dissected in the page on the [Milky Way](../../astrophysics/galaxies/milky-way.md), gives a sense of proportion.

| Property | Thin disc | Thick disc | Stellar halo |
|---|---|---|---|
| Mass in stars ($M_\odot$) | $4\times10^{10}$ | a few percent of the thin disc | $10^{10}$ |
| Luminosity ($L_\odot$) | $3\times10^{10}$ | a few percent of the thin disc | $8\times10^{8}$ |
| Ages of stars | $1$ million to $10$ billion years | $11$ billion years | $13$ billion years |
| Heavy elements | many | intermediate | very few |

These are rounded textbook figures. The halo mass in particular is doubtful: a measurement published in 2019 found nearly the same luminosity but only about $1.4\times10^9\,M_\odot$, as expected if old stars have $1.5\,M_\odot$ for each $L_\odot$.

Spirals cover a wide range. Their luminous parts measure from about $6$ to more than $30\,\mathrm{kpc}$ across, their visible masses run from $10^9$ to $10^{12}\,M_\odot$ and their luminosities from $10^8$ to $10^{11}\,L_\odot$. Along the [Hubble sequence](hubble-sequence.md) from Sa to Sc the bulge becomes less important, the arms on average more open, and gas and star formation more abundant.

## Why there is a disc at all

Consider a gas cloud circling in a galaxy whose rotation curve is flat, with speed $V$. The gravitational acceleration is $V^2/r$, so the potential is $V^2\ln r$ up to a constant. A parcel with angular momentum per unit mass $L$ and radial velocity $v_r$ has the energy per unit mass

$$
E = \tfrac12v_r^2+\frac{L^2}{2r^2}+V^2\ln r .
$$

Clouds collide, their gas is heated, and it radiates. That lowers $E$. Radiation leaves equally in all directions and carries away almost no angular momentum, so $L$ stays nearly fixed. The parcel sinks to the lowest energy allowed for its $L$. This requires $v_r = 0$ and

$$
\frac{\dd}{\dd r}\left(\frac{L^2}{2r^2}+V^2\ln r\right) = -\frac{L^2}{r^3}+\frac{V^2}{r} = 0
\quad\Rightarrow\quad r = \frac LV ,
$$

which is the circular orbit. Clouds on orbits inclined to one another keep colliding until they share one plane, the plane perpendicular to the total angular momentum. The end state is a thin rotating disc.

Stars do not do this. They practically never collide, as shown in [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md), so they cannot radiate their orbital energy. Stars born before the gas settled, or brought in by small galaxies, keep their eccentric, tilted orbits and form the halo. Dark matter does not radiate either, which is why its halo remains large and round.

![Left: section through a spiral galaxy seen edge-on, not to scale, with the bulge and stellar disc inside a wider, thinner layer of gas, the stellar halo with its globular clusters and the much larger dark halo. Right: energy of gas that keeps its angular momentum in a galaxy with a flat rotation curve; by radiating, gas that starts at 100 kpc sinks to the circular orbit at 10 kpc, where the energy is lowest.](../../../figures/extragalactic-astronomy/galaxy-types/spiral-galaxy-parts-and-settling.svg)

**The size of the disc.** Suppose gas at $r_i = 100\,\mathrm{kpc}$ drifts around with only $20\,\mathrm{km/s}$ in a halo with $V = 200\,\mathrm{km/s}$ (illustrative values). Then $L = 2000\,\mathrm{kpc\,km/s}$ and it settles at $r = 2000/200 = 10\,\mathrm{kpc}$. For a whole exponential disc, the mean angular momentum per unit mass is

$$
\frac{\int_0^\infty RV\,e^{-R/h}\,2\pi R\,\dd R}{\int_0^\infty e^{-R/h}\,2\pi R\,\dd R} = V\,\frac{2h^3}{h^2} = 2hV .
$$

If that mean is $2000\,\mathrm{kpc\,km/s}$, the scale length is $h = 5\,\mathrm{kpc}$, a realistic size for a large spiral. Real gas also exchanges some angular momentum with its surroundings, so this is an estimate and not a prediction for a particular galaxy.

## Gas and star formation

Hydrogen in the disc comes in two main cold forms. **Atomic gas**, mapped with its $21\,\mathrm{cm}$ line, often reaches well beyond the visible stars. **Molecular gas**, traced by carbon monoxide, is concentrated in the inner disc and in the arms, and it is where stars form. A survey of 80 nearby galaxies found that, averaged over regions $1.5\,\mathrm{kpc}$ wide, the star formation rate per unit area is nearly proportional to the molecular mass per unit area:

$$
\Sigma_\text{SFR}\approx\frac{\Sigma_\text{mol}}{t_\text{dep}},\qquad t_\text{dep}\approx2\times10^9\ \text{years},
$$

with a spread of about a factor of two. The **depletion time** $t_\text{dep}$ is how long the gas would last at the present rate. A patch with $10\,M_\odot\,\mathrm{pc^{-2}}$ of molecular gas, that is $10^7\,M_\odot\,\mathrm{kpc^{-2}}$, forms about $0.005\,M_\odot$ of stars per year in each square kiloparsec.

**Example: the Milky Way's budget.**

1. The interstellar matter of the disc has about 15 percent of the mass of its stars: $0.15\times4\times10^{10} = 6\times10^9\,M_\odot$.
2. The Galaxy forms $2.0\pm0.7\,M_\odot$ of stars per year. All its gas, atomic gas included, would be gone in $6\times10^9/2.0 = 3$ billion years.
3. The oldest thin-disc stars are about $10$ billion years old. Making $4\times10^{10}\,M_\odot$ in that time needed an average of at least $4\,M_\odot$ per year, about twice the present rate.

So the disc has turned several times its present gas supply into stars, and yet gas is left. Part of the answer is that dying stars return gas. The rest must come from outside. Small gas-rich companions seem able to supply at most a fifth of what nearby late spirals consume, and the atomic gas seen falling in, between $0.05$ and $0.09\,M_\odot$ per year in one survey, is generally less than the star formation rate. How spirals are refuelled is an open question. Diffuse, mostly ionised gas from the surrounding halo is a leading candidate.

Continuing star formation also sets the colour. Massive blue stars live only millions of years, so they mark places where stars have just formed, whereas the old stars of the bulge look yellow-red. A spiral whose supply is cut off turns redder, and red spirals with little star formation do exist.

## Weighing a spiral

The Doppler method and the mass models are explained in [galaxy rotation curves](../../astrophysics/galaxies/galaxy-rotation-curves.md). Apply the simplest one to a galaxy with the stellar and gas mass found above, $4.6\times10^{10}\,M_\odot$, and an illustrative flat curve of $200\,\mathrm{km/s}$ at $20\,\mathrm{kpc}$. For a round mass distribution

$$
M(<R) = \frac{V^2R}{G} = \frac{200^2\times20}{4.30\times10^{-6}}\,M_\odot = 1.9\times10^{11}\,M_\odot ,
$$

four times what is visible. The disc still matters for the dynamics near the centre, where it can supply much of the pull. Farther out the dark halo takes over.

**A check.** The same flat curve implies differential rotation. One turn takes $2\pi R/V$: $0.25$ billion years at $8\,\mathrm{kpc}$, but only $0.06$ billion at $2\,\mathrm{kpc}$. Over 10 billion years the inner region has turned some 160 times and the outer one 40. Arms made of fixed material would have been wound up beyond recognition, so arms must be something else.

## Common mistakes

- **"Between the arms there is nothing."** The disc is continuous. In the infrared, arms are typically two to three times brighter than the regions between them, and part of that contrast is due to young stars and not to extra mass. In blue light the arms stand out more because short-lived luminous stars are concentrated there.
- **"The bulge is the galaxy's engine."** The central region does not hold the disc in orbit. The mass inside each orbit does, and most of it is spread out.
- **"Spirals are young galaxies because they look blue."** They contain old stars too. A small mass of young stars can dominate the blue light.
- **"Star formation will soon use up the gas."** A depletion time assumes a constant rate and no supply. It is a ratio, not a forecast.

## Where this leads

The winding argument is the starting point of *spiral arms and density wave theory*. The link between rotation speed and luminosity becomes a distance tool in the *Tully-Fisher relation*. Discs that lost their gas are discussed with *lenticular galaxies*, and the slow reshaping of discs by bars with *secular evolution*.
