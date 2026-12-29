---
id: planetary-science/surfaces-and-impacts/crater-morphology
title: Simple craters, complex craters and multi-ring basins
summary: Why small impact craters are plain bowls while larger ones have terraced walls, flat floors and central peaks, and the largest grow rings of peaks and concentric scarps, and why the size at which the shape changes is set by surface gravity and rock strength.
prerequisites: [planetary-science/surfaces-and-impacts/impact-cratering-mechanics]
tags: [planetary-science, impacts, craters, geomorphology]
aliases: [crateri complessi, bacini multianello, morfologia dei crateri]
references:
  - title: "Impact Craters"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59833/index.cnxml
    license: CC-BY-4.0
    note: Checked the initial bowl, rebound giving a flat floor and central peak, rim terraces from landslides, King crater (75 km), the vaporised projectile and Meteor Crater (1.2 km) as a simple crater.
  - title: "The Lunar Surface"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59832/index.cnxml
    license: CC-BY-4.0
    note: Checked Tycho (82 km, central peak 2 km high) and Orientale (outer ring about 1000 km, 3.8 billion years old, little lava fill).
  - title: "Physical and Orbital Data for the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Took surface gravities in Earth units, 0.38 for Mercury and for Mars.
  - title: "Selected Moons of the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59999/index.cnxml
    license: CC-BY-4.0
    note: The Moon's mass and diameter, which give a surface gravity of 1.62 m/s^2, about one sixth of Earth's.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every impact digs a deep, bowl-shaped hole first, the transient cavity. What we see afterwards depends on whether that hole can stand up. If the rock is strong enough compared with the weight of the crater walls, the bowl survives with little change, and we get a **simple crater**. If not, the walls slide in, the floor rises, and the crater ends up wider, shallower and more elaborate: a **complex crater** with terraced walls, a flat floor and a central peak. At still larger sizes the central peak itself is replaced by a ring of peaks, and the largest structures, **multi-ring basins**, are surrounded by several concentric rings hundreds of kilometres across. The sequence is the same on every rocky and icy body; what changes from one world to another is the size at which each step happens, and that size is set mainly by surface gravity.

## The three forms

A simple crater is a smooth bowl with a raised rim, an ejecta blanket around it, and a floor that is curved rather than flat. Beneath its floor lies a lens of broken, partly melted rock (breccia) that slid down the walls as the transient cavity relaxed. Meteor Crater in Arizona, about 1.2 km across, is a well-preserved terrestrial example.

A complex crater has a flat floor, walls that step down in a series of terraces, and usually a central peak or a cluster of peaks. It is shallower in proportion to its width than a simple crater. Tycho on the Moon, 82 km across with a central mountain rising 2 km above its floor, and King crater, 75 km across on the far side, are examples. The rebound that lifts the central peak brings up rock from depth, so central peaks sample material from beneath the surface.

At larger sizes the central peak gives way to a ring of peaks standing inside the rim, producing a **peak-ring basin**. The largest impact structures, such as the lunar Orientale basin, whose outer ring is about 1000 km across, are **multi-ring basins**, with two or more rings of inward-facing scarps outside the main rim.

![Schematic cross-sections, not to a common scale and with large vertical exaggeration. A simple crater is a bowl with a raised rim and a lens of breccia under its floor; a complex crater has slumped terraces, a flat floor and a central peak; a peak-ring basin has an inner ring of peaks in place of a single peak.](../../../figures/planetary-science/surfaces-and-impacts/crater-morphology-profiles.svg)

## Why the shape changes: weight against strength

The transient cavity is roughly a hemisphere-like bowl whose depth $H$ is a fixed fraction $k$ of its diameter $D$. A rock column of height $H$ and density $\rho$ presses on its base with a stress of about $\rho g H$, where $g$ is the surface gravity. The cavity wall can stand only if this stress is below the strength $c$ that resists shearing, the cohesion of the rock. The condition for collapse is therefore

$$
\rho\,g\,k\,D \gtrsim c \quad\Longrightarrow\quad D \gtrsim D_\text{t}=\frac{c}{k\,\rho\,g}.
$$

Here $D_\text{t}$ is the **simple-to-complex transition diameter**. Dimensional check: $c$ is a stress, in $\mathrm{Pa}=\mathrm{kg\,m^{-1}\,s^{-2}}$, and $\rho g$ has units $\mathrm{kg\,m^{-2}\,s^{-2}}$, so their ratio is a length, as it must be.

The formula makes two predictions. For fixed rock properties, $D_\text{t}\propto 1/g$: on a world with weaker gravity, craters must grow larger before their walls fail. And weaker targets, such as layered sediments or porous material, should show the transition at smaller sizes than crystalline rock on the same body.

The value of $c$ that fits the observations is much smaller than the strength of intact rock measured in the laboratory. During the impact the rock is shattered and shaken, and while the vibrations last it behaves as if it had little friction, which lets the floor flow upwards and the walls slump within minutes. Several mechanisms for this temporary weakening have been proposed, and none is settled; the simple balance above treats the result as an effective strength.

Once the walls fail, material moves inwards and downwards from the rim and upwards beneath the centre. The floor rebounds above its equilibrium level, much like the column of water that rises after a stone falls into a pond, and freezes as a central peak. In larger events the uplifted centre overshoots so far that it collapses outwards again, and a ring of peaks forms where the collapsing central uplift meets the inward-moving walls. Multi-ring basins are thought to need a further ingredient, a weaker layer at depth into which the crust can slide, breaking along concentric faults; the details remain under study.

## Worked example: scaling between worlds

Suppose the rock properties were the same everywhere, so that only $g$ differed. The Moon's surface gravity is about one sixth of the Earth's; Mercury and Mars both have $0.38$ of the Earth's. From $D_\text{t}\propto 1/g$,

$$
\frac{D_\text{t,Earth}}{D_\text{t,Moon}}=\frac{g_\text{Moon}}{g_\text{Earth}}=\frac16\approx0.17,\qquad
\frac{D_\text{t,Mars}}{D_\text{t,Moon}}=\frac{1/6}{0.38}\approx0.44 .
$$

Take, for illustration, a lunar transition diameter of $18\unit{km}$, a value chosen for this example and consistent with the Moon's craters: Meteor-Crater-sized bowls are simple, while Tycho and King, at $75$ to $82\unit{km}$, are clearly complex. The scaling then puts the Earth's transition near $18/6 = 3\unit{km}$ and that of Mercury and Mars near $0.44\times18\approx8\unit{km}$. A crater $5\unit{km}$ across would thus be expected to be complex on the Earth but a simple bowl on the Moon. Mercury and Mars, with the same gravity, are a natural test of the other ingredient: any difference between their transition diameters must come from something other than gravity, such as the target's layering, porosity or ground ice, or the speed of the impacts.

The effective strength can be estimated by running the formula backwards. Taking, again for illustration, $k = 0.2$ for the depth-to-diameter ratio of the bowl, $\rho = 3000\unit{kg/m^3}$, $g = 1.62\unit{m/s^2}$ and $D_\text{t} = 18\unit{km}$ gives $c = k\rho g D_\text{t} = 0.2\times3000\times1.62\times18\,000 \approx 1.7\times10^7\unit{Pa}$, of order ten megapascals, an order-of-magnitude figure from a deliberately crude model.

## Checks and limits

As $g\to0$, $D_\text{t}\to\infty$: on very small bodies even large craters stay simple bowls, because nothing pulls the walls down. In the opposite limit, $c\to0$, the formula predicts collapse at any size. Real loose materials such as dry sand still hold small bowls, because internal friction keeps slopes standing up to their angle of repose; the simple balance leaves friction out, which is one of its limits. The model uses one number for the strength and ignores the impact speed and angle, so it predicts the trend and the order of magnitude rather than exact sizes.

## Misconceptions

A central peak is not a pile of fallen impactor: the projectile is mostly vaporised and melted, and the peak is uplifted target rock. Complex craters are not simply larger copies of simple ones; they are shallower in proportion to their size, because their walls have collapsed. The transition is not at one fixed size for all worlds, and not even for all terrains on one world. Finally, the rings of a multi-ring basin are not ripples frozen from a liquid surface, but faults and uplifts in solid rock.

## Connections

This page continues the modification stage described in [mechanics of impact crater formation](impact-cratering-mechanics.md), which explains how the transient cavity forms. Crater shapes help in *crater counting and the dating of planetary surfaces*, since degraded craters lose their sharp rims and terraces, and the large basins set the stage for the lava flooding described in *volcanism on terrestrial planets and moons*.
