---
id: aerospace-engineering/aerodynamics/thin-airfoil-theory
title: Thin airfoil theory
summary: Replacing a wing section by a sheet of vortices, the lift slope of 2 pi per radian, and the effect of camber.
prerequisites: [aerospace-engineering/aerodynamics/airfoils, fluid-dynamics/ideal-fluids/vorticity]
tags: [airfoil, vortex-sheet, camber, lift, aerodynamics]
aliases: [teoria dei profili sottili, teoria del profilo sottile]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Airfoil
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Airfoil
    license: CC-BY-SA-4.0
    note: "Checked: the assumptions (zero thickness, small camber, inviscid incompressible flow), aerodynamic centre at the quarter chord, moving centre of pressure, and that stall is not included."
---

Most wing sections are thin and only slightly curved, so they disturb the air only a little. This suggests a bold simplification: forget the thickness and keep only the curved line in the middle of the section. The line must do two things. It must carry lift, which means that the air above it is faster than the air below, and it must not let air through. A row of tiny vortices laid along the line can do both. Finding how strong each vortex must be is the whole of **thin airfoil theory**. The answer is simple enough to use by hand: the lift grows by $2\pi$ per radian of angle of attack, and camber adds a constant.

## The vortex sheet and the condition it must satisfy

The section has chord $c$ in $\mathrm{m}$, and $x$ runs from the leading edge, $x = 0$, to the trailing edge, $x = c$. The camber line has height $z(x)$ above the chord. The stream has speed $V$ in $\mathrm{m/s}$ and meets the chord at the angle of attack $\alpha$ in radians. We assume steady, incompressible flow without viscosity, and that $\alpha$ and the slope $\dd z/\dd x$ are small.

A **vortex sheet** is a surface across which the tangential velocity jumps (see [vorticity](../../fluid-dynamics/ideal-fluids/vorticity.md)). Its strength $\gamma(x)$, in $\mathrm{m/s}$, is the circulation per unit length. As on the page about [airfoils](airfoils.md), we count clockwise circulation as positive, with the stream coming from the left. By symmetry the sheet adds $\gamma/2$ to the speed just above it and subtracts $\gamma/2$ just below. The total circulation and the lift per unit span are

$$
\Gamma = \int_0^c\gamma\,\dd x, \qquad L' = \rho V\Gamma .
$$

![Top: a cambered line replaced by clockwise vortices, with camber and angle enlarged. Bottom: the sheet strength for a parabolic camber line of 2 per cent at an angle of attack of 4 degrees. The part due to the angle of attack is concentrated at the nose; the part due to camber is symmetric about mid-chord.](../../../figures/aerospace-engineering/aerodynamics/thin-airfoil-vortex-sheet.svg)

Since the curvature is small, the vortices are placed on the chord itself. The element $\gamma(\xi)\,\dd\xi$ at $\xi$ is a vortex that produces the speed $\gamma\,\dd\xi/(2\pi|x - \xi|)$ at $x$. Being clockwise, it pushes air down at points behind it, $x > \xi$, and up at points ahead of it. The stream, seen from the camber line, has an upward normal component $V\sin(\alpha - \dd z/\dd x) \approx V(\alpha - \dd z/\dd x)$. No air may cross the line, so the two must cancel:

$$
\frac{1}{2\pi}\int_0^c\frac{\gamma(\xi)}{x - \xi}\,\dd\xi = V\left(\alpha - \frac{\dd z}{\dd x}\right) .
$$

The integral is a principal value. This is the fundamental equation of the theory. The **Kutta condition** adds $\gamma(c) = 0$: at the trailing edge the speeds above and below are equal.

## Solving the equation

Replace the positions by angles, $\xi = \tfrac c2(1 - \cos\theta)$ and $x = \tfrac c2(1 - \cos\theta_0)$, with $0 \le \theta \le \pi$ from nose to tail. Then $\dd\xi = \tfrac c2\sin\theta\,\dd\theta$ and $x - \xi = \tfrac c2(\cos\theta - \cos\theta_0)$. Try

$$
\gamma(\theta) = 2V\left(A_0\,\frac{1 + \cos\theta}{\sin\theta} + \sum_{n=1}^\infty A_n\sin n\theta\right) ,
$$

where the $A_n$ are pure numbers. Every term vanishes at $\theta = \pi$, so the Kutta condition holds. The first term grows without limit at the nose, where air must turn round an edge of zero thickness.

We need one standard result, the Glauert integral:

$$
\int_0^\pi\frac{\cos n\theta}{\cos\theta - \cos\theta_0}\,\dd\theta = \pi\,\frac{\sin n\theta_0}{\sin\theta_0} .
$$

- **The $A_0$ term.** The left side becomes $\dfrac{VA_0}{\pi}\displaystyle\int_0^\pi\frac{1 + \cos\theta}{\cos\theta - \cos\theta_0}\,\dd\theta = \frac{VA_0}{\pi}(0 + \pi) = VA_0$.
- **The $A_n$ terms.** With $\sin n\theta\sin\theta = \tfrac12[\cos(n-1)\theta - \cos(n+1)\theta]$ the integral gives $\tfrac12VA_n[\sin(n-1)\theta_0 - \sin(n+1)\theta_0]/\sin\theta_0 = -VA_n\cos n\theta_0$.

The equation is now $A_0 - \sum A_n\cos n\theta_0 = \alpha - \dd z/\dd x$, or

$$
\frac{\dd z}{\dd x} = (\alpha - A_0) + \sum_{n=1}^\infty A_n\cos n\theta_0 .
$$

This is the cosine [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) of the camber slope. Its coefficients follow at once:

$$
A_0 = \alpha - \frac1\pi\int_0^\pi\frac{\dd z}{\dd x}\,\dd\theta, \qquad A_n = \frac2\pi\int_0^\pi\frac{\dd z}{\dd x}\cos n\theta\,\dd\theta .
$$

The angle of attack enters only $A_0$. All the other coefficients depend on the camber line alone.

## Lift and moment

**Lift.** Integrating the series, with $\int_0^\pi(1 + \cos\theta)\,\dd\theta = \pi$ and $\int_0^\pi\sin n\theta\sin\theta\,\dd\theta = \pi/2$ for $n = 1$ and zero for other $n$, gives $\Gamma = \pi cV(A_0 + \tfrac12A_1)$. Hence $c_l = 2\Gamma/(Vc)$ is

$$
c_l = 2\pi\left(A_0 + \tfrac12A_1\right) = 2\pi(\alpha - \alpha_0), \qquad
\alpha_0 = \frac1\pi\int_0^\pi\frac{\dd z}{\dd x}\,(1 - \cos\theta)\,\dd\theta .
$$

The slope is $2\pi$ per radian, about $0.110$ per degree, *whatever the camber*. The camber fixes only the zero-lift angle $\alpha_0$. The weight $1 - \cos\theta$ is largest at the tail, so the slope of the camber line near the trailing edge matters most. This is why flaps and ailerons sit there.

**Moment.** The moment about the leading edge, positive nose-up, is $-\rho V\int\gamma\,x\,\dd x$. The same integrals, with $\int_0^\pi\sin n\theta\sin\theta\cos\theta\,\dd\theta = \pi/4$ for $n = 2$ and zero otherwise, give $c_{m,\text{LE}} = -\tfrac\pi2(A_0 + A_1 - \tfrac12A_2)$. Moving the reference point to $c/4$ adds $c_l/4 = \tfrac\pi2(A_0 + \tfrac12A_1)$:

$$
c_{m,c/4} = -\frac\pi4\,(A_1 - A_2) .
$$

This contains no $\alpha$. In this theory the quarter-chord point is therefore exactly the **aerodynamic centre**, for every camber line.

## Worked example: parabolic camber

Let $z = 4hx(c - x)/c^2$, an arc of greatest height $h$ at mid-chord. Its slope is $\dd z/\dd x = 4(h/c)(1 - 2x/c) = 4(h/c)\cos\theta$. It has a single cosine term, so $A_0 = \alpha$, $A_1 = 4h/c$ and $A_2 = 0$. Then

$$
\alpha_0 = -\frac{2h}{c}, \qquad c_{m,c/4} = -\frac{\pi h}{c} .
$$

Take $h/c = 0.02$, $c = 1.2\unit{m}$, $V = 60\unit{m/s}$, $\rho = 1.225\unit{kg/m^3}$ and $\alpha = 4^\circ = 0.0698\unit{rad}$. The dynamic pressure is $q = 2205\unit{Pa}$.

- Zero-lift angle: $\alpha_0 = -0.04\unit{rad} = -2.29^\circ$.
- Lift coefficient: $c_l = 2\pi(0.0698 + 0.04) = 0.690$. A flat plate at the same angle has $0.439$, so camber supplies $36\,\%$ of the lift.
- Lift: $L' = 2205\cdot1.2\cdot0.690 = 1826\unit{N/m}$, with circulation $\Gamma = 24.8\unit{m^2/s}$.
- Moment: $c_{m,c/4} = -0.0628$, nose-down, or $M' = -2205\cdot1.2^2\cdot0.0628 = -200\unit{N}$ (newton metres per metre).
- Centre of pressure: $0.25 + 0.0628/0.690 = 0.341$ of the chord. At $\alpha = 0$ it is at $0.50$, as the symmetric loading requires.

The pressure difference across the line is $\rho V\gamma$, because the two speeds are $V \pm \gamma/2$ and Bernoulli's law gives $\tfrac12\rho[(V + \gamma/2)^2 - (V - \gamma/2)^2]$. At mid-chord $\gamma/V = 0.300$, so it is $1.3\unit{kPa}$.

## Checks, mistakes and connections

- **Dimensions.** $\gamma$ is a speed, so $\gamma\,\dd x$ is in $\mathrm{m^2/s}$, a circulation. The $A_n$ have no dimension.
- **Flat plate.** With $\dd z/\dd x = 0$ we find $c_l = 2\pi\alpha$. The exact value $2\pi\sin\alpha$ found by conformal mapping agrees for small angles.
- **Degrees.** The factor $2\pi$ needs $\alpha$ in radians.
- **"Camber increases the lift slope."** It shifts the line and leaves the slope unchanged.
- **Centre of pressure and aerodynamic centre.** The first moves with $\alpha$ if the section is cambered; the second does not. They coincide for a symmetric section.
- **The infinite speed at the nose.** It is a product of zero thickness. A rounded nose has a high but finite suction peak. Pressures near the nose are wrong, while the lift is still good.
- **What is missing.** Without viscosity there is no friction drag and no stall. The theory fails when the flow separates, and it needs a correction when the Mach number is no longer small.

The result is the section law used in [finite wings and induced drag](finite-wings-and-induced-drag.md), where downwash reduces the effective angle. A deflected flap is a kinked camber line, treated in [stall and high-lift devices](high-lift-devices.md). Compressibility divides the coefficients by a common factor, derived in [transonic flight](transonic-flight.md).
