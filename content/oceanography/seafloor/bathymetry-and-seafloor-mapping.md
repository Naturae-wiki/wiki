---
id: oceanography/seafloor/bathymetry-and-seafloor-mapping
title: "Bathymetry and seafloor mapping"
summary: "From lead lines to echo sounders, multibeam sonar and satellite-derived gravity, and what seafloor maps reveal."
prerequisites: [oceanography/seafloor/ocean-basins]
tags: [oceanography, bathymetry, echo-sounding, multibeam-sonar, satellite-gravity]
aliases: [batimetria, ecoscandaglio multifascio, mappatura dei fondali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bathymetry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bathymetry"
    license: "CC-BY-SA-4.0"
    note: "History from sounding lines to multibeam, beams and swath angles, green-laser lidar, sea level higher over seafloor mountains, area by depth range."
  - title: "Echo sounding"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Echo_sounding"
    license: "CC-BY-SA-4.0"
    note: "Half the travel time multiplied by the sound speed, about 1.5 km/s; footprint formula; need to measure the sound speed for accurate work."
  - title: "General Bathymetric Chart of the Oceans"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/General_Bathymetric_Chart_of_the_Oceans"
    license: "CC-BY-SA-4.0"
    note: "Grids combining soundings with satellite gravity, 15 arc-second spacing in 2019, 6% mapped at the start of Seabed 2030, 27.3% as of June 2025."
  - title: "Seamount"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Seamount"
    license: "CC-BY-SA-4.0"
    note: "Satellite altimetry recognises features of about 1500 m or larger; Muirfield Seamount struck by a ship in 1973."
  - title: "Abyssal plain"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Abyssal_plain"
    license: "CC-BY-SA-4.0"
    note: "Meteor expedition 1925-27, first abyssal plain described in 1947, 2009 multibeam depth of the Challenger Deep and its 0.2% accuracy."
---
Land can be photographed from above. The deep seafloor cannot: light and radio waves are absorbed long before they reach it. **Bathymetry**, the measurement of the depth of water, therefore needs another messenger. Sound is one, because it crosses kilometres of water and comes back. Gravity is another, because a mountain on the bottom pulls on the sea above it and shapes its surface.

The two complement each other. Sound gives sharp maps, but only under a ship, and ships are slow. Gravity is sensed by satellites over nearly the whole ocean, but gives a blurred picture. Over most of the ocean, global maps still rely on the second.

## Lines and weights

For most of history depth was measured by touching the bottom, first with poles, then with a weighted rope. In the 1870s HMS *Challenger* used lines and winches to reach great depths. Each sounding was a single point. The line had to be nearly vertical, although currents and the drift of the ship bent it, and a deep measurement took hours. An expedition of years could return only some hundreds of deep soundings, from which the broad shapes could be guessed, but not a plain or a ridge crest in detail.

## Echo sounding

An echo sounder sends a pulse of sound downwards and times its return. If the sound speed $c(z)$ varies with depth, a pulse travelling vertically takes a time $2\,\dd z/c$ for each layer, down and up, so

$$
t = 2\int_0^d\frac{\dd z}{c(z)} = \frac{2d}{\bar c}, \qquad d = \frac{\bar c\,t}{2},
$$

where $\bar c$ is the harmonic mean of the speed over the column, about $1500\unit{m/s}$ (see [sound in the ocean](../seawater/sound-in-the-ocean.md)). For $d = 4000\unit{m}$ the echo returns after $2\times4000/1500 = 5.3\unit{s}$, instead of hours.

Two limits follow. The first is the speed: since $d\propto\bar c$, an error of $1\%$ in $\bar c$ is an error of $1\%$ in depth, $40\unit{m}$ here. Accurate surveys measure temperature, salinity and pressure, or lower a sound-speed probe. The second is the **footprint**. A beam of full angular width $\alpha$ covers a circle of diameter

$$
D = 2d\tan\frac{\alpha}{2},
$$

$70\unit{m}$ for a $1°$ beam at $4000\unit{m}$. The first echo comes from the nearest point in the circle, so a wide beam smooths valleys and makes peaks look broader than they are.

Echo sounders spread in the 1920s and 1930s. The German *Meteor* expedition of 1925–27 crossed the Atlantic with one. Precision improved until, in 1947, a continuously recording instrument allowed the first abyssal plain to be described. Marie Tharp and Bruce Heezen turned profiles like these into physiographic maps of the ocean floor from 1957 on.

## Multibeam sonar

A single-beam sounder leaves gaps between ship tracks. A **multibeam echo sounder** measures many directions at once. One array transmits a fan of sound, narrow along the track and wide across it; a second array, perpendicular to the first, listens in many separate directions by adding the signals of its elements with suitable delays. Each ping yields a whole line of depths, typically with $256$ beams over a fan of $90°$ to $170°$.

For a beam at angle $\theta$ from the vertical, in water of uniform sound speed, the slant range $r = ct/2$ gives

$$
d = r\cos\theta, \qquad y = r\sin\theta ,
$$

with $y$ the distance to the side. Over a flat bottom a fan of total angle $\Theta$ covers the **swath** width

$$
W = 2d\tan\frac{\Theta}{2} .
$$

The outer beams are delicate. At fixed $r$, a small error $\delta\theta$ changes the depth by $\delta d = -d\tan\theta\,\delta\theta$. An uncorrected roll of $1°$ ($0.0175\unit{rad}$) gives $120\unit{m}$ of error at $\theta = 60°$ and $d = 4000\unit{m}$, against less than a metre straight down. The ship's roll, pitch and heave must therefore be recorded with every ping. In addition, rays bend where $c$ changes with depth, and an incorrect sound-speed profile makes a flat bottom look curved like a smile or a frown.

**Worked example: how long would it take?** Take a ship at $5\unit{m/s}$ (about $10$ knots) with $\Theta = 120°$. At $d = 4\unit{km}$, $W = 2\times4\times\tan60° = 13.9\unit{km}$, and the area covered is

$$
Wv = 13.9\unit{km}\times0.005\unit{km/s} = 0.069\unit{km^2/s} \approx 6000\unit{km^2/day},
$$

or $2.2\times10^6\unit{km^2}$ a year. The seafloor deeper than $1000\unit{m}$ covers $3.2\times10^8\unit{km^2}$, so it needs about $150$ ship-years without overlap, ports or storms. In $100\unit{m}$ of water the swath shrinks to $0.35\unit{km}$, and the shallowest $2.6\times10^7\unit{km^2}$ (depths under $200\unit{m}$) take some $480$ ship-years. This shallow water has one-twelfth of the area of the deep part and costs three times the effort. There, in clear water, aircraft and satellites help: green laser light reflects from both the surface and the bottom.

![Left: geometry of a multibeam sounder in water 4 km deep with a fan of 120 degrees; the swath is 13.9 km wide. Right: gravity at the sea surface produced by a sinusoidal seafloor relief of amplitude 1 km, against its wavelength, for two water depths; short wavelengths fade.](../../../figures/oceanography/seafloor/multibeam-and-gravity-filter.svg)

## Mapping with gravity

[Satellite altimetry](../observing-and-climate/satellite-altimetry.md) measures the height of the sea surface, which on average follows a level surface of gravity, the geoid. A seamount attracts water towards itself, so the sea stands slightly *higher* above it, not lower.

How much? Let the seafloor at mean depth $d$ have a relief $h\cos kx$ of wavelength $\lambda = 2\pi/k$, small compared with $d$ and not compensated at depth. Rock of density $\rho_r$ replaces water, so the relief acts as a sheet of mass per unit area $\sigma = (\rho_r - \rho_w)h\cos kx$. Above the sheet the gravitational potential obeys Laplace's equation. A solution varying as $\cos kx$ and vanishing far away must decay as $e^{-kz}$, with $z$ the height above the sheet. By Gauss's law the vertical field at the sheet itself is $2\pi G\sigma$, as for the slab in [gravimetry](../../geophysics/solid-earth/gravimetry.md). At the sea surface, $z = d$,

$$
\delta g = 2\pi G(\rho_r - \rho_w)\,h\,e^{-kd}\cos kx, \qquad \delta N = \frac{\delta g}{g\,k} .
$$

The second relation holds because a potential varying as $e^{-kz}$ is its field divided by $k$, and the level surface rises by potential over $g$.

**Example.** Take $\rho_r - \rho_w = 1770\unit{kg/m^3}$, $h = 1\unit{km}$, $d = 4\unit{km}$. The factor $2\pi G(\rho_r-\rho_w)h$ is $74\unit{mGal}$. For $\lambda = 25\unit{km}$ the exponential is $0.37$: $\delta g = 27\unit{mGal}$ and $\delta N = 11\unit{cm}$. For $\lambda = 10\unit{km}$ it is $0.081$: $6\unit{mGal}$ and $1\unit{cm}$. The signal has almost vanished, even though the hills are just as high.

*Check.* For very long waves $e^{-kd}\to1$ and the slab formula returns. In reality isostatic compensation then cancels most of the signal, so gravity predicts depth best in a middle band, from roughly ten to a few hundred kilometres. This fits experience: satellites recognise seamounts of about $1500\unit{m}$ or more, and miss the many smaller ones.

## What has been mapped

Global grids such as GEBCO combine the two methods: soundings where they exist, and interpolation guided by gravity in between. A spacing of $15$ arc-seconds, about $460\unit{m}$ at the equator, is the spacing of the grid points and not the resolution of the data. As of June 2025 the Seabed 2030 project counted $27.3\%$ of the seafloor as mapped to modern standards, against $6\%$ at its start. The gaps matter in practice: Muirfield Seamount is named after the ship that struck it in 1973.

Maps have changed ideas as well. They showed a continuous ridge system, long [fracture zones](deep-seafloor-features.md), trenches along the margins and canyons cut in the [continental slope](continental-margins.md): the relief from which [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md) was read. Depth also steers currents and the speed of [tsunamis](../waves-and-tides/tsunamis.md).

## Common mistakes

- **Forgetting the factor two.** The echo travels down and up.
- **Reading a smooth map as a smooth bottom.** Where no ship has passed, the map is smooth because gravity cannot see small features.
- **Quoting depths too precisely.** A 2009 sonar survey gave $10\,971\unit{m}$ for the Challenger Deep with an accuracy of $0.2\%$, that is $\pm22\unit{m}$; other measurements differ by some tens of metres.
