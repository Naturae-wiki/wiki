---
id: oceanography/circulation/equatorial-currents-and-waves
title: "Equatorial currents and equatorial waves"
summary: "The equatorial undercurrent, equatorial Kelvin and Rossby waves, and how the equatorial ocean adjusts to wind changes."
prerequisites: [oceanography/circulation/ekman-transport, oceanography/circulation/geostrophic-currents]
tags: [equatorial-ocean, equatorial-undercurrent, kelvin-wave, rossby-wave, beta-plane]
aliases: [sottocorrente equatoriale, onde di Kelvin equatoriali, onde di Rossby equatoriali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Equatorial waves"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Equatorial_waves"
    license: "CC-BY-SA-4.0"
    note: "Beta-plane equations, Kelvin wave speed and direction, crossing in 3-4 months, slower Rossby waves, sea-level signal of about 8 cm, mooring array."
  - title: "Cromwell Current"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cromwell_Current"
    license: "CC-BY-SA-4.0"
    note: "Discovery in 1952, speed 1.5 m/s, width 400 km, flow from 40 to 400 m, 30 Sv, length 13,000 km, driving by the pressure gradient."
  - title: "Equatorial Counter Current"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Equatorial_Counter_Current"
    license: "CC-BY-SA-4.0"
    note: "Countercurrent at 3-10 degrees north, transports in the western, central and eastern Pacific, depth of the undercurrent in west and east."
  - title: "El Niño-Southern Oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/El_Ni%C3%B1o%E2%80%93Southern_Oscillation"
    license: "CC-BY-SA-4.0"
    note: "Fundamentals: sea level 0.5 m higher near Indonesia than near Peru, thermocline at 140 m in the west and 30 m in the east."
---

In 1951 researchers fishing with long lines from a vessel in the Pacific noticed something odd. The surface current at the equator flows west, with the wind, but their deep gear drifted east. A year later Townsend Cromwell's expedition found the reason: a fast river of water flowing eastwards along the equator, hidden below the surface.

The equator is special because the horizontal effect of the Earth's rotation vanishes there and has opposite signs on the two sides. Water exactly on the equator can run straight down a pressure gradient. Water that strays north or south is turned back. The equator therefore acts as a guide, both for steady currents and for waves that cross an ocean in months.

## The system of currents

We use $x$ eastwards, $y$ northwards and $z$ upwards, with velocities $u$, $v$ in $\mathrm{m/s}$. In the Pacific the steady trade winds blow towards the west, and at the surface most of the water near the equator goes with them. Two important currents flow the other way.

- The **North Equatorial Countercurrent** flows east at the surface, between about $3^\circ$ and $10^\circ$ N. Its estimated transport in the Pacific falls from $21\unit{Sv}$ in the west to $12\unit{Sv}$ in the east ($1\unit{Sv}=10^6\unit{m^3/s}$). It moves against the wind, and is explained by the [curl](../../geometry/vector-and-tensor-calculus/curl.md) of the wind stress through the [Sverdrup balance](sverdrup-balance.md).
- The **Equatorial Undercurrent**, called the Cromwell Current in the Pacific, flows east on the equator itself, below the surface. It lies at about $200\unit{m}$ in the west and rises to $100\unit{m}$ or less in the east, along the [thermocline](../seawater/thermocline-and-pycnocline.md). It is about $400\unit{km}$ wide, reaches $1.5\unit{m/s}$ and carries up to about $30\unit{Sv}$.

## Why the undercurrent flows against the wind

The trade winds push surface water west until it piles up against the western boundary. The sea surface near Indonesia stands about $0.5\unit{m}$ higher than near Peru, over $L=13\,000\unit{km}$. The slope is only $s=3.8\times10^{-8}$, but it acts on the water at every depth above the thermocline.

Near the surface the wind stress balances it. Take a layer of thickness $H$ and density $\rho$, with stress $\tau_x$ at its top and negligible friction below. On the equator, where $f=0$, a steady state requires

$$
\rho gH\,\frac{\partial\eta}{\partial x} = \tau_x ,
$$

with $\eta$ the sea-surface height. For a mean thickness of $85\unit{m}$ this gives $\tau_x=-0.033\unit{N/m^2}$, westward, a reasonable size for a light trade wind.

Below the wind-stirred layer the stress has faded, but the pressure gradient has not. The water there accelerates eastwards at $gs=3.8\times10^{-7}\unit{m/s^2}$. It would reach $1.5\unit{m/s}$ in $46$ days, and a frictionless fall through the full half metre would give $\sqrt{2g\times0.5\unit{m}}=3.1\unit{m/s}$. The observed current is slower, so friction must take up part of the push. Deeper still, the tilt of the thermocline cancels the surface slope, and the current ends.

**Why it stays on the equator.** The Coriolis parameter is $f=2\Omega\sin\lambda$ at latitude $\lambda$. Close to the equator we can write

$$
f\approx\beta y,\qquad \beta=\frac{2\Omega}{R}=2.29\times10^{-11}\unit{m^{-1}s^{-1}},
$$

which is the *equatorial beta plane*. An eastward flow is deflected to the right in the north ($y>0$) and to the left in the south: in both cases back to $y=0$. A westward flow would be pushed away.

## Equatorial Kelvin waves

What happens when the wind changes? Model the warm upper ocean as one layer of mean depth $H$ over deep, resting water that is denser by $\Delta\rho$. This is the *reduced-gravity* model, with $g'=g\,\Delta\rho/\rho$. Let $h$ be the extra depth of the interface. For small motions without friction

$$
\frac{\partial u}{\partial t}-\beta yv=-g'\frac{\partial h}{\partial x},\qquad
\frac{\partial v}{\partial t}+\beta yu=-g'\frac{\partial h}{\partial y},\qquad
\frac{\partial h}{\partial t}+H\left(\frac{\partial u}{\partial x}+\frac{\partial v}{\partial y}\right)=0 .
$$

Look for a wave with $v=0$ everywhere. The first and third equations combine into $\partial^2h/\partial t^2=c^2\,\partial^2h/\partial x^2$ with

$$
c=\sqrt{g'H},
$$

exactly as for long [gravity waves](../../fluid-dynamics/ideal-fluids/gravity-waves.md) without rotation. For a wave $h=\hat h(y)\,F(x\mp ct)$ the first equation gives $u=\pm(c/H)h$, upper sign for eastward travel. The second equation then fixes the shape across the equator:

$$
\pm\beta y\,\frac cH\,\hat h=-g'\frac{\dd\hat h}{\dd y}
\quad\Longrightarrow\quad
\hat h=h_0\exp\left(\mp\frac{\beta y^2}{2c}\right).
$$

With the lower sign the wave would grow without limit away from the equator. So the equatorial **Kelvin wave** travels only to the *east*. It is confined within the **equatorial deformation radius** $a=\sqrt{c/\beta}$, and since $c$ does not depend on wavelength, its shape is preserved.

## Rossby and mixed waves

For waves with $v\ne0$, let every variable vary as $e^{i(kx-\omega t)}$. The first and third equations become two linear equations for $\hat u$ and $\hat h$. With $D=\omega^2-c^2k^2\ne0$ their solution is

$$
\hat u=\frac iD\left(\omega\beta y\,\hat v-c^2k\,\frac{\dd\hat v}{\dd y}\right),\qquad
g'\hat h=\frac{ic^2}{D}\left(k\beta y\,\hat v-\omega\,\frac{\dd\hat v}{\dd y}\right).
$$

Put both into the second equation, $-i\omega\hat v+\beta y\hat u+g'\,\dd\hat h/\dd y=0$. The terms $k\beta y\,\dd\hat v/\dd y$ cancel, and after division by $-i\omega c^2/D$ we find

$$
\frac{\dd^2\hat v}{\dd y^2}+\left(\frac{\omega^2}{c^2}-k^2-\frac{\beta k}{\omega}-\frac{\beta^2y^2}{c^2}\right)\hat v=0 .
$$

This is the equation of the [quantum harmonic oscillator](../../quantum-mechanics/one-dimensional-problems/quantum-harmonic-oscillator.md). Solutions that die out far from the equator exist only if

$$
\frac c\beta\left(\frac{\omega^2}{c^2}-k^2-\frac{\beta k}{\omega}\right)=2n+1,\qquad n=0,1,2,\dots
$$

For $n\ge1$ there are fast waves, essentially gravity waves, and slow **Rossby waves**, which owe their existence to $\beta$. For long, slow Rossby waves the terms $\omega^2/c^2$ and $k^2$ are negligible, and

$$
\frac\omega k=-\frac{c}{2n+1}.
$$

They travel *westwards*, the fastest ($n=1$) at one third of the Kelvin speed. For $n=0$ the root $\omega=-ck$ must be dropped, because it makes $D=0$. The other is the mixed Rossby-gravity, or Yanai, wave.

![Left: frequency against east-west wavenumber for equatorial waves, computed from the formulas in the text, in units of $\sqrt{\beta c}$ and $\sqrt{\beta/c}$; positive wavenumber means eastward phase motion. Right: shape across the equator of the Kelvin wave with $c=2.3$ m/s](../../../figures/oceanography/circulation/equatorial-wave-dispersion.svg)

## How the ocean adjusts: a worked example

Take water $15\unit{K}$ warmer than the deep layer, with thermal expansion coefficient $2.6\times10^{-4}\unit{K^{-1}}$. Then $g'=9.81\times0.0039=0.038\unit{m/s^2}$. For $H=140\unit{m}$, the thermocline depth of the western Pacific,

$$
c=\sqrt{0.038\times140}=2.3\unit{m/s},\qquad a=\sqrt{\frac{2.3}{2.29\times10^{-11}}}=3.2\times10^5\unit{m},
$$

that is, $320\unit{km}$ or about $3^\circ$ of latitude.

Suppose the trade winds weaken for some weeks over the western Pacific. The pile of warm water is no longer fully held, and flows east. A Kelvin wave with $h_0=20\unit{m}$ carries the news, with an eastward current $ch_0/H=0.33\unit{m/s}$. The sea surface rises by $(g'/g)h_0\approx8\unit{cm}$, the size of signal reported for such waves.

At constant speed it would cross $13\,000\unit{km}$ in $65$ days. But the thermocline shoals to about $30\unit{m}$ in the east, and the wave slows down. With a linear shoaling the time is $\int\dd x/\sqrt{g'H(x)}=2L/[\sqrt{g'}(\sqrt{140\unit{m}}+\sqrt{30\unit{m}})]=89$ days. *Check:* the usual estimate is 3 to 4 months.

At South America part of the energy moves along the coasts towards the poles, and part returns as Rossby waves. These need at least three times as long, about nine months, and longer away from the equator. At the western boundary they feed a new Kelvin wave. The equatorial Pacific thus reaches a new balance with the wind in about a year. In mid-latitudes, where Rossby waves are far slower, a basin takes years to decades.

## Observation and common mistakes

Moored instruments across the equatorial Pacific record temperature at many depths. A Kelvin wave appears as a deepening of the thermocline that arrives later at each station to the east. [Satellite altimeters](../observing-and-climate/satellite-altimetry.md) see the same wave as a low bulge in sea level.

- **Thinking that the wave carries the warm water across.** The wave moves at $2.3\unit{m/s}$, the water in it at a tenth or so of that. The surface warms in the east mainly because the thermocline there becomes deeper.
- **Dividing by $f$ on the equator.** The geostrophic formula of [ordinary currents](geostrophic-currents.md) and the [Ekman transport](ekman-transport.md) formula fail there.
- **Trusting one layer too far.** The real ocean has many vertical modes, each with its own $c$, and mean currents shift the wave speeds.

These waves are the memory of the tropical Pacific, and the starting point for [El Niño and La Niña](el-nino-and-la-nina.md).
