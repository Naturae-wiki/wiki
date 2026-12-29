---
id: robotics/robot-mechanics/rigid-transformations
title: "Rotation matrices and homogeneous transformations"
summary: "Describing position and orientation with one 4 by 4 matrix and chaining frames by multiplication."
prerequisites: [robotics/robot-mechanics/robot-arms-and-degrees-of-freedom, algebra/linear-algebra/hermitian-unitary-orthogonal-matrices]
tags: [robotics, rotation-matrix, homogeneous-coordinates, reference-frames]
aliases: [matrici di rotazione, trasformazioni omogenee, matrice di trasformazione omogenea]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Rigid transformation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rigid_transformation"
    license: "CC-BY-SA-4.0"
    note: "Checked: T(v) = Rv + t with R orthogonal, det R = +1 for proper motions and -1 with a reflection, distances preserved, groups SO(n) and SE(n)."
---

A camera on a robot's wrist sees a screw 10 cm away. Where is the screw for the robot, whose base is bolted to the floor? The camera knows the screw in its own axes, the wrist knows where the camera is mounted, and the joints tell where the wrist is. The idea is to attach a set of axes, a **frame**, to every object of interest and to describe each frame by its position and orientation relative to another. One matrix holds both, and passing from frame to frame becomes a multiplication of matrices.

## Rotation matrices

Let $A$ and $B$ be two right-handed frames with perpendicular unit axes. Suppose first that they share their origin. Let $\vers x_B, \vers y_B, \vers z_B$ be the axes of $B$, each written as a column of its three components along the axes of $A$. The **rotation matrix** of $B$ relative to $A$ puts these columns side by side:

$$
R_{AB} = \begin{pmatrix} \vers x_B & \vers y_B & \vers z_B \end{pmatrix}.
$$

Its nine entries are the cosines of the angles between the axes of the two frames, so they have no units. A point $P$ with coordinates $p_B = (x, y, z)^T$ in $B$ sits at $x\,\vers x_B + y\,\vers y_B + z\,\vers z_B$. That sum of columns is a matrix product, so

$$
p_A = R_{AB}\,p_B .
$$

The columns have unit length and are perpendicular to one another. The entry $(i,j)$ of $R^TR$ is the scalar product of columns $i$ and $j$, hence

$$
R^T R = I, \qquad R^{-1} = R^T ,
$$

and $R$ is an [orthogonal matrix](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md). Taking determinants, $(\det R)^2 = 1$. The sign follows from the choice of right-handed frames: $\det R$ is the [triple product](../../geometry/vector-algebra/triple-products.md) $\vers x_B\cdot(\vers y_B\times\vers z_B) = \vers x_B\cdot\vers x_B = +1$. The value $-1$ would include a reflection, which no motion of a rigid body can produce. The matrices with $R^TR = I$ and $\det R = +1$ form the group $SO(3)$.

$R^TR$ is symmetric, so $R^TR = I$ contains $6$ independent equations. They leave $9 - 6 = 3$ free parameters, the three rotational [degrees of freedom](robot-arms-and-degrees-of-freedom.md) of a body.

For a rotation by $\theta$ about the common $z$ axis, counterclockwise when seen from the tip of $z$, the axis $\vers x_B$ is at angle $\theta$ and $\vers y_B$ at $\theta + 90^\circ$:

$$
R_z(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix}.
$$

## Homogeneous transformations

Now let the origin of $B$ be at $d_{AB}$, a column of three lengths in metres measured in $A$. Going to the origin of $B$ first and then along its axes,

$$
p_A = R_{AB}\,p_B + d_{AB} .
$$

This is a product *plus* a sum, and a chain of several frames soon becomes unwieldy. The remedy is to append a fourth entry equal to $1$ to every point. The same equation then reads

$$
\begin{pmatrix} p_A \\ 1 \end{pmatrix} = \underbrace{\begin{pmatrix} R_{AB} & d_{AB} \\ 0\;\;0\;\;0 & 1 \end{pmatrix}}_{T_{AB}} \begin{pmatrix} p_B \\ 1 \end{pmatrix}.
$$

The upper rows give $R_{AB}\,p_B + d_{AB}\cdot 1$, and the last row gives $1 = 1$. The $4\times4$ matrix $T_{AB}$ is the **homogeneous transformation** of $B$ relative to $A$, also called its **pose**. These matrices form the group $SE(3)$, with six free parameters: three in $R$ and three in $d$.

A free vector, such as a velocity or a direction, has no position. Give it a fourth entry $0$: the translation then drops out and only $R$ acts, as it should.

## Chaining and inverting

Suppose the pose of $C$ is known in $B$. Substitute $p_B = R_{BC}\,p_C + d_{BC}$ into the equation for $p_A$:

$$
p_A = R_{AB}R_{BC}\,p_C + \left(R_{AB}\,d_{BC} + d_{AB}\right).
$$

Multiplying the two block matrices gives exactly these blocks, so

$$
T_{AC} = T_{AB}\,T_{BC} .
$$

The inner letters match and cancel, which is a quick test that a chain is written correctly. The rule extends to any number of frames.

For the inverse, solve $p_A = Rp_B + d$ for $p_B$. Since $R^{-1} = R^T$, $p_B = R^Tp_A - R^Td$, and therefore

$$
T_{AB}^{-1} = T_{BA} = \begin{pmatrix} R^T & -R^T d \\ 0\;\;0\;\;0 & 1 \end{pmatrix}.
$$

The new translation is not $-d$: it is the origin of $A$ seen along the axes of $B$.

## Worked example

Frame $A$ is the robot base, $B$ the wrist and $C$ a camera. The wrist is turned by $30^\circ$ about $z$ and its origin is at $d_{AB} = (0.50, 0.20, 0)^T\unit{m}$. The camera is turned by $90^\circ$ about $z$ relative to the wrist, with $d_{BC} = (0.30, 0, 0.10)^T\unit{m}$. The screw $P$ is on the camera's $x$ axis, at $p_C = (0.10, 0, 0)^T\unit{m}$.

**Step by step.** $R_z(90^\circ)$ turns $(0.10, 0, 0)^T$ into $(0, 0.10, 0)^T$, so $p_B = (0.30, 0.10, 0.10)^T\unit{m}$. Then

$$
\begin{aligned}
x_A &= 0.30\cos30^\circ - 0.10\sin30^\circ + 0.50 = 0.710\unit{m}, \\
y_A &= 0.30\sin30^\circ + 0.10\cos30^\circ + 0.20 = 0.437\unit{m}, \\
z_A &= 0.10\unit{m}.
\end{aligned}
$$

**With one matrix.** The rotations add to $120^\circ$, because both are about $z$, and the product is

$$
T_{AC} = T_{AB}T_{BC} = \begin{pmatrix} -0.500 & -0.866 & 0 & 0.760 \\ 0.866 & -0.500 & 0 & 0.350 \\ 0 & 0 & 1 & 0.100 \\ 0 & 0 & 0 & 1 \end{pmatrix}.
$$

Applied to $(0.10, 0, 0, 1)^T$ it gives $x_A = -0.050 + 0.760 = 0.710$ and $y_A = 0.087 + 0.350 = 0.437$, in metres, as before.

**Wrong order.** The product $T_{BC}T_{AB}$ would put the screw at $(0.050, 0.587, 0.100)\unit{m}$. The orientation is the same here, since rotations about one axis commute, but the position is not.

![Two chains seen from above, with the numbers of the example. Left: base A, wrist B and camera C, with the screw P on the x axis of C. Right: the same two matrices multiplied in the opposite order. The last frame has the same orientation but a different position, and P lands elsewhere.](../../../figures/robotics/robot-mechanics/chained-frames.svg)

**Inverse.** The base seen from the wrist is at $-R^Td = (-0.533, 0.077, 0)^T\unit{m}$. Its distance is $\sqrt{0.533^2 + 0.077^2} = 0.539\unit{m}$, equal to $\sqrt{0.50^2 + 0.20^2}$: the frames disagree on the coordinates, not on the distance.

## Checks, mistakes and connections

- **Distances.** For two points, $p_A - q_A = R(p_B - q_B)$, and $|Rv|^2 = v^TR^TRv = |v|^2$. The transformation is rigid.
- **Dimensions and limits.** $R$ is dimensionless and $d$ is a length, so every term in $Rp + d$ is a length. For $\theta = 0$ and $d = 0$, $T$ is the identity. For $R = I$, chaining two translations adds them, in either order.
- **Swapping the order.** Matrix products do not commute in general. Multiplying $T$ on the right by a new motion performs it along the axes of the *moved* frame; multiplying on the left performs it along the *fixed* axes.
- **Confusing $R_{AB}$ with $R_{BA}$.** One is the transpose of the other. Test the first column: it must be the $x$ axis of the second frame seen in the first.
- **Transposing $T$ to invert it.** $T$ is not orthogonal when $d \ne 0$. Only its block $R$ is transposed.
- **Small angles, large levers.** An error of $1^\circ$ in the orientation of a frame displaces a point $0.50\unit{m}$ away by up to $8.7\unit{mm}$.
- **Rounding.** After very many products a computed $R$ is no longer exactly orthogonal, and programs restore it from time to time.

The method describes poses, not the forces that produce them, and assumes that each frame is attached to a rigid object. Nine entries for three freedoms are redundant. [Euler angles](../../mechanics/rigid-body/euler-angles.md) use three numbers but have singular orientations, and [unit quaternions](quaternions-for-rotations.md) use four without that defect. With one transformation per joint, the product along the arm is its [forward kinematics](forward-kinematics.md). The same matrices place a robot on a map ([wheeled mobile robots](wheeled-mobile-robots.md)) and give the extrinsic parameters of a [camera](../perception-and-navigation/pinhole-camera-model.md).
