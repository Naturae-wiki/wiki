---
id: materials-engineering/ceramics-polymers-composites/composite-laminates
title: "Composite laminates"
summary: "Stacking plies at different angles, classical lamination theory, and why unsymmetric laminates warp."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/plate-bending, materials-engineering/ceramics-polymers-composites/fibre-composites]
tags: [composites, laminates, anisotropy, plates, thermal-stress]
aliases: ["laminati compositi", "teoria classica della laminazione"]
references:
  - title: "Composite laminate"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Composite_laminate"
    license: "CC-BY-SA-4.0"
    note: "Text only: assumptions of classical laminate theory; extensional, coupling and bending stiffnesses; a symmetric lay-up has no bending-stretching coupling. Formulas not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

One layer of parallel fibres is excellent along the fibres and poor across them. Few parts are loaded in one direction only, so thin layers, called **plies**, are stacked at different angles and bonded into a **laminate**, much as plywood is made from crossed sheets of wood. The designer can then choose how much stiffness to put in each direction. There is a price: the order of the plies matters as well as their number. A badly ordered stack bends when it is pulled, and leaves the mould curved.

## Notation and one ply

A lay-up lists the angles between the fibres and the $x$ axis, from the top ply to the bottom one. $[0/90]$ has two plies. The subscript $s$ means that the list is followed by its mirror image, so $[0/90]_s$ is $0/90/90/0$.

In the axes of the ply, 1 along the fibres and 2 across them, the thin layer is in plane stress. It needs four constants: the moduli $E_1$ and $E_2$ of [fibre composites](fibre-composites.md), the shear modulus $G_{12}$ and Poisson's ratio $\nu_{12}$, with $\nu_{21} = \nu_{12}E_2/E_1$. Solving the elastic law for the stresses gives

$$
\begin{pmatrix}\sigma_1\\ \sigma_2\\ \tau_{12}\end{pmatrix} =
\begin{pmatrix}Q_{11}&Q_{12}&0\\ Q_{12}&Q_{22}&0\\ 0&0&G_{12}\end{pmatrix}
\begin{pmatrix}\varepsilon_1\\ \varepsilon_2\\ \gamma_{12}\end{pmatrix},
$$

$$
Q_{11} = \frac{E_1}{1 - \nu_{12}\nu_{21}}, \quad
Q_{22} = \frac{E_2}{1 - \nu_{12}\nu_{21}}, \quad
Q_{12} = \nu_{12}\,Q_{22} .
$$

For a ply at angle $\theta$, the strains in ply axes are $\varepsilon' = R\,\varepsilon$, with $c = \cos\theta$, $s = \sin\theta$ and

$$
R = \begin{pmatrix}c^2&s^2&cs\\ s^2&c^2&-cs\\ -2cs&2cs&c^2 - s^2\end{pmatrix}.
$$

The work of the stresses is the same in both sets of axes: $\sigma^{\mathsf T}\varepsilon = \sigma'^{\mathsf T}\varepsilon' = \sigma'^{\mathsf T}R\,\varepsilon$ for every $\varepsilon$. So $\sigma = R^{\mathsf T}\sigma' = R^{\mathsf T}Q\,\varepsilon'$, and the stiffness of the ply in the $x,y$ axes is

$$
\bar Q = R^{\mathsf T}Q\,R .
$$

A rotation by $90^\circ$ simply exchanges $Q_{11}$ and $Q_{22}$. At other angles $\bar Q$ generally links stretching with shear.

## Classical lamination theory

Take the assumptions of [plate bending](../../continuum-mechanics/stress-and-constitutive-laws/plate-bending.md): the laminate is thin, the plies are perfectly bonded, and straight lines normal to the mid-plane stay straight and normal. Here the mid-plane may stretch. With $z$ positive downwards from it, and $w$ the downward deflection,

$$
\varepsilon(z) = \varepsilon^0 + z\,\kappa , \qquad
\kappa = \left(-\frac{\partial^2w}{\partial x^2},\ -\frac{\partial^2w}{\partial y^2},\ -2\frac{\partial^2w}{\partial x\,\partial y}\right) .
$$

The strain is continuous through the thickness. The stress $\bar Q_k\,\varepsilon(z)$ is not: it jumps where the angle changes. Integrate it over the thickness to get the forces $N$ (in $\mathrm{N/mm}$) and moments $M$ (in $\mathrm{N\,mm/mm} = \mathrm N$) per unit width. If ply $k$ lies between $z_{k-1}$ and $z_k$,

$$
N = \int\sigma\,\dd z = A\,\varepsilon^0 + B\,\kappa, \qquad
M = \int\sigma z\,\dd z = B\,\varepsilon^0 + D\,\kappa ,
$$

$$
A = \sum_k\bar Q_k(z_k - z_{k-1}), \quad
B = \tfrac12\sum_k\bar Q_k(z_k^2 - z_{k-1}^2), \quad
D = \tfrac13\sum_k\bar Q_k(z_k^3 - z_{k-1}^3) .
$$

$A$ is the in-plane stiffness, $D$ the bending stiffness and $B$ the **coupling** between them. In a symmetric laminate each ply at $z$ has a twin at $-z$, their contributions to $B$ cancel, and $B = 0$. The order of the plies does not affect $A$, but it changes $D$, because the outer plies count most. If $B$ is not zero, a pure pull $N$ produces a curvature as well as a stretch, unless moments are applied to keep the laminate flat.

**Check.** For one isotropic layer of thickness $h$, $D_{11} = Eh^3/[12(1 - \nu^2)]$, the flexural rigidity of a plate, and $B = 0$.

## Worked example: a cross-ply laminate

Use a carbon-epoxy ply with $E_1 = 139\unit{GPa}$, $E_2 = 7.4\unit{GPa}$, $\nu_{12} = 0.30$, $G_{12} = 4.5\unit{GPa}$ and thickness $t = 0.25\unit{mm}$. Then $Q_{11} = 139.7$, $Q_{22} = 7.44$ and $Q_{12} = 2.23\unit{GPa}$.

For $[0/90]_s$, $1\unit{mm}$ thick, half of the thickness has each direction:

$$
A_{11} = A_{22} = 0.5\,(139.7 + 7.44) = 73.6\unit{kN/mm}, \qquad A_{12} = 2.23\unit{kN/mm} .
$$

Pull with $N_x = 200\unit{N/mm}$, a mean stress of $200\unit{MPa}$. Solving $N = A\,\varepsilon^0$ gives $\varepsilon_x = 0.272\%$ and $\varepsilon_y = -0.008\%$. The stress $\sigma_x$ is $380\unit{MPa}$ in the $0^\circ$ plies and $20\unit{MPa}$ in the $90^\circ$ plies. Their mean is $200\unit{MPa}$, as equilibrium requires.

| Laminate | $E_x$ | $G_{xy}$ |
|---|---|---|
| $[0]$ | $139\unit{GPa}$ | $4.5\unit{GPa}$ |
| $[0/90]_s$ | $73.5\unit{GPa}$ | $4.5\unit{GPa}$ |
| $[45/{-45}]_s$ | $16.1\unit{GPa}$ | $35.7\unit{GPa}$ |
| $[0/45/{-45}/90]_s$ | $52.5\unit{GPa}$ | $20.1\unit{GPa}$ |

Plies at $\pm45^\circ$ carry shear, because shear along $x$ and $y$ is the same as tension and compression along the two diagonals, where these fibres lie. The table shows the trade: $[45/{-45}]_s$ is eight times stiffer in shear than the cross-ply laminate, but less than a quarter as stiff when pulled along $x$. The last laminate is **quasi-isotropic**: its in-plane stiffness is the same in every direction. Its bending stiffness is not.

In bending, $[0/90]_s$ has $D_{11}/D_{22} = 5.1$, although $A_{11} = A_{22}$: the $0^\circ$ plies are on the outside.

## Why unsymmetric laminates warp

Laminates are cured hot and then cooled. Along the fibres carbon-epoxy hardly contracts, and across them the resin makes it contract much more. Suppose expansion coefficients $\alpha_1 = 0$ and $\alpha_2 = 30\times10^{-6}\unit{K^{-1}}$, and $\Delta T = -150\unit{K}$.

Take $[0/90]$, with the $0^\circ$ ply on top ($-t < z < 0$). The stress is $\bar Q\,(\varepsilon - \alpha\,\Delta T)$. No external load acts, so $N = M = 0$. The two directions are exchanged by turning the plate over, so $\varepsilon_x^0 = \varepsilon_y^0 = \varepsilon^0$ and $\kappa_y = -\kappa_x$. The sums above then give

$$
\begin{aligned}
(Q_{11} + Q_{22} + 2Q_{12})\,t\;\varepsilon^0 - \tfrac12(Q_{11} - Q_{22})\,t^2\,\kappa_x &= (\beta_1 + \beta_2)\,t\,\Delta T,\\
-\tfrac12(Q_{11} - Q_{22})\,t^2\,\varepsilon^0 + \tfrac13(Q_{11} + Q_{22} - 2Q_{12})\,t^3\,\kappa_x &= \tfrac12(\beta_2 - \beta_1)\,t^2\,\Delta T,
\end{aligned}
$$

with $\beta_1 = Q_{12}\alpha_2 = 0.067\unit{MPa/K}$ and $\beta_2 = Q_{22}\alpha_2 = 0.223\unit{MPa/K}$. The solution is $\varepsilon^0 = -0.100\%$ and $\kappa_x = -6.6\times10^{-3}\unit{mm^{-1}}$, a radius of $152\unit{mm}$. The plate becomes a saddle: along $x$ its edges bend down, towards the ply that contracts more in that direction, and along $y$ they bend up. A square of side $20\unit{mm}$ has edges displaced by $0.33\unit{mm}$.

![Left: stress along x through the thickness of a symmetric cross-ply laminate pulled by 200 N/mm; the outer plies at 0 degrees carry 380 MPa, the inner ones at 90 degrees 20 MPa. Right: calculated height of a two-ply unsymmetric laminate after cooling by 150 K, along x (solid) and along y (dashed) through the centre.](../../../figures/materials-engineering/ceramics-polymers-composites/laminate-ply-stress-and-warping.svg)

**Check.** Let both plies have the same modulus $E$ and no Poisson effect. The equations reduce to $\kappa_x = 3(\alpha_2 - \alpha_1)\Delta T/(2h)$, with $h = 2t$: the known curvature of a bimetallic strip with equal layers.

The symmetric laminate stays flat, but it is not free of stress. The same data give $31\unit{MPa}$ of tension across the fibres of each ply after cooling. Adding the $20\unit{MPa}$ of the load example brings the $90^\circ$ plies to $51\unit{MPa}$, which could crack a resin-dominated direction.

## Common mistakes and limits

- **Averaging stresses instead of strains.** The plies share the strain. Their stresses differ widely, so strength is checked ply by ply.
- **Treating first cracking as final failure.** Cracks in the $90^\circ$ plies reduce the stiffness a little, while the $0^\circ$ plies may still carry the load.
- **"Symmetric means balanced."** A balanced laminate has a $-\theta$ ply for each $+\theta$ ply, which removes the coupling of stretch and shear. Symmetry removes $B$. Each can exist without the other.
- **Using the linear theory for large curvature.** When the displacement exceeds the thickness, the mid-plane must stretch. A large thin $[0/90]$ plate often takes a nearly cylindrical shape instead of a saddle.
- **Forgetting the edges.** The theory ignores stresses through the thickness. Near free edges these can separate the plies, a failure called delamination.

Laminates extend the single layer of [fibre composites](fibre-composites.md), and the change of axes is the one behind [Mohr's circle](../../structural-engineering/strength-of-materials/mohrs-circle.md). The thermal part rests on [thermal expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md). They are used in [aircraft structures](../../aerospace-engineering/flight-mechanics/aircraft-structures-and-flutter.md).
