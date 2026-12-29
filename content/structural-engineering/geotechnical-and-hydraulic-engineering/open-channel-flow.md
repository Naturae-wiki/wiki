---
id: structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow
title: "Open-channel flow"
summary: "Manning's equation, specific energy, critical depth, the Froude number and the hydraulic jump."
prerequisites: [fluid-dynamics/ideal-fluids/bernoullis-principle, fluid-dynamics/ideal-fluids/continuity-equation]
tags: [hydraulics, open-channel, froude-number, hydraulic-jump]
aliases: [correnti a superficie libera, moto nei canali, risalto idraulico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hydraulic jump"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hydraulic_jump
    license: CC-BY-SA-4.0
    note: "Checked in words: jump only for upstream Froude number above 1; depth ratio depends on it alone; weak jump at 1.7 to 2.5 with 5% to 15% loss, 45% to 70% at 4.5 to 9; length 4 to 6.2 downstream depths."
---

In a full pipe the water has nowhere to go but along, and its cross-section is fixed. In a river, a canal or a half-full sewer the surface is free, and the water chooses its own depth. The same flow can pass deep and slow or shallow and fast. Which one occurs depends on the slope, on the roughness and on what happens upstream and downstream. The key question is whether the water moves faster or slower than a small wave on its surface. If it is slower, news of an obstacle can travel upstream. If it is faster, the water meets the obstacle without warning, and it can return to slow flow through a violent step, the **hydraulic jump**.

## Uniform flow and Manning's equation

Let $Q$ be the discharge in $\mathrm{m^3/s}$, $A$ the area of the flow cross-section and $V = Q/A$ the mean velocity. The **wetted perimeter** $P$ is the length of bed and walls in contact with the water, and the **hydraulic radius** is $R = A/P$, in metres. For a rectangular channel of width $b$ and depth $y$, $A = by$ and $P = b + 2y$.

In **uniform flow** the depth and velocity do not change along the channel, so the water does not accelerate. Take a length $L$ on a small bed slope $S$. The pressure forces at the two ends cancel. The component of the weight along the bed balances the friction stress $\tau_0$ on the wetted surface:

$$
\rho gAL\,S = \tau_0\,PL \quad\Rightarrow\quad \tau_0 = \rho gRS .
$$

In rough turbulent flow the friction stress is proportional to $V^2$, so $V \propto \sqrt{RS}$. The remaining factor is empirical and grows slowly with $R$, about as $R^{1/6}$. This gives **Manning's equation**, in SI units

$$
V = \frac1n\,R^{2/3}S^{1/2}, \qquad Q = \frac An\,R^{2/3}S^{1/2} .
$$

The coefficient $n$ describes the roughness. It has units $\mathrm{s/m^{1/3}}$, which are often left out. Typical values are about $0.015$ for concrete and $0.03$ or more for natural streams. For a given $Q$, the depth that satisfies the equation is the **normal depth** $y_n$.

## Specific energy and critical depth

By [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md), with straight parallel streamlines the pressure is hydrostatic, so pressure head plus elevation has the same value $y$ at every point of the section, measured from the bed. The energy per unit weight relative to the bed is the **specific energy**

$$
E = y + \frac{V^2}{2g} = y + \frac{q^2}{2gy^2}, \qquad q = \frac Qb = Vy .
$$

$E$ is in metres. The second form is for a rectangular channel, uses the [continuity equation](../../fluid-dynamics/ideal-fluids/continuity-equation.md) and contains the discharge per unit width $q$, in $\mathrm{m^2/s}$.

For fixed $q$, $E$ is large when $y$ is small (kinetic energy) and when $y$ is large (depth), so there is a minimum between. Differentiate:

$$
\frac{\dd E}{\dd y} = 1 - \frac{q^2}{gy^3} = 1 - \mathrm{Fr}^2, \qquad \mathrm{Fr} = \frac{V}{\sqrt{gy}} .
$$

The **Froude number** $\mathrm{Fr}$ compares the velocity with $\sqrt{gy}$, the speed of long [waves in shallow water](../../fluid-dynamics/ideal-fluids/gravity-waves.md). The minimum is at $\mathrm{Fr} = 1$, at the **critical depth**

$$
y_c = \left(\frac{q^2}{g}\right)^{1/3}, \qquad E_\text{min} = y_c + \frac{y_c^3}{2y_c^2} = \tfrac32\,y_c .
$$

For any $E$ above the minimum there are two **alternate depths**:

- **subcritical**, $\mathrm{Fr} < 1$ and $y > y_c$: deep and slow, controlled from downstream;
- **supercritical**, $\mathrm{Fr} > 1$ and $y < y_c$: shallow and fast, controlled from upstream.

One consequence surprises many people. If the bed rises by a small smooth step, $E$ falls by the height of the step. On the subcritical branch this means that the depth *decreases* by more than the step, so the water surface dips.

## The hydraulic jump

When supercritical flow meets deep, slow water, the change happens over a short distance, with rolling eddies that destroy mechanical energy. Bernoulli's principle does not hold across it. Momentum still does. Take a level bed and neglect its friction over the short length of the jump. Per unit width, the pressure force on a section is $\tfrac12\rho gy^2$ and the momentum flux is $\rho qV = \rho q^2/y$. Their sum is the same on both sides:

$$
\tfrac12gy_1^2 + \frac{q^2}{y_1} = \tfrac12gy_2^2 + \frac{q^2}{y_2} .
$$

Bring the depths together and divide by $y_2 - y_1$, which is not zero:

$$
\tfrac12g(y_1 + y_2) = \frac{q^2}{y_1y_2} .
$$

Multiply by $2y_2/(gy_1^2)$ and use $q^2 = g\,y_1^3\,\mathrm{Fr}_1^2$. With $r = y_2/y_1$ this is $r^2 + r - 2\,\mathrm{Fr}_1^2 = 0$, whose positive root is

$$
\frac{y_2}{y_1} = \tfrac12\left(\sqrt{1 + 8\,\mathrm{Fr}_1^2} - 1\right) .
$$

The two depths are called **conjugate**. For the energy lost, insert $q^2/2g = y_1y_2(y_1 + y_2)/4$ in $\Delta E = E_1 - E_2$:

$$
\Delta E = (y_1 - y_2) + \frac{(y_1 + y_2)^2(y_2 - y_1)}{4y_1y_2} = \frac{(y_2 - y_1)^3}{4y_1y_2} .
$$

Since $\Delta E$ cannot be negative, $y_2 > y_1$. A jump goes from supercritical to subcritical flow, not the other way.

![Left: specific energy against depth for 2.85 square metres per second. The square marks critical flow. Points 1 and 2 are the two sides of the jump in the example: they have the same momentum function but different energies. Right: the jump, with the vertical scale doubled. The shape of the surface inside the jump is schematic.](../../../figures/structural-engineering/geotechnical-and-hydraulic-engineering/specific-energy-and-jump.svg)

## Worked example

A concrete channel has $b = 4.0\unit{m}$, $S = 0.001$ and $n = 0.015$. The water is $1.50\unit{m}$ deep in uniform flow.

1. $A = 6.0\unit{m^2}$, $P = 7.0\unit{m}$, $R = 0.857\unit{m}$.
2. $V = 0.857^{2/3}\sqrt{0.001}/0.015 = 1.90\unit{m/s}$, $Q = 11.4\unit{m^3/s}$ and $q = 2.85\unit{m^2/s}$.
3. $\mathrm{Fr} = 1.90/\sqrt{9.81 \times 1.50} = 0.50$: subcritical. The critical depth is $y_c = (2.853^2/9.81)^{1/3} = 0.94\unit{m}$ and $E_\text{min} = 1.41\unit{m}$.

Upstream, a sluice gate releases the same flow as a shallow fast sheet. Its depth grows slowly by friction. Where can it jump to $y_2 = 1.50\unit{m}$? The conjugate formula also works backwards, with $\mathrm{Fr}_2$:

$$
y_1 = \frac{1.50}{2}\left(\sqrt{1 + 8 \times 0.4959^2} - 1\right) = 0.542\unit{m} .
$$

There $V_1 = 5.27\unit{m/s}$ and $\mathrm{Fr}_1 = 2.28$. The jump stands where the sheet has reached this depth. The loss is

$$
\Delta E = \frac{(1.50 - 0.542)^3}{4 \times 0.542 \times 1.50} = 0.270\unit{m} .
$$

This is $14\%$ of $E_1 = 1.955\unit{m}$, in the range quoted for a weak jump, and corresponds to a power $\rho gQ\,\Delta E = 30\unit{kW}$. Direct subtraction agrees: $E_2 = 1.684\unit{m}$. For $\mathrm{Fr}_1$ between $4.5$ and $9$ the loss is about $45\%$ to $70\%$. This is why spillways of dams often end in a **stilling basin**, which holds the jump on a protected floor and spares the river bed.

## Checks, mistakes and limits

**Limiting case.** For $\mathrm{Fr}_1 = 1$ the formula gives $y_2 = y_1$ and $\Delta E = 0$: no jump.

**Dimensions.** $q^2/g$ is $(\mathrm{m^4/s^2})/(\mathrm{m/s^2}) = \mathrm{m^3}$, and its cube root is a length.

Mistakes to avoid:

- **Confusing alternate and conjugate depths.** Alternate depths have equal *energy*, conjugate depths equal *momentum function*. Here the depth alternate to $1.50\unit{m}$ is $0.63\unit{m}$, not $0.54\unit{m}$.
- **Using the depth instead of the hydraulic radius.** They are close only in wide channels. Here $R = 0.86\unit{m}$ while $y = 1.50\unit{m}$.
- **Trusting $n$ too much.** Halving $n$ doubles $V$ at the same depth. In natural rivers $n$ is uncertain and varies with depth, vegetation and season.

Manning's equation holds for uniform, fully rough turbulent flow. When the depth varies gradually, it is applied locally to the slope of the energy line. The formulas with $q$ are for rectangular sections, and the slope must be small for the pressure to be hydrostatic. The [Reynolds number](../../fluid-dynamics/viscous-fluids/reynolds-number.md) of the channel here is in the millions, so viscosity matters far less than gravity. The jump itself resembles a [shock wave](../../fluid-dynamics/compressible-flow/shock-waves.md) in a gas, with the Froude number in the place of the Mach number.
