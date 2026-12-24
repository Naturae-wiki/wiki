---
id: mechanics/nonlinear-dynamics-and-chaos/lorenz-system
title: "Lorenz system"
summary: "The three-variable model of convection whose butterfly-shaped attractor started the study of chaos."
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/strange-attractors]
tags: [chaos, strange-attractors, dynamical-systems]
aliases: [sistema di Lorenz, attrattore di Lorenz]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Heat a shallow layer of fluid from below and at first it just conducts the heat. Heat it more and it begins to turn over in steady rolls; more still and the flow becomes irregular. In 1963 the meteorologist Edward Lorenz reduced this story to three simple equations and found that they never settle down. The **Lorenz system is a set of three differential equations whose solutions, for suitable parameters, typically wander for ever on a butterfly-shaped [strange attractor](strange-attractors.md)**, without repeating and without being random. Picture a wheel that turns one way for a while, speeds up, stalls, and then turns the other way, with no rule for how many turns come next.

## The equations

$$
\dot x = \sigma(y - x), \qquad \dot y = x(\rho - z) - y, \qquad \dot z = xy - \beta z
$$

All quantities are dimensionless. $x$ measures the strength of the circulation, its sign giving the sense of rotation; $y$ is proportional to the temperature difference between rising and sinking fluid; $z$ measures how far the vertical temperature profile departs from a straight line. The parameters are the Prandtl number $\sigma$ (viscosity over thermal diffusivity), $\rho$, the heating expressed as a multiple of the value at which convection starts, and $\beta$, fixed by the shape of the rolls. Lorenz used $\sigma = 10$, $\beta = 8/3$ and $\rho = 28$.

Only the products $xz$ and $xy$ are nonlinear. The equations are unchanged under $(x, y, z)\to(-x, -y, z)$, so every motion has a mirror image with the rolls turning the other way.

## Steady states

Setting the derivatives to zero, the first equation gives $y = x$, the third $z = x^2/\beta$, and the second $x(\rho - 1 - z) = 0$. So there is always the origin, which is pure conduction, and for $\rho > 1$ there are also two states of steady convection,

$$
C_\pm = \left(\pm\sqrt{\beta(\rho - 1)},\ \pm\sqrt{\beta(\rho - 1)},\ \rho - 1\right).
$$

**The origin.** Linearising there, $z$ decouples and decays at the rate $\beta$. The $(x, y)$ block has trace $-(\sigma + 1) < 0$ and determinant $\sigma(1 - \rho)$. By the rules for [fixed points](fixed-points.md) the origin is stable for $\rho < 1$ and a saddle for $\rho > 1$: a pitchfork [bifurcation](bifurcations.md).

**The convecting states.** With $q^2 = \beta(\rho - 1)$, the Jacobian at $C_+$ has the characteristic equation

$$
\lambda^3 + (\sigma + \beta + 1)\lambda^2 + \beta(\rho + \sigma)\lambda + 2\sigma q^2 = 0 .
$$

Stability is lost when a pair $\lambda = \pm i\Omega$ appears. Inserting $i\Omega$, the imaginary part gives $\Omega^2 = \beta(\rho + \sigma)$ and the real part $(\sigma + \beta + 1)\Omega^2 = 2\sigma\beta(\rho - 1)$. Eliminating $\Omega$ and solving for $\rho$,

$$
\rho_\text{H} = \frac{\sigma(\sigma + \beta + 3)}{\sigma - \beta - 1} = \frac{10\times15.667}{6.333} = 24.74 .
$$

At $\rho = 28$ all three steady states are therefore unstable, and the motion has nowhere to rest.

## Bounded, yet shrinking

Two short calculations show that an attractor must exist. First, volumes in [phase space](phase-space.md) shrink everywhere at the same rate, since the divergence of the right-hand side is

$$
\frac{\partial\dot x}{\partial x} + \frac{\partial\dot y}{\partial y} + \frac{\partial\dot z}{\partial z} = -(\sigma + 1 + \beta) = -13.67 .
$$

In one time unit any volume is multiplied by $e^{-13.67} = 1.2\times10^{-6}$.

Second, no trajectory escapes. Take $V = \rho x^2 + \sigma y^2 + \sigma(z - 2\rho)^2$. Differentiating and inserting the equations, the terms in $xy$ and $xyz$ cancel and leave

$$
\dot V = -2\sigma\left(\rho x^2 + y^2 + \beta z^2 - 2\beta\rho z\right).
$$

Far from the origin the squares win and $\dot V < 0$, so everything is drawn into a finite ellipsoid. The motion ends on a bounded set of zero volume. It is not a point, because the steady states are unstable, and for $\rho = 28$ it is not a stable cycle either.

![The Lorenz attractor for $\sigma = 10$, $\beta = 8/3$, $\rho = 28$, seen along the $y$ axis. The trajectory spirals outwards around one convecting state, crosses to the other and spirals there, switching sides without any regular pattern.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/lorenz-attractor.svg)

The picture shows the result: two thin lobes around $C_+$ and $C_-$. That it is a genuine chaotic attractor, and not a very long cycle, was proved by Warwick Tucker with computer-assisted estimates published in 2002.

## Lorenz's return map

How can one show order in such a motion? Lorenz recorded only the successive maxima of $z(t)$ and plotted each against the one before.

![Left: $z(t)$ for the Lorenz system, with its maxima numbered. Right: every maximum plotted against the previous one, for a run of 480 time units. The points lie on a thin tent-shaped curve, everywhere steeper than the dashed diagonal. The solid path follows maxima 1 to 5 of the left panel.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/lorenz-return-map.svg)

The points fall almost exactly on a curve $z_{n+1} = f(z_n)$, as if the three-dimensional flow were a one-dimensional map. (There is a tiny thickness, because the flow can be run backwards and a tent cannot.) On the curve the slope satisfies $|f'| > 1$ throughout; in the run shown it is never below about $1.1$. Now suppose the motion settled into a cycle through the maxima $z_1,\dots,z_k$. A small deviation would be multiplied after one round by $f'(z_1)\cdots f'(z_k)$, whose size exceeds $1$, so the cycle would be unstable. This is a strong argument, though not a proof, that no cycle can attract the motion.

## Worked example: numbers for ρ = 28

**Positions.** $\sqrt{\tfrac83\times27} = \sqrt{72} = 8.485$, so $C_\pm = (\pm8.485, \pm8.485, 27)$.

**Spiralling out.** The characteristic equation there has roots $-13.85$ and $0.094\pm10.19i$. Near $C_\pm$ one turn takes $2\pi/10.19 = 0.616$ and increases the radius by a factor $e^{0.094\times0.616} = 1.06$. The growth is slow, which is why many loops can precede a switch.

**Check.** The roots add up to $-13.85 + 2\times0.094 = -13.67$, the divergence, as they must.

**Forecast.** The largest [Lyapunov exponent](lyapunov-exponents.md) is about $0.906$. An error of $10^{-6}$ grows to about $20$, comparable with the attractor itself, after roughly $\ln(2\times10^7)/0.906 = 18.6$ time units, or about $25$ maxima of $z$. Making the initial data a thousand times better buys only $7.6$ units more.

## Sensitive dependence and its discovery

Lorenz met this in practice. To repeat part of a computation with an earlier, larger weather model he typed in numbers printed to three decimals instead of the six kept by the machine. The new run followed the old one for a while and then went its own way. He concluded that, if the atmosphere behaves like this, detailed long-range forecasts are impossible however good the equations. The usual estimate for day-to-day weather is a horizon of about two weeks.

## Common mistakes and connections

- **"Chaotic means random."** The equations contain no chance. The same starting numbers give the same solution.
- **"The attractor is unpredictable."** Single trajectories are. The shape and long-time averages are robust, and almost any starting point gives the same picture.
- **Taking it as a model of real convection at $\rho = 28$.** The equations keep only three modes and are faithful only near $\rho = 1$.
- **Assuming chaos for every $\rho$.** Some windows of larger $\rho$ have stable cycles.

The page rests on [strange attractors](strange-attractors.md), which explains the stretching and folding at work here and the fractal dimension, about $2.06$. The tent map is a close relative of the [logistic map](logistic-map.md). The [Duffing oscillator](duffing-oscillator.md) shows the same kind of chaos in a driven mechanical system.
