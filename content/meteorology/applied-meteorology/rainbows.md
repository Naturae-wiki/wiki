---
id: meteorology/applied-meteorology/rainbows
title: Rainbows
summary: How refraction and internal reflection in raindrops make the primary and secondary bows, why they sit near 42 and 51 degrees from the antisolar point, and where supernumerary bows and Alexander's dark band come from.
prerequisites: [optics/geometrical-optics/reflection-and-refraction]
tags: [meteorology, atmospheric-optics, refraction, dispersion]
aliases: [arcobaleno, arcobaleno secondario]
references:
  - title: "Refraction (Physics, chapter 16)"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54365/index.cnxml
    license: CC-BY-4.0
    note: Checked Snell's law, the index 1.333 of fresh water, dispersion from the rise of n towards short wavelengths, and the rainbow as refraction plus one reflection inside drops.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A rainbow is sunlight that has entered falling raindrops, bounced once off the back of each drop and come out again towards the observer. Every ray leaves the drop at some angle to its original direction, but the exit angles are not spread evenly: they bunch up near one particular angle, and light of every colour piles up there. Because water bends violet light a little more than red, that special angle is slightly different for each colour, and the bright ring separates into bands. The bow is therefore not an object at a place in the sky. It is a set of directions, a cone around the line from the Sun through the observer's head, and each observer sees a different set of drops lit up.

## Geometry of a single drop

Treat a raindrop as a sphere of radius $a$ and refractive index $n$, lit by parallel sunlight. A ray hitting the drop at distance $b$ from the line through its centre has *impact parameter* $b$ and angle of incidence $i$ with $\sin i = b/a$. At the surface it refracts to an angle $r$ given by [Snell's law](../../optics/geometrical-optics/reflection-and-refraction.md), $\sin i = n \sin r$. Inside, it crosses a chord, reflects partially off the back surface, crosses another chord of the same length and refracts out. Because every chord in a sphere meets the surface at the same angle $r$, each internal reflection and the final exit all happen at angle $r$, and the ray leaves at angle $i$ to the local normal.

Count the turns. Entry rotates the ray by $i - r$, each internal reflection by $\pi - 2r$, and exit by another $i - r$. After $k$ internal reflections the total deviation from the original direction is

$$
D_k(i) = k\pi + 2i - 2(k+1)r, \qquad r = \arcsin\!\left(\frac{\sin i}{n}\right).
$$

For $k = 1$ the deviation is close to $180^\circ$, so the light comes back roughly towards the Sun. It is more natural to measure the direction from the *antisolar point*, the point directly opposite the Sun, which lies as far below the horizon as the Sun is above it. A primary-bow ray reaches the eye at angle $\theta_1 = 180^\circ - D_1$ from that point, and a secondary-bow ray ($k = 2$) at $\theta_2 = D_2 - 180^\circ$.

## Descartes's stationary angle

As the impact parameter grows from zero, $\theta_1$ first rises and then falls: a central ray goes straight back ($\theta_1 = 0$), and a grazing ray comes back at a modest angle. In between there is a maximum. Near a maximum the angle changes very little while $b$ changes a lot, so a large share of the light falling on the drop leaves within a narrow range of directions. That concentration is the rainbow.

The stationary point follows from $\dd D_k/\dd i = 0$:

$$
2 - 2(k+1)\frac{\dd r}{\dd i} = 0.
$$

Differentiating Snell's law gives $\cos i = n\cos r\,(\dd r/\dd i)$, so the condition is $(k+1)\cos i = n\cos r$. Square it, write $n^2\cos^2 r = n^2 - \sin^2 i = n^2 - 1 + \cos^2 i$, and solve:

$$
\cos^2 i = \frac{n^2 - 1}{k(k+2)}.
$$

For the primary bow $\cos^2 i = (n^2-1)/3$ and for the secondary $(n^2-1)/8$. The angle can also be found by tracing many rays one at a time and looking for the largest deviation; the derivative argument above is the compact version of that laborious calculation.

![Angle from the antisolar point of the outgoing light against the impact parameter of the incoming ray, for red light (solid) and violet light (dashed). The once-reflected rays never exceed about 42 degrees and pile up there; the twice-reflected rays never come closer than about 51 degrees and pile up there; between the two no light of this kind arrives, which is Alexander's dark band.](../../../figures/meteorology/applied-meteorology/rainbow-deviation-curve.svg)

## Worked example: the angles of the two bows

Take yellow light with $n = 1.333$. For the primary bow, $\cos^2 i = (1.777 - 1)/3 = 0.259$, so $\cos i = 0.509$ and $i = 59.4^\circ$. Then $\sin r = \sin 59.4^\circ / 1.333 = 0.861/1.333 = 0.646$ and $r = 40.2^\circ$. The deviation is $D_1 = 180^\circ + 2(59.4^\circ) - 4(40.2^\circ) = 137.9^\circ$, and the bow sits at $\theta_1 = 42.1^\circ$ from the antisolar point. The ray that produces it enters at $b/a = \sin i = 0.86$, well away from the centre of the drop.

For the secondary bow, $\cos^2 i = 0.777/8 = 0.0971$, $\cos i = 0.312$, $i = 71.8^\circ$, $\sin r = 0.950/1.333 = 0.713$ and $r = 45.5^\circ$. Now $D_2 = 360^\circ + 143.7^\circ - 272.8^\circ = 230.9^\circ$, so $\theta_2 = 50.9^\circ$.

The index of water rises slowly towards short wavelengths. Taking $n = 1.331$ for deep red and $n = 1.343$ for violet as representative values (assumed here for illustration, a spread of under one per cent), the same calculation gives the colour spread:

```python
import numpy as np
for n in (1.331, 1.343):
    out = []
    for k in (1, 2):
        i = np.arccos(np.sqrt((n**2 - 1) / (k * (k + 2))))
        r = np.arcsin(np.sin(i) / n)
        D = np.degrees(k * np.pi + 2 * i - 2 * (k + 1) * r)
        out.append(abs(180 - D))
    print(f"n = {n}: primary {out[0]:.1f} deg, secondary {out[1]:.1f} deg")
```

```output
n = 1.331: primary 42.4 deg, secondary 50.4 deg
n = 1.343: primary 40.6 deg, secondary 53.5 deg
```

In the primary bow red is outermost, at $42.4^\circ$, and violet innermost, at $40.6^\circ$, a width of about $1.7^\circ$. In the secondary bow the order is reversed, with red inside at $50.4^\circ$ and violet outside at $53.5^\circ$, and the band is nearly twice as wide. The Sun is itself about half a degree across, which smears each colour by that amount and softens the bands. A Sun higher than about $42^\circ$ puts the whole primary bow below the horizon for an observer on flat ground, which is why rainbows are seen in the morning and late afternoon rather than at midday in summer.

## Checks and limiting cases

The stationary condition only has a solution if $\cos^2 i \le 1$, that is $n^2 \le 1 + k(k+2)$. For the primary bow this means $n \le 2$. As $n$ approaches 2 the condition gives $\cos i \to 1$, so the stationary ray becomes the central one, and $D_1 \to 180^\circ$: the bow shrinks to the antisolar point. In between, stronger refraction pulls the bow inwards, as the red and violet values above show, and the same formula gives about $23^\circ$ for a sphere of glass with $n = 1.5$. Water, with $n$ near $4/3$, makes a large bow. A dimensional check is trivial here, since every quantity is an angle or a ratio of lengths, and that is itself informative: the angles do not depend on the size of the drop, which is why big and small raindrops give a bow in the same place.

The secondary bow is fainter because each internal reflection sends most of the light out through the back of the drop, not back inside. Two partial reflections lose more than one. The lack of light between the bows also follows from the figure: once-reflected rays never exceed $\theta_1 \approx 42^\circ$ and twice-reflected rays never fall below $\theta_2 \approx 51^\circ$. The sky inside the primary bow is brighter than outside it, because every once-reflected ray lands somewhere inside $42^\circ$. The darker strip between the bows is called Alexander's band.

## Supernumerary bows and the limits of ray optics

Near the stationary angle two different rays, one entering a little inside $b/a = 0.86$ and one a little outside, leave in the same direction. Their paths through the drop differ in length, so their waves arrive with a phase difference and interfere. The result is a series of faint pastel fringes just inside the primary bow (and outside the secondary), the *supernumerary bows*. Their spacing depends on drop size: the path difference grows with the drop radius, so the fringes are widely spaced for small drops and crowd together, until they wash out, for large ones. Geometrical optics cannot produce supernumeraries at all; explaining them needs the wave nature of light, and the full wave treatment of scattering by a sphere also shifts the position of the main bow slightly for small drops.

For very small droplets, such as those in fog, diffraction spreads each colour so widely that the bands overlap and the bow turns almost white: a *fogbow*.

## Common misconceptions

A rainbow is not located at a particular distance and cannot be approached. It is the set of drops lying on a cone of half-angle about $42^\circ$ around the antisolar direction, and as the observer moves, different drops fill that cone. Two people standing apart see bows made by different drops.

The colours are not produced by the reflection; reflection at the back of the drop is the same for every wavelength. They come from dispersion at the two refractions, through the dependence of $n$ on wavelength.

The bright bow is not made by a single special ray. Every ray that enters the drop leaves somewhere, but rays near the stationary impact parameter all leave in nearly the same direction, and it is that crowding, a caustic, that makes the bow bright.

Finally, rainbow light is strongly polarised, with its electric field along the arc. At the bow the internal reflection happens at $r \approx 40^\circ$, not far from the internal Brewster angle $\arctan(1/1.333) \approx 37^\circ$, so light polarised in the plane of the ray is mostly transmitted out of the back of the drop instead of being reflected.

## Connections

This page applies the refraction and reflection laws of *reflection and refraction* to a single spherical drop. The same method with hexagonal ice prisms in place of spheres explains the *halos and ice-crystal optics* page, and the bending of light in a smooth temperature gradient is treated in *mirages and atmospheric refraction*. Light that is scattered by molecules rather than refracted by drops gives the colour of the clear sky, discussed in [sky colour and atmospheric scattering](sky-colour-and-atmospheric-scattering.md).
