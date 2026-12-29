---
id: oceanography/seawater/sound-in-the-ocean
title: "Sound in the ocean"
summary: "The speed of sound in seawater, the SOFAR channel, sound refraction, and acoustic methods in oceanography."
prerequisites: [oceanography/seawater/equation-of-state-of-seawater, fluid-dynamics/ideal-fluids/sound-waves]
tags: [oceanography, underwater-acoustics, sofar-channel, refraction, acoustic-tomography]
aliases: [propagazione del suono in mare, acustica subacquea, canale SOFAR]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Speed of sound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Speed_of_sound"
    license: "CC-BY-SA-4.0"
    note: "Mackenzie equation with coefficients, check value and standard error; about 4 m/s per °C and 1 m/s per unit of salinity; minimum near 750 m off Hawaii."
  - title: "SOFAR channel"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/SOFAR_channel"
    license: "CC-BY-SA-4.0"
    note: "Discovery in the 1940s, axis depths by latitude, critical depth, Heard Island to Ascension: 9200 km in 1 h 44 min 17 s, distress signals."
  - title: "Ocean acoustic tomography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_acoustic_tomography"
    license: "CC-BY-SA-4.0"
    note: "Method, early arrival of steep rays, reciprocal transmissions, currents 10 cm/s against 5 m/s of sound speed, ATOC 1996-2006 at 75 Hz."
  - title: "Underwater acoustics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Underwater_acoustics"
    license: "CC-BY-SA-4.0"
    note: "Absorption by boric acid, magnesium sulfate and viscosity with their frequency ranges; shadow zones, convergence zones, surface duct."
---

Light fades out within a few hundred metres of water and radio waves much sooner, but a low sound can cross an ocean. Sound is therefore the main way to see, measure and communicate at a distance under the sea, for whales as for submarines and oceanographers. It does not travel in straight lines, however. Its speed changes with depth, and a wave always bends towards the side where it is slower. In much of the ocean there is a depth where sound is slowest, and sound that sets out there at a small angle is trapped: whether it strays up or down, it is bent back.

## The speed of sound in seawater

A [sound wave](../../fluid-dynamics/ideal-fluids/sound-waves.md) compresses the water so quickly that no heat is exchanged. Its speed is

$$
c=\sqrt{\left(\frac{\partial p}{\partial\rho}\right)_s}=\frac1{\sqrt{\rho\kappa_s}},
$$

with $\kappa_s$ the adiabatic compressibility. The [equation of state](equation-of-state-of-seawater.md) gives $\rho=1027.7\unit{kg/m^3}$ and $\kappa_s=4.50\times10^{-10}\unit{Pa^{-1}}$ for ordinary surface seawater at $5\unit{^\circ C}$, hence $c=1471\unit{m/s}$.

Warm water is less compressible than cold and also slightly less dense; both effects raise $c$. Salt and pressure make water stiffer by more than they make it denser, so they raise $c$ too. A convenient fit is Mackenzie's equation, with $T$ in $\mathrm{^\circ C}$, $S$ in parts per thousand, depth $d$ in metres and $c$ in $\mathrm{m/s}$:

$$
\begin{aligned}
c={}&1448.96+4.591\,T-5.304\times10^{-2}T^2+2.374\times10^{-4}T^3+1.340\,(S-35)\\
&+1.630\times10^{-2}d+1.675\times10^{-7}d^2-1.025\times10^{-2}\,T(S-35)-7.139\times10^{-13}\,Td^3 .
\end{aligned}
$$

At $5\unit{^\circ C}$, $S=35$ and $d=0$ it gives $1470.6\unit{m/s}$, in agreement with the value above. Its derivatives give the rules of thumb: about $4\unit{m/s}$ per degree in cold water ($2.8$ at $20\unit{^\circ C}$), $1.3\unit{m/s}$ per unit of salinity, and $1.6$ to $1.8\unit{m/s}$ per $100\unit{m}$ of depth.

## Why there is a minimum

Follow the water down. In the [thermocline](thermocline-and-pycnocline.md) the temperature drops, and $c$ with it. Deeper, the temperature hardly changes, and pressure makes $c$ rise. With uniform salinity,

$$
\frac{\dd c}{\dd d}=\frac{\partial c}{\partial T}\frac{\dd T}{\dd d}+\frac{\partial c}{\partial d},
$$

and the minimum lies where the two terms cancel. With $\partial c/\partial T\approx4.2\unit{m/(s\,K)}$ and $\partial c/\partial d\approx0.017\unit{s^{-1}}$, this happens where the temperature falls by $0.017/4.2=0.0040\unit{K/m}$, or $4\unit{K}$ per kilometre: at the bottom of the thermocline.

**Worked example.** Take the idealised profile $T=2+18\,e^{-d/400}$ (in $\mathrm{^\circ C}$, with $d$ in metres) and $S=35$. Mackenzie's equation gives $1521.5\unit{m/s}$ at the surface and a minimum of $1480.7\unit{m/s}$ at $974\unit{m}$, where $T=3.6\unit{^\circ C}$. The observed axis lies near $750\unit{m}$ north of Hawaii and near $1200\unit{m}$ off Bermuda and Perth, so the model is realistic. At high latitudes, where there is no warm layer, the axis rises to the surface.

## Refraction

Let the speed depend on depth alone, varying little over one wavelength, so that sound can be described by rays. Snell's law, as in [optics](../../optics/geometrical-optics/reflection-and-refraction.md), then says that along a ray

$$
\frac{\cos\vartheta}{c}=\text{constant},
$$

where $\vartheta$ is the angle from the *horizontal*. Differentiate along the path length $\ell$, counting $\vartheta$ positive downward, so that $\dd d/\dd\ell=\sin\vartheta$:

$$
-\frac{\sin\vartheta}{c}\frac{\dd\vartheta}{\dd\ell}-\frac{\cos\vartheta}{c^2}\frac{\dd c}{\dd d}\sin\vartheta=0
\quad\Rightarrow\quad
\frac{\dd\vartheta}{\dd\ell}=-\frac{\cos\vartheta}{c}\frac{\dd c}{\dd d}.
$$

Where $c$ grows downward the ray turns up; where $c$ decreases downward it turns down. In deep water with $\dd c/\dd d=0.017\unit{s^{-1}}$, a nearly horizontal ray has a radius of curvature $c/(\dd c/\dd d)=1500/0.017\approx88\unit{km}$. The bending is gentle, but ocean distances are long.

## The SOFAR channel

A ray that leaves the axis, where the speed is $c_0$, at an angle $\vartheta_0$ becomes horizontal at the depth where $c=c_0/\cos\vartheta_0$. If that happens below the surface and above the bottom, the ray oscillates about the axis without touching either. The limiting angle for the model profile follows from the surface speed:

$$
\cos\vartheta_\text{max}=\frac{1480.7}{1521.5}\quad\Rightarrow\quad\vartheta_\text{max}=13.3^\circ .
$$

The same speed is reached again below the axis, at the **critical depth**, here $3760\unit{m}$. The layer of trapped sound is the **deep sound channel** or *SOFAR channel* (sound fixing and ranging), described independently in the 1940s by Ewing and Worzel in the United States and by Brekhovskikh in the Soviet Union.

![Left: sound speed for the idealised temperature profile of the text, with the channel axis and the critical depth where the speed equals that at the surface. Right: computed rays that leave a source on the axis downward at 4, 8 and 12 degrees. They turn back without reaching surface or bottom. The vertical scale is strongly exaggerated](../../../figures/oceanography/seawater/sofar-profile-and-rays.svg)

Two reasons make the range so great. Trapped sound spreads mainly sideways, so far from the source its intensity falls roughly as $1/r$ instead of $1/r^2$. And water absorbs low frequencies very weakly. At higher frequencies sound loses energy by displacing chemical equilibria, of boric acid up to about $10\unit{kHz}$ and of magnesium sulfate between about $10$ and $100\unit{kHz}$; above that, viscosity dominates.

Steep rays travel a longer path, but through faster water. For the model profile the $12^\circ$ ray advances horizontally at $1485\unit{m/s}$ on average, against $1481\unit{m/s}$ on the axis. The steep rays arrive first, and the signal ends abruptly with the axial sound.

**Check with an observation.** In the Heard Island test, sound took $1$ hour, $44$ minutes and $17$ seconds to cover about $9200\unit{km}$ to Ascension Island. The mean speed, $9.2\times10^6/6257=1470\unit{m/s}$, is what one expects near the axis along a path that partly runs through cold southern water.

## Acoustic methods

- **Echo sounding.** Half the travel time multiplied by the mean speed gives the depth, the basis of [seafloor mapping](../seafloor/bathymetry-and-seafloor-mapping.md). An error of $1\%$ in $c$ is an error of $1\%$ in depth.
- **Positioning.** Arrival times at several known stations locate a source. An early use of the channel was to find airmen lost at sea, who would drop a small explosive charge.
- **Tomography and thermometry.** The travel time over a range $L$ is $t=L/c$, so a small change of speed gives $\delta t=-L\,\delta c/c^2$. For $L=1000\unit{km}$, $c=1480\unit{m/s}$ and a warming of $0.01\unit{K}$ along the path ($\delta c=0.04\unit{m/s}$), $\delta t=-18\unit{ms}$. Many rays, sampling different depths, allow a profile to be reconstructed. A project in the North Pacific sent $75\unit{Hz}$ signals from 1996 to 2006.
- **Currents.** Sound sent both ways travels at $c+u$ and $c-u$. The difference of the times gives the current $u$, the mean gives the temperature. With $u=0.1\unit{m/s}$ over $1000\unit{km}$, the two times differ by $91\unit{ms}$.

## Common mistakes and where it leads

- **Thinking that sound is faster in denser water because it is denser.** Greater density alone would slow it; stiffness wins.
- **Assuming that sound reaches every point.** Refraction leaves *shadow zones* near a source, and focuses sound in others.
- **Reading the channel as a pipe with walls.** Its limits depend on the angle of the ray, and where the sea floor rises above the critical depth the steep rays are lost.
- **Expecting the deep channel everywhere.** In a well-mixed layer, or in polar water, $c$ increases from the surface down and sound is guided along the surface.

The changes of temperature that tomography detects are part of the study of [ocean heat uptake](../../climate-science/carbon-ocean-and-cryosphere/ocean-heat-uptake.md). The loss of sound by reflection at the surface and the bottom depends on the [acoustic impedance](../../acoustics/acoustics/acoustic-impedance.md).
