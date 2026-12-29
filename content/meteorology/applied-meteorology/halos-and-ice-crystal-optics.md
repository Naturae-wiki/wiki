---
id: meteorology/applied-meteorology/halos-and-ice-crystal-optics
title: "Halos and ice-crystal optics"
summary: "The 22 degree halo, sun dogs, arcs and pillars from refraction and reflection in hexagonal ice crystals."
prerequisites: [meteorology/applied-meteorology/rainbows]
tags: [atmospheric-optics, ice-crystals, halo, sun-dog, refraction]
aliases: ["aloni", "alone di 22 gradi", "pareli"]
references:
  - title: "22° halo"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/22%C2%B0_halo
    license: CC-BY-SA-4.0
    note: "Checked: indices of ice, minimum deviation 21.54 to 22.37 degrees, range 22 to 50 degrees, debate on crystal shape, weak value as a weather sign."
  - title: "Halo (optical phenomenon)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Halo_(optical_phenomenon)
    license: CC-BY-SA-4.0
    note: "Checked: cloud types and heights, diamond dust, pillars from plates and columns, Bravais's prism of 1847, Stockholm display of 20 April 1535."
  - title: "Sun dog"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sun_dog
    license: CC-BY-SA-4.0
    note: "Checked: horizontal plates, red side towards the Sun, growing distance from the halo as the Sun rises, larger plates wobble more."
  - title: "Circumzenithal arc"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Circumzenithal_arc
    license: CC-BY-SA-4.0
    note: "Checked: path from top face to side face, limit of 32.2 degrees, best at 22 degrees, red at the bottom and violet on top."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When a thin veil of high cloud covers the Sun or the Moon, a pale ring sometimes appears around it, about as wide in radius as an outstretched hand at arm's length. On some days there are also two bright coloured spots left and right of the Sun, or an arc like an upside-down rainbow near the zenith. All of these are **halos**: patterns made by light that has passed through, or bounced off, ice crystals. The crystals are small six-sided prisms, and each angle in the sky comes from an angle of the crystal.

The idea is the one behind [rainbows](rainbows.md): a huge number of particles turn light through many angles, but far more light leaves near one particular angle, and that is where the sky is bright. The difference is that drops are round, while crystals have flat faces and can be lined up by falling through the air. So halos come in many shapes.

## The crystals

Ice crystals grow as hexagonal prisms: flat **plates** or long **columns**. They float in cirrus and cirrostratus, usually $5$ to $10\unit{km}$ up, or near the ground in very cold air, where they are called *diamond dust*. Two pairs of faces matter most:

- two side faces with one face between them meet, if prolonged, at $60^\circ$: light crossing them passes through a **$60^\circ$ prism**;
- a side face and an end face meet at $90^\circ$: a **$90^\circ$ prism**.

The side faces of a hexagon that touch each other meet at $120^\circ$. Light cannot pass directly through such a pair: rays inside meet the second face beyond the critical angle and are totally reflected.

## The 22 degree halo

Send a ray through a prism of apex angle $A$ and index $n$, in the plane perpendicular to its edge. Let $i$ and $e$ be the angles of incidence and exit, and $r_1$, $r_2$ the angles inside, all measured from the normals. Geometry gives $r_1 + r_2 = A$, and the ray is turned by

$$
D = i + e - A .
$$

As the crystal rotates, $D$ passes through a minimum. By symmetry it occurs when the path is symmetric: reversing a ray swaps $i$ and $e$ without changing $D$, so if the minimum is unique then $i = e$. Then $r_1 = r_2 = A/2$ and $i = (D_\text{min} + A)/2$. [Snell's law](../../optics/geometrical-optics/reflection-and-refraction.md) becomes

$$
\sin\frac{D_\text{min} + A}{2} = n\sin\frac A2 .
$$

For ice $n \approx 1.31$ in visible light. With $A = 60^\circ$, $n\sin 30^\circ = 0.655$, whose arcsine is $40.92^\circ$, so $D_\text{min} = 2(40.92^\circ) - 60^\circ = 21.8^\circ$. With $A = 90^\circ$ the result is $45.7^\circ$, the radius of the rarer and fainter **46 degree halo**.

**Why there is a bright ring.** Near a minimum, $D$ hardly changes while the crystal turns. In the plane of the figure, light passes for $i$ between $13.5^\circ$ and $90^\circ$. If all these angles are equally likely, $28\%$ of them give a deviation within $1^\circ$ of the minimum, against $3\%$ in the one-degree interval from $30^\circ$ to $31^\circ$. The light piles up at $22^\circ$ and fades outward. (This count ignores losses by reflection and the crystal's changing width as seen by the light.) Below $21.8^\circ$ this path sends nothing, so the sky inside the ring looks darker. In the plane of the figure the largest deviation is $43.5^\circ$; oblique rays reach about $50^\circ$.

**Why a circle, and why red is inside.** If the crystals point in all directions, the condition "turned by $22^\circ$" holds all round the Sun. Each observer receives light from different crystals. Red light has a slightly smaller index, $1.306$, than blue, $1.317$, giving minima of $21.5^\circ$ and $22.4^\circ$. The inner edge is therefore reddish. Beyond it colours overlap, because each colour also spreads outward from its minimum and because the Sun itself is half a degree wide. The ring is nearly white.

![(a) Hexagonal crystal seen along its axis, with a ray at minimum deviation through two side faces that form a 60 degree prism. (b) Deviation against angle of incidence for the 60 and 90 degree prisms of ice with n = 1.31. (c) Computed positions of halos with the Sun 20 degrees high, looking towards the Sun; the extent of the arcs and the length of the pillar are only indicative](../../../figures/meteorology/applied-meteorology/ice-halo-geometry-and-sky-map.svg)

## Crystals lined up: sun dogs and arcs

A plate falling through calm air tends to settle with its large faces horizontal, like a falling leaf without the swinging. Its $60^\circ$ prisms then have vertical edges, and they can turn light only sideways. Instead of a ring there are two spots at the Sun's own height: the **sun dogs** or *parhelia*. With the Sun on the horizon they stand at $21.8^\circ$ from it, on the halo. When the Sun is higher, rays cross the plates obliquely and are turned more. For the Sun at altitude $h$, the horizontal parts of the rays obey Snell's law with a larger effective index,

$$
n' = \frac{\sqrt{n^2 - \sin^2 h}}{\cos h}.
$$

At $h = 20^\circ$, $n' = 1.346$ and the sun dogs are $23.1^\circ$ from the Sun; at $h = 40^\circ$, $27.6^\circ$, clearly outside the ring. At $h \approx 61^\circ$, $n'$ reaches $2$, the ray can no longer leave through the second face, and sun dogs become impossible. They are easiest to see with a low Sun.

The same plates make the **circumzenithal arc**. Light enters the horizontal top face and leaves through a vertical side face. The ray's vertical direction component, multiplied by the index, is unchanged at the vertical face, so the exit altitude $h'$ obeys

$$
\sin h' = \sqrt{n^2 - \cos^2 h}.
$$

For a Sun at $20^\circ$ this gives $h' = 65.9^\circ$: an arc centred on the zenith, $24^\circ$ from it, almost $46^\circ$ above the Sun. The square root reaches $1$ at $h = 32.2^\circ$, so above that altitude the arc cannot form. Its colours are purer than a rainbow's, with red at the bottom, nearest the Sun.

**Pillars** and the white **parhelic circle** come from reflection instead. Nearly horizontal faces, tilted slightly this way and that, act like ripples on water and stretch the image of a low Sun into a vertical column of light. Vertical faces reflect light around the horizon at the Sun's altitude. A mirror treats all wavelengths alike, so a pillar has the colour of its source.

## How the explanation is tested

Angles are the first test, since they depend only on $n$ and on the crystal's shape. In 1847 Auguste Bravais spun a glass prism with three equal sides about a vertical axis and obtained an artificial parhelic circle with parhelia. Today computers trace rays through millions of model crystals and compare the result with photographs. Old records show the same geometry: a painting of Stockholm depicts the circles, arcs and extra suns seen on 20 April 1535.

One point is not settled. Randomly pointing columns are the usual explanation of the $22^\circ$ halo, but falling columns should tend to lie horizontally. Clusters of bullet-shaped columns are one proposed alternative.

## Common mistakes and limits

- **Confusing a halo with a corona.** A corona is a small set of coloured rings close to the Sun or Moon, made by diffraction, usually on water droplets. A halo has a radius of $22^\circ$ and is red *inside*.
- **Calling every halo a sun dog.** Sun dogs are only the two spots at the Sun's height.
- **Looking for halos opposite the Sun, like a rainbow.** The common ones are on the Sun's side of the sky. Never look at the Sun itself: hide it behind a building.
- **"A ring means rain."** Cirrostratus often precedes a [front](../weather-systems/fronts.md), but the same cloud also occurs with no change in the weather.
- **Limits of the model.** Ray optics needs crystals much larger than the wavelength of light, with clean flat faces. Tiny or rounded crystals give blurred halos or none, one reason why cirrus often shows nothing.

## Connections

The minimum-deviation argument is shared with [rainbows](rainbows.md); the colours come from [optical dispersion](../../optics/optics-of-media/optical-dispersion.md). A halo tells an observer that the cloud contains ice, a useful check in [cloud classification](../clouds-and-precipitation/cloud-classification.md). How ice crystals start and grow is described in [cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md).
