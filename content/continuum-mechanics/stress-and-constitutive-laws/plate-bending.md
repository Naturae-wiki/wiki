---
id: continuum-mechanics/stress-and-constitutive-laws/plate-bending
title: "Plate bending"
summary: "Deformation of thin flat plates under transverse loads, governed by the biharmonic equation."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/beam-bending]
tags: [continuum-mechanics, elasticity, plates, biharmonic-equation, structures]
aliases: [flessione delle piastre, piastre sottili, equazione di Sophie Germain-Lagrange]
references:
  - title: "Kirchhoff–Love plate theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kirchhoff%E2%80%93Love_plate_theory"
    license: "CC-BY-SA-4.0"
    note: "Text only: normals stay straight and normal, thickness unchanged, flexural rigidity, biharmonic equation for isotropic plates. Formulas and circular-plate results not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A window pane pushed by the wind, the bottom of a tank, the skin of a loudspeaker: all are flat, thin, and loaded across their surface. A [beam](beam-bending.md) bends in one direction only. A plate can bend in two directions at once, and the two are coupled, because a sheet stretched along $x$ tries to shrink along $y$. The effect is easy to see with a rubber eraser: bend it into an arch and its cross-section curls the opposite way, like a saddle. In a wide plate the neighbouring material prevents that curl, and the plate is stiffer for it.

The theory is the beam theory of the previous page with one more dimension. The strains are proportional to the distance from a middle surface that does not stretch, the stresses add up to moments, and equilibrium gives an equation of fourth order for the deflection.

## Setting and assumptions

The middle surface of the plate lies in the plane $x,y$, and $z$ is the distance from it, positive **downwards**, between $-h/2$ and $h/2$, with $h$ the thickness. The load $q(x,y)$ is a force per unit area, in pascals, acting downwards, and $w(x,y)$ is the downward deflection of the middle surface. **Kirchhoff-Love theory** assumes that

1. the plate is thin: $h$ is much less than the span;
2. segments perpendicular to the middle surface stay straight, unstretched and perpendicular to it;
3. slopes are small, and the deflection is small compared with $h$, so that the middle surface is not stretched;
4. the material is homogeneous, isotropic and linearly elastic, with Young's modulus $Y$ and Poisson's ratio $\nu$;
5. $\sigma_{zz}$ is negligible beside the stresses in the plane.

## From curvature to moments

As in the beam, a perpendicular segment tilts with the surface, so the point at distance $z$ moves by $u_x=-z\,\partial_xw$ and $u_y=-z\,\partial_yw$. The strains in the plane are

$$
\varepsilon_{xx}=-z\,\partial_x^2w,\qquad\varepsilon_{yy}=-z\,\partial_y^2w,\qquad\varepsilon_{xy}=-z\,\partial_x\partial_yw .
$$

With $\sigma_{zz}=0$, [Hooke's law](elastic-moduli.md) reads $Y\varepsilon_{xx}=\sigma_{xx}-\nu\sigma_{yy}$ and $Y\varepsilon_{yy}=\sigma_{yy}-\nu\sigma_{xx}$. Solve for the stresses:

$$
\sigma_{xx}=\frac{Y}{1-\nu^2}(\varepsilon_{xx}+\nu\varepsilon_{yy}),\qquad
\sigma_{yy}=\frac{Y}{1-\nu^2}(\varepsilon_{yy}+\nu\varepsilon_{xx}),\qquad
\sigma_{xy}=\frac{Y}{1+\nu}\,\varepsilon_{xy} .
$$

The moments **per unit length of section**, in $\mathrm{N\,m/m}=\mathrm N$, are the integrals of $\sigma z$ over the thickness. Since $\int z^2\,\dd z=h^3/12$,

$$
\begin{aligned}
M_x&=\int\sigma_{xx}z\,\dd z=-D\left(\partial_x^2w+\nu\,\partial_y^2w\right),\\
M_y&=\int\sigma_{yy}z\,\dd z=-D\left(\partial_y^2w+\nu\,\partial_x^2w\right),\\
M_{xy}&=\int\sigma_{xy}z\,\dd z=-D(1-\nu)\,\partial_x\partial_yw,
\end{aligned}
\qquad D=\frac{Yh^3}{12(1-\nu^2)} .
$$

$D$, in $\mathrm{N\,m}$, is the **flexural rigidity**. $M_x$ bends the strips parallel to $x$, and $M_{xy}$ twists them. The greatest stress is at the faces, $z=\pm h/2$: $|\sigma_{xx}|=6|M_x|/h^2$.

## Equilibrium and the plate equation

Start from the equilibrium of a volume element, given by Cauchy's equation (*balance equations*) with no acceleration, and integrate over the thickness. Define the shear forces per unit length $Q_x=\int\sigma_{xz}\,\dd z$ and $Q_y=\int\sigma_{yz}\,\dd z$.

**Moments.** Multiply the $x$ component, $\partial_x\sigma_{xx}+\partial_y\sigma_{xy}+\partial_z\sigma_{xz}=0$, by $z$ and integrate. The last term, by parts, gives $[z\,\sigma_{xz}]-Q_x$, and the bracket vanishes because no tangential force acts on the faces. The same holds for $y$. So

$$
\partial_xM_x+\partial_yM_{xy}=Q_x,\qquad \partial_xM_{xy}+\partial_yM_y=Q_y .
$$

**Vertical forces.** Integrating the $z$ component over the thickness, with the load $q$ supplied by the faces or by the weight,

$$
\partial_xQ_x+\partial_yQ_y=-q .
$$

Insert the first two in the third: $\partial_x^2M_x+2\,\partial_x\partial_yM_{xy}+\partial_y^2M_y=-q$. With the moments above and constant $D$, the left side is

$$
-D\left[\partial_x^4w+\nu\,\partial_x^2\partial_y^2w+2(1-\nu)\,\partial_x^2\partial_y^2w+\nu\,\partial_x^2\partial_y^2w+\partial_y^4w\right].
$$

The terms with $\nu$ cancel, and what remains is

$$
D\left(\frac{\partial^4w}{\partial x^4}+2\,\frac{\partial^4w}{\partial x^2\partial y^2}+\frac{\partial^4w}{\partial y^4}\right)=D\,\nabla^2\nabla^2w=q .
$$

The operator $\nabla^4=\nabla^2\nabla^2$, the [Laplacian](../../geometry/vector-and-tensor-calculus/laplacian.md) applied twice, is called **biharmonic**. Two conditions are needed along the edge. A *clamped* edge has $w=0$ and zero slope across the edge. A *simply supported* one has $w=0$ and zero bending moment about the edge. A *free* edge has zero moment and zero effective vertical force; the latter includes a contribution from the twisting moment, and is easy to get wrong.

## The circular plate

For a circular plate of radius $R$ under uniform load, $w$ depends only on the distance $r$ from the centre and $\nabla^2f=\frac1r\frac{\dd}{\dd r}\left(r\frac{\dd f}{\dd r}\right)$. Let $f=\nabla^2w$. Integrating $\nabla^2f=q/D$ twice, and rejecting the solution $\ln r$, which is infinite at the centre, $f=qr^2/(4D)+C_1$. Repeating the step,

$$
w=\frac{q\,r^4}{64D}+\frac{C_1r^2}4+C_2 .
$$

**Clamped edge.** $w'(R)=0$ gives $C_1=-qR^2/(8D)$, and $w(R)=0$ gives $C_2=qR^4/(64D)$. So

$$
w=\frac{q\,(R^2-r^2)^2}{64D},\qquad w(0)=\frac{qR^4}{64D} .
$$

Along the radius and along the circle the curvatures are $w''$ and $w'/r$, and the moments follow:

$$
M_r=\frac q{16}\left[(1+\nu)R^2-(3+\nu)r^2\right],\qquad M_\theta=\frac q{16}\left[(1+\nu)R^2-(1+3\nu)r^2\right].
$$

At the edge $M_r=-qR^2/8$, the greatest moment of all. The greatest stress is therefore at the edge, $\sigma=\frac34q(R/h)^2$, and not at the centre.

**Simply supported edge.** The condition is now $M_r(R)=0$. The result is

$$
w(0)=\frac{5+\nu}{1+\nu}\,\frac{qR^4}{64D},\qquad M_r=\frac{(3+\nu)\,q\,(R^2-r^2)}{16} .
$$

For $\nu=0.3$ the centre sinks $4.1$ times more than with a clamped edge, and the greatest stress has moved to the centre.

![Circular plate under uniform load, computed for a Poisson's ratio of 0.3. Left: shape of a diametral section, with the clamped plate (full line) level at the edge and the simply supported one (dashed) sinking 4.1 times deeper. Right: bending moment along the radius, divided by the load and the squared radius. When the edge is clamped the moment changes sign and is greatest there; when it is supported the greatest value is at the centre](../../../figures/continuum-mechanics/stress-and-constitutive-laws/circular-plate-deflection-and-moment.svg)

**Rectangular plates.** For simply supported sides $a$ and $b$, a load $q_0\sin(\pi x/a)\sin(\pi y/b)$ gives a deflection of the same shape, since each pair of derivatives only multiplies it by a constant:

$$
w=\frac{q_0}{\pi^4D\,(1/a^2+1/b^2)^2}\,\sin\frac{\pi x}a\,\sin\frac{\pi y}b .
$$

A uniform load is a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) of such terms. Summing them, for a square plate $w(\text{centre})=0.00406\,qa^4/D$.

## Worked examples

**A round window.** A glass disc with $R=150\unit{mm}$, $h=10\unit{mm}$, $Y=70\unit{GPa}$ and $\nu=0.22$ holds a pressure difference of $50\unit{kPa}$. Then $D=6.13\unit{kN\,m}$. If the edge is clamped the centre moves by $0.065\unit{mm}$, and the greatest stress is $0.75\cdot50\unit{kPa}\cdot15^2=8.4\unit{MPa}$, at the edge. If the edge rests on a soft gasket and can tilt, the figures are $0.28\unit{mm}$ and $13.6\unit{MPa}$, at the centre. Real mounts lie in between.

**A sheet that is too thin.** A steel sheet $1.0\unit{m}$ square and $2.0\unit{mm}$ thick ($Y=200\unit{GPa}$, $\nu=0.29$, $\rho=7850\unit{kg/m^3}$, $D=146\unit{N\,m}$) is simply supported on its four sides and carries its own weight, $q=\rho gh=154\unit{Pa}$. The formula gives $0.00406\cdot154/146=4.3\unit{mm}$. That is twice the thickness, so assumption 3 fails: the middle surface must stretch, it resists, and the true deflection is smaller, above all if the sides cannot slide inwards.

## Checks

- **Strip.** If nothing depends on $y$, $D\,w''''=q$: the beam equation, with $YI$ per unit width $Yh^3/12$ replaced by $D$. The factor $1/(1-\nu^2)$, $1.09$ for steel, is the stiffness gained by preventing the sideways contraction.
- **Dimensions.** $qR^4/D$ is $\mathrm{(N/m^2)\,m^4/(N\,m)}=\mathrm m$.
- **Total force.** At the edge of the circular plate $Q_r=-D\,\dd f/\dd r=-qR/2$. Times $2\pi R$, it is the whole load $\pi R^2q$.

## Common mistakes and limits

- **Treating a plate as two crossed beams.** That omits the twisting moment, which carries a good part of the load.
- **Using the theory when $w$ approaches $h$.** The stretching of the middle surface makes the problem nonlinear.
- **Forgetting the edge.** Clamped and supported plates differ by a factor of 4 in deflection and in the place where they break.
- **Ignoring shear in thick plates.** For spans below about ten thicknesses the deflection due to shear begins to matter.

## Connections

This page extends [beam bending](beam-bending.md) to two dimensions. Replacing $q$ by $-\rho h\,\partial_t^2w$ gives the vibrations of plates, visible in the figures that sand forms on a vibrating sheet. A bending rigidity of the same kind governs biological [membranes](../../condensed-matter-physics/soft-matter/membranes.md), which are fluid in their plane but resist curvature.
