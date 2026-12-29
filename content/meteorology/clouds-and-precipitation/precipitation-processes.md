---
id: meteorology/clouds-and-precipitation/precipitation-processes
title: Precipitation processes
summary: How a cloud of tiny droplets turns into rain or snow, through collision and coalescence in warm clouds and the ice-crystal process in cold ones, and how the resulting drop sizes are described.
prerequisites: [geophysics/atmosphere-and-ocean/cloud-physics]
tags: [meteorology, precipitation, cloud-microphysics, rain, snow]
aliases: [processi di precipitazione, formazione della pioggia]
references:
  - title: "Precipitation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Precipitation
    license: CC-BY-SA-4.0
    note: Checked collision and coalescence aided by turbulence, the Wegener-Bergeron-Findeisen growth of crystals to hundreds of micrometres, breakup of large drops and their oblate, non-teardrop shape.
  - title: "Drop size distribution from laboratory experiments based on single-drop fragmentation and comparison with aerial in-situ measurements"
    author: Chakraborty, Ade, Devsoth et al.
    url: https://arxiv.org/abs/2501.16686
    license: CC-BY-4.0
    note: Checked the Marshall and Palmer steady-rain values n0 = 0.08 cm^-4 (8000 per m3 per mm) and slope 41 R^-0.21 per cm (4.1 per mm).
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A typical cloud droplet has a radius of about ten micrometres and falls at around a centimetre per second, so slowly that the gentlest updraught holds it up. A raindrop of one millimetre radius holds the water of a million such droplets. Precipitation is the story of how a cloud manages that million-fold merger in half an hour or so, when condensation alone would need weeks. Nature has two routes. In *warm* clouds, entirely above freezing, a few larger drops fall through the crowd and swallow the droplets they hit. In *cold* clouds, ice crystals appear among supercooled droplets, grow at their expense and fall out as snow, which may melt into rain on the way down. The [cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md) page derives the growth laws for a single drop or crystal; this page follows a whole population of them to the ground.

## Why condensation is not enough

Condensation growth obeys $r\,\dd r/\dd t = Gs$, with $s$ the supersaturation and $G$ a constant of order $10^{-10}\unit{m^2/s}$. The rate $\dd r/\dd t$ falls as $1/r$, so big drops grow slowest. A second effect matters even more for the population: all droplets in a rising parcel see the same supersaturation, so their radii squared all increase by the same amount $2Gst$. A spread of sizes at cloud base therefore *narrows* in radius as the parcel rises. A cloud born on many condensation nuclei becomes a dense fog of nearly identical droplets, which fall at nearly identical speeds and rarely meet. Rain needs the symmetry broken: some drops must become much larger than their neighbours.

## Warm rain: collision, coalescence and breakup

A drop of radius $R$ falling at speed $V(R)$ relative to droplets of radius $r$ and speed $v(r)$ sweeps a cylinder of cross-section $\pi(R+r)^2$. Not every droplet in that cylinder is struck, because small droplets follow the air that is pushed aside, and not every hit sticks, because a thin film of air can make drops bounce. The product of these two fractions is the *collection efficiency* $E(R,r)$, and the rate at which the collector gains mass is

$$
\frac{\dd M}{\dd t} = E\,\pi (R+r)^2\,\bigl[V(R)-v(r)\bigr]\,w ,
$$

where $w$ is the mass of cloud water per unit volume. For $R \gg r$ this reduces to the continuous-collection law of the cloud-physics page. The efficiency is tiny when both drops are below roughly ten micrometres and rises steeply above, which is why the first step, the *autoconversion* of cloud droplets into small drizzle drops, is the slow one. Once a few drops reach a few tens of micrometres they run away: their fall speed grows with size, so their growth rate grows too.

Two things help the first step. Clouds over the ocean usually form on fewer condensation nuclei, including large sea-salt particles, so the same water is shared among fewer droplets that are larger on average, and such maritime clouds rain readily even when they are warm. Continental clouds, with many more nuclei, have more and smaller droplets and often need ice to precipitate. Turbulence and the random order in which collisions happen also widen the spectrum: treating collection as continuous underestimates the speed of the lucky few, and models instead solve the *stochastic collection equation* for the whole size distribution.

Growth does not continue forever. As a drop grows past a couple of millimetres, aerodynamic pressure flattens its underside, and large drops are torn apart by the airflow or shattered by collisions into a spray of smaller drops. Breakup balances coalescence, and the drop sizes at the ground settle into a broad distribution that falls off steeply at large diameters.

## Cold clouds: deposition, aggregation and riming

Below $0\unit{^\circ C}$ a cloud can hold supercooled droplets and ice crystals side by side. Because the saturation vapour pressure over ice is lower than over water, air at water saturation is supersaturated with respect to ice by about $10\%$ at $-10\unit{^\circ C}$ and by some $16\%$ at $-15\unit{^\circ C}$. The crystals grow by vapour deposition, the vapour pressure drops below water saturation and the droplets evaporate. This **Wegener–Bergeron–Findeisen process** turns a stable cloud of droplets into an unstable mixture in which ice wins. The difference between the two saturation pressures, which drives the vapour from droplets to crystals, is largest near $-12\unit{^\circ C}$, at about $27\unit{Pa}$, so the process is most vigorous in the range from roughly $-10$ to $-20\unit{^\circ C}$.

Deposition alone grows crystals to hundreds of micrometres, large enough to fall, but growth by diffusion slows as the crystal grows, just as it does for droplets. Two collection processes then take over. In **aggregation** crystals stick together into snowflakes, most readily near $0\unit{^\circ C}$, where their surfaces are slightly sticky, and with branched dendrites that interlock. In **riming** a falling crystal collects supercooled droplets, which freeze on contact; heavy riming makes the soft pellets called graupel, and in strong updraughts the same process builds hail. Whether the result arrives as snow, rain, sleet or freezing rain depends on the temperature of the air it falls through, the subject of *precipitation types*. In middle latitudes much of the rain that reaches the ground began as snow aloft and melted below the freezing level.

## Measuring the result: the drop size distribution

Rain gauges measure the rate $R$, the depth of water per unit time; disdrometers count drops by size, and radars infer both from the backscattered power. For ordinary stratiform rain, Marshall and Palmer found that the number of drops per unit volume per unit diameter interval is close to exponential:

$$
N(D) = N_0\,e^{-\Lambda D},\qquad N_0 = 8000\unit{m^{-3}\,mm^{-1}},\qquad \Lambda = 4.1\,R^{-0.21}\unit{mm^{-1}}
$$

with $R$ in millimetres per hour. Heavier rain has a smaller $\Lambda$, a flatter spectrum and more large drops, as the figure shows. The moments of the exponential are simple. The total number of drops is $\int_0^\infty N\,\dd D = N_0/\Lambda$, and the liquid water content is

$$
W = \rho_w\int_0^\infty \frac{\pi D^3}{6}N_0e^{-\Lambda D}\,\dd D = \rho_w\frac{\pi}{6}N_0\frac{3!}{\Lambda^4} = \frac{\pi\rho_wN_0}{\Lambda^4},
$$

using $\int_0^\infty D^3e^{-\Lambda D}\dd D = 6/\Lambda^4$. Half the water is in drops larger than the median volume diameter $D_0 \approx 3.67/\Lambda$.

![Marshall-Palmer raindrop spectra for rain rates of 1, 5 and 25 mm per hour on a logarithmic number axis, where each exponential is a straight line from the same intercept; heavier rain has a shallower line and so many more large drops.](../../../figures/meteorology/clouds-and-precipitation/marshall-palmer-spectra.svg)

## Worked example: moderate rain

Take $R = 5\unit{mm/h}$. Then $\Lambda = 4.1\times5^{-0.21} = 2.92\unit{mm^{-1}}$. The number of drops is $N_0/\Lambda = 8000/2.92 \approx 2700$ per cubic metre, the mean diameter $1/\Lambda = 0.34\unit{mm}$ and the median volume diameter $3.67/2.92 = 1.26\unit{mm}$: most drops are small, but most water is in the millimetre-sized ones.

The liquid water content is $W = \pi\times(10^3\unit{kg/m^3})\times(8000\unit{m^{-3}\,mm^{-1}})/(2.92\unit{mm^{-1}})^4$. With $\Lambda^4 = 73.1\unit{mm^{-4}}$, $\pi\times8000/73.1 = 344\unit{mm^3/m^3}$, that is $3.44\times10^{-7}$ of the volume, so $W = 0.34\unit{g/m^3}$.

The rain rate is the downward mass flux, $\rho_w R = 10^3\times5\times10^{-3}/3600 = 1.39\times10^{-3}\unit{kg\,m^{-2}\,s^{-1}}$. Dividing by $W$ gives the mass-weighted mean fall speed, $1.39\times10^{-3}/3.44\times10^{-4} = 4.0\unit{m/s}$.

## Checks

The fall speed of $4\unit{m/s}$ is a consistency test, because the Marshall–Palmer law was fitted to drop counts, not to fall speeds. Measured terminal speeds of drops with diameters near $1.3\unit{mm}$ are indeed a few metres per second, between the centimetre per second of cloud droplets and the roughly $7\unit{m/s}$ of drops two millimetres across given on the cloud-physics page. Dimensionally, $N_0/\Lambda^4$ has units $\mathrm{m^{-3}\,mm^{-1}\cdot mm^4} = \mathrm{mm^3/m^3}$, a volume fraction, as $W/\rho_w$ must be. As $R \to 0$, $\Lambda \to \infty$ and both the number and size of drops go to zero. The exponential fit fails at the smallest diameters, where real spectra have fewer drops than it predicts, and in convective showers, which are better described with a different intercept or a gamma distribution.

## Common misconceptions

Raindrops are not tear-shaped: small ones are spheres, and larger ones become oblate, flattened on the side facing the airflow beneath them. Clouds do not rain because they become "full"; a cloud may hold a lot of water and never precipitate if its droplets are too uniform and too warm for ice. The Bergeron process does not need the cloud to be below the homogeneous freezing point; it needs ice-nucleating particles or splinters, and it operates between $0$ and about $-38\unit{^\circ C}$ only where ice and supercooled water coexist. Finally, rain in the tropics is not all warm rain, nor is rain in middle latitudes all from ice: both processes act in both regions, often in the same cloud.

## Where this leads

The page builds on single-particle growth from [cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md) and on the lifting described in [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md). The temperature profile below cloud base decides the form in which precipitation arrives, the topic of *precipitation types*; forced ascent over hills feeds both processes in *orographic precipitation*; and the drop size distribution is what *weather radar* measures when it converts reflectivity into a rain rate.
