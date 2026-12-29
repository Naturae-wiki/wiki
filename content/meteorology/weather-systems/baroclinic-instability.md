---
id: meteorology/weather-systems/baroclinic-instability
title: "Baroclinic instability"
summary: "Why mid-latitude temperature gradients spawn growing waves, the Eady model, and the scale of weather systems."
prerequisites: [meteorology/weather-systems/extratropical-cyclones, meteorology/winds/thermal-wind]
tags: [meteorology, instability, eady-model, rossby-radius, geophysical-fluid-dynamics]
aliases: ["instabilità baroclina", "modello di Eady"]
references:
  - title: "Baroclinic instability"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Baroclinic_instability
    license: CC-BY-SA-4.0
    note: "Checked: sloping convection, scaling with the Rossby radius, the two-layer criterion with beta, ocean eddy sizes and types, the rotating annulus. Sign of its shear relation corrected."
  - title: "Eady model"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Eady_model
    license: CC-BY-SA-4.0
    note: "Checked: assumptions, 1949 paper, boundary equations, fastest growth at 1.61 and cutoff at 2.4, westward tilt of pressure and eastward tilt of temperature."
  - title: "Baroclinity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Baroclinity
    license: CC-BY-SA-4.0
    note: "Checked: definition of baroclinic and barotropic states and the laboratory annulus."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Sun heats the tropics more than the poles, and the temperature falls towards high latitudes. One might expect a calm result: warm air here, cold air there, and a steady westerly wind between. Yet the middle latitudes are full of moving highs and lows. The reason is that the calm state is unstable. Any small ripple on it grows, within a few days, into a full weather system. This process is **baroclinic instability**, and it explains why [extratropical cyclones](extratropical-cyclones.md) exist, why they are a few thousand kilometres across, and why they take days to develop.

The picture to keep in mind is a tilted boundary between cold and warm air. The cold air would like to slide underneath and the warm air to spread on top, because that lowers the centre of gravity. The Earth's rotation prevents a direct collapse. Waves find a way around it.

## A balanced state with energy to spare

An atmosphere is **barotropic** if density depends on pressure alone, and **baroclinic** if temperature also varies along surfaces of constant pressure. In the second case the wind changes with height according to the [thermal wind](../winds/thermal-wind.md) relation. With $x$ eastwards, $y$ northwards, $z$ upwards and $\theta$ the [potential temperature](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md), define the **buoyancy** $b = g(\theta - \theta_0)/\theta_0$, in $\mathrm{m/s^2}$, where $\theta_0$ is a constant reference value. Let the wind be $U = \Lambda z$, with uniform shear $\Lambda$ (in $\mathrm{s^{-1}}$). The background buoyancy is then

$$
b = N^2z - f\Lambda y,
$$

where $N$ is the [buoyancy frequency](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md) and $f$ the Coriolis parameter. Air is lighter upwards and, in the northern hemisphere, heavier northwards. Surfaces of constant $\theta$ rise towards the pole with slope

$$
S = \frac{f\Lambda}{N^2}.
$$

**Numbers used on this page.** At 45°, $f = 1.03\times10^{-4}\unit{s^{-1}}$. Take $N = 0.011\unit{s^{-1}}$, and a westerly wind that grows by $34\unit{m/s}$ over the depth $H = 9\unit{km}$, so $\Lambda = 3.8\times10^{-3}\unit{s^{-1}}$. This corresponds to a temperature fall of about $10\unit{K}$ per $1000\unit{km}$. Then $S = 3.2\times10^{-3}$: these surfaces climb $1\unit{km}$ in about $310\unit{km}$.

## Sloping convection: the wedge of instability

The atmosphere is stable to vertical displacements, since $N^2 > 0$. Now move a parcel along a *slanting* path, by $\Delta y$ polewards and $\Delta z = s\,\Delta y$ upwards. It keeps its own $\theta$, and so its $b$. Its buoyancy relative to the new surroundings is

$$
b_\text{parcel} - b_\text{around} = f\Lambda\,\Delta y - N^2\Delta z = N^2(S - s)\,\Delta y.
$$

If $s < 0$, the parcel is lighter than its surroundings while it is moved down, and buoyancy opposes the motion. If $s > S$, it is heavier while it rises, and is also pushed back. But for

$$
0 < s < S,
$$

in the wedge between the horizontal and the $\theta$ surfaces, the parcel rises *and* is lighter than its new neighbours. Buoyancy pushes it further. The work done per unit mass, the integral of buoyancy along the rise, is $\tfrac12N^2s(S - s)\,\Delta y^2$. It is largest at $s = S/2$, half the slope of the $\theta$ surfaces.

Along that path the buoyancy force acts nearly at right angles to the motion, and its component along it is $s\times N^2(S - s)\Delta y = \tfrac14N^2S^2\,\Delta y$. An acceleration proportional to the displacement means exponential growth, at the rate

$$
\sigma \approx \frac{NS}{2} = 0.5\,\frac{f\Lambda}{N}.
$$

This is an upper estimate, because it ignores pressure forces and the deflection of the parcel by the Coriolis force. It gives the right combination of quantities, as the next section shows. The energy comes from the lowering of the centre of gravity: warm air has gone up and polewards, cold air down and equatorwards.

## The Eady model

In 1949 Eric Eady solved the simplest complete problem: constant $f$, $N$ and $\Lambda$, a rigid ground at $z = 0$ and a rigid lid, standing for the tropopause, at $z = H$. The motion is nearly geostrophic, and is described by a streamfunction $\psi$ with $v' = \partial\psi/\partial x$ and $b' = f\,\partial\psi/\partial z$. For waves that do not vary with $y$, write $\psi = \operatorname{Re}\left[\Phi(z)\,e^{ik(x - ct)}\right]$.

**Interior.** The model conserves the quasi-geostrophic potential vorticity, whose perturbation is $\partial^2\psi/\partial x^2 + (f^2/N^2)\,\partial^2\psi/\partial z^2$. Growing waves have none, so

$$
\Phi'' = \frac{\mu^2}{H^2}\Phi,\qquad \mu = \frac{kNH}{f},\qquad \Phi = A\cosh\frac{\mu z}{H} + B\sinh\frac{\mu z}{H}.
$$

**Boundaries.** Where $w = 0$, buoyancy changes only by horizontal advection, which gives $(\Lambda z - c)\,\Phi' - \Lambda\Phi = 0$ at $z = 0$ and $z = H$. With $\hat c = c/(\Lambda H)$ the lower condition is $A = -\hat c\mu B$. Inserting it in the upper one leaves a quadratic equation, $\hat c^2 - \hat c + (\coth\mu)/\mu - 1/\mu^2 = 0$, so

$$
\hat c = \frac12 \pm \sqrt{\frac14 - \frac{\coth\mu}{\mu} + \frac1{\mu^2}}.
$$

When the quantity under the root is negative, $c$ is complex and one of the two waves grows as $e^{\sigma t}$ with $\sigma = k\,|\operatorname{Im}c|$. This happens for $\mu < 2.40$. The growth rate is greatest at $\mu = 1.61$:

$$
\sigma_\text{max} = 0.31\,\frac{f\Lambda}{N}.
$$

This is some 60% of the parcel estimate.

**The scale of weather.** The length $L_R = NH/f$ is the **Rossby radius of deformation**, the distance over which rotation and stratification have equal influence. Here $L_R = 960\unit{km}$. The wavelength that grows fastest is $2\pi L_R/1.61 \approx 3760\unit{km}$, a low and a high side by side, each nearly $1900\unit{km}$ across. Waves shorter than $2\pi L_R/2.40 \approx 2510\unit{km}$ do not grow. The growth rate is $1.1\times10^{-5}\unit{s^{-1}}$: the amplitude is multiplied by $e$ in 25 hours, and by about 17 in three days. The wave moves at the mean wind, $\Lambda H/2 = 17\unit{m/s}$, or about $1500\unit{km}$ per day. All three results resemble real weather systems.

![Computed for the Eady model with the numbers of the text. Left: growth rate against wavelength. Right: vertical section, looking north, of the fastest growing wave. Thick lines follow the axis of low pressure, which leans westwards with height; thin lines are contours of the pressure disturbance, solid for high and dashed for low; shading marks the warmest air, which leans eastwards and lies ahead of the surface low](../../../figures/meteorology/weather-systems/eady-growth-and-structure.svg)

**Structure.** In the growing wave the low leans westwards with height by a quarter of a wavelength between ground and lid. Warm air then moves polewards and cold air equatorwards, a net poleward heat flux that releases the stored energy. In the decaying solution the lean and the heat flux are reversed. One can think of two edge waves, one at each boundary, that hold each other in place and make each other grow. If the wave is short, each decays before it reaches the other, and growth stops.

## How it is seen

Upper-level charts of developing cyclones show the predicted westward tilt. In the laboratory, water in a rotating ring-shaped tank, heated at the outer wall and cooled at the inner one, breaks into regular waves and eddies. The ocean is baroclinic too. Its deformation radius is much smaller, and its mesoscale eddies measure 10 to $100\unit{km}$. Satellite altimeters find them concentrated where the computed growth rates are high.

## Common mistakes and limits

- **Confusing it with ordinary convection.** Here $N^2 > 0$. The motion is almost horizontal and draws on horizontal temperature contrasts.
- **Confusing it with shear instability.** [Kelvin-Helmholtz waves](../../fluid-dynamics/instabilities-and-turbulence/kelvin-helmholtz-instability.md) feed on the kinetic energy of the shear. Baroclinic waves feed on potential energy; the shear is a sign of the temperature gradient.
- **Thinking that any gradient suffices.** In Eady's model it does. With the variation of $f$ with latitude, $\beta$, the two-layer Phillips model needs a wind difference of at least about $\beta L_R^2$.
- **Taking the model for a forecast.** It leaves out moisture, friction, $\beta$ and the finite width of the jet, and holds only for small waves. Latent heat makes real storms smaller and quicker to grow, and large waves alter the flow that feeds them.

**Checks.** $f\Lambda/N$ has units $\mathrm{s^{-1}\,s^{-1}/s^{-1}} = \mathrm{s^{-1}}$. With no shear, $\sigma = 0$. For long waves, $\mu \to 0$, the root tends to $\sqrt{-1/12}$, so $\sigma \to k\Lambda H/\sqrt{12}$, which vanishes with $k$.

## Connections

The page explains the growth of the lows described in [extratropical cyclones](extratropical-cyclones.md) and builds on the [thermal wind](../winds/thermal-wind.md) and on [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md). The waves share in the [poleward energy transport](../general-circulation/poleward-energy-transport.md). The exponential growth of small disturbances is also one root of the limited [predictability](../observation-and-forecasting/predictability-and-chaos.md) of weather.
