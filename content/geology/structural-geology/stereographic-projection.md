---
id: geology/structural-geology/stereographic-projection
title: "Stereographic projection in structural geology"
summary: "Plotting planes and lines on equal-area nets, poles, great circles and contoured fabric diagrams."
prerequisites: [geology/structural-geology/orientation-of-planes-and-lines]
tags: [structural-geology, stereonet, equal-area-projection, orientation-data, fabric-diagram]
aliases: [proiezione stereografica, reticolo di Schmidt, reticolo di Wulff]
references:
  - title: "Stereographic projection"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Stereographic_projection
    license: CC-BY-SA-4.0
    note: "Checked: angle preservation, Wulff net (1902 paper), plotting steps, angle between two points, lower hemisphere in geology, planes plotted by poles."
  - title: "Lambert azimuthal equal-area projection"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lambert_azimuthal_equal-area_projection
    license: CC-BY-SA-4.0
    note: "Checked: chord construction, formulas, equal-area property, Lambert 1772, Schmidt net, poles instead of traces, no map keeps both angles and areas."
  - title: "Strike and dip"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Strike_and_dip
    license: CC-BY-SA-4.0
    note: "Checked: strike, dip, trend and plunge, right-hand rule, apparent dip."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A geologist comes back from a day in the hills with two hundred pairs of angles in a notebook. Each pair says how one bed, fault or mineral streak was oriented. Spread over a [map](../field-methods/geological-maps.md), the numbers do not show what they have in common. The stereographic projection gathers them in one circle. It ignores *where* each measurement was made and shows only *which way* it points. Folds, intersecting faults and preferred directions then become visible patterns.

The trick is to move every plane and line, without turning it, until it passes through the centre of one imaginary sphere. A line then pierces the sphere at a point, and a plane cuts it along a **great circle**, a circle whose centre is the centre of the sphere. What remains is to draw the sphere on flat paper.

## From the sphere to the paper

Orientations are given as in [strike, dip and plunge](orientation-of-planes-and-lines.md). A line has a trend (its compass direction, measured the way it goes down) and a plunge $p$ below the horizontal. A plane has a strike and a dip $\delta$. Here the *right-hand rule* is used: looking along the strike, the plane dips to the right.

A line through the centre pierces the sphere twice, so one half of the sphere is enough. Structural geologists use the **lower hemisphere**, because the structures continue below the ground.

The rim of the drawing is the horizontal circle, called the **primitive**, with radius $R_0$ and north at the top. A line is plotted in the direction of its trend, at a distance $r$ from the centre that depends on $\psi = 90^\circ - p$, its angle from the vertical. Two rules for $r$ are in use.

**Equal angle.** The point on the lower hemisphere is joined to the zenith, the top of the sphere, and the join is marked where it crosses the horizontal plane. The angle at the zenith stands on the same arc as $\psi$ at the centre, so it is half as large:

$$
r = R_0\tan\frac{\psi}{2}.
$$

This is the stereographic projection in the strict sense. The printed grid is the **Wulff net**, after a paper of 1902 by the mineralogist George Wulff. Angles between curves are preserved, and great circles appear as arcs of circles.

**Equal area.** The distance is taken proportional to the straight chord from the lowest point of the sphere to the plotted point, $2\sin(\psi/2)$ for a sphere of radius 1. Dividing by the chord to the rim, $\sqrt2$, gives

$$
r = R_0\sqrt2\,\sin\frac{\psi}{2}.
$$

This projection was published by Johann Heinrich Lambert in 1772, and its grid is the **Schmidt net**. To see that it keeps areas, take the cap of the sphere within an angle $\psi$ of the vertical. Its area is $2\pi(1-\cos\psi) = 4\pi\sin^2(\psi/2)$. On paper it becomes a disc of area $\pi r^2 = 2\pi R_0^2\sin^2(\psi/2)$. The ratio is $R_0^2/2$ for every $\psi$, so rings of equal area on the sphere stay equal on paper.

![Vertical sections through the sphere, showing how a line plunging at angle p is brought to the paper at P′. Left: equal angle, by joining P to the zenith and stopping at the horizontal plane. Right: equal area, by swinging the chord from the lowest point S down to a tangent plane; the drawing is then reduced so that the rim has radius R₀](../../../figures/geology/structural-geology/hemisphere-projections.svg)

No flat map can keep both properties. With the equal-angle rule a small patch near the rim is drawn with four times the area of the same patch at the centre. Evenly scattered data would seem to crowd towards the centre. For judging how strongly orientations cluster, the equal-area net is therefore the right one, and it is used below. Both are called *stereonets* in practice.

## Great circles and poles

The **great circle** of a plane runs between the two ends of its strike on the primitive and bulges towards the dip direction. A gentle plane runs near the rim, a vertical one is a straight line through the centre.

To draw the plane 030/40 by hand:

1. Pin tracing paper over the net, draw the primitive and mark north.
2. Mark the strike, $30^\circ$ clockwise from north, on the rim.
3. Turn the tracing until this mark lies over the north point of the net.
4. Count $40^\circ$ inwards from the east point along the straight east-west line, and trace the great circle that passes there.
5. Turn the tracing back.

Many arcs make a tangle. It is simpler to plot, for each plane, the line perpendicular to it, its **pole**. The pole trends opposite to the dip direction and plunges at $90^\circ - \delta$. In step 4 it is found by counting $40^\circ$ from the *centre* towards the west. For 030/40 the pole is 300/50 (trend/plunge). Its distance from the centre is $R_0\sqrt2\sin20^\circ = 0.48R_0$.

## Worked example: two planes

Two sides of a fold, its limbs, are measured as A = 030/40 and B = 150/60. Where do they meet?

On the net, the line common to both planes is the point where the two great circles cross. The same answer comes from vectors. With axes east, north and up, a line of trend $t$ and plunge $p$ is $(\cos p\sin t,\ \cos p\cos t,\ -\sin p)$. The poles, 300/50 and 060/30, are

$$
\hat n_A = (-0.557,\ 0.321,\ -0.766),\qquad \hat n_B = (0.750,\ 0.433,\ -0.500).
$$

The intersection is perpendicular to both, so it lies along their [cross product](../../geometry/vector-algebra/cross-product.md), $(0.171,\ -0.853,\ -0.482)$. This corresponds to trend $169^\circ$ and plunge $29^\circ$.

**Check.** The line lies in plane A, so its plunge must equal the [apparent dip](../field-methods/geological-cross-sections.md) of A in that direction. The direction is $138.7^\circ$ from the strike, and $\arctan(\tan40^\circ\sin138.7^\circ) = 29.0^\circ$. For B, $\arctan(\tan60^\circ\sin18.7^\circ) = 29.0^\circ$ too.

**Angle between the planes.** The scalar product of the poles is $0.105$, so they are $84^\circ$ apart. On the net one turns the tracing until both poles lie on one great circle and counts the degrees along it. If both limbs are the right way up, the angle inside the fold is $180^\circ - 84^\circ = 96^\circ$.

![Equal-area, lower-hemisphere plots. Left: the planes A (solid) and B (dashed) of the example, their poles, and their line of intersection, trend 169 and plunge 29 degrees. Right: 42 computer-generated poles of a folded bed, not field data, with the best-fitting great circle (dashed) and the direction perpendicular to it, which is the fold axis](../../../figures/geology/structural-geology/equal-area-net-planes-and-fold.svg)

## Patterns in many measurements

**A fold.** If a bed is folded like a sheet of corrugated iron, every part of it contains the direction of the [fold axis](folds.md). Every pole is then perpendicular to the axis, and the poles spread along one great circle, a **girdle**. The perpendicular to the girdle is the fold axis. The points in the right-hand diagram were scattered around the girdle of A and B, and the computed best fit returns an axis of 169/29.

The fit uses the average of the products $n_in_j$ of the pole components, a symmetric $3\times3$ matrix. Its [eigenvector](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) with the smallest eigenvalue is the direction most nearly perpendicular to all the poles.

**A preferred direction.** Aligned minerals, [foliations](../metamorphism/metamorphic-textures-and-foliation.md) or joints of one set form a *cluster*. To describe a fabric with hundreds of points, one contours their density. A common counting circle has radius $R_0/10$, which is $1\%$ of the area of the net and corresponds to a cap about $8^\circ$ in half-angle on the sphere. It is moved over the plot, the points inside are counted, and lines are drawn through equal counts.

**Example.** With $42$ points spread evenly over all directions, a circle of $1\%$ would hold $0.42$ points on average. In the generated data the fullest such cap centred on a data point contains $11$, or $26\%$ of the data in $1\%$ of the area: $26$ times the even density. A count of two would mean little, because random scatter often produces it somewhere on the net.

## Common mistakes and limits

- **Mixing strike conventions.** Read with the opposite rule, 030/40 dips north-west instead of south-east.
- **Confusing a plane with its pole.** A gentle plane has a pole near the centre. A cluster near the centre means nearly horizontal beds, not steep ones.
- **Contouring on an equal-angle net.** The density near the centre is then exaggerated.
- **Forgetting that position is lost.** Two unrelated areas plotted together can imitate a girdle.
- **Expecting an arch or a trough.** The net gives the axis but does not tell an upward-closing fold from a downward-closing one. That needs the map or the outcrop.

## Connections

The net is a working tool for most of structural geology. It finds the slip directions of [faults](faults.md), the axes of [folds](folds.md) and the relation between foliation and lineation in [shear zones](shear-zones-and-tectonic-fabrics.md). The orientations of the principal stresses in [stress in the crust](stress-in-the-crust.md) are plotted on it too.
