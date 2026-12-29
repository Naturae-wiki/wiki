---
id: solar-physics/solar-activity-and-heliosphere/geomagnetic-storms
title: Geomagnetic storms
summary: How coronal mass ejections and fast wind streams disturb the Earth's magnetosphere, why the ring current weakens the field at the ground, and how storms are measured by indices and by the spread of the aurora.
prerequisites: [solar-physics/solar-activity-and-heliosphere/coronal-mass-ejections, plasma-physics/fusion-and-space-plasmas/planetary-magnetospheres]
tags: [solar-physics, geomagnetic-storm, ring-current, magnetosphere, aurora, dst-index]
aliases: [tempeste geomagnetiche, tempesta magnetica, corrente ad anello]
references:
  - title: "Extreme solar events"
    author: "Cliver, E. W., Schrijver, C. J., Shibata, K., Usoskin, I. G."
    url: https://arxiv.org/abs/2205.09265
    license: CC-BY-4.0
    note: "Checked storm classes, the 1989 and 1859 Dst values, Dst stations, the aurora latitude relation (eq. 11), and the 2003 comparison of Dst with induced currents."
  - title: "Solar wind stream interaction regions throughout the heliosphere"
    author: "Richardson, I. G."
    url: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6390897/
    license: CC-BY-4.0
    note: "Checked the share of intense storms from interaction regions (11 of 88), their limiting Dst and the role of southward field."
  - title: "Geomagnetic storm forecasting service StormFocus: 5 years online"
    author: "Podladchikova, T., Petrukovich, A., Yermolaev, Y."
    url: https://arxiv.org/abs/1802.06590
    license: CC-BY-4.0
    note: "Checked the Burton equation, the O'Brien-McPherron coefficients and the pressure correction (Appendix A)."
  - title: "Space Weather: From Solar Origins to Risks and Hazards Evolving in Time"
    author: "Buzulukova, N., Tsurutani, B."
    url: https://arxiv.org/abs/2212.11504
    license: CC-BY-4.0
    note: "Checked ring current energies and composition, the -50 nT threshold, storm phases, substorms, auroral altitudes and the 1859 timing."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A compass needle normally wanders by a fraction of a degree in a day. Now and then magnetometers all round the world record something larger: the horizontal field at low latitudes drops by fifty to several hundred nanotesla within hours, then climbs slowly back. Such a worldwide disturbance is a **geomagnetic storm**. Its cause is the solar wind. When the wind carries a strong southward magnetic field for several hours, it opens the magnetosphere, and energy pours in faster than it can be lost. Much of what is stored goes into a belt of energetic ions and electrons circling the Earth, the **ring current**, and the magnetic field of that current is what the low-latitude magnetometers see.

A useful picture is a leaky bucket: the wind fills it, losses empty it, and the depth of the water is the strength of the storm.

## What makes a wind stream stormy

The [magnetosphere](../../plasma-physics/fusion-and-space-plasmas/planetary-magnetospheres.md) lets energy in mainly through [magnetic reconnection](../../plasma-physics/magnetohydrodynamics/magnetic-reconnection.md) at its dayside boundary, where the Earth's field points north. Reconnection is efficient when the arriving field points south, that is, when its northward component $B_z$ is negative. The rate at which southward flux is delivered is an electric field,

$$
E_s = V B_s ,\qquad B_s = \begin{cases}|B_z| & B_z<0\\ 0 & B_z\ge 0,\end{cases}
$$

with $V$ the speed of the wind. Note that $1000\unit{km/s}\times1\unit{nT}=1\unit{mV/m}$.

The quiet wind has $V\approx400\unit{km/s}$ and a field of about $5\unit{nT}$ whose direction keeps changing, so little energy accumulates. Two kinds of structure do better.

**Coronal mass ejections.** A [coronal mass ejection](coronal-mass-ejections.md) can bring a field of tens of nanotesla, high speed, and a twisted structure in which $B_z$ keeps one sign for many hours. If the ejection outruns the wind ahead, the compressed *sheath* behind its shock can also contain strong southward field.

**Fast streams.** Where fast wind from a coronal hole runs into slower wind, both are compressed in a [stream interaction region](parker-spiral-and-heliospheric-current-sheet.md), which returns with the Sun's rotation about every 27 days. The field there is enhanced but its direction fluctuates. In the fast stream that follows, Alfvén waves tip the field south in short spells, giving days of weak activity.

Of 88 intense storms (Dst below $-100\unit{nT}$, see below) between 1996 and 2005, 11 came from interaction regions; ejections accounted for the remainder.

## The ring current and the field at the ground

Ions and electrons of roughly $10$ to $300\unit{keV}$, brought in from the night side, are trapped on closed field lines a few Earth radii out. Part of them, notably the oxygen, comes from the ionosphere. Since the field weakens outwards and its lines are curved, the particles [drift](../../plasma-physics/basic-concepts/guiding-center-drifts.md): positive ions westward, electrons eastward. Both motions make a westward electric current.

How large is its effect at the Earth? Consider a particle of kinetic energy $W$ and charge $q$, circling in the equatorial plane at distance $r$ in a dipole field $B=B_0(R_E/r)^3$, where $B_0=31\unit{\mu T}$ is the equatorial field at the surface. The gradient drift has speed

$$
v_d=\frac{W}{qB}\,\frac{|\dd B/\dd r|}{B}=\frac{3W}{qBr} .
$$

One particle carried round the ring is a current $I=qv_d/(2\pi r)=3W/(2\pi Br^2)$, and at the centre of the ring it produces a southward field

$$
\frac{\mu_0I}{2r}=\frac{3\mu_0W}{4\pi Br^3}=\frac{3\mu_0W}{4\pi B_0R_E^3} .
$$

The particle also gyrates, and its magnetic moment $W/B$ points opposite to $\vec B$. At the centre this small dipole gives a *northward* field $\mu_0(W/B)/(4\pi r^3)=\mu_0W/(4\pi B_0R_E^3)$, a third of the first. Subtracting, and adding over all particles,

$$
\boxed{\;\Delta B=-\frac{\mu_0W_\text{tot}}{2\pi B_0R_E^3}\;}
$$

The radius has cancelled: the depression depends only on the *total energy* of the trapped particles, wherever they circulate. We derived it for particles in the equatorial plane, but it also holds for those that bounce along the field lines, as long as the ring's own field is weak compared with the dipole. This is the Dessler–Parker–Sckopke relation.

For $\Delta B=-100\unit{nT}$, the relation gives $W_\text{tot}=2\pi B_0R_E^3\,(10^{-7}\unit{T})/\mu_0=4.0\times10^{15}\unit J$. The conducting interior of the Earth keeps out rapid changes of field, which raises the depression at the equatorial surface by a factor of about $3/2$, so $2.7\times10^{15}\unit J$ are enough. Currents in the tail contribute to measured values too, so this is only the scale.

A $50\unit{keV}$ proton at $r=4R_E$, where $B=0.48\unit{\mu T}$, drifts at $12\unit{km/s}$ and goes round in $3.7$ hours. While a storm grows, the ring is therefore stronger on one side.

## Indices: putting a number on a storm

The **Dst index** (disturbance storm time) is the hourly disturbance of the horizontal field averaged over four observatories at low magnetic latitude: Hermanus, Kakioka, Honolulu and San Juan. Far from the auroral currents, they mainly sense the ring current. SYM-H is its one-minute relative. A storm is usually declared when Dst falls below $-50\unit{nT}$. It is called intense below $-100$ and, in one common scheme, severe below $-250\unit{nT}$.

Of the other indices, **AE** follows the auroral electrojets, which flow about $100\unit{km}$ up at high latitude. **Kp**, on a scale from 0 to 9 for each three-hour interval, records the range of the disturbance at mid and subauroral latitudes.

A textbook storm has three phases.

- **Initial phase.** The shock squeezes the magnetosphere, the boundary current grows, and Dst jumps *up* by some tens of nanotesla. The empirical size of this part is $7.26\sqrt{P}$ nanotesla, with the wind pressure $P$ in nanopascals. A jump from $1.3$ to $15\unit{nPa}$ gives about $+20\unit{nT}$.
- **Main phase.** With $B_z$ southward, the ring current grows for several hours and Dst falls.
- **Recovery phase.** The field turns north or weakens. Ions are lost, for instance by taking an electron from a neutral hydrogen atom and flying off as fast neutral atoms, and Dst climbs back over a day or more.

## Worked example: filling and emptying the bucket

Burton, McPherron and Russell put the bucket into an equation in 1975. For Dst\*, which is Dst with the pressure effect removed,

$$
\frac{\dd\,\text{Dst}^*}{\dd t}=Q-\frac{\text{Dst}^*}{\tau} .
$$

O'Brien and McPherron fitted, with $E_s$ in $\mathrm{mV/m}$,

$$
Q=-4.4\,(E_s-0.5)\unit{nT/h},\qquad \tau=2.4\,\exp\!\left(\frac{9.74}{4.69+E_s}\right)\unit{h},
$$

with $Q=0$ when $E_s$ is below $0.5$. For constant input the solution starting from zero is $\text{Dst}^*=Q\tau\,(1-e^{-t/\tau})$.

Take an invented but realistic cloud: $V=600\unit{km/s}$ and $B_z=-20\unit{nT}$ for 8 hours.

1. The input is $E_s=600\times20/1000=12\unit{mV/m}$.
2. Then $Q=-4.4\times11.5=-50.6\unit{nT/h}$ and $\tau=2.4\,e^{9.74/16.69}=4.30\unit h$.
3. If the input lasted, Dst\* would level off at $Q\tau=-218\unit{nT}$. After 8 hours it is $-218\,(1-e^{-1.86})=-184\unit{nT}$, an intense storm.
4. The field turns north, so $Q=0$ and $\tau=2.4\,e^{9.74/4.69}=19.1\unit h$. A day later Dst\* is $-184\,e^{-24/19.1}=-52\unit{nT}$.

With the energy relation, $50.6\unit{nT/h}$ corresponds to about $4\times10^{11}\unit W$ flowing into the ring current.

![Model response of the ring current, computed with the equation of this section. Top: northward field component in three wind structures. Bottom: the resulting pressure-corrected Dst. The cloud with southward field (solid) gives an intense storm with a fast main phase and a slow recovery. The same cloud with its field reversed (dotted) gives none. An interaction region at 450 km/s followed by a fast stream with a field swinging every six hours (dashed) gives a moderate storm that recovers slowly. The thin dotted line is the storm threshold.](../../../figures/solar-physics/solar-activity-and-heliosphere/geomagnetic-storm-dst-model.svg)

**Check against observation.** In interaction regions the southward field rarely exceeds $20\unit{nT}$, at about $450\unit{km/s}$. Then $E_s=9\unit{mV/m}$ and $Q\tau=-37.4\times4.89=-183\unit{nT}$ is the deepest value a steady input could reach. The strongest such storm found between 1972 and 2005 reached $-161\unit{nT}$.

## Why the aurora moves towards the equator

The auroral oval circles each magnetic pole, on field lines leading to the plasma sheet of the tail. In a storm open flux accumulates, so the polar cap grows, and strong convection carries the plasma sheet closer to the Earth. Both push the oval outwards.

A dipole line that crosses the equator at $LR_E$ meets the surface at magnetic latitude $\Lambda$ with $\cos^2\Lambda=1/L$. An empirical fit for the lowest latitude with aurora overhead, based on storms down to about $-350\unit{nT}$, is

$$
\text{Dst}_\text{min}\approx\left(-2200\cos^6\Lambda+12\right)\unit{nT} .
$$

Since $\cos^6\Lambda=1/L^3$, and the equatorial dipole field also falls as $1/L^3$, the fit says that the edge settles roughly where the storm's depression is $2200/31\,000$, or 7 per cent, of the local dipole field. The storm of the example gives $\cos^6\Lambda=196/2200$, hence $\Lambda=48^\circ$ and $L=2.2$. At $-50\unit{nT}$, $\Lambda=57^\circ$.

People further away see it too. Red oxygen light can come from as high as $400\unit{km}$, which is above the horizon out to $\arccos\left[R_E/(R_E+400\unit{km})\right]=20^\circ$ of arc away, as a glow low in the sky towards the pole.

During a storm the brightest displays come in **substorms**, episodes of half an hour to an hour in which the tail suddenly releases stored magnetic energy.

## How large storms get

The lowest hourly Dst of the modern record is $-589\unit{nT}$, on 14 March 1989. The storm of 2 September 1859 began some 17 hours 40 minutes after Richard Carrington saw a flare. Few magnetometers existed, and published estimates of its Dst run from $-625$ to $-1760\unit{nT}$.

## Common mistakes

- **"Fast wind makes storms."** Speed varies by a factor of two or three, the southward field far more. A fast cloud with northward field gives almost nothing.
- **"The flare causes the storm."** Its light arrives in 8 minutes and affects the ionosphere; the storm waits for the plasma.
- **"Aurora is solar plasma falling in at the poles."** Most auroral electrons come from the tail and are accelerated near the Earth.
- **"Dst measures the danger at a given place."** The largest induced current of its solar cycle in the Finnish gas pipeline, $57\unit A$, came on 29 October 2003, when Dst was barely at the level of an intense storm. The storm of 20 November, with $-422\unit{nT}$, gave only $24\unit A$.

## Connections

This page follows the energy of the [solar wind](../../plasma-physics/fusion-and-space-plasmas/solar-wind.md) and its eruptions into the ring current. What traps the ions there is explained under [magnetic mirrors](../../plasma-physics/basic-concepts/magnetic-mirrors-and-adiabatic-invariants.md). What storms do to satellites, power grids and radio links, and how far ahead they can be predicted, belongs to *space weather*.
