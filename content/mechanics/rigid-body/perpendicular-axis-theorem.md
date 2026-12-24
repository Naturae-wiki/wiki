---
id: mechanics/rigid-body/perpendicular-axis-theorem
title: "Perpendicular axis theorem"
summary: "For a plane lamina, I_z = I_x + I_y."
prerequisites: [mechanics/rigid-body/moment-of-inertia]
tags: [rigid-body, moment-of-inertia]
aliases: [teorema degli assi perpendicolari]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Spin a coin on a table about its vertical diameter, or lay it flat and turn it about its centre like a wheel. Which is harder to set turning, and by how much? For a flat body there is a shortcut that answers without a new integral. The distance of a point from an axis standing up out of the sheet is the hypotenuse of a right triangle, whose legs are the distances from two axes drawn on the sheet. The moment of inertia uses squared distances, so Pythagoras' theorem for each speck of mass becomes a sum rule for the whole body. The wheel-like rotation is exactly twice as hard for a very thin coin.

## Statement

Take a flat body, or **lamina**: all its mass lies in one plane, which we choose as the $xy$ plane. Let $I_x$ and $I_y$ be its [moments of inertia](moment-of-inertia.md) about two perpendicular axes lying in the plane, and $I_z$ the moment about the axis perpendicular to the plane through the point where they cross. All are in $\mathrm{kg\,m^2}$. Then

$$
I_z = I_x + I_y .
$$

The shape, the outline and the distribution of mass over the sheet are arbitrary, and holes are allowed. The crossing point is arbitrary too. It need not be the center of mass, or even a point of the body. Three conditions do matter:

- the body is flat;
- the three axes are mutually perpendicular;
- they all pass through the **same point**.

## Proof

Look at a mass element $\dd m$ at the point $(x, y, 0)$, on the left of the figure.

- Its distance from the $x$ axis is $|y|$, so it contributes $y^2\,\dd m$ to $I_x$.
- Its distance from the $y$ axis is $|x|$, so it contributes $x^2\,\dd m$ to $I_y$.
- Its distance from the $z$ axis is $R = \sqrt{x^2 + y^2}$, so it contributes $(x^2 + y^2)\,\dd m$ to $I_z$.

Adding over the whole body,

$$
I_z = \int(x^2 + y^2)\,\dd m = \int x^2\,\dd m + \int y^2\,\dd m = I_y + I_x . \qquad\blacksquare
$$

Note the crossing of letters: $I_x$ contains $y^2$, because a moment of inertia measures distance *from* its axis.

![Left: a lamina seen face on. The element d$m$ is at distance $|y|$ from the $x$ axis, $|x|$ from the $y$ axis and $R$ from the $z$ axis, which points out of the page. Right: the ratio $(I_x + I_y)/I_z$ for a uniform cylinder about its centre. It is 1 for a flat disc and grows with the height $h$; for a coin with $h/R = 1/6$ the error is still below one per cent.](../../../figures/mechanics/rigid-body/lamina-distances.svg)

## What happens when the body is thick

For a body with thickness, the squared distances from the $x$ and $y$ axes are $y^2 + z^2$ and $x^2 + z^2$. The same sum now gives

$$
I_x + I_y = \int(x^2 + y^2 + 2z^2)\,\dd m = I_z + 2\int z^2\,\dd m .
$$

The extra term is never negative. So for every body $I_x + I_y\ge I_z$, with equality only if all the mass has $z = 0$. This is one of the triangle inequalities obeyed by the [principal moments](principal-axes-of-inertia.md).

How thin must a body be? Take a uniform cylinder of radius $R$ and height $h$, with the origin at its centre. There $\int z^2\,\dd m = \frac1{12}Mh^2$ and $I_z = \frac12MR^2$, so

$$
\frac{I_x + I_y}{I_z} = 1 + \frac{Mh^2/6}{MR^2/2} = 1 + \frac{h^2}{3R^2} .
$$

A coin of radius $12\unit{mm}$ and thickness $2\unit{mm}$ has $h/R = 1/6$, and the theorem is wrong by only $0.93\%$. For a cylinder as tall as its diameter, $h = 2R$, the ratio is $\frac73$ and the theorem is useless, as the curve on the right of the figure shows.

## Using it with symmetry

The theorem is one equation for three unknowns. It is most useful when symmetry supplies a second one.

- **Thin disc about a diameter.** All diameters are equivalent, so $I_x = I_y$. The moment about the symmetry axis is $\frac12MR^2$ (see [common bodies](moments-of-inertia-of-common-bodies.md)), so $2I_x = \frac12MR^2$ and $I_x = \frac14MR^2$. A direct integral over strips gives the same with more work.
- **Thin ring about a diameter.** $I_z = MR^2$, so $I_x = \frac12MR^2$. About a line in its plane *tangent* to the ring, the [parallel axis theorem](parallel-axis-theorem.md) then adds $MR^2$, for a total of $\frac32MR^2$.
- **Square plate about a diagonal.** The two midlines are equivalent, so each has half of $I_z$. The two diagonals are also perpendicular to each other and equivalent, so each has half of the same $I_z$. The moment about a diagonal is therefore equal to that about a midline, $\frac1{12}Ma^2$ for side $a$, although the two axes look quite different.

The last example shows a general fact. If the pair of in-plane axes is turned about the same crossing point, $I_x$ and $I_y$ may each change, but $I_z$ does not. Hence $I_x + I_y$ is the same for every perpendicular pair through that point.

## Worked example: a panel turning about its corner

A thin uniform panel of mass $M = 1.5\unit{kg}$ has sides $a = 0.80\unit{m}$ along $x$ and $b = 0.60\unit{m}$ along $y$. It is pinned at one corner and swings in its own plane. What is its moment of inertia about the pin?

Put the origin at the corner. About the $x$ axis, which runs along an edge, the panel is a set of rods of length $b$ turning about their ends. About the $y$ axis, it is a set of rods of length $a$ turning about their ends:

$$
I_x = \tfrac13Mb^2 = \tfrac13(1.5)(0.60)^2 = 0.18\unit{kg\,m^2}, \qquad I_y = \tfrac13Ma^2 = \tfrac13(1.5)(0.80)^2 = 0.32\unit{kg\,m^2} .
$$

The pin is the $z$ axis, so $I_z = 0.18 + 0.32 = 0.50\unit{kg\,m^2}$.

**Check by another road.** About the centre of the panel the two in-plane moments are $\frac1{12}Mb^2$ and $\frac1{12}Ma^2$, so the perpendicular one is $\frac1{12}M(a^2 + b^2) = 0.125\unit{kg\,m^2}$. The corner is $d = \frac12\sqrt{0.80^2 + 0.60^2} = 0.50\unit{m}$ from the centre. The parallel axis theorem adds $Md^2 = 0.375\unit{kg\,m^2}$, which gives $0.50\unit{kg\,m^2}$ again.

The numbers have a practical meaning. Opening the panel like a door, about its shorter edge, takes $0.32/0.50 = 64\%$ of the torque needed to swing it about the pin with the same angular acceleration.

## Common mistakes

- **Applying it to solid bodies.** For a solid sphere all three moments are $\frac25MR^2$, and $\frac25 + \frac25\ne\frac25$. The rule is for sheets only.
- **Using it with the wrong axis as the sum.** The large one is the axis *perpendicular to the sheet*. The two in-plane moments are always the smaller ones.
- **Mixing crossing points.** Moments about the two midlines of a panel cannot be added to give the moment about a corner. Shift the axes first, with the parallel axis theorem.
- **Using in-plane axes that are not perpendicular.** The proof needs $x$ and $y$ to be the legs of a right triangle.
- **Confusing it with the parallel axis theorem.** That one holds for any body, and moves an axis without turning it. This one relates three different directions at one point.

## Connections

In the language of the [inertia tensor](inertia-tensor.md), a lamina in the $xy$ plane has $I_{zz} = I_{xx} + I_{yy}$. Its products of inertia $I_{xz}$ and $I_{yz}$ vanish, because each contains a factor $z = 0$. The normal to a flat body is therefore a [principal axis](principal-axes-of-inertia.md) at every point of the plane, and the one with the largest moment. That is why a tossed plate can spin steadily about its normal, as the page on the [torque-free rigid body](torque-free-rigid-body.md) explains.
