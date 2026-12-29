---
id: structural-engineering/geotechnical-and-hydraulic-engineering/earth-pressure-and-slope-stability
title: "Earth pressure and slope stability"
summary: "Active and passive pressure on retaining walls, and the factor of safety of a slope."
prerequisites: [structural-engineering/geotechnical-and-hydraulic-engineering/soil-shear-strength]
tags: [soil-mechanics, earth-pressure, retaining-walls, slope-stability]
aliases: [spinta delle terre, spinta attiva e passiva, stabilità dei pendii]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Lateral earth pressure"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lateral_earth_pressure
    license: CC-BY-SA-4.0
    note: "Checked in words: at-rest, active (minimum) and passive (maximum) pressure, assumptions of Rankine's theory, Coulomb's planar wedge, Bell's extension to cohesion."
---

Water behind a wall pushes on it with the same pressure whether the wall is stiff or gives way a little. Soil does not. Soil has shear strength, so it can hold up part of its own weight, but only if it is allowed to deform enough to use that strength. When a wall moves away from the soil, friction inside the soil helps to hold it back, and the push drops to a minimum. When the wall is driven into the soil, friction works against the wall, and the resistance rises to a much larger maximum. A slope is the same contest without a wall: its weight tries to slide, and its strength must hold it alone.

## At rest, active and passive

On this page **compression is positive**. Behind a smooth vertical wall with level ground, the vertical effective stress at depth $z$ is $\sigma'_v$ and the horizontal one is $\sigma'_h$, both in $\mathrm{kPa}$. The **earth pressure coefficient** is their ratio,

$$
K = \frac{\sigma'_h}{\sigma'_v} .
$$

It multiplies [effective stresses](effective-stress.md). Water pressure must be added separately and in full.

- **At rest**, with no sideways strain, $K = K_0$. For soil that has never carried more load than now, a common estimate is Jaky's $K_0 = 1 - \sin\varphi'$.
- **Active state**: the wall yields away from the soil until the soil fails. $K = K_a$ is the smallest possible value.
- **Passive state**: the wall is pushed into the soil until the soil fails. $K = K_p$ is the largest possible value.

The movement needed for the active state is small, often a few thousandths of the wall height or less in dense sand. The full passive state needs much more.

## Rankine's coefficients

At failure the principal effective stresses are linked by the Mohr-Coulomb criterion, derived in [shear strength of soils](soil-shear-strength.md):

$$
\sigma'_1 = N_\varphi\,\sigma'_3 + 2c'\sqrt{N_\varphi}, \qquad N_\varphi = \frac{1 + \sin\varphi'}{1 - \sin\varphi'} = \tan^2\!\left(45^\circ + \frac{\varphi'}2\right) .
$$

A smooth wall carries no shear, so the vertical and horizontal stresses are the principal ones. In the active state the horizontal stress is the smaller, $\sigma'_3 = \sigma'_h$. Solving for it,

$$
\sigma'_h = K_a\,\sigma'_v - 2c'\sqrt{K_a}, \qquad K_a = \frac1{N_\varphi} = \frac{1 - \sin\varphi'}{1 + \sin\varphi'} .
$$

In the passive state the horizontal stress is the larger, $\sigma'_1 = \sigma'_h$, and directly

$$
\sigma'_h = K_p\,\sigma'_v + 2c'\sqrt{K_p}, \qquad K_p = N_\varphi = \frac1{K_a} .
$$

For $\varphi' = 30^\circ$ these give $K_a = 1/3$, $K_0 = 1/2$ and $K_p = 3$. The soil can resist nine times as strongly as it must push.

In dry soil without cohesion, $\sigma'_v = \gamma z$, so the pressure grows linearly with depth. Over a height $H$ the resultant per metre of wall is the area of a triangle, acting at $H/3$ above the base:

$$
P_a = \tfrac12K_a\gamma H^2 .
$$

**A check by equilibrium of a wedge.** Coulomb's method cuts the soil by a plane through the foot of the wall, inclined at $\theta$ to the horizontal. The wedge weighs $W = \tfrac12\gamma H^2\cot\theta$. When it is about to slide down, the reaction on the plane is inclined at $\varphi'$ to its normal, and the triangle of forces gives $P = W\tan(\theta - \varphi')$. For $\varphi' = 30^\circ$ the ratio $P/\tfrac12\gamma H^2$ is $0.327$ at $\theta = 55^\circ$, $0.333$ at $60^\circ$ and $0.327$ at $65^\circ$. The wall must resist the worst wedge, so the greatest value counts. It occurs at $45^\circ + \varphi'/2 = 60^\circ$ and equals $K_a$: the two methods agree.

## Worked example: a wall and its drains

A wall $5.0\unit{m}$ high holds back sand with $\varphi' = 30^\circ$, $c' = 0$ and $\gamma = 18\unit{kN/m^3}$.

**Drained backfill.** At the base $\sigma'_h = 18 \times 5.0/3 = 30\unit{kPa}$, and $P_a = \tfrac12 \times 30 \times 5.0 = 75\unit{kN}$ per metre, acting $1.67\unit{m}$ above the base.

**Blocked drains, water up to the surface.** With $\gamma_\text{sat} = 20\unit{kN/m^3}$ the buoyant unit weight is $\gamma' = 10.19\unit{kN/m^3}$.

- Soil: $\tfrac12 \times \tfrac13 \times 10.19 \times 5.0^2 = 42.5\unit{kN/m}$.
- Water: $\tfrac12 \times 9.81 \times 5.0^2 = 122.6\unit{kN/m}$.
- Total: $165.1\unit{kN/m}$, which is $2.2$ times the drained value.

The soil pushes *less* than before, but the water, which has no strength, more than makes up for it. This is why retaining walls have drainage layers and weep holes.

If the wall cannot move, as with a basement wall held by floors, the at-rest value applies: $\tfrac12 \times 0.5 \times 18 \times 5.0^2 = 112.5\unit{kN/m}$ for the drained soil, half as much again as the active thrust.

![Left: the 5 m wall of the example, with the critical wedge at 60 degrees, and the total horizontal pressure (soil plus water) against depth for drained and flooded backfill. Right: factor of safety of a long slope of cohesionless soil with a friction angle of 34 degrees, dry and with seepage parallel to a water surface at ground level. The dots mark the steepest stable slopes, 34 and 19 degrees.](../../../figures/structural-engineering/geotechnical-and-hydraulic-engineering/retaining-wall-and-slope-safety.svg)

## The factor of safety of a slope

For a slope, the **factor of safety** $F$ is the available shear strength divided by the shear stress needed for equilibrium, on the same surface:

$$
F = \frac{\tau_f}{\tau} .
$$

The slope fails when $F$ falls to 1 on some surface. The task is to find the surface with the lowest $F$.

**Shallow slide on a long slope.** Take a plane parallel to the ground, at vertical depth $z$ under a slope of angle $\beta$. A vertical column of unit horizontal width weighs $\gamma z$ per metre of slope width, and stands on a base of length $1/\cos\beta$. On a very long slope the forces on its two sides cancel. Resolving the weight along and across the base and dividing by its length,

$$
\tau = \gamma z\sin\beta\cos\beta, \qquad \sigma = \gamma z\cos^2\beta .
$$

If water flows parallel to the slope with its free surface at ground level, the lines of equal head are perpendicular to the slope, and the pore pressure on the plane is $u = \gamma_wz\cos^2\beta$. With the saturated unit weight, the Mohr-Coulomb strength gives

$$
F = \frac{c' + (\gamma_\text{sat} - \gamma_w)\,z\cos^2\beta\,\tan\varphi'}{\gamma_\text{sat}\,z\sin\beta\cos\beta} .
$$

For dry soil with $c' = 0$ this reduces to $F = \tan\varphi'/\tan\beta$. The depth cancels, and the steepest stable angle is $\varphi'$, as for a block on an [inclined plane](../../mechanics/newtonian-dynamics/inclined-plane.md).

**Example.** A slope rises $1\unit{m}$ in $2\unit{m}$, so $\beta = 26.6^\circ$, in sand with $\varphi' = 34^\circ$. Dry, $F = 0.6745/0.5 = 1.35$. After long rain, with seepage as above and $\gamma_\text{sat} = 20\unit{kN/m^3}$, $F$ is multiplied by $10.19/20 = 0.51$ and becomes $0.69$. A slope that was safe slides. The rain did not "lubricate" the grains. It raised the pore pressure and so reduced the effective stress.

**Deep slide in clay.** In uniform clay loaded quickly, the strength is $c_u$ and the slip surface is close to a circular arc. Let its radius be $R$ and its angle at the centre $\theta$ (in radians). The strength gives a moment $c_u\,(R\theta)\,R$ about the centre. The weight $W$ of the sliding mass, with lever arm $d$, gives $Wd$. Hence $F = c_uR^2\theta/(Wd)$, and many circles are tried to find the minimum. When friction is present, the mass is cut into vertical slices, because the normal stress varies along the arc.

## Checks, mistakes and limits

**Dimensions.** $\gamma H^2$ is $\mathrm{kN/m^3 \times m^2 = kN/m}$, a force per metre of wall. $F$ is a pure number.

**Limiting case.** For $\varphi' = 0$ and $c' = 0$, $K_a = K_p = 1$: the soil behaves like a heavy liquid.

Mistakes to avoid:

- **Applying $K$ to the water pressure.** $K$ multiplies $\sigma'_v$, never $u$.
- **Relying on tension from cohesion.** With $c' > 0$ the active formula is negative down to $z = 2c'/(\gamma\sqrt{K_a})$. Soil does not pull on a wall. A crack opens instead and may fill with water, which pushes.
- **Counting on full passive resistance.** It needs large movements, and the soil in front of the wall may be excavated later.

Rankine's theory assumes a smooth vertical wall and level ground. Friction on a real wall usually lowers the active thrust slightly and raises the passive resistance considerably. A wall must also be checked against sliding, overturning and the [bearing capacity](bearing-capacity-of-foundations.md) of the soil under its base. Pore pressures in a slope or behind a wall come from a [seepage](seepage-through-soils.md) analysis when the flow is less simple than here.
