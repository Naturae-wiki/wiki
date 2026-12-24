---
id: fluid-dynamics/fluid-statics/surface-tension
title: Surface tension
summary: "The energy per unit area of a fluid interface, which makes surfaces behave like stretched membranes."
prerequisites: [fluid-dynamics/fluid-statics/pressure]
tags: [fluid-statics, surface-tension, interfaces, young-laplace, drops-and-bubbles]
aliases: [tensione superficiale]
references:
  - title: Surface tension
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Surface_tension
    license: CC-BY-SA-4.0
    note: Checked both definitions, the wire-frame factor 2, values for water, mercury, ethanol and acetone, the drop pressures at 1 mm, 0.1 mm and 1 µm, and the fall with temperature.
  - title: Young–Laplace equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Young%E2%80%93Laplace_equation
    license: CC-BY-SA-4.0
    note: Checked pressure jump and curvature, minimal surfaces, the history (Young, Laplace, Gauss). It gives the capillary length of water as about 2 mm; 2.7 mm is computed here.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Small drops of water are round, a steel needle laid gently on water stays there, and insects walk on ponds. In each case the surface of the liquid behaves like a thin stretched skin that tries to shrink. There is no skin: the surface is made of the same molecules as the rest. What is special about it is its cost. Making more surface takes energy, a fixed amount for each square metre, and a liquid left to itself settles in the shape that spends least.

## The idea in words

The molecules of a liquid attract one another. One in the interior is surrounded by neighbours on all sides; one at the surface lacks those on the outer side. To bring a molecule from the interior to the surface, some of its bonds must be given up, and that requires work. A liquid surface therefore stores energy in proportion to its area.

Anything whose energy grows with its size pulls back when stretched, as a spring does. For a surface, the pull acts along the surface itself, and it is felt on every line at its edge. So the same property has two faces: an **energy per unit area** and a **force per unit length**.

## Definition

Let $\dd W$ be the work needed to increase the area of a liquid surface by $\dd A$, slowly and at constant temperature. The **surface tension** is

$$
\gamma = \frac{\dd W}{\dd A}.
$$

Its unit is $\mathrm{J/m^2}$, which is the same as $\mathrm{N/m}$. (Some books write $\sigma$ or $\tau$.) Equivalently, if we draw a line of length $\ell$ on the surface, the surface on one side pulls the surface on the other side with a force

$$
F = \gamma\,\ell ,
$$

tangent to the surface and perpendicular to the line.

The value depends on both fluids that meet at the interface and on the temperature. Against air:

| Liquid | Temperature | $\gamma$ ($\mathrm{mN/m}$) |
|---|---|---|
| water | $0\,^\circ\mathrm{C}$ | 75.6 |
| water | $20\,^\circ\mathrm{C}$ | 72.8 |
| water | $100\,^\circ\mathrm{C}$ | 58.9 |
| ethanol | $20\,^\circ\mathrm{C}$ | 22.3 |
| acetone | $20\,^\circ\mathrm{C}$ | 23.7 |
| mercury | $20\,^\circ\mathrm{C}$ | 486.5 |

It normally falls as the temperature rises and vanishes at the critical temperature, where liquid and vapour become identical and there is no surface left.

## Why energy per area equals force per length

Dip in soapy water a U-shaped wire frame closed by a sliding wire of length $L$, as in the left part of the figure. A film fills the frame and pulls the wire inwards; an outside force $F$ holds it still. Now let the wire move outwards by $\dd x$, slowly, so that $F$ stays equal to the pull. The work done is $F\,\dd x$. The film is a thin sheet of liquid with **two** faces, so its area grows by $\dd A = 2L\,\dd x$. By the definition of $\gamma$,

$$
F\,\dd x = \gamma\,(2L\,\dd x)\quad\Rightarrow\quad F = 2\gamma L .
$$

Each face pulls with $\gamma L$, that is, with $\gamma$ per unit length. As long as $\gamma$ stays the same, the pull does not depend on how far the film is already stretched. In this a liquid surface differs from a rubber sheet: stretching brings new molecules up from the interior, and does not pull the old ones further apart.

![Left: a soap film on a wire frame; moving the sliding wire of length L by dx creates new area on both faces of the film, so the film pulls with a force 2γL. Right: the left half of a drop; the surface of the missing half pulls on the rim to the right, the excess pressure of its liquid pushes on the disc to the left, and the balance of the two gives the pressure jump](../../../figures/fluid-dynamics/fluid-statics/surface-tension-film-and-drop.svg)

## Pressure inside a drop and a bubble

A curved surface under tension squeezes what is on its inner, concave side. Take a spherical drop of radius $R$, small enough for gravity to be ignored, with pressure $p_\text{in}$ inside and $p_\text{out}$ outside, and let $\Delta p = p_\text{in} - p_\text{out}$. Consider its left half as a body at rest. Across the cut, two horizontal forces act on it:

- the surface of the right half pulls on the rim, a circle of length $2\pi R$, with $\gamma\cdot 2\pi R$ to the right;
- the liquid of the right half pushes on the disc, of area $\pi R^2$. A uniform pressure $p_\text{out}$ all around the half drop has no net effect, so only the excess counts: $\Delta p\,\pi R^2$ to the left.

Equilibrium requires $\Delta p\,\pi R^2 = 2\pi R\gamma$, so

$$
\Delta p = \frac{2\gamma}{R}.
$$

The energy gives the same answer. If the radius grows by $\dd R$, the excess pressure does the work $\Delta p\,4\pi R^2\,\dd R$, and the surface energy $4\pi R^2\gamma$ grows by $8\pi R\gamma\,\dd R$. In equilibrium the two are equal, and again $\Delta p = 2\gamma/R$.

A **soap bubble** is a film with two surfaces of nearly the same radius, with air on both sides. The pressure jumps twice, and $\Delta p = 4\gamma/R$. A bubble of gas *inside a liquid* has only one surface, and $\Delta p = 2\gamma/R$.

## Any curved surface: the Young-Laplace equation

Take a small rectangular patch of a surface with sides $a$ and $b$, along the two perpendicular directions in which the curvature is largest and smallest. Let $R_1$ and $R_2$ be the radii of curvature in these directions. Push the patch outwards along its normal by a small $\dd n$. The side $a$ is an arc of radius $R_1$, so it becomes $a(1 + \dd n/R_1)$; likewise $b$ becomes $b(1 + \dd n/R_2)$. To first order in $\dd n$ the area grows by

$$
\dd A = ab\left(1 + \frac{\dd n}{R_1}\right)\left(1 + \frac{\dd n}{R_2}\right) - ab = ab\left(\frac{1}{R_1} + \frac{1}{R_2}\right)\dd n .
$$

The work of the pressure difference, $\Delta p\,ab\,\dd n$, must equal $\gamma\,\dd A$. Hence the **Young-Laplace equation**

$$
\Delta p = \gamma\left(\frac{1}{R_1} + \frac{1}{R_2}\right),
$$

where a radius counts as positive when its centre is on the side of the higher pressure, and as negative when it is on the other side. A sphere has $R_1 = R_2 = R$; a cylinder has $R_2 \to \infty$ and $\Delta p = \gamma/R$; a flat surface has no jump. A soap film on a bent wire, open to the air on both sides, has $\Delta p = 0$: it is either flat or saddle-shaped, with $R_1 = -R_2$ at every point.

Thomas Young described the effect in words in 1805, and Pierre-Simon Laplace gave it a mathematical form shortly afterwards.

## Worked examples

**Water drops at $20\,^\circ\mathrm{C}$.** With $\gamma = 0.0728\unit{N/m}$ and $R = 1\unit{mm}$,

$$
\Delta p = \frac{2\times0.0728\unit{N/m}}{1.0\times10^{-3}\unit{m}} = 146\unit{Pa},
$$

about a thousandth of an atmosphere. For a fog droplet of $R = 1\unit{\mu m}$ it is a thousand times more, $1.46\times10^5\unit{Pa}$, or $1.4\unit{atm}$.

**A floating needle.** A steel needle ($\rho = 7850\unit{kg/m^3}$) of length $L = 4.0\unit{cm}$ and diameter $0.70\unit{mm}$ weighs

$$
\rho\,\frac{\pi d^2}{4}\,L\,g = 1.19\times10^{-3}\unit{N}.
$$

The surface pulls along both sides of the needle, so the greatest upward force, reached if the surface were vertical there, is about $2\gamma L = 5.8\times10^{-3}\unit{N}$. That is about five times the weight, so the needle can rest on the surface, slightly dented under it. A needle that is thick enough sinks: the weight grows as $d^2$, while the pull along the sides does not grow at all.

**The cost of a mist.** Turning one litre of water into droplets of radius $r = 10\unit{\mu m}$ creates an area $3V/r = 300\unit{m^2}$, because each sphere has area over volume $3/r$. The energy is $\gamma A = 0.0728\times300 = 22\unit{J}$, as much as lifting that litre by about two metres. A single round litre has less than $0.05\unit{m^2}$ of surface.

## Checks

- **Dimensions.** $\mathrm{J/m^2} = \mathrm{N\,m/m^2} = \mathrm{N/m}$, and $\gamma/R$ is $\mathrm{(N/m)/m} = \mathrm{Pa}$.
- **Large radius.** As $R \to \infty$, $\Delta p \to 0$: across a flat surface the pressure is continuous.
- **When gravity wins.** Over a height $\ell$ the weight of the liquid changes the pressure by $\rho g\ell$, while a curvature of radius $\ell$ gives about $\gamma/\ell$. They are equal at the **capillary length** $\ell_c = \sqrt{\gamma/(\rho g)}$, which is $2.7\unit{mm}$ for water. Much smaller drops are nearly spherical; much larger puddles are flat.
- **Very small radius.** The formula treats the surface as a sheet with no thickness and a fixed $\gamma$. For drops only a few molecules across this fails, and the infinite pressure at $R \to 0$ is not real.

## Common mistakes

- **Forgetting the second face of a film.** Films and soap bubbles have two surfaces, drops and bubbles in a liquid have one.
- **Thinking that larger bubbles have higher pressure.** The jump goes as $1/R$. If two soap bubbles are joined by a tube, the small one empties into the large one.
- **Explaining floating needles by *buoyancy* alone.** Steel is denser than water; push the needle under and it sinks.
- **Treating $\gamma$ as a property of one liquid.** It belongs to an interface: water against oil has a different value from water against air. Traces of soap lower it a good deal, by gathering at the surface.
- **Pointing the force along the normal.** The tension acts *along* the surface. The push towards the concave side appears only when tensions in slightly different directions are added.

## Connections

The page adds one ingredient to the picture of [pressure](pressure.md): pressure is continuous inside a fluid, but it jumps across a curved interface. Where a liquid surface meets a solid wall, it does so at a definite *contact angle*, which sets the curvature; the jump then lifts or lowers the liquid in a narrow tube until *hydrostatic pressure* balances it. That is *capillarity*. The rule that a system settles at least energy is the one met in the [stability of equilibrium](../../mechanics/work-and-energy/stability-of-equilibrium.md), and surfaces of least area are a classic problem of the *calculus of variations*.
