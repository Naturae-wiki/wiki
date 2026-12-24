---
id: cosmology/homogeneous-universe/olbers-paradox
title: "Olbers' paradox"
summary: "Why the night sky is dark although an infinite, static universe uniformly filled with stars would be as bright as a stellar surface, and how the finite age of the universe and cosmological redshift resolve it."
prerequisites: [cosmology/homogeneous-universe/cosmological-principle]
tags: [cosmology, olbers-paradox, dark-night-sky, age-of-the-universe, redshift]
aliases: [paradosso di Olbers, paradosso del cielo notturno, paradosso del cielo buio]
references:
  - title: "Olbers's paradox"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Olbers%27s_paradox"
    license: "CC-BY-SA-4.0"
    note: "Statement, shell argument, history (Digges, Kepler, Halley, de Chéseaux, Olbers, Poe, Kelvin), why absorption fails, finite age and redshift, hierarchical models."
  - title: "Tolman surface brightness test"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tolman_surface_brightness_test"
    license: "CC-BY-SA-4.0"
    note: "Surface brightness constant with distance in a static universe and falling as the fourth power of 1+z in an expanding one; origin of the factors."
  - title: "Cosmic microwave background"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cosmic_microwave_background"
    license: "CC-BY-SA-4.0"
    note: "Present temperature 2.7255 K, temperature of about 3000 K at decoupling, redshift of about 1100."
  - title: "Observable universe"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Observable_universe"
    license: "CC-BY-SA-4.0"
    note: "Age 13.787 billion years, decoupling redshift 1091.64, comoving volume and estimated number of stars (for the order of magnitude of the star density)."
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
---
Stand in a large forest and look horizontally: in every direction the view ends on a tree trunk. If the universe were an endless, unchanging forest of stars, every line of sight would likewise end on the surface of a star, and the whole sky, day and night, would blaze like the disc of the Sun. It does not. **Olbers' paradox** is the contradiction between the dark night sky and the picture of an infinite, eternal, static universe uniformly filled with stars. The darkness of the night is therefore a cosmological observation, one that can be made without a telescope, and it tells us that at least one of those assumptions is false. The main culprit is "eternal": the universe has a finite age, so the light of most stars has not had time to reach us. Cosmological redshift dims what does arrive still further.

## Statement

Assume that

1. space is infinite and, following the [cosmological principle](cosmological-principle.md), uniformly filled with stars of number density $n$ ($\mathrm{m^{-3}}$), each of luminosity $L$ ($\mathrm{W}$) and radius $R$ ($\mathrm{m}$);
2. the universe is static: stars are on average at rest and distances do not change;
3. the universe is infinitely old and the stars have always been shining;
4. light travels in straight lines and its flux falls with the inverse square of the distance.

Then every point of the sky has the surface brightness of a stellar surface. The observed night sky is darker than that by many orders of magnitude.

The puzzle is named after Heinrich Olbers, who described it in 1823, but it is older: Thomas Digges and Johannes Kepler (1610) had already met it, and it took its mature form in the work of Edmond Halley (1720) and Jean-Philippe Loys de Chéseaux (1744).

## Derivation

**Shells.** Divide space into concentric spherical shells centred on the observer. The shell of radius $r$ and thickness $\dd r$ has volume $4\pi r^2\,\dd r$ and holds $4\pi r^2 n\,\dd r$ stars. Each sends the observer a flux $L/(4\pi r^2)$, so the shell contributes

$$
\dd F = 4\pi r^2 n\,\dd r \cdot \frac{L}{4\pi r^2} = nL\,\dd r ,
$$

independent of $r$: the number of stars grows as $r^2$ exactly as fast as the flux of each falls. This is the left panel of the figure. Adding shells out to radius $r_\text{max}$ gives $F = nL\,r_\text{max}$, which grows without limit as $r_\text{max}\to\infty$.

**Blocking.** The flux does not really become infinite, because stars are not points: near stars hide the ones behind them. Seen from the observer each star blocks an area $\sigma = \pi R^2$. A line of sight of length $r$ sweeps a thin tube; it is intercepted if a star centre lies within the tube of cross-section $\sigma$. In a step $\dd r$ the probability of interception is $n\sigma\,\dd r$, so the probability $P(r)$ that the line of sight is still free after a distance $r$ obeys

$$
\frac{\dd P}{\dd r} = -n\sigma P \quad\Longrightarrow\quad P(r) = e^{-r/\lambda}, \qquad \lambda = \frac{1}{n\sigma} = \frac{1}{n\pi R^2} .
$$

The length $\lambda$ is the [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md) of a line of sight, the same quantity that describes a molecule in a gas. The fraction of the sky covered by stellar discs out to distance $r$ is

$$
f(r) = 1 - e^{-r/\lambda} .
$$

Only unblocked stars contribute to the flux, so the shell contribution becomes $nL\,e^{-r/\lambda}\,\dd r$ and

$$
F(r_\text{max}) = \int_0^{r_\text{max}} nL\,e^{-r/\lambda}\,\dd r = nL\lambda\left(1 - e^{-r_\text{max}/\lambda}\right) = \frac{L}{\pi R^2}\, f(r_\text{max}) .
$$

**The paradox.** For $r_\text{max}\to\infty$, $f \to 1$ and $F \to L/(\pi R^2)$. The star density $n$ has dropped out: however sparse the stars, the sky is completely covered. The limiting flux is four times the flux $L/(4\pi R^2)$ that leaves the surface of a star, which is exactly what an observer receives when surrounded on all sides by a surface of that brightness (the flux here is summed over all directions without the projection factor of a flat detector). In a static universe the surface brightness of an object does not depend on its distance: a star twice as far delivers a quarter of the flux from a quarter of the solid angle. A sky tiled with stellar discs is as bright as a stellar disc.

**Checks.** *Dimensions:* $[n\sigma] = [L]^{-3}[L]^{2} = [L]^{-1}$, so $\lambda$ is a length. *Small distances:* for $r_\text{max} \ll \lambda$, $1 - e^{-r_\text{max}/\lambda} \approx r_\text{max}/\lambda$ and $F \approx nL\,r_\text{max}$, the shell result without blocking. *Large distances:* $F$ saturates, as it must, at a finite value.

![Left: two shells of equal thickness around the observer (square). The shell at radius $2r$ holds four times as many stars as the shell at radius $r$, each delivering a quarter of the flux, so the two shells send the same light. Right: fraction of the sky covered by stellar discs out to distance $r$, in units of the mean free path $\lambda$ of a line of sight, on logarithmic axes. The sky is fully covered only for $r \gtrsim \lambda$. The marked point is $r = ct_0$, the distance light travels in the age of the universe, for Sun-like stars at a density of $10^9$ per cubic megaparsec.](../../../figures/cosmology/homogeneous-universe/olbers-sky-coverage.svg)

## Why absorption does not help

A natural escape is to fill space with dust or gas that absorbs the light of distant stars. It fails on energy grounds. In an eternal static universe the absorbing matter keeps taking in energy; it heats up until it radiates as much as it absorbs, and from then on it glows as brightly as the stars it hides. Absorption changes where the light comes from, not how much arrives.

## Resolution: a finite age

Light travels at the finite speed $c = 2.998\times10^{8}\unit{m/s}$. If the stars have been shining only for a time $t_0$, light can have reached us only from distances up to about $r_\text{max} = ct_0$, and the sky is covered only to the fraction $f(ct_0)$. Everything depends on how $ct_0$ compares with $\lambda$.

**Worked example.** Take Sun-like stars, $R = 6.957\times10^{8}\unit{m}$ and $L = 3.828\times10^{26}\unit{W}$, with a mean density of $10^{9}$ stars per cubic megaparsec. This is an illustrative round value: estimates of the number of stars in the observable universe, $10^{22}$ to $10^{24}$ in a volume of about $1.2\times10^{13}\unit{Mpc^3}$, correspond to $10^{9}$ to $10^{11}$ stars per $\mathrm{Mpc^3}$, most of them fainter than the Sun.

- Density: $1\unit{Mpc} = 3.086\times10^{22}\unit{m}$, so $n = 10^{9} / (3.086\times10^{22}\unit{m})^3 = 3.40\times10^{-59}\unit{m^{-3}}$.
- Cross-section: $\sigma = \pi R^2 = 1.52\times10^{18}\unit{m^2}$.
- Mean free path: $\lambda = 1/(n\sigma) = 1.93\times10^{40}\unit{m} \approx 6.3\times10^{17}\unit{Mpc}$. Light needs $\lambda/c \approx 2\times10^{24}$ years to cover it.
- Age of the universe: $t_0 = 13.8\times10^{9}$ years $= 4.36\times10^{17}\unit{s}$, so $ct_0 = 1.31\times10^{26}\unit{m}$.
- Covered fraction: $f \approx ct_0/\lambda = 1.31\times10^{26} / 1.93\times10^{40} \approx 7\times10^{-15}$.

Stars cover less than one part in $10^{14}$ of the sky, and the sky is darker than a stellar surface by that factor. The corresponding flux is $F = nL\,ct_0 = 3.40\times10^{-59} \times 3.828\times10^{26} \times 1.31\times10^{26} \approx 1.7\times10^{-6}\unit{W/m^2}$, about $10^{-9}$ of the $1361\unit{W/m^2}$ we receive from the Sun. For the sky to be bright the stars would have to shine for some $10^{24}$ years, about $10^{14}$ times the present age of the universe; stars do not have the fuel for it. This is in essence the quantitative resolution given by Lord Kelvin in 1901, and anticipated in words by Edgar Allan Poe in 1848.

Note that the universe need not be finite in extent. Space may be infinite and full of stars; what matters is that only a finite part of it, the part within about $ct_0$, has had time to send us light.

## Resolution: redshift

The universe is not static either. Distances grow in proportion to the scale factor $a(t)$, and light emitted at time $t_\text{e}$ arrives with its wavelength stretched by the same factor as space:

$$
1 + z = \frac{\lambda_\text{observed}}{\lambda_\text{emitted}} = \frac{a(t_0)}{a(t_\text{e})} ,
$$

which defines the **redshift** $z$. Expansion breaks assumption 2, and with it the rule that surface brightness is independent of distance. Each photon arrives with its energy reduced by $1+z$; photons emitted one per second arrive one per $(1+z)$ seconds; and the source subtends a solid angle larger by $(1+z)^2$ than a static geometry would give, which spreads the light further. Altogether the surface brightness of a distant source is reduced by

$$
\frac{I_\text{observed}}{I_\text{emitted}} = \frac{1}{(1+z)^4} .
$$

**The sky that is covered.** Expansion also means the universe was once dense and hot. Look far enough in any direction and the line of sight does end on a glowing opaque surface: the hot gas of the early universe, at the moment it became transparent, when its temperature was about $3000\unit{K}$, comparable to the surface of a cool star. In this sense Olbers' sky exists. We see that surface at $z \approx 1090$, so its brightness is reduced by $(1+z)^4 \approx 1.4\times10^{12}$. A black body of temperature $T$ has brightness $\propto T^4$ ([Stefan–Boltzmann law](../../thermodynamics/temperature-and-heat/thermal-radiation.md)), so the radiation should look like that of a black body at

$$
T_0 = \frac{T}{1+z} \approx \frac{3000\unit{K}}{1091} \approx 2.7\unit{K} ,
$$

and this is the cosmic microwave background, measured at $2.7255\unit{K}$. The sky is uniformly "bright", but in microwaves, far outside the range of our eyes. **Limiting case:** for $z \to 0$ the factor $(1+z)^{-4} \to 1$ and the static result, brightness independent of distance, is recovered.

For starlight the two effects have different weights. The finite age alone gives the factor $\sim10^{-14}$ computed above; redshift reduces the light of the distant galaxies further, but it is not needed to make the night dark. For the primordial glow it is the other way round: there redshift does all the work.

## Common mistakes

- **"Distant stars are too faint to matter."** Each is faint, but their number grows as $r^2$; that compensation is the whole point of the shell argument.
- **"Dust blocks the light."** In an eternal universe the dust would heat up and glow (see above).
- **"The sky is dark because the universe is finite in size."** A finite age is enough, and it is the relevant fact; the argument says nothing about the total extent of space.
- **"Expansion is the reason the sky is dark."** For starlight, a static universe of the same age and star density would also have a dark sky. Redshift is decisive only for the radiation of the early universe.
- **Confusing flux and surface brightness.** The flux of one star falls as $1/r^2$; its surface brightness (flux per unit solid angle) does not fall at all in a static space. The paradox is about surface brightness.

## Connections and limits

The paradox rests on the uniform distribution of stars supplied by the [cosmological principle](cosmological-principle.md), which also introduces the scale factor $a(t)$ used here. One historical way out kept the universe eternal and gave up uniformity instead: in a hierarchical arrangement (stars in clusters, clusters in larger clusters, and so on without end, as in the model of Charlier, 1908) the mean density falls with the size of the region considered and the shell sum converges. Observed large-scale homogeneity excludes this route.

The model above treats stars as identical, eternal within $t_0$ and uniformly spread, and uses $r_\text{max} = ct_0$ as if space were static. A full treatment uses the expanding geometry of the *FLRW metric*, in which the relations among distance, light-travel time and redshift are derived, and sums the light of galaxies over their history. The scale of apparent brightness used by astronomers to quote how dark the sky is belongs to the page on *magnitudes*.
