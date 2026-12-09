---
id: mechanics/gravitation-and-central-forces/tides
title: "Tides"
summary: "Tidal forces as differences of gravity across a body, with the two daily tides."
prerequisites: [mechanics/gravitation-and-central-forces/gravitational-field]
tags: [gravity, tides]
aliases: [maree]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Tides are caused not by the Moon's gravity itself but by its **variation** across the Earth: the side facing the Moon is pulled more strongly than the centre, and the centre more strongly than the far side.

## Tidal acceleration

Let the Moon, of mass $M$, be at distance $d$ from the Earth's centre. A point on the Earth at displacement $\vec s$ from the centre feels the Moon's field $\vec g_M(\vec d - \vec s)$ while the Earth as a whole accelerates with $\vec g_M$ at the centre. In the Earth's (freely falling) frame, what is left is the difference, the **tidal acceleration**. To first order in $s/d$, along the Earth–Moon line it is

$$
a_\parallel = +\frac{2GM}{d^3}\,s
$$

stretching outwards on both sides, and perpendicular to the line

$$
a_\perp = -\frac{GM}{d^3}\,s
$$

squeezing inwards. Tidal accelerations fall off as $1/d^3$, faster than gravity itself.

![The tidal field of the Moon on the Earth: stretching along the Earth–Moon line, compression across it, producing two bulges.](../../../figures/mechanics/gravitation-and-central-forces/tidal-field.svg)

## Two bulges and two tides a day

The ocean responds by forming two bulges, one facing the Moon and one on the opposite side. As the Earth rotates under them, a coastal point passes through two high tides and two low tides in about $24\unit{h}\,50\unit{min}$ (the extra 50 minutes because the Moon advances in its orbit).

**Size.** On the Earth's surface the Moon's tidal acceleration is $2GMR_\oplus/d^3 \approx 1.1\times10^{-6}\unit{m/s^2}$, about $10^{-7}g$. The equilibrium tide it produces in a deep global ocean is about half a metre; real tides are amplified or reduced by the shape of coasts and basins, up to about $16\unit{m}$ in the Bay of Fundy.

## The Sun

The Sun's gravity at the Earth is about 180 times the Moon's, but its tidal effect is only about $0.46$ times as large, because of the $1/d^3$ law. When Sun and Moon are aligned (new and full moon) their effects add: **spring tides**. At first and last quarter they partly cancel: **neap tides**.

## Tidal friction

Because of friction the bulges are carried slightly ahead of the Earth–Moon line by the Earth's rotation. The Moon pulls back on them, slowing the Earth's rotation: the day lengthens by about $2\unit{ms}$ per century. Conservation of [angular momentum](../angular-momentum/conservation-of-angular-momentum.md) means the Moon gains it and recedes, by about $3.8\unit{cm}$ per year (measured with laser reflectors left on the Moon). The same effect, acting on the Moon, has locked it into showing always the same face to the Earth.

## Roche limit

A satellite held together only by its own gravity is torn apart if it comes closer than about $2.44\,R\,(\rho_M/\rho_m)^{1/3}$ to a planet of radius $R$ (the Roche limit, for a fluid body), where the tidal stretching exceeds its self-gravity. Saturn's rings lie inside its Roche limit.
