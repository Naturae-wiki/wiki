---
id: structural-engineering/strength-of-materials/stresses-in-beams
title: "Stresses in beams"
summary: "Bending stress across the section, the section modulus, shear stress in rectangular and I sections, and sizing a beam."
prerequisites: [structural-engineering/strength-of-materials/shear-and-moment-diagrams, structural-engineering/strength-of-materials/second-moment-of-area, continuum-mechanics/stress-and-constitutive-laws/beam-bending]
tags: [strength-of-materials, beams, bending-stress, shear-stress]
aliases: [tensioni nelle travi, formula di Navier, formula di Jourawski]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bending"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bending
    license: CC-BY-SA-4.0
    note: "Checked: bending stress My/I, section modulus I/y, linear profile with zero at the neutral axis, plane-section and elastic conditions, V = dM/dx. It does not cover the shear stress formulas."
---
Bend a thick rubber eraser between your fingers. The outside of the curve stretches, the inside is squeezed, and somewhere between them a layer keeps its length. Now bend a pack of cards: the cards slide over one another, because nothing ties them together. A solid beam does both jobs at once. Its outer layers pull and push along the beam to resist the bending moment, and its inner layers hold together in shear so that the beam does not slide apart like the cards. This page finds how large the two stresses are, and where in the section each one peaks.

## Bending stress

The [shear force and bending moment diagrams](shear-and-moment-diagrams.md) give the shear force $V$ and the bending moment $M$ at each section. $M$ is positive when the beam sags. Let $y$ be the distance from the neutral axis, in metres, positive **downward**, so that a sagging moment stretches the side $y > 0$.

If plane sections stay plane and the beam curves with radius $R$, a fibre at $y$ has strain $y/R$. For a linear elastic material with Young's modulus $E$ the stress is $\sigma = Ey/R$. The moment of these stresses is $M = EI/R$, where $I$ is the [second moment of area](second-moment-of-area.md) about the neutral axis, which passes through the centroid. The full argument is in [beam bending](../../continuum-mechanics/stress-and-constitutive-laws/beam-bending.md). Eliminating $E/R$ between the two relations gives

$$
\sigma = \frac{M\,y}{I} .
$$

With $M$ in $\mathrm{N\,m}$, $y$ in $\mathrm{m}$ and $I$ in $\mathrm{m^4}$, $\sigma$ is in $\mathrm{Pa}$. Tension is positive. The stress is zero at the neutral axis and grows linearly to the edges. The modulus $E$ has dropped out: for a given moment and section, a steel beam and an aluminium beam carry the same bending stress, although the aluminium one bends more.

The largest stress is at the fibre farthest from the axis, at distance $y_\text{max}$. The geometry is collected in one number, the **elastic section modulus**

$$
S = \frac{I}{y_\text{max}}, \qquad \sigma_\text{max} = \frac{|M|}{S} ,
$$

in $\mathrm{m^3}$. European tables call it $W_\text{el}$. For a rectangle of width $b$ and height $h$,

$$
S = \frac{bh^3/12}{h/2} = \frac{bh^2}{6} .
$$

At fixed area $bh$, strength grows in proportion to the height. If the centroid is not at mid-height, as in a T-section, the top and bottom have different values of $S$ and both must be checked.

## Shear stress

Take a slice of the beam of length $\Delta x$ with no load on it. The moment is $M$ on one face and $M + \Delta M$ on the other, so the bending stresses on the two faces differ. Cut the slice horizontally at distance $y_1$ from the neutral axis and look at the part beyond the cut, of cross-section $A'$.

![Left: bending stresses on the two faces of a slice of length $\Delta x$, larger on the right where the moment is larger. Right: the lower part alone. The larger pull on the right is balanced by the shear stress on the horizontal cut.](../../../figures/structural-engineering/strength-of-materials/beam-shear-stress-slice.svg)

The axial force on the left face of this part is

$$
F = \int_{A'}\sigma\,\dd A = \frac{M}{I}\int_{A'} y\,\dd A = \frac{M\,Q}{I}, \qquad Q = \int_{A'} y\,\dd A .
$$

$Q$ is the **first moment** of the part cut off, in $\mathrm{m^3}$: its area times the distance of its centroid from the neutral axis. On the right face the force is $F + \Delta F$, with $\Delta F = \Delta M\,Q/I$. The difference must be supplied by the horizontal cut, whose area is $b\,\Delta x$, where $b$ is the width of the section at the cut. If $\tau$ is the mean shear stress over that width, then

$$
\tau\,b\,\Delta x = \frac{\Delta M\,Q}{I} .
$$

Divide by $b\,\Delta x$, let $\Delta x \to 0$ and use $\dd M/\dd x = V$:

$$
\tau = \frac{V\,Q}{I\,b} .
$$

Shear stresses on perpendicular planes are equal, by the balance of moments on a small element, so the same $\tau$ acts vertically on the cross-section. The product $q = \tau b = VQ/I$ is the **shear flow**, in $\mathrm{N/m}$: the longitudinal force per unit length that glue, nails or welds must carry if the beam is built up along that cut.

**Rectangle.** The part below $y_1$ has area $b(h/2 - y_1)$ and its centroid lies at $\tfrac12(h/2 + y_1)$, so

$$
Q = \frac b2\left(\frac{h^2}{4} - y_1^2\right), \qquad
\tau = \frac{V}{I\,b}\,Q = \frac{3V}{2bh}\left(1 - \frac{4y_1^2}{h^2}\right) .
$$

The profile is a parabola, zero at the top and bottom faces, where no shear acts from outside, and greatest at the neutral axis: $\tau_\text{max} = 1.5\,V/A$. As a check, the mean of $1 - 4y_1^2/h^2$ over the height is $2/3$, so the mean stress is $V/A$ and the total force is $V$, as it must be.

**I-section.** Moving inward through a flange, $Q$ builds up quickly, but it is divided by the large flange width. At the junction the width falls to the web thickness and $\tau$ jumps. Across the web it varies little. A good estimate is therefore $\tau \approx V/(h_w t_w)$, with $h_w$ and $t_w$ the height and thickness of the web.

## Worked example: sizing a floor beam

A simply supported steel beam spans $L = 6\unit{m}$ and carries $w = 18\unit{kN/m}$, own weight included. The compression flange is held sideways by the floor. Take a yield stress of $235\unit{MPa}$ and, for illustration, a safety factor of $1.5$, so $\sigma_\text{allow} = 157\unit{MPa}$.

**Step 1, internal forces.** The largest moment is at midspan and the largest shear at the supports:

$$
M = \frac{wL^2}{8} = 81.0\unit{kN\,m}, \qquad V = \frac{wL}{2} = 54.0\unit{kN} .
$$

**Step 2, required section modulus.**

$$
S \ge \frac{M}{\sigma_\text{allow}} = \frac{81.0\times10^6\unit{N\,mm}}{157\unit{N/mm^2}} = 516\times10^3\unit{mm^3} = 516\unit{cm^3} .
$$

**Step 3, choose a section.** Try a welded I-section $300\unit{mm}$ high, with flanges $150\times11\unit{mm}$ and a web $278\times7\unit{mm}$. A full rectangle minus the two empty sides gives

$$
I = \frac{150\times300^3 - 143\times278^3}{12} = 81.5\times10^6\unit{mm^4}, \qquad S = \frac{I}{150} = 543\unit{cm^3} .
$$

The stress at midspan is $\sigma_\text{max} = 81.0\times10^6/(543\times10^3) = 149\unit{MPa}$, below the limit.

**Step 4, check shear at the support.** For one flange $Q_f = 150\times11\times144.5 = 238\times10^3\unit{mm^3}$. Half of the web adds $7\times139^2/2 = 68\times10^3$, so at the neutral axis $Q = 306\times10^3\unit{mm^3}$ and

$$
\tau_\text{max} = \frac{54.0\times10^3\times306\times10^3}{81.5\times10^6\times7} = 29.0\unit{MPa} .
$$

In the web next to the flange the value is $22.6\unit{MPa}$, and just inside the flange $1.1\unit{MPa}$. The estimate $V/(h_w t_w)$ gives $27.7\unit{MPa}$. All are small beside the shear yield stress, about $0.58\times235 = 136\unit{MPa}$ by the von Mises [yield criterion](yield-criteria.md).

![The section of the example, in millimetres, with the stresses over its height. Bending stress at midspan peaks at the edges. Shear stress at the support is greatest at the neutral axis and falls sharply where the web meets the wide flanges.](../../../figures/structural-engineering/strength-of-materials/beam-stress-distributions.svg)

**Step 5, the welds.** The shear flow between flange and web is $q = VQ_f/I = 158\unit{N/mm}$ at the supports. With a weld on each side of the web, each one carries $79\unit{N}$ per millimetre of length.

The division of labour is clear in the numbers. The flanges supply $85\%$ of $I$ and so carry $85\%$ of the moment, while the web carries about $97\%$ of the shear force. A solid rectangle with the same area and height would have $S = 262\unit{cm^3}$, and its stress would be $309\unit{MPa}$, above yield.

## When shear matters

For a rectangular beam under a uniform load, compare the two peaks. With $M = wL^2/8$ and $V = wL/2$,

$$
\sigma_\text{max} = \frac{3wL^2}{4bh^2}, \qquad \tau_\text{max} = \frac{3wL}{4bh}, \qquad \frac{\tau_\text{max}}{\sigma_\text{max}} = \frac hL .
$$

The ratio has no dimensions, as it should. In a slender beam with $L/h = 20$ the shear stress is $5\%$ of the bending stress. Shear becomes important in short deep beams, in thin webs, at glued or welded joints, and in timber, which is weak in shear along the grain.

## Common mistakes and limits

- **Combining the two peaks at one point.** The largest $\sigma$ is at the edges, where $\tau = 0$; the largest $\tau$ is here at the neutral axis, where $\sigma = 0$. The point where web meets flange can have both at once, for example over the middle support of a continuous beam. Combine them there with [Mohr's circle](mohrs-circle.md).
- **Using the whole width for $b$.** It is the width at the cut: the web thickness in the web, not the flange width.
- **Mixing $I$ and $Q$.** $I$ always belongs to the whole section, $Q$ to the part beyond the cut.
- **Trusting $\tau = VQ/(Ib)$ in wide flanges.** It assumes $\tau$ uniform across the width. In a flange the main shear stress runs horizontally instead, and the vertical value is only nominal.
- **Going beyond the elastic range.** After yielding, the stress is no longer linear in $y$. The reserve of strength that remains is the subject of [plastic analysis](../structural-analysis/plastic-analysis-of-structures.md).
- **Forgetting stability.** A slender beam whose compression flange is free can move sideways and twist at a stress well below yield, and a thin web can buckle.
- **Applying the formulas near holes, notches and point loads.** Plane sections do not stay plane there: see [stress concentrations](stress-concentrations.md).

A beam that is strong enough may still sag too much. The same example is checked for stiffness in [beam deflections](beam-deflections.md).
