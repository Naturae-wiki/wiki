---
id: structural-engineering/structural-analysis/direct-stiffness-method
title: "Direct stiffness method"
summary: "Assembling member stiffness matrices into one linear system for all joint displacements, the basis of structural software."
prerequisites: [structural-engineering/structural-analysis/statically-indeterminate-structures, algebra/linear-algebra/linear-operators]
tags: [structural-analysis, stiffness-matrix, trusses, computational-methods]
aliases: [metodo degli spostamenti, metodo della rigidezza, matrice di rigidezza]
references:
  - title: "Direct stiffness method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Direct_stiffness_method"
    license: "CC-BY-SA-4.0"
    note: "Member stiffness, transformation with direction cosines, assembly by adding expanded matrices, boundary conditions, symmetry of the global matrix, rigid motion of an unrestrained structure."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Think of a structure as a net of springs tied together at joints. Pull on one joint and it moves, stretching the springs around it, which pull on the next joints, until everything settles. Each spring is simple; the difficulty is that they all act at once. The **direct stiffness method** deals with this by asking a single question: where does each joint go? Write the force in each member in terms of the displacements of its two ends, add up the forces at each joint, and require balance. The result is one linear system, built by a recipe so regular that a computer can follow it for a frame with three members or thirty thousand.

## Stiffness of one bar

Take a bar of a [truss](trusses.md) between joints $i$ and $j$, with length $L$, Young's modulus $E$ and area $A$. Let $c$ and $s$ be the cosine and sine of the angle from the $x$ axis to the direction from $i$ to $j$. The unit vector along the bar is $\vec e = (c, s)$.

Let the ends move by small displacements $\vec u_i$ and $\vec u_j$, in metres. To first order, motion across the bar only turns it. Its elongation is the relative displacement projected on the axis, and its axial force, positive in tension, is

$$
N = \frac{EA}{L}\;\vec e\cdot(\vec u_j - \vec u_i) .
$$

To hold the bar in this state, its ends need the external forces $\vec f_j = N\vec e$ and $\vec f_i = -N\vec e$. The product $\vec e\,(\vec e\cdot\vec u)$ is a matrix acting on $\vec u$, so define

$$
k = \frac{EA}{L}\begin{pmatrix} c^2 & cs \\ cs & s^2 \end{pmatrix} ,
\qquad
\begin{pmatrix} \vec f_i \\ \vec f_j \end{pmatrix} =
\begin{pmatrix} k & -k \\ -k & k \end{pmatrix}
\begin{pmatrix} \vec u_i \\ \vec u_j \end{pmatrix} .
$$

This $4\times4$ matrix is the **member stiffness matrix**, in $\mathrm{N/m}$. An entry $K_{ab}$ is the force needed at component $a$ when component $b$ moves by one unit and all the others are held. The matrix represents a [linear operator](../../algebra/linear-algebra/linear-operators.md) from displacements to forces.

## Assembly

Number all displacement components of all joints in one vector $U$. A plane truss with $n$ joints has $2n$ of them. Two physical conditions produce the global system.

- **Compatibility:** bars meeting at a joint share its displacement. This is automatic, since they use the same entries of $U$.
- **Equilibrium:** the external load at a joint equals the sum of the end forces of the bars meeting there.

The second condition says that the member matrices are *added* into the positions of their joints. A bar from $i$ to $j$ adds $+k$ to the blocks $(i,i)$ and $(j,j)$ and $-k$ to the blocks $(i,j)$ and $(j,i)$. After all bars,

$$
K\,U = F ,
$$

with $F$ the vector of loads and reactions, in newtons.

**Supports.** This $K$ is singular, because the whole structure can move as a rigid body without deforming. Split the components into free ones ($f$) and supported ones ($r$), whose displacements $U_r$ are known, usually zero:

$$
K_{ff}\,U_f = F_f - K_{fr}\,U_r , \qquad
F_r = K_{rf}\,U_f + K_{rr}\,U_r .
$$

The first equation is solved for the displacements. The second gives the total force at the supported components, from which any load applied directly there is subtracted to obtain the reactions. A settlement is simply a nonzero $U_r$. The bar forces follow from the formula for $N$.

## Worked example: three bars at a joint

A joint D at the origin is held by three steel bars that end at fixed pins: A at $(-3, 4)$, B at $(0, 4)$ and C at $(3, 0)$, in metres. Every bar has $EA = 210\unit{MN}$. A load of $100\unit{kN}$ pulls D downward. Equilibrium gives two equations for three bar forces, so the structure is [statically indeterminate](statically-indeterminate-structures.md). For this method that makes no difference: just two displacements are unknown, $u_x$ and $u_y$ of joint D.

| Bar | $L$ (m) | $(c, s)$ from D | $EA/L$ (MN/m) | $k_{xx}$ | $k_{xy}$ | $k_{yy}$ |
|---|---|---|---|---|---|---|
| DA | 5 | $(-0.6, 0.8)$ | 42.0 | 15.12 | $-20.16$ | 26.88 |
| DB | 4 | $(0, 1)$ | 52.5 | 0 | 0 | 52.50 |
| DC | 3 | $(1, 0)$ | 70.0 | 70.00 | 0 | 0 |
| sum | | | | 85.12 | $-20.16$ | 79.38 |

The other ends are fixed, so the sums are the matrix $K_{ff}$. With displacements in $\mathrm{mm}$ and forces in $\mathrm{kN}$ (since $1\unit{MN/m} = 1\unit{kN/mm}$),

$$
\begin{pmatrix} 85.12 & -20.16 \\ -20.16 & 79.38 \end{pmatrix}
\begin{pmatrix} u_x \\ u_y \end{pmatrix} =
\begin{pmatrix} 0 \\ -100 \end{pmatrix} .
$$

The determinant is $85.12\times79.38 - 20.16^2 = 6350.4$. Hence

$$
u_x = \frac{-20.16\times100}{6350.4} = -0.317\unit{mm}, \qquad
u_y = \frac{-85.12\times100}{6350.4} = -1.340\unit{mm} .
$$

The joint goes down and to the left. For the bar forces the far end is fixed, so $N = -(EA/L)\,(c\,u_x + s\,u_y)$:

- $N_{DA} = -42.0\,(0.190 - 1.072) = +37.0\unit{kN}$;
- $N_{DB} = -52.5\,(-1.340) = +70.4\unit{kN}$;
- $N_{DC} = -70.0\,(-0.317) = +22.2\unit{kN}$.

**Check of equilibrium.** Vertical: $0.8\times37.0 + 70.4 = 100\unit{kN}$. Horizontal: $-0.6\times37.0 + 22.2 = 0$.

**Limiting case.** Remove bar C, so that $K_{xx}$ falls to $15.12$. The first equation gives $u_x = \tfrac43u_y$, the second $u_y = -1.905\unit{mm}$. Then $N_{DA} = 0$ and $N_{DB} = 100\unit{kN}$, as equilibrium alone requires for a vertical load when one of the two bars is vertical. Adding the horizontal bar C cuts the drift of the joint to the left from $2.54$ to $0.317\unit{mm}$, and so brings bar A into play.

![Left: the three-bar joint and its displaced position (dashed, displacements magnified 400 times), with bar forces in kN. Right: the pattern of the matrix $K$ for the four-panel truss with joints A to H. Each cell is a 2 by 2 block. Dark cells are the joints themselves, lighter ones join two joints linked by a bar, and white cells are zero.](../../../figures/structural-engineering/structural-analysis/stiffness-joint-and-assembly.svg)

## Beams and frames

A joint of a plane frame can also rotate. For a beam element without axial force, take at each end the upward displacement $v$ and the anticlockwise rotation $\theta$. The [beam equation](../strength-of-materials/beam-deflections.md) with no load between the ends has cubic solutions. Imposing one unit displacement at a time gives

$$
\begin{pmatrix} V_1 \\ M_1 \\ V_2 \\ M_2 \end{pmatrix} = \frac{EI}{L^3}
\begin{pmatrix} 12 & 6L & -12 & 6L \\ 6L & 4L^2 & -6L & 2L^2 \\ -12 & -6L & 12 & -6L \\ 6L & 2L^2 & -6L & 4L^2 \end{pmatrix}
\begin{pmatrix} v_1 \\ \theta_1 \\ v_2 \\ \theta_2 \end{pmatrix} ,
$$

where $V$ and $M$ are the end forces (upward) and end moments (anticlockwise) acting on the element. A load along the beam is replaced by equivalent end actions: a downward uniform load $w$ gives $-wL/2$ at each end and moments $-wL^2/12$ and $+wL^2/12$.

As a test, take the two-span beam solved by the force method. By symmetry $\theta_B = 0$, and the one unknown in the left span is $\theta_A$. No external moment acts at A, so $(4EI/L)\,\theta_A = -wL^2/12$. The end moment at B is the stiffness term minus the equivalent load, $(2EI/L)\,\theta_A - wL^2/12 = -wL^2/24 - wL^2/12 = -wL^2/8$. It is clockwise on the right end of the span, which is hogging, as found there.

## Properties, mistakes and limits

$K$ is symmetric, since each member matrix is. When the supports prevent every rigid motion and mechanism, $K_{ff}$ is also positive definite: $\tfrac12U^TKU$ is the [strain energy](../strength-of-materials/energy-methods-for-structures.md), which is positive for any deformation. It is **sparse**. For the four-panel truss with eight joints, $34$ of the $64$ blocks are nonzero. The nonzero blocks per joint depend on how many bars meet there, and not on the size of the structure, so the matrix of a large truss is almost empty. Software exploits this with sparse forms of the [factorisations of numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md).

- **Too few supports, or a mechanism.** $K_{ff}$ is singular and the solver fails, or returns enormous displacements after rounding. Read this as a message about the structure.
- **Mixed units.** With $EA$ in $\mathrm{N}$ and lengths in $\mathrm{mm}$, stiffness is in $\mathrm{N/mm}$. The program cannot notice an inconsistency.
- **Wrong end or direction.** Reversing the bar changes the sign of both $c$ and $s$ and leaves $k$ unchanged, but the formula for $N$ needs $\vec e$ and the order of the ends to match.
- **Believing the output because it is precise.** Check that the reactions balance the loads and that the deflected shape makes sense.
- **Small, linear behaviour is assumed.** Yielding, cables that go slack and [buckling](../strength-of-materials/column-buckling.md) need a stiffness that changes with the state.

For straight prismatic members loaded as above, the element matrices are exact within beam theory. Plates and solids have no such exact matrix. [Finite element methods](../../numerical-analysis/differential-equations/finite-element-methods.md) approximate the displacement inside each piece, and then assemble and solve in the same way.
