---
id: mechanics/gravitation-and-central-forces/tides
title: "Tides"
summary: "Tidal forces as differences of gravity across a body, with the two daily tides."
prerequisites: [mechanics/gravitation-and-central-forces/gravitational-field]
tags: [gravity, tides]
aliases: [maree]
references:
  - title: "Tide"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tide"
    license: "CC-BY-SA-4.0"
    note: "Interval between high tides, equilibrium ranges for Moon and Sun, spring and neap tides, why the ocean is not in equilibrium, Bay of Fundy."
  - title: "Tidal acceleration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tidal_acceleration"
    license: "CC-BY-SA-4.0"
    note: "Recession of the Moon, lengthening of the day from tides alone and as observed, lead of the tidal bulges."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Twice a day the sea rises and falls along most coasts. The Moon is the main cause, but not simply because it "pulls the water up": if that were all, there would be one high tide a day, on the side facing the Moon. The key is that the Moon pulls the whole Earth, and pulls its parts unequally. The near side is drawn more strongly than the centre, and the centre more strongly than the far side. What we notice on the Earth, which is itself falling towards the Moon, is only the *difference*. That difference stretches the Earth and its oceans along the line to the Moon, on both sides at once.

## Falling together

Let the Moon, of mass $M$ in kilograms, be at distance $d$ from the Earth's centre, in metres. Its [gravitational field](gravitational-field.md) at the centre has magnitude $GM/d^2$, and the Earth as a whole accelerates at this rate. An observer moving with the Earth is in free fall, like an astronaut in orbit, and does not feel this common acceleration ([non-inertial frames](../kinematics/non-inertial-frames.md)).

At a point displaced by $\vec s$ from the centre, the field of the Moon is slightly different. The **tidal acceleration**, in $\mathrm{m/s^2}$, is what remains after subtracting the common part:

$$
\vec a_\text{tide}(\vec s) = \vec g_M(\text{at }\vec s) - \vec g_M(\text{at the centre}) .
$$

![Left: the Moon's pull at the centre of the Earth and at eight points of the surface, computed with the Moon drawn much too close so that the differences can be seen. Right: the same arrows after subtracting the pull at the centre. What is left points outwards on the near side and on the far side, and inwards around the middle.](../../../figures/mechanics/gravitation-and-central-forces/tidal-difference.svg)

## Tidal acceleration

Put the origin at the Earth's centre and the $x$-axis towards the Moon.

**Along the line.** A point at $(s, 0)$ is at distance $d - s$ from the Moon, so

$$
a_\parallel = \frac{GM}{(d - s)^2} - \frac{GM}{d^2} = \frac{GM}{d^2}\left[\left(1 - \frac sd\right)^{-2} - 1\right] \approx \frac{2GM}{d^3}\,s ,
$$

where $(1 - \epsilon)^{-2} \approx 1 + 2\epsilon$ for small $\epsilon = s/d$. The sign follows that of $s$: on the near side the acceleration points towards the Moon, on the far side ($s < 0$) away from it. Both point outwards from the Earth.

**Across the line.** A point at $(0, s)$ is at distance $\sqrt{d^2 + s^2} \approx d$. The Moon's pull is directed slightly inwards, and its component across the line is the pull times $s/\sqrt{d^2 + s^2}$:

$$
a_\perp = -\frac{GM\,s}{(d^2 + s^2)^{3/2}} \approx -\frac{GM}{d^3}\,s .
$$

This is a squeeze towards the axis, half as strong as the stretch. The component along the axis changes only at second order in $s/d$. For a general point $(x, y, z)$ the first-order result is $\vec a_\text{tide} = (GM/d^3)\,(2x, -y, -z)$.

![The tidal field of the Moon on the Earth: stretching along the Earth–Moon line, compression across it, producing two bulges.](../../../figures/mechanics/gravitation-and-central-forces/tidal-field.svg)

**Check.** The field vanishes at the centre, as it must by definition. $GMs/d^3$ has the units of $GM/d^2$, an acceleration. The tidal effect falls as $1/d^3$, faster than gravity itself.

## How high is the tide?

The acceleration $(GM/d^3)(2x, -y, -z)$ is minus the gradient of the potential

$$
\Phi = -\frac{GM}{d^3}\left(x^2 - \frac{y^2 + z^2}{2}\right) = -\frac{GMR^2}{d^3}\,\frac{3\cos^2\psi - 1}{2} ,
$$

where the last form holds on the surface of the Earth, of radius $R$, and $\psi$ is the angle from the direction of the Moon. Suppose that the Earth is rigid and covered by a deep ocean that always has time to settle, and ignore the small pull of the displaced water itself. Its surface is then level in the total field: raising the water by $h$ costs $gh$ per unit mass, and $gh + \Phi$ must be the same everywhere. With $g = GM_\oplus/R^2$, where $M_\oplus$ is the mass of the Earth,

$$
h(\psi) = \frac{M}{M_\oplus}\left(\frac Rd\right)^3R\;\frac{3\cos^2\psi - 1}{2} .
$$

This **equilibrium tide** averages to zero over the sphere, so the volume of water is conserved. It has two bulges, at $\psi = 0$ and $180^\circ$, and a low ring at $90^\circ$.

**Worked example.** For the Moon, $M = 7.35\times10^{22}\unit{kg}$ and $d = 3.844\times10^8\unit{m}$; for the Earth, $M_\oplus = 5.97\times10^{24}\unit{kg}$ and $R = 6.371\times10^6\unit{m}$. The tidal acceleration on the near side is $2GMR/d^3 = 1.10\times10^{-6}\unit{m/s^2}$, about a ten-millionth of $g$. The height factor is $(M/M_\oplus)(R/d)^3R = 0.36\unit{m}$, so the water stands $0.36\unit{m}$ above its mean level under the Moon and $0.18\unit{m}$ below it at $90^\circ$. The range is $0.54\unit{m}$.

Such a tiny force does not lift the water against gravity. The part of it that lies *along* the surface matters: it drives water sideways, from the ring towards the bulges.

## Two tides a day, and the Sun

As the Earth turns, a point on the equator passes both bulges. The Moon moves along its orbit in the meantime, so the cycle takes $24\unit{h}\,50\unit{min}$ rather than $24\unit{h}$, and high tides are about $12\unit{h}\,25\unit{min}$ apart. When the Moon is north or south of the equator, the two daily tides are unequal.

The Sun's pull on the Earth is about $180$ times that of the Moon, yet its tidal effect is only $0.46$ times as large, because its greater distance enters cubed. At new and full moon the two effects add and give **spring tides**, with an equilibrium range of $0.78\unit{m}$. At first and last quarter they partly cancel and give **neap tides**, with $0.29\unit{m}$. The name has nothing to do with the season: spring tides come about every two weeks.

## Real oceans

The equilibrium tide explains the rhythm but not the size of real tides. The bulges would have to race around the Earth in a day, but a long wave in an ocean about $4\unit{km}$ deep moves at only $\sqrt{gH} \approx 200\unit{m/s}$, less than half the speed of the turning equator, and continents bar the way. The tide is really a set of forced waves that travel around the ocean basins. In the open ocean the range is often less than a metre. Where the natural period of a bay is close to the period of the tide, [resonance](../oscillations/resonance.md) amplifies it: in the Bay of Fundy, in Canada, the range reaches about $16\unit{m}$.

## Tidal friction and the Roche limit

**Friction.** The Earth turns faster than the Moon orbits, and friction delays the response, so the bulges are carried slightly ahead of the Moon. The Moon pulls back on them and slows the rotation. By itself this would lengthen the day by about $2.3\unit{ms}$ per century. The observed value over the last 2,700 years is about $1.8\unit{ms}$, because the Earth is also changing shape after the last ice age. By [conservation of angular momentum](../angular-momentum/conservation-of-angular-momentum.md) the Moon gains what the Earth loses, and it recedes by $3.8\unit{cm}$ per year. The Earth's tides on the Moon, much stronger, have already slowed its rotation until it always shows us the same face.

**Roche limit.** Close to a planet of mass $M$, radius $R$ and density $\rho_M$, tides can pull a moon apart. For a loose stone on the surface of a small moon of mass $m$, radius $r$ and density $\rho_m$, and leaving out the moon's own rotation, the moon's gravity $Gm/r^2$ balances the tidal pull $2GMr/d^3$ at $d = r\,(2M/m)^{1/3}$. Writing the masses as density times volume,

$$
d = R\left(\frac{2\rho_M}{\rho_m}\right)^{1/3} \approx 1.26\,R\left(\frac{\rho_M}{\rho_m}\right)^{1/3} .
$$

A fluid moon, which stretches as it approaches, breaks up earlier, at about $2.44\,R\,(\rho_M/\rho_m)^{1/3}$. Saturn's main rings lie roughly within this distance.

## Common mistakes

- **"The Moon pulls the water away from the far side of the Earth."** It pulls the Earth away from the water there: the far water is simply accelerated less.
- **Blaming a centrifugal force for the far bulge.** Subtracting the acceleration of the centre accounts for both bulges.
- **Comparing pulls instead of differences.** By that measure the Sun would win.

## Connections

The page applies the [gravitational field](gravitational-field.md) and [universal gravitation](universal-gravitation.md) to an extended body. In general relativity tides have a deeper role: free fall removes a uniform field but never the tidal part, which limits the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md) to small regions.
