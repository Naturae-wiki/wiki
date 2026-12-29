---
id: meteorology/winds/forces-on-air-parcels
title: "Forces acting on air"
summary: "Pressure gradient force, Coriolis force, friction and gravity, and their relative sizes at different scales of motion."
prerequisites: [meteorology/atmosphere/atmospheric-pressure-and-its-measurement, fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-effect]
tags: [wind, pressure-gradient, coriolis-force, friction, scale-analysis]
aliases: ["forze agenti sull'aria", "forza di gradiente barico", "forze che determinano il vento"]
references:
  - title: "Pressure-gradient force"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pressure-gradient_force
    license: CC-BY-SA-4.0
    note: "Checked: acceleration equal to minus the pressure gradient over density, direction from high to low pressure, vertical balance with gravity."
  - title: "Coriolis force"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Coriolis_force
    license: CC-BY-SA-4.0
    note: "Checked: deflection to the right in the north and left in the south, sense of rotation round lows and highs, Rossby number, irrelevance for sinks."
  - title: "Geostrophic balance"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geostrophic_balance
    license: CC-BY-SA-4.0
    note: "Checked: momentum equation with pressure, Coriolis, gravity and friction, f near 1e-4 per second, spiralling of surface wind into lows and out of highs."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Wind is air that has been pushed. To explain any wind, from a gust round a street corner to the westerlies of a whole hemisphere, we ask which forces act on a small parcel of air and how large each one is. The list is short: a difference of pressure, gravity, friction, and, because we measure from a turning planet, the Coriolis force. The same four are always present. What changes from one wind to another is their *relative size*, and that depends mostly on how large the motion is and how long it lasts. This page puts numbers on the four forces, so that for each kind of wind we know which ones to keep.

## The equation of motion

Follow a parcel of air of density $\rho$ moving with velocity $\vec v$ relative to the ground. Newton's second law, written per unit mass, is

$$
\frac{\mathrm D\vec v}{\mathrm Dt} = -\frac1\rho\nabla p + \vec g - 2\,\vec\Omega\times\vec v + \vec F_r .
$$

Every term is in $\mathrm{m/s^2}$, which is the same as $\mathrm{N/kg}$. The left side is the acceleration of the parcel itself, not the change of wind at a fixed place. Here $p$ is the [atmospheric pressure](../atmosphere/atmospheric-pressure-and-its-measurement.md), $\vec g$ is gravity including the small centrifugal effect of the Earth's rotation, $\vec\Omega$ is the angular velocity of the Earth and $\vec F_r$ is friction.

Pressure, gravity and friction are forces that any observer would find. The Coriolis term appears because the ground, our frame of reference, rotates. The [Coriolis effect](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-effect.md) page derives it.

## The four forces, one at a time

**Pressure gradient force.** A slab of air of thickness $\delta x$ and face area $A$ is pushed from one side by $p(x)A$ and from the other by $p(x+\delta x)A$. The net force divided by the mass $\rho A\,\delta x$ is

$$
G = -\frac1\rho\frac{\partial p}{\partial x} .
$$

It points from high to low pressure, at right angles to the isobars, and it is strong where isobars are close together. It is the change of pressure *with distance* that counts, not the pressure itself. A fall of $1\unit{hPa}$ in $100\unit{km}$, with $\rho = 1.2\unit{kg/m^3}$, gives $G = 8.3\times10^{-4}\unit{m/s^2}$.

**Gravity.** It acts downwards with $g = 9.81\unit{m/s^2}$, about twelve thousand times the horizontal force just found. Air does not fall because the pressure decreases with height at a rate that almost exactly supports it: $\partial p/\partial z \approx -\rho g$, the hydrostatic balance. What remains when the two do not quite cancel is **buoyancy**. A parcel $1\unit{K}$ warmer than its surroundings at $290\unit{K}$ feels an upward force of $g/290 = 0.034\unit{m/s^2}$ per unit mass. That is a tiny part of $g$, but forty times the horizontal pressure force above.

**Coriolis force.** For horizontal wind of speed $V$ its horizontal part has size $|f|V$, where

$$
f = 2\Omega\sin\lambda,
$$

$\Omega = 7.292\times10^{-5}\unit{rad/s}$ and $\lambda$ is the latitude. At $45^\circ$, $f = 1.03\times10^{-4}\unit{s^{-1}}$. It pushes at right angles to the wind, to the right in the northern hemisphere and to the left in the southern. It can turn the wind but cannot change its speed, and it is zero for air at rest.

**Friction.** The ground slows the lowest air, and turbulent eddies pass the loss of momentum upwards through the [boundary layer](../atmosphere/atmospheric-boundary-layer.md). A common estimate of the drag per unit area of ground is $\tau = \rho C_DV^2$, with $C_D$ a pure number that is larger over rough land than over water. Spread over a layer of depth $h$, the force per unit mass is

$$
F_r \approx \frac{\tau}{\rho h} = \frac{C_DV^2}{h} .
$$

With $V = 10\unit{m/s}$, $h = 1\unit{km}$ and the illustrative values $C_D = 0.005$ for land and $0.0015$ for open sea, $F_r$ is $5\times10^{-4}$ and $1.5\times10^{-4}\unit{m/s^2}$. Above the boundary layer friction is usually small enough to ignore.

## How the balance is set up

Release air from rest at $45^\circ$ under the pressure force $G = 8.3\times10^{-4}\unit{m/s^2}$. For simplicity let friction be proportional to the wind, $F_r = kV$ with $k = 5\times10^{-5}\unit{s^{-1}}$, which matches the land value above at $10\unit{m/s}$.

1. At the first instant only the pressure force acts, and the air starts straight towards low pressure.
2. After one hour it moves at $2.7\unit{m/s}$ and has already turned by about $10^\circ$.
3. After roughly four hours the Coriolis force has grown as large as the pressure force. The wind overshoots, reaching about $9\unit{m/s}$.
4. After a day it has nearly settled at $7.3\unit{m/s}$. It blows almost along the isobars, slanting towards low pressure by $26^\circ$.

The time scale is $1/f$, here $2.7$ hours. Air that is pushed for only a few minutes never notices the rotation of the Earth. Air that is pushed for days is governed by it.

![Left: forces per unit mass on air released from rest at latitude 45 degrees under a constant pressure gradient of 1 hPa per 100 km, with a drag proportional to the wind. The Coriolis force starts from zero and needs hours to rival the pressure force. Right: typical sizes for a wind of 10 m/s against the size of the motion. The acceleration U²/L outweighs the Coriolis force when the motion is smaller than about 100 km](../../../figures/meteorology/winds/force-magnitudes-time-and-scale.svg)

## Which force matters at which scale

Let $U$ be the typical wind of a system and $L$ its horizontal size. Air crosses it in a time $L/U$, so its acceleration is of order $U^2/L$. The Coriolis term is of order $fU$. Their ratio is the **Rossby number**, $Ro = U/(fL)$. The pressure force has to match the larger of the two.

| Motion (values chosen as typical) | $U$ (m/s) | $L$ | $U^2/L$ (m/s²) | $fU$ (m/s²) | $Ro$ |
|---|---|---|---|---|---|
| Mid-latitude low | 10 | 1000 km | 0.0001 | 0.0010 | 0.1 |
| Sea breeze | 5 | 50 km | 0.0005 | 0.0005 | 1 |
| Thunderstorm outflow | 20 | 10 km | 0.04 | 0.002 | 19 |
| Tornado | 50 | 40 m | 63 | 0.005 | 12000 |

Read the table from the top.

- **Large systems.** The acceleration is small, so pressure and Coriolis forces nearly cancel above the boundary layer. This is [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md). Within the boundary layer friction is a third partner.
- **Intermediate systems.** All terms count. [Sea breezes](sea-and-land-breezes.md) start by blowing straight inland and turn during the day.
- **Small systems.** The Coriolis force can be dropped. In a tornado the pressure force simply bends the air into a circle, the *cyclostrophic* case of [curved flow](gradient-and-cyclostrophic-wind.md). The pressure gradient needed is $\rho U^2/L = 75\unit{Pa/m}$, or $0.75\unit{hPa}$ in a single metre.

Latitude matters too. At $5^\circ$, $f$ is eight times smaller than at $45^\circ$, so for the same $U$ and $L$ the Rossby number is eight times larger.

## How the forces are observed

No instrument measures the horizontal forces on the air directly. The pressure gradient is found by comparing barometers at many stations. Because pressure falls so fast with height, readings must first be reduced to a common level: a mistake of $10\unit{m}$ in the height of one station changes its reduced pressure by $\rho g\times10\unit{m} = 1.2\unit{hPa}$, as much as a real difference across $100\unit{km}$ of a gentle weather map. Friction is inferred from the way the wind changes with height, or from the angle between the wind and the isobars. If pressure, wind and acceleration are known, friction is what is left over.

The Coriolis force shows itself in the sense of rotation of weather systems. Air circles lows anticlockwise in the northern hemisphere and clockwise in the southern one.

## Common mistakes and limits

- **"Air rushes from high to low pressure."** It does so at first, and in some small, short-lived flows such as a young sea breeze. On weather-map scales it mostly blows along the isobars.
- **"The Coriolis force makes the wind."** It does no work. The pressure force sets the air moving, and friction takes the energy away.
- **Comparing the wrong things.** The vertical pressure force is enormous but balanced by gravity. Winds come from the small horizontal part.
- **Treating friction as a constant.** It grows with the wind, depends on the surface and changes with the stability of the air. $C_DV^2/h$ gives an order of magnitude.
- **Trusting orders of magnitude too far.** Near $Ro = 1$ no term may be dropped.

## Connections

This page prepares the special balances: [geostrophic wind](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md), [gradient and cyclostrophic wind](gradient-and-cyclostrophic-wind.md), and [surface winds with friction](surface-winds-and-friction.md). Buoyancy, the leftover of gravity and vertical pressure force, drives [convection](../clouds-and-precipitation/atmospheric-stability-and-convection.md). With the vertical balance replaced by hydrostatic balance and the smallest terms dropped, the same equations form the [primitive equations](../observation-and-forecasting/primitive-equations.md) used by many weather and climate models.
