---
id: structural-engineering/strength-of-materials/second-moment-of-area
title: "Second moment of area"
summary: "The property of a cross-section that sets bending stiffness, the parallel-axis theorem, and why I-beams have their shape."
prerequisites: [mechanics/rigid-body/parallel-axis-theorem]
tags: [strength-of-materials, bending, cross-section, beams]
aliases: [momento d'inerzia di una sezione, momento quadratico di superficie, momento d'inerzia di figure piane]
references:
  - title: "Second moment of area"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Second_moment_of_area"
    license: "CC-BY-SA-4.0"
    note: "Definition as an integral over the area with dimension length to the fourth power, and its distinction from the mass moment of inertia."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Lay a plastic ruler flat across a gap and it sags under a finger. Turn it on edge and it hardly moves. The material and the amount of it are the same; what has changed is how far the material lies from the middle of the section, measured in the direction of bending. The **second moment of area** puts a number on this. It adds up every small piece of the cross-section, each weighted by the *square* of its distance from an axis, so a piece twice as far away counts four times as much.

## Definition and origin

Let the cross-section lie in the $xy$ plane. Its second moments about the $x$ and $y$ axes are

$$
I_x = \int_A y^2\,\dd A, \qquad I_y = \int_A x^2\,\dd A .
$$

Here $y$ is the distance from the $x$ axis, so $I_x$ measures the spread in the $y$ direction. The unit is $\mathrm{m^4}$; tables of sections often use $\mathrm{cm^4}$, with $1\unit{cm^4} = 10^4\unit{mm^4} = 10^{-8}\unit{m^4}$. As an integral of a square, $I_x$ is always positive.

Why the square? Bend a beam so that its axis takes a radius of curvature $R$ and assume that plane sections stay plane. Fibres at distance $y$ from the unstretched layer, on the outer side of the curve, have length $(R + y)\theta$ instead of $R\theta$, so their strain is $y/R$. For an elastic material with Young's modulus $E$ the stress is $\sigma = Ey/R$. The force on an area $\dd A$ is $\sigma\,\dd A$, and its lever arm about the $x$ axis is again $y$. The bending moment is

$$
M = \int_A \sigma\,y\,\dd A = \frac ER\int_A y^2\,\dd A = \frac{EI_x}{R} .
$$

One factor of $y$ comes from the strain and one from the lever arm. The product $EI_x$ is the **bending stiffness** of the section: the material supplies $E$, the shape supplies $I_x$. This is the central result of [beam bending](../../continuum-mechanics/stress-and-constitutive-laws/beam-bending.md).

The axis cannot be chosen freely. In pure bending there is no net axial force, so $\int\sigma\,\dd A = (E/R)\int y\,\dd A = 0$. This condition places the unstretched layer, the **neutral axis**, at the centroid of the section, provided that the material is uniform and elastic.

## Basic shapes

For a rectangle of width $b$ and height $h$, with the $x$ axis through the centre and parallel to $b$, take strips of area $b\,\dd y$:

$$
I_x = \int_{-h/2}^{h/2} y^2\,b\,\dd y = b\left[\frac{y^3}{3}\right]_{-h/2}^{h/2} = \frac{bh^3}{12} .
$$

The height enters as a cube and the width only to the first power. A ruler of $30\unit{mm}\times3\unit{mm}$ has $I = 67.5\unit{mm^4}$ lying flat and $6750\unit{mm^4}$ on edge, a factor $(30/3)^2 = 100$.

For a circle, use the symmetry. Since $x^2 + y^2 = r^2$, the sum $I_x + I_y$ equals the **polar** second moment $J = \int r^2\,\dd A$. With rings of area $2\pi r\,\dd r$ and radius $a$,

$$
J = \int_0^a r^2\,2\pi r\,\dd r = \frac{\pi a^4}{2}, \qquad
I_x = I_y = \frac J2 = \frac{\pi a^4}{4} .
$$

A hole is subtracted: a tube with outer radius $a$ and inner radius $c$ has $I_x = \pi(a^4 - c^4)/4$. Subtraction works because an integral over an area is additive, but all the parts must refer to the *same* axis.

## The parallel-axis theorem

Real sections are assembled from rectangles whose centroids do not lie on the common axis. To move from one axis to another, let $I_c$ be the second moment about an axis through the centroid of a part of area $A$, and let a parallel axis lie at distance $d$. If $y'$ is measured from the centroid of the part, then the distance from the new axis is $y' + d$ and

$$
I = \int (y' + d)^2\,\dd A = \int y'^2\,\dd A + 2d\int y'\,\dd A + d^2\int\dd A = I_c + A\,d^2 .
$$

The middle term vanishes because $y'$ is measured from the centroid. This is the [parallel axis theorem](../../mechanics/rigid-body/parallel-axis-theorem.md) of rigid bodies with area in place of mass. It shows that, among parallel axes, the centroidal one gives the smallest value. A quick check: the rectangle about its base has $d = h/2$, so $I = bh^3/12 + bh\,h^2/4 = bh^3/3$, which agrees with integrating $by^2$ from $0$ to $h$.

## Worked example: a T-section

A flange $120\unit{mm}$ wide and $20\unit{mm}$ thick sits on a web $20\unit{mm}$ wide and $120\unit{mm}$ high. Each has area $2400\unit{mm^2}$.

![T-section of the example, to scale, in millimetres. The dots are the centroids of flange and web. The centroidal axis of the whole section lies 95 mm above the base, 35 mm from each dot because the two areas are equal.](../../../figures/structural-engineering/strength-of-materials/t-section-centroid.svg)

**Step 1, the centroid.** The two parts have centroids at $60$ and $130\unit{mm}$ above the base, so

$$
\bar y = \frac{2400\times60 + 2400\times130}{4800} = 95\unit{mm} .
$$

**Step 2, each part about the common axis.** Both distances are $d = 35\unit{mm}$, and $Ad^2 = 2400\times35^2 = 2.94\times10^6\unit{mm^4}$ for each part.

| | $bh^3/12$ ($10^6\unit{mm^4}$) | $Ad^2$ ($10^6\unit{mm^4}$) | sum ($10^6\unit{mm^4}$) |
|---|---|---|---|
| flange | 0.08 | 2.94 | 3.02 |
| web | 2.88 | 2.94 | 5.82 |
| total | 2.96 | 5.88 | **8.84** |

So $I_x = 8.84\times10^6\unit{mm^4} = 884\unit{cm^4}$. An independent check uses rectangles with their base on the axis, $bh^3/3$. Below the axis there is $20\times95^3/3 = 5.716\times10^6$; above it, a block $120\times45$ minus the empty corners, $(120\times45^3 - 100\times25^3)/3 = 3.124\times10^6$. The sum is again $8.84\times10^6\unit{mm^4}$.

The flange contributes almost entirely through $Ad^2$: its own term is under $3\%$ of its total.

## Why I-beams have their shape

The theorem explains the shape. To gain stiffness with a fixed amount of steel, put area where $d$ is large. An I-section does this with two flanges, joined by a thin web. The figure compares three sections of equal area, $3080\unit{mm^2}$. The I-section has flanges $100\times10\unit{mm}$ and a web $180\times6\unit{mm}$.

![Three sections of equal area, $3080$ square millimetres, drawn to the same scale. From left to right $I_x$ grows from 79 to 1027 to 2098 cm to the fourth power. The dash-dotted line is the centroidal axis; the flanges are the darker parts of the I-section.](../../../figures/structural-engineering/strength-of-materials/equal-area-sections.svg)

The I-section is about $27$ times as stiff as the square and about twice as stiff as the solid rectangle of the same height. Its flanges hold $65\%$ of the area and supply $86\%$ of $I_x$. A useful limit follows: if all the area sat in two thin flanges at distance $h/2$ from the axis, $I_x$ would be $Ah^2/4$, three times the $Ah^2/12$ of a solid rectangle. For this area and height that is $3080\unit{cm^4}$, and the I-section reaches $68\%$ of it. The rest is the price of the web, which cannot be removed: it keeps the flanges apart and carries most of the shear force.

The advantage has a direction. About the vertical axis the same I-section has only $I_y = 167\unit{cm^4}$, nearly $13$ times less than $I_x$. A beam laid on its side wastes its shape.

## Common mistakes and limits

- **Adding $bh^3/12$ for parts whose centroids are off the axis.** In the T-section this would give $2.96$ instead of $8.84\times10^6\unit{mm^4}$.
- **Using the theorem between two axes neither of which is centroidal.** Go through the centroid: subtract $Ad^2$ first, then add the new term.
- **Confusing it with the [moment of inertia](../../mechanics/rigid-body/moment-of-inertia.md).** Engineers often use the same name and letter, but that quantity weights mass, is in $\mathrm{kg\,m^2}$ and governs rotation.
- **Reading stiffness as strength.** The largest stress is $My_\text{max}/I$, so strength depends on the section modulus $I/y_\text{max}$, treated in [stresses in beams](stresses-in-beams.md).
- **Taking $J$ for the torsion of any section.** The polar moment gives the torsional stiffness of circular sections. For an open thin-walled section such as an I it greatly overestimates it; see [torsion of shafts](torsion-of-shafts.md).
- **Bending about an arbitrary axis.** $M = EI_x/R$ with the beam curving in the plane of the load assumes that $x$ is a principal axis, for example when the section has an axis of symmetry along $x$ or $y$. An angle section loaded parallel to one leg also deflects sideways.
- **Making the web ever thinner.** The integral keeps rewarding it, but thin plates in compression or shear buckle locally.

The value of $I$ enters [beam deflections](beam-deflections.md), where the sag is inversely proportional to $EI$, and the [buckling of columns](column-buckling.md), where the smaller of the two principal second moments usually decides.
