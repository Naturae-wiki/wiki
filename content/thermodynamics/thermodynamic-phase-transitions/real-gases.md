---
id: thermodynamics/thermodynamic-phase-transitions/real-gases
title: "Real gases"
summary: "Deviations from ideal behaviour, the compressibility factor and the isotherms of a real gas."
prerequisites: [thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [thermodynamics, real-gases, equation-of-state]
references:
  - title: "Compressibility factor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Compressibility_factor"
    license: "CC-BY-SA-4.0"
    note: "Table of measured Z of air (200, 300 and 1000 K, 1 to 500 bar), used in the text and the figure; Boyle temperature of nitrogen."
aliases: [gas reali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The ideal gas law treats molecules as points that ignore one another. Real molecules have a size, and they attract each other when they come close. In the air of a room this hardly matters, because neighbours are about ten diameters apart. Compress the gas a hundredfold, or cool it, and it matters a great deal: the pressure is no longer $nRT/V$, and in the end the gas turns into a liquid, which an ideal gas never does. The picture to keep in mind is a contest between two effects, **attraction**, which makes the gas easier to compress, and **size**, which makes it harder.

## Compressibility factor

The departure from the [ideal gas law](../temperature-and-heat/ideal-gas-law.md) is measured by the **compressibility factor**

$$
Z = \frac{pV}{nRT} = \frac{V}{V_\text{ideal}} ,
$$

where $p$ is the pressure in pascals, $V$ the volume in cubic metres, $n$ the amount in moles, $T$ the absolute temperature in kelvins and $R = 8.314\unit{J/(mol\,K)}$. $Z$ is a pure number. The second form follows because $V_\text{ideal} = nRT/p$ is the volume that an ideal gas would have at the same pressure and temperature. So $Z = 0.9$ means that the gas takes up $10\%$ less room than expected, and $Z = 1$ that it is behaving ideally.

![Compressibility factor $Z = pV/(nRT)$ versus pressure at several temperatures, computed with the van der Waals model for nitrogen: below 1 where attraction dominates, above 1 at high pressure.](../../../figures/thermodynamics/thermodynamic-phase-transitions/compressibility-factor.svg)

The curves start at $Z = 1$ at zero pressure. At low temperature they dip below $1$ and then climb above it; at high temperature they rise from the start.

## The forces behind it

The interaction of two neutral molecules a distance $r$ apart is described by a potential energy $u(r)$. A common model for simple molecules is the **Lennard-Jones potential**,

$$
u(r) = 4\varepsilon\left[\left(\frac\sigma r\right)^{12} - \left(\frac\sigma r\right)^6\right] ,
$$

with $\varepsilon$ an energy and $\sigma$ a length. The term in $r^{-12}$ is a convenient stand-in for the steep repulsion between overlapping electron clouds. The term in $-r^{-6}$ is the attraction between fluctuating electric dipoles.

![Left: Lennard-Jones potential energy of two argon atoms against distance, in kelvins; σ is where it crosses zero and ε is the depth of the well. Right: measured compressibility factor of air against pressure. At 200 K (circles) attraction pulls it down to 0.81 before the size of the molecules takes over; at 300 K (squares) the dip is slight; at 1000 K (triangles) there is none.](../../../figures/thermodynamics/thermodynamic-phase-transitions/lennard-jones-and-measured-z.svg)

To find the minimum, set the derivative to zero:

$$
\frac{\dd u}{\dd r} = 4\varepsilon\left(-\frac{12\,\sigma^{12}}{r^{13}} + \frac{6\,\sigma^6}{r^7}\right) = 0 \quad\Rightarrow\quad r^6 = 2\sigma^6 ,
$$

so $r_\text{min} = 2^{1/6}\sigma \approx 1.12\,\sigma$. There $(\sigma/r)^6 = 1/2$ and $u = 4\varepsilon(1/4 - 1/2) = -\varepsilon$: $\varepsilon$ is the depth of the well. For argon $\varepsilon/k_\text{B} \approx 120\unit{K}$, with $k_\text{B}$ the Boltzmann constant, and $\sigma \approx 0.34\unit{nm}$, so the well is deepest at $0.38\unit{nm}$.

## When does it matter?

Two comparisons decide.

**Spacing against size.** Each molecule has on average a volume $V/N = k_\text{B}T/p$ to itself, so the typical spacing is the cube root of this. At $300\unit{K}$ and $1\unit{bar}$ it is $3.5\unit{nm}$, ten times $\sigma$, and the forces are felt only in rare close encounters. At $100\unit{bar}$ it is $0.75\unit{nm}$, barely twice $\sigma$, and every molecule is always within reach of others.

**Thermal energy against well depth.** If $k_\text{B}T \gg \varepsilon$, molecules fly through the attractive region almost unaffected and only the hard core counts, so $Z > 1$. If $k_\text{B}T$ is comparable to $\varepsilon$, pairs linger near each other. Attraction then lowers the pressure, and $Z < 1$ at moderate densities. When it wins altogether the gas condenses. For argon the highest temperature at which it can be liquefied is $151\unit{K}$, only $1.26$ times $\varepsilon/k_\text{B}$.

At low density pair encounters give the first correction, proportional to the density:

$$
Z \approx 1 + \frac{B(T)}{v} \approx 1 + \frac{B(T)\,p}{RT} ,
$$

with $v = V/n$ the molar volume and $B(T)$ in $\mathrm{m^3/mol}$, negative when attraction prevails. The temperature at which $B = 0$ is the **Boyle temperature**, $327\unit{K}$ for nitrogen. The [virial equation of state](virial-equation-of-state.md) develops this series.

**Check against data.** For air at $200\unit{K}$, $Z = 0.9886$ at $5\unit{bar}$. If the departure is proportional to $p$, then at $10\unit{bar}$ it should be $1 - 2\times0.0114 = 0.977$. The measured value is $0.9767$. As $p \to 0$ the departure vanishes, and the ideal gas law is recovered at any temperature.

## Worked example: a high-pressure cylinder

A $12\unit{L}$ cylinder contains air at $300\unit{bar}$ and $300\unit{K}$. The ideal gas law gives

$$
n_\text{ideal} = \frac{pV}{RT} = \frac{3.00\times10^7\times0.0120}{8.314\times300} = 144\unit{mol} .
$$

At this pressure and temperature the measured factor is $Z = 1.109$, so the true amount is

$$
n = \frac{pV}{ZRT} = \frac{144.3}{1.109} = 130\unit{mol} ,
$$

or $3.77\unit{kg}$ of air instead of $4.18\unit{kg}$. A diver who trusted the ideal law would expect $11\%$ more air than there is. At $100\unit{bar}$ the same calculation, with $Z = 0.993$, would be wrong by less than $1\%$.

## Isotherms and condensation

Compress a real gas slowly at constant temperature and follow the pressure. Well above the **critical temperature** $T_c$ the isotherm looks like a slightly distorted hyperbola. Below $T_c$ something new happens. At a definite pressure, the vapour pressure, droplets appear. Further compression turns more vapour into liquid while the pressure stays constant, so the isotherm is flat. When the last vapour is gone, it rises almost vertically, because a liquid is hard to compress. The flat stretches at different temperatures form the dome shown in [phase diagrams](phase-diagrams.md), with the critical point at its top.

This is why gases once called "permanent", such as nitrogen and oxygen, resisted liquefaction by pressure alone: at room temperature they are above $T_c$ ($126\unit{K}$ for nitrogen), and no pressure is enough. They have to be cooled first.

## Equations of state for real gases

- The [van der Waals equation](van-der-waals-equation.md) has two constants, one for size and one for attraction. It is qualitatively right, condensation included.
- The [virial equation](virial-equation-of-state.md) is a series in the density, accurate for moderately dense gases but not for liquids.
- Empirical equations with fitted, temperature-dependent terms, such as Redlich–Kwong and Peng–Robinson, are used in engineering.
- The [law of corresponding states](law-of-corresponding-states.md) uses one chart of $Z$ for many gases, once pressure and temperature are scaled by their critical values.

## Common mistakes

- **"$Z = 1$ means the gas is ideal."** Air at $300\unit{K}$ has $Z = 1$ between $100$ and $150\unit{bar}$, where attraction and size happen to cancel. Its other properties are not those of an ideal gas there.
- **"Real gases always have a lower pressure than ideal ones."** Only where attraction dominates. At $500\unit{bar}$ and $300\unit{K}$ air has $Z = 1.32$.
- **"High pressure is what spoils the ideal law."** High *density* is. Hot gas at high pressure can be closer to ideal than cold gas at low pressure.
- **"Internal energy depends only on temperature."** This holds for ideal gases. With attraction, pulling the molecules apart costs energy, so most real gases cool slightly in a [free expansion](../first-law/free-expansion.md).

## Connections

The page starts where the [ideal gas law](../temperature-and-heat/ideal-gas-law.md) stops. Its two effects explain the [Joule–Thomson effect](../thermodynamic-potentials/joule-thomson-effect.md), on which the liquefaction of gases relies, and they become the constants $b$ and $a$ of the [van der Waals equation](van-der-waals-equation.md).
