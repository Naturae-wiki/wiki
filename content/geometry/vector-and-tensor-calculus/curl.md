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

The curl of a vector field measures its local tendency to circulate. A small paddle wheel placed in a flowing fluid spins where the curl of the velocity field is non-zero, and the curl vector points along the wheel's axis. It is built from the operator $\nabla$ defined with the [gradient](gradient.md).

## Definition

For a differentiable vector field $\vec A=A_x\,\uI+A_y\,\uJ+A_z\,\uK$ the curl is the vector field

$$
\nabla\times\vec A=
\begin{vmatrix}
\uI & \uJ & \uK\\
\partial_x & \partial_y & \partial_z\\
A_x & A_y & A_z
\end{vmatrix}
=\Big(\partial_yA_z-\partial_zA_y\Big)\uI+\Big(\partial_zA_x-\partial_xA_z\Big)\uJ+\Big(\partial_xA_y-\partial_yA_x\Big)\uK
$$

where $\partial_x=\partial/\partial x$ and so on. The determinant is a mnemonic: the derivatives act on the components, not multiply them. The dimensions of the curl are those of $\vec A$ divided by length.

## Circulation per unit area

The component of the curl along a unit vector $\vers n$ is the circulation of $\vec A$ around a tiny loop perpendicular to $\vers n$, divided by the loop's area $\Delta S$:

$$
\vers n\cdot(\nabla\times\vec A)=\lim_{\Delta S\to0}\frac{1}{\Delta S}\oint\vec A\cdot\dd\vec\ell
$$

with the loop traversed counterclockwise as seen from the tip of $\vers n$ (right-hand rule). This is the local content of [Stokes' theorem](stokes-theorem.md).

## Key properties and uses

Two identities hold for any sufficiently smooth fields: $\nabla\times(\nabla f)=\vec 0$ and $\nabla\cdot(\nabla\times\vec A)=0$. A force with zero curl on a simply connected region is conservative and equals $-\nabla U$. In electromagnetism Faraday's law is $\nabla\times\vec E=-\partial_t\vec B$ and Ampère-Maxwell's law is $\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\,\partial_t\vec E$. In fluid mechanics $\vec\omega=\nabla\times\vec v$ is the vorticity.

**Example.** A rigid rotation with angular velocity $\Omega\,\uK$ has velocity $\vec v=\vec\Omega\times\vec r = \Omega(-y\,\uI+x\,\uJ)$. Then $\partial_xv_y-\partial_yv_x=\Omega-(-\Omega)=2\Omega$, so $\nabla\times\vec v=2\Omega\,\uK$: the curl is twice the angular velocity. For $\Omega=3\unit{rad/s}$ it is $6\unit{s^{-1}}$ along $\uK$.

**Limiting case.** A radial field $\vec A=\vec r$ gives $\partial_yA_z-\partial_zA_y=0$ and likewise for the other components, so $\nabla\times\vec r=\vec 0$: purely radial fields do not circulate.

Together with the [divergence](divergence.md), the curl completes the first-order differential operators of vector calculus.
