---
id: fluid-dynamics/instabilities-and-turbulence/rayleigh-benard-convection
title: Rayleigh-Benard convection
summary: "Convective rolls that appear in a fluid layer heated from below beyond a critical temperature difference."
prerequisites: [fluid-dynamics/viscous-fluids/navier-stokes-equations]
tags: [fluid-dynamics, convection, instability, heat-transfer, pattern-formation]
aliases: [convezione di Rayleigh-Bénard, celle di convezione]
references:
  - title: "Rayleigh–Bénard convection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rayleigh%E2%80%93B%C3%A9nard_convection"
    license: "CC-BY-SA-4.0"
    note: "Critical Rayleigh number 27π⁴/4 ≈ 657.51 for two free surfaces (Rayleigh, 1916), critical value 1708, convection usually appearing as rolls."
  - title: "Rayleigh number"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rayleigh_number"
    license: "CC-BY-SA-4.0"
    note: "Ratio of the diffusive to the convective time scale of heat transport; pure conduction without flow below the critical value, convection above it."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Heat a thin layer of oil gently from below. At first nothing seems to happen. Heat climbs through the oil by conduction, and the oil stays still, although the warm, light oil is at the bottom and the cold, heavy oil at the top. Raise the heating a little at a time. At a sharply defined temperature difference the layer begins to move, and it does so in order: warm fluid rises along regularly spaced lines and cold fluid sinks between them. A uniform cause has produced a pattern. This is Rayleigh-Bénard convection.

## The idea in words

Why does the light fluid at the bottom not rise at once? Follow a warm parcel that is displaced upwards a little. It is lighter than its new surroundings and is pushed up. But two processes work against it. Viscosity slows it down, and conduction cools it to the temperature of its surroundings, which removes the push. If it loses its heat before it has gone far, the motion dies out. Convection starts only if the parcel can cross the layer faster than its heat leaks away.

This can be turned into a number. Let the layer have thickness $h$ and be hotter at the bottom by $\Delta T$. The buoyant acceleration is of order $g\alpha\Delta T$, where $\alpha$ is the coefficient of thermal expansion. If it is balanced by friction $\nu v/h^2$, the speed is $v \sim g\alpha\Delta Th^2/\nu$. The time to cross the layer is $h/v$, and the time to lose the heat is $h^2/\kappa$, where $\kappa$ is the thermal diffusivity. The second divided by the first is the **Rayleigh number**,

$$
\mathrm{Ra} = \frac{g\alpha\,\Delta T\,h^3}{\nu\kappa} .
$$

In it $\alpha$ is in $\mathrm{K^{-1}}$, and the kinematic viscosity $\nu$ and $\kappa$ are both in $\mathrm{m^2/s}$. We must expect a threshold at a certain value of $\mathrm{Ra}$. The estimate cannot say which; it turns out to be of the order of a thousand.

## The equations

We adopt the **Boussinesq approximation**. The density is $\rho = \rho_0[1 - \alpha(T - T_0)]$, but its variation is kept only where it is multiplied by $g$. This requires $\alpha\Delta T \ll 1$ and a layer thin enough that pressure does not change the density appreciably. We also take $\nu$, $\kappa$ and $\alpha$ constant and neglect the heat produced by friction. The layer extends without limit sideways, and its lower ($z = 0$) and upper ($z = h$) surfaces are kept at fixed temperatures.

The state without motion has the linear profile $\bar T = T_\text{b} - \Delta T\,z/h$ and a hydrostatic pressure. Let $\vec v$ be a small velocity, with vertical component $w$, and let $\theta$ and $p'$ be the small changes of temperature and pressure. In the [Navier-Stokes equations](../viscous-fluids/navier-stokes-equations.md) and in the equation of heat transport $\partial T/\partial t + \vec v\cdot\nabla T = \kappa\nabla^2T$ we drop products of small quantities:

$$
\frac{\partial\vec v}{\partial t} = -\frac{1}{\rho_0}\nabla p' + g\alpha\theta\,\uK + \nu\nabla^2\vec v,\qquad \nabla\cdot\vec v = 0,\qquad
\frac{\partial\theta}{\partial t} = \frac{\Delta T}{h}\,w + \kappa\nabla^2\theta .
$$

The term $w\Delta T/h$ says that rising fluid brings warmth from below.

**Eliminating the pressure.** The divergence of the first equation gives $\nabla^2p'/\rho_0 = g\alpha\,\partial\theta/\partial z$. Apply $\nabla^2$ to its vertical component and insert this:

$$
\frac{\partial}{\partial t}\nabla^2w = g\alpha\left(\nabla^2 - \frac{\partial^2}{\partial z^2}\right)\theta + \nu\nabla^4w .
$$

Only horizontal derivatives of $\theta$ remain: a layer that is uniformly warm does not move.

## The threshold

Rayleigh solved the case in which both surfaces are flat but exert no tangential stress. At the surfaces $w = 0$, $\theta = 0$, and the absence of stress gives $\partial^2w/\partial z^2 = 0$. (It means $\partial v_x/\partial z = 0$ for all $x$; differentiate with respect to $x$ and use $\partial v_x/\partial x = -\partial w/\partial z$.) All conditions are met by

$$
w = W e^{st}\cos kx\,\sin\frac{\pi z}{h},\qquad \theta = \Theta\,e^{st}\cos kx\,\sin\frac{\pi z}{h} .
$$

Applied to these, $\nabla^2$ becomes multiplication by $-K^2$, with $K^2 = k^2 + \pi^2/h^2$. The two equations become

$$
(s + \nu K^2)K^2\,W = g\alpha k^2\,\Theta,\qquad (s + \kappa K^2)\,\Theta = \frac{\Delta T}{h}\,W .
$$

Multiplying them and cancelling $W\Theta$,

$$
(s + \nu K^2)(s + \kappa K^2) = \frac{g\alpha\Delta T}{h}\,\frac{k^2}{K^2} .
$$

For $\Delta T > 0$ this quadratic equation has two real roots. One is always negative. The other is positive, and the disturbance grows, when the right side exceeds $\nu\kappa K^4$. At the threshold $s = 0$ and, with the pure number $a = kh$,

$$
\mathrm{Ra}(a) = \frac{(\pi^2 + a^2)^3}{a^2} .
$$

As $\Delta T$ is raised, the first disturbance to grow is the one for which $\mathrm{Ra}(a)$ is least. The derivative vanishes when $3a^2 = \pi^2 + a^2$, that is $a = \pi/\sqrt2$, and

$$
\mathrm{Ra}_\text{c} = \frac{(3\pi^2/2)^3}{\pi^2/2} = \frac{27\pi^4}{4} \approx 657.5 .
$$

**Rigid plates.** Between solid plates the fluid sticks, and the conditions are $w = \partial w/\partial z = \theta = 0$. The equations are the same, but the solution at threshold has to be found numerically. It gives $\mathrm{Ra}_\text{c} = 1708$ at $a = 3.12$. The extra friction at the plates raises the threshold. The wavelength is $2\pi h/a = 2.02\,h$, so each roll, half a wavelength wide, is about as wide as it is high.

![Left: streamlines and isotherms of the first motion in a layer with stress-free surfaces. Warm fluid rises in the middle and bends the isotherms upwards; neighbouring rolls turn in opposite senses. Right: Rayleigh number above which a disturbance of given wavenumber grows, for free surfaces and for rigid plates. The lowest point of each curve is the threshold of convection and selects the width of the rolls](../../../figures/fluid-dynamics/instabilities-and-turbulence/convection-rolls-and-threshold.svg)

Linear theory fixes the threshold and the wavelength, but not the shape of the pattern. Rolls, squares and hexagons are all sums of waves with the same $k$. The terms we dropped decide between them. For rigid plates and constant fluid properties, theory and experiment agree on rolls just above the threshold.

## Worked examples

**Water between two plates.** Near $20\,^\circ\mathrm{C}$, $\alpha = 2.07\times10^{-4}\unit{K^{-1}}$, $\nu = 1.0\times10^{-6}\unit{m^2/s}$ and $\kappa = 1.43\times10^{-7}\unit{m^2/s}$. The critical difference is

$$
\Delta T_\text{c} = \frac{1708\,\nu\kappa}{g\alpha h^3} .
$$

For $h = 5\unit{mm}$ it is $0.96\unit{K}$, for $h = 1\unit{cm}$ only $0.12\unit{K}$, and for $h = 2\unit{mm}$ as much as $15\unit{K}$. The cube of the thickness dominates everything. A pan with $1\unit{cm}$ of water and $5\unit{K}$ of difference is already at $\mathrm{Ra} \approx 7\times10^4$, far above the threshold.

**Air in a horizontal gap.** For air $\alpha = 1/T = 1/293\unit{K^{-1}}$, $\nu = 1.5\times10^{-5}$ and $\kappa = 2.1\times10^{-5}\unit{m^2/s}$. A gap of $1\unit{cm}$ heated from below stays still up to $16\unit{K}$, and one of $2\unit{cm}$ only up to $2.0\unit{K}$. This is why insulating air is divided into small cells: still air conducts heat poorly, moving air carries it well.

**How fast it starts.** Take $h = 1\unit{cm}$ of water with free surfaces, at twice the critical Rayleigh number. Solving the quadratic equation with $a = \pi/\sqrt2$ gives $s = 0.017\unit{s^{-1}}$: the motion grows by a factor $e$ in a minute. Close to the threshold it becomes arbitrarily slow.

## Beyond the threshold

Above $\mathrm{Ra}_\text{c}$ the amplitude settles at a finite value, because the motion carries heat upwards and so reduces the temperature gradient in the middle of the layer. Just above the threshold the velocity grows as $\sqrt{\mathrm{Ra} - \mathrm{Ra}_\text{c}}$. The heat carried is measured by the **Nusselt number**, the ratio of the total heat flux to the flux that conduction alone would give. It is 1 below the threshold and grows beyond it.

If $\mathrm{Ra}$ is increased further, the rolls begin to bend and oscillate, then to move irregularly, and finally convection becomes turbulent. How early this happens depends on the **Prandtl number** $\mathrm{Pr} = \nu/\kappa$, about 7 for water and 0.7 for air, which does not appear in the threshold. In turbulent convection most of the temperature drop occurs in two thin layers close to the plates.

## Checks

- **Dimensions.** $g\alpha\Delta Th^3$ is in $\mathrm{(m/s^2)(m^3) = m^4/s^2}$, the same as $\nu\kappa$.
- **Heating from above.** With $\Delta T < 0$ the right side of the equation for $s$ is negative. The sum of the roots is negative and their product positive, so every disturbance decays.
- **No diffusion.** With $\nu = \kappa = 0$, $s^2 = (g\alpha\Delta T/h)\,k^2/K^2$: a layer with dense fluid on top is unstable however small $\Delta T$ is.

## Common mistakes and limits

- **"Hot air rises", so heating from below always causes convection.** Below $\mathrm{Ra}_\text{c}$ the still state is stable. But if the temperature differs from place to place *horizontally*, as beside a radiator, motion starts with no threshold at all.
- **Attributing every hexagon to buoyancy.** In thin layers with an open surface, surface tension varies with temperature and pulls the fluid from hot spots to cold ones. This effect, called *Bénard-Marangoni convection*, needs no gravity, and it is responsible for the hexagonal cells that Bénard observed in his thin open layers.
- **Using $1708$ for a small box.** Side walls add friction and raise the threshold.
- **Applying the approximation to thick gas layers.** In the atmosphere the temperature gradient must be compared with the *adiabatic* one, because rising air cools by expansion.

## Connections

The page adds buoyancy and heat to the [Navier-Stokes equations](../viscous-fluids/navier-stokes-equations.md). Convection as a way of carrying heat is introduced in [convection](../../thermodynamics/temperature-and-heat/convection.md). Keeping only three amplitudes of the rolls, Lorenz obtained the [Lorenz system](../../mechanics/nonlinear-dynamics-and-chaos/lorenz-system.md), a classic of chaos. The onset is an example of a [bifurcation](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md), and the steps from rolls to disorder are one route in the *transition to turbulence*. Without diffusion, the same competition between layers is the *Rayleigh-Taylor instability*.
