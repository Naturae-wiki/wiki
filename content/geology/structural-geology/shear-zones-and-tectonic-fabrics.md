---
id: geology/structural-geology/shear-zones-and-tectonic-fabrics
title: "Shear zones and tectonic fabrics"
summary: "Ductile shear zones, mylonites, foliations and lineations, and kinematic indicators that give the sense of shear."
prerequisites: [geology/structural-geology/brittle-and-ductile-deformation, geology/metamorphism/metamorphic-textures-and-foliation]
tags: [structural-geology, shear-zones, mylonite, foliation, kinematic-indicators]
aliases: ["zone di taglio", "miloniti", "indicatori cinematici"]
references:
  - title: "Shear zone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Shear_zone
    license: CC-BY-SA-4.0
    note: "Checked: length to width above 5:1, brittle to ductile continuum, 11 km and 300 C to 16 km and 360 C in Scholz's model, softening processes, widths up to 10 km, examples."
  - title: "Mylonite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mylonite
    license: CC-BY-SA-4.0
    note: "Checked: grain-size reduction by dynamic recrystallisation, name from Greek for mill, matrix limits of 50 and 90 percent, section used for shear sense, unreliable folds."
  - title: "Shear (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Shear_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: S, C and C-prime planes, smaller angle with greater strain, L and S tectonites, link with ore deposits."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Near the surface, two blocks of crust slide past each other on a fault: one sharp break, with broken rock along it. Follow the same movement down to where the rock is hot and the break disappears. The motion is now spread through a band, metres or kilometres wide, in which the rock has flowed without losing cohesion. The band is a **ductile shear zone**. Think of a thick deck of cards pushed at the top: each card slips a little over the next, and the small slips add up to a large displacement.

Such zones look streaky and layered, and their textures are lopsided. That asymmetry tells which way the blocks moved, long after the movement stopped.

## From fault to shear zone

A **shear zone** is a tabular zone much more strongly deformed than the rock around it, usually described as at least five times longer than wide. There is a continuous range of types.

- **Brittle**: a fault, with incohesive gouge and breccia or cohesive **cataclasite**. Rapid slip may melt a thin film, which freezes to glassy **pseudotachylite**.
- **Brittle-ductile**: fractures and flow together, often with rows of stepped, lens-shaped veins (*en echelon* tension gashes).
- **Ductile**: strain varies smoothly from wall to wall, with no break.

The change with depth reflects the [brittle-ductile transition](brittle-and-ductile-deformation.md) and is gradual, because minerals differ: quartz flows long before feldspar. In a model by Scholz for quartz- and feldspar-rich crust with a southern Californian temperature profile, the change starts at about $11\unit{km}$ and $300\unit{^\circ C}$. By about $16\unit{km}$ and $360\unit{^\circ C}$ only ductile shear zones are found. Other thermal gradients, strain rates, fluids and rocks shift these depths.

## Mylonites and why strain concentrates

The typical rock is **mylonite**, a fine-grained rock with a strong foliation. Its name comes from the Greek for a mill, because it was once thought to be ground down. In fact its crystals were mostly deformed plastically and replaced by smaller, new grains, by [dynamic recrystallisation](../metamorphism/metamorphic-textures-and-foliation.md). Large survivors called **porphyroclasts**, often feldspar, float in the fine matrix.

| Rock | Fine matrix |
|---|---|
| protomylonite | less than $50\%$ |
| mylonite (mesomylonite) | $50\%$ to $90\%$ |
| ultramylonite | more than $90\%$ |

A mylonite rich in mica or chlorite is a *phyllonite*.

Why does strain stay in a narrow band instead of spreading? The deformed rock must become *weaker* than its walls, which is called **strain softening**. Several processes contribute. Smaller grains creep faster where [diffusion](../../materials-engineering/mechanical-behaviour/creep-of-materials.md) controls the rate. Crystals rotate into orientations that slip easily. Reactions replace strong feldspar by weak mica. Water enters and helps both creep and reaction. Which one matters most differs from zone to zone and is often debated.

## Strain and displacement

Let the zone be parallel to $x$, with $y$ across it, and let each layer slide parallel to the walls. This is [simple shear](strain-in-rocks.md). The **shear strain** $\gamma = \dd u/\dd y$ is the change of displacement $u$ across the zone, a pure number. The total displacement across a zone of width $w$ is therefore

$$
D = \int_0^w\gamma\,\dd y .
$$

To find $\gamma$ in the field, use the foliation. A point $(x, y)$ moves to $(x + \gamma y, y)$, and a circle becomes an ellipse. The long axis of the ellipse makes an angle $\theta$ with the zone. The matrix of the deformation is $F = \begin{pmatrix}1&\gamma\\0&1\end{pmatrix}$, and the axes of the ellipse are those of

$$
FF^\mathsf{T} = \begin{pmatrix}1+\gamma^2&\gamma\\\gamma&1\end{pmatrix},\qquad
\tan2\theta = \frac{2\gamma}{(1 + \gamma^2) - 1} = \frac2\gamma .
$$

**Limits.** For $\gamma \to 0$, $\theta = 45^\circ$. For large $\gamma$, $\theta \approx 1/\gamma$ radians and the foliation becomes almost parallel to the walls.

If the foliation follows the long axis, measuring $\theta$ gives $\gamma = 2/\tan2\theta$ at each point. The foliation enters the zone at about $45^\circ$ and bends into it: this curve is the signature of a ductile shear zone.

**Worked example.** An illustrative zone $20\unit{m}$ wide in uniform granite is divided into five strips of $4\unit{m}$.

| Strip | $\theta$ | $\gamma$ | displacement |
|---|---|---|---|
| 1 and 5 | $35^\circ$ | $0.73$ | $2.9\unit{m}$ each |
| 2 and 4 | $20^\circ$ | $2.38$ | $9.5\unit{m}$ each |
| 3 | $10^\circ$ | $5.49$ | $22.0\unit{m}$ |

The sum is $D = 47\unit{m}$, almost half of it in the central fifth. There, a sphere would now have a ratio of longest to shortest axis of $32$. At $1\unit{mm}$ a year the movement would take about $47\,000$ years, at a mean strain rate of $1.6\times10^{-12}\unit{s^{-1}}$.

An error of $2^\circ$ at $35^\circ$ changes $\gamma$ by only about $0.16$, or $0.6\unit{m}$ of displacement per strip. At $10^\circ$ it changes $\gamma$ from $5.5$ to anything between $4.5$ and $7.0$, which is $4$ to $6\unit{m}$. At high strain, an offset dyke or layer is the better gauge.

![Left: ductile shear zone computed to scale for simple shear, with the width and total displacement of the worked example but a smooth variation of strain. Thin lines are the foliation, thick line a dyke that was straight. Right: sketch of a fabric seen parallel to the lineation, with S planes, C planes, a C-prime shear band (dashed) and a porphyroclast with stepped tails. Arrows show the movement, to the right on top](../../../figures/geology/structural-geology/shear-zone-foliation-and-sc-fabric.svg)

## Foliation, lineation and where to look

A **foliation** is a planar fabric. A **lineation** is a linear one, such as stretched pebbles, rods or trains of mineral grains. A rock with only a foliation is an *S-tectonite*, one with only a lineation an *L-tectonite*, and most mylonites are L-S tectonites, with both. In high-strain simple shear the **stretching lineation** lies nearly parallel to the direction of movement.

This fixes how to look. The sense of shear is read on a surface **parallel to the lineation and perpendicular to the foliation**. Any other cut may look symmetrical or mislead.

## Which way did it move?

Imagine the upper side moving to the right. This is a right-lateral or **dextral** sense if the section is a map.

- **S-C fabric.** *S planes* (from French *schistosité*) are the flattening foliation. *C planes* (*cisaillement*, shearing) are narrow slip bands parallel to the zone. The S planes lean over in the direction of shear, climbing to the right, and curve into the C planes. The acute angle between them closes as strain grows.
- **C′ bands.** In strongly foliated rocks, later shear bands cut the foliation obliquely, sloping down to the right.
- **Porphyroclast tails.** Fine recrystallised material trails from a rigid grain. In *sigma* clasts the right tail lies higher than the left, like a step. In *delta* clasts the grain has rolled, clockwise here, and wrapped its own tails.
- **Mica fish**, offset markers, and the bending of the foliation at the margins.

Mirror everything for the opposite sense. Asymmetric folds and pulled-apart layers are weaker evidence, since other strain histories can produce them. Good practice combines several kinds of indicator and many observations.

## Common mistakes and limits

- **"The foliation is the slip plane."** S planes record flattening and start at $45^\circ$ to the zone.
- **"Mylonite is crushed rock."** Crushing gives cataclasite.
- **Giving a sense without a viewpoint.** The same zone seen from behind looks reversed. State the direction of view and the orientation.
- **Assuming simple shear.** Many zones were also shortened or stretched across their width. The formula for $\theta$ then fails, and so does any displacement based on it.
- **Older fabrics.** If the rock was already foliated, $\theta$ does not start at $45^\circ$.
- **One event.** Shear zones are lasting weaknesses, often reused with a different sense of movement.

## Connections

Shear zones are the deep continuation of [faults](faults.md), and occur at plate boundaries, beneath thrust sheets in [mountain belts](../tectonics-and-mountain-building/orogeny.md) and under extending crust. The Moine Thrust in Scotland is a classic thrust example, and crustal-scale zones reach about $10\unit{km}$ in width. Because fluids use them, some host [ore deposits](../resources/ore-deposits.md), including gold.
