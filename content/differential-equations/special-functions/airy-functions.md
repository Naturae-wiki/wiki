---
id: differential-equations/special-functions/airy-functions
title: Airy functions
summary: Solutions of the equation y'' = x y, describing behavior near a turning point.
prerequisites: [differential-equations/ordinary-differential-equations/second-order-linear-odes]
tags: [airy, turning-point, wkb]
aliases: [funzioni di Airy]
references:
  - title: "Airy function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Airy_function"
    license: "CC-BY-SA-4.0"
    note: "Origin of the name in Airy's work on optics, the relation to Bessel functions, and the triangular potential well."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Throw a ball upwards and it slows, stops and turns back. A quantum particle, or a light wave, cannot stop so sharply: near the turning point it oscillates more and more slowly, reaches a last broad hump, and then fades into the region where a classical particle cannot go. **Airy functions** describe this passage from oscillation to decay. They solve the simplest linear second-order equation whose coefficient changes sign, $y''=xy$, and because almost any smooth change looks like a straight line when seen closely, the same two functions appear near nearly every turning point in physics. They are named after George Airy, who met them in the 1830s while studying the light near a rainbow.

## The equation and why it is universal

The **Airy equation** is

$$
y''(x)=x\,y(x),
$$

with $x$ dimensionless. For $x<0$ the curvature has the sign opposite to $y$, so the solution bends back towards the axis and oscillates. For $x>0$ the curvature has the same sign as $y$, and the solution grows or decays without oscillating.

Now take a general equation $\psi''(z)=q(z)\,\psi(z)$, with $z$ a length and $q$ in $\mathrm{m^{-2}}$, where $q$ passes through zero at $z_0$ with slope $q'(z_0)>0$. Close to $z_0$, $q\approx q'(z_0)(z-z_0)$. Define a length $\ell=q'(z_0)^{-1/3}$ and set $x=(z-z_0)/\ell$. Then $\dd^2/\dd z^2=\ell^{-2}\dd^2/\dd x^2$, and

$$
\frac{\dd^2\psi}{\dd x^2}=\ell^2\cdot q'(z_0)\,\ell x\,\psi=x\,\psi .
$$

All details of the problem have been absorbed into one length. As $q'$ is in $\mathrm{m^{-3}}$, $\ell$ is indeed in metres.

## Two solutions: series and integral

**Series.** The equation has no singular point, so try $y=\sum_na_nx^n$. Equating the coefficients of $x^{n+1}$ gives $(n+3)(n+2)\,a_{n+3}=a_n$, and $a_2=0$. Two independent series result, one starting from $a_0$ and one from $a_1$:

$$
f(x)=1+\frac{x^3}{6}+\frac{x^6}{180}+\cdots,\qquad g(x)=x+\frac{x^4}{12}+\frac{x^7}{504}+\cdots .
$$

They converge for all $x$. Both grow for $x\to+\infty$, but one combination, unique up to a factor, decays. It is called $\mathrm{Ai}$.

**Integral.** To find it, look for a superposition of waves, $y(x)=\int_{-\infty}^\infty G(k)\,e^{ikx}\,\dd k$, as in a [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md). Then $y''$ corresponds to $-k^2G$ and, after an integration by parts, $xy$ corresponds to $iG'$. The equation becomes first-order, $G'=ik^2G$, with solution $G=C\,e^{ik^3/3}$. Taking $C=1/2\pi$ and combining $k$ with $-k$,

$$
\mathrm{Ai}(x)=\frac1\pi\int_0^\infty\cos\!\left(\frac{t^3}3+xt\right)\dd t .
$$

At $x=0$ the substitution $u=t^3/3$ gives a standard integral, and with the [gamma function](gamma-and-beta-functions.md)

$$
\mathrm{Ai}(0)=\frac1{3^{2/3}\,\Gamma(2/3)}=0.35503,\qquad \mathrm{Ai}'(0)=-\frac1{3^{1/3}\,\Gamma(1/3)}=-0.25882 .
$$

So $\mathrm{Ai}=c_1f-c_2g$, where $c_1=0.35503$ and $c_2=0.25882$. The second standard solution is $\mathrm{Bi}=\sqrt3\,(c_1f+c_2g)$, which grows for $x>0$. The factor $\sqrt3$ is chosen so that, for $x\to-\infty$, $\mathrm{Bi}$ oscillates with the same amplitude as $\mathrm{Ai}$, a quarter of a cycle out of step.

## Far from the turning point

Write $y=e^{S}$. The equation becomes $S''+S'^2=x$. For large positive $x$ the first guess is $S'=\pm\sqrt x$. Correct it with $S'=\pm\sqrt x+\sigma$, where $\sigma$ is small: $\pm\frac1{2\sqrt x}\pm2\sqrt x\,\sigma\approx0$, so $\sigma=-\frac1{4x}$ in both cases. Integrating, $S=\pm\frac23x^{3/2}-\frac14\ln x$. With $\zeta=\frac23|x|^{3/2}$, with the constant of $\mathrm{Ai}$ taken from the integral formula and that of $\mathrm{Bi}$ quoted without proof,

$$
\mathrm{Ai}(x)\simeq\frac{e^{-\zeta}}{2\sqrt\pi\,x^{1/4}},\qquad \mathrm{Bi}(x)\simeq\frac{e^{\zeta}}{\sqrt\pi\,x^{1/4}}\qquad(x\to+\infty).
$$

On the other side the phase $t^3/3-|x|t$ of the integral is stationary at $t=\sqrt{|x|}$, where it equals $-\zeta$ and has second derivative $2\sqrt{|x|}$. The [stationary-phase method](../../analysis/complex-analysis/saddle-point-and-stationary-phase-methods.md) then gives

$$
\mathrm{Ai}(x)\simeq\frac{\sin(\zeta+\pi/4)}{\sqrt\pi\,|x|^{1/4}}\qquad(x\to-\infty).
$$

The local wave number is $\sqrt{|x|}$, so the oscillations crowd together to the left while their amplitude slowly falls, as the left panel of the figure shows. The formulas are good surprisingly early. At $x=2$ the decaying form gives $0.0360$ against the true $0.0349$; at $x=-5$ the oscillating one gives $0.3497$ against $0.3508$. Both diverge at $x=0$, where the true function is smooth.

Setting the sine to zero at $\zeta+\frac\pi4=n\pi$ estimates the zeros $a_n$ of $\mathrm{Ai}$, all negative:

$$
a_n\approx-\left[\frac{3\pi(4n-1)}8\right]^{2/3}=-2.320,\ -4.082,\ -5.517,\dots
$$

The exact values are $-2.338$, $-4.088$ and $-5.521$.

![Left: Ai (solid) decays to the right of x = 0 and oscillates to the left; Bi (dashed) grows on the right. Circles mark the large-argument forms of Ai, which are accurate except close to the origin. Right: the first three states of a neutron above a horizontal mirror, drawn at their energies. Each is the same Ai curve, shifted so that one of its zeros lies on the mirror; it decays beyond the line mgz, the classical turning point.](../../../figures/differential-equations/special-functions/airy-functions-and-bouncing-neutron.svg)

## Worked example: a value from the series

At $x=1$ the terms fall quickly: $f(1)=1+0.166667+0.005556+0.000077+\dots=1.17230$ and $g(1)=1+0.083333+0.001984+0.000022+\dots=1.08534$. Hence

$$
\mathrm{Ai}(1)=0.35503\times1.17230-0.25882\times1.08534=0.41620-0.28091=0.1353 .
$$

For large positive $x$ this recipe is a trap: two huge numbers nearly cancel, and the [rounding errors](../../numerical-analysis/core-algorithms/rounding-errors.md) swamp the tiny result. The asymptotic form should be used instead.

## Worked example: a neutron on a mirror

A very slow neutron, $m=1.675\times10^{-27}\unit{kg}$, falls in gravity onto a flat mirror at $z=0$ that reflects it perfectly. Above the mirror

$$
-\frac{\hbar^2}{2m}\psi''+mgz\,\psi=E\psi\quad\Rightarrow\quad\psi''=\frac{2m^2g}{\hbar^2}\left(z-\frac E{mg}\right)\psi .
$$

The slope is $2m^2g/\hbar^2$, so $\ell=\big(\hbar^2/2m^2g\big)^{1/3}=5.87\unit{\mu m}$. The solution must vanish at great height, which excludes $\mathrm{Bi}$, so $\psi\propto\mathrm{Ai}\big((z-h)/\ell\big)$, where $h=E/(mg)$ is the classical turning height. The mirror demands $\psi(0)=0$, hence $-h/\ell=a_n$:

$$
E_n=-a_n\,mg\ell,\qquad mg\ell=0.602\unit{peV}.
$$

The lowest energies are $1.41$, $2.46$ and $3.32\unit{peV}$ ($1\unit{peV}=10^{-12}\unit{eV}$), with turning heights $13.7$, $24.0$ and $32.4\unit{\mu m}$ (right panel of the figure). Quantum states of this kind have been observed with ultracold neutrons: gravity and the mirror together quantise the bounce.

The differences between levels can be probed by shaking the mirror. The step from the first to the second state, $1.05\unit{peV}$, corresponds to a frequency $(E_2-E_1)/(2\pi\hbar)=255\unit{Hz}$, in the range of audible sound.

## A check: the Wronskian

The equation $y''=xy$ has no first-derivative term, so the [Wronskian](../ordinary-differential-equations/wronskian.md) $W=\mathrm{Ai}\,\mathrm{Bi}'-\mathrm{Ai}'\,\mathrm{Bi}$ is the same at every $x$. At the origin the values above give $W=2\sqrt3\,c_1c_2=0.3183$. For large $x$ the asymptotic forms give, using $\mathrm{Ai}'\simeq-\sqrt x\,\mathrm{Ai}$ and $\mathrm{Bi}'\simeq\sqrt x\,\mathrm{Bi}$,

$$
W\simeq2\sqrt x\,\mathrm{Ai}\,\mathrm{Bi}=2\sqrt x\cdot\frac1{2\pi\sqrt x}=\frac1\pi=0.3183 .
$$

The two agree, which tests the constants at both ends at once. Since $W\ne0$, the functions are independent and every solution is a combination of them.

## Common mistakes

- **Dropping $\mathrm{Bi}$ by habit.** It is excluded only if the region extends to $x\to+\infty$. For tunnelling through a barrier of finite width both functions are needed.
- **Getting the direction wrong.** If $q$ decreases through zero, the oscillations are on the other side: use $\mathrm{Ai}(-x)$.
- **Using the far forms near the turning point.** Within a distance of about $\ell$ only the full function is reliable.
- **Trusting the linear approximation far away.** Where $q$ curves appreciably, an Airy function is no longer a solution. It must be joined to another description.

## Connections

That joining is the heart of the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md), where the two far forms of $\mathrm{Ai}$ give the connection formulas. The equation is a [second-order linear equation](../ordinary-differential-equations/second-order-linear-odes.md), and its solutions can also be written with [Bessel functions](bessel-functions.md) of order $\pm\frac13$. In optics $\mathrm{Ai}^2$ gives the intensity across a caustic, the bright edge where rays pile up, such as the main bow of a rainbow and the fainter arcs beside it. In solids and atoms Airy functions describe electrons in a uniform electric field.
