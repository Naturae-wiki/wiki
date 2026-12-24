---
id: geometry/vector-and-tensor-calculus/curl
title: Curl
summary: A vector measure of the local rotation of a vector field.
prerequisites: [geometry/vector-and-tensor-calculus/gradient]
tags: [vector-calculus, vector-fields, circulation]
aliases: [rotore]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Drop a tiny paddle wheel into a stream and let the water carry it along. Besides drifting, it may spin. The **curl** of the velocity field tells you how: its direction is the axis about which the wheel spins fastest, and its size is twice the wheel's angular velocity. What counts is the spin of the wheel itself, not the shape of its path. Water can run in perfect circles without turning the wheel, and it can run in straight lines and turn it steadily. The same construction applies to any vector field, including electric and magnetic fields in which nothing moves, once "spin" is replaced by *circulation around a small loop*.

## Definition

For a vector field $\vec A=A_x\,\uI+A_y\,\uJ+A_z\,\uK$ with differentiable components, the curl is the vector field

$$
\nabla\times\vec A=
\left(\partial_yA_z-\partial_zA_y\right)\uI+\left(\partial_zA_x-\partial_xA_z\right)\uJ+\left(\partial_xA_y-\partial_yA_x\right)\uK ,
$$

where $\partial_x$ is short for $\partial/\partial x$, and so on. It is remembered as the [cross product](../vector-algebra/cross-product.md) of $\nabla$ with $\vec A$, written as a determinant:

$$
\nabla\times\vec A=
\begin{vmatrix}
\uI & \uJ & \uK\\
\partial_x & \partial_y & \partial_z\\
A_x & A_y & A_z
\end{vmatrix} .
$$

The determinant is only a mnemonic: the derivatives in the second row act on the components in the third. Every term is the derivative of one component along a *different* direction, whereas the [divergence](divergence.md) uses the derivative of each component along its own. The units of the curl are those of $\vec A$ per metre, so a velocity field has a curl in $\mathrm{s^{-1}}$, as an angular velocity should.

## Circulation per unit area

The **circulation** of $\vec A$ around a closed curve is the line integral $\oint\vec A\cdot\dd\vec\ell$: the component of the field along the direction of travel, added up around the loop. Compute it for a small rectangle in the $xy$ plane, with sides $\Delta x$ and $\Delta y$ and centre $(x,y)$, travelled counterclockwise.

- Bottom side, travelled along $+x$: $A_x(x,y-\tfrac{\Delta y}{2})\,\Delta x$.
- Right side, along $+y$: $A_y(x+\tfrac{\Delta x}{2},y)\,\Delta y$.
- Top side, along $-x$: $-A_x(x,y+\tfrac{\Delta y}{2})\,\Delta x$.
- Left side, along $-y$: $-A_y(x-\tfrac{\Delta x}{2},y)\,\Delta y$.

The right and left sides together give the change of $A_y$ across the width, $\partial_xA_y\,\Delta x\,\Delta y$ to leading order. The bottom and top together give minus the change of $A_x$ across the height, $-\partial_yA_x\,\Delta y\,\Delta x$. Therefore

$$
\oint\vec A\cdot\dd\vec\ell \approx \left(\partial_xA_y-\partial_yA_x\right)\Delta x\,\Delta y .
$$

The bracket is the $\uK$ component of the curl. Loops in the other two coordinate planes give the other components, and for a small flat loop of area $\Delta S$ with unit normal $\vers n$ in any direction,

$$
\vers n\cdot(\nabla\times\vec A)=\lim_{\Delta S\to0}\frac{1}{\Delta S}\oint\vec A\cdot\dd\vec\ell .
$$

The direction of travel and $\vers n$ are linked by the right-hand rule: seen from the tip of $\vers n$, the loop runs counterclockwise. This form contains no coordinates, so it defines the curl independently of the axes.

## Why the wheel turns at half the curl

Mark two short perpendicular lines in a fluid with velocity $\vec v$, one along $x$ and one along $y$. The far end of the line along $x$ moves sideways relative to its near end at a rate $\partial_xv_y$ per unit length, so that line turns counterclockwise at angular velocity $\partial_xv_y$. The line along $y$ turns counterclockwise at $-\partial_yv_x$, the minus sign appearing because a tip moving towards $+x$ turns it clockwise. A small wheel turns at the average of the two,

$$
\omega_\text{wheel}=\tfrac12\left(\partial_xv_y-\partial_yv_x\right)=\tfrac12\,\uK\cdot(\nabla\times\vec v) .
$$

![A small paddle wheel, with one blade marked in red with a dot, carried by three flows. (a) Rigid rotation: after a quarter of the orbit the wheel has made a quarter turn. (b) Shear flow: the wheel moves along a straight line and still turns clockwise. (c) A vortex with speed proportional to $1/r$: the wheel goes round the centre, but its marked blade always points the same way. Arrows show the velocity, scaled separately in each panel.](../../../figures/geometry/vector-and-tensor-calculus/curl-paddle-wheels.svg)

The figure shows the three cases worth remembering:

- **Rigid rotation** at angular velocity $\Omega$: $\vec v=\Omega(-y\,\uI+x\,\uJ)$, so the curl is $\Omega-(-\Omega)=2\Omega$ along $\uK$. The wheel turns at $\Omega$, together with everything else.
- **Shear flow**, $\vec v=\gamma y\,\uI$, with $\gamma$ the shear rate in $\mathrm{s^{-1}}$: the curl is $0-\gamma=-\gamma$. All streamlines are straight, yet the upper side of the wheel is pushed harder than the lower one.
- **Free vortex**, with speed $K/r$ along circles, $K$ being a constant: the curl is zero everywhere except on the axis.

For the last case, and for any flow in circles with speed $v(r)$, use a loop made of two arcs of angle $\varphi$ at radii $r$ and $r+\Delta r$, joined by two radial sides. The radial sides are perpendicular to the flow and contribute nothing. The outer arc gives $(r+\Delta r)\,v(r+\Delta r)\,\varphi$, the inner one $-r\,v(r)\,\varphi$. Dividing by the area $r\,\varphi\,\Delta r$,

$$
\uK\cdot(\nabla\times\vec v)=\frac1r\,\frac{\dd}{\dd r}\big(r\,v(r)\big) .
$$

With $v=\Omega r$ this is $2\Omega$, as before; with $v=K/r$ the product $rv$ is constant and the curl vanishes.

## Worked example: a simple tornado

Model a tornado as a core of radius $a=50\unit{m}$ that rotates rigidly, surrounded by a free vortex, with a top wind speed of $50\unit{m/s}$ at the edge of the core. Inside, $\Omega=50/50=1.0\unit{rad/s}$ and the curl is $2.0\unit{s^{-1}}$, pointing vertically. Outside, the speed is $v=50\times50/r$ in metres per second with $r$ in metres, for example $12.5\unit{m/s}$ at $200\unit{m}$, and the curl is zero.

Check with circulations. Around the edge of the core it is $2\pi\times50\times50=1.57\times10^4\unit{m^2/s}$. The curl times the area of the core is $2.0\times\pi\times50^2=1.57\times10^4\unit{m^2/s}$, the same. A circle at $200\unit{m}$ gives $2\pi\times200\times12.5$, again the same: enlarging the loop adds only air with no curl.

## Two identities

For any scalar field $f$ and vector field $\vec A$ with continuous second derivatives,

$$
\nabla\times(\nabla f)=\vec 0, \qquad \nabla\cdot(\nabla\times\vec A)=0 .
$$

The $\uK$ component of the first is $\partial_x\partial_yf-\partial_y\partial_xf$, which vanishes because mixed derivatives can be taken in either order; the other components are alike. In the second, writing out the sum

$$
\partial_x(\partial_yA_z-\partial_zA_y)+\partial_y(\partial_zA_x-\partial_xA_z)+\partial_z(\partial_xA_y-\partial_yA_x)
$$

shows each mixed derivative twice, with opposite signs. The first identity says that a gradient field never circulates. The converse, that a field with zero curl is a gradient, holds on regions without holes through them (simply connected ones); it is the basis of the test for [conservative forces](../../mechanics/work-and-energy/conservative-forces.md).

## Common mistakes

- **"Circular streamlines mean curl."** The free vortex has circles and no curl, the shear flow has curl and no circles.
- **"The curl is the angular velocity."** For a rotating body it is twice the angular velocity.
- **"Radial fields have no curl."** True if the size depends only on $r$, as for $\vec r$ itself. A radial field that is stronger in some directions than in others does have a curl, because neighbouring radial sides of a small loop no longer cancel.
- **Forgetting the axis.** The circulation of the free vortex around its centre is $2\pi K$, not zero: the curl vanishes only where the field is defined.

## Connections

The curl uses the operator $\nabla$ from the [gradient](gradient.md) page and, in compact form, the [Levi-Civita symbol](levi-civita-symbol.md). Adding up small loops over a finite surface gives [Stokes' theorem](stokes-theorem.md). In fluid mechanics $\nabla\times\vec v$ is called the *vorticity*. In electromagnetism, Faraday's law $\nabla\times\vec E=-\partial_t\vec B$ says that a changing magnetic field $\vec B$ makes the electric field $\vec E$ circulate.
