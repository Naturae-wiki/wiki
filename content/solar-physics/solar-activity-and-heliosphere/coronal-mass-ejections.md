---
id: solar-physics/solar-activity-and-heliosphere/coronal-mass-ejections
title: Coronal mass ejections
summary: "Eruptions of magnetized plasma from the corona: their structure, speeds, initiation mechanisms and links with flares and filaments."
prerequisites: [solar-physics/solar-activity-and-heliosphere/solar-flares, solar-physics/solar-magnetism/prominences-and-filaments]
tags: [solar-physics, coronal-mass-ejections, magnetohydrodynamics, space-weather, corona]
aliases: [espulsioni di massa coronale, espulsione di massa coronale]
references:
  - title: "Earth-affecting solar transients: a review of progresses in solar cycle 24"
    author: Jie Zhang et al.
    url: https://doi.org/10.1186/s40645-021-00426-7
    license: CC-BY-4.0
    note: "Checked structure, cores without filaments, masses, speeds, energies, phases of motion, drag, links with flares and filaments, forecast errors and the March 2015 event."
  - title: "Coronal mass ejections and their sheath regions in interplanetary space"
    author: Emilia Kilpua, Hannu E. J. Koskinen and Tuija I. Pulkkinen
    url: https://doi.org/10.1007/s41116-017-0009-6
    license: CC-BY-4.0
    note: Checked the daily rate, the reading of the three parts, sheaths and shocks, magnetic clouds and the twist needed for the kink instability.
  - title: "Flare-productive active regions"
    author: Shin Toriumi and Haimin Wang
    url: https://doi.org/10.1007/s41116-019-0019-7
    license: CC-BY-4.0
    note: Checked the list of initiation models, the critical decay index of about 1.5 and region NOAA 12192.
  - title: "Coronal dimmings and what they tell us about solar and stellar coronal mass ejections"
    author: Astrid M. Veronig et al.
    url: https://doi.org/10.1007/s41116-025-00041-4
    license: CC-BY-4.0
    note: Checked what coronal dimmings are and how coronagraphs see mass through Thomson scattering.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

From time to time a piece of the corona comes loose. A twisted bundle of magnetic field, with the plasma caught in it, swells, breaks away from the Sun and sweeps out through the solar system. Within a few hours it is larger than the Sun itself. This is a **coronal mass ejection**, or CME.

The word *mass* describes what is seen, but the event is magnetic from beginning to end. The field supplies the energy, provides the push and gives the cloud its shape. A useful picture is a coiled spring held down by a net: a CME starts when the net can no longer hold.

## How a faint cloud becomes visible

The corona is about a million times fainter than the disc, or more, so CMEs are observed with a *coronagraph*, a telescope that hides the disc behind an occulter. The first images from space came in the 1970s. The light is ordinary sunlight scattered by free electrons (Thomson scattering), so the brightness counts electrons along the line of sight.

Take electrons at distance $r$ from the centre of the Sun, seen at right angles to the sunlight. Treating the Sun as a small source of uniform intensity $I_0$, the flux at $r$ is $\pi I_0(R_\odot/r)^2$. Thomson scattering through $90^\circ$ has the differential cross-section $3\sigma_\text T/16\pi$ for unpolarised light, with $\sigma_\text T=6.65\times10^{-29}\unit{m^2}$. A column of $N_e$ electrons per unit area therefore shines with

$$
\frac{I}{I_0}=\frac{3}{16}\,\sigma_\text TN_e\left(\frac{R_\odot}{r}\right)^2 .
$$

Reading $N_e$ from images and allowing about $1.2$ proton masses per electron gives the mass. A cloud well out of the plane of the sky is farther from the Sun than it appears, and so more weakly lit. Analysed as if it were in that plane, it seems lighter and slower than it is.

## Three parts, sometimes five

The classic CME has a **three-part structure**: a bright front, a dark cavity and a bright core. The front is coronal plasma piled up on the leading edge. The cavity is the [flux rope](../solar-magnetism/prominences-and-filaments.md), where strong field leaves room for little plasma. The core is traditionally read as the erupted filament, but many CMEs with all three parts turn out to contain none, and there it may be part of the twisted rope itself. A fast CME also has a shock, with a layer of disturbed plasma, the *sheath*, between it and the front. Many events show only some of these parts.

![Left: the parts of a coronal mass ejection as seen by a coronagraph, whose occulting disc is larger than the Sun. Right: decay index of the horizontal field above two opposite polarities a distance 2d apart; a flux rope that rises above z = d enters the region where the torus instability can drive it outwards.](../../../figures/solar-physics/solar-activity-and-heliosphere/cme-structure-and-torus.svg)

## Sizes, speeds and energies

Rates range from about one CME every two days near solar minimum to some ten a day near maximum. Most masses lie between $10^{10}$ and $10^{13}\unit{kg}$, with the peak of the distribution at $3.4\times10^{11}\unit{kg}$. Average speeds in the outer corona are $300\unit{km/s}$ at minimum and $500\unit{km/s}$ at maximum. The fastest exceed $3000\unit{km/s}$, but they are rare.

What can drive them? Compare energies per kilogram.

- **Gravity.** Leaving the surface takes $GM_\odot/R_\odot=1.9\times10^{11}\unit{J/kg}$, equivalent to an escape speed of $618\unit{km/s}$.
- **Heat.** Coronal gas at $10^6\unit K$ holds $3k_\text BT/(1.2\,m_p)=2\times10^{10}\unit{J/kg}$, a tenth of that.
- **Magnetic field.** With $B=0.01\unit T$ and $10^{15}$ electrons per cubic metre, $B^2/2\mu_0\rho=2\times10^{13}\unit{J/kg}$, a hundred times more than gravity requires.

Only the field has enough. A CME is not a thermal blast. The numbers also show that many slow events spend more energy climbing than moving: for $3.4\times10^{11}\unit{kg}$ at $450\unit{km/s}$ the kinetic energy is $3.4\times10^{22}\unit J$ and the gravitational energy $6.5\times10^{22}\unit J$.

## Losing equilibrium: the torus instability

Before the eruption a flux rope carries a current $I$ and is anchored in an arcade that holds it down. Model the rope as a ring of large radius $R$ and small radius $a$. Its own field is stronger on the inside of the bend than on the outside, which gives an outward *hoop force*. The external field $B_\text{ex}$ gives an inward one. Per unit length the net force is

$$
f=\frac{\mu_0I^2c}{4\pi R}-IB_\text{ex},
$$

with $c\approx\ln(8R/a)$, taken as a constant much larger than 1. Let the external field fall off as $B_\text{ex}\propto R^{-n}$, where $n=-\dd\ln B_\text{ex}/\dd\ln R$ is the **decay index**. Does a slight expansion bring the ring back?

In a perfect conductor the flux through the ring is conserved. The self-inductance is $\mu_0Rc$, and the external flux has the opposite sign, so $\mu_0cRI-\Phi_\text{ex}$ is constant. Differentiating, with $\dd\Phi_\text{ex}/\dd R=2\pi RB_\text{ex}$,

$$
\mu_0c\left(I+R\frac{\dd I}{\dd R}\right)=2\pi RB_\text{ex}.
$$

In equilibrium $f=0$ gives $2\pi RB_\text{ex}=\mu_0cI/2$. Hence $I+R\,\dd I/\dd R=I/2$, so $\dd\ln I/\dd\ln R=-\tfrac12$. The hoop force divided by $I$ varies as $I/R\propto R^{-3/2}$, the restraint divided by $I$ as $R^{-n}$. The push wins if the restraint falls faster:

$$
n>\frac32 .
$$

This is the **torus instability**. For two opposite polarities, treated as points at $\pm d$ from the inversion line, the horizontal field at height $z$ varies as $(z^2+d^2)^{-3/2}$, which gives $n=3z^2/(z^2+d^2)$. The threshold is reached at $z=d$. With spots $60\unit{Mm}$ apart, the rope must climb to about $30\unit{Mm}$. This helps to explain why some strong flares stay confined: above the giant region NOAA 12192 the decay index remained below $1.5$ up to a large altitude.

## What brings the rope to the edge

Several processes can start the rise. The *kink instability* sets in when the field lines wind about $1.25$ times or more around the axis between the anchored ends. In *tether cutting*, reconnection below the rope cuts the field lines that tie it down. In the *breakout* model reconnection above it removes part of the overlying arcade. New flux emerging nearby can do either. These are not exclusive, and it is still not possible to say in advance why one region erupts and a similar one does not.

Once the rope moves, the [flare](solar-flares.md) reconnection beneath it weakens the restraining arcade and adds flux to the rope, which helps to drive it. The steep rise of the CME speed and that of the soft X-rays are often nearly simultaneous. Flare and CME are two sides of one process, yet each can occur without the other. Around the source, the extreme ultraviolet corona darkens within minutes. These *dimmings* mark places where plasma has left.

## Through interplanetary space

Farther out the driving fades and the solar wind takes control. The drag force is proportional to $A\rho_\text w(v-w)^2$, where $A$ is the cross-section, $\rho_\text w$ the density of the wind and $w$ its speed. Because $A$ grows as $r^2$ and $\rho_\text w$ falls as $r^{-2}$, their product is nearly constant, and so is $\gamma=A\rho_\text w/M$ for a drag coefficient of 1 and mass $M$:

$$
\frac{\dd v}{\dd t}=-\gamma\,|v-w|\,(v-w)
\quad\Rightarrow\quad
v=w+\frac{v_0-w}{1+\gamma|v_0-w|t}.
$$

Fast CMEs are slowed and slow ones are carried along. At the Earth typical speeds range only from about $300$ to $1000\unit{km/s}$.

![Speed against distance from the drag equation, for starting speeds of 2000 (solid), 1000 (dashed) and 250 km/s (dotted) at 20 solar radii. All three approach the speed of the wind, but the travel times still differ.](../../../figures/solar-physics/solar-activity-and-heliosphere/cme-drag-speed.svg)

**Worked example.** On 15 March 2015 a CME left the Sun at about 01:36 UT with a speed of $1120\unit{km/s}$, and its shock reached spacecraft near the Earth on 17 March at 04:01, after $50.4$ hours. Take $w=400\unit{km/s}$ and $\gamma=2\times10^{-11}\unit{m^{-1}}$. That value corresponds, for example, to $M\approx7\times10^{12}\unit{kg}$, a width of one radian and $5\times10^6$ protons per cubic metre in the wind at the Earth.

```python
from math import log
R, au = 6.957e8, 1.496e11
v0, w, g = 1.12e6, 4.0e5, 2e-11

t = 0.0
while 20*R + w*t + log(1 + g*(v0 - w)*t)/g < au:
    t += 60
v = w + (v0 - w)/(1 + g*(v0 - w)*t)
first = 19*R/v0                      # surface to 20 radii at constant speed
print(f"{(first + t)/3600:.0f} h, arriving at {v/1e3:.0f} km/s")
print(f"without drag: {(au - R)/v0/3600:.0f} h")
```

```output
53 h, arriving at 601 km/s
without drag: 37 h
```

The model comes within three hours. Part of the gap is expected, since the shock runs ahead of the ejecta, but the closeness is also luck: $w$ and $\gamma$ were assumed, and forecasts of arrival are typically about ten hours off, with a large scatter.

## Arrival and common mistakes

Near the Earth about a third of ejecta show the smooth, strong, slowly rotating field and low proton temperature of a **magnetic cloud**, the flux rope seen from inside. More probably contain a rope that the spacecraft crossed too far from its axis.

- **"A CME is a cloud of fast particles."** It is magnetised plasma that usually takes one to several days to arrive. *Solar energetic particles* travel much faster, and are accelerated partly at its shock.
- **"The flare throws out the CME."** Neither causes the other. About one X-class flare in ten has no CME, and *stealth* CMEs leave hardly any trace on the disc.
- **"A halo CME surrounds the Sun."** A halo appears in projection when the cloud heads towards or away from the observer, or when its shock spreads widely.

Whether an arriving cloud matters depends above all on the direction of its field, the starting point of *geomagnetic storms* and *space weather*.
