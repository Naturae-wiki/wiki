---
id: mechanical-engineering/mechanisms-and-vibrations/planar-linkages
title: "Planar linkages"
summary: "Counting degrees of freedom, four-bar linkages, Grashof's condition and velocity analysis."
prerequisites: [mechanics/rigid-body/rigid-body-kinematics]
tags: [linkage, four-bar, mechanism, kinematics, grashof]
aliases: [quadrilatero articolato, sistemi articolati piani, regola di Grashof]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Four-bar linkage"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Four-bar_linkage
    license: CC-BY-SA-4.0
    note: "Compared: link names, Grashof's condition, the three inequalities and the crank/rocker cases, folding when the sums are equal, quick-return time ratio. Not covered: mobility, velocities."
---

A motor turns steadily, but a windscreen wiper must swing back and forth. Between the two sits a **linkage**: a set of stiff bars joined by hinges, which turns one motion into another. If all the bars move in parallel planes the linkage is **planar**, and it can be studied on a flat drawing. Three questions come first. How many motors does it need? Can the input bar turn all the way round, or does it jam? How fast does the output move when the input moves at a given speed? The answers need only geometry and the [kinematics of rigid bodies](../../mechanics/rigid-body/rigid-body-kinematics.md); masses and forces enter later.

## Counting degrees of freedom

A free rigid body in a plane has three degrees of freedom: two coordinates of one point and one angle. A mechanism has $L$ **links**, one of which, the **frame**, is held fixed. Before they are joined, the $L - 1$ moving links have $3(L-1)$ degrees of freedom. A hinge forces two points to coincide, which is two equations, so it leaves one relative motion and removes two. A straight slider also removes two: the relative rotation and the motion across the guide. A contact that lets two bodies both roll and slide, such as a cam on its follower, removes one. With $J_1$ joints of the first kind and $J_2$ of the second, the **mobility** is

$$
M = 3(L - 1) - 2J_1 - J_2 .
$$

This is the Grübler-Kutzbach formula. A hinge that joins $k$ links at one point counts as $k - 1$ hinges.

- Three bars and three hinges: $M = 3\cdot2 - 2\cdot3 = 0$. A triangle is rigid, which is why it is the building block of [trusses](../../structural-engineering/structural-analysis/trusses.md).
- Four bars and four hinges: $M = 3\cdot3 - 2\cdot4 = 1$. One motor fixes the position of every bar.
- Five bars and five hinges: $M = 3\cdot4 - 2\cdot5 = 2$. Two motors are needed.

The formula assumes that the constraints are independent. Take a parallelogram of four bars and add a fifth bar, parallel and equal to the two cranks. Now $L = 5$, $J_1 = 6$ and $M = 0$, yet the linkage moves, because the fifth bar repeats a constraint already satisfied. If its length were slightly wrong, the structure would indeed lock.

## The four-bar linkage and Grashof's condition

The **four-bar linkage** is the simplest closed chain of hinged bars that moves. Name the lengths in order round the loop, in metres or any common unit: input $a = OA$, **coupler** $b = AB$, output $c = CB$, frame $d = OC$. A side link that can turn completely is a **crank**; one that only swings is a **rocker**.

![Left: a crank-rocker linkage to scale, with $a = 40$, $b = 120$, $c = 80$, $d = 100$ mm, at crank angle $\theta = 60$ degrees. The dashed line is the frame and the dotted lines are the paths of $A$ and $B$. Right: angular velocity of the rocker divided by that of the crank over one turn; the dot marks the position on the left. The rocker reverses where the curve crosses zero.](../../../figures/mechanical-engineering/mechanisms-and-vibrations/four-bar-crank-rocker.svg)

When does link $a$ turn all the way round? Draw the diagonal $f = AC$. By the law of cosines

$$
f^2 = a^2 + d^2 - 2ad\cos\theta ,
$$

so over a full turn $f$ takes every value from $|d - a|$ to $d + a$. The bars $b$ and $c$ must close a triangle on this diagonal, which is possible when $|b - c| \le f \le b + c$. A full turn therefore requires

$$
a + d \le b + c, \qquad |d - a| \ge |b - c| .
$$

Suppose first that $d \ge a$. The second condition means $d - a \ge b - c$ and $d - a \ge c - b$, so the three requirements are

$$
a + d \le b + c, \qquad a + b \le c + d, \qquad a + c \le b + d .
$$

Adding them in pairs gives $a \le c$, $a \le b$ and $a \le d$: the turning link is the shortest. If instead $d < a$, the same steps with $a$ and $d$ exchanged show that the frame is the shortest. In each case the shortest link plus any other must not exceed the remaining two. The most demanding of the three inequalities is the one containing the longest link. Call the shortest length $s$, the longest $l$ and the others $p$ and $q$. The result is **Grashof's condition**:

$$
s + l \le p + q .
$$

If it holds with strict inequality, the shortest link turns completely relative to both its neighbours, and the other two hinges only swing. What the machine does then depends on which link is bolted down:

- **Shortest link next to the frame:** crank-rocker. The shortest link is the crank.
- **Shortest link is the frame:** double crank. Both side links turn completely.
- **Shortest link is the coupler:** double rocker, although the coupler itself turns fully relative to the rockers.

If $s + l > p + q$, no link can make a full turn relative to its neighbours. If the two sums are equal, the bars can all lie on one line, and from there the linkage may continue in two different ways. The parallelogram is of this kind.

## Velocity analysis

Let $\theta$, $\varphi$ and $\psi$ be the angles of $OA$, $AB$ and $CB$ with the direction $OC$, positive anticlockwise. Treat the plane as the complex plane, with $\mathrm{j}$ the imaginary unit. Going from $O$ to $B$ by the two possible routes gives the **loop equation**

$$
a e^{\mathrm{j}\theta} + b e^{\mathrm{j}\varphi} = d + c e^{\mathrm{j}\psi} .
$$

Its time derivative, divided by $\mathrm{j}$, is

$$
a\dot\theta e^{\mathrm{j}\theta} + b\dot\varphi e^{\mathrm{j}\varphi} = c\dot\psi e^{\mathrm{j}\psi} .
$$

To eliminate $\dot\varphi$, multiply by $e^{-\mathrm{j}\varphi}$. The coupler term becomes real, and the imaginary parts give $a\dot\theta\sin(\theta - \varphi) = c\dot\psi\sin(\psi - \varphi)$. To eliminate $\dot\psi$, multiply by $e^{-\mathrm{j}\psi}$ and do the same. Hence

$$
\dot\psi = \dot\theta\,\frac{a\sin(\theta - \varphi)}{c\sin(\psi - \varphi)}, \qquad
\dot\varphi = \dot\theta\,\frac{a\sin(\theta - \psi)}{b\sin(\psi - \varphi)} .
$$

The first formula has a simple meaning. Points $A$ and $B$ belong to the same rigid bar, so their velocities must have equal components along $AB$. Once the position is known, the velocities follow from a *linear* problem.

The angle $\mu = \psi - \varphi$ between coupler and output is the **transmission angle**. For light bars the coupler pushes along its own length, and only the part proportional to $\sin\mu$ turns the output. Near $\mu = 0$ or $180^\circ$ the push goes into the hinge $C$. Designers keep $\mu$ away from these values.

## Worked example

Take the linkage of the figure: $a = 40$, $b = 120$, $c = 80$, $d = 100\unit{mm}$.

**Type.** $s + l = 40 + 120 = 160$ and $p + q = 80 + 100 = 180$. Grashof's condition holds and the shortest link is beside the frame: a crank-rocker.

**Position at $\theta = 60^\circ$.** The pin $A$ is at $(20.0,\ 34.6)\unit{mm}$. The diagonal is $f = \sqrt{1600 + 10000 - 4000} = 87.2\unit{mm}$, and the vector from $C$ to $A$ points at $156.6^\circ$. In the triangle $ABC$ the angle at $C$ has cosine $(f^2 + c^2 - b^2)/(2fc) = -0.0287$, so it is $91.6^\circ$. With $B$ above the diagonal, $\psi = 156.6^\circ - 91.6^\circ = 64.9^\circ$ (from unrounded values). Then $B = (133.9,\ 72.5)\unit{mm}$, $\varphi = 18.4^\circ$ and $\mu = 46.6^\circ$.

**Velocity.** The crank turns at $\dot\theta = 10\unit{rad/s}$. Then

$$
\dot\psi = 10\cdot\frac{40\cdot0.664}{80\cdot0.726} = 4.57\unit{rad/s}, \qquad
\dot\varphi = 10\cdot\frac{40\cdot(-0.0862)}{120\cdot0.726} = -0.396\unit{rad/s} .
$$

Point $B$ moves at $80\cdot4.57 = 366\unit{mm/s}$.

**Swing of the rocker.** The rocker reverses when $\dot\psi = 0$, that is $\sin(\theta - \varphi) = 0$: crank and coupler lie on one line. Then $OB = b + a = 160\unit{mm}$ or $OB = b - a = 80\unit{mm}$. The law of cosines in $OCB$ gives $\psi = 54.9^\circ$ and $\psi = 128.7^\circ$, a swing of $73.8^\circ$. These positions occur at $\theta = 24.1^\circ$ and $231.3^\circ$, so one stroke takes $207.2^\circ$ of crank rotation and the other $152.8^\circ$. At constant crank speed the return is faster, by a factor $1.36$ in average speed.

**Transmission angle.** Its extremes occur at $f = 60$ and $f = 140\unit{mm}$, where $\cos\mu = (b^2 + c^2 - f^2)/(2bc)$ gives $26.4^\circ$ and $86.4^\circ$. The lower value is poor for a heavily loaded machine.

## Checks, mistakes and limits

- **Dimensions.** $a/c$ and the sines are pure numbers, so $\dot\psi/\dot\theta$ is one too.
- **Limiting case.** In a parallelogram $a = c$ and $\theta = \psi$. The formulas give $\dot\psi = \dot\theta$ and $\dot\varphi = 0$: the coupler moves without rotating.
- **Two assemblies.** For one crank angle $B$ can lie on either side of the diagonal. Both satisfy the loop equation, and a calculation must stay on the same branch.
- **Changing the driver.** When the rocker of a crank-rocker drives, the positions with crank and coupler in line become **dead points**: the coupler pushes straight through $O$ and cannot turn the crank. A [flywheel](flywheels.md) carries the machine past them.
- **Mobility is not range.** $M = 1$ says that one input controls the linkage, not that the input can turn completely.

If friction and inertia are neglected, input power equals output power, so the torque ratio is the inverse of the speed ratio: in the example a torque $\tau$ on the crank balances $2.19\,\tau$ on the rocker. Real hinges have clearance, real bars bend, and at high speed inertia forces can dominate.

Letting the output link become infinitely long turns the arc of $B$ into a straight line, and the four-bar becomes the [slider-crank mechanism](slider-crank-mechanism.md). When a prescribed motion is hard to reach with bars, [cams](cams-and-followers.md) offer more freedom. The linear relation between joint speeds is a small example of the [Jacobian of a manipulator](../../robotics/robot-mechanics/manipulator-jacobian.md).
