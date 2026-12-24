---
id: computer-graphics/rendering/geometric-transformations-in-graphics
title: Geometric transformations in graphics
summary: Moving, rotating, scaling and projecting points with matrices in homogeneous coordinates, and why the order of the matrices matters.
prerequisites: [geometry/vector-algebra/vector-components]
tags: [computer-graphics, transformations, matrices]
aliases: [trasformazioni geometriche, coordinate omogenee, trasformazioni affini]
references:
  - title: "Transformation matrix"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Transformation_matrix
    license: CC-BY-SA-4.0
    note: Checked homogeneous coordinates, translation as a matrix, affine matrices leaving the last coordinate at 1, and the perspective divide.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A model of a chair is stored once, as a list of points measured from some convenient origin of its own. To show ten chairs in a room, a program moves, turns and resizes those points ten times, then expresses them relative to a camera, and finally flattens them onto a screen. Each of these steps takes a point and returns a point. Graphics systems write all of them as multiplication by a matrix, for one practical reason: a chain of matrices can be multiplied together beforehand, so a point that needs six operations costs the same as a point that needs one.

## Rotation and scaling as matrices

A point in the plane is given by its [components](../../geometry/vector-algebra/vector-components.md) $x$ and $y$, written as a column. A $2 \times 2$ matrix acts on it by the rule

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}.
$$

Putting $(1, 0)$ into the rule gives $(a, c)$, and $(0, 1)$ gives $(b, d)$. The columns of the matrix are therefore the images of the two unit vectors, which is the quickest way to write a matrix down or to read one.

**Scaling** by $s_x$ and $s_y$ sends $(1, 0)$ to $(s_x, 0)$ and $(0, 1)$ to $(0, s_y)$. **Rotation** by an angle $\theta$ about the origin, anticlockwise when $x$ points right and $y$ points up, sends $(1, 0)$ to $(\cos\theta, \sin\theta)$ and $(0, 1)$, which is a quarter turn ahead, to $(-\sin\theta, \cos\theta)$. Hence

$$
S = \begin{pmatrix} s_x & 0 \\ 0 & s_y \end{pmatrix}, \qquad
R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}.
$$

On a screen where $y$ grows downwards the same rotation matrix turns the picture clockwise.

## Why a third coordinate is added

Moving a point by $(t_x, t_y)$ is the simplest operation of all, yet no $2 \times 2$ matrix does it, because the rule above always sends $(0, 0)$ to $(0, 0)$. The solution is to write the point with an extra coordinate equal to 1, its **homogeneous coordinates** $(x, y, 1)$, and to use $3 \times 3$ matrices:

$$
T(t_x, t_y) = \begin{pmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{pmatrix}, \qquad
T \begin{pmatrix} x \\ y \\ 1 \end{pmatrix} = \begin{pmatrix} x + t_x \\ y + t_y \\ 1 \end{pmatrix}.
$$

The 1 picks up the last column. Rotation and scaling are placed in the upper left block, with 0 elsewhere and 1 in the lower right corner. A matrix whose last row is $(0, 0, 1)$ represents an **affine transformation**. It sends straight lines to straight lines (or to single points, if the block flattens the plane), and parallel lines to parallel lines.

The extra coordinate also distinguishes points from directions. A direction, such as the difference of two points, has last coordinate $1 - 1 = 0$. Multiplying $(x, y, 0)$ by $T$ leaves it unchanged, which is right: moving an arrow does not change where it points.

In space the pattern repeats with $(x, y, z, 1)$ and $4 \times 4$ matrices.

## Combining transformations

Apply $A$ to a point $p$, then $B$ to the result: $B(Ap) = (BA)p$. The matrix $BA$ is the product, each of whose entries is a row of $B$ multiplied term by term with a column of $A$ and added up. With column vectors the operation applied first stands on the right.

The order matters in general. Rotate $(1, 0)$ by $90°$ and then move by $(2, 0)$: the point goes to $(0, 1)$ and then to $(2, 1)$. In the other order it goes to $(3, 0)$ and then to $(0, 3)$.

## Worked example: turning about a chosen point

The rotation matrix turns about the origin. To turn a triangle by $90°$ about its own corner $(2, 1)$, move that corner to the origin, rotate, and move back:

$$
M = T(2, 1)\, R(90°)\, T(-2, -1).
$$

Follow a general point. The first move gives $(x - 2, y - 1)$. A rotation by $90°$ sends $(u, v)$ to $(-v, u)$, giving $(1 - y, x - 2)$. The last move gives $(3 - y, x - 1)$. As a matrix,

$$
M = \begin{pmatrix} 0 & -1 & 3 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{pmatrix}.
$$

The corners $(2, 1)$, $(4, 1)$ and $(4, 2)$ go to $(2, 1)$, $(2, 3)$ and $(1, 3)$. The first stays fixed, as the centre of rotation must. The side from $(2, 1)$ to $(4, 1)$ has length 2 before and after.

![Four stages of turning a triangle by 90 degrees about its corner P at (2, 1): the original, the triangle moved so that P is at the origin, the rotated triangle, and the triangle moved back. P ends where it started.](../../../figures/computer-graphics/rendering/rotation-about-a-point.svg)

```python
def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]

def translate(tx, ty):
    return [[1, 0, tx], [0, 1, ty], [0, 0, 1]]

quarter_turn = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
m = matmul(translate(2, 1), matmul(quarter_turn, translate(-2, -1)))
corners = [[2, 4, 4], [1, 1, 2], [1, 1, 1]]      # one point per column
print(m)
print(matmul(m, corners))
```

```output
[[0, -1, 3], [1, 0, -1], [0, 0, 1]]
[[2, 2, 1], [1, 3, 3], [1, 1, 1]]
```

## From the model to the camera

A renderer usually keeps two matrices for this part of the work. The **model matrix** places an object in the world. The **view matrix** expresses world points in the coordinates of the camera, and it is the inverse of the matrix that would place the camera in the world: if the camera moves 3 units to the right, everything appears to move 3 units to the left.

Inverses can be written down for the simple cases. The inverse of $T(t_x, t_y)$ is $T(-t_x, -t_y)$, that of $R(\theta)$ is $R(-\theta)$, and scaling by $s$ is undone by scaling by $1/s$ if $s \ne 0$. For a product the order reverses, $(BA)^{-1} = A^{-1}B^{-1}$, since the last thing done must be undone first.

## Perspective projection

Put the camera at the origin, looking along $+z$, with a screen at distance $d$. The ray from the camera to the point $(x, y, z)$ with $z > 0$ meets the screen where its third coordinate is $d$, that is at the fraction $d/z$ of the way. By similar triangles

$$
x' = \frac{d\,x}{z}, \qquad y' = \frac{d\,y}{z}.
$$

Dividing by $z$ makes distant things small. No matrix product can divide by a coordinate, so homogeneous coordinates are given a wider meaning: $(X, Y, Z, w)$ with $w \ne 0$ stands for the point $(X/w, Y/w, Z/w)$. A matrix may then put $z$ into $w$ and leave the division for the end:

$$
\begin{pmatrix} d & 0 & 0 & 0 \\ 0 & d & 0 & 0 \\ 0 & 0 & \alpha & \beta \\ 0 & 0 & 1 & 0 \end{pmatrix}
\begin{pmatrix} x \\ y \\ z \\ 1 \end{pmatrix} =
\begin{pmatrix} d x \\ d y \\ \alpha z + \beta \\ z \end{pmatrix}
\;\longrightarrow\;
\left( \frac{dx}{z}, \frac{dy}{z}, \alpha + \frac{\beta}{z} \right).
$$

The step after the arrow is the **perspective divide**. With $d = 2$, the point $(1, 2, 4)$ becomes $(2, 4, \cdot\,, 4)$ and lands at $(0.5, 1)$. At twice the distance, $(1, 2, 8)$ lands at $(0.25, 0.5)$, half as far from the centre.

The third component is kept to decide which of two points is nearer. Requiring depth 0 at a near distance $n$ and 1 at a far distance $f$ gives $\alpha + \beta/n = 0$ and $\alpha + \beta/f = 1$, so $\alpha = f/(f - n)$ and $\beta = -fn/(f - n)$. For $n = 1$ and $f = 100$, a point at $z = 2$ gets depth $\frac{100}{99}\left(1 - \frac12\right) \approx 0.505$. Half of the depth range is spent on the first unit beyond the near plane. A very small $n$ therefore leaves distant surfaces with almost equal depths, and rounding makes them flicker through each other.

Other systems look along $-z$ or use a depth range from $-1$ to 1, so signs and entries differ between textbooks and libraries. The derivation is the same.

## Common mistakes

**Multiplying in reading order.** With column vectors, "first scale, then rotate" is $RS$. Texts that write points as rows reverse every product and transpose every matrix, so formulas from the two conventions cannot be mixed.

**Forgetting the fixed point.** Scaling or rotating an object that is not at the origin also moves it.

**Projecting points behind the camera.** For $z < 0$ the formula still returns numbers, mirrored through the centre, and at $z = 0$ it divides by zero. Triangles must be cut at the near plane before the divide.

**Transforming surface normals like points.** Stretch a slope horizontally by 2, and a normal stretched in the same way is no longer perpendicular to it. For an invertible block $A$ the correct matrix is the transpose of $A^{-1}$. If $n \cdot v = 0$ for a tangent $v$, then the product of $(A^{-1})^{\mathsf T} n$ with $Av$ is $n^{\mathsf T} A^{-1} A v = n \cdot v = 0$. The length must be restored afterwards.

**Accumulating rotations.** Multiplying a matrix by a tiny rotation in each frame lets rounding errors build up until it shears the object. Storing the angle and rebuilding the matrix avoids this.

## Connections

After these transformations each triangle has corners on the screen and a depth. Line and triangle rasterisation decides which pixels it covers, visibility methods compare the depths, and shading uses the transformed normals.
