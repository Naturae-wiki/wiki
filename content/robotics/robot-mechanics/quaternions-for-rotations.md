---
id: robotics/robot-mechanics/quaternions-for-rotations
title: "Unit quaternions for rotations"
summary: "Rotations without the singularities of Euler angles: composition, conversion and smooth interpolation."
prerequisites: [robotics/robot-mechanics/rigid-transformations, mechanics/rigid-body/euler-angles]
tags: [robotics, quaternions, rotations, slerp, attitude]
aliases: ["quaternioni unitari", "quaternioni e rotazioni", "interpolazione sferica lineare"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Quaternions and Attitude Representation"
    author: "Hardik Parwana, Mangal Kothari"
    url: https://arxiv.org/abs/1708.08680
    license: CC-BY-4.0
    note: "Checked: Euler angles suffer from singularities (gimbal lock), quaternions do not, and the unit quaternions doubly cover the rotation group SO(3)."
---

Every rotation of a rigid body about a fixed point can be described by an axis and an angle. A quaternion stores this information in four numbers, chosen so that combining two rotations takes a few multiplications and additions, with no trigonometry. [Rotation matrices](rigid-transformations.md) use nine numbers with six conditions among them. [Euler angles](../../mechanics/rigid-body/euler-angles.md) use three, but at certain orientations two of their axes line up and the angles must change infinitely fast to follow an ordinary motion. Four numbers with one condition avoid this defect. The picture to keep in mind is a sphere of radius one in four dimensions: each point is an orientation, and a smooth motion of the body is a smooth curve on the sphere.

## Quaternions and their product

A **quaternion** is a scalar $w$ together with a vector $\vec v = (x, y, z)$:

$$
q = (w, \vec v) = w + x\,i + y\,j + z\,k .
$$

Here $i, j, k$ are three units that satisfy

$$
i^2 = j^2 = k^2 = -1, \qquad ij = k = -ji, \quad jk = i = -kj, \quad ki = j = -ik .
$$

Expand the product of $(w_1, \vec v_1)$ and $(w_2, \vec v_2)$ term by term. The squares give $-\vec v_1\cdot\vec v_2$, and the mixed products give the [cross product](../../geometry/vector-algebra/cross-product.md), so

$$
q_1q_2 = \left(w_1w_2 - \vec v_1\cdot\vec v_2,\;\; w_1\vec v_2 + w_2\vec v_1 + \vec v_1\times\vec v_2\right).
$$

The cross product changes sign when the factors are exchanged, so in general $q_1q_2 \neq q_2q_1$. The product is associative. The **conjugate** is $q^* = (w, -\vec v)$, and the formula gives $qq^* = (w^2 + |\vec v|^2,\ \vec 0)$. A **unit quaternion** has

$$
w^2 + x^2 + y^2 + z^2 = 1 ,
$$

and then $q^{-1} = q^*$. All four components are pure numbers, without units.

## From axis and angle to a rotation

The unit quaternion for a rotation by $\alpha$ (in $\mathrm{rad}$) about the unit vector $\vers n$, counterclockwise when seen from the tip of $\vers n$, is

$$
q = \left(\cos\frac\alpha2,\;\; \vers n\,\sin\frac\alpha2\right).
$$

It acts on a vector $\vec p$ by writing it as the quaternion $(0, \vec p)$ and forming

$$
(0, \vec p\,') = q\,(0, \vec p)\,q^* .
$$

**Proof.** Set $c = \cos(\alpha/2)$ and $s = \sin(\alpha/2)$. The first product is

$$
q\,(0,\vec p) = \left(-s\,\vers n\cdot\vec p,\;\; c\,\vec p + s\,\vers n\times\vec p\right).
$$

Multiply on the right by $q^* = (c, -s\,\vers n)$. The scalar part is $-cs\,\vers n\cdot\vec p + cs\,\vec p\cdot\vers n + s^2(\vers n\times\vec p)\cdot\vers n = 0$, so the result is again a vector. The vector part is

$$
\vec p\,' = s^2(\vers n\cdot\vec p)\,\vers n + c^2\,\vec p + cs\,\vers n\times\vec p - cs\,\vec p\times\vers n - s^2(\vers n\times\vec p)\times\vers n .
$$

Now $-\vec p\times\vers n = \vers n\times\vec p$, and $(\vers n\times\vec p)\times\vers n = \vec p - (\vers n\cdot\vec p)\,\vers n$. Substituting,

$$
\vec p\,' = (c^2 - s^2)\,\vec p + 2cs\,\vers n\times\vec p + 2s^2(\vers n\cdot\vec p)\,\vers n .
$$

With $c^2 - s^2 = \cos\alpha$, $2cs = \sin\alpha$ and $2s^2 = 1 - \cos\alpha$ this becomes

$$
\vec p\,' = \cos\alpha\;\vec p + \sin\alpha\;\vers n\times\vec p + (1-\cos\alpha)(\vers n\cdot\vec p)\,\vers n .
$$

The part of $\vec p$ along $\vers n$ gets the factor $\cos\alpha + 1 - \cos\alpha = 1$ and is unchanged. The perpendicular part $\vec p_\perp$ becomes $\cos\alpha\,\vec p_\perp + \sin\alpha\,\vers n\times\vec p_\perp$, which is a turn by $\alpha$ in its plane. The half angles appear because $q$ is used twice, once on each side.

**Two signs, one rotation.** Replacing $q$ by $-q$ changes both factors and leaves $\vec p\,'$ unchanged. So $q$ and $-q$ describe the same orientation: the unit quaternions cover the rotations twice.

## Composition and conversion

Rotate first with $q_1$ and then with $q_2$, both about fixed axes. The result is $q_2\left(q_1\,p\,q_1^*\right)q_2^*$. Since $(q_2q_1)^* = q_1^*q_2^*$, the total rotation is

$$
q = q_2\,q_1 ,
$$

in the same order as matrices, with the first rotation on the right. If the second axis is instead attached to the moved body, the order is reversed: $q = q_1q_2$.

To obtain the matrix, apply $q$ to the three unit axes and write the results as columns:

$$
R = \begin{pmatrix}
1 - 2(y^2+z^2) & 2(xy - wz) & 2(xz + wy) \\
2(xy + wz) & 1 - 2(x^2+z^2) & 2(yz - wx) \\
2(xz - wy) & 2(yz + wx) & 1 - 2(x^2+y^2)
\end{pmatrix}.
$$

In the other direction, the diagonal sums to $3 - 4(x^2+y^2+z^2) = 4w^2 - 1$. When $w \neq 0$, one can therefore take

$$
w = \tfrac12\sqrt{1 + R_{11} + R_{22} + R_{33}}, \qquad x = \frac{R_{32}-R_{23}}{4w}, \quad y = \frac{R_{13}-R_{31}}{4w}, \quad z = \frac{R_{21}-R_{12}}{4w} .
$$

Near $\alpha = 180^\circ$, $w$ is close to zero and the division amplifies rounding errors. Programs then compute the largest of the four components first. This is a matter of choosing a formula: the quaternion itself is regular there.

**Example.** Turn a gripper by $90^\circ$ about the fixed $z$ axis, then by $90^\circ$ about the fixed $x$ axis. Here $\cos45^\circ = \sin45^\circ = 1/\sqrt2$, so $q_1 = (1 + k)/\sqrt2$ and $q_2 = (1 + i)/\sqrt2$. Using $ik = -j$,

$$
q = q_2q_1 = \tfrac12(1 + i)(1 + k) = \tfrac12\left(1 + i - j + k\right).
$$

From $\cos(\alpha/2) = 1/2$ the total angle is $\alpha = 120^\circ$. The axis is $\vers n = (1, -1, 1)/\sqrt3$. Check with the $x$ axis: the first turn carries it to $y$, the second carries $y$ to $z$. The first column of $R$ with $w = x = z = \tfrac12$, $y = -\tfrac12$ is $(0, 0, 1)^T$, in agreement. The opposite order gives $\tfrac12(1 + i + j + k)$: the same angle about a different axis.

## Smooth interpolation

A robot hand must turn from $q_0$ to $q_1$. On the unit sphere the natural path is the arc of the great circle that joins them. Let $\Omega$ be the angle between the two quaternions, with $\cos\Omega = q_0\cdot q_1$ (the sum of the four products of components). Look for a point $q(t) = a\,q_0 + b\,q_1$ at angle $t\Omega$ from $q_0$, with $0 \le t \le 1$. In the plane of the arc, with $q_0$ along the first axis and $q_1 = (\cos\Omega, \sin\Omega)$, the two components read

$$
a + b\cos\Omega = \cos t\Omega, \qquad b\sin\Omega = \sin t\Omega .
$$

The second gives $b$. Substituting it into the first, $a = (\sin\Omega\cos t\Omega - \cos\Omega\sin t\Omega)/\sin\Omega$, so

$$
q(t) = \frac{\sin\left[(1-t)\Omega\right]}{\sin\Omega}\,q_0 + \frac{\sin t\Omega}{\sin\Omega}\,q_1 .
$$

This is **spherical linear interpolation**, or **slerp**. The scalar part of $q_1q_0^*$ equals $q_0\cdot q_1$, so the body turns by $2\Omega$, about one fixed axis and at a constant rate. For the example, from $q_0 = (1, \vec 0)$ to the $q$ above, $\Omega = 60^\circ$ and the rotation is $120^\circ$. Halfway, $q(\tfrac12) = (\cos30^\circ, \vers n\sin30^\circ)$, a turn of $60^\circ$ about the same axis.

If $q_0\cdot q_1 < 0$, replace $q_1$ by $-q_1$ first. Otherwise the hand takes the long way round: with $-q_1$ in the example it would turn by $240^\circ$ instead of $120^\circ$.

![Left: the plane of the arc for a rotation of 120 degrees. Slerp divides the arc from q0 to q1 into equal angles (circles), while points at equal steps on the chord (squares) do not. The point opposite q1 is the same orientation, reached by a longer arc. Right: the rate of rotation is constant for slerp, and varies from 99 to 132 degrees per unit t if the chord is followed and normalised.](../../../figures/robotics/robot-mechanics/quaternion-interpolation.svg)

**Limiting case.** For small $\Omega$, $\sin\Omega \approx \Omega$ and slerp becomes $(1-t)\,q_0 + t\,q_1$, ordinary linear interpolation. Programs switch to this form, followed by normalisation, to avoid dividing by a tiny $\sin\Omega$.

## Mistakes, limits and connections

- **Forgetting the half angle.** The number $w = 0.5$ means a rotation of $120^\circ$, not $60^\circ$.
- **Comparing components to compare orientations.** $q$ and $-q$ look very different but are the same orientation. Compare $|q_0\cdot q_1|$ with $1$.
- **Mixing storage orders.** Some programs store $(w, x, y, z)$ and others $(x, y, z, w)$. Some libraries also use a product with the opposite sign of $ij$. Test with a known rotation.
- **Skipping normalisation.** Rounding slowly spoils the unit length. Dividing by the length $\sqrt{w^2+x^2+y^2+z^2}$ restores it, which is simpler than making a matrix orthogonal again.
- **Expecting slerp to join many orientations smoothly.** Between two orientations the rate is constant, but at each intermediate one the axis generally changes abruptly. A time scaling from [trajectory generation](trajectory-generation.md) can bring the hand to rest there, or a smoother curve can be used.

A quaternion gives orientation alone, so position needs a separate vector. If the body has [angular velocity](../../mechanics/kinematics/angular-velocity-vector.md) $\vec\omega$ (in $\mathrm{rad/s}$, fixed axes), the rotation in a time $\dd t$ is $(1, \tfrac12\vec\omega\,\dd t)$ to first order. Composing it on the left gives

$$
\dot q = \tfrac12\,(0, \vec\omega)\,q .
$$

No denominator appears, so nothing diverges at any orientation. This equation follows the attitude of [multirotor drones](multirotor-drones.md) from [gyroscope](../perception-and-navigation/encoders-and-inertial-sensors.md) readings, which are along the body axes and therefore enter on the right of $q$ instead.
