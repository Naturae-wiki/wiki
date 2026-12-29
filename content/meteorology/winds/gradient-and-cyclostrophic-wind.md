---
id: meteorology/winds/gradient-and-cyclostrophic-wind
title: "Gradient and cyclostrophic wind"
summary: "Balanced flow along curved isobars, why winds around lows are subgeostrophic, and the cyclostrophic balance in tornadoes."
prerequisites: [meteorology/winds/forces-on-air-parcels, fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance]
tags: [wind, gradient-wind, cyclostrophic-balance, cyclones, tornadoes]
aliases: ["vento di gradiente", "vento ciclostrofico", "equilibrio ciclostrofico"]
references:
  - title: "Balanced flow"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Balanced_flow
    license: CC-BY-SA-4.0
    note: "Checked: equations across the flow, gradient-wind roots for lows and highs, limiting radius, cyclostrophic and inertial cases. Its f at 45 degrees (1.15e-4) is wrong; 1.03e-4 is used."
  - title: "Tornado"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Tornado
    license: CC-BY-SA-4.0
    note: "Checked: 100 hPa pressure fall near Manchester, South Dakota, on 24 June 2003; large Rossby number; about 1 percent rotate anticyclonically in the north; typical width and speed."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A car on a straight road needs no sideways force. On a bend it does: something must push it towards the inside of the curve. Air is no different. Geostrophic balance describes wind on a straight road, with the pressure force on one side exactly cancelled by the Coriolis force on the other. But the isobars on a weather map curl round lows and highs. Air that follows a curve needs a net force towards the centre, so the two forces can no longer cancel. The wind must be a little slower or a little faster than geostrophic, just enough to leave the right difference. This corrected balance is the **gradient wind**. In a tornado the curve is so tight and the wind so fast that the Coriolis force hardly matters, and the balance is called **cyclostrophic**.

## Three terms across the flow

Consider steady, horizontal flow without friction along circular isobars of radius $R$, in $\mathrm m$. Call $V$ the wind speed, always positive. Let $G = |\partial p/\partial n|/\rho$ be the size of the [pressure force per unit mass](forces-on-air-parcels.md), where $n$ is distance across the isobars, and take $f > 0$ for the northern hemisphere (use $|f|$ in the southern). The **geostrophic speed** for the same pressure gradient is $V_g = G/f$, from [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md).

The acceleration of air on a circle is $V^2/R$ towards the centre. It must equal the net inward force.

- **Round a low** the pressure force points inwards and the Coriolis force outwards:
$$
\frac{V^2}{R} = G - fV .
$$
- **Round a high** the pressure force points outwards and the Coriolis force inwards:
$$
\frac{V^2}{R} = fV - G .
$$

Note that $V^2/R$ is not a third force. It is the acceleration that the two forces produce.

## Why lows are slow and highs are fast

Compare a low and a high with equally spaced isobars, so that $G$ is the same.

1. Round the low, part of the inward pressure force is used up in bending the path. Only the rest is left for the Coriolis force to balance, so $fV < G$ and $V < V_g$. The wind is **subgeostrophic**.
2. Round the high, it is the Coriolis force that bends the path. It must balance the pressure force *and* have something to spare, so $fV > G$ and $V > V_g$. The wind is **supergeostrophic**.

Dividing each equation by $fV$ says the same in symbols:

$$
\frac{V_g}{V} = 1 + \frac{V}{fR}\ \text{(low)},\qquad \frac{V_g}{V} = 1 - \frac{V}{fR}\ \text{(high)} .
$$

The correction is the Rossby number $V/(fR)$ of the curved flow. When it is $0.1$, the geostrophic wind is wrong by about ten per cent.

## Solving for the wind

Both balances are quadratic equations in $V$. The roots that tend to $V_g$ as $R\to\infty$ are

$$
V_\text{low} = -\frac{fR}{2} + \sqrt{\frac{f^2R^2}{4} + GR},\qquad
V_\text{high} = \frac{fR}{2} - \sqrt{\frac{f^2R^2}{4} - GR} .
$$

**Worked example.** Isobars drawn every $4\unit{hPa}$ are $300\unit{km}$ apart at $45^\circ$, and $\rho = 1.2\unit{kg/m^3}$. Then $G = 1.11\times10^{-3}\unit{m/s^2}$, $f = 1.03\times10^{-4}\unit{s^{-1}}$ and $V_g = 10.8\unit{m/s}$.

| $R$ (km) | round a low (m/s) | round a high (m/s) |
|---|---|---|
| 200 | 7.8 | no solution |
| 500 | 9.2 | 15.3 |
| 1000 | 9.8 | 12.2 |
| 2000 | 10.3 | 11.4 |

Check the second row: round the low, $V^2/R = 1.7\times10^{-4}$ and $fV = 9.4\times10^{-4}$, which add up to $G$.

![Left: forces on air moving round a low and a high with the same pressure gradient, northern hemisphere, arrows to scale for a radius of 500 km. The net force points to the centre in both cases. Right: wind speed against radius for isobars 4 hPa apart every 300 km at 45 degrees. The curves approach the geostrophic value from below for a low and from above for a high; the dotted curve neglects the Coriolis force](../../../figures/meteorology/winds/gradient-wind-low-and-high.svg)

## Why highs have weak winds in the middle

For a low there is a solution whatever the pressure gradient. For a high the square root is real only if

$$
G \le \frac{f^2R}{4},\qquad\text{that is}\qquad R \ge R^* = \frac{4G}{f^2} .
$$

For the example $R^* = 418\unit{km}$, where the wind is $2V_g = 21.5\unit{m/s}$. The reason is in the powers of $V$. Bending the path costs $V^2/R$, while the Coriolis force that must pay for it grows only as $V$. On a tight curve the cost overtakes the supply.

So the pressure gradient must fade towards the centre of a high at least as fast as $R$. At $45^\circ$ it cannot exceed $1.6\unit{hPa}$ per $100\unit{km}$ at a radius of $500\unit{km}$, or $0.8\unit{hPa}$ per $100\unit{km}$ at $250\unit{km}$. No such limit holds for lows. This is one reason why weather maps show deep, tightly packed lows but broad highs with slack isobars and light winds inside. Although a high has faster wind for the *same* gradient, real lows usually have much larger gradients, and the stormy winds belong to them.

## Cyclostrophic balance

When $V/(fR)$ is large, $fV$ can be dropped and $G$ alone bends the path:

$$
\frac{V^2}{R} = \frac1\rho\left|\frac{\partial p}{\partial n}\right|,\qquad V = \sqrt{GR} .
$$

The Coriolis term, the only one that knows about the hemisphere, has gone. The balance therefore allows rotation in either direction, but always round a low: no outward pressure force could hold air on a circle. A tornado with $50\unit{m/s}$ at a radius of $40\unit{m}$ has a Rossby number of about $12000$. Most tornadoes still turn cyclonically, because of the rotation of the storm that makes them, but about one in a hundred in the northern hemisphere turns the other way.

**Wind from a pressure drop.** Model the vortex as a core that turns like a solid body, $v = V_mr/a$ for $r < a$, surrounded by air with $v = V_ma/r$. Integrate $\dd p/\dd r = \rho v^2/r$ with constant density. The core contributes $\rho V_m^2/2$ and the outside another $\rho V_m^2/2$, so the total fall of pressure is

$$
\Delta p = \rho V_m^2 .
$$

On 24 June 2003 a probe near Manchester, South Dakota, recorded a fall of $100\unit{hPa}$ as a violent tornado passed over it. With $\rho = 1.06\unit{kg/m^3}$ this gives $V_m \approx 97\unit{m/s}$, about $350\unit{km/h}$. It is an estimate: the real vortex also has friction at the ground, vertical motion and a density that varies by some ten per cent.

**In between.** In a hurricane with $50\unit{m/s}$ at $40\unit{km}$ from the centre, at latitude $20^\circ$, $V^2/R = 0.063\unit{m/s^2}$ and $fV = 0.0025\unit{m/s^2}$. The Coriolis term is $4\%$ of the other. Near the eyewall the balance is nearly cyclostrophic. A few hundred kilometres out, all three terms count.

## How it shows in the atmosphere

Aloft, the westerlies meander through **troughs**, where they curve as round a low, and **ridges**, where they curve as round a high. Suppose that the spacing of the isobars gives $V_g = 30\unit{m/s}$ everywhere and that $R = 2000\unit{km}$. The wind is then $26.6\unit{m/s}$ in the trough and $36.4\unit{m/s}$ in the ridge. Air speeds up on its way from trough to ridge. If the ridge is $2000\unit{km}$ downstream, it stretches at a rate of $5\times10^{-6}\unit{s^{-1}}$. Such divergence aloft draws air up from below, and surface lows tend to deepen there. The link is developed in [vorticity and divergence](vorticity-and-divergence-in-weather.md).

## Common mistakes and limits

- **"Winds are stronger round highs."** Only for the same pressure gradient and radius.
- **Treating the centrifugal force as extra.** In the frame of the ground, $V^2/R$ is an acceleration on the left side of the equation. In a frame that turns with the parcel it becomes an outward force. Use one description, not both.
- **Using the radius of the isobars for a moving system.** $R$ is the curvature of the *path of the air*. It equals that of the isobars only if the pattern is steady.
- **Using it near the ground.** With friction the wind is slower and crosses the isobars.
- **Forgetting $R\to\infty$.** Both formulas must return $V_g$, a useful check on signs.

## Connections

The page adds curvature to the forces of [air parcels](forces-on-air-parcels.md) and to the [geostrophic wind](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md). If $G = 0$, the equation for a high gives $V = fR$, the inertial circles of the [Coriolis effect](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-effect.md). Friction is added in [surface winds](surface-winds-and-friction.md). The balances are put to use in [supercells and tornadoes](../weather-systems/supercells-and-tornadoes.md), [tropical cyclones](../weather-systems/tropical-cyclones.md) and [anticyclones](../weather-systems/anticyclones-and-blocking.md).
