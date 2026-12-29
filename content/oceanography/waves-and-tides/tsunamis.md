---
id: oceanography/waves-and-tides/tsunamis
title: "Tsunamis"
summary: "Generation by earthquakes, landslides and eruptions, propagation as shallow-water waves, run-up and warning systems."
prerequisites: [oceanography/waves-and-tides/linear-wave-theory-and-dispersion, geophysics/solid-earth/earthquake-seismology]
tags: [oceanography, tsunamis, long-waves, shoaling, natural-hazards, earthquakes]
aliases: [tsunami, maremoto, onde di maremoto]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Tsunami"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tsunami"
    license: "CC-BY-SA-4.0"
    note: "Causes and dated events, wavelength, period and height at sea, drawback, run-up definitions, share in the Pacific, bottom pressure sensors and warning practice."
  - title: "Deep-ocean Assessment and Reporting of Tsunamis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Deep-ocean_Assessment_and_Reporting_of_Tsunamis"
    license: "CC-BY-SA-4.0"
    note: "Bottom pressure recorder, acoustic link to a surface buoy, satellite relay, 15-second data in event mode."
---

Drop a stone in a pond and the ripples run outwards. Lift a stretch of sea floor as large as a region by a couple of metres, and the whole column of water above it rises too. The hump collapses, and long waves run outwards across the ocean. In deep water they are usually less than about a metre high and a hundred kilometres or more long, and a ship does not notice them. On reaching the coast they slow down, pile up, and flood the land not like a breaker but like a tide that keeps rising for minutes. That is a tsunami, from the Japanese for "harbour wave".

The name "tidal wave" is misleading: tides have nothing to do with it. What defines a tsunami is its origin, a sudden displacement of a large volume of water.

## How a tsunami starts

**Earthquakes** are the most frequent cause. The sea floor must move *vertically* over a wide area, so the typical sources are thrust faults in [subduction zones](../../geology/tectonics-and-mountain-building/subduction-zones.md). An [earthquake](../../geophysics/solid-earth/earthquake-seismology.md) in which the two sides slide past each other horizontally moves much less water, even at the same magnitude. Each part of the floor moves within seconds to a few minutes, while a long wave needs $100\unit{km}/(200\unit{m/s})\approx8$ minutes to leave a source $100\unit{km}$ wide. The water has little time to flow away, and to a first approximation the surface takes the shape of the uplifted floor. Depth filters out details narrower than the depth itself.

The energy given to the water is the potential energy of the hump. A column of height $s$ on a unit area holds the weight $\rho gs$ with its centre at $s/2$, so for an uplift $s$ over an area $A$

$$
E = \tfrac12\rho g s^2A .
$$

With $s=2\unit{m}$ and $A=100\unit{km}\times400\unit{km}$, a round figure for a very large earthquake, $E=\tfrac12\times1025\times9.81\times4\times4\times10^{10}\unit{J}=8\times10^{14}\unit{J}$. The dependence on $s^2$ explains part of the difference between one great earthquake and another: where the slip reaches the shallow sea floor, the uplift is larger.

**Landslides**, under water or falling into it, can produce enormous waves close by. In 1958 a rockslide in Lituya Bay, Alaska, sent water up the opposite slope to $524\unit{m}$. In 1963 the slide into the Vajont reservoir, in Italy, sent a wave over the dam and killed about 2000 people. The source is short compared with that of an earthquake, so the waves are shorter; they disperse and weaken more quickly with distance. Whether the collapse of a volcanic island could send a destructive wave across an ocean is disputed.

**Volcanic eruptions** displace water by collapse, explosions and pyroclastic flows, as at Krakatoa in 1883. In 2018 the tsunami caused by the collapse of Anak Krakatau struck without warning: there had been no strong earthquake to raise the alarm. Rapid changes of air pressure can also drive similar but weaker waves, called *meteotsunamis*.

## Crossing the ocean

The page on [linear wave theory](linear-wave-theory-and-dispersion.md) gives $\omega^2=gk\tanh kh$ for water of depth $h$. With $\lambda=200\unit{km}$ and $h=4000\unit{m}$, $kh=2\pi h/\lambda=0.126$: for this wave the deep ocean is shallow. Then $\tanh kh\approx kh$ and all wavelengths travel at nearly the same speed

$$
c=\sqrt{gh}=\sqrt{9.81\times4000}\unit{m/s}=198\unit{m/s}\approx710\unit{km/h}.
$$

At this speed $5000\unit{km}$ take $7.0$ hours, and one wave passes a fixed point in $\lambda/c\approx17$ minutes, in line with the observed periods of ten minutes to half an hour. The next term of the expansion gives the error: $\tanh kh\approx kh-(kh)^3/3$, hence $c\approx\sqrt{gh}\,[1-(kh)^2/6]$, lower by $0.3\%$ here. A landslide wave with $\lambda=20\unit{km}$ has $kh=1.26$, and its energy travels at only $115\unit{m/s}$. The short waves fall behind the long ones and the initial pulse is drawn out into a weak train.

Water particles hardly move. In a long wave of amplitude $a$ the current is $u=a\sqrt{g/h}$, the same from top to bottom: for $a=0.5\unit{m}$ it is $2.5\unit{cm/s}$.

Since $c$ depends on depth, the sea floor steers the wave. Travel times are found by adding up $\dd s/\sqrt{gh}$ along the path. Submarine ridges, where the wave is slower, guide and concentrate it, so distant coasts receive very different heights.

## Shoaling: why it grows

Near the coast the depth falls. Assume that it does so gently over one wavelength, so that little energy is reflected, that friction is negligible and that $a\ll h$. The energy per unit area of a wave is $\tfrac12\rho ga^2$, and in shallow water it travels at $\sqrt{gh}$. The power crossing a wave front of width $b$ between two neighbouring rays is therefore constant:

$$
\tfrac12\rho g a^2\sqrt{gh}\;b=\text{constant}\quad\Longrightarrow\quad \frac{a_2}{a_1}=\left(\frac{h_1}{h_2}\right)^{1/4}\left(\frac{b_1}{b_2}\right)^{1/2}.
$$

This is **Green's law**. The period does not change, so the wavelength shrinks as $\sqrt h$.

**Worked example.** A tsunami has amplitude $0.5\unit{m}$ and wavelength $200\unit{km}$ in $4000\unit{m}$ of water. At a depth of $10\unit{m}$, for parallel rays:

- speed $\sqrt{9.81\times10}=9.9\unit{m/s}$, or $36\unit{km/h}$;
- wavelength $200\unit{km}\times9.9/198=10\unit{km}$;
- amplitude $0.5\times400^{1/4}=2.2\unit{m}$;
- current $2.2\sqrt{9.81/10}=2.2\unit{m/s}$, ninety times that of the open ocean.

A bay that narrows by a factor four doubles the amplitude again. The ratio $a/h$ is now $0.22$, no longer small, so the linear result is an estimate. A continental slope is also not gentle for so long a wave, which reflects part of the energy.

![Linear shallow-water calculation, one-dimensional and without friction. A hump of 1 m (dotted) splits into two waves of 0.5 m. After 75 minutes the one going right has climbed the slope: it is shorter and 1.18 m high, against 1.26 m from Green's law; a weak long reflected wave travels back. Bottom: the depth profile](../../../figures/oceanography/waves-and-tides/tsunami-splitting-and-shoaling.svg)

## Run-up and drawback

**Run-up** is the greatest height above sea level that the water reaches on land; it is not the height of the wave at the shore. An idealised limit, without friction, shows how the two are related. The front of a sheet of water released from depth $d$ moves over flat ground at up to $2\sqrt{gd}$ (the dam-break solution). If it converts its kinetic energy into height on a slope, it climbs $(2\sqrt{gd})^2/(2g)=2d$. Friction usually keeps it well below that, but funnelling in valleys can raise it. This is why surveys along one coast find very different values.

Each wave has crests and troughs, and either may arrive first. If a trough does, the sea withdraws, sometimes by hundreds of metres. For a period of twelve minutes the lowest level comes about three minutes after the start and the crest six minutes later. In 2004, in the Indian Ocean, the sea withdrew first on coasts to the east of the fault and not on those to the west. The absence of a drawback is therefore no sign of safety. Several waves follow over hours, and the first may not be the highest.

## Observation and warning

About $80\%$ of tsunamis occur in the Pacific. Earthquakes there are located within minutes from seismic waves, which are much faster than the tsunami, but size and position alone do not tell how much water has moved. Direct evidence comes from pressure sensors on the sea floor, such as those of the DART network, which pass their data to a surface buoy and on to a satellite, with readings every 15 seconds in the first minutes of an event. A long wave of amplitude $a$ changes the bottom pressure by $\rho ga$: an amplitude of $1\unit{cm}$ gives $100\unit{Pa}$, against a static pressure of $4.0\times10^7\unit{Pa}$ at $4000\unit{m}$. Wind waves do not disturb the measurement, because their pressure signal dies out within a wavelength or so of the surface. Models then combine the readings with the bathymetry and forecast arrival times to within minutes; heights are less certain.

The limit is time. A source $100\unit{km}$ from the coast in water $2000\unit{m}$ deep on average leaves $100\unit{km}/(140\unit{m/s})\approx12$ minutes. Near the source, strong or long shaking, or an unusual withdrawal of the sea, is itself the warning. The tsunami of 2004 killed or left missing at least 230,000 people in 14 countries, and led to the creation of a warning system in the Indian Ocean.

## Common mistakes

- **Expecting a curling breaker.** Most tsunamis arrive as a fast rise or a bore. With a wavelength of kilometres, the water keeps coming for minutes.
- **Judging by height alone.** A wind wave of $2\unit{m}$ carries water for seconds, a tsunami of $2\unit{m}$ for minutes.
- **Deducing the tsunami from the magnitude.** Vertical motion, area and depth of the source matter as well.
- **Confusing it with a [storm surge](storm-surges.md)**, which is held up by wind and low pressure and lasts for hours.
