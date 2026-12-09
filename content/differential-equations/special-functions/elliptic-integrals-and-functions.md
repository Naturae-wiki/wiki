---
id: differential-equations/special-functions/elliptic-integrals-and-functions
title: Elliptic integrals and functions
summary: Integrals involving square roots of cubic or quartic polynomials and their inverses, as in the pendulum.
prerequisites: [differential-equations/special-functions/gamma-and-beta-functions]
tags: [elliptic-integrals, pendulum, jacobi-functions]
aliases: [integrali ellittici e funzioni ellittiche, integrali ellittici, funzioni ellittiche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Elliptic integrals are integrals of rational functions of $x$ and the square root of a cubic or quartic polynomial. They cannot be expressed through elementary functions. They appear for the arc length of an ellipse, the large-amplitude pendulum, the motion of a spinning top and many orbits.

## Complete and incomplete integrals

With modulus $k$ ($0\le k<1$) the complete elliptic integrals of the first and second kinds are

$$
K(k)=\int_0^{\pi/2}\frac{\dd\theta}{\sqrt{1-k^2\sin^2\theta}},\qquad E(k)=\int_0^{\pi/2}\sqrt{1-k^2\sin^2\theta}\;\dd\theta .
$$

The incomplete versions $F(\phi,k)$ and $E(\phi,k)$ replace the upper limit by $\phi$. Series expansions in $k$ are $K=\frac\pi2\left(1+\frac{k^2}4+\frac{9k^4}{64}+\dots\right)$ and $E=\frac\pi2\left(1-\frac{k^2}4-\frac{3k^4}{64}-\dots\right)$. In the limit $k\to0$ both tend to $\pi/2$, while $K\to\infty$ logarithmically as $k\to1$. The perimeter of an ellipse with semi-axes $a\ge b$ is $4a\,E(e)$ with eccentricity $e=\sqrt{1-b^2/a^2}$; a circle ($e=0$) gives $4a\cdot\pi/2=2\pi a$.

## Computing $K$: the AGM

The arithmetic–geometric mean $M(a_0,b_0)$ is the common limit of $a_{j+1}=\tfrac12(a_j+b_j)$, $b_{j+1}=\sqrt{a_jb_j}$, which converges extremely fast, and

$$
K(k)=\frac{\pi}{2\,M\!\left(1,\sqrt{1-k^2}\right)}.
$$

For $k^2=\tfrac12$: starting from $(1,0.70711)$ we find $(0.85355,0.84090)$, then $(0.84722,0.84720)$, so $M\approx0.84721$ and $K\approx\pi/(2\times0.84721)=1.8541$. This matches the known value $K(1/\sqrt2)=\Gamma(1/4)^2/(4\sqrt\pi)\approx1.8541$, a result that uses the [gamma function](gamma-and-beta-functions.md).

## The pendulum

A simple pendulum of length $L$ in gravity $g$ with amplitude $\theta_0$ obeys $\ddot\theta=-(g/L)\sin\theta$. Energy conservation gives $\dot\theta^2=(2g/L)(\cos\theta-\cos\theta_0)$, and with $k=\sin(\theta_0/2)$ and the substitution $\sin(\theta/2)=k\sin\phi$ the period becomes

$$
T=4\sqrt{\frac Lg}\;K(k),\qquad k=\sin\frac{\theta_0}{2}.
$$

For small amplitude $K\to\pi/2$ and $T\to T_0=2\pi\sqrt{L/g}$, and the first correction is $T\simeq T_0(1+\theta_0^2/16)$. The angle as a function of time is given by the inverses of $F(\phi,k)$, the Jacobi elliptic functions. With $\omega_0=\sqrt{g/L}$, a pendulum passing through $\theta=0$ at $t=0$ has $\sin(\theta/2)=k\,\mathrm{sn}(\omega_0t,\,k)$; one released from rest at $\theta_0$ at $t=0$ has $\sin(\theta/2)=k\,\mathrm{sn}(\omega_0t+K,\,k)$, which equals $k$ at $t=0$ because $\mathrm{sn}(K,k)=1$.

## Worked example

Take $L=1.000\unit{m}$, $g=9.81\unit{m/s^2}$ and $\theta_0=90^\circ$. Then $k=\sin45^\circ=0.7071$, $k^2=\tfrac12$ and $K=1.8541$. The small-angle period is $T_0=2\pi\sqrt{1/9.81}=2.0061\unit{s}$, while the exact one is

$$
T=4\sqrt{\frac1{9.81}}\times1.8541=2.368\unit{s},
$$

a ratio $T/T_0=2K/\pi=1.180$: the pendulum is $18\%$ slower. The two-term estimate $1+\theta_0^2/16=1+(\pi/2)^2/16=1.154$ is close to this. Dimensionally $T$ has units of $\sqrt{L/g}=\mathrm{s}$ since $K$ is dimensionless.

## Use in physics

Beyond the pendulum, elliptic functions describe the cnoidal waves of the Korteweg–de Vries equation, the Euler top, the motion in a quartic potential and the capacitance or inductance of some coil geometries. In the limit $k\to1$, $\mathrm{sn}\to\tanh$ and the periodic solutions become solitons.
