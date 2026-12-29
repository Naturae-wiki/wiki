---
id: solar-physics/solar-activity-and-heliosphere/parker-spiral-and-heliospheric-current-sheet
title: The Parker spiral and heliospheric current sheet
summary: The spiral shape of the interplanetary magnetic field, the warped current sheet and corotating interaction regions.
prerequisites: [solar-physics/solar-activity-and-heliosphere/sources-of-the-fast-and-slow-solar-wind]
tags: [solar-physics, solar-wind, heliosphere, magnetic-field, space-physics]
aliases: [spirale di Parker, strato di corrente eliosferico, regioni di interazione corotanti]
references:
  - title: "Solar wind stream interaction regions throughout the heliosphere"
    author: I. G. Richardson
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6390897/
    license: CC-BY-4.0
    note: Checked spiral angles, IMP 1 sectors, tilt over the cycle, structure, deflections and shock statistics of interaction regions, evolution beyond 1 au, Ulysses latitudes.
  - title: "The multi-scale nature of the solar wind"
    author: D. Verscharen, K. G. Klein, B. A. Maruca
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6934245/
    license: CC-BY-4.0
    note: Checked the latitude dependence of the Parker angle, the effective corotation radius of 10 to 20 solar radii and the radial scalings of the field.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Sun turns once in about 25 days while its wind blows straight outwards. The wind carries the solar magnetic field with it, but the feet of the field lines stay on the rotating Sun, so the lines are wound into spirals. That is the **Parker spiral**, and it is the skeleton of interplanetary space. Two more structures grow on it. Field pointing away from the Sun fills one hemisphere and field pointing towards it fills the other; the surface between them is the **heliospheric current sheet**, wavy because the Sun's magnetic axis is tilted. And where fast wind follows slow wind along the same direction it runs into it, and squeezes both into a spiral ridge, a **corotating interaction region**.

All three are patterns that turn with the Sun although no plasma goes round with them. From the Earth, which moves slowly round the Sun in the same sense, they are seen to pass again and again, about every 27 days.

## The spiral at every latitude

The equatorial spiral was derived with the [solar wind](../../plasma-physics/fusion-and-space-plasmas/solar-wind.md). A second route covers all latitudes at once. Go to the frame that rotates with the Sun at angular speed $\Omega$. In it the source is at rest and the flow is steady, with velocity

$$
\vec v\,'=v\,\vers r-\Omega r\sin\theta\,\vers\varphi ,
$$

where $v$ is the wind speed, taken as constant, $\theta$ the angle from the rotation axis and $\varphi$ the longitude, counted in the sense of rotation. All the plasma from one spot follows one streamline of this flow. Field lines are frozen into the plasma, and the line rooted in that spot threads all that plasma, so it coincides with the streamline: $\vec B$ is parallel to $\vec v\,'$. Taking the ratio of components,

$$
\tan\psi=\frac{|B_\varphi|}{|B_r|}=\frac{\Omega r\sin\theta}{v}.
$$

The field lines lie on cones of constant $\theta$, like wire wound on a funnel. Over the poles $\sin\theta=0$ and they are straight. Conservation of flux gives $B_r\propto1/r^2$, hence

$$
B=|B_r|\sqrt{1+\left(\frac{\Omega r\sin\theta}{v}\right)^2},
$$

which falls as $1/r^2$ near the Sun and as $1/r$ far away, except along the axis.

The derivation measures $r$ from the centre. In reality the field forces the corona to turn with the Sun out to some distance, and observations put the effective start of the winding at 10 to 20 solar radii. This shortens $r$ by 5 to 9 percent at the Earth and by a negligible amount further out.

## Worked example: the field from Mercury to Neptune

Take $\Omega=2\pi/25.38\unit{d}=2.865\times10^{-6}\unit{s^{-1}}$, $v=400\unit{km/s}$ and an illustrative $B_r=3\unit{nT}$ at $1\unit{au}$. In the equatorial plane $\Omega r/v=1.072$ at $1\unit{au}$, and it grows in proportion to $r$.

| Planet | $r$ (au) | $\psi$ | $\lvert B_r\rvert$ (nT) | $B$ (nT) |
|---|---|---|---|---|
| Mercury | 0.387 | $22.5^\circ$ | 20.0 | 21.7 |
| Earth | 1 | $47.0^\circ$ | 3.00 | 4.40 |
| Jupiter | 5.2 | $79.8^\circ$ | 0.111 | 0.63 |
| Neptune | 30 | $88.2^\circ$ | 0.0033 | 0.107 |

Check Jupiter by hand: $1.072\times5.2=5.57$, $\arctan5.57=79.8^\circ$, $3/5.2^2=0.111$ and $0.111\sqrt{1+5.57^2}=0.63$.

At the outer planets the field is almost a set of circles. At latitude $60^\circ$, where $\sin\theta=0.5$, the angle at $1\unit{au}$ is only $28^\circ$. For fast wind of $750\unit{km/s}$ the equatorial angle at the Earth is $30^\circ$.

The spiral also sets the path of energetic particles, which are guided by the field. With $a=\Omega/v$ the length of the line from the Sun to distance $r$ is

$$
L=\int_0^r\sqrt{1+a^2r'^2}\,\dd r'=\frac r2\left[\sqrt{1+a^2r^2}+\frac{\operatorname{arsinh}(ar)}{ar}\right],
$$

which is $1.17\unit{au}$ for the Earth. And since the line that reaches us bends back by $1.072\unit{rad}=61^\circ$, its foot lies about $60^\circ$ west of the centre of the solar disc, not at the centre.

## Sectors and the current sheet

In the winter of 1963 to 1964 the IMP 1 satellite confirmed the spiral. It also found that the field points outward along it for several days, then flips and points inward, with the same pattern on the next rotation. These **sectors** are explained by the magnetic structure of the corona. Near solar minimum the Sun is roughly a dipole. Open field from one polar [coronal hole](sources-of-the-fast-and-slow-solar-wind.md) points outward, from the other inward, and the two meet above the streamer belt. If the dipole axis were along the rotation axis, the boundary would be the equatorial plane. With a tilt $\alpha$ it is a tilted plane near the Sun, crossing latitude $\lambda$ at solar longitude $\Phi$ with

$$
\tan\lambda=\tan\alpha\,\sin\Phi ,
$$

which follows from $\vec n\cdot\vec r=0$ for a normal $\vec n$ inclined by $\alpha$. Each point of this boundary is then carried out radially at constant latitude. What is at $r$ now left the Sun a time $r/v$ earlier, so in a fixed direction

$$
\Phi=\Phi_0+\frac{\Omega r}{v}-\Omega t .
$$

The tilted plane becomes a corrugated surface, often likened to a ballerina's skirt. Its folds are one rotation of travel apart: $400\unit{km/s}\times25.38\unit{d}=5.9\unit{au}$. The sheet stays between latitudes $-\alpha$ and $+\alpha$.

![Left: the equatorial plane with a sector of fast wind (solid field lines) in slow wind (dashed). Rotation is anticlockwise. If the streams could cross freely they would overlap in the region marked as compressed, ahead of the fast stream, and leave a gap in the region marked as rarefied behind it. Right: the current sheet of a dipole tilted by 20 degrees in a 400 km/s wind, whose folds repeat every 5.9 au between the dashed cones.](../../../figures/solar-physics/solar-activity-and-heliosphere/parker-spiral-streams-and-current-sheet.svg)

A simple tilted dipole gives an observer near the equator two crossings per rotation, hence two sectors. IMP 1 saw four, a sign that the sheet had extra warps from the quadrupole part of the field. The tilt is small around minimum and grows large as activity rises. At maximum the dipole reverses, and the outward field changes hemisphere.

**Why a current?** Across the sheet $\vec B$ reverses while keeping its strength. Ampère's law for a narrow loop straddling it gives a current per unit width $K=2B/\mu_0$. For $B=4.4\unit{nT}$, $K=7.0\times10^{-3}\unit{A/m}$: tiny, but the sheet is huge. The radial part of the current, for a flat sheet, is

$$
I=2\pi r\,\frac{2|B_\varphi|}{\mu_0}.
$$

Since $|B_\varphi|\propto1/r$, $I$ is the same at every distance. With $|B_\varphi|=3.2\unit{nT}$ at $1\unit{au}$, $I=4.8\times10^9\unit A$. It returns as a weak current spread through both hemispheres.

## When fast wind catches slow wind

A fast stream and the slow wind emitted before it in the same direction must meet. If the slow parcel leaves a time $\tau$ earlier, the distances agree at

$$
r=\frac{\tau\,v_\text s v_\text f}{v_\text f-v_\text s}.
$$

For $400$ and $750\unit{km/s}$ and $\tau=1\unit d$ this is $0.50\unit{au}$. The two plasmas have different field lines frozen in, so they cannot pass through each other. They pile up instead. From front to back an observer meets undisturbed slow wind, slow wind compressed and accelerated, a thin *stream interface*, fast wind compressed and slowed, then undisturbed fast wind. Density and field peak in the compressed layers; at the interface density drops and temperature rises. Behind the stream the opposite happens: fast wind runs away from slow wind and leaves a rarefaction.

The ridge lies along a spiral, so its pressure pushes at an angle to the radius. Slow wind is deflected in the sense of rotation, fast wind the other way, and this reversal marks the passage of the interface.

The two edges of the region advance into the winds as pressure waves. The speed of such waves in the plasma falls with distance, and the edges steepen into a *forward* shock in the slow wind and a *reverse* shock in the fast. At $1\unit{au}$, in 1995 to 2004, about 17 percent of the regions had the first and 6 percent the second. At several au pairs are typical. Between about 5 and 10 au neighbouring regions merge, and the stream pattern fades.

Ulysses mapped the third dimension. Climbing southwards in the early 1990s it stopped meeting the current sheet beyond latitude $28^\circ$, and stopped alternating between slow and fast streams at about $40^\circ$.

## Checks

- **No rotation.** For $\Omega\to0$, $\psi=0$, $L=r$, the sheet is a plane, and streams never meet, because each direction has its own speed.
- **No tilt.** For $\alpha=0$ the sheet is flat, and an observer on one side of it sees one sector.
- **Equal speeds.** For $v_\text f\to v_\text s$ the meeting point goes to infinity.

## Common mistakes and limits

- **"The plasma spirals outward."** It moves almost radially. At $1\unit{au}$ the pattern sweeps past at $\Omega r=429\unit{km/s}$; the plasma's sideways motion is far smaller.
- **"27 days is the Sun's rotation period."** It is the period seen from the moving Earth: $1/(1/25.38-1/365.25)=27.3\unit d$.
- **Taking the sheet for the stream interface.** The first separates magnetic polarities and lies inside slow wind. The second separates wind types, and typically arrives hours to a day or so later.
- **Expecting the spiral at every moment.** It is an average. Waves, turbulence and *coronal mass ejections* swing the field far from it.

## Connections

Here the streams of the previous page meet rotation. Interaction regions compress the field that reaches the Earth and drive recurrent *geomagnetic storms*, the connection $60^\circ$ west matters for *solar energetic particles*, and the tightly wound field is what the outer *heliosphere* compresses at its boundary.
