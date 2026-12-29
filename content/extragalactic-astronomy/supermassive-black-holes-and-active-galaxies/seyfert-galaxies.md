---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/seyfert-galaxies
title: Seyfert galaxies
summary: Spiral galaxies with bright nuclei, the type 1 and type 2 classes and the evidence for obscuring tori.
prerequisites: [astrophysics/galaxies/active-galactic-nuclei, extragalactic-astronomy/galaxy-types/spiral-galaxies]
tags: [extragalactic-astronomy, active-galactic-nuclei, emission-lines, polarization]
aliases: [galassie di Seyfert]
references:
  - title: "Seyfert galaxy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Seyfert_galaxy
    license: CC-BY-SA-4.0
    note: Early spectra of NGC 1068, share of galaxies, host types, line widths, nuclear luminosities, intermediate types, changes of type within years.
  - title: "Reverberation mapping of active galactic nuclei: from X-ray corona to dusty torus"
    author: E. M. Cackett, M. C. Bentz and E. Kara
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8188568/
    license: CC-BY-4.0
    note: Dust sublimation at 1300-2000 K, delays growing as the square root of luminosity, dust four times farther out than the broad lines, narrow-line size in NGC 5548.
  - title: "X-ray polarization measurement of the gold standard of radio-quiet active galactic nuclei: NGC 1068"
    author: F. Marin, A. Marinucci, M. Laurenti et al.
    url: https://arxiv.org/abs/2403.02061
    license: CC-BY-4.0
    note: Redshift, black hole mass, optical, ultraviolet and X-ray polarization and its angle, half-opening angle of the torus.
  - title: "Population synthesis of active galactic nuclei based on the radiation-regulated unification model"
    author: D. Gerolymatou, S. Paltani, C. Ricci and T. T. Ananna
    url: https://arxiv.org/abs/2605.17547
    license: CC-BY-4.0
    note: Column density limits, share of Compton-thick nuclei, dependence of obscuration on the Eddington ratio, torus sizes.
  - title: "Astronomy 2e, Quasars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59962/index.cnxml
    license: CC-BY-4.0
    note: Seyfert's galaxies with almost stellar nuclei and gas moving at up to two per cent of the speed of light.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some spiral galaxies look ordinary in a photograph until one takes a short exposure. The spiral arms fade away and a brilliant point remains at the centre, almost like a star. Its spectrum is not that of stars: it shows strong emission lines from hot, thin, fast-moving gas. These are **Seyfert galaxies**, one of the best studied kinds of [active galactic nucleus](../../astrophysics/galaxies/active-galactic-nuclei.md). The engine is the same as in a quasar, a supermassive black hole swallowing gas, but it is weaker, and we can study the galaxy around it. They are the test bench for a central question: do active nuclei differ, or do we see them from different sides?

An odd emission-line spectrum had been noticed in the spiral NGC 1068 by 1908. In 1943 Carl Seyfert described half a dozen galaxies with similar star-like nuclei, and measured gas speeds in them of up to two per cent of the speed of light, or $6000\unit{km/s}$. Stars in galaxies move at a few hundred.

## The nucleus and its host

A Seyfert nucleus emits between about $10^8$ and $10^{11}$ solar luminosities. The brightest rival all the stars of a galaxy, and there is no sharp border with the [quasars](quasars.md) above them. The black hole of NGC 1068, a well-studied case, has about $10^7$ solar masses.

Most hosts are [spiral galaxies](../galaxy-types/spiral-galaxies.md), many of them barred. This makes sense: spirals have cold gas to feed the hole. Around one galaxy in ten is a Seyfert, the exact share depending on how faint a nucleus one counts. Since most large galaxies contain a central black hole, a natural reading is that activity is a phase, and that a given galaxy is a Seyfert for only part of its life.

## Two kinds of spectrum

The lines come in two families. **Narrow lines** have widths of several hundred $\mathrm{km/s}$. They include *forbidden* lines, such as the pair of doubly ionized oxygen, [O III], at $495.9$ and $500.7\unit{nm}$. An ion can emit these only if it is left undisturbed for long enough, so the gas must be thin. **Broad lines** reach widths of thousands of $\mathrm{km/s}$, up to $10^4$. They are mostly *permitted* lines, like those of hydrogen, and forbidden ones such as [O III] are missing. The broad-line gas is so dense that collisions remove the energy of the oxygen ions before they radiate.

- **Type 1** Seyferts show both families. Hydrogen lines have a narrow core on a broad base.
- **Type 2** Seyferts show only narrow lines, and their nuclear continuum is faint.
- **Intermediate types** are graded by the broad component. In type 1.5 the broad and narrow parts of H$\beta$ are comparable, in type 1.8 broad H$\beta$ is very weak, and in type 1.9 only H$\alpha$ has a visible broad part.

![Schematic spectra near the H-beta line. A type 1 nucleus has a broad base under the narrow peak, and a type 2 has narrow lines alone. If only the polarized part of the light of some type 2 nuclei is recorded, the broad base appears. Line widths are 4000 and 500 km/s, and the strengths are illustrative.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/seyfert-spectra-type-1-and-2.svg)

The width reflects depth in the gravitational field. Gas in orbit at distance $r$ from a mass $M$ moves at $v = \sqrt{GM/r}$. For $10^7\,M_\odot$ and $r = 10$ light-days ($2.6\times10^{14}\unit m$) this is $2300\unit{km/s}$. The narrow lines arise from about a parsec to hundreds of parsecs out. There the pull of the hole is weaker, and in the outer part the stars of the bulge set the speeds.

## The obscuring torus

The unified model says that both types have the same interior, surrounded by a thick ring of dusty gas, the **torus**. Seen over its rim, the nucleus is type 1. Seen through the ring, the disc and the broad-line clouds are hidden, while the narrow-line clouds, which extend far beyond it, stay visible.

How close to the nucleus can dust survive? A grain of radius $a$ at distance $r$ from a source of luminosity $L$ absorbs the power $\pi a^2L/(4\pi r^2)$. If it radiates as a black body it loses $4\pi a^2\sigma T^4$, with $\sigma$ the Stefan-Boltzmann constant. Equality gives

$$
r = \sqrt{\frac{L}{16\pi\sigma T^4}} .
$$

Grains evaporate at $1300$ to $2000\unit K$, depending on their material. Inside the radius where $T$ reaches this limit there is no dust, so the torus has an inner wall, and its radius grows as $\sqrt L$.

**Worked example.** Take $L = 10^{37}\unit W$ ($2.6\times10^{10}$ solar luminosities) and $T = 1500\unit K$:

$$
r = \sqrt{\frac{10^{37}}{16\pi\,(5.67\times10^{-8})(1500)^4}} = 8.3\times10^{14}\unit m = 0.027\unit{pc} = 32\ \text{light-days}.
$$

Seen from $16\unit{Mpc}$ this is an angle of $0.35$ milliarcseconds, far below what a single telescope resolves. Time does the job instead. When the nucleus flickers, the infrared glow of the wall follows with a delay $r/c$. Such delays have been measured in many nuclei. They grow as $\sqrt L$ over four decades of luminosity, as the formula requires, and on average they are four times longer than the delays of the broad H$\beta$ line. The broad-line gas does lie inside the dust, where the model needs it. In our example it would be at about $8$ light-days, with orbital speeds near $2500\unit{km/s}$ for $10^7\,M_\odot$.

## The evidence: light in a mirror

The decisive test came from NGC 1068, the classic type 2 Seyfert. In 1985 Robert Antonucci and Joseph Miller reported its spectrum in polarized light, with broad lines like those of a type 1.

![Cross-section of a Seyfert nucleus, not to scale. An observer looking into the opening sees the disc and the broad-line clouds directly. One in the plane of the torus does not, but receives a little of their light after scattering by thin gas above the opening. For clarity only the upper cone is drawn.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/seyfert-torus-and-mirror.svg)

The reason is scattering. Free electrons above the torus are lit directly by the nucleus and send a small part of its light sideways, towards us. An electron shakes across the direction of the incoming ray. Of the two transverse oscillations, one keeps its full strength for an observer at scattering angle $\theta$, and the other is foreshortened by $\cos\theta$ in amplitude. Intensities go as squares, so the degree of polarization is

$$
P(\theta) = \frac{1-\cos^2\theta}{1+\cos^2\theta} .
$$

It vanishes for forward scattering and is complete at $90^\circ$. The surviving vibration is perpendicular to the plane that contains the nucleus, the scatterer and us. For gas above the pole, that means perpendicular to the axis of the system. In NGC 1068 the polarization is indeed perpendicular to the small radio jet that marks the axis, in visible light and also in X-rays, as measurements with the IXPE satellite published in 2024 showed.

Starlight dilutes the effect. The polarization of NGC 1068 is $16\%$ in the ultraviolet, where stars contribute little, and only $1.5\%$ in the red. If the scattered light has $16\%$ polarization at all wavelengths and starlight has none, scattered light makes up just $1.5/16\approx9\%$ of the red light in the aperture. This is why nobody had seen the broad lines in the total spectrum.

## Weighing the screen

X-rays give the amount of gas in the way. It is expressed as the column density $N_\text H$, the number of hydrogen nuclei per unit area. A nucleus is called obscured above $10^{26}\unit{m^{-2}}$ ($10^{22}\unit{cm^{-2}}$). With the ratio of [gas to dust](../../astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction.md) of the Milky Way, $1.9\times10^{25}\unit{m^{-2}}$ per magnitude, this already dims visible light by about $5$ magnitudes, a factor of $130$. At $10^{28}\unit{m^{-2}}$ even X-rays suffer, since the optical depth for scattering by electrons is $6.65\times10^{-29}\times10^{28} = 0.67$. Such nuclei are called **Compton-thick**. Hard X-ray surveys suggest that they make up $20$ to $35\%$ of nearby active nuclei, and NGC 1068 is one.

**A check by counting.** If the torus leaves open two cones of half-angle $\psi$, a random observer has a chance $1-\cos\psi$ of looking in. Models of the X-ray polarization of NGC 1068 give $\psi$ of $50^\circ$ to $55^\circ$, so $36$ to $43\%$ of such nuclei should appear as type 1. If $\psi\to90^\circ$ the torus is a flat disc and all are type 1.

## Where the simple picture stops

Orientation is not everything. The obscured share falls as the nucleus shines closer to its Eddington limit, probably because radiation pressure pushes dusty gas away. A type 1 is thus, on average, a somewhat different object from a type 2, with a wider opening. Some type 2 nuclei show no broad lines even in polarized light, and some nuclei have changed type within years, too fast for the torus to have turned. The obstacle itself is better imagined as a changing collection of clouds and winds than as a solid ring.

## Common misconceptions

- **"Broad lines mean hot gas."** Thermal motion of hydrogen at $10^4\unit K$ gives about $13\unit{km/s}$. The width comes from bulk motion near the hole.
- **"A type 2 nucleus is weak."** It may be powerful and hidden. The absorbed energy comes out again in the infrared.

## Connections

The delay method used here for dust also [weighs the black hole](black-hole-mass-measurement.md) when applied to the broad lines. The effect of the winds on the host galaxy belongs to [AGN feedback](agn-feedback.md). When strong jets are present and the host is usually elliptical, the same unified geometry reappears in [radio galaxies](radio-galaxies.md).
