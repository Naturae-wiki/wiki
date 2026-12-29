---
id: oceanography/seawater/light-in-the-ocean
title: "Light in the ocean"
summary: "Absorption and scattering of sunlight in seawater, the euphotic zone, ocean colour and why the sea looks blue."
prerequisites: [analytical-chemistry/spectroscopic-analysis/beer-lambert-law]
tags: [ocean-optics, light-attenuation, euphotic-zone, ocean-colour, scattering]
aliases: [luce nell'oceano, zona eufotica, ottica marina]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Photic zone"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Photic_zone"
    license: "CC-BY-SA-4.0"
    note: "Solar energy left at 1, 10 and 100 m (45, 16, 1 %); 1 % definition; depths from 15 m in murky water to about 200 m; colours lost with depth; twilight zone to 1000 m."
  - title: "Electromagnetic absorption by water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electromagnetic_absorption_by_water"
    license: "CC-BY-SA-4.0"
    note: "Absorption minimum 0.0044 per metre at 418 nm, 6.9 per metre at 900 nm, overtones of the O-H stretch reaching into the red."
  - title: "Ocean optics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_optics"
    license: "CC-BY-SA-4.0"
    note: "Inherent and apparent optical properties, diffuse attenuation coefficient, reflectance, instruments used at sea."
---

A diver who cuts a finger thirty metres down sees blood that looks dark and almost greenish. A lamp makes it red again. Nothing has happened to the blood: the red part of the sunlight has been used up by the water above, and there is no red left to reflect. Sea water is a colour filter that gets stronger with every metre, and it is a filter with a clear preference: it stops red light within metres and lets blue light through for tens or hundreds of metres.

Two processes do the work. **Absorption** turns light into heat, or into chemical energy in a plant cell. **Scattering** only changes the direction of the light. Absorption decides how deep the lit layer is, while scattering sends a little of the light back up, so that we can see a colour at all. Almost all marine photosynthesis happens in the thin upper layer where enough light is left.

## What the water does to a beam

Consider light of one wavelength $\lambda$. The **absorption coefficient** $a$ is the fraction of a narrow beam absorbed per metre of path, and the **scattering coefficient** $b$ is the fraction scattered out of the beam per metre. Both have the unit $\mathrm{m^{-1}}$. Their sum $c = a+b$ is the *beam attenuation coefficient*, and a parallel beam decays as $e^{-cr}$ along a path $r$. This is the [Beer-Lambert law](../../analytical-chemistry/spectroscopic-analysis/beer-lambert-law.md) with scattering counted as a loss.

These are **inherent** properties: they depend on the water and what is in it, not on the time of day. In the sea the contributions add up:

$$
a = a_\text{water}+a_\text{phytoplankton}+a_\text{dissolved matter}+a_\text{particles}.
$$

**Pure water.** The strong absorption bands of the water molecule are in the infrared, where the O-H bonds vibrate. Weaker *overtones*, in which several quanta of vibration are excited at once, reach into the red end of the visible spectrum. Each further overtone is much fainter, so absorption falls steeply towards the blue. At $900\unit{nm}$ $a = 6.9\unit{m^{-1}}$. At the measured minimum, near $418\unit{nm}$, it is about $0.0044\unit{m^{-1}}$, some $1600$ times less. The electronic absorption of water lies in the far ultraviolet and plays no part in its visible colour.

**Phytoplankton** absorb blue and red light with their pigments, chlorophyll above all. **Dissolved organic matter**, the yellow residue of decayed plants, absorbs blue most strongly. **Mineral particles** mainly scatter.

## Decay with depth

For plants and for heating we need the light arriving from all directions above. The **downward irradiance** $E$, in $\mathrm{W/m^2}$, is the power crossing a horizontal unit area downwards. Its fractional loss per metre of *depth* defines the **diffuse attenuation coefficient** $K$, in $\mathrm{m^{-1}}$:

$$
\frac{\dd E}{\dd z} = -K E ,
$$

where $z$ is depth, positive downwards on this page. If $K$ is uniform,

$$
\int_{E_0}^{E}\frac{\dd E'}{E'} = -K\int_0^z\dd z'
\quad\Rightarrow\quad E(z) = E_0\,e^{-Kz},
$$

with $E_0$ the irradiance just below the surface.

$K$ is an *apparent* property: it depends somewhat on the light itself. A ray inclined at an angle $\theta$ to the vertical covers a path $z/\cos\theta$, so with little scattering $K\approx a/\cos\theta$. The dependence is mild, because [refraction](../../optics/geometrical-optics/reflection-and-refraction.md) at a flat surface bends each ray towards the vertical. Even a grazing Sun enters at no more than $49^\circ$, which gives a factor $1.5$. $K$ is also smaller than $c$: light scattered forward has left the beam but is still travelling down.

**White light is not one exponential.** Observed averages say that about $45\%$ of the solar energy remains at $1\unit{m}$, $16\%$ at $10\unit{m}$ and $1\%$ at $100\unit{m}$. A single $K$ fitted to the first metre, $0.80\unit{m^{-1}}$, would leave $0.03\%$ at $10\unit{m}$. The simplest description that works has two bands:

$$
\frac{E(z)}{E_0} = R\,e^{-k_1z}+(1-R)\,e^{-k_2z} .
$$

At $10$ and $100\unit{m}$ we expect the first term to have vanished, so the ratio of those two values gives $k_2 = \ln(16)/90 = 0.031\unit{m^{-1}}$. Then $1-R = 0.16\,e^{10k_2} = 0.22$. The value at $1\unit{m}$ gives $0.45-0.21 = 0.78\,e^{-k_1}$, hence $k_1 = 1.19\unit{m^{-1}}$. At $10\unit{m}$ the first term is $6\times10^{-6}$, which confirms the assumption. The reading is simple. Nearly four fifths of the energy, infrared and red, is absorbed with a scale of $0.84\unit{m}$. The remaining blue-green fifth has a scale of $32\unit{m}$.

![Left: fraction of the solar energy left at each depth, on a logarithmic scale. The points are the observed averages quoted in the text, the solid line is the two-band formula and the dashed line a single exponential through the first point. Right: light usable by plants for two uniform attenuation coefficients K, in clear and in murky water. The euphotic zone ends where each line reaches 1 per cent, at 200 and 15 metres](../../../figures/oceanography/seawater/light-decay-with-depth.svg)

## The euphotic zone

Photosynthesis uses the band from about $400$ to $700\unit{nm}$, called photosynthetically active radiation. By convention the **euphotic zone** ends where this light has fallen to $1\%$ of its surface value:

$$
z_\text{eu} = \frac{\ln 100}{K} = \frac{4.6}{K}.
$$

In clear open ocean $z_\text{eu}$ is about $200\unit{m}$, so $K\approx0.023\unit{m^{-1}}$. In murky water it can be $15\unit{m}$, or $K\approx0.31\unit{m^{-1}}$. The more plankton there is, the shallower the zone: a rich bloom shades itself.

The $1\%$ is a rule of thumb. It is a fraction, so it does not fix the actual amount of light, which varies with season and latitude. The depth at which photosynthesis just balances respiration is worked out in [primary production](../../ecology/ecosystems-and-biosphere/primary-production.md). Below the euphotic zone comes a twilight zone, down to about $1000\unit{m}$, where animals can still see but plants cannot grow. With $K=0.023\unit{m^{-1}}$ the light at $1000\unit{m}$ is $e^{-23} = 10^{-10}$ of the surface value.

## Why the sea is blue

Absorption alone would make deep water black. The colour comes from light that is scattered back. Let $b_\text{b}$ be the **backscattering coefficient**, the part of $b$ that sends light upwards. Assume that light is scattered back at most once and is attenuated at the same rate $K$ going down and up. A layer $\dd z$ at depth $z$ returns $b_\text{b}E_0e^{-Kz}\,\dd z$, and a factor $e^{-Kz}$ of that survives to the surface. The upward irradiance just below the surface is

$$
E_\text{up} = b_\text{b}E_0\int_0^\infty e^{-2Kz}\,\dd z = \frac{b_\text{b}}{2K}E_0 .
$$

With $K\approx a+b_\text{b}$ the reflectance is

$$
\frac{E_\text{up}}{E_0} \approx \frac{b_\text{b}}{2(a+b_\text{b})} .
$$

The numerical factor depends on the geometry of the light, but the structure is general: colour is backscattering divided by absorption. In clear water both favour blue. Absorption is least there, and scattering by molecules and very small particles varies roughly as $\lambda^{-4}$, as in [Rayleigh scattering](../../electromagnetism/radiation/rayleigh-scattering.md), which makes it about $4$ times stronger at $450$ than at $650\unit{nm}$. Reflection of the blue sky adds to the effect but is not needed. Plankton removes the blue and red and leaves green; dissolved matter and silt push the colour to yellow and brown.

Since $1-e^{-2} = 86\%$ of the returned light comes from depths less than $1/K$, a satellite sees only the top of the euphotic zone. How chlorophyll is retrieved from the ratio of blue to green is the subject of [satellite ocean colour and temperature](../observing-and-climate/satellite-ocean-colour-and-temperature.md).

## Worked example: solar heating of the surface

Suppose $200\unit{W/m^2}$ of sunlight, a round value chosen for the example, enter the water. The two-band formula leaves $16\%$ at $10\unit{m}$, so the top $10\unit{m}$ absorb $168\unit{W/m^2}$. With density $1025\unit{kg/m^3}$ and specific heat $3990\unit{J/(kg\,K)}$,

$$
\frac{\Delta T}{\Delta t} = \frac{168}{1025\times3990\times10}\unit{K/s} = 4.1\times10^{-6}\unit{K/s} = 0.35\unit{K/day}.
$$

The top metre alone, if it did not mix or lose heat, would warm by $2.3\unit{K/day}$. **Check:** the ratio $2.3/0.35 = 6.5$ equals $(0.55/1)/(0.84/10)$, as it must. Such heating from above, together with evaporation, cooling to the air and stirring by wind, shapes the [thermocline](thermocline-and-pycnocline.md).

## Measuring, and common mistakes

A flat light sensor lowered from a ship records $E(z)$, and $K$ is the slope of $\ln E$ against $z$. A *transmissometer* measures $c$ with a narrow beam over a fixed path. The oldest tool is the Secchi disk, a pale disk lowered until it can no longer be seen.

- **Confusing $a$, $c$ and $K$.** They answer different questions: loss by absorption, loss from a beam, loss of daylight with depth.
- **Using one $K$ for all colours.** Even in uniform water the average $K$ of white light falls with depth, as the poorly transmitted colours disappear first.
- **Saying that light stops at 200 m.** The decay is exponential; the limit marks a use of the light, not its end.
- **Explaining the colour by the sky.** Under a grey sky clear deep water is still blue when seen from above at a steep angle.

Light sets the upper boundary of life in the sea; nutrients, supplied from below, set much of the rest. The two meet in [marine primary productivity](../ocean-chemistry-and-life/marine-primary-productivity.md).
