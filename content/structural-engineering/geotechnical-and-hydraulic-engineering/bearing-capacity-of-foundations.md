---
id: structural-engineering/geotechnical-and-hydraulic-engineering/bearing-capacity-of-foundations
title: "Bearing capacity of foundations"
summary: "How soil fails under a footing, Terzaghi's bearing capacity factors, and when piles are needed."
prerequisites: [structural-engineering/geotechnical-and-hydraulic-engineering/soil-shear-strength]
tags: [soil-mechanics, foundations, bearing-capacity, piles]
aliases: [capacità portante delle fondazioni, carico limite, formula di Terzaghi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bearing capacity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bearing_capacity
    license: CC-BY-SA-4.0
    note: "Checked: three failure modes; Nc = 5.7 (Terzaghi) and 5.14 (Meyerhof) at zero friction; Meyerhof's expressions for Nq, Nc and Ngamma; settlement can govern on soft soil."
---

Press a wide block into soft ground and the soil does not simply crush under it. Beyond a certain load the block sinks quickly, and the ground beside it heaves up. The soil below has been pushed down, then sideways, then upwards. To escape, it must slide along a long curved surface and lift the soil that lies at the sides. The largest pressure that the ground can take before this happens is its **ultimate bearing capacity**. Three things resist the escape: the cohesion along the sliding surface, the weight of the soil beside the footing, and the weight and friction of the moving soil itself. The classical formula has one term for each.

## Failure mechanism and formula

On this page **compression is positive**, as is usual in soil mechanics. Consider a long **strip footing** of width $B$ (in $\mathrm{m}$) with its base at depth $D$. The soil above the base level is treated as a mere load, the **surcharge** $q = \gamma D$, where $\gamma$ is its unit weight. Under a rough base the soil in **general shear failure** divides into three zones, shown in the figure:

1. an **active wedge**, which moves down with the footing;
2. a **fan**, in which the direction of the greatest compression turns from vertical to horizontal;
3. a **passive wedge**, which is pushed sideways and upwards against the surcharge.

The ultimate pressure at the base is written, following Terzaghi, as

$$
q_\text{ult} = c'N_c + q\,N_q + \tfrac12\gamma B\,N_\gamma .
$$

All pressures are in $\mathrm{kPa}$. The cohesion $c'$ and the friction angle $\varphi'$ come from the [shear strength of the soil](soil-shear-strength.md). The **bearing capacity factors** $N_c$, $N_q$ and $N_\gamma$ are pure numbers that depend on $\varphi'$. In the drained case, $q$ is the [effective](effective-stress.md) surcharge, and below the water table $\gamma$ becomes the buoyant unit weight $\gamma'$.

![Top: general shear failure under a strip footing 2 m wide, drawn to scale for a friction angle of 30 degrees and a weightless soil below the base. Zone 1 is the active wedge, zone 2 the fan, zone 3 the passive wedge. Bottom: the three bearing capacity factors used on this page, on a logarithmic scale.](../../../figures/structural-engineering/geotechnical-and-hydraulic-engineering/footing-failure-and-factors.svg)

## Where the factors come from

**Clay in undrained loading.** Here $\varphi = 0$ and the strength is $c_u$ everywhere, so the fan is a quarter of a circle of radius $r$ centred at the edge of the footing. Its two straight sides carry normal stresses $p_1$ (next to the active wedge) and $p_3$ (next to the passive one). Take moments of the forces on the fan about its centre. The shear stresses on the straight sides point through the centre and give nothing. The arc carries $c_u$ over a length $\pi r/2$. The weight of the fan is neglected (in undrained soil this does not change the result). Hence

$$
p_1\frac{r^2}{2} - p_3\frac{r^2}{2} = c_u\,\frac{\pi r}{2}\,r \quad\Rightarrow\quad p_1 = p_3 + \pi c_u .
$$

In both wedges the soil is failing, and the planes of greatest shear carry the mean of the principal stresses. In the passive wedge the vertical stress $q$ is the smaller one, so $p_3 = q + c_u$. In the active wedge the vertical stress $q_\text{ult}$ is the larger one, so $p_1 = q_\text{ult} - c_u$. Therefore

$$
q_\text{ult} = q + (2 + \pi)\,c_u ,
$$

which means $N_c = 5.14$ and $N_q = 1$.

**Soil with friction but no weight and no cohesion.** The curved edge of the fan is now a logarithmic spiral, $r = r_1e^{\theta\tan\varphi'}$. This curve is special: on it, the resultant of the normal stress and the friction points exactly at the centre, so the edge gives no moment. Balancing the two straight sides, $p_1r_1^2 = p_3r_3^2$, and since the fan spans a right angle,

$$
\frac{p_1}{p_3} = \left(\frac{r_3}{r_1}\right)^2 = e^{\pi\tan\varphi'} .
$$

On the failure planes that bound the wedges, the normal stress is the mean principal stress $s$ times $\cos^2\varphi'$, so the two values of $s$ are in the same ratio. In the passive wedge $q = s_3(1 - \sin\varphi')$ and in the active wedge $q_\text{ult} = s_1(1 + \sin\varphi')$. The quotient is

$$
N_q = \frac{q_\text{ult}}{q} = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}\,e^{\pi\tan\varphi'} .
$$

**Cohesion.** Adding $c'\cot\varphi'$ to every normal stress turns a soil with cohesion into one without. So $q_\text{ult} + c'\cot\varphi' = N_q(q + c'\cot\varphi')$, which gives $N_c = (N_q - 1)\cot\varphi'$. As $\varphi' \to 0$ this tends to $2 + \pi$, in agreement with the first case.

**Weight.** The factor $N_\gamma$ has no simple exact formula. Several approximations are in use. This page takes Meyerhof's, $N_\gamma = (N_q - 1)\tan(1.4\varphi')$.

Terzaghi's own factors came from a slightly different mechanism, in which the wedge under a rough base has sides inclined at $\varphi'$. They are somewhat larger:

| $\varphi'$ | $N_c$ | $N_q$ | $N_\gamma$ (Meyerhof) | $N_c$ (Terzaghi) | $N_q$ (Terzaghi) |
|---|---|---|---|---|---|
| $0^\circ$ | $5.14$ | $1$ | $0$ | $5.7$ | $1$ |
| $20^\circ$ | $14.8$ | $6.4$ | $2.9$ | $17.7$ | $7.4$ |
| $30^\circ$ | $30.1$ | $18.4$ | $15.7$ | $37.2$ | $22.5$ |
| $40^\circ$ | $75.3$ | $64.2$ | $93.7$ | $95.7$ | $81.3$ |

The growth is steep, so an error of a few degrees in $\varphi'$ matters more than the choice of formula.

## Worked example: a strip footing

Let $B = 2.0\unit{m}$ and $D = 1.5\unit{m}$, with $\gamma = 18\unit{kN/m^3}$, so $q = 27\unit{kPa}$.

**Dry sand**, $c' = 0$, $\varphi' = 30^\circ$:

$$
q_\text{ult} = 27 \times 18.40 + \tfrac12 \times 18 \times 2.0 \times 15.67 = 497 + 282 = 779\unit{kPa} .
$$

The pressure $q$ was already there before digging, so the factor of safety is usually applied to the net value. With a factor of 3, the allowable pressure is $(779 - 27)/3 + 27 = 278\unit{kPa}$, or about $555\unit{kN}$ per metre of strip.

**Water table at the base.** With $\gamma_\text{sat} = 20\unit{kN/m^3}$ the last term uses $\gamma' = 10.19\unit{kN/m^3}$ and falls from $282$ to $160\unit{kPa}$. The total is $656\unit{kPa}$, a loss of $16\%$.

**Saturated clay**, loaded quickly, $c_u = 60\unit{kPa}$: $q_\text{ult} = 5.14 \times 60 + 27 = 335\unit{kPa}$, and the allowable pressure is $308/3 + 27 = 130\unit{kPa}$. Here a wider footing gives no higher *pressure*, because $N_\gamma = 0$. In sand it does: with $B = 4\unit{m}$ the dry value becomes $1061\unit{kPa}$.

## When piles are needed

Suppose a wall brings $900\unit{kN}$ per metre onto clay with $c_u = 25\unit{kPa}$. The allowable net pressure is $5.14 \times 25/3 = 43\unit{kPa}$, so the strip would have to be $21\unit{m}$ wide. A shallow footing is then impractical. One alternative is a raft under the whole building. Another is a set of **piles**, slender columns that carry the load to deeper soil. A pile resists by friction on its shaft and by bearing at its tip:

$$
Q_\text{ult} = \alpha\,\bar c_u\,\pi dL + 9\,c_{u,b}\,\frac{\pi d^2}{4} .
$$

This is the common form for undrained clay. $\bar c_u$ is the average strength along the length $L$, $c_{u,b}$ the strength below the tip, and $\alpha$ an empirical adhesion factor, at most about 1. The factor $9$ replaces $5.14$ because the tip is deep and is not a strip. Take $d = 0.60\unit{m}$, $L = 20\unit{m}$, $\bar c_u = 50\unit{kPa}$, $\alpha = 0.7$ and $c_{u,b} = 80\unit{kPa}$. The shaft gives $1319\unit{kN}$ and the tip $204\unit{kN}$, in all $1523\unit{kN}$. Most of the resistance is on the shaft, so this is a *friction pile*. A pile resting on rock would instead be mainly *end-bearing*.

Piles are also chosen when settlement, scour or uplift rules out a shallow footing, even if its bearing capacity is sufficient.

## Checks, mistakes and limits

**Dimensions.** $\gamma B$ is $\mathrm{kN/m^3 \times m = kPa}$, like $c'$ and $q$.

**Limiting case.** On the surface of dry sand, with $c' = 0$, $q = 0$ and $B \to 0$, the formula gives zero: a very narrow load sinks at once. Burying the footing helps greatly, because $N_q$ multiplies the surcharge.

Mistakes to avoid:

- **Mixing drained and undrained quantities.** Use $c'$, $\varphi'$ with effective stresses, or $c_u$ with $\varphi = 0$ and total stresses.
- **Stopping at bearing capacity.** A foundation can be far from failure and still settle too much. Settlement often governs, for instance for wide footings on sand and for soft clay, where [consolidation](consolidation-of-clay.md) continues for years.
- **Counting on a surcharge that may be dug away.** A later trench beside the footing removes the term $qN_q$.

The formula is for a long strip with a central vertical load on uniform ground. Square and circular footings, inclined or eccentric loads and sloping ground need correction factors. Adding the three terms, each found for a different ideal soil, is itself an approximation. Loose or compressible soils may fail by **local** or **punching shear**, with large settlement and little heave, at pressures below the general shear value.

The same active and passive wedges, set beside a wall instead of below a footing, give the [earth pressures](earth-pressure-and-slope-stability.md) on retaining structures.
