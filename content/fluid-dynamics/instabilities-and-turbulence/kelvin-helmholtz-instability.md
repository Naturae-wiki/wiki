---
id: fluid-dynamics/instabilities-and-turbulence/kelvin-helmholtz-instability
title: Kelvin-Helmholtz instability
summary: "The growth of waves at the interface between fluid layers in relative shear motion."
prerequisites: [fluid-dynamics/ideal-fluids/vorticity, fluid-dynamics/viscous-fluids/navier-stokes-equations]
tags: [fluid-dynamics, instability, shear-flow, vorticity, waves]
aliases: [instabilità di Kelvin-Helmholtz]
references:
  - title: "Kelvin–Helmholtz instability"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kelvin%E2%80%93Helmholtz_instability"
    license: "CC-BY-SA-4.0"
    note: "Velocity shear as cause; surface tension stabilizes short waves up to a threshold velocity; seen in cloud layers. Formulas and growth rates not checked."
  - title: "Richardson number"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Richardson_number"
    license: "CC-BY-SA-4.0"
    note: "Ri < 1/4 as a necessary condition for shear to overcome stratification."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Now and then a layer of cloud arranges itself into a row of curling breakers, like a child's drawing of the sea. No beach is involved. Two layers of air are sliding over each other at different speeds, and the surface between them has rolled up. A smooth sliding motion is a perfectly good solution of the equations of fluid motion, but it is not a stable one: a slight ripple on the interface is enough to destroy it.

## The idea in words

Look at two streams from a frame in which the upper moves to the right and the lower to the left at equal speeds. Suppose that the interface has a small bump upwards. The upper stream is squeezed as it passes over the bump and goes faster; the lower one has more room there and goes slower. Bernoulli's equation then says that pressure falls above the bump and rises below it. The difference pushes the bump further up. In a hollow everything is reversed, and the hollow is pushed down. The ripple feeds itself with the kinetic energy of the streams.

The same story can be told with vorticity. The interface is a [vortex sheet](../ideal-fluids/vorticity.md), a row of small vortices all turning the same way. While the row is straight, each one is pushed up by its neighbours on one side as much as it is pushed down by those on the other. When the row is wavy, the vortices drift along it and gather at alternate crossing points. Each cluster winds the interface round itself.

## The model

Two fluids fill the space below and above the plane $z = 0$. Quantities with index 1 belong to the lower fluid and those with index 2 to the upper. The densities $\rho_1 \ge \rho_2$ are uniform, and the undisturbed velocities $U_1$ and $U_2$ are uniform and along $x$. We write $\Delta U = |U_2 - U_1|$, in $\mathrm{m/s}$. We assume that

- viscosity is negligible and the fluids are incompressible, so the [Euler equation](../ideal-fluids/euler-equation.md) holds in each;
- the layers are much deeper than the wavelength;
- nothing depends on $y$;
- the interface is sharp, with surface tension $\gamma$, in $\mathrm{N/m}$ (zero for two gases or for liquids that mix);
- the displacement $\zeta(x, t)$ of the interface is small compared with the wavelength, so that products of small quantities can be dropped. We look for disturbances that are irrotational within each layer.

## Derivation of the growth rate

**Inside each layer.** Let $w$ be the vertical velocity and $p'$ the change of pressure caused by the disturbance. In layer $j$, the linearized vertical Euler equation is

$$
\rho_j\left(\frac{\partial}{\partial t} + U_j\frac{\partial}{\partial x}\right)w = -\frac{\partial p'}{\partial z},
$$

with similar equations for the other components. Take the divergence of the vector equation. The left side vanishes because the disturbance has zero divergence, and so $\nabla^2p' = 0$. For a wave of wavenumber $k > 0$ and frequency $\omega$, everything is proportional to $e^{i(kx - \omega t)}$ (the real part is understood), and Laplace's equation gives $\partial^2p'/\partial z^2 = k^2p'$. The solutions that die out far from the interface are

$$
p_1' = P_1e^{kz}\,e^{i(kx - \omega t)},\qquad p_2' = P_2e^{-kz}\,e^{i(kx - \omega t)} .
$$

**At the interface, kinematics.** A parcel on the interface stays on it: $w = \partial\zeta/\partial t + U_j\,\partial\zeta/\partial x$. With $\zeta = Ze^{i(kx - \omega t)}$ this is $w = -i(\omega - kU_j)\zeta$ at $z = 0$, on either side. Inserting it in the vertical equation, whose left side multiplies $w$ by $-i\rho_j(\omega - kU_j)$,

$$
\rho_1(\omega - kU_1)^2Z = kP_1,\qquad \rho_2(\omega - kU_2)^2Z = -kP_2 .
$$

**At the interface, forces.** The total pressure just below the displaced interface is $p_0 - \rho_1g\zeta + p_1'$, and just above it is $p_0 - \rho_2g\zeta + p_2'$. Surface tension makes the pressure higher on the concave side, by $-\gamma\,\partial^2\zeta/\partial x^2 = \gamma k^2\zeta$ below a crest. Hence

$$
P_1 - P_2 = \left[(\rho_1 - \rho_2)g + \gamma k^2\right]Z .
$$

Multiply by $k$ and insert $P_1$ and $P_2$:

$$
\rho_1(\omega - kU_1)^2 + \rho_2(\omega - kU_2)^2 = (\rho_1 - \rho_2)gk + \gamma k^3 .
$$

**Solution.** This is a quadratic equation for $\omega/k$, with roots

$$
\frac\omega k = \frac{\rho_1U_1 + \rho_2U_2}{\rho_1 + \rho_2} \pm \sqrt{c_0^2 - \frac{\rho_1\rho_2}{(\rho_1 + \rho_2)^2}\,\Delta U^2},\qquad
c_0^2 = \frac{(\rho_1 - \rho_2)g/k + \gamma k}{\rho_1 + \rho_2} .
$$

Here $c_0$ is the speed that waves on the interface would have without the streams. If the radicand is positive, the wave travels and does not grow. If it is negative, $\omega$ has two conjugate complex values, and one of the two waves grows as $e^{st}$. **The flow is unstable to the wavenumber $k$ when**

$$
\Delta U^2 > \frac{(\rho_1 + \rho_2)^2}{\rho_1\rho_2}\,c_0^2 ,
$$

that is, when the relative motion overcomes the stiffness due to gravity and tension.

## Equal densities, and the layer of finite thickness

With $\rho_1 = \rho_2$ and $\gamma = 0$, nothing holds the interface back:

$$
\omega = k\,\frac{U_1 + U_2}{2} \pm i\,\frac{k\Delta U}{2} .
$$

The ripple is carried along at the mean velocity and grows at the rate $s = \tfrac12k\Delta U$ for *any* speed difference. It also says that short waves grow without limit in speed. No real flow does this. Friction gives every shear layer a thickness $D$, and a wave much shorter than $D$ does not see a jump at all. For a velocity that changes linearly across $D$, Rayleigh's calculation, which we quote, gives

$$
s = \frac{\Delta U}{2D}\sqrt{e^{-2kD} - (1 - kD)^2} .
$$

For $kD \ll 1$ this returns $\tfrac12k\Delta U$. The layer is unstable only for $kD < 1.28$, and growth is fastest at $kD = 0.80$, where $s = 0.20\,\Delta U/D$. The wave that wins has a length of about **eight times the thickness of the layer**.

![Left: computed evolution of an interface between two streams of equal density. The ripple steepens, overturns and winds into spirals, one per wavelength. Right: growth rate of a small wave. For a sharp interface (dashed) it increases without limit with the wavenumber. For a layer of finite thickness it has a maximum, and short waves are stable](../../../figures/fluid-dynamics/instabilities-and-turbulence/shear-layer-roll-up-and-growth.svg)

Linear theory describes only the birth of the wave. Later the interface overturns into billows. Neighbouring billows may merge, and in three dimensions they usually break down into turbulence, which mixes the two layers.

## When density layers hold: the Richardson number

Between air masses or layers of sea water, density $\rho(z)$ and velocity $U(z)$ change gradually. An energy argument shows which effect prevails. Exchange two parcels of unit volume at heights $z$ and $z + \dd z$. The heavier goes up and the lighter down, which costs the work

$$
-g\,\frac{\dd\rho}{\dd z}\,\dd z^2 = \rho N^2\,\dd z^2,\qquad N^2 = -\frac g\rho\frac{\dd\rho}{\dd z},
$$

where $N$, in $\mathrm{s^{-1}}$, is the *buoyancy frequency*. Their velocities differ by $\dd U$. If both end with the mean velocity, momentum is conserved and the kinetic energy released is

$$
\tfrac12\rho\left[U^2 + (U + \dd U)^2 - 2\left(U + \tfrac12\dd U\right)^2\right] = \tfrac14\rho\,\dd U^2 .
$$

The exchange can pay for itself only if $\tfrac14(\dd U/\dd z)^2 > N^2$, that is if the **Richardson number**

$$
\mathrm{Ri} = \frac{N^2}{(\dd U/\dd z)^2}
$$

is less than $\tfrac14$. The argument is heuristic, but there is a rigorous theorem (Miles and Howard) behind it: a steady parallel flow of a fluid without viscosity or diffusion, with small density differences, is stable to small disturbances if $\mathrm{Ri} \ge \tfrac14$ everywhere. The converse is not guaranteed: $\mathrm{Ri} < \tfrac14$ somewhere is necessary for instability, not sufficient.

## Worked examples

**Wind over water.** Take $\rho_1 = 998\unit{kg/m^3}$, $\rho_2 = 1.2\unit{kg/m^3}$ and $\gamma = 0.073\unit{N/m}$. Gravity holds back long waves and tension short ones. By differentiation, $c_0^2$ is least at $k = \sqrt{(\rho_1 - \rho_2)g/\gamma} = 366\unit{m^{-1}}$, a wavelength of $1.7\unit{cm}$, and there $c_0^2 = 2\sqrt{(\rho_1 - \rho_2)g\gamma}/(\rho_1 + \rho_2)$. The criterion then gives

$$
\Delta U_\text{min} = \sqrt{\frac{2(\rho_1 + \rho_2)}{\rho_1\rho_2}\sqrt{(\rho_1 - \rho_2)g\gamma}} = 6.7\unit{m/s}.
$$

Everyday experience contradicts this: a much lighter breeze ruffles a pond. So most wind waves do *not* arise from this mechanism. The calculation leaves out the varying wind profile near the water and the pressure fluctuations of turbulent air, which act at lower speeds.

**Two layers in the sea.** Layers that differ by $2\unit{kg/m^3}$ in about $1000$ slide at $\Delta U = 0.50\unit{m/s}$. With $\gamma = 0$ and nearly equal densities the criterion becomes $k > 2g(\rho_1 - \rho_2)/(\rho\,\Delta U^2) = 0.157\unit{m^{-1}}$. If the interface is sharp, waves shorter than $40\unit{m}$ grow.

**Billows in the air.** Across a layer $D = 100\unit{m}$ thick the wind changes by $10\unit{m/s}$. Neglecting stratification, the favoured wavelength is $2\pi D/0.80 = 790\unit{m}$, and the amplitude grows by a factor $e$ every $1/(0.20\times0.1)\unit{s} = 50\unit{s}$. If $N = 0.010\unit{s^{-1}}$, then $\mathrm{Ri} = 0.01$: far below $\tfrac14$, so neglecting it was reasonable.

## Checks

- **Dimensions.** $k\Delta U$ is in $\mathrm{(m^{-1})(m/s) = s^{-1}}$; $\gamma k/\rho$ is in $\mathrm{(N/m)(m^{-1})/(kg/m^3) = m^2/s^2}$.
- **No streams.** With $U_1 = U_2 = 0$, $\rho_2 = 0$ and $\gamma = 0$ we find $\omega^2 = gk$, the waves of deep water.
- **Change of frame.** Adding the same velocity to both streams shifts $\omega/k$ by that velocity and leaves $s$ unchanged.

## Common mistakes and limits

- **Thinking that friction between the layers causes the waves.** The mechanism is one of inertia and pressure. Viscosity thickens the layer and slows growth.
- **Trusting the sharp-interface result for short waves.** It fails as soon as $kD$ is of order 1.
- **Using $\mathrm{Ri} < \tfrac14$ as proof of instability.** It opens the door only.
- **Extending the linear result to the billows.** Exponential growth ends when $\zeta$ is a sizeable fraction of the wavelength.
- **Forgetting compressibility.** When $\Delta U$ is comparable with the speed of sound, growth is weaker than computed here.

## Connections

The page follows the fate of the vortex sheet introduced with [vorticity](../ideal-fluids/vorticity.md). If the heavier fluid is on top, the same equation gives growth even without streams: the *Rayleigh-Taylor instability*, whose rising plumes in turn develop Kelvin-Helmholtz curls on their sides. The billows are one step in the *transition to turbulence*, and the buoyancy frequency is explained in *Stratification*.
