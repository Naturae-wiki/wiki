---
id: stellar-astronomy/young-stars/pre-main-sequence-evolution
title: Pre-main-sequence evolution and Hayashi tracks
summary: How a young star that shines by contraction moves on the HR diagram, first down a nearly vertical Hayashi track while fully convective, then across a nearly horizontal Henyey track once its core turns radiative, until hydrogen ignites.
prerequisites: [stellar-astronomy/young-stars/protostars, astrophysics/stars/hertzsprung-russell-diagram]
tags: [astrophysics, stars, star-formation, stellar-evolution]
aliases: [traccia di Hayashi, evoluzione di pre-sequenza principale, traccia di Henyey]
references:
  - title: "The H–R Diagram and the Study of Stellar Evolution, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59918/index.cnxml
    license: CC-BY-4.0
    note: Checked the near-vertical early tracks, the leftward motion at roughly constant luminosity, the ignition temperature near 12 million K, the 0.075 solar mass limit and the timescales by mass.
  - title: "Pre-main sequence evolution of low-mass stars in Eddington-inspired Born-Infeld gravity"
    author: Guerrero, Rubiera-Garcia, Wojnar
    url: https://arxiv.org/abs/2112.03682
    license: CC-BY-4.0
    note: Checked the standard model used as a baseline, a fully convective n = 3/2 polytrope under a radiative photosphere at optical depth 2/3, whose contraction traces the Hayashi track.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Once a protostar has gathered most of its mass and its envelope has cleared, it is a star in every sense but one: it does not yet burn hydrogen. It shines because it contracts. Each step inwards releases gravitational energy; half of it is radiated and half heats the interior, so the star grows hotter inside while it shrinks. On the Hertzsprung-Russell diagram this slow contraction traces a path that depends on how the star carries energy outwards. While the whole star is convective the path drops almost straight down, the **Hayashi track**. When a radiative core appears it bends and runs almost horizontally to the left, the **Henyey track**, until the centre is hot enough for fusion and the star settles on the zero-age main sequence (ZAMS).

## Tracks on the HR diagram

An evolutionary track is the sequence of positions a model star occupies on the diagram as time passes; nothing moves in space. OpenStax *Astronomy 2e* describes the computed tracks of young stars in two parts. First comes a roughly vertical descent on the right of the diagram, where the luminosity falls as the shrinking surface area outweighs any change in temperature. Then, for stars like the Sun, the luminosity stays roughly constant while the surface heats, and the track moves to the left. Hydrogen fusion starts when the central temperature reaches about $12$ million kelvins, and the star has arrived on the main sequence.

How long this takes depends strongly on mass. OpenStax gives a few thousand to a million years for stars much more massive than the Sun, millions of years for the Sun itself and tens of millions of years for the lowest-mass stars. Below about $0.075$ solar masses the centre never gets hot enough for sustained hydrogen fusion, and the object becomes a brown dwarf instead.

![Pre-main-sequence track of a one-solar-mass star on the HR diagram, with temperature increasing to the left: the solid vertical line is the Hayashi track computed for a fully convective star radiating at an assumed 4000 K, with dots at the computed ages of 10 thousand, 100 thousand and 1 million years, and the dashed line is a schematic Henyey track running left at nearly constant luminosity to the star marking the zero-age main sequence.](../../../figures/stellar-astronomy/young-stars/hayashi-contraction.svg)

## Why the Hayashi track is nearly vertical

A young star is cool, dense at the surface and very opaque. Its interior is convective throughout, so the temperature gradient is close to adiabatic and the structure is that of a polytrope of index $n = 1.5$. What fixes the effective temperature is the thin photosphere on top. At the low surface temperatures of these stars, a few thousand kelvins, the photospheric opacity depends very steeply on temperature, and the photosphere must sit where the optical depth is about one. Matching an adiabatic interior to such a photosphere allows only a narrow range of surface temperature for a given mass. Cooler than this, no hydrostatic, convective structure can be built: that region of the diagram is called the Hayashi forbidden zone. The track is therefore nearly a line of constant $T_\text{eff}$, along which the Stefan-Boltzmann law

$$
L = 4\pi R^2\sigma T_\text{eff}^4
$$

makes $L \propto R^2$. As the star shrinks it dims at almost fixed colour.

The rate of contraction follows from energy conservation. For a polytrope of index $n$ the gravitational energy is $E_g = -\frac{3}{5-n}\frac{GM^2}{R}$, which is $-\frac{6}{7}GM^2/R$ for $n = 1.5$. By the virial theorem for a monatomic ideal gas the total energy is $E = E_g/2$, so the luminosity is

$$
L = -\frac{\dd E}{\dd t} = -\frac{1}{2}\frac{\dd E_g}{\dd t} = -\frac{3}{7}\frac{GM^2}{R^2}\frac{\dd R}{\dd t}.
$$

Setting this equal to $4\pi R^2\sigma T_\text{eff}^4$ with $T_\text{eff}$ constant gives

$$
\frac{\dd R}{\dd t} = -\frac{28\pi\sigma T_\text{eff}^4}{3\,GM^2}\,R^4
\quad\Longrightarrow\quad
\frac{\dd}{\dd t}\left(\frac{1}{R^3}\right) = \frac{28\pi\sigma T_\text{eff}^4}{GM^2}.
$$

Starting from a radius much larger than the present one, the age at radius $R$ is

$$
t = \frac{GM^2}{28\pi\sigma T_\text{eff}^4 R^3} = \frac{GM^2}{7RL}.
$$

So $R \propto t^{-1/3}$ and $L \propto t^{-2/3}$: the star contracts quickly at first and ever more slowly, which is why the dots in the figure crowd together towards the bottom of the track.

## Why the Henyey track is nearly horizontal

As the centre heats, the opacity there falls and radiation, not convection, begins to carry the energy in the core. The luminosity is then set by radiative diffusion through the interior. In order of magnitude the diffusive flux is $F \sim acT_c^4/(\kappa\rho R)$, so $L \sim R\,T_c^4/(\kappa\rho)$. The virial theorem gives $T_c \propto M/R$, and $\rho \propto M/R^3$. For a Kramers opacity, $\kappa \propto \rho T^{-3.5}$, these combine to

$$
L \propto \frac{R\,T_c^{7.5}}{\rho^2} \propto R\left(\frac{M}{R}\right)^{7.5}\left(\frac{R^3}{M}\right)^2 = M^{5.5}R^{-0.5}.
$$

At fixed mass the luminosity rises only as $R^{-1/2}$ while the star shrinks, almost constant, but the effective temperature rises as $T_\text{eff} \propto (L/R^2)^{1/4} \propto R^{-5/8}$. The track runs to the left, as OpenStax describes for Sun-like stars.

## A worked example

Take a star of one solar mass, $M = 1.989\times10^{30}\unit{kg}$, on its Hayashi track at an assumed $T_\text{eff} = 4000\unit{K}$ (an illustrative value), when its radius is twice the Sun's, $R = 2\times6.957\times10^8 = 1.391\times10^9\unit{m}$.

The luminosity is $L = 4\pi(1.391\times10^9)^2\times5.670\times10^{-8}\times4000^4$. Here $4000^4 = 2.56\times10^{14}$ and $4\pi R^2 = 2.43\times10^{19}\unit{m^2}$, giving $L = 3.53\times10^{26}\unit{W}$, or $0.92$ of the present solar luminosity of $3.828\times10^{26}\unit{W}$. The star is about as luminous as the Sun but redder and twice as large.

Its age follows from $t = GM^2/(7RL)$. The numerator is $6.674\times10^{-11}\times(1.989\times10^{30})^2 = 2.64\times10^{50}\unit{J\,m}$, and $7RL = 7\times1.391\times10^9\times3.53\times10^{26} = 3.44\times10^{36}\unit{W\,m}$. The ratio is $7.7\times10^{13}\unit{s}$, or $2.4$ million years. That agrees with the millions of years OpenStax gives for a Sun-like star to reach the main sequence, though a real star leaves the Hayashi track before this point.

## Checks

The age formula can be compared with the Kelvin-Helmholtz time $t_\text{KH} = GM^2/(RL)$, the time the present luminosity could be sustained by the present gravitational energy. Our result is $t = t_\text{KH}/7$, a pure number times the same combination, as it must be; the small factor reflects that, at constant temperature, the star was more luminous in the past and spent its energy faster. Dimensionally, $GM^2/R$ is an energy and dividing by a power gives a time. As a limiting case, for $R \to \infty$ the age goes to zero, so the contraction starts at a finite time, and for a hotter photosphere the same radius is reached sooner, as $T_\text{eff}^{-4}$.

## Common misconceptions

A pre-main-sequence star is not powered by fusion, apart from brief burning of the small amount of deuterium it contains; its luminosity on the Hayashi track can exceed its later main-sequence luminosity many times over, all of it from contraction. Moving down the track does not mean cooling: the surface temperature stays nearly fixed and the interior gets hotter. Not every star follows both segments. The lowest-mass stars stay largely convective and reach the main sequence almost straight down, while the most massive stars, which contract fast and may still be hidden in their natal cloud, spend little or no time on a Hayashi track. Finally, the shapes and ages in the figure are model results that depend on the assumed opacity and on where the contraction starts; OpenStax stresses that the computed ages of young stars are not well known.

## Place in the wiki

This page picks up where [protostars](protostars.md) end and uses the [Hertzsprung-Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md), the virial theorem of [stellar structure](../../astrophysics/stars/stellar-structure.md) and the contraction energy budget sketched in [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md). The low-mass stars seen on these tracks are described on the page on *T Tauri stars*, objects that never reach hydrogen burning on the page on *brown dwarfs*, and the end point on the page on *the zero-age main sequence and main-sequence lifetimes*.
