---
id: geology/structural-geology/strain-in-rocks
title: "Strain in rocks"
summary: "Measuring deformation from distorted fossils and pebbles, the strain ellipse, pure and simple shear and finite strain."
prerequisites: [continuum-mechanics/continuum-kinematics/strain-tensor, geology/structural-geology/stress-in-the-crust]
tags: [structural-geology, strain, strain-ellipse, simple-shear, boudinage]
aliases: [deformazione delle rocce, ellisse di deformazione, taglio puro e taglio semplice]
references:
  - title: "Shear (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Shear_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: foliation normal to shortening, stretched pebbles, S- and L-tectonites, shear zones from inches to kilometres wide."
  - title: "Boudinage"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Boudinage
    license: CC-BY-SA-4.0
    note: "Checked: stretching of a competent layer, fracture or necking, ribbon and chocolate-tablet forms, size range, origin of the name."
  - title: "Strain partitioning"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Strain_partitioning
    license: CC-BY-SA-4.0
    note: "Checked: partitioning among grains and regions, weak micas and strong quartz, non-commuting order of pure and simple shear."
  - title: "Finite strain theory"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Finite_strain_theory
    license: CC-BY-SA-4.0
    note: "Checked: matrix of simple shear and its Cauchy-Green tensors, principal stretches, polar decomposition into rotation and stretch."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some conglomerates contain pebbles drawn out like cigars, and some slates contain fossil shells that lean to one side. Rivers do not make cigar-shaped pebbles all pointing the same way, and the animals were not lopsided. The rock around them has changed shape while solid, and the pebbles and shells changed with it. If the original shape is known, the distortion can be measured. This is the study of strain in rocks. It asks how much a rock has been stretched, shortened and sheared, not what forces did it.

[Stress in the crust](stress-in-the-crust.md) is force per area and acts at one moment. Strain is a change of shape and adds up over millions of years. A rock at the surface has lost most of the stress that deformed it, but it keeps the strain.

## Stretch and the strain ellipse

Take a line in the rock of original length $l_0$ and present length $l$. Its **stretch** is $\lambda = l/l_0$, and its *elongation* is $\lambda - 1$. A second quantity is the **angular shear** $\psi$: two lines that met at a right angle now meet at $90^\circ - \psi$. The **shear strain** is $\gamma = \tan\psi$.

The small-strain form of the [strain tensor](../../continuum-mechanics/continuum-kinematics/strain-tensor.md) assumes changes of a per cent or less. In rocks a stretch of 2 or more is common, so the full *finite strain* is needed.

A picture replaces much of the algebra. If the strain is **homogeneous**, that is, the same everywhere in the piece considered, straight lines stay straight and parallel lines stay parallel. A circle then becomes an ellipse, the **strain ellipse**. Its half-axes, compared with the radius of the circle, are the largest stretch $\lambda_1$ and the smallest $\lambda_2$. Their ratio

$$
R = \frac{\lambda_1}{\lambda_2}
$$

measures the intensity of the distortion. The product $\lambda_1\lambda_2$ is the change of area. In three dimensions a sphere becomes an ellipsoid with three axes. If one direction is shortened and the other two are stretched, objects become pancakes and the rock tends to split into sheets. If one direction is stretched and the others are shortened, they become cigars and the rock carries a lineation.

## Pure shear and simple shear

The same ellipse can be reached in different ways.

**Pure shear** squeezes the rock in one direction and lets it extend at right angles. The axes of the ellipse stay attached to the same lines of rock and do not turn.

**Simple shear** slides thin layers over each other like a pack of cards. A point at height $y$ moves by $\gamma y$ parallel to the layers. The matrix of this movement, the [deformation gradient](../../continuum-mechanics/continuum-kinematics/deformation-gradient.md), gives

$$
\lambda_{1,2} = \sqrt{1 + \frac{\gamma^2}{4}} \pm \frac{\gamma}{2},\qquad \tan 2\theta = \frac{2}{\gamma},
$$

where $\theta$ is the angle between the long axis and the shear plane. The product $\lambda_1\lambda_2$ is 1: in this plane the area is unchanged. The first tiny increment stretches rock at $45^\circ$ to the shear plane. As $\gamma$ grows, the long axis turns towards that plane.

| $\gamma$ | $\lambda_1$ | $R$ | $\theta$ |
|---|---|---|---|
| 0.5 | 1.28 | 1.6 | $38.0^\circ$ |
| 1.5 | 2.00 | 4.0 | $26.6^\circ$ |
| 5 | 5.19 | 27 | $10.9^\circ$ |
| 10 | 10.1 | 102 | $5.7^\circ$ |

![A circle inside a square before deformation, then after pure shear and after simple shear with a shear strain of 1.5, drawn to scale. The two ellipses have the same shape, with axial ratio 4 and unchanged area. Solid and dashed lines inside them are the long and short axes. In simple shear the axes turn during the deformation](../../../figures/geology/structural-geology/pure-and-simple-shear-ellipses.svg)

The two ellipses in the figure are identical in shape. One deformed pebble cannot say which process made it. The shear plane must be known, for example from the edge of a [shear zone](shear-zones-and-tectonic-fabrics.md), or the rock must contain asymmetric structures.

**Order matters.** Stretch a block by 2 and shorten it by $\frac12$, then shear it by $\gamma = 1$ parallel to the stretch: $R = 4.3$. Do the shear first and the same pure shear afterwards: $R = 8.1$. Matrices do not commute, and nor do deformations. The final or **finite** strain is the result of many increments, and it does not reveal their history by itself.

## Strain gauges made by nature

**Round objects.** Some limestones consist of ooids, small grains that start almost spherical. If they deform exactly as the rock does, each one is a strain ellipse, and $R$ is read directly from a section.

**Pebbles** start elongated. Let a pebble have an original axial ratio $R_i$ and let the rock strain have ratio $R_s$. If its long axis lay along the stretching direction, its final ratio is $R_sR_i$, the largest possible. If it lay at right angles, and $R_s > R_i$, the final ratio is $R_s/R_i$, the smallest. Multiplying and dividing the two extremes,

$$
R_s = \sqrt{R_{\max}R_{\min}},\qquad R_i = \sqrt{\frac{R_{\max}}{R_{\min}}}.
$$

**Example.** On a face containing the stretching and shortening directions, pebble ratios range from $2.7$ to $6.0$. Then $R_s = 4.0$, and the most elongated pebbles started at $1.5$. If the area of the section did not change, $\lambda_1 = \sqrt{4} = 2$ and $\lambda_2 = 0.5$. The rock has been stretched to twice its length and flattened to half its thickness. If $20\%$ of the area was lost, by minerals dissolving into water, the same ratio means $\lambda_1 = 1.79$ and $\lambda_2 = 0.45$. A ratio alone cannot distinguish the two cases.

**Fossils** often contain two lines known to have been perpendicular, such as the hinge of a symmetrical shell and its midline. Let the hinge have made an angle $\alpha$ with the stretching direction, and the midline $90^\circ - \alpha$ on the other side. Lengths along the stretching direction are multiplied by $\lambda_1$ and those across it by $\lambda_2$, so the new angles satisfy $\tan\alpha' = \tan\alpha/R$ and $\tan\beta' = 1/(R\tan\alpha)$. The unknown $\alpha$ disappears on multiplying:

$$
R = \frac{1}{\sqrt{\tan\alpha'\tan\beta'}}.
$$

**Example.** The slaty foliation shows the stretching direction. A hinge now lies at $20^\circ$ to it, and the midline at $10^\circ$ on the other side. Then $R = 1/\sqrt{0.364\times0.176} = 3.95$. The right angle has become $30^\circ$, an angular shear of $60^\circ$, and the hinge originally stood at $\alpha = 55^\circ$. The angles give the ratio although the original size of the shell is unknown.

**Broken layers.** A stiff layer in a softer matrix cannot stretch as easily as its surroundings. It fractures or thins at regular intervals into sausage-shaped pieces called **boudins**, from the French word for a blood sausage. They are typically from about a centimetre to some $20\unit{m}$ in thickness. Adding the lengths of rigid pieces gives the original length of the layer. If five pieces of $12\unit{cm}$ now span $84\unit{cm}$, the stretch is $84/60 = 1.4$. If the pieces themselves thinned, this is a minimum.

## Strain is uneven

Deformation is rarely the same throughout a rock. Weak minerals such as mica take up more of it than quartz or feldspar, and weak beds more than strong ones. On a larger scale, one part of a region may carry sideways sliding while thrusts in another carry the shortening. This is **strain partitioning**. A hard pebble in a soft mud records less strain than the rock as a whole, so its $R_s$ is a lower limit.

**How long did it take?** Suppose a shear zone $100\unit{m}$ wide carries a displacement of $1\unit{km}$. Then $\gamma = 1000/100 = 10$ on average. At $10\unit{mm}$ per year the movement needs $10^5$ years, a mean shear strain rate of $3\times10^{-12}\unit{s^{-1}}$. If the zone were $1\unit{km}$ wide, $\gamma$ would be $1$, and the rate ten times lower. Such slow rates allow solid rock to [flow instead of breaking](brittle-and-ductile-deformation.md) when it is warm enough.

## Common mistakes and limits

- **Reading stress from strain.** The short axis of the ellipse shows total shortening. In simple shear it turns with progressive deformation, so it need not be the direction of greatest compression.
- **Assuming round pebbles.** Taking every ratio as strain would give anything from $2.7$ to $6.0$ in the example.
- **Using an oblique face.** A cut through an ellipsoid at an arbitrary angle shows an ellipse, but not the principal one. At least three differently oriented faces are generally needed.
- **Treating a fold as homogeneous strain.** Straight beds became curved. Strain must be measured in pieces small enough to be nearly uniform.
- **Forgetting displacement.** Strain does not include bodily movement or rotation. A block can travel $100\unit{km}$ on a thrust with almost no internal strain.

## Connections

Strain gives the geometry, and [brittle and ductile deformation](brittle-and-ductile-deformation.md) explains when rocks can reach it without breaking. Rotation of flakes by the same law, $\tan\alpha' = \tan\alpha/R$, produces the foliation described in [metamorphic textures](../metamorphism/metamorphic-textures-and-foliation.md). Layers that buckle instead of thickening form [folds](folds.md).
