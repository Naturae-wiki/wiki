---
id: plasma-physics/fusion-and-space-plasmas/solar-wind
title: Solar wind
summary: "The continuous outflow of magnetized plasma from the Sun filling the heliosphere."
prerequisites: [plasma-physics/magnetohydrodynamics/mhd-equations]
tags: [plasma-physics, plasma, solar-wind, space-physics, heliosphere, parker-spiral]
aliases: [vento solare, spirale di Parker]
references:
  - title: "Solar wind"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Solar_wind"
    license: "CC-BY-SA-4.0"
    note: "Slow and fast wind speeds, coronal holes, density at 1 au, escape speed 618 km/s, Parker 1958, Alfven surface crossing in 2021."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The tail of ionised gas behind a comet always points almost straight away from the Sun, even when the comet is moving outwards and the tail runs ahead of it. Something is blowing. It is the **solar wind**: a thin plasma, mostly protons and electrons, that streams from the Sun in all directions at hundreds of kilometres per second and carries the Sun's magnetic field with it.

Why should a star leak? Its gravity holds the corona, the hot outer atmosphere, very strongly: the escape speed at the solar surface is $618\unit{km/s}$, while a proton at a million kelvin has a typical speed of only about $130\unit{km/s}$. Eugene Parker's answer, in 1958, was that the corona is too hot to be in equilibrium with the near-vacuum of space. It has to expand, and the expansion passes smoothly through the speed of sound. Space probes confirmed a continuous supersonic wind within a few years.

## What is measured

Typical orders of magnitude at the distance of the Earth, $1\unit{au}=1.496\times10^{11}\unit{m}$, all of which vary from hour to hour:

| Quantity | Typical value |
|---|---|
| Speed $u$ | $300$ to $500\unit{km/s}$ (slow wind), about $750\unit{km/s}$ (fast wind) |
| Proton density $n$ | a few $10^6\unit{m^{-3}}$ |
| Temperature | about $10^5\unit{K}$ |
| Magnetic field $B$ | a few nT |

The fast wind comes from *coronal holes*, regions where the field lines are open to space. The slow wind is denser and more irregular, and is linked to the neighbourhood of closed magnetic structures.

## Why the corona cannot stay at rest

Suppose that it could. Take a spherical corona of protons and electrons at the same uniform temperature $T$. Its pressure is $p=2nk_BT=\rho c^2$, with density $\rho=nm_p$ and

$$
c=\sqrt{\frac{2k_BT}{m_p}}
$$

the isothermal speed of sound ($\mathrm{m/s}$). With $G$ the gravitational constant and $M$ the solar mass, equilibrium requires $c^2\,\dd\rho/\dd r=-\rho GM/r^2$, whose solution is

$$
p(r)=p_0\exp\left[-\frac{GM}{c^2}\left(\frac1{r_0}-\frac1r\right)\right],
$$

with $p_0$ the pressure at the base $r_0$. As $r\to\infty$ the pressure does *not* vanish, because gravity weakens too fast. At $T=10^6\unit{K}$ it tends to about $10^{-5}p_0$. For any reasonable coronal pressure this is far more than the interstellar gas can balance, so the corona must flow outwards.

## Parker's wind

**Assumptions.** Steady, spherically symmetric, radial flow $u(r)$; one uniform temperature; no rotation. The field is radial too, $B_r\propto1/r^2$, so that $\vec J=0$ and the magnetic force vanishes. The [MHD equations](../magnetohydrodynamics/mhd-equations.md) with gravity added become

$$
4\pi r^2\rho u=\dot M,\qquad\rho u\frac{\dd u}{\dd r}=-c^2\frac{\dd\rho}{\dd r}-\rho\frac{GM}{r^2},
$$

where $\dot M$ is the constant mass lost per unit time ($\mathrm{kg/s}$). Differentiating the logarithm of the first,

$$
\frac1\rho\frac{\dd\rho}{\dd r}=-\frac1u\frac{\dd u}{\dd r}-\frac2r .
$$

Insert this into the second, divided by $\rho$, and collect the derivatives of $u$:

$$
\left(u-\frac{c^2}{u}\right)\frac{\dd u}{\dd r}=\frac{2c^2}{r}-\frac{GM}{r^2} .
$$

The right side is negative close to the Sun and positive far away. It vanishes at the **critical radius**

$$
r_c=\frac{GM}{2c^2} .
$$

There the left side must vanish as well: either $\dd u/\dd r=0$ or $u=c$. A flow that starts slowly at the base and accelerates all the way must have $u=c$ exactly at $r_c$. Subsonic inside, supersonic outside, it is a *transonic* solution. The solutions that reach a maximum speed below $c$ and slow down again approach a finite pressure at infinity, like the static corona, and are excluded for the same reason.

Integrate both sides, the left with respect to $u$ and the right with respect to $r$, and fix the constant by $u=c$ at $r=r_c$:

$$
\frac{u^2}{c^2}-\ln\frac{u^2}{c^2}=4\ln\frac r{r_c}+\frac{4r_c}{r}-3 .
$$

The speed follows from the temperature alone. The density at the base does not affect it; it only sets $\dot M$.

There is an analogy with a rocket nozzle, where a gas passes the speed of sound at the narrowest section. Here the area grows everywhere, and gravity plays the part of the converging section.

![Left: speed of Parker's isothermal wind against distance, on a logarithmic scale, for two coronal temperatures. Circles mark the critical points, where the flow becomes supersonic; a hotter corona gives a faster wind with its critical point closer to the Sun. Right: magnetic field lines in the equatorial plane for a wind of 400 km/s, out to 1.5 au. The dotted circle is the Earth's orbit and the arrow shows the Sun's rotation. The thick line reaches the Earth at 47 degrees to the radial direction (dashed)](../../../figures/plasma-physics/fusion-and-space-plasmas/parker-wind-and-spiral.svg)

## The magnetic spiral

Every parcel moves radially, but the Sun turns, with a sidereal period of about $25.4$ days at low latitudes, or $\Omega=2.86\times10^{-6}\unit{s^{-1}}$. The plasma is an excellent conductor. In ideal MHD, parcels that start on one field line stay on it, so the field line rooted at a given spot joins all the parcels that left that spot. A parcel now at distance $r$ left a time $r/u$ ago (neglecting the solar radius), when the spot was at an angle smaller by $\Omega r/u$. At constant $u$, in the equatorial plane,

$$
\varphi(r)=\varphi_0-\frac{\Omega r}{u},\qquad\tan\psi=\frac{|B_\varphi|}{B_r}=r\left|\frac{\dd\varphi}{\dd r}\right|=\frac{\Omega r}{u} .
$$

This is the **Parker spiral**, the shape of the water jets from a rotating garden sprinkler. $\psi$ is the angle between the field and the radial direction. Since $B_r\propto1/r^2$ by conservation of flux, $|B_\varphi|=B_r\,\Omega r/u\propto1/r$: far from the Sun the field is almost azimuthal.

## Worked example: from the corona to the Earth

**Speed.** For $T=10^6\unit{K}$, $c=128\unit{km/s}$ and $r_c=4.0\times10^9\unit{m}$, or $5.8$ solar radii. Solving the equation above at $1\unit{au}$ gives $u=485\unit{km/s}$. For $2\times10^6\unit{K}$ it gives $752\unit{km/s}$. The order of magnitude is right.

**Mass loss.** With $n=5\times10^6\unit{m^{-3}}$ and $u=400\unit{km/s}$ in all directions,

$$
\dot M=4\pi r^2nm_pu=9.4\times10^8\unit{kg/s},
$$

nearly a million tonnes per second, yet only $1.5\times10^{-14}$ solar masses per year. The Sun would need far longer than its lifetime to lose a noticeable fraction of its mass.

**Travel time and spiral angle.** The wind takes $4.3$ days to reach the Earth. The spiral angle there is $\psi=\arctan(1.07)=47^\circ$, and for the fast wind, at $800\unit{km/s}$, $28^\circ$.

**Pressure on obstacles.** The momentum flux is $\rho u^2=1.3\unit{nPa}$. With $B=5\unit{nT}$ the magnetic pressure is a hundred times less, $0.010\unit{nPa}$. The flow is what a planet's magnetic field has to stop.

**The Alfvén surface.** With the same numbers the radial field is $B_r=3.4\unit{nT}$, and $B_r/\sqrt{\mu_0\rho}=33\unit{km/s}$. The flow is about $12$ times faster. Closer in, for constant $u$, $\rho$ and $B_r$ both vary as $1/r^2$, so $B_r/\sqrt{\mu_0\rho}\propto1/r$. The two speeds become equal at about $1\unit{au}/12$, or $18$ solar radii. Inside this **Alfvén surface** the field can force the plasma to turn with the Sun and magnetic disturbances can travel back to it. Outside, Alfvén waves are swept away by the wind and cannot return to the Sun. The estimate is rough, since the wind is still accelerating there. NASA's *Parker Solar Probe* reported its first crossing of this surface in 2021, at a comparable distance.

## Where the wind ends

The momentum flux falls as $1/r^2$. When it is no longer much larger than the pressure of the interstellar medium, the wind slows abruptly in a **termination shock**. If that pressure is of order $0.2\unit{pPa}$, the numbers above give $\sqrt{1.3\times10^{-9}/2\times10^{-13}}\approx80\unit{au}$. *Voyager 1* met the shock at about $94\unit{au}$ in 2004. Beyond it a slow, hot layer extends to the **heliopause**, the boundary with interstellar plasma, which the same probe crossed in 2012 at about $122\unit{au}$. The whole region filled by the solar wind is the **heliosphere**.

## Checks

- **Dimensions.** $GM/c^2$ is $\mathrm{(m^3/s^2)/(m^2/s^2)=m}$.
- **Critical point.** At $r=r_c$ and $u=c$ the integrated equation gives $1-0=0+4-3$.
- **Cold corona.** As $T\to0$, $r_c\to\infty$ and the speed at the base tends to zero: a cold atmosphere stays bound.
- **No rotation.** For $\Omega\to0$ the spiral becomes radial.

## Common mistakes and limits

- **Imagining single protons evaporating.** Few particles have the escape speed. The wind is a fluid, pushed out by its pressure gradient.
- **Taking the isothermal model literally.** A constant temperature requires heat to be supplied all the way out. The energy comes from below, probably carried by waves or released by reconnection, and how it is deposited is still an open question. The model predicts, for instance, that a hotter source always gives faster wind, whereas the fast wind comes from regions where the electrons are relatively cool.
- **Reading the spiral as the path of the plasma.** Parcels move radially. The spiral is the line joining parcels from the same source at one instant.
- **Assuming a single fluid with one temperature.** At $1\unit{au}$ collisions are rare, and protons, electrons and heavier ions have different temperatures.

## Connections

The wind applies the [MHD equations](../magnetohydrodynamics/mhd-equations.md) to a flow that changes from subsonic to supersonic and from field-dominated to flow-dominated. The argument for the spiral is *frozen-in magnetic flux* on the largest accessible scale, and the wind is full of *Alfven waves*. Where it meets a magnetised planet it carves out *planetary magnetospheres*, whose size follows from balancing $\rho u^2$ against magnetic pressure.
