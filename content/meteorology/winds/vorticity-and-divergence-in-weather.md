---
id: meteorology/winds/vorticity-and-divergence-in-weather
title: Vorticity and divergence in weather systems
summary: How meteorologists use relative, absolute and potential vorticity to describe the spin of weather systems, and how convergence and divergence spin them up or down and change the pressure at the ground.
prerequisites: [geophysics/atmosphere-and-ocean/atmospheric-dynamics, fluid-dynamics/ideal-fluids/vorticity]
tags: [meteorology, vorticity, divergence, potential-vorticity, cyclones]
aliases: [vorticità e divergenza, vorticità potenziale]
references:
  - title: "EOS 314 Physical Oceanography, chapter 12: Sverdrup balance"
    author: Klymak
    url: https://github.com/jklymak/Eos314Text/blob/main/Chap12Sverdrup.tex
    license: CC-BY-4.0
    note: Checked the definition of relative vorticity, planetary vorticity f, conservation of (zeta + f)/H, the stretching result zeta_F = (H_F/H_0)(zeta_0 + f) - f and its sign.
  - title: "EOS 314 Physical Oceanography, chapter 10: Coriolis"
    author: Klymak
    url: https://github.com/jklymak/Eos314Text/blob/main/Chap10Coriolis.tex
    license: CC-BY-4.0
    note: Checked the Coriolis parameter f = 2 Omega sin(latitude) and its size near 1e-4 per second in mid-latitudes.
  - title: "Potential vorticity"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Potential_vorticity
    license: CC-BY-SA-4.0
    note: Checked Ertel's 1942 generalisation, its conservation for frictionless adiabatic flow, the isentropic form with -(1/g) dp/dtheta, tropopause folding and the PV unit.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A weather map shows lows and highs as closed rings of isobars, with the wind circling counterclockwise round lows and clockwise round highs in the Northern Hemisphere. Behind that picture lie two quantities that forecasters track as closely as pressure: the *vorticity*, which measures how fast the air spins about a vertical axis, and the *divergence*, which measures how fast it spreads out horizontally. The two are tied together. When air converges into a column, the column is stretched, and like a skater pulling in their arms it spins faster; when air diverges, the spin weakens. And because air that leaves a column at one level must be made up somewhere else, divergence high in the troposphere decides whether the pressure at the ground rises or falls. This page applies the [vorticity](../../fluid-dynamics/ideal-fluids/vorticity.md) of fluid dynamics to the rotating, layered atmosphere of [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md).

## Relative, planetary and absolute vorticity

For the horizontal wind $(u, v)$, eastward and northward, the vertical component of vorticity is

$$
\zeta = \frac{\partial v}{\partial x} - \frac{\partial u}{\partial y},
$$

measured relative to the rotating Earth and called the *relative vorticity*. It is positive for counterclockwise spin seen from above, which is *cyclonic* in the Northern Hemisphere. The Earth itself spins, and a column of air at rest on the ground at latitude $\varphi$ has vertical vorticity $f = 2\Omega\sin\varphi$, the Coriolis parameter, here called the *planetary vorticity*; with $\Omega = 7.292\times10^{-5}\unit{rad/s}$ it is $1.03\times10^{-4}\unit{s^{-1}}$ at $45^\circ$. The sum $\eta = \zeta + f$ is the *absolute vorticity*, the spin seen from an inertial frame.

In large-scale weather systems $\zeta$ is of order $U/L \approx 10\unit{m/s}/1000\unit{km} = 10^{-5}\unit{s^{-1}}$, a tenth of $f$. This ratio is the Rossby number again: away from the tropics, the spin of a cyclone is a modest addition to the spin of the planet. Vorticity has two sources in a flow pattern, curvature and shear. Air moving round a trough has cyclonic curvature vorticity; air on the poleward side of a jet stream, where the wind decreases northward, has cyclonic shear vorticity, even though it moves in a straight line. The horizontal divergence is $\delta = \partial u/\partial x + \partial v/\partial y$, of order $10^{-6}$ to $10^{-5}\unit{s^{-1}}$ in such systems, smaller than the vorticity because the flow is nearly geostrophic and geostrophic flow on an $f$-plane is non-divergent.

## The vorticity equation of the atmosphere

Start from the horizontal momentum equations in pressure coordinates, $Du/Dt - fv = -\partial\Phi/\partial x$ and $Dv/Dt + fu = -\partial\Phi/\partial y$, with $\Phi$ the geopotential and friction left out. Differentiate the second with respect to $x$, the first with respect to $y$, and subtract. The geopotential drops out, because $\partial^2\Phi/\partial x\partial y$ appears in both. Collecting the remaining terms, using $\partial f/\partial y = \beta$ and $Df/Dt = \beta v$, gives

$$
\frac{D(\zeta + f)}{Dt} = -(\zeta + f)\,\delta - \left(\frac{\partial\omega}{\partial x}\frac{\partial v}{\partial p} - \frac{\partial\omega}{\partial y}\frac{\partial u}{\partial p}\right),
$$

where $\omega$ is the vertical velocity in pressure units. The last bracket is the *tilting* term, which turns horizontal vorticity, from vertical wind shear, into vertical vorticity; it is small in large-scale flow. The dominant statement is

$$
\frac{D\eta}{Dt} \approx -\eta\,\delta :
$$

convergence ($\delta < 0$) increases the absolute vorticity of a parcel, divergence decreases it. The factor $\eta$ on the right makes the effect proportional to the spin already present, which is why cyclones, with $\eta > f$, can intensify faster than anticyclones, whose $\eta$ cannot fall below zero without the flow becoming inertially unstable.

## Potential vorticity

For a layer of fluid of depth $H$ between two surfaces that move with the fluid, mass conservation links divergence to depth: $\delta = -\frac{1}{H}\frac{DH}{Dt}$. Inserting this into $D\eta/Dt = -\eta\delta$ gives $\frac{1}{\eta}\frac{D\eta}{Dt} = \frac{1}{H}\frac{DH}{Dt}$, so

$$
\frac{D}{Dt}\left(\frac{\zeta + f}{H}\right) = 0 .
$$

The ratio is the *potential vorticity* of the layer. For a column starting with relative vorticity $\zeta_0$ and depth $H_0$, the vorticity at depth $H_F$ is

$$
\zeta_F = \frac{H_F}{H_0}(\zeta_0 + f) - f .
$$

In a stratified atmosphere the natural layers are between surfaces of constant potential temperature $\theta$, which air follows when it moves adiabatically. Their pressure thickness is $-\delta p = -(\partial p/\partial\theta)\,\delta\theta$, and the potential vorticity becomes, after multiplying by a constant $g\,\delta\theta$,

$$
P = -g\,(\zeta_\theta + f)\frac{\partial\theta}{\partial p},
$$

conserved for frictionless adiabatic flow, with $\zeta_\theta$ the relative vorticity on the $\theta$ surface. This is the hydrostatic, isentropic form of the potential vorticity that Hans Ertel generalised in 1942; maps of it are drawn in potential vorticity units, $1\unit{PVU} = 10^{-6}\unit{K\,m^2\,kg^{-1}\,s^{-1}}$. Stratospheric air, with its strong increase of $\theta$ with height, has far larger $P$ than tropospheric air, and a fold of stratospheric air descending into the troposphere carries its high $P$ with it, spinning up cyclonic vorticity beneath it.

![Relative vorticity of an air column at 45 degrees north after its depth changes, from conservation of potential vorticity: a column starting at rest (solid) or with cyclonic spin (dashed) gains vorticity when stretched and loses it when squashed; the dot marks a column squashed from 10 to 8 km.](../../../figures/meteorology/winds/column-stretching-vorticity.svg)

## Worked examples

**A column crossing a mountain range.** Westerly air at $45^\circ\mathrm{N}$ with no relative vorticity, $\zeta_0 = 0$, fills a layer $10\unit{km}$ deep. Crossing a ridge squashes the column to $8\unit{km}$. Then

$$
\zeta_F = \frac{8}{10}\times1.031\times10^{-4} - 1.031\times10^{-4} = -2.06\times10^{-5}\unit{s^{-1}},
$$

anticyclonic. Since a solid-body vortex has $\zeta = 2\times$ its angular velocity, this corresponds at a radius of $500\unit{km}$ to a clockwise wind of $\zeta r/2 = 2.06\times10^{-5}\times5\times10^{5}/2 = 5.2\unit{m/s}$. Air flowing over the ridge therefore curves anticyclonically over it, and when it stretches again on the far side it gains cyclonic vorticity, which is one reason troughs form downstream of major mountain ranges.

**Upper-level divergence and surface pressure.** The pressure at the ground is the weight of the column above it, so it falls when mass leaves the column. Integrating the continuity equation of the [primitive equations](../observation-and-forecasting/primitive-equations.md) from the top of the atmosphere, where $p = 0$, to the ground gives

$$
\frac{\partial p_s}{\partial t} \approx -\int_0^{p_s}\delta\,\dd p ,
$$

neglecting the advection of surface pressure. Suppose divergence of $1\times10^{-5}\unit{s^{-1}}$ acts in the layer from $500$ to $300\unit{hPa}$, $2\times10^{4}\unit{Pa}$ thick, with no compensation below. Then $\partial p_s/\partial t = -10^{-5}\times2\times10^{4} = -0.2\unit{Pa/s}$, or $-7.2\unit{hPa}$ per hour. That would be a catastrophic deepening; in reality low-level convergence nearly cancels upper divergence, and the surface pressure responds to the small difference. Even a $10\%$ imbalance gives a fall of $17\unit{hPa}$ in a day, a rapidly deepening low. Upper-level divergence of this kind occurs ahead of upper troughs and in parts of the entrance and exit regions of jet streaks, which is why forecasters look aloft to predict where surface lows will form.

## Checks

Dimensions: $\zeta$, $f$ and $\delta$ are all in $\mathrm{s^{-1}}$, and $D\eta/Dt = -\eta\delta$ is $\mathrm{s^{-2}}$ on both sides. In the limit of no rotation, $f = 0$, the potential-vorticity result says a column at rest stays at rest when stretched, as the vorticity page shows for an irrotational fluid. If $H_F = H_0$, $\zeta_F = \zeta_0$. For a column that moves poleward at constant depth, $\zeta$ must decrease as $f$ grows, which turns poleward-moving air back towards the equator; that is the restoring mechanism of *Rossby waves*. The surface-tendency estimate depends on a small difference of large terms, which is why it is a poor forecasting tool by itself and why models integrate the full equations instead.

## Common misconceptions

Vorticity is not the same as closed circulation: a straight jet has vorticity on both flanks, and a curved flow can have zero vorticity if shear cancels curvature. High pressure is not "caused" by sinking air in a simple sense; the pressure change at the ground reflects the net mass divergence of the whole column. Absolute vorticity is not conserved in general; it is the potential vorticity, which also accounts for stretching, that is conserved in frictionless adiabatic flow. And in the Southern Hemisphere, where $f < 0$, cyclonic means clockwise, so "positive vorticity" and "cyclonic" coincide only in the north.

## Connections

The definitions come from [vorticity](../../fluid-dynamics/ideal-fluids/vorticity.md) in fluid dynamics, and the balance of forces from [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md). The equation used here is the curl of the horizontal [primitive equations](../observation-and-forecasting/primitive-equations.md). Later pages rely on it: *Rossby waves in the atmosphere* follow from potential-vorticity conservation with varying $f$, *extratropical cyclones* deepen under upper-level divergence, *baroclinic instability* is often explained through the interaction of potential-vorticity anomalies, and *jet streams* supply divergence in parts of their entrance and exit regions.
