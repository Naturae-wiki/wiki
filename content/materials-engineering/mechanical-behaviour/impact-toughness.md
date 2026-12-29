---
id: materials-engineering/mechanical-behaviour/impact-toughness
title: "Impact toughness and brittle transition"
summary: "Energy absorbed in a Charpy test, the ductile-to-brittle transition of steels, and brittle failures of ships."
prerequisites: [materials-engineering/mechanical-behaviour/tensile-test, continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics]
tags: [charpy-test, toughness, brittle-fracture, transition-temperature, steel]
aliases: ["resilienza", "prova Charpy", "transizione duttile-fragile"]
references:
  - title: "Charpy impact test"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Charpy_impact_test"
    license: "CC-BY-SA-4.0"
    note: "Checked: specimen 10 x 10 x 55 mm, 2 mm V-notch, energy from pendulum heights, transition definitions, bcc against fcc metals, counts of fractured welded ships."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A strip of mild steel bends double at room temperature. Cut a notch in it, cool it well below zero and hit it with a hammer, and it can snap with almost no bending. The steel is the same, and in a slow [tensile test](tensile-test.md) the cold bar would even be *stronger*. What has changed is the energy needed to break it. A metal that deforms before breaking absorbs a lot of energy, and one that splits along crystal planes absorbs little. **Impact toughness** measures this energy for a notched bar under a blow. In many steels it drops sharply over a small range of temperature, the **ductile-to-brittle transition**.

## The Charpy test

A bar of $10\times10\times55\unit{mm}$ has a notch in the middle of one side, most often a V-notch $2\unit{mm}$ deep. It rests against two supports, and a heavy pendulum strikes it on the face opposite the notch, so that the notch opens in tension. The pendulum breaks the bar and swings on. The energy it has lost is the **absorbed energy** $W$, in $\mathrm{J}$.

Let the pendulum have mass $m$ and let its centre of mass be at distance $R$ from the axis. At an angle $\theta$ from the vertical, that centre is $R(1-\cos\theta)$ above its lowest point. The pendulum is released at rest from the angle $\alpha$ and stops for an instant at the angle $\beta$ on the other side. In both positions the kinetic energy is zero, so the energy lost is the difference of potential energy:

$$
W = mgR(1-\cos\alpha) - mgR(1-\cos\beta) = mgR\,(\cos\beta - \cos\alpha) .
$$

With $m$ in $\mathrm{kg}$, $g$ in $\mathrm{m/s^2}$ and $R$ in $\mathrm{m}$, $W$ is in joules. If nothing is absorbed, $\beta=\alpha$ and $W=0$. If the pendulum stops at the bottom, $\beta=0$ and $W$ is the full capacity of the machine. The energy lost to friction and air is measured with a free swing and subtracted.

The fracture surface tells the same story. **Ductile** areas look dull and fibrous, because the metal tore after plastic flow. **Cleavage** areas are bright and faceted, because the crystals split along planes.

## The transition curve

Tests at several temperatures give a curve like the one on the right of the figure. At high temperature the energy settles on an **upper shelf**, at low temperature on a **lower shelf**. Scattered data are often fitted with a smooth function,

$$
W(T) = \frac{W_u+W_l}{2} + \frac{W_u-W_l}{2}\,\tanh\frac{T-T_0}{C} ,
$$

where $W_u$ and $W_l$ are the shelf energies, $T_0$ is the midpoint and $C$, in kelvin, sets the width. It is a description of the data, not a law.

The transition has a width, so its temperature is a matter of definition. Common choices are the midpoint between the shelves, the temperature at which half of the fracture surface is cleavage, and the temperature at which $W$ reaches a fixed value such as $27\unit{J}$. They can give different numbers for one steel, so a quoted transition temperature needs its definition.

![Left: peak tensile stress in a model steel against temperature. Brittle fracture is expected where a curve lies above the dashed cleavage stress. The notch and the high strain rate each move the crossing to a higher temperature. Right: Charpy energy of the same model steel, with the point where it reaches 27 J and the midpoint between the shelves.](../../../figures/materials-engineering/mechanical-behaviour/charpy-brittle-transition.svg)

## Why steels become brittle

Two ways of failing compete, and the one that needs less stress occurs first.

- **Plastic flow** needs the [dislocations](../../continuum-mechanics/stress-and-constitutive-laws/dislocations.md) to move. In body-centred cubic metals such as ferritic steel, thermal vibration helps them considerably, so the yield strength $\sigma_y$ rises steeply on cooling.
- **Cleavage** needs a tensile stress $\sigma_c$ large enough to drive a microscopic crack through the crystals. In a simple model it hardly depends on temperature.

In a smooth bar the greatest tensile stress at yield is $\sigma_y$ itself. Below a notch the surrounding metal prevents sideways contraction, so tension acts in all three directions. Yielding depends on differences of stress, therefore the peak tensile stress can rise to $c\,\sigma_y$, with a **constraint factor** $c$ above 1; it is about $2.5$ for a deep, sharp notch. Brittle fracture is expected when

$$
c\,\sigma_y(T,\dot\varepsilon) \ge \sigma_c .
$$

The strain rate $\dot\varepsilon$ appears because fast loading leaves less time for thermal help and raises $\sigma_y$. The three factors that favour brittleness follow at once: **low temperature**, **a notch or crack**, and **rapid loading**. The Charpy test combines the last two on purpose.

Take a model steel with

$$
\sigma_y = 300 + 1000\,e^{-T_K/120}\unit{MPa}, \qquad \sigma_c = 1200\unit{MPa},
$$

where $T_K$ is the temperature in kelvin. Setting $c\,\sigma_y=\sigma_c$ gives $T_K=-120\ln[(\sigma_c/c-300)/1000]$.

| Case | Yield strength needed | Transition |
|---|---|---|
| smooth bar, slow ($c=1$) | $1200\unit{MPa}$ | $-260\,^\circ\mathrm{C}$ |
| notch, slow ($c=2.5$) | $480\unit{MPa}$ | $-67\,^\circ\mathrm{C}$ |
| notch, impact ($\sigma_y$ higher by $60\unit{MPa}$) | $480\unit{MPa}$ | $-19\,^\circ\mathrm{C}$ |

The tensile test alone would suggest a safe steel. Many face-centred cubic metals, such as copper, aluminium, nickel and austenitic stainless steel, have a yield strength that depends less on temperature, and they generally show no sharp transition. This is one reason for using them in very cold equipment.

## Worked example

**Reading the machine.** A pendulum has $m=21.65\unit{kg}$, $R=0.80\unit{m}$ and $\alpha=140^\circ$. It falls through $h=0.80(1-\cos140^\circ)=1.413\unit{m}$, so its capacity is $mgh=300\unit{J}$. If its mass is treated as concentrated at $R$, it arrives at $\sqrt{2gh}=5.3\unit{m/s}$. With a specimen it stops at $\beta=110^\circ$:

$$
W = 21.65\cdot9.81\cdot0.80\,(\cos110^\circ-\cos140^\circ) = 72.0\unit{J} .
$$

In a free swing it reaches $139.2^\circ$, which is a loss of $1.5\unit{J}$. The specimen absorbed about $70.5\unit{J}$.

**Using the curve.** The model steel has $W_u=150\unit{J}$, $W_l=6\unit{J}$, $T_0=-10\,^\circ\mathrm{C}$ and $C=30\unit{K}$. At $20\,^\circ\mathrm{C}$ the formula gives $133\unit{J}$, at $0\,^\circ\mathrm{C}$ it gives $101\unit{J}$, and at $-40\,^\circ\mathrm{C}$ only $23\unit{J}$. Solving $W=27\unit{J}$ gives $T=-37\,^\circ\mathrm{C}$, which is $27$ degrees below the midpoint: the two definitions disagree by almost the whole of $C$.

**What it means for a crack.** Suppose the fracture toughness of a plate falls from $150$ to $50\unit{MPa\,\sqrt{m}}$ through the transition, and the stress is $150\unit{MPa}$. From [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md), the critical half-length of a central crack is $a_c=(K_c/\sigma)^2/\pi$. It falls from $318\unit{mm}$ to $35\unit{mm}$, nine times less. A crack that was tolerable in summer can run in winter.

## Brittle failures of ships

Welded steel ships of the Second World War made the problem visible on a large scale. A Navy board examined $4694$ of them and found that $970$ had suffered fractures. The *SS John P. Gaines* broke in two without warning. The analysis above shows which ingredients matter: a steel whose transition lies near the service temperature, a stress concentration or weld defect where a crack can start, and a continuous path for it. Welding joins plates into one piece, so a crack can pass from plate to plate, whereas in a riveted hull it may stop at a plate edge.

## Common mistakes and limits

- **"Strong means tough."** Cooling raises the strength of steel and can lower its toughness. Many hardening treatments do the same.
- **Putting $W$ into a strength calculation.** Charpy energy includes starting and spreading the fracture in one small bar. It is not $K_{Ic}$; formulas that connect them are empirical and hold for the steels they were fitted to.
- **Comparing different specimens.** Energies of thinner bars or U-notches do not convert by simple proportion to area, because the constraint changes.
- **"Above the transition temperature the steel is safe."** Thick plates and sharp cracks have more constraint than a small bar and can be brittle at a higher temperature.
- **Taking $c$ as a constant.** It depends on geometry and hardening, so the model explains trends rather than predicting values.

Finer grains are especially useful because they raise yield strength and lower the transition temperature together; other ways of [strengthening metals](../microstructure-and-metals/strengthening-of-metals.md) often raise it. The [heat treatment of steel](../microstructure-and-metals/heat-treatment-of-steel.md) is largely a search for a good balance. Slow growth of a crack towards its critical length is the subject of [fatigue](fatigue-of-materials.md).
