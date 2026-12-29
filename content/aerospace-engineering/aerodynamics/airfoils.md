---
id: aerospace-engineering/aerodynamics/airfoils
title: Airfoils
summary: Lift, drag and moment coefficients of wing sections, angle of attack, circulation, the Kutta condition and stall.
prerequisites: [fluid-dynamics/ideal-fluids/potential-flow, fluid-dynamics/viscous-fluids/lift-and-drag]
tags: [airfoil, lift, circulation, stall, aerodynamics]
aliases: [profili alari, profilo alare, condizione di Kutta]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Airfoil
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Airfoil
    license: CC-BY-SA-4.0
    note: "Checked: chord and mean camber line, aerodynamic centre at the quarter chord in 2D inviscid flow, and typical stall angles of 10 to 15 degrees."
---

Cut a wing with a plane parallel to the flight direction. The outline of the cut is an **airfoil**: rounded at the front, sharp at the back. Its purpose is to turn the air slightly downwards while disturbing it as little as possible, so that it produces a large force across the stream (lift) and a small one along it (drag). The sharp rear edge does the essential work. Air cannot whip round it from the lower to the upper surface, so it leaves smoothly, and this requirement decides how much lift the section makes.

## Geometry and coefficients

The **chord line** is the straight line from the leading edge to the trailing edge, and its length $c$ is the chord. The **mean camber line** lies midway between the upper and lower surfaces. If it coincides with the chord line, the section is symmetric; otherwise it has **camber**. The **angle of attack** $\alpha$ is the angle between the chord line and the free stream, positive with the nose up.

![A cambered airfoil at an angle of attack of 12 degrees. The angle $\alpha$ is measured between the free stream (dotted direction) and the chord line (dash-dotted). Lift is perpendicular to the free stream and drag parallel to it. The force arrows are not to scale.](../../../figures/aerospace-engineering/aerodynamics/airfoil-geometry.svg)

An airfoil is a two-dimensional idea, a slice of an infinitely long wing, so the forces are per unit span. [Lift](../../fluid-dynamics/viscous-fluids/lift-and-drag.md) $L'$ and drag $D'$ are in $\mathrm{N/m}$, and the pitching moment $M'$ is in $\mathrm{N}$ (newton metres per metre), positive nose-up. Dividing by the dynamic pressure $q = \tfrac12\rho V^2$ gives dimensionless coefficients:

$$
c_l = \frac{L'}{q\,c}, \qquad c_d = \frac{D'}{q\,c}, \qquad c_m = \frac{M'}{q\,c^2} .
$$

Here $\rho$ is the air density and $V$ the free-stream speed. For a given shape the coefficients depend on $\alpha$, on the [Reynolds number](../../fluid-dynamics/viscous-fluids/reynolds-number.md) and on the Mach number. The moment also depends on the point about which it is taken, which must always be stated; the usual choice is the point at $c/4$ behind the leading edge.

## Lift needs circulation

Outside the thin layers next to the surface the flow is close to a [potential flow](../../fluid-dynamics/ideal-fluids/potential-flow.md). The **circulation** $\Gamma = \oint \vec v\cdot\dd\vec\ell$ is taken here clockwise round the section, with the stream coming from the left. Positive $\Gamma$ then means faster air above and slower air below.

Start with a circular cylinder of radius $a$, for which the potential flow is known. On its surface the radial velocity is zero and the clockwise velocity at the polar angle $\theta$ is

$$
v = 2V\sin\theta + \kappa, \qquad \kappa = \frac{\Gamma}{2\pi a} .
$$

Bernoulli's principle gives $p = \text{const} - \tfrac12\rho v^2$. The pressure pushes inwards, so its upward component on the element $a\,\dd\theta$ is $-p\sin\theta\,a\,\dd\theta$ and

$$
L' = \tfrac12\rho a\int_0^{2\pi}(4V^2\sin^2\theta + 4V\kappa\sin\theta + \kappa^2)\sin\theta\,\dd\theta .
$$

The first and last terms integrate to zero, and $\int_0^{2\pi}\sin^2\theta\,\dd\theta = \pi$. Hence $L' = \tfrac12\rho a\cdot4\pi V\kappa = 2\pi\rho aV\kappa$, which is

$$
L' = \rho V\Gamma .
$$

This is the **Kutta-Joukowski theorem**. We derived it for the cylinder, but it holds for a section of any shape in steady, incompressible potential flow. Combined with the definition of $c_l$ it gives $\Gamma = \tfrac12Vc\,c_l$. Potential flow alone, however, allows any value of $\Gamma$.

## The Kutta condition

The upper panel of the next figure shows the flow with $\Gamma = 0$. Air from below turns round the sharp trailing edge, where the ideal speed would be infinite. In a real fluid the [boundary layer](../../fluid-dynamics/viscous-fluids/boundary-layer.md) cannot follow such a turn. When the motion starts, it separates at the edge and a starting vortex is shed downstream, leaving the opposite circulation round the airfoil. The process stops when the flow leaves the edge smoothly. The **Kutta condition** is this statement: *the circulation takes the value for which the velocity at the sharp trailing edge is finite*.

![Computed potential flow past another cambered airfoil at 10 degrees angle of attack. Top: with zero circulation the dividing streamline (thick) leaves from the upper surface, ahead of the trailing edge. Bottom: with the circulation fixed by the Kutta condition it leaves from the trailing edge, and the streamlines crowd together above the nose, where the air is faster.](../../../figures/aerospace-engineering/aerodynamics/kutta-condition.svg)

For a flat plate the condition can be worked out exactly. The conformal map $z = \zeta + a^2/\zeta$ sends the circle $\zeta = ae^{\mathrm{i}\phi}$ to $z = 2a\cos\phi$, a flat plate from $-2a$ to $2a$, so its chord is $c = 4a$. Far away $z \approx \zeta$, so the stream and the circulation are unchanged. Speeds on the plate are those on the circle divided by

$$
\left|\frac{\dd z}{\dd\zeta}\right| = \left|1 - \frac{a^2}{\zeta^2}\right| ,
$$

which is zero at the trailing edge, $\zeta = a$. The speed there can be finite only if the speed on the circle is zero at $\phi = 0$. With the stream inclined upwards by $\alpha$, the angle from the stream direction is $\theta = \phi - \alpha$, and at $\phi = 0$

$$
v = -2V\sin\alpha + \frac{\Gamma}{2\pi a} = 0 \quad\Rightarrow\quad \Gamma = 4\pi aV\sin\alpha = \pi cV\sin\alpha .
$$

Inserting this in $c_l = 2\Gamma/(Vc)$,

$$
c_l = 2\pi\sin\alpha \approx 2\pi\alpha \qquad (\alpha \text{ in radians}) .
$$

At $10^\circ$ the approximation is off by only $0.5\,\%$. The slope $2\pi$ per radian is $0.110$ per degree. Camber shifts the line without changing this ideal slope: $c_l \approx 2\pi(\alpha - \alpha_0)$, where $\alpha_0$ is the **zero-lift angle**, negative for ordinary positive camber. [Thin airfoil theory](thin-airfoil-theory.md) computes $\alpha_0$ from the camber line.

## Worked example

A section with $c = 1.2\unit{m}$ flies at $V = 60\unit{m/s}$ in sea-level air, $\rho = 1.225\unit{kg/m^3}$, at $\alpha = 5^\circ$. Suppose $\alpha_0 = -2^\circ$, $c_d = 0.008$ and $c_m = -0.05$ about the quarter chord.

- Dynamic pressure: $q = \tfrac12\cdot1.225\cdot60^2 = 2205\unit{Pa}$.
- Lift coefficient: $c_l = 2\pi\cdot7\pi/180 = 0.768$.
- Lift: $L' = 2205\cdot1.2\cdot0.768 = 2031\unit{N/m}$.
- Drag: $D' = 2205\cdot1.2\cdot0.008 = 21.2\unit{N/m}$, about $96$ times smaller than the lift.
- Circulation: $\Gamma = L'/(\rho V) = 27.6\unit{m^2/s}$.
- Moment: $M' = 2205\cdot1.2^2\cdot(-0.05) = -159\unit{N}$, nose-down.

Where does the resultant act? If the lift acts at a distance $x_\text{cp}$ from the leading edge, its moment about $c/4$ is $-L'(x_\text{cp} - c/4)$ for small angles. Setting this equal to $M'$ gives the **centre of pressure**

$$
\frac{x_\text{cp}}{c} = \frac14 - \frac{c_m}{c_l} = 0.25 + \frac{0.05}{0.768} = 0.315 .
$$

At $\alpha = 0$ the lift coefficient is $0.219$ and the centre of pressure moves back to $0.478$ of the chord. This wandering point is inconvenient. The moment about the quarter chord, in contrast, is nearly constant below stall: such a point is called the **aerodynamic centre**, and ideal thin-section theory puts it at $c/4$.

## Stall, limits and connections

As $\alpha$ grows, the pressure on the upper surface must rise more and more steeply from the suction peak near the nose to the trailing edge. The slow air of the boundary layer finally cannot advance against this rise, and it separates over a large part of the upper surface. The lift curve bends, reaches a maximum and falls, while the drag increases sharply. This is **stall**. For typical airfoils it occurs at about $10^\circ$ to $15^\circ$, depending on shape, Reynolds number and surface roughness.

- **Checks.** $\rho V\Gamma$ has units $\mathrm{(kg/m^3)(m/s)(m^2/s)} = \mathrm{N/m}$, a force per unit span. A flat plate at $\alpha = 0$ has $\Gamma = 0$ and no lift, as symmetry requires.
- **"The two air streams must meet again at the trailing edge."** Nothing requires this. In lifting flow the air passing above generally arrives first.
- **"Lift needs a curved upper surface."** The flat plate above has lift. Camber and thickness improve the section, mainly by delaying separation and reducing drag.
- **Degrees in $2\pi\alpha$.** The formula needs radians.
- **Stall depends on angle.** A wing can stall at high speed if $\alpha$ is too large, for example in a sharp pull-up.
- **What potential flow misses.** It predicts zero drag for a section. Friction and the pressure drag of the boundary layer supply $c_d$, and the formula for $c_l$ fails near stall.

A real wing has ends, which reduce the lift slope and add drag: see [finite wings and induced drag](finite-wings-and-induced-drag.md). Delaying stall for take-off and landing is the subject of [high-lift devices](high-lift-devices.md), and coefficients are measured in [wind tunnels](wind-tunnels.md). Blade sections of [propellers](../flight-mechanics/propellers.md) are airfoils too.
