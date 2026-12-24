---
id: geometry/vector-algebra/cross-product
title: "Cross product"
summary: "The vector product, its magnitude as an area, the right-hand rule and its component formula."
prerequisites: [geometry/vector-algebra/vector-components]
tags: [vectors, vector-product]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The vector cross product\": magnitude, right-hand rule, antisymmetry, components."
  - title: "Cross product"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cross_product"
    license: "CC-BY-SA-4.0"
    note: "Magnitude as Gram determinant, no associativity or cancellation, pseudovector, 3 and 7 dimensions."
aliases: [prodotto vettoriale, prodotto esterno]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **cross product**, or vector product, takes two vectors and returns a third vector, perpendicular to both. Where the [dot product](dot-product.md) measures how much two vectors point the same way, the cross product measures how much they point *across* each other, and in which sense one turns into the other. The picture to keep in mind is the parallelogram the two arrows span: the cross product is an arrow standing up from that parallelogram, as long as the parallelogram's area.

Rotation is where this matters. A force turns a wrench most when it pushes across the handle and not at all when it pushes along it; the axis of the turning is perpendicular to both handle and force. The cross product packages exactly this, which is why it is the operation behind [torque](../../mechanics/angular-momentum/torque.md), [angular momentum](../../mechanics/angular-momentum/angular-momentum.md), the [angular velocity vector](../../mechanics/kinematics/angular-velocity-vector.md), the [Coriolis force](../../mechanics/kinematics/coriolis-force.md) and the magnetic force on a moving charge. It builds on [vector components](vector-components.md).

## Definition

For vectors $\vec A$ and $\vec B$ drawn tail to tail with angle $\theta$ between them ($0 \le \theta \le \pi$), $\vec C = \vec A\times\vec B$ is the vector with

- **magnitude** $C = AB\sin\theta$, the area of the parallelogram spanned by $\vec A$ and $\vec B$ (base $A$, height $B\sin\theta$);
- **direction** perpendicular to the plane of $\vec A$ and $\vec B$, given by the **right-hand rule**: point the fingers of the right hand along $\vec A$, curl them towards $\vec B$ through the smaller angle, and the thumb points along $\vec C$.

Since $\sin\theta \ge 0$ on $[0, \pi]$, the magnitude is never negative; the sense is carried by the direction. The product vanishes when the vectors are parallel or antiparallel ($\sin\theta = 0$) and is largest, $AB$, when they are perpendicular. Its units are the product of the units: a position in metres crossed with a force in newtons gives newton metres.

![The cross product $\vec A\times\vec B$ is perpendicular to both factors; its magnitude $AB\sin\theta$ equals the shaded area of the parallelogram they span.](../../../figures/geometry/vector-algebra/cross-product.svg)

A useful reading of the magnitude: $B\sin\theta$ is the part of $\vec B$ perpendicular to $\vec A$. So $|\vec A\times\vec B|$ is $A$ times "the part of $\vec B$ across $\vec A$", just as $\vec A\cdot\vec B$ is $A$ times "the part of $\vec B$ along $\vec A$". The two together recover everything: $(\vec A\cdot\vec B)^2 + |\vec A\times\vec B|^2 = A^2B^2(\cos^2\theta + \sin^2\theta) = A^2B^2$.

## Algebraic properties

$$
\vec A\times\vec B = -\,\vec B\times\vec A, \qquad \vec A\times(\vec B + \vec C) = \vec A\times\vec B + \vec A\times\vec C, \qquad (c\vec A)\times\vec B = c\,(\vec A\times\vec B)
$$

**Anticommutativity** follows from the right-hand rule: curling from $\vec B$ to $\vec A$ instead of from $\vec A$ to $\vec B$ turns the thumb over, while the area stays the same. Taking $\vec B = \vec A$ gives $\vec A\times\vec A = -\vec A\times\vec A$, so $\vec A\times\vec A = \vec 0$. Scaling by $c$ scales the area by $|c|$, and a negative $c$ reverses $\vec A$ and so the sense of the curl.

Distributivity is less obvious, but has a neat geometric proof. Taking $\vec A\times\vec B$ amounts to three steps: drop the part of $\vec B$ along $\vec A$ (keep the projection onto the plane perpendicular to $\vec A$), rotate that projection by $90^\circ$ about $\vec A$, and stretch it by $A$. Each step maps a sum of vectors to the sum of the images, so the whole operation does too.

The cross product is **not associative**: $(\uI\times\uI)\times\uJ = \vec 0$, but $\uI\times(\uI\times\uJ) = \uI\times\uK = -\uJ$. Nor can one cancel: $\vec A\times\vec B = \vec A\times\vec C$ only says that $\vec B - \vec C$ is parallel to $\vec A$.

## Component formula

For a right-handed Cartesian basis the unit vectors satisfy

$$
\uI\times\uJ = \uK, \qquad \uJ\times\uK = \uI, \qquad \uK\times\uI = \uJ, \qquad \uI\times\uI = \uJ\times\uJ = \uK\times\uK = \vec 0
$$

and the reversed products carry a minus sign. "Right-handed" means precisely that $\uI\times\uJ = +\uK$, so this table is a statement about how the axes are drawn. Expanding $\vec A = A_x\uI + A_y\uJ + A_z\uK$ and $\vec B$ by distributivity gives nine terms; the three with a repeated unit vector vanish and the other six pair up:

$$
\vec A\times\vec B = (A_yB_z - A_zB_y)\,\uI + (A_zB_x - A_xB_z)\,\uJ + (A_xB_y - A_yB_x)\,\uK
$$

The pattern is cyclic: the $x$ component uses $y$ and $z$, the $y$ component uses $z$ and $x$, the $z$ component uses $x$ and $y$. It can be remembered as a determinant, expanded along the first row:

$$
\vec A\times\vec B = \begin{vmatrix} \uI & \uJ & \uK \\ A_x & A_y & A_z \\ B_x & B_y & B_z \end{vmatrix}
$$

In index notation, $(\vec A\times\vec B)_i = \varepsilon_{ijk}A_jB_k$, summed over $j$ and $k$, with the [Levi-Civita symbol](../vector-and-tensor-calculus/levi-civita-symbol.md).

## Checking the components against the geometry

The component formula can be checked against both parts of the definition. Perpendicularity: $\vec A\cdot(\vec A\times\vec B) = A_x(A_yB_z - A_zB_y) + A_y(A_zB_x - A_xB_z) + A_z(A_xB_y - A_yB_x)$, and every term cancels against another, so the result is $0$; the same holds for $\vec B$. Magnitude: multiplying out the squares gives **Lagrange's identity**,

$$
|\vec A\times\vec B|^2 = A^2B^2 - (\vec A\cdot\vec B)^2 = A^2B^2(1 - \cos^2\theta) = A^2B^2\sin^2\theta
$$

so the length is $AB\sin\theta$, as required. Together with $\uI\times\uJ = \uK$, which fixes the sense, the components reproduce the geometric definition exactly.

## Worked examples

**Example 1: vectors in a plane.** $\vec A = (1, 2, 0)$, $\vec B = (3, 1, 0)$: $\vec A\times\vec B = (2\cdot0 - 0\cdot1,\ 0\cdot3 - 1\cdot0,\ 1\cdot1 - 2\cdot3) = (0, 0, -5)$. Both vectors lie in the $xy$ plane, the product points along $-z$, and the parallelogram has area $5$. Check with Lagrange's identity: $A^2B^2 - (\vec A\cdot\vec B)^2 = 5\cdot10 - 5^2 = 25 = 5^2$. The minus sign says that turning from $\vec A$ to $\vec B$ is clockwise seen from $+z$, which matches a sketch: $\vec A$ is at about $63^\circ$ from the $x$ axis and $\vec B$ at about $18^\circ$.

**Example 2: area and normal of a triangle.** Take the points $P = (1, 0, 0)$, $Q = (0, 2, 0)$, $R = (0, 0, 3)$, in metres. The edges from $P$ are $\vec{PQ} = (-1, 2, 0)$ and $\vec{PR} = (-1, 0, 3)$, and

$$
\vec{PQ}\times\vec{PR} = (2\cdot3 - 0\cdot0,\ 0\cdot(-1) - (-1)\cdot3,\ (-1)\cdot0 - 2\cdot(-1)) = (6, 3, 2)
$$

Its length is $\sqrt{36 + 9 + 4} = 7$, so the parallelogram has area $7\unit{m^2}$ and the triangle half of it, $3.5\unit{m^2}$. The unit normal to the triangle's plane is $(6, 3, 2)/7$. Check: $(6, 3, 2)\cdot(-1, 2, 0) = 0$ and $(6, 3, 2)\cdot(-1, 0, 3) = 0$.

**Example 3: torque on a wrench.** A force $\vec F = (10, 40, 0)\unit{N}$ acts at $\vec r = (0.25, 0, 0)\unit{m}$ from a bolt. The torque is $\vec\tau = \vec r\times\vec F = (0, 0, 0.25\cdot40 - 0\cdot10) = (0, 0, 10)\unit{N\,m}$, along $+z$: the bolt turns counterclockwise seen from above. The $10\unit{N}$ part of the force, along the handle, contributes nothing.

## Axial vectors

Under an inversion of the axes ($x \to -x$, $y \to -y$, $z \to -z$) the components of ordinary vectors such as $\vec A$ and $\vec B$ change sign, but those of $\vec A\times\vec B$ do not, since each is a product of two components that both change sign. The cross product of two ordinary (polar) vectors is therefore an **axial vector**, or pseudovector. Equivalently, its direction depends on choosing the right hand: in a left-handed basis the same formula would give the opposite arrow. Angular velocity, angular momentum, torque and the magnetic field are axial vectors. A physical law must not mix the two kinds carelessly: an axial vector on one side of an equation needs an axial vector, for example another cross product, on the other.

## Common mistakes

- **Reversing the order.** $\vec B\times\vec A$ is $-\vec A\times\vec B$. In $\vec\tau = \vec r\times\vec F$ the position comes first.
- **Using the left hand**, or a left-handed set of axes, which flips every result.
- **Getting the middle component's sign wrong.** In the determinant the $\uJ$ term has a minus sign: it is $A_zB_x - A_xB_z$, not $A_xB_z - A_zB_x$.
- **Writing $\uI\times\uI = 1$.** It is the zero vector; the "1" belongs to the dot product $\uI\cdot\uI$.
- **Dropping brackets.** $\vec A\times\vec B\times\vec C$ is ambiguous because the product is not associative; the [vector triple product](triple-products.md) gives both groupings.
- **Using it outside three dimensions.** As a vector perpendicular to both factors, the cross product is special to three dimensions (a seven-dimensional analogue exists but lacks some of its properties). For vectors in a plane one uses the single number $A_xB_y - A_yB_x$, the $z$ component of the product, which is the signed area.

## Where it is used

In mechanics the cross product defines torque $\vec r\times\vec F$, angular momentum $\vec r\times\vec p$ and the velocity $\vec\omega\times\vec r$ of a point on a rotating body, and so runs through [rigid-body kinematics](../../mechanics/rigid-body/rigid-body-kinematics.md) and the [Coriolis](../../mechanics/kinematics/coriolis-force.md) and [centrifugal](../../mechanics/kinematics/centrifugal-force.md) forces. In geometry it gives normals to planes and areas of surfaces. Combined with the dot product it gives the [scalar triple product](triple-products.md), a volume. In vector calculus the [curl](../vector-and-tensor-calculus/curl.md) is a cross product with the gradient operator, and in electromagnetism the magnetic force on a charge $q$ moving with velocity $\vec v$ is $q\,\vec v\times\vec B$.
