---
id: oceanography/waves-and-tides/tidal-dissipation
title: "Tidal dissipation and the Earth-Moon system"
summary: "Where tidal energy is lost, the slowing of Earth's rotation, the recession of the Moon and tidal energy resources."
prerequisites: [oceanography/waves-and-tides/ocean-tides]
tags: [oceanography, tides, tidal-friction, earth-rotation, moon, tidal-power]
aliases: [dissipazione mareale, attrito delle maree, allontanamento della Luna]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Tidal acceleration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tidal_acceleration"
    license: "CC-BY-SA-4.0"
    note: "Energy budget 3.78, 3.64 and 0.121 TW, recession 38.30 mm/yr (1970-2015), day lengthening 2.4 and 1.72 ms per century, rebound effect, rhythmites of 620 million years ago."
  - title: "Tide"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tide"
    license: "CC-BY-SA-4.0"
    note: "Total dissipation about 3.75 TW, mostly marine; at least 0.11 TW in the solid Earth."
  - title: "Tidal power"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tidal_power"
    license: "CC-BY-SA-4.0"
    note: "Barrages and stream turbines, La Rance (1966, 240 MW peak, 57 MW mean), Sihwa (2011, 254 MW)."
---

Every tide that races through a strait rubs against the sea floor, stirs up eddies and ends as a trace of heat. The energy must come from somewhere, and it does not come from the Moon, which is gaining energy. It comes from the spin of the Earth. Tidal friction is a brake, extremely gentle but always on: it makes the days longer, and by the same action it pushes the Moon slowly away.

## The energy budget

Friction delays the response of the ocean. The Earth turns faster than the Moon moves along its orbit, so the tide, averaged over the irregular pattern of the real [ocean tides](ocean-tides.md), is carried slightly ahead of the Moon. The Moon pulls back on the excess of water and exerts a torque $\mathcal T$ that opposes the rotation. By Newton's third law the water pulls the Moon forward with the same torque.

Let $\Omega$ be the angular velocity of the Earth and $n$ that of the Moon in its orbit. The rotation loses energy at the rate $\mathcal T\Omega$, and the orbit gains $\mathcal Tn$. The difference is turned into heat:

$$
D=\mathcal T(\Omega-n).
$$

Since $n/\Omega=1/27.4$, the orbit receives only a few per cent. Estimates for the present, including the tides raised by the Sun, give about $3.8\unit{TW}$ taken from the rotation, of which $0.12\unit{TW}$ goes to the Moon's orbit and about $3.6\unit{TW}$ is dissipated. The $M_2$ tide alone accounts for about $2.5\unit{TW}$. Nearly all the loss is in the ocean; the flexing of the solid Earth takes some three to five per cent.

## Where the energy is lost

**Shallow seas.** The turbulent stress of a current $u$ on the sea floor is $\rho C_\text{D}|u|u$, with $C_\text{D}$ about $2.5\times10^{-3}$ (a typical value for the sea bed). The work done against it per unit area and time is $\rho C_\text{D}|u|^3$. For a tidal current $u=u_0\cos\omega t$ the mean of $|\cos|^3$ over a cycle is $4/(3\pi)=0.42$, so

$$
\overline D_\text{b}=\frac{4}{3\pi}\,\rho C_\text{D}u_0^3 .
$$

The cube decides everything. With $u_0=1\unit{m/s}$, as in vigorous shelf seas, $\overline D_\text{b}=1.1\unit{W/m^2}$. With $u_0=2\unit{cm/s}$, a value of the order of open-ocean tidal currents, it is $9\times10^{-6}\unit{W/m^2}$; over the entire ocean, $3.6\times10^{14}\unit{m^2}$, that makes only $3\unit{GW}$. To lose $1\unit{TW}$ by bottom friction one needs an area of $9\times10^5\unit{km^2}$ with currents of $1\unit{m/s}$. A few regions therefore do much of the work, among them the European shelf, the Patagonian shelf and the Bering Sea.

**The deep ocean.** Bottom friction there is negligible, but another process is not. Over ridges and slopes the tide loses energy to [internal waves](internal-waves-in-the-ocean.md), which later break and contribute to [ocean mixing](../circulation/ocean-mixing.md). Most of the total is attributed to the shallow seas.

## The Moon moves away

Treat the orbit as a circle of radius $a$, with $M$ and $m$ the masses of the Earth and the Moon and $\mu=Mm/(M+m)$ the reduced mass. The orbital angular momentum follows from Kepler's third law, $n^2a^3=G(M+m)$:

$$
L=\mu na^2=\mu\sqrt{G(M+m)\,a}.
$$

A torque changes it by $\mathcal T=\dd L/\dd t$. Differentiating the square root,

$$
\mathcal T=\frac{L}{2a}\,\frac{\dd a}{\dd t} .
$$

The recession has been measured. Laser pulses reflected by mirrors left on the Moon give, for 1970-2015, $\dd a/\dd t=38.30\pm0.08\unit{mm/yr}=1.21\times10^{-9}\unit{m/s}$. As the Moon rises to a wider orbit it moves *more slowly*: its potential energy grows by twice what its kinetic energy loses.

**Worked example: weighing the friction from the orbit.** With $M=5.97\times10^{24}\unit{kg}$, $m=7.35\times10^{22}\unit{kg}$ and $a=3.844\times10^8\unit{m}$, $n=2.665\times10^{-6}\unit{rad/s}$ and $L=2.86\times10^{34}\unit{kg\,m^2/s}$. Then

$$
\mathcal T=\frac{2.86\times10^{34}\times1.21\times10^{-9}}{2\times3.844\times10^8}\unit{N\,m}=4.5\times10^{16}\unit{N\,m}.
$$

The power given to the orbit is $\mathcal Tn=0.12\unit{TW}$, equal to the value quoted above. The power taken from the rotation, with $\Omega=7.292\times10^{-5}\unit{rad/s}$, is $\mathcal T\Omega=3.3\unit{TW}$. The remaining $0.5\unit{TW}$ of the $3.8$ belongs to the tides raised by the Sun, which slow the Earth without acting on the Moon.

## The day grows longer

The total torque on the Earth, Sun included, is $3.78\times10^{12}\unit{W}/\Omega=5.2\times10^{16}\unit{N\,m}$. The moment of inertia is $C=0.3307\,MR^2=8.02\times10^{37}\unit{kg\,m^2}$ ([Earth's internal structure](../../geophysics/solid-earth/earths-internal-structure.md)). If $C$ is constant, $\dd\Omega/\dd t=-\mathcal T/C=-6.5\times10^{-22}\unit{rad/s^2}$. The period $P=2\pi/\Omega$ then grows at the rate

$$
\frac{\dd P}{\dd t}=\frac{P^2}{2\pi}\,\frac{\mathcal T}{C}=\frac{(86164\unit{s})^2}{2\pi}\times6.5\times10^{-22}\unit{s^{-2}}=7.6\times10^{-13},
$$

that is, $2.4\unit{ms}$ per century, the tidal value derived from the lunar data.

Ancient records of eclipses, over the last 2700 years, give less: $1.72\pm0.03\unit{ms}$ per century. The main reason is that $C$ is not constant. The land once pressed down by the ice sheets is still rising, mass is moving towards the poles, and the Earth spins up by about $0.6\unit{ms}$ per century, like a skater drawing in their arms. The match is approximate, and exchanges of angular momentum with the atmosphere and the core add irregular changes over years and decades.

A millisecond seems nothing, but the delay accumulates. If each day exceeds the preceding one by a constant amount, the error of the Earth as a clock grows as the square of time: about $31\unit{s}\times T^2$, with $T$ in centuries. Over 20 centuries it reaches $12\,400\unit{s}$, more than three hours, enough to move the track of an eclipse by some $50^\circ$ of longitude.

## The past, and why it was not the same

The tide-raising force varies as $a^{-3}$. So does the height of the tide, and the torque, which is the force acting on the displaced water, varies as $a^{-6}$ if the friction properties of the ocean stay the same. Since $L\propto a^{1/2}$, $\dd a/\dd t\propto a^{1/2}a^{-6}=a^{-11/2}$. Integrating back from today, the distance would have been zero a time

$$
t=\frac{2}{13}\,\frac{a}{\dd a/\dd t}=\frac{2}{13}\times\frac{3.844\times10^8\unit{m}}{0.0383\unit{m/yr}}=1.5\times10^9\unit{years}
$$

ago. The Moon is about three times older. The assumption must be wrong: the present friction is unusually strong, perhaps because the shapes of today's oceans are close to resonance with the tides.

![Left: mean dissipation by bottom friction against the amplitude of the tidal current, from the formula in the text. Right: distance of the Moon in the past if the recession had always been that of today (dotted) or had varied with distance at constant friction properties (blue), which brings the Moon to the Earth 1.5 billion years ago. The point is from tidal sediments 620 million years old](../../../figures/oceanography/waves-and-tides/bottom-dissipation-and-lunar-distance.svg)

Sediments confirm it. Layers of sand and silt deposited by tides 620 million years ago record a day of $21.9\pm0.4$ hours and a mean recession since then of only $2.17\pm0.31\unit{cm/yr}$. The two figures can be compared. The recession makes the Moon $1.35\times10^7\unit{m}$ closer at that time, and its angular momentum smaller by $5.0\times10^{32}\unit{kg\,m^2/s}$. Given to the Earth, this raises $\Omega$ by $6.3\times10^{-6}\unit{rad/s}$ and shortens the day to $22.1$ hours. The solar tide, left out here, would shorten it a little more. The agreement is good.

## Tidal power

A **barrage** closes a basin of area $A$. If it fills at high tide and is emptied at low tide, with a range $r$, the water of mass $\rho Ar$ falls on average by $r/2$, and the energy available per emptying is $\tfrac12\rho gAr^2$. For $A=10\unit{km^2}$ and $r=8\unit{m}$ this is $3.2\times10^{12}\unit{J}$, a mean of $72\unit{MW}$ over $12.42\unit{h}$ before losses. The plant of La Rance, in France, running since 1966, delivers $57\unit{MW}$ on average with a peak of $240\unit{MW}$; that of Sihwa Lake, in South Korea, opened in 2011, has a capacity of $254\unit{MW}$.

**Stream turbines** use the kinetic energy of the current, with a power per unit area of $\tfrac12\rho u^3$: $8\unit{kW/m^2}$ at $2.5\unit{m/s}$. Both depend steeply on the tide, as $r^2$ and as $u^3$, so good sites are few. The output varies with the hour and the spring-neap cycle, but it can be predicted years ahead. The natural dissipation of a few terawatts gives the scale of the resource, of which only a small part is accessible.

## Common mistakes

- **Saying that the Moon supplies the energy.** The rotation of the Earth does; the Moon receives a small share.
- **Extrapolating today's recession to the past.** The rate depends on the distance and on the shape of the oceans.
- **Attributing leap seconds to the growth of the day in recent years.** They arise mainly because the day is already slightly longer than 86,400 SI seconds.
