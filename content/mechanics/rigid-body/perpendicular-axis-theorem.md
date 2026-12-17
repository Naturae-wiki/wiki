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
For a flat body (a **lamina**) lying in the $xy$ plane, the moment of inertia about the $z$ axis, perpendicular to the plane, equals the sum of the moments about two perpendicular axes $x$ and $y$ lying in the plane and crossing at the same point:

$$
I_z = I_x + I_y
$$

## Proof

For a lamina every mass element has $z = 0$. The squared distances from the three axes are $y^2$ (from the $x$ axis), $x^2$ (from the $y$ axis) and $x^2 + y^2$ (from the $z$ axis). Hence

$$
I_z = \int(x^2 + y^2)\,\dd m = \int x^2\,\dd m + \int y^2\,\dd m = I_y + I_x
$$

The theorem holds only for plane bodies: for a thick body the $z^2$ terms in $I_x$ and $I_y$ spoil it.

## Examples

- **Thin disc about a diameter.** By symmetry $I_x = I_y$, and $I_z = \frac12 MR^2$, so $I_x = \frac14 MR^2$.
- **Thin ring about a diameter.** $I_z = MR^2$, so $I_x = \frac12 MR^2$.
- **Rectangular plate** $a\times b$ about the axis through the centre perpendicular to it: $I_x = \frac1{12}Mb^2$ (a stack of rods of length $b$), $I_y = \frac1{12}Ma^2$, so $I_z = \frac1{12}M(a^2 + b^2)$.

## Relation to the inertia tensor

For a lamina in the $xy$ plane the [inertia tensor](inertia-tensor.md) has $I_{zz} = I_{xx} + I_{yy}$, and $I_{xz} = I_{yz} = 0$: the normal to the plate is always a [principal axis](principal-axes-of-inertia.md).
