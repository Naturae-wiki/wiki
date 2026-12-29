---
id: aerospace-engineering/flight-mechanics/steady-level-flight
title: Steady flight performance
summary: Lift equals weight and thrust equals drag, the drag polar, best glide, minimum power and climb rate.
prerequisites: [aerospace-engineering/aerodynamics/finite-wings-and-induced-drag, aerospace-engineering/aerodynamics/standard-atmosphere]
tags: [flight-performance, drag-polar, glide, climb, flight-mechanics]
aliases: [volo rettilineo uniforme, polare del velivolo, prestazioni del velivolo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Drag curve"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Drag_curve
    license: CC-BY-SA-4.0
    note: "Checked: parabolic polar, power, climb rate, glide angle, effect of wind and weight. The article swaps the lift coefficients for propeller range and endurance; the page's values follow by derivation."
---

An aircraft that flies straight at constant speed has no acceleration, so the forces on it cancel. In level flight the lift holds up the weight and the thrust balances the drag. This simple balance answers many practical questions. Weight fixes the lift; lift and speed fix the drag; drag fixes the thrust and the power the engine must supply. The key fact is that drag does not simply grow with speed. Flying slowly is also expensive, because the wing must then push a small amount of air down strongly. Between the two extremes lies a speed of least drag, and near it lie the best speeds for gliding and, with a propeller, for climbing.

## Balance of forces and the drag polar

Let $W = mg$ be the weight, $L$ the lift, $D$ the drag and $T$ the thrust, all in $\mathrm{N}$. We take the thrust along the flight path, and call $\gamma$ the angle of the path above the horizontal. Resolving the forces across and along the path,

$$
L = W\cos\gamma, \qquad T = D + W\sin\gamma .
$$

In level flight $\gamma = 0$, so $L = W$ and $T = D$. With wing area $S$, speed $V$ relative to the air and air density $\rho$ from the [standard atmosphere](../aerodynamics/standard-atmosphere.md), the coefficients are defined by $L = qSC_L$ and $D = qSC_D$, where $q = \tfrac12\rho V^2$. Setting $L = W$ gives the speed for a chosen lift coefficient:

$$
V = \sqrt{\frac{2W}{\rho SC_L}} .
$$

A large $C_L$ (nose high) means slow flight. The largest value, $C_{L,\text{max}}$, sets the stall speed.

The relation between $C_D$ and $C_L$ is the **drag polar**. A good approximation for many aircraft below the drag rise near the speed of sound is

$$
C_D = C_{D0} + KC_L^2, \qquad K = \frac{1}{\pi e A\!R} .
$$

The **zero-lift drag** $C_{D0}$ comes mainly from friction and pressure drag. The second term has the form of the [induced drag](../aerodynamics/finite-wings-and-induced-drag.md) of a wing of aspect ratio $A\!R$. For a whole aircraft $e$ also absorbs the part of the friction and pressure drag that grows with lift, so it is lower than the value for the wing alone.

## The speed of minimum drag

Insert $C_L = W/(qS)$ in $D = qS(C_{D0} + KC_L^2)$:

$$
D = qSC_{D0} + \frac{KW^2}{qS} .
$$

The first term grows as $V^2$, the second falls as $1/V^2$. Their product, $C_{D0}KW^2$, does not depend on speed, and the sum of two positive numbers with a fixed product is least when they are equal. So at minimum drag

$$
C_{D0} = KC_L^2, \qquad C_{L,\text{md}} = \sqrt{\frac{C_{D0}}{K}}, \qquad D_\text{min} = 2W\sqrt{KC_{D0}} .
$$

Since $L = W$, minimum drag means maximum **lift-to-drag ratio** $E = L/D = C_L/C_D$:

$$
E_\text{max} = \frac{W}{D_\text{min}} = \frac{1}{2\sqrt{KC_{D0}}} .
$$

## The speed of minimum power

The power needed to move against the drag is $P = DV$, in $\mathrm{W}$. Write it as $P = aV^3 + b/V$, with $a = \tfrac12\rho SC_{D0}$ and $b = 2KW^2/(\rho S)$. At the minimum the derivative is zero:

$$
3aV^2 - \frac{b}{V^2} = 0 \quad\Rightarrow\quad aV^2 = \frac13\,\frac{b}{V^2} .
$$

The zero-lift drag is now one third of the induced drag, that is $KC_L^2 = 3C_{D0}$ and $C_{L,\text{mp}} = \sqrt3\,C_{L,\text{md}}$. Because $V \propto 1/\sqrt{C_L}$,

$$
V_\text{mp} = \frac{V_\text{md}}{3^{1/4}} = 0.760\,V_\text{md} .
$$

At this speed $C_D = 4C_{D0}$, so $E = \sqrt3\,C_{L,\text{md}}/(4C_{D0}) = \tfrac{\sqrt3}{2}E_\text{max} = 0.866\,E_\text{max}$. The aircraft has more drag than at $V_\text{md}$, but it moves more slowly, and the product is smaller.

![A light aircraft of mass 1100 kg at sea level, drawn from the stall speed upwards. Left: total drag (solid) is the sum of zero-lift drag (dashed) and induced drag (dash-dotted), and is least where the two are equal. Right: power required (solid) against power available (dashed). The square marks minimum power and the circle minimum drag, where a line from the origin (dotted) touches the curve.](../../../figures/aerospace-engineering/flight-mechanics/drag-and-power-curves.svg)

The tangent in the figure is not a coincidence. The slope of a line from the origin to a point of the curve is $P/V = D$, and the smallest slope belongs to the line that just touches.

## Glide and climb

**Glide.** Without thrust the path descends at an angle $\gamma_\text{g}$ below the horizontal, with $L = W\cos\gamma_\text{g}$ and $D = W\sin\gamma_\text{g}$. Dividing,

$$
\tan\gamma_\text{g} = \frac{D}{L} = \frac1E .
$$

In still air the distance covered from height $h$ is $hE$, which is greatest at $E_\text{max}$. The **sink rate** is $V\sin\gamma_\text{g} = DV/W$. For small angles this is the level-flight power divided by the weight, so the longest time in the air is found at $V_\text{mp}$, while the longest distance is found at $V_\text{md}$.

**Climb.** Multiply $T = D + W\sin\gamma$ by $V$. The vertical speed is $V\sin\gamma$, so the **rate of climb** is

$$
V\sin\gamma = \frac{TV - DV}{W} .
$$

It is the excess power divided by the weight: energy not used against drag raises the aircraft. The *angle* of climb depends instead on the excess thrust, $\sin\gamma = (T - D)/W$. In computing $D$ we use the level-flight value; this is accurate for gentle climbs, where $\cos\gamma \approx 1$.

## Worked example: a light aircraft

Take $m = 1100\unit{kg}$, so $W = 10\,787\unit{N}$; $S = 16\unit{m^2}$, $A\!R = 7.5$, $e = 0.80$, $C_{D0} = 0.030$, $C_{L,\text{max}} = 1.5$. The propeller delivers $95\unit{kW}$ of useful power, taken as independent of speed. At sea level $\rho = 1.225\unit{kg/m^3}$.

1. $K = 1/(\pi\cdot0.80\cdot7.5) = 0.0531$ and $E_\text{max} = 1/(2\sqrt{0.0531\cdot0.030}) = 12.5$.
2. Minimum drag: $C_L = \sqrt{0.030/0.0531} = 0.752$, $V_\text{md} = 38.3\unit{m/s}$, $D_\text{min} = 10\,787/12.5 = 861\unit{N}$.

| | $V$ | $C_L$ | $D$ | $P = DV$ | $E$ |
|---|---|---|---|---|---|
| stall | $27.1\unit{m/s}$ | $1.50$ | | | |
| minimum power | $29.1\unit{m/s}$ | $1.30$ | $994\unit{N}$ | $28.9\unit{kW}$ | $10.9$ |
| minimum drag | $38.3\unit{m/s}$ | $0.752$ | $861\unit{N}$ | $32.9\unit{kW}$ | $12.5$ |
| cruise | $55.0\unit{m/s}$ | $0.364$ | $1098\unit{N}$ | $60.4\unit{kW}$ | $9.8$ |

3. Best rate of climb, at $V_\text{mp}$: $(95\,000 - 28\,890)/10\,787 = 6.1\unit{m/s}$. At cruise speed it is $3.2\unit{m/s}$.
4. Top speed: the required power reaches $95\unit{kW}$ at $66\unit{m/s}$.
5. Engine off at $1000\unit{m}$ in still air: at $V_\text{md}$ the aircraft glides $12.5\unit{km}$ at an angle of $4.6^\circ$, sinking at about $3.1\unit{m/s}$. At $V_\text{mp}$ it sinks at $2.7\unit{m/s}$ but covers $10.9\unit{km}$.

The minimum-power speed is only $7\,\%$ above the stall here, so pilots climb somewhat faster. The real curve also departs from the parabolic polar close to stall.

## Checks, mistakes and connections

- **Dimensions.** Excess power over weight is $\mathrm{W/N} = \mathrm{m/s}$, a speed. $K$, $C_{D0}$ and $E$ are pure numbers.
- **Limits.** For large $V$ the drag tends to $qSC_{D0}$ and the power grows as $V^3$. If $C_{D0} \to 0$, the best speed grows without limit, because only induced drag is left.
- **Effect of altitude.** At fixed $C_L$ the drag does not change, since $D = W/E$, but the true airspeed and the power grow as $1/\sqrt\rho$. At $3000\unit{m}$ ($\rho = 0.909\unit{kg/m^3}$) both are $16\,\%$ higher. As engine power usually falls with density, the climb rate shrinks and becomes zero at the **ceiling**.
- **"A heavier glider glides less far."** In still air $E_\text{max}$ does not contain $W$. Added weight raises the best speed and the sink rate, not the best angle, apart from small Reynolds number effects.
- **"Pull the nose up to stretch the glide."** Below $V_\text{md}$ this increases the drag and steepens the path.
- **"Lift must exceed weight to climb."** In a steady climb $L = W\cos\gamma$, slightly less than the weight. Climbing needs excess power.
- **Wind.** The formulas use speed relative to the air. A headwind raises the speed for the longest glide over the ground.
- **Jets and propellers.** The thrust of a jet varies less with speed than that of a propeller, so its power available rises with $V$ and its best climb speed lies well above $V_\text{mp}$.

Combining this balance with fuel consumption gives the [Breguet range equation](breguet-range-equation.md). Whether the balance is stable is the question of [aircraft stability](aircraft-stability.md), and turns, where lift exceeds weight, lead to the load factors in [aircraft structures and flutter](aircraft-structures-and-flutter.md).
