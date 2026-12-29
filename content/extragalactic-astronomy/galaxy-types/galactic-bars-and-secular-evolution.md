---
id: extragalactic-astronomy/galaxy-types/galactic-bars-and-secular-evolution
title: Galactic bars and secular evolution
summary: How bars form in discs, exchange angular momentum with stars, gas and dark matter, and slowly build central discs and pseudobulges over billions of years.
prerequisites: [extragalactic-astronomy/galaxy-types/spiral-arms-and-density-waves]
tags: [extragalactic-astronomy, galaxies, stellar-dynamics, secular-evolution]
aliases: [barre galattiche, evoluzione secolare delle galassie, galassie a spirale barrate]
references:
  - title: "The Dependency of Bar Formation Timescale on Disk Mass Fraction, Toomre Q, and Scale Height"
    author: Bin-Hui Chen and Juntai Shen
    url: https://arxiv.org/abs/2510.13152
    license: CC-BY-4.0
    note: Checked the swing-amplification picture, the relation between formation time and disc mass fraction, and the effect of hot or thick discs.
  - title: "Bar ages derived for the first time in nearby galaxies: Insights on secular evolution from the TIMER sample"
    author: Camila de Sá-Freitas et al.
    url: https://arxiv.org/abs/2503.20864
    license: CC-BY-4.0
    note: Checked bar ages, nuclear discs as the product of bar-driven inflow, trends with bar age and local bar fractions.
  - title: "The evolution of the bar fraction and bar lengths in the last 12 billion years"
    author: Zoe A. Le Conte et al.
    url: https://arxiv.org/abs/2510.07407
    license: CC-BY-4.0
    note: Checked bar fractions at redshift 1 to 4, local fractions with and without weak bars, and the growth of a slowing bar.
  - title: "The epoch of the Milky Way's bar formation: dynamical modelling of Mira variables in the nuclear stellar disc"
    author: Jason L. Sanders et al.
    url: https://arxiv.org/abs/2311.00035
    license: CC-BY-4.0
    note: Checked the age of the Milky Way's nuclear disc and bar, buckling and resonant thickening, and friction on the halo.
  - title: "A differentiable hydrodynamical approach to the Milky Way bar pattern speed with CO longitude-velocity data"
    author: Junichi Baba and Kohei Hattori
    url: https://arxiv.org/abs/2607.12146
    license: CC-BY-4.0
    note: Checked the range of 30 to 40 km/s per kpc for the pattern speed of the Milky Way's bar and the response of gas to it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In many disc galaxies the arms do not start at the centre. They start at the ends of a straight, bright **bar** of stars that crosses the middle and turns as one pattern. A bar is more than a decoration. An axisymmetric galaxy has no handle by which one part can twist another. A bar is such a handle: its gravity pulls sideways on everything that moves at a different rate, and so it moves angular momentum around the galaxy. The result is **secular evolution**, a slow rearrangement driven from inside. It takes many rotations, unlike a merger, which can remake a galaxy within a few crossing times.

## How common, how old

About a third of nearby disc galaxies have a clear bar, and about two thirds if weak bars are counted, especially in infrared light, which shows the old stars. The Milky Way has one. Fractions fall with distance: in images from the James Webb Space Telescope bars were recognised in $16$ percent of disc galaxies at redshifts between 1 and 2, and in $7$ percent between 3 and 4. Part of the decline may be real and part due to short or faint bars being missed. Either way, some bars already existed more than 11 billion years ago.

## How a disc grows a bar

The [spiral arms](spiral-arms-and-density-waves.md) page explains swing amplification: a leading wave is sheared into a trailing one and strengthened by self-gravity on the way. If trailing waves that travel inwards pass through the centre, or are reflected, they come out as leading waves and are amplified again. This feedback loop makes a two-armed disturbance grow exponentially until it is no longer a small wave but a bar.

Two properties decide how fast. The disc must be *cold*, with small random speeds, and it must be *heavy*, meaning that its own gravity matters compared with that of the dark halo. Let $f$ be the share of the disc in the squared circular speed at $2.2$ scale lengths. Simulations of isolated galaxies by Michiko Fujii and collaborators are summarised by

$$
t_\text{bar} \approx 0.146\,e^{1.38/f}\ \text{billion years}.
$$

For $f = 0.7$ this gives $1.0$ billion years, for $f = 0.5$ it gives $2.3$, and for $f = 0.3$ it gives $14.5$, longer than the age of the universe. This is a fit to simulations with an uncertain exponent, not a law, and later work finds that hotter or thicker discs take longer. It suggests why some discs are unbarred: they may simply not have had time. A passing neighbour can also trigger a bar.

## Orbits that build it, radii that limit it

A bar is a pattern with one angular speed $\Omega_b$, the **pattern speed**. In the frame that turns with it, stars inside the bar follow elongated loops aligned with its long axis. Real stars wander around these closed parent orbits, as epicycles wander around a circle.

![Left: computed closed orbits in a mildly elongated potential turning at 35 km/s per kpc, drawn in the turning frame with the bar along the horizontal axis; all lie inside corotation. Right: angular speed of circular orbits, and the same speed plus and minus half the epicyclic frequency, for a flat rotation curve of 220 km/s. Their crossings with the horizontal line mark the three main resonances.](../../../figures/extragalactic-astronomy/galaxy-types/galactic-bar-orbits-and-resonances.svg)

Three radii organise the disc. At **corotation** the circular angular speed $\Omega(r)$ equals $\Omega_b$. At the inner and outer **Lindblad resonances** a star meets the two-ended bar once per epicyclic oscillation, so that

$$
\Omega_b = \Omega-\frac\kappa2\quad\text{(inner)},\qquad \Omega_b = \Omega+\frac\kappa2\quad\text{(outer)},
$$

where $\kappa$ is the epicyclic frequency from [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md). Just beyond corotation the closed orbits lie across the bar instead of along it. They cannot support it, so a self-consistent bar ends before corotation.

**Worked example: the Milky Way.** Estimates of the pattern speed cluster between $30$ and $40\unit{km\,s^{-1}\,kpc^{-1}}$. Take $35$ and a flat rotation curve with $v = 220\unit{km/s}$, for which $\Omega = v/r$ and $\kappa = \sqrt2\,\Omega$.

- Corotation: $r = v/\Omega_b = 220/35 = 6.3\unit{kpc}$.
- Outer resonance: $r = (1+\tfrac{\sqrt2}2)\times6.3 = 10.7\unit{kpc}$.
- Inner resonance: $r = (1-\tfrac{\sqrt2}2)\times6.3 = 1.8\unit{kpc}$. This is the least reliable value, because the curve is not flat so close to the centre.
- Rotation period: $2\pi/\Omega_b = 2\pi\times978/35 = 176$ million years, since $1\unit{km\,s^{-1}\,kpc^{-1}}$ is one radian in $978$ million years.

With $30$ or $40$ instead of $35$, corotation moves to $7.3$ or $5.5\unit{kpc}$. The Sun, at $8.2\unit{kpc}$, lies outside it in all cases: the bar overtakes us.

## Why a bar gives angular momentum away

In a steadily turning potential $\Phi(r,\varphi-\Omega_bt)$ neither the energy $E$ nor the angular momentum $L$ of a star (both per unit mass) is conserved. The torque is $\dot L = -\partial\Phi/\partial\varphi$. The energy changes because the potential depends on time, $\dot E = \partial\Phi/\partial t$, and since time enters only through $\varphi-\Omega_bt$, we have $\partial\Phi/\partial t = -\Omega_b\,\partial\Phi/\partial\varphi$. Hence

$$
\dot E = \Omega_b\,\dot L .
$$

Now compare with circular orbits. Moving a star from one circular orbit to a neighbouring one with angular momentum larger by $\Delta L$ costs the energy $\Omega\,\Delta L$, because $E = \tfrac12v^2+\Phi$ and $L = rv$ give $\dd E = v\,\dd v+(v^2/r)\,\dd r = \Omega\,\dd L$. The star actually receives $\Omega_b\,\Delta L$. The difference goes into non-circular motion:

$$
\Delta E_\text{random} = (\Omega_b-\Omega)\,\Delta L .
$$

For a star that starts on a circular orbit this must be positive or zero, because the circular orbit has the least energy for its $L$. Inside corotation $\Omega>\Omega_b$, so $\Delta L$ must be negative. Outside, it must be positive. Material inside corotation loses angular momentum, and its orbits become more elongated. Material outside gains it. At corotation stars can shift inwards or outwards without heating, which is one way of mixing stars across a disc.

The dark halo can absorb even more than the outer disc. The bar raises a wake in it that lags behind and pulls back, a form of [dynamical friction](../interactions-and-mergers/dynamical-friction.md). In simulations a bar that loses angular momentum turns more slowly. Then corotation moves outwards, by $v/\Omega_b$ from $6.3$ to $7.3\unit{kpc}$ when the pattern speed drops from $35$ to $30$, more orbits can be captured, and the bar grows longer.

## Gas, nuclear discs and pseudobulges

Gas clouds, unlike stars, cannot pass through each other. Where the elongated flow lines crowd along the leading side of the bar, the gas is shocked, and dust lanes mark the place. This dense gas sits ahead of the bar's long axis, so the bar's gravity pulls it backwards, and it falls inwards. The requirement is severe. With a flat curve $L = rv$, and gas going from $4$ to $0.3\unit{kpc}$ must give up $1-0.3/4 = 92$ percent of its angular momentum. An axisymmetric disc has no fast way to do it.

The gas does not go straight to the central black hole. It usually settles in a ring or disc between about a hundred parsecs and one kiloparsec in size, where it forms stars. The resulting **nuclear disc** is flat, rotates fast, and is younger and richer in heavy elements than the bar around it. Seen in a smooth image it looks like extra light at the centre, a bulge, but it was not made as merger-built bulges are. Such disc-like bulges are called **pseudobulges**. They are often recognised by a nearly exponential profile, with a Sérsic index below about 2 in the language of [surface brightness profiles](surface-brightness-profiles.md), although no single criterion is safe.

A second product comes from the bar itself. Seen edge-on, many bars look like a box or a peanut. Their inner part has thickened, either by a sudden bending instability (*buckling*) or gradually, as stars are lifted by a vertical resonance. The Milky Way's bulge is largely of this kind.

## Dating a bar

The stars of a bar can be older than the bar, because they were already in the disc when it formed. The nuclear disc offers a better clock, since inflow starts soon after the bar appears, in about $10^8$ years according to models. Its oldest stars therefore give the bar's age. In a sample of 20 nearby galaxies ages between 1 and 13 billion years were found, and galaxies with older bars tend to have longer bars, larger nuclear discs and less star formation. For the Milky Way, pulsating Mira stars in the nuclear disc suggest that the bar is at least about 8 billion years old, though other methods have given younger ages.

## Common misreadings

- **"The bar is a rigid rod of fixed stars."** Stars stream through and along it. Only the pattern keeps its shape.
- **"Barred galaxies are a separate species."** A bar is a stage that a massive, cold disc can enter. Strong and weak bars form a continuous range.
- **"Bars feed quasars."** Bars bring gas to the central kiloparsec. The remaining factor of a thousand and more in radius needs other processes, and the link with nuclear activity is debated.
- **"Secular means weak."** The torque is gentle, but it acts over tens of rotations.

## Connections

Bars take the wave physics of [spiral arms](spiral-arms-and-density-waves.md) to its non-linear end. They are also frequent in [lenticular galaxies](lenticular-galaxies.md), and the gas they gather can feed central [starbursts](../interactions-and-mergers/starburst-galaxies.md). *Galaxy evolution and quenching* weighs this internal route against mergers and the environment.
