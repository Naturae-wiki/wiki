---
id: fluid-dynamics/compressible-flow/shock-waves
title: Shock waves
summary: "Thin surfaces across which pressure, density and velocity of a flow jump almost discontinuously."
prerequisites: [fluid-dynamics/ideal-fluids/sound-waves, fluid-dynamics/viscous-fluids/navier-stokes-equations]
tags: [fluid-dynamics, shock-waves, compressible-flow, mach-number, entropy]
aliases: [onde d'urto, onda d'urto]
references:
  - title: "Shock wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Shock_wave"
    license: "CC-BY-SA-4.0"
    note: "Steepening into a vertical front, entropy increase, normal, oblique and bow shocks, decay into ordinary sound. Formulas not compared."
  - title: "Rankine–Hugoniot conditions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rankine%E2%80%93Hugoniot_conditions"
    license: "CC-BY-SA-4.0"
    note: "Jump conditions from conservation of mass, momentum and energy; greatest density ratio 6 for a diatomic gas, exceeded with real-gas effects. Formulas not compared."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The crack of a whip, the boom of a supersonic aircraft and the blast of an explosion have something in common. The air does not swell gradually to a higher pressure, as in ordinary sound. It jumps. In a layer thinner than a hair, pressure, density, temperature and velocity pass from one set of values to another. Such a moving jump is a shock wave. It arises whenever a gas is asked to change faster than its own signals, travelling at the speed of sound, can prepare it.

## The idea in words

Sound is a messenger. When a body moves slowly through air, pressure waves run ahead of it and the air makes way. If the body is faster than sound, no message can get ahead. The air in front knows nothing until the body, or rather the compression it pushes along, is upon it. The change then has to happen all at once.

Shocks also form without any supersonic body. A strong wave makes its own: its compressed parts travel faster than the rest, catch up with what is ahead of them, and pile up into a front.

## Why compression waves steepen

Consider a plane wave that runs towards positive $x$ into a gas at rest with speed of sound $c_1$. Let $v$ be the velocity of the gas, and neglect friction and heat conduction for the moment. A small disturbance travels at the *local* speed of sound $c$ relative to gas that itself moves at $v$, that is at $v + c$ relative to the ground.

For small steps, the theory of [sound waves](../ideal-fluids/sound-waves.md) gives $\dd v = c\,\dd\rho/\rho$ in a wave that runs forwards. In an ideal gas at constant entropy $p \propto \rho^\gamma$, with $\gamma$ the ratio of the heat capacities, so $c^2 = \gamma p/\rho \propto \rho^{\gamma-1}$. Hence

$$
\frac{\dd c}{c} = \frac{\gamma - 1}{2}\frac{\dd\rho}{\rho} \quad\Rightarrow\quad \dd c = \frac{\gamma - 1}{2}\,\dd v \quad\Rightarrow\quad c = c_1 + \frac{\gamma - 1}{2}\,v .
$$

The part of the wave where the gas moves at $v$ therefore advances at

$$
v + c = c_1 + \beta v,\qquad \beta = \frac{\gamma + 1}{2},
$$

with $\beta = 1.2$ for air. More strongly compressed parts are faster. Two points of the front at distance $\Delta x$, whose velocities differ by $\Delta v$, meet after a time $\Delta x/(\beta\Delta v)$. The front becomes vertical first where the profile is steepest, at

$$
t_\text{s} = \frac{1}{\beta\,|\partial v/\partial x|_\text{max}},
$$

where the maximum is taken over the part of the initial profile in which $v$ falls in the direction of travel. In air, a front in which $v$ falls by $5\unit{m/s}$ evenly over $1\unit{m}$ becomes vertical after $1/(1.2\times5)\unit{s} = 0.17\unit{s}$, having travelled about $57\unit{m}$. A rarefaction does the opposite: its front spreads out and never becomes a shock.

![Left: a pulse of compression followed at the speed of sound of the undisturbed gas. The crest gains on the foot until the front is vertical. Later the solution without friction would fold over (dotted), which is impossible; a shock takes its place. Right: a piston moves at speed V into a tube of gas and drives a shock at speed W, here at Mach 2. The lines are layers of gas that were equally spaced. Behind the shock the gas is compressed 2.67 times and moves with the piston](../../../figures/fluid-dynamics/compressible-flow/shock-formation-and-piston.svg)

## The speed of a shock

After $t_\text{s}$ the smooth equations would give three velocities at the same point. Instead a jump forms. Although the inside of the jump is complicated, mass, momentum and energy are still conserved, and that is enough to find its speed.

A piston is suddenly pushed at constant speed $V$ into a long tube with ideal gas at rest at pressure $p_1$ and density $\rho_1$. A shock runs ahead at speed $W$. Between piston and shock the gas is uniform, with $p_2$ and $\rho_2$, and moves with the piston. Friction at the walls and heat loss are neglected. In a time $\dd t$, per unit area of the tube, the shock takes in the mass $\rho_1W\,\dd t$ and leaves it in a length $(W - V)\,\dd t$.

- **Mass:** $\rho_2(W - V) = \rho_1W$.
- **Momentum:** the mass gains velocity $V$ from the difference of pressure, so $p_2 - p_1 = \rho_1WV$.
- **Energy:** the work of the piston becomes internal and kinetic energy, $p_2V = \rho_1W\left(e_2 - e_1 + \tfrac12V^2\right)$, where $e = \dfrac{p}{(\gamma - 1)\rho}$ is the internal energy per unit mass.

From the first two,

$$
\frac{p_2}{\rho_2} = \frac{(p_1 + \rho_1WV)(W - V)}{\rho_1W} = \frac{p_1}{\rho_1}\left(1 - \frac VW\right) + V(W - V).
$$

Divide the energy equation by $\rho_1WV$ and insert this:

$$
\frac{p_1}{\rho_1W} + V = \frac{1}{\gamma - 1}\left(-\frac{p_1}{\rho_1W} + W - V\right) + \frac V2 .
$$

Multiply by $(\gamma - 1)W$, collect the terms, and use $c_1^2 = \gamma p_1/\rho_1$:

$$
W^2 - \beta VW - c_1^2 = 0 \quad\Rightarrow\quad W = \frac{\beta V}{2} + \sqrt{\left(\frac{\beta V}{2}\right)^2 + c_1^2} .
$$

This contains the main properties of shocks.

- **A shock is always supersonic with respect to the gas ahead:** $W > c_1$ for every $V > 0$. Its strength is measured by the **Mach number** $M_1 = W/c_1$.
- **A weak shock** has $W \approx c_1 + \tfrac12\beta V$, the average of the speed $c_1$ of sound ahead and the speed $c_1 + \beta V$ of small waves behind. Waves from behind catch up with it, and it catches up with those in front: this is what keeps it sharp. In its own frame the gas enters faster than sound and leaves slower than sound.
- **A very strong shock**, $V \gg c_1$, has $W \approx \beta V$. The density ratio is then $W/(W - V) = (\gamma + 1)/(\gamma - 1)$, that is $6$ for $\gamma = 1.4$. A single shock cannot compress such a gas further, however strong it is, while pressure and temperature have no limit.

## Inside the front

What stops the steepening? As the profile gets steeper, the viscous and conductive terms of the [Navier-Stokes equations](../viscous-fluids/navier-stokes-equations.md), which contain second derivatives, grow faster than the others. The shock settles at the thickness where the two effects balance.

For a *weak* shock we can estimate it. Relative to the front, which moves at $c_1 + \tfrac12\beta V$, the part with velocity $v$ advances at $\beta v - \tfrac12\beta V$. We model friction and conduction together as a diffusion of $v$ with coefficient $D$, of the order of the kinematic viscosity. A steady profile then obeys

$$
\left(\beta v - \tfrac12\beta V\right)\frac{\dd v}{\dd x} = D\,\frac{\dd^2v}{\dd x^2} .
$$

Integrate once, with $v$ and $\dd v/\dd x$ tending to zero ahead: $D\,\dd v/\dd x = -\tfrac12\beta v(V - v)$. The solution is

$$
v = \frac{V}{1 + e^{\,\beta Vx/2D}},
$$

and it falls from $90$ to $10$ per cent of $V$ over a distance $4\ln9\,D/(\beta V) \approx 8.8\,D/(\beta V)$. In air $D$ is about $2\times10^{-5}\unit{m^2/s}$. For $V = 5\unit{m/s}$ the thickness is about $0.03\unit{mm}$. For $V = 100\unit{m/s}$ it would be of order $1\unit{\mu m}$, no more than some tens of molecular mean free paths. For stronger shocks the thickness becomes a few mean free paths. A continuous description of the *inside* is then no longer reliable, but the conservation laws across the front still are.

**Entropy grows.** Friction and conduction inside the front are irreversible, so the entropy of the gas increases as it crosses. The amount does *not* depend on the viscosity: conservation laws fix the final state, and a smaller viscosity only makes the front thinner. The reverse jump, from dense to rarefied gas, would also satisfy the three conservation laws, but it would lower the entropy. The second law forbids it. For weak shocks in an ideal gas the entropy jump is proportional to the *cube* of the pressure jump, and for this reason weak ones are nearly the same as sound.

## Worked example

A piston starts suddenly at $V = 100\unit{m/s}$ into air with $c_1 = 343\unit{m/s}$, $\rho_1 = 1.20\unit{kg/m^3}$ and $T_1 = 293\unit{K}$. For consistency $p_1 = \rho_1c_1^2/\gamma = 1.008\times10^5\unit{Pa}$. Then $\tfrac12\beta V = 60\unit{m/s}$ and

$$
W = 60\unit{m/s} + \sqrt{60^2 + 343^2}\unit{m/s} = 408\unit{m/s},\qquad M_1 = 1.19 .
$$

The density grows by the factor $W/(W - V) = 1.32$. The pressure rises by $\rho_1WV = 49\unit{kPa}$, a factor $1.49$. From $T \propto p/\rho$ the temperature becomes $329\unit{K}$. A slow, reversible compression to the same pressure would give $328\unit{K}$: the difference is the mark of irreversibility, still small.

At $V = 400\unit{m/s}$ the shock moves at $659\unit{m/s}$, $M_1 = 1.92$, and the pressure rises $4.1$ times. The gas now reaches $476\unit{K}$, against $440\unit{K}$ for the reversible process.

## Where shocks stand

In steady supersonic flow past a body a shock can stand still with respect to it. If its surface is perpendicular to the stream it is called a **normal** shock; if it is inclined, an **oblique** one. Only the velocity component perpendicular to the front changes, so the flow behind an oblique shock may remain supersonic. In front of a blunt body the shock stands off at some distance and curves round it: this is a **bow shock**.

## Checks

- **Dimensions.** $\rho WV$ is in $\mathrm{(kg/m^3)(m/s)^2 = Pa}$; $D/V$ is in $\mathrm{m}$.
- **Piston at rest.** As $V \to 0$, $W \to c_1$ and $p_2 - p_1 \to \rho_1c_1V$, the relation for sound.
- **Incompressible limit.** As $c_1 \to \infty$, $W \to \infty$: the whole column moves at once.

## Common mistakes and limits

- **Applying $p/\rho^\gamma = \text{constant}$ across a shock.** It holds before and after for each parcel, with different constants, but not through the front.
- **Thinking that the boom is made only when an aircraft "breaks" the sound barrier.** The shock travels with the aircraft as long as it flies faster than sound.
- **Taking the gas behind a shock for a gust that moves at $W$.** It moves at $V < W$.
- **Using constant $\gamma$ for very strong shocks.** At thousands of kelvins molecules vibrate, dissociate and ionize, and the compression can exceed the limit found above.
- **Assuming that a blast keeps its speed.** Without a piston to feed it, a shock weakens as it spreads and ends as sound.

## Connections

The page takes [sound waves](../ideal-fluids/sound-waves.md) beyond small amplitudes; the same steepening in acoustics is treated in [nonlinear acoustics](../../acoustics/acoustics/nonlinear-acoustics.md). The three conservation laws, written in the frame of the front for any fluid, are the *Rankine-Hugoniot relations*, which give the jumps as functions of $M_1$ and are the basis of *supersonic flow*. In astrophysics shocks heat the gas around exploding stars.
