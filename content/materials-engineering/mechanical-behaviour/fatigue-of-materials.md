---
id: materials-engineering/mechanical-behaviour/fatigue-of-materials
title: "Fatigue of materials"
summary: "Failure under repeated loads: S-N curves, mean stress, Miner's rule and crack growth by the Paris law."
prerequisites: [materials-engineering/mechanical-behaviour/tensile-test, continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics]
tags: [fatigue, s-n-curve, miner-rule, paris-law, crack-growth]
aliases: ["fatica dei materiali", "curva di Wöhler", "legge di Paris"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Fatigue (material)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fatigue_(material)
    license: CC-BY-SA-4.0
    note: "Compared: Basquin's law with 2N reversals, Miner's rule and its limits, Goodman line, fatigue limit, threshold, short cracks, scatter. The article names the Paris law but does not give its formula."
---

Bend a paper clip once and it holds. Bend it back and forth in the same place and it soon breaks, although no single bend was enough to break it. Machine parts can fail in a similar way at much smaller stresses, even below the yield strength, after thousands or millions of load cycles. This is **fatigue**. At some weak point, such as a scratch, a hole edge or an inclusion, the metal deforms plastically a little in each cycle, and a small crack forms. Each further cycle lengthens the crack slightly. When the remaining section can no longer carry the load, the part breaks suddenly, often with little visible warning. The [tensile test](tensile-test.md) measures resistance to one slow pull. Fatigue asks a different question: how many cycles can the part survive?

## Describing a cycle and its life

Let the stress vary regularly between $\sigma_\text{max}$ and $\sigma_\text{min}$, with tension positive. The **stress amplitude**, **mean stress**, **stress range** and **stress ratio** are

$$
\sigma_a = \frac{\sigma_\text{max} - \sigma_\text{min}}{2}, \quad
\sigma_m = \frac{\sigma_\text{max} + \sigma_\text{min}}{2}, \quad
\Delta\sigma = 2\sigma_a, \quad
R = \frac{\sigma_\text{min}}{\sigma_\text{max}} .
$$

The first three are in $\mathrm{MPa}$ and $R$ has no unit. A rotating shaft under a steady bending moment has $\sigma_m = 0$ and $R = -1$: each surface point passes from tension to equal compression in every turn.

Tests at several amplitudes give the number of cycles to failure $N$ for each one. The plot of $\sigma_a$ against $N$ is the **S-N curve**, or Wöhler curve. For long lives, where the deformation is mostly elastic, many metals follow a straight line on logarithmic axes, called **Basquin's law**:

$$
\sigma_a = \sigma_f'\,(2N)^b \qquad (\sigma_m = 0) .
$$

The fatigue strength coefficient $\sigma_f'$ is in $\mathrm{MPa}$, and the exponent $b$ is a negative number without unit, often near $-0.1$. The factor 2 counts load reversals, two per cycle. Solving for the life,

$$
N = \frac12\left(\frac{\sigma_a}{\sigma_f'}\right)^{1/b} .
$$

With $b = -0.11$ the exponent $1/b$ is $-9.1$, so an amplitude $10\%$ higher multiplies the life by $1.1^{-9.1} = 0.42$. A small error in stress is a large error in life.

Many steels tested in air show a nearly flat curve beyond about $10^6$ to $10^7$ cycles. The stress there is the **fatigue limit**. Aluminium alloys generally show no such plateau, so a **fatigue strength** at a stated number of cycles is quoted instead.

## Mean stress and varying loads

A tensile mean stress holds cracks open and shortens life. A simple empirical correction, the **Goodman relation**, replaces the real cycle by an amplitude $\sigma_{ar}$ with zero mean that gives the same life. It assumes that the permitted amplitude falls linearly from $\sigma_{ar}$ at zero mean to zero when the mean equals the tensile strength $R_m$:

$$
\frac{\sigma_a}{\sigma_{ar}} + \frac{\sigma_m}{R_m} = 1
\quad\Rightarrow\quad
\sigma_{ar} = \frac{\sigma_a}{1 - \sigma_m/R_m} \qquad (0 \le \sigma_m < R_m) .
$$

Real loads also change in size. Suppose that $n_i$ cycles are applied at level $i$, where the life would be $N_i$. **Miner's rule** assumes that each cycle uses the same fraction $1/N_i$ of the life, whatever came before it. The fractions add to the damage $D$, and failure is predicted when

$$
D = \sum_i \frac{n_i}{N_i} = 1 .
$$

With a single level this gives $n = N$, as it must.

![Fatigue of the model aluminium alloy used in this page. Left: stress amplitude against cycles to failure on logarithmic axes, for zero mean stress (solid) and for a mean stress of 150 MPa (dashed); the dot is the small cycle of the worked example. Right: crack length against number of cycles for initial cracks of 1 mm (solid) and 0.5 mm (dashed). Crosses mark fracture at the critical length, 21.6 mm (dotted line).](../../../figures/materials-engineering/mechanical-behaviour/sn-curve-and-crack-growth.svg)

## Growth of a crack: the Paris law

The S-N curve does not say how long the crack is at any moment. For that, use the stress intensity factor of [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md), $K = Y\sigma\sqrt{\pi a}$, where $a$ is the crack length and $Y$ a dimensionless geometry factor. In a cycle it changes by

$$
\Delta K = Y\,\Delta\sigma\,\sqrt{\pi a} ,
$$

in $\mathrm{MPa\,\sqrt{m}}$. If part of the cycle is compressive, usually only the tensile part is counted, because the crack is then closed. Over a middle range of $\Delta K$, measured growth per cycle follows the **Paris law**

$$
\frac{\dd a}{\dd N} = C\,(\Delta K)^m ,
$$

where $C$ and $m$ are fitted to tests. For metals $m$ is commonly between 2 and 4. The unit of $C$ depends on $m$: it is $\mathrm{m/cycle}$ divided by $(\mathrm{MPa\,\sqrt{m}})^m$.

To find the life, let $a_0$ be the initial length and $a_c$ the final one, and take $Y$ and $\Delta\sigma$ as constant. Insert $\Delta K$ and separate the variables:

$$
N = \int_{a_0}^{a_c}\frac{\dd a}{C\,(Y\Delta\sigma\sqrt\pi)^m\,a^{m/2}} .
$$

For $m \ne 2$ the integral of $a^{-m/2}$ is $a^{1-m/2}/(1 - m/2)$, so

$$
N = \frac{a_0^{\,1-m/2} - a_c^{\,1-m/2}}{(m/2 - 1)\,C\,(Y\Delta\sigma\sqrt\pi)^m} .
$$

The crack becomes unstable when $K$ at maximum stress reaches the fracture toughness $K_{Ic}$, which gives

$$
a_c = \frac1\pi\left(\frac{K_{Ic}}{Y\sigma_\text{max}}\right)^2 .
$$

## Worked example

The data are invented but realistic for an aluminium alloy: $R_m = 480\unit{MPa}$, $\sigma_f' = 850\unit{MPa}$, $b = -0.11$, $C = 1.0\times10^{-10}$ in the units above, $m = 3$ and $K_{Ic} = 35\unit{MPa\,\sqrt{m}}$.

**Smooth part.** In each block of service the stress makes 20 small cycles from $30$ to $270\unit{MPa}$ and one large cycle from $30$ to $330\unit{MPa}$.

| Cycle | $\sigma_a$ (MPa) | $\sigma_m$ (MPa) | $\sigma_{ar}$ (MPa) | $N_i$ | Damage per block |
|---|---|---|---|---|---|
| small, 20 times | 120 | 150 | 174.5 | $8.89\times10^5$ | $2.25\times10^{-5}$ |
| large, once | 150 | 180 | 240 | $4.92\times10^4$ | $2.03\times10^{-5}$ |

The total is $4.28\times10^{-5}$ per block, so Miner's rule predicts $1/D = 23\,400$ blocks. The one large cycle does $47\%$ of the damage. Without the mean stress, the small cycle would have a life of $2.7\times10^7$ cycles, about 30 times longer.

**Cracked part.** A wide plate has an edge crack with $a_0 = 1.0\unit{mm}$, $Y = 1.12$, and stress cycling from $0$ to $120\unit{MPa}$. The critical length is

$$
a_c = \frac1\pi\left(\frac{35}{1.12\cdot120}\right)^2 = 0.0216\unit{m} = 21.6\unit{mm} .
$$

At the start $\Delta K = 7.53\unit{MPa\,\sqrt{m}}$ and the crack grows by $4.3\times10^{-8}\unit{m}$ per cycle. With $C(Y\Delta\sigma\sqrt\pi)^3 = 1.352\times10^{-3}\unit{m^{-1/2}}$ per cycle, the life is

$$
N = \frac{2\,(0.0010^{-1/2} - 0.0216^{-1/2})}{1.352\times10^{-3}} = 3.67\times10^4 .
$$

After half of these cycles the crack is only $2.7\unit{mm}$ long. Most of the life passes while it is short and hard to find. Starting from $0.5\unit{mm}$ gives $5.61\times10^4$ cycles, $53\%$ more. Doubling $K_{Ic}$ makes $a_c$ four times longer, but the life increases by only $14\%$.

**Dimensions and limit.** For $m = 3$ the numerator is in $\mathrm{m^{-1/2}}$, as is the denominator per cycle, so $N$ is a pure count. As $a_0 \to a_c$ the life goes to zero.

## Common mistakes and limits

- **"Below the yield strength a part is safe."** Local stresses at notches exceed the nominal stress. See [stress concentrations](../../structural-engineering/strength-of-materials/stress-concentrations.md).
- **Using laboratory curves directly.** Rough surfaces, notches, large size and corrosion lower fatigue strength. A fatigue limit found in air can disappear in a corrosive environment.
- **Treating $N$ as exact.** Nominally equal specimens scatter widely in life, so design uses curves with a stated probability of survival.
- **Trusting $D = 1$.** Miner's rule ignores the order of loads. Measured damage at failure can lie well below or above 1.
- **Applying the Paris law everywhere.** Below a threshold $\Delta K_\text{th}$ long cracks practically stop growing. Near $K_{Ic}$ they grow faster than the law predicts. Very short cracks can grow faster than their $\Delta K$ suggests.
- **Mixing units of $C$.** Values for lengths in millimetres or stresses in other units must be converted together with $m$.

Fatigue sets the dimensions of many [shafts](../../mechanical-engineering/machine-elements/shaft-design.md), [springs](../../mechanical-engineering/machine-elements/helical-springs.md) and [rolling bearings](../../mechanical-engineering/machine-elements/rolling-bearings.md). Crack-growth calculations decide how often a structure must be inspected with [nondestructive testing](nondestructive-testing.md). At high temperature, fatigue can combine with [creep](creep-of-materials.md).
