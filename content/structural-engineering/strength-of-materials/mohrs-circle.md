---
id: structural-engineering/strength-of-materials/mohrs-circle
title: "Mohr's circle"
summary: A graphical way to find normal and shear stresses on any plane, principal stresses and maximum shear.
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/stress-tensor]
tags: [plane-stress, principal-stresses, shear-stress, strength-of-materials]
aliases: [cerchio di Mohr, circonferenza di Mohr, cerchi di Mohr]
references:
  - title: "Mohr's circle"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mohr%27s_circle
    license: CC-BY-SA-4.0
    note: "Checked in the text: centre at the average normal stress, principal stresses where the circle meets the normal-stress axis, double angles, and the shear sign conventions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pull a bar along its length. A cut square across it carries pure tension, but a cut at a slant carries shear as well. The bar is in one state of stress; what changes is the plane on which we look at it. This matters because materials do not care how we drew our axes. A brittle material tends to crack across the plane of greatest tension, and a ductile metal starts to slide where the shear is large, so we need the stresses on **all** planes through a point, not just on the two we happened to calculate. Mohr's circle displays them together. Each plane is one point of a circle, and the extreme values can be read from the drawing.

## The stresses on an inclined plane

Consider a thin plate with stresses acting in its own plane, a state called **plane stress**. At a point, the [stress tensor](../../continuum-mechanics/stress-and-constitutive-laws/stress-tensor.md) has three independent components in the axes $x$, $y$, usually given in $\mathrm{MPa}$: the normal stresses $\sigma_x$ and $\sigma_y$, positive in tension, and the shear stress $\tau_{xy}$. The shear is positive when, on the face whose outward normal is $+x$, it points towards $+y$. Balance of moments gives $\tau_{yx} = \tau_{xy}$.

Cut a small wedge by a plane whose normal $x'$ makes an angle $\theta$ with $x$, measured anticlockwise. Let $y'$ be $90^\circ$ anticlockwise from $x'$, so it lies along the cut. The slanted face has area $A$; the other two faces have areas $A\cos\theta$ (normal to $x$) and $A\sin\theta$ (normal to $y$). For the wedge to balance, the force per unit area on the slanted face must have components

$$
p_x = \sigma_x\cos\theta + \tau_{xy}\sin\theta, \qquad
p_y = \tau_{xy}\cos\theta + \sigma_y\sin\theta .
$$

Project this onto $x'$, with direction $(\cos\theta, \sin\theta)$, and onto $y'$, with direction $(-\sin\theta, \cos\theta)$:

$$
\sigma_{x'} = \sigma_x\cos^2\theta + \sigma_y\sin^2\theta + 2\tau_{xy}\sin\theta\cos\theta ,
$$

$$
\tau_{x'y'} = -(\sigma_x - \sigma_y)\sin\theta\cos\theta + \tau_{xy}\left(\cos^2\theta - \sin^2\theta\right) .
$$

With $\cos^2\theta = \tfrac12(1 + \cos2\theta)$, $\sin^2\theta = \tfrac12(1 - \cos2\theta)$ and $2\sin\theta\cos\theta = \sin2\theta$ these become

$$
\sigma_{x'} = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos2\theta + \tau_{xy}\sin2\theta ,
$$

$$
\tau_{x'y'} = -\frac{\sigma_x - \sigma_y}{2}\sin2\theta + \tau_{xy}\cos2\theta .
$$

## Why it is a circle

Move the average stress to the left of the first equation, square both equations and add them. The mixed terms cancel, and $\sin^22\theta + \cos^22\theta = 1$ removes the angle:

$$
\left(\sigma_{x'} - C\right)^2 + \tau_{x'y'}^2 = R^2, \qquad
C = \frac{\sigma_x + \sigma_y}{2}, \quad
R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} .
$$

In a graph of shear stress against normal stress this is a circle with centre $(C, 0)$ and radius $R$. Whatever $\theta$ is, the point $(\sigma_{x'}, \tau_{x'y'})$ lies on it.

To see where, define the angle $2\theta_\text{p}$ by $R\cos2\theta_\text{p} = (\sigma_x - \sigma_y)/2$ and $R\sin2\theta_\text{p} = \tau_{xy}$. The addition formulas then give

$$
\sigma_{x'} = C + R\cos(2\theta_\text{p} - 2\theta), \qquad
\tau_{x'y'} = R\sin(2\theta_\text{p} - 2\theta) .
$$

The angle appears doubled, and with a minus sign. If the shear axis is drawn **positive downwards**, the minus sign is absorbed: turning the plane anticlockwise by $\theta$ moves the point anticlockwise by $2\theta$. This page uses that convention.

The drawing takes four steps:

1. Mark $X = (\sigma_x, \tau_{xy})$, the plane with normal $x$, with positive shear plotted downwards.
2. Mark $Y = (\sigma_y, -\tau_{xy})$, the plane with normal $y$. It is $90^\circ$ away in the material, so $180^\circ$ away on the circle.
3. Join them. The line crosses the normal-stress axis at the centre $C$.
4. Draw the circle through $X$ and $Y$.

## Principal stresses and maximum shear

The circle meets the horizontal axis at two points, where the shear is zero. These are the **principal stresses**, the largest and smallest normal stresses among the planes considered:

$$
\sigma_1 = C + R, \qquad \sigma_2 = C - R, \qquad
\tan2\theta_\text{p} = \frac{2\tau_{xy}}{\sigma_x - \sigma_y} .
$$

They act on perpendicular planes, and in the language of algebra they are the [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of the two-by-two stress matrix. The top and bottom of the circle give the largest in-plane shear, $\tau_\text{max} = R = (\sigma_1 - \sigma_2)/2$. They are $90^\circ$ from the principal points on the circle, so the planes of maximum shear lie at $45^\circ$ to the principal planes. The normal stress on them is $C$, in general not zero.

## Worked example

At a point of a plate, $\sigma_x = 80\unit{MPa}$, $\sigma_y = -20\unit{MPa}$ and $\tau_{xy} = 40\unit{MPa}$. Then

$$
C = \frac{80 - 20}{2} = 30\unit{MPa}, \qquad R = \sqrt{50^2 + 40^2} = 64.0\unit{MPa} ,
$$

so $\sigma_1 = 94.0\unit{MPa}$, $\sigma_2 = -34.0\unit{MPa}$ and the largest in-plane shear is $64.0\unit{MPa}$. Point $X$ lies $2\theta_\text{p} = \arctan(40/50) = 38.7^\circ$ below the axis. The plane of greatest tension therefore has its normal at $\theta_\text{p} = 19.3^\circ$ anticlockwise from $x$.

![Left: the given stresses on an element aligned with the axes, and the same state on an element turned to the principal directions, where no shear remains. Right: Mohr's circle for this state. X and Y are the planes with normals along x and y. Turning the plane by 30 degrees moves the point by 60 degrees round the circle, from X to N.](../../../figures/structural-engineering/strength-of-materials/mohrs-circle-plane-stress.svg)

Now take the plane at $\theta = 30^\circ$. The formulas give

$$
\sigma_{x'} = 30 + 50\cos60^\circ + 40\sin60^\circ = 89.6\unit{MPa},
$$

$$
\tau_{x'y'} = -50\sin60^\circ + 40\cos60^\circ = -23.3\unit{MPa} .
$$

This is point $N$, reached from $X$ by turning $60^\circ$ anticlockwise. As a check, the sum of the normal stresses on two perpendicular planes is always $2C$: here the plane at $120^\circ$ carries $-29.6\unit{MPa}$, and $89.6 - 29.6 = 60 = 80 - 20$.

## Limiting cases

- **Simple tension**, $\sigma_x = \sigma$ and the rest zero. $C = R = \sigma/2$, so the circle passes through the origin. The greatest shear is $\sigma/2$, on planes at $45^\circ$ to the pull.
- **Pure shear**, $\sigma_x = \sigma_y = 0$. The circle is centred on the origin and $\sigma_1 = -\sigma_2 = |\tau_{xy}|$. This is the state at the surface of a shaft in [torsion](torsion-of-shafts.md). It explains why a twisted stick of chalk, weak in tension, breaks along a helix at about $45^\circ$ to its axis.
- **Equal normal stresses, no shear.** $R = 0$ and the circle shrinks to a point: every plane in this set carries the same tension and no shear.

## Common mistakes and limits

- **Forgetting to halve the angle.** Angles on the circle are twice the angles in the material.
- **Mixing sign conventions.** Some books plot the shear upwards, or call it positive when it turns the element clockwise. The radius and the principal stresses are unaffected, but the direction of rotation can be reversed. Choose one convention and check it with the formulas.
- **Forgetting the third direction.** In plane stress the free surface is also a principal plane, with zero stress. If $\sigma_1$ and $\sigma_2$ have the same sign, the greatest shear at the point is not $R$. For $\sigma_1 = 80\unit{MPa}$ and $\sigma_2 = 40\unit{MPa}$ the in-plane value is $20\unit{MPa}$, but planes tilted out of the plate reach $(80 - 0)/2 = 40\unit{MPa}$.
- **Reading more into it than it says.** The circle rests on equilibrium alone, so it holds for any material, elastic or not. It describes one point of the body, and does not say whether the material fails there.

## Where it leads

Deciding on failure needs a rule that compares the principal stresses with a measured strength: that is the job of the [yield criteria](yield-criteria.md) of Tresca, built on the greatest shear, and von Mises. [Thin-walled pressure vessels](thin-walled-pressure-vessels.md) are a common case in which the third direction matters. In [soil mechanics](../geotechnical-and-hydraulic-engineering/soil-shear-strength.md), where compression is taken as positive, a soil fails when its circle touches a sloping line. The same construction works for other symmetric tensors in the plane, including the strain and the second moments of area of a section.
