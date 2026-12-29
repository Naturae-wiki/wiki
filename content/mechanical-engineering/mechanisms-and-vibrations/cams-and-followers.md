---
id: mechanical-engineering/mechanisms-and-vibrations/cams-and-followers
title: "Cams and followers"
summary: "Turning rotation into a chosen motion: displacement laws, jerk, pressure angle and valve trains."
prerequisites: [mechanical-engineering/mechanisms-and-vibrations/planar-linkages]
tags: [cam, follower, jerk, pressure-angle, valve-train]
aliases: [camme, camma e cedente, angolo di pressione della camma]
references:
  - title: Cam (mechanism)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cam_(mechanism)
    license: CC-BY-SA-4.0
    note: "Checked in words: definition of a cam, rise, dwell and return, the base circle, displacement diagrams and the use of camshafts to open engine valves."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hold a finger against the edge of a slowly turning plate. If the plate is a disc centred on its axis, the finger stays still. If the edge bulges, the finger is pushed out as the bulge passes and comes back afterwards. A shaped plate used in this way is a **cam**, and the part that rests on it is the **follower**. The shape stores a motion. A [linkage](planar-linkages.md) gives whatever motion its bar lengths allow, whereas a cam can be cut for a motion chosen in advance, including long pauses. The freedom has a price. Contact is usually kept by a spring, the load falls on a small area, and a careless choice of motion makes the follower hammer or jump.

## The displacement law

Consider a flat cam turning at constant angular speed $\omega$ (in $\mathrm{rad/s}$), and a follower that slides along a straight line through the cam axis. Let $s(\theta)$, in metres, be the lift of the follower at cam angle $\theta$. A typical cycle has a **rise**, a **dwell** in which the follower rests, and a **return**. Since $\dot\theta = \omega$ is constant, the chain rule gives

$$
v = \omega\,\frac{\dd s}{\dd\theta}, \qquad
a = \omega^2\,\frac{\dd^2 s}{\dd\theta^2}, \qquad
j = \omega^3\,\frac{\dd^3 s}{\dd\theta^3} .
$$

The last quantity, the rate of change of acceleration, is the **jerk**, in $\mathrm{m/s^3}$. For a rise of height $h$ during the angle $\theta_\text{r}$ (in radians), write $s = h\,y(u)$ with $u = \theta/\theta_\text{r}$ going from 0 to 1. Then

$$
v = \frac{h\omega}{\theta_\text{r}}\,y', \qquad
a = h\left(\frac{\omega}{\theta_\text{r}}\right)^2 y'', \qquad
j = h\left(\frac{\omega}{\theta_\text{r}}\right)^3 y''' ,
$$

where the primes are derivatives with respect to $u$. The function $y(u)$ is a pure number and can be studied once for all sizes and speeds.

## Choosing a law

A straight line $y = u$ is the simplest choice and a bad one: at the ends the velocity jumps, which needs infinite acceleration and so, with rigid parts, infinite force. The velocity must be continuous. Continuity of acceleration matters too. The follower and its spring are elastic, and a sudden step in the inertia force makes them ring. A finite jump in acceleration means infinite jerk. When the rise joins two dwells, a good law therefore has zero velocity *and* zero acceleration at both ends.

These are six conditions: $y$, $y'$, $y''$ at $u = 0$ are zero, and at $u = 1$ they are $1$, $0$, $0$. A polynomial of fifth degree has six coefficients. The conditions at $u = 0$ remove the constant, $u$ and $u^2$ terms and leave $y = Au^3 + Bu^4 + Cu^5$, with

$$
A + B + C = 1, \qquad 3A + 4B + 5C = 0, \qquad 6A + 12B + 20C = 0 .
$$

The solution is $A = 10$, $B = -15$, $C = 6$, the **3-4-5 polynomial**:

$$
y = 10u^3 - 15u^4 + 6u^5 .
$$

| Law | peak $y'$ | peak $\lvert y''\rvert$ | $y'''$ |
|---|---|---|---|
| parabolic (constant acceleration, then constant deceleration) | $2$ | $4$ | infinite at $u = 0,\ \tfrac12,\ 1$ |
| harmonic, $y = \tfrac12(1 - \cos\pi u)$ | $1.57$ | $4.93$ | infinite at the ends |
| cycloidal, $y = u - \sin(2\pi u)/(2\pi)$ | $2$ | $6.28$ | finite, at most $39.5$ |
| 3-4-5 polynomial | $1.875$ | $5.77$ | finite, at most $60$ |

No law wins on every count. The parabolic law has the lowest peak acceleration, but it changes suddenly. The two smooth laws pay with a peak that is 44% to 57% higher. At high speed the smooth laws are preferred, because vibration counts for more than the nominal peak.

![Left: a cam with a roller follower, to scale, 28 degrees after the start of a 10 mm rise that lasts 60 degrees; the prime radius is 30 mm. The contact force lies along the common normal and makes the pressure angle $\alpha = 27$ degrees with the direction of motion. Right: lift $y$ and its first two derivatives for three laws, against the fraction $u$ of the rise.](../../../figures/mechanical-engineering/mechanisms-and-vibrations/cam-follower-and-laws.svg)

## Pressure angle

Without friction the cam pushes along the common normal at the contact. For a roller this normal passes through the roller centre. The **pressure angle** $\alpha$ is the angle between the normal and the direction in which the follower can move. Only the component $N\cos\alpha$ of the contact force $N$ does useful work. The component $N\sin\alpha$ presses the follower sideways against its guide.

To find $\alpha$, follow the path of the roller centre relative to the cam, the **pitch curve**. Its smallest radius is the **prime radius** $R_\text{p}$, equal to the base circle radius of the cam plus the roller radius. At lift $s$ the roller centre is at distance $R_\text{p} + s$ from the axis. The point of the cam (extended if necessary) that coincides with it moves perpendicular to the radius with speed $\omega(R_\text{p} + s)$. The roller centre itself moves along the radius with speed $v = \omega\,\dd s/\dd\theta$. The cam can be neither penetrated nor left, so both velocities have the same component along the normal:

$$
\omega\,(R_\text{p} + s)\sin\alpha = \omega\,\frac{\dd s}{\dd\theta}\cos\alpha
\quad\Rightarrow\quad
\tan\alpha = \frac{\dd s/\dd\theta}{R_\text{p} + s} .
$$

The result does not contain $\omega$: the pressure angle is pure geometry. To reduce it, make the cam larger or the rise longer. A common rule of thumb keeps $\alpha$ below about $30^\circ$ for a follower that slides in a guide.

A flat follower whose face is perpendicular to its motion has $\alpha = 0$. In exchange, its contact point moves sideways by $\dd s/\dd\theta$ from the centre line, so the face must be wide enough.

## Worked example: a valve lift

In a four-stroke engine each valve opens once every two crankshaft turns, so the **camshaft** turns at half crankshaft speed. At $3000$ crankshaft revolutions per minute it makes $1500$, and $\omega = 157.1\unit{rad/s}$. The cam lifts the follower by $h = 10\unit{mm}$ during $\theta_\text{r} = 60^\circ = 1.047\unit{rad}$ with the 3-4-5 law.

**Motion.** The rise takes $\theta_\text{r}/\omega = 6.67\unit{ms}$. The peak velocity is $0.010\times150\times1.875 = 2.81\unit{m/s}$, and the peak acceleration $0.010\times150^2\times5.77 = 1300\unit{m/s^2}$, about 130 times gravity.

**Spring.** Let the moving parts have an effective mass $m = 0.20\unit{kg}$ at the follower. The peak inertia force is $260\unit{N}$. In the first half of the rise the cam pushes and contact is safe. In the second half the follower must be *slowed down*, and only the spring can do that. The peak deceleration comes at $u = 0.789$, where the lift is $9.33\unit{mm}$. A spring with preload $100\unit{N}$ and stiffness $30\unit{N/mm}$ pushes there with $380\unit{N}$, which leaves $120\unit{N}$ of contact force.

**Limit speed.** The deceleration grows as $\omega^2$ but the spring force does not change. Checking every point of the rise, contact is lost first near a lift of $9.1\unit{mm}$, when the camshaft reaches about $1800$ revolutions per minute. The follower then leaves the cam, and the valve no longer follows the cam's law. This is **valve float**. The cure is a lighter valve train, a stiffer spring or a gentler law.

**Pressure angle.** With $R_\text{p} = 30\unit{mm}$ and a roller follower, the largest value of $\alpha$ is $27.3^\circ$. With $20\unit{mm}$ it would be $36.1^\circ$, and with $40\unit{mm}$ only $21.8^\circ$.

## Checks, mistakes and limits

- **Dimensions.** $\theta_\text{r}/\omega$ is a time, so $h(\omega/\theta_\text{r})^2$ is an acceleration.
- **Limiting case.** During a dwell $\dd s/\dd\theta = 0$. Then $v = 0$ and $\alpha = 0$: the cam pushes straight through its axis and needs no torque.
- **Power.** Without friction the camshaft torque $\tau$ satisfies $\tau\omega = Fv$, where $F$ is the axial force on the follower, so $\tau = F\,\dd s/\dd\theta$. It is negative on the return, when the spring drives the cam.
- **Degrees in the derivatives.** The angle $\theta_\text{r}$ must be in radians when $\omega$ is in $\mathrm{rad/s}$.
- **Judging a law by its lift curve.** The three curves at the top of the figure are almost the same. The difference appears only after two derivatives, so small machining errors on the profile matter as well.
- **Too small a cam.** If the pitch curve bends more sharply than the roller radius on a convex part, the cutter removes metal needed for the neighbouring motion (**undercutting**), and the follower misses part of its law.
- **Limits.** The parts were taken as rigid. A real valve train is a chain of springs and masses, which vibrates like a [driven oscillator](../../mechanics/oscillations/driven-oscillator.md).

The spring is designed as a [helical spring](../machine-elements/helical-springs.md) under repeated load. Where the output must follow a sinusoid-like motion without pauses, a [slider-crank](slider-crank-mechanism.md) is simpler and carries more load.
