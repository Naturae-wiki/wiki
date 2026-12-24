---
id: mechanics/rigid-body/precession-and-nutation
title: Precession and nutation
summary: The slow turning of a spin axis about a fixed direction, and the superposed nodding oscillation.
prerequisites: [mechanics/rigid-body/symmetric-top]
tags: [rigid-body, rotation, top]
aliases: [precessione e nutazione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Set a top spinning and let it lean. Instead of falling, its axis swings slowly around the vertical: this is **precession**. Look closely, or start the top carelessly, and you will see the axis also nod quickly up and down as it goes: this is **nutation**. The two belong together. Gravity does make the axis start to fall, and the fall, through the spin, is turned into sideways motion. Precession is the average result of this exchange, and nutation is the oscillation around the average.

## Slow precession of a fast top

A top of mass $M$, in $\mathrm{kg}$, spins on a fixed tip, with its center of mass at distance $l$ from the tip. Its axis makes an angle $\theta$ with the vertical. Let $I_3$ be its moment of inertia about the axis, in $\mathrm{kg\,m^2}$, and $\omega_3$ the component of its angular velocity along the axis, in $\mathrm{rad/s}$. If the spin is fast, the angular momentum lies almost along the axis, with size $L = I_3\omega_3$.

The weight has a torque about the tip of size $Mgl\sin\theta$. It is horizontal and perpendicular to $\vec L$, so it changes the direction of $\vec L$ and not its length. The tip of the vector $\vec L$ is at distance $L\sin\theta$ from the vertical. If it goes around at the angular rate $\Omega_p$, it moves at the speed $\Omega_pL\sin\theta$, which must equal the torque:

$$
\Omega_p L\sin\theta = Mgl\sin\theta \quad\Rightarrow\quad \Omega_p = \frac{Mgl}{I_3\omega_3} .
$$

The tilt has dropped out. The rate is *inversely* proportional to the spin, so a top precesses faster as friction slows it down.

**Example.** For $M = 0.10\unit{kg}$, $l = 5.0\unit{cm}$, $I_3 = 8.0\times10^{-5}\unit{kg\,m^2}$ and $\omega_3 = 200\unit{rad/s}$ (about $32$ turns per second), $Mgl = 0.0490\unit{J}$, $L = 0.0160\unit{kg\,m^2/s}$ and $\Omega_p = 3.07\unit{rad/s}$. One trip around the vertical takes $2.05\unit{s}$. **Dimensions:** $[M][L]^2[T]^{-2}$ over $[M][L]^2[T]^{-1}$ is $[T]^{-1}$.

## Exact steady precession

The estimate neglects the angular momentum of the precession itself. The Lagrangian of the [symmetric top](symmetric-top.md) gives the exact equation for the tilt, with $I_1$ the moment about a transverse axis through the tip:

$$
I_1\ddot\theta = I_1\dot\phi^2\sin\theta\cos\theta - I_3\omega_3\,\dot\phi\sin\theta + Mgl\sin\theta .
$$

For steady precession $\ddot\theta = 0$ and $\dot\phi = \Omega$. Dividing by $\sin\theta$,

$$
I_1\cos\theta\;\Omega^2 - I_3\omega_3\,\Omega + Mgl = 0 .
$$

This quadratic has two roots. For a fast top the first term is small for one of them, which is then $\Omega\approx Mgl/(I_3\omega_3)$, the slow precession found above. The other, $\Omega\approx I_3\omega_3/(I_1\cos\theta)$, is a fast motion that hardly depends on gravity: it is the wobble of a free body. For $\theta<90^\circ$ the roots are real only if

$$
(I_3\omega_3)^2\ge4I_1Mgl\cos\theta ,
$$

so below a certain spin no steady precession at that tilt exists. Take $I_1 = 3.0\times10^{-4}\unit{kg\,m^2}$ for the toy top, and $\theta = 30^\circ$. The roots at $200\unit{rad/s}$ are $3.24$ and $58.3\unit{rad/s}$. The simple formula, $3.07$, is low by $5\%$. The smallest spin allowed is $89\unit{rad/s}$.

## Nutation

Release the axis from rest at tilt $\theta_0$ and write $\theta = \theta_0 + \eta$ with $\eta$ small. The vertical component of the angular momentum is conserved and stays at $I_3\omega_3\cos\theta_0$. When the axis dips by $\eta$, the spin contributes less to it, by $I_3\omega_3\sin\theta_0\,\eta$, and the axis must turn to make up for it. To first order

$$
I_1\sin^2\theta_0\;\dot\phi = I_3\omega_3\sin\theta_0\;\eta \quad\Rightarrow\quad \dot\phi = \frac{I_3\omega_3}{I_1\sin\theta_0}\,\eta .
$$

Put this in the equation for the tilt. For a fast top the term in $\dot\phi^2$ is negligible, which leaves

$$
\ddot\eta = -\left(\frac{I_3\omega_3}{I_1}\right)^2\eta + \frac{Mgl\sin\theta_0}{I_1} .
$$

It is a [harmonic oscillator](../oscillations/harmonic-oscillator.md) with a constant push. With $\eta = \dot\eta = 0$ at the start, the solution is

$$
\eta = \frac{I_1Mgl\sin\theta_0}{(I_3\omega_3)^2}\left(1 - \cos\omega_nt\right), \qquad \omega_n = \frac{I_3\omega_3}{I_1}, \qquad
\dot\phi = \Omega_p\left(1 - \cos\omega_nt\right) .
$$

Everything is in these formulas. The axis dips and comes back at the **nutation frequency** $\omega_n$. The sideways rate swings between $0$ and $2\Omega_p$, with average $\Omega_p$. The faster the spin, the quicker and the smaller the nodding.

**Example, continued.** With $\theta_0 = 30^\circ$, $\omega_n = 53\unit{rad/s}$, about $17$ times the precession rate, and the dip is $2I_1Mgl\sin\theta_0/(I_3\omega_3)^2 = 0.057\unit{rad} = 3.3^\circ$. The exact value from the effective potential is $3.9^\circ$. The difference shows the size of the neglected terms. At four times the spin the dip would be sixteen times smaller, too small to notice.

## Loops, cusps and waves

How the nodding looks depends on how the top is let go. The figure shows the exact paths of the axis for the toy top.

![Path of the axis of the toy top (200 rad/s, starting at a tilt of 30 degrees), as if drawn on a screen around it, for four launches. Pushed backwards, against the precession, it makes loops; released from rest, cusps; pushed forwards at half the steady rate, waves; launched at exactly the steady rate, it moves along a level line, without nutation.](../../../figures/mechanics/rigid-body/nutation-paths.svg)

Released from rest, the axis stops for an instant each time it is back at its highest point, and the path has cusps. A backward push, against the precession, makes $\dot\phi$ change sign during each nod, which gives loops. A gentle forward push gives waves. If the push matches the root of the quadratic equation, the axis stays at the bottom of its energy valley and only precesses. Friction at the tip damps the nutation quickly, so an ordinary top soon settles into nearly steady precession.

## The sleeping top

A top can also spin exactly upright, so quietly that it seems asleep. Is this stable? For $\theta = 0$ the two conserved momenta are equal, and for small tilt the effective potential becomes

$$
V_\text{eff} = \frac{(I_3\omega_3)^2(1 - \cos\theta)^2}{2I_1\sin^2\theta} + Mgl\cos\theta \approx Mgl + \frac12\left[\frac{(I_3\omega_3)^2}{4I_1} - Mgl\right]\theta^2 .
$$

Upright spin is a minimum, and stable, if the bracket is positive, and a maximum, and unstable, if it is negative. Stability therefore needs

$$
\omega_3 > \frac{2\sqrt{I_1Mgl}}{I_3} .
$$

The threshold for the toy top is $96\unit{rad/s}$, about $15$ turns per second. Friction brings the spin down to it, the top wakes up, begins to wobble, and finally falls. **Limit:** for $g\to0$ the threshold vanishes, because there is nothing to fall towards.

## Common mistakes

- **"The spin cancels gravity."** The table still carries the weight. The torque of gravity acts all the time, and precession is its effect.
- **"Precession needs a push."** Released from rest, the axis first dips. The energy of the sideways motion comes from this small loss of height.
- **Doubling the spin to double the precession.** It halves it.
- **Using the fast-top formula for a slow top.** Compare $(I_3\omega_3)^2$ with $4I_1Mgl$ first.
- **Assuming that nutation is always free.** In astronomy the word means the small nodding *driven* by the changing pull of the Moon and the Sun.

## Connections

The page starts from the [symmetric top](symmetric-top.md). The [gyroscope](gyroscope.md) uses the rule $\Omega = \tau/L$ with torques of any origin. The Earth is a top as well. The Moon and the Sun pull on its equatorial bulge, with a torque that tends to set the axis upright on its orbit, and so the axis precesses, once in about $26\,000$ years. Without such torques what is left is the free wobble of the [torque-free rigid body](torque-free-rigid-body.md).
