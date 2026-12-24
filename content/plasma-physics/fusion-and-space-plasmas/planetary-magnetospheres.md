---
id: plasma-physics/fusion-and-space-plasmas/planetary-magnetospheres
title: Planetary magnetospheres
summary: "Regions dominated by a planet's magnetic field and shaped by interaction with the solar wind."
prerequisites: [plasma-physics/fusion-and-space-plasmas/solar-wind]
tags: [plasma-physics, plasma, magnetosphere, space-physics, magnetopause, space-weather]
aliases: [magnetosfera, magnetosfere planetarie]
references:
  - title: "Magnetosphere"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Magnetosphere"
    license: "CC-BY-SA-4.0"
    note: "Surface fields and magnetopause distances of the planets, regions and their names, Explorer 1 in 1958, Gold's term of 1959, magnetopause seen by Explorer 12 in 1961, induced magnetospheres."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A stone in a stream parts the water: a bow wave forms in front, the current slides past the sides, and a long wake trails behind. The [solar wind](solar-wind.md) is a stream of magnetised plasma, and a planet with a magnetic field is such an obstacle. What the wind strikes, however, is not the planet but its field, tens of thousands of kilometres above the surface in the case of the Earth. The cavity that the field keeps open in the wind is the planet's **magnetosphere**.

The word is misleading in two ways. A magnetosphere is not a sphere: it is blunt on the side facing the Sun and drawn out into a long tail on the other. Nor is it a perfect shield, since some energy and plasma get in, and feed the aurora and magnetic storms.

## Why there is a boundary

In a highly conducting plasma, field lines and plasma move together. This is the *frozen-in* property of ideal MHD, and it holds well in the solar wind. Plasma from the Sun is threaded by solar field lines, plasma near the planet by planetary ones, and to a first approximation the two cannot mix. They press on each other across a thin surface, the **magnetopause**.

Particles give the same picture. A proton of the wind that enters the planet's field is turned round after half a Larmor circle and sent back. Electrons turn in the opposite sense, so a sheet of electric current flows along the boundary. The current cancels the planet's field outside and strengthens it inside.

**Assumptions for the calculation.** The planet's field is that of a dipole perpendicular to the wind, with strength $B_s$ (in $\mathrm{T}$) at the equator on the surface, of radius $R_p$. At distance $r$ in the equatorial plane the dipole alone gives

$$
B_\text{dip}(r)=B_s\left(\frac{R_p}r\right)^3.
$$

The wind has mass density $\rho$ and speed $u$. Its thermal and magnetic pressures are small compared with $\rho u^2$, and the pressure of the plasma inside the magnetosphere is neglected.

**The field just inside.** Treat the magnetopause near its nose as a plane at distance $d$ from the planet, with no field beyond it. Take $x$ from the planet towards the Sun and $z$ along the dipole axis. No line may cross the plane, so $B_x$ must vanish there. This is achieved by adding an *image*: an equal, parallel dipole at $x=2d$. A dipole along $z$ gives, at a point at distance $s$ from it with coordinates $(x',z)$ relative to it, $B_x\propto3x'z/s^5$ and $B_z\propto(3z^2-s^2)/s^5$. On the plane, $x'=d$ for the real dipole and $x'=-d$ for the image, with the same $s$. So the two $B_x$ cancel, and the two $B_z$ are equal and add. The boundary current doubles the field:

$$
B(d)=2B_\text{dip}(d).
$$

**The balance.** The wind stops at the nose and delivers a pressure close to its momentum flux, $\rho u^2$. (The exact coefficient depends on the flow behind the shock and is a little under 1.) Set this equal to the magnetic pressure inside:

$$
\rho u^2=\frac{\left[2B_s(R_p/d)^3\right]^2}{2\mu_0}=\frac{2B_s^2}{\mu_0}\left(\frac{R_p}{d}\right)^6 ,
$$

and solve for the **stand-off distance**

$$
\boxed{\;\frac d{R_p}=\left(\frac{2B_s^2}{\mu_0\rho u^2}\right)^{1/6}\;}
$$

The power $1/6$ is the most important feature. Because the magnetic pressure of a dipole varies as $1/r^6$, the boundary is stiff: a large change of the wind moves it only a little.

## Worked example: the Earth

With $B_s=3.1\times10^{-5}\unit{T}$, a wind of $5\times10^6$ protons per cubic metre and $u=400\unit{km/s}$, the momentum flux is $\rho u^2=1.34\unit{nPa}$ and

$$
\frac d{R_E}=\left(\frac{2\,(3.1\times10^{-5})^2}{4\pi\times10^{-7}\times1.34\times10^{-9}}\right)^{1/6}=10.2 .
$$

The observed value is about $10$ Earth radii, some $64\,000\unit{km}$ from the centre. Just inside the boundary the field is $58\unit{nT}$, ten times that of the wind.

**A storm.** Suppose that a cloud of plasma ejected by the Sun raises $\rho u^2$ tenfold. The distance is divided by $10^{1/6}=1.47$, and falls to $7.0\,R_E$. Geostationary satellites orbit at $6.6\,R_E$, normally well inside the magnetosphere. A slightly stronger storm leaves them, on the day side, exposed to the wind.

## The planets compared

If the wind has constant speed and its density falls as the inverse square of the distance from the Sun, the same formula applies to all the planets:

| Planet | $B_s$ ($\unit{\mu T}$) | Distance (au) | $d/R_p$ calculated | $d/R_p$ typical |
|---|---|---|---|---|
| Mercury | about 0.2 | 0.39 | 1.4 | 1.5 |
| Earth | 31 | 1 | 10.2 | 10 |
| Jupiter | 428 | 5.2 | 42 | 70 |
| Saturn | 22 | 9.6 | 19 | 20 |
| Uranus | 23 | 19.2 | 25 | 18 |
| Neptune | 14 | 30.1 | 24 | 24 |

For a model with no adjustable parameters the agreement is remarkable, but it should not be over-read: the wind varies, and Uranus and Neptune have been visited by a single probe. Their dipoles are also strongly tilted and off-centre.

**Jupiter is the instructive exception.** Its magnetosphere is typically about 1.7 times as large as calculated, because the assumption of negligible internal pressure fails. The volcanic moon Io supplies about a tonne of material per second, which is ionised and dragged round by the planet's rapid rotation. The hot plasma, pushed outwards as in a centrifuge, inflates the field. It also makes the boundary softer than a sixth-root law: it moves a long way when the wind changes.

![Left: section of an Earth-like magnetosphere through the Sun–planet line and the poles, with the Sun on the left. Field lines (thin) are traced in a simple model of a dipole, a compressing field and a current sheet in the tail. They are compressed by day and drawn out by night. Lines that reach the magnetopause (thick) are cut there, because the simple model does not confine them exactly. The outer dashed curve is the bow shock, sketched. Right: calculated distance of the magnetopause from the planet, in planetary radii, against the typical one, on logarithmic scales; the dashed line marks equality. Jupiter lies well above it](../../../figures/plasma-physics/fusion-and-space-plasmas/magnetosphere-model.svg)

## From the outside in

- **Bow shock.** The wind is faster than any magnetohydrodynamic wave that could warn it of the obstacle. It therefore slows abruptly at a shock, for the Earth some three radii ahead of the magnetopause. Collisions are far too rare to produce it. Fields and waves do the work: it is a *collisionless* shock.
- **Magnetosheath.** The layer of slowed, compressed and heated wind that flows round the magnetopause.
- **Cusps.** Two funnels, near the magnetic poles, between lines closed on the day side and lines swept back into the tail. Here plasma of the magnetosheath can come down directly.
- **Tail.** Two **lobes** of nearly parallel field, pointing towards the Earth in the north and away from it in the south, separated by the **plasma sheet**, where a current flows across the tail. The Earth's tail extends for hundreds of radii.
- **Inner region.** Energetic particles trapped on dipole lines, as in a magnetic bottle, form the **radiation belts**, discovered with Explorer 1 in 1958. Their drift round the planet makes the ring current. In the same space lies the **plasmasphere**, dense, cold plasma that rises from the ionosphere and rotates with the planet.

**How wide is the tail?** The lines in one lobe all come from one polar cap. For a cap of angular radius $15^\circ$ and a field of $60\unit{\mu T}$, the flux is $\pi(R_E\sin15^\circ)^2B=5.1\times10^8\unit{Wb}$. With $20\unit{nT}$ in the lobe, it needs an area of $2.6\times10^{16}\unit{m^2}$. A semicircle of that area has radius $20\,R_E$, twice the stand-off distance and of the observed size.

## How energy gets in

If the frozen-in rule were exact, the wind would slide past. It fails in thin current sheets, where lines of different origin can break and rejoin: *magnetic reconnection*. At the nose the Earth's field points north. When the field carried by the wind points *south*, the two are opposite and reconnect readily. James Dungey described the resulting cycle in 1961:

1. a line of the Earth joins one of the wind, and becomes *open*, with one end on the Earth and the other in space;
2. the wind drags it over the pole into the tail, where flux accumulates;
3. the lines of the two lobes reconnect in the plasma sheet;
4. the closed line contracts towards the Earth, heating the plasma, and returns to the day side.

Part of the plasma is hurled along the lines into the upper atmosphere. Electrons, accelerated further by electric fields along $\vec B$, excite oxygen and nitrogen, and the result is the **aurora**. When reconnection in the tail is sudden, the event is called a *substorm*.

The power available is large. Through a disc of radius $15\,R_E$ the wind carries the kinetic power $\tfrac12\rho u^3\times\pi(15R_E)^2=7.7\times10^{12}\unit{W}$. A few per cent of it, captured when the wind's field points south, amounts to hundreds of gigawatts.

## Wind-driven or rotation-driven?

The cycle just described sweeps plasma sunwards through the inner tail. Seen from the planet, it corresponds to an electric field $E_c$, uniform to a first approximation and equal to a fraction, say 15%, of the field $uB_\text{sw}$ of the wind. The ionosphere, dragged by the atmosphere, tries instead to make the plasma rotate with the planet at angular velocity $\Omega$. Since $\vec E=-\vec v\times\vec B$, rotation corresponds to a field of size $\Omega rB_s(R_p/r)^3$. On the dusk side the two motions are opposed, and they cancel where

$$
\Omega B_s\frac{R_p^3}{r^2}=E_c\qquad\Longrightarrow\qquad r_s=\sqrt{\frac{\Omega B_sR_p^3}{E_c}} .
$$

Inside about $r_s$, rotation wins and the plasma is retained.

- **Earth**, $B_\text{sw}=5\unit{nT}$: $E_c=0.3\unit{mV/m}$ and $r_s=6.9\,R_E$, less than the size of the magnetosphere. The outer part is driven by the wind.
- **Jupiter**, ten-hour rotation, $B_\text{sw}\approx1\unit{nT}$: $E_c=0.06\unit{mV/m}$ and $r_s\approx300$ radii, several times the distance of the magnetopause. Rotation dominates everywhere on the day side.

## Planets without a field

Venus has no measurable global field, yet its atmosphere does not meet the wind unprotected. Solar ultraviolet light ionises the upper atmosphere, and this conducting layer resists the entry of the wind's field lines. They pile up in front and drape round the planet, forming an **induced magnetosphere**, small and close to the planet. Mars is similar, with patches of magnetised crust that add local bubbles of field.

## Checks

- **Dimensions.** $B^2/\mu_0$ and $\rho u^2$ are both pressures, so $d/R_p$ is a pure number. For $r_s$: $\mathrm{s^{-1}\,T\,m^3/(V/m)=m^2}$, since $1\unit{V/m}=1\unit{T\,m/s}$.
- **No wind.** For $\rho u^2\to0$, $d\to\infty$: the dipole fills space.
- **Weak field.** The formula gives $d<R_p$ if $B_s<\sqrt{\mu_0\rho u^2/2}$, or $29\unit{nT}$ at the Earth's distance. The wind would then reach the atmosphere or the surface.

## Common mistakes

- **Forgetting the factor 2 in the field.** The dipole alone would give $8.1\,R_E$.
- **"The field stops the wind by absorbing it."** Most of the wind is deflected round the cavity.
- **"Auroras are solar particles falling straight in at the poles."** Most auroral electrons come from the plasma sheet, on the night side. They light up an oval round the pole.
- **Treating the boundary as fixed.** It moves by thousands of kilometres in minutes as the wind changes.

## Connections

The momentum flux and field of the [solar wind](solar-wind.md) fix the outer boundary; the [MHD equations](../magnetohydrodynamics/mhd-equations.md) supply the magnetic pressure and the frozen-in rule. *Dynamo theory* explains where planetary fields come from, *magnetic reconnection* how the boundary opens, and *guiding centre drifts* and *magnetic mirrors* how the radiation belts and the ring current hold their particles.
