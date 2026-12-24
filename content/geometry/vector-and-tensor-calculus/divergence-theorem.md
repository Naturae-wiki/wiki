---
id: geometry/vector-and-tensor-calculus/divergence-theorem
title: Divergence theorem
summary: The flux of a vector field through a closed surface equals the integral of its divergence over the enclosed volume.
prerequisites: [geometry/vector-and-tensor-calculus/divergence]
tags: [vector-calculus, integral-theorems, flux]
aliases: [teorema della divergenza, teorema di Gauss]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

To find how many people are leaving a building, on balance, you can go room by room and count how many more walk out than walk in, or you can stand at the outer doors. People who go from one room to the next do not matter: they count as one out and one in. The **divergence theorem**, also called Gauss's theorem, is this remark applied to vector fields. The [divergence](divergence.md) says how much of the field is produced in each small volume; adding it over a whole region gives exactly the net amount that comes out through the boundary surface. The theorem lets us trade a volume integral for a surface integral, and choose whichever is easier or whichever can be measured.

## Statement

Let $V$ be a bounded region of space whose boundary $S=\partial V$ is a closed, piecewise smooth surface (it may have edges, like a cube). Let $\vec A$ be a vector field with continuous first derivatives on $V$ and on $S$. Then

$$
\oint_S \vec A\cdot\dd\vec S=\int_V \nabla\cdot\vec A\;\dd V .
$$

Here $\dd V$ is the volume element and $\dd\vec S=\vers n\,\dd S$ is the area element, with $\vers n$ the unit normal pointing **out** of $V$. The left-hand side is the flux of $\vec A$ through $S$.

Both sides have the units of $\vec A$ times an area. On the right, the divergence contributes $[A]$ per metre and the volume cubic metres, which together make $[A]\,\mathrm{m^2}$.

## The idea: shared faces cancel

Cut $V$ into many small cells. The divergence is the outward flux per unit volume, so each cell has an outward flux of about $(\nabla\cdot\vec A)\,\Delta V$, and adding all the cells gives the volume integral. Now add the same fluxes face by face. A face shared by two cells is counted twice, with opposite normals, since "out" of one cell is "into" the next. The two contributions cancel. Only the faces on the outer surface have no partner, and their sum is the flux through $S$. Panel (a) of the figure shows this for six cells.

![(a) Six cells filling a region: the outward fluxes through every shared face (thin blue arrows, in pairs) cancel, and only those through the outer boundary (thick red arrows) remain. (b) The column used in the proof: it stands on a small area $\dd x\,\dd y$, enters the region at $z_1(x,y)$ and leaves it at $z_2(x,y)$, so only its two ends touch the boundary, with outward normals pointing down and up.](../../../figures/geometry/vector-and-tensor-calculus/divergence-theorem-cells-and-column.svg)

## Proof

The cancellation picture can be replaced by an exact calculation, which needs only the fundamental theorem of calculus. Take first a region that every line parallel to an axis crosses in a single segment, such as a ball or any convex body, and consider only the component $A_z$.

Above each point $(x,y)$ of the shadow $D$ that the region casts on the $xy$ plane, $V$ extends from $z_1(x,y)$ to $z_2(x,y)$. Integrating along this column,

$$
\int_V\frac{\partial A_z}{\partial z}\,\dd V=\iint_D\left[\int_{z_1}^{z_2}\frac{\partial A_z}{\partial z}\,\dd z\right]\dd x\,\dd y=\iint_D\big[A_z(x,y,z_2)-A_z(x,y,z_1)\big]\,\dd x\,\dd y .
$$

Next look at the flux of $A_z\,\uK$ through $S$, which is $\oint_SA_zn_z\,\dd S$ with $n_z$ the $z$ component of $\vers n$. On the upper surface $z=z_2(x,y)$ the outward normal and the area element are

$$
\vers n=\frac{1}{w}\left(-\frac{\partial z_2}{\partial x},\,-\frac{\partial z_2}{\partial y},\,1\right),\qquad \dd S=w\,\dd x\,\dd y,\qquad w=\sqrt{1+\left(\frac{\partial z_2}{\partial x}\right)^2+\left(\frac{\partial z_2}{\partial y}\right)^2},
$$

so $n_z\,\dd S=\dd x\,\dd y$: a tilted patch has more area, but its normal is less vertical, and the two effects cancel. On the lower surface the outward normal points down and $n_z\,\dd S=-\dd x\,\dd y$. Vertical walls, if there are any, have $n_z=0$. Therefore

$$
\oint_SA_zn_z\,\dd S=\iint_D\big[A_z(x,y,z_2)-A_z(x,y,z_1)\big]\,\dd x\,\dd y=\int_V\frac{\partial A_z}{\partial z}\,\dd V .
$$

Columns along $x$ and $y$ give the same result for $A_x$ and $A_y$. Adding the three equalities proves the theorem for such a region. A region of more complicated shape is cut into pieces of this kind; the fluxes through the cuts cancel in pairs, as in panel (a).

## Worked examples

**A cube, face by face.** Let $\vec A=x^2\,\uI+y^2\,\uJ+z^2\,\uK$ on the unit cube $0\le x,y,z\le1$, in arbitrary units. The divergence is $2(x+y+z)$, and its integral is $2\left(\tfrac12+\tfrac12+\tfrac12\right)=3$. For the surface, the face $x=1$ has $\vec A\cdot\vers n=1$ and area $1$, so its flux is $1$; on the face $x=0$ the normal component is zero. The other two pairs are the same, and the total is again $3$.

**Heat from a warm ball.** A ball of radius $R=2.0\unit{cm}$ generates heat uniformly, $s=5.0\times10^5\unit{W/m^3}$. In a steady state no energy accumulates, so the heat flux $\vec q$, in $\mathrm{W/m^2}$, satisfies $\nabla\cdot\vec q=s$. By symmetry $\vec q$ is radial and has the same size all over the surface. The theorem gives

$$
4\pi R^2\,q=\tfrac43\pi R^3\,s \quad\Rightarrow\quad q=\frac{sR}{3}=3.3\times10^3\unit{W/m^2} .
$$

The total power is $\tfrac43\pi R^3s=16.8\unit{W}$. We have found the flux at the surface without solving any differential equation, and without knowing the conductivity of the ball.

## When the hypotheses fail

Consider the inverse-square field $\vec A=\vec r/r^3$. Its divergence is zero wherever it is defined, yet its flux through a sphere of radius $R$ centred on the origin is $\tfrac{1}{R^2}\cdot4\pi R^2=4\pi$. There is no contradiction: the field is singular at the origin, so the theorem cannot be applied to the full ball.

It can be applied to the region *between* a small sphere around the origin and any larger closed surface enclosing it. That region has two boundary surfaces, and the outward normal on the inner one points towards the origin. The total flux is zero, so what enters through the small sphere leaves through the outer surface. The flux of $\vec r/r^3$ is therefore $4\pi$ through every closed surface around the origin, whatever its shape, and zero through every closed surface that leaves the origin outside. This is the mathematical content of [Gauss's law for gravity](../../mechanics/gravitation-and-central-forces/gausss-law-for-gravity.md) and of its electric counterpart.

## Useful consequences

**Conservation laws.** Let $\rho$ be the density of a conserved quantity and $\vec J$ its current density, with $\partial_t\rho+\nabla\cdot\vec J=0$. Integrating over a fixed volume, the total amount $Q=\int_V\rho\,\dd V$ obeys $\dd Q/\dd t=-\oint_S\vec J\cdot\dd\vec S$: it changes only by what crosses the boundary.

**Gradient form.** Apply the theorem to $\vec A=p\,\vec c$, with $p$ a scalar field and $\vec c$ any constant vector. Since $\nabla\cdot(p\vec c)=\vec c\cdot\nabla p$ and $\vec c$ is arbitrary,

$$
\oint_Sp\,\dd\vec S=\int_V\nabla p\;\dd V .
$$

If $p$ is the [pressure](../../fluid-dynamics/fluid-statics/pressure.md) in a fluid at rest, $\nabla p=\rho_\text{f}\,\vec g$, with $\rho_\text{f}$ the uniform fluid density and $\vec g$ the acceleration of gravity. The force on a submerged body is $-\oint p\,\dd\vec S=-\rho_\text{f}V\vec g$: the weight of the displaced fluid, directed upwards. This is Archimedes' principle for a body of any shape.

**Green's first identity.** Choosing $\vec A=f\,\nabla g$, for scalar fields $f$ and $g$, gives $\int_V\left(f\,\nabla^2g+\nabla f\cdot\nabla g\right)\dd V=\oint_Sf\,\nabla g\cdot\dd\vec S$, which is integration by parts in three dimensions.

## Common mistakes

- **Using an open surface.** The theorem needs a closed one. For a hemisphere, include the flat base, then subtract its flux if only the dome is wanted.
- **Reversing the normal.** Outward means out of $V$, so on the wall of a cavity it points into the cavity.
- **"Zero net flux means zero field."** A uniform field has zero flux through every closed surface. The theorem fixes only the total; finding the field itself, as for the warm ball, also needs symmetry.
- **Ignoring singular points** inside the volume, as shown above.

## Connections

The theorem extends the [divergence](divergence.md) from a point to a finite region. Its companion for circulation is [Stokes' theorem](stokes-theorem.md), and its version in the plane is the flux form of [Green's theorem](greens-theorem.md). Later pages use it to prove [uniqueness theorems](../../electromagnetism/boundary-value-problems/uniqueness-theorems.md) for the electrostatic potential.
