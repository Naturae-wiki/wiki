---
id: thermodynamics/thermodynamic-phase-transitions/virial-equation-of-state
title: "Virial equation of state"
summary: "The expansion of pV/nRT in powers of density, with the second virial coefficient."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/real-gases]
tags: [thermodynamics, real-gases, equation-of-state]
aliases: [equazione di stato del viriale, sviluppo del viriale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A dilute gas is nearly ideal because its molecules are nearly always alone. The first departure comes from the moments when *two* of them are close together. At higher density groups of three begin to matter, then four. The **virial equation of state** turns this into a formula: a series in powers of the density, where each term belongs to groups of one more molecule. The picture to keep in mind is a sequence of corrections, each finer than the one before as long as the gas is dilute. Its great merit is that the coefficients are not mere fitting numbers. They can be calculated from the force between molecules, and so a careful measurement of pressure tells us about forces on the scale of a nanometre.

## The equation

For a gas with molar volume $v = V/n$, in $\mathrm{m^3/mol}$, at absolute temperature $T$ and pressure $p$, the compressibility factor $Z$ is written as

$$
Z = \frac{pv}{RT} = 1 + \frac{B(T)}{v} + \frac{C(T)}{v^2} + \dots
$$

Here $R = 8.314\unit{J/(mol\,K)}$, and $1/v$ is the density in moles per cubic metre. $B$, in $\mathrm{m^3/mol}$, is the **second virial coefficient** and $C$, in $\mathrm{m^6/mol^2}$, the third; the first is $1$. For a given pure gas they depend on temperature only. As $v \to \infty$ every correction vanishes and the [ideal gas law](../temperature-and-heat/ideal-gas-law.md) is left.

A series in the pressure is also used, $Z = 1 + B'p + C'p^2 + \dots$ To connect the two, insert $p = \frac{RT}{v}\left(1 + \frac Bv + \dots\right)$:

$$
Z = 1 + \frac{B'RT}{v} + \frac{B'RT\,B + C'(RT)^2}{v^2} + \dots
$$

Comparing powers of $1/v$ gives $B' = B/(RT)$ and $C' = (C - B^2)/(RT)^2$. To first order, then, $Z \approx 1 + Bp/(RT)$.

## B from the forces

Let $u(r)$ be the potential energy of two molecules at distance $r$, which tends to zero at large $r$. If the molecules did not interact, the volume-dependent part of the partition function of $N$ of them would be $V^N$. Interaction weights each configuration by a factor $e^{-u(r)/k_\text{B}T}$ for every pair. Averaged over all positions of the two molecules in the volume $V$, one pair contributes the factor

$$
\frac1V\int e^{-u(r)/k_\text{B}T}\,\dd^3r = 1 + \frac{I}{V}, \qquad I = \int_0^\infty\left(e^{-u(r)/k_\text{B}T} - 1\right)4\pi r^2\,\dd r .
$$

At low density pairs are independent to leading order. There are $N(N - 1)/2 \approx N^2/2$ of them, so

$$
Q \approx V^N\left(1 + \frac IV\right)^{N^2/2}, \qquad \ln Q \approx N\ln V + \frac{N^2I}{2V} .
$$

The pressure is $p = k_\text{B}T\,\partial\ln Q/\partial V$, where $k_\text{B}$ is the Boltzmann constant:

$$
p = \frac{Nk_\text{B}T}{V}\left(1 - \frac{NI}{2V}\right) .
$$

With $N/V = N_\text{A}/v$, where $N_\text{A}$ is the Avogadro constant, comparison with the virial series gives

$$
B(T) = -\frac{N_\text{A}I}{2} = -2\pi N_\text{A}\int_0^\infty\left(e^{-u(r)/k_\text{B}T} - 1\right)r^2\,\dd r .
$$

The integral converges if $u$ falls off faster than $1/r^3$, as the attraction between neutral molecules does once averaged over their orientations. It does not for charged particles, so a plasma has no virial series of this kind.

**Check: hard spheres.** If $u = \infty$ for $r < d$ and $0$ beyond, the bracket is $-1$ up to $d$ and zero after. Then $B = \frac23\pi N_\text{A}d^3$, positive and independent of temperature. This is the excluded volume $b$ of the [van der Waals equation](van-der-waals-equation.md).

## The sign of B

![Left: the weight exp(−u/kT) − 1 of a pair of argon atoms against distance, for a Lennard-Jones potential, at 100 K (solid), 200 K (dashed) and 600 K (dotted). The core gives −1 at every temperature; the attractive peak shrinks as the gas is heated. Right: (Z − 1)v against density for air at 200 K (circles) and 300 K (squares). Straight lines fitted up to 100 bar cut the vertical axis at B and have slope C.](../../../figures/thermodynamics/thermodynamic-phase-transitions/mayer-function-and-virial-fit.svg)

The left panel shows the two contributions. In the core the weight is $-1$, which pushes $B$ up. In the attractive well it is positive, which pulls $B$ down.

- **Low temperature:** the exponential of the well is large and $B < 0$. The pressure is lower than ideal.
- **High temperature:** the well hardly matters, the core remains, and $B > 0$.
- **Boyle temperature** $T_\text{B}$: the two cancel and $B = 0$.

For argon the Lennard-Jones potential with $\varepsilon/k_\text{B} = 119.8\unit{K}$ and $\sigma = 0.3405\unit{nm}$ gives $B = -173$, $-48$ and $-15\unit{cm^3/mol}$ at $100$, $200$ and $300\unit{K}$, and $+21$ at $1000\unit{K}$. The Boyle temperature comes out at $409\unit{K}$.

## Comparison with van der Waals

Divide the van der Waals pressure $p = RT/(v - b) - a/v^2$ by $RT/v$ and use the geometric series $1/(1 - x) = 1 + x + x^2 + \dots$ with $x = b/v$:

$$
Z = \frac{1}{1 - b/v} - \frac{a}{RTv} = 1 + \left(b - \frac{a}{RT}\right)\frac1v + \frac{b^2}{v^2} + \dots
$$

So the model has $B = b - a/(RT)$ and $C = b^2$, and its Boyle temperature is $a/(Rb) = \frac{27}{8}T_c$, with $T_c$ the critical temperature.

![Second virial coefficient versus temperature: negative at low temperature (attraction), positive at high temperature (repulsion), zero at the Boyle temperature.](../../../figures/thermodynamics/thermodynamic-phase-transitions/second-virial.svg)

The shape is right, but the numbers are not accurate. For nitrogen, with $T_c = 126.2\unit{K}$, the prediction is $426\unit{K}$, against a measured $327\unit{K}$.

## Worked example: B and C of air from measurements

Rearrange the series as

$$
(Z - 1)\,v = B + \frac{C}{v} + \dots
$$

Plotted against $1/v$, the data should start as a straight line. Take air at $200\unit{K}$ and $100\unit{bar}$, where the measured factor (from the table used in [real gases](real-gases.md)) is $Z = 0.8142$. Then

$$
v = \frac{ZRT}{p} = \frac{0.8142\times8.314\times200}{1.00\times10^7} = 1.354\times10^{-4}\unit{m^3/mol} = 135.4\unit{cm^3/mol} ,
$$

so $1/v = 7.39\unit{mol/L}$ and $(Z - 1)v = -25.2\unit{cm^3/mol}$: one circle in the right panel. A line through the six points from $10$ to $100\unit{bar}$ gives

- at $200\unit{K}$: $B = -39.0\unit{cm^3/mol}$, $C = 1.86\times10^3\unit{cm^6/mol^2}$;
- at $300\unit{K}$: $B = -7.2\unit{cm^3/mol}$, $C = 1.31\times10^3\unit{cm^6/mol^2}$.

**Test outside the fitted range.** At $300\unit{K}$ and $150\unit{bar}$ solve $pv/(RT) = 1 + B/v + C/v^2$ by iteration, starting from the ideal value of $v$. The result is $v = 167.0\unit{cm^3/mol}$, and

$$
Z = 1 - \frac{7.18}{167.0} + \frac{1314}{167.0^2} = 1 - 0.0430 + 0.0471 = 1.004 .
$$

The measured value is $1.007$. With $B$ alone the answer would be $0.955$: at this density the third coefficient is as important as the second.

**Test at the low end.** At $1\unit{bar}$ and $300\unit{K}$ the correction is $Bp/(RT) = -0.0003$. The air in a room is ideal to a few parts in ten thousand.

## How far the series goes

The ratio of successive terms is of the order of the molecular volume times the density. The series works for gases up to moderate density and fails for liquids. In the right panel the points at $200\unit{K}$ leave the line above about $10\unit{mol/L}$, where further terms are needed. A truncated series is a polynomial in $1/v$, so it cannot describe the flat stretch of an isotherm where a gas condenses; for that, see the [Maxwell construction](maxwell-construction.md).

## Common mistakes

- **"At the Boyle temperature the gas is ideal."** Only $B$ vanishes. $C$ does not, and even $\dd B/\dd T$ is not zero, so the energy still depends on density.
- **Mixing the two series.** $B$ is a volume per mole, $B'$ an inverse pressure.
- **Reading $B < 0$ as a negative volume.** It says that pairs attract more than they exclude.
- **Adding coefficients of a mixture.** For two gases with mole fractions $x_1$, $x_2$, $B = x_1^2B_{11} + 2x_1x_2B_{12} + x_2^2B_{22}$: unlike pairs count too.

## Connections

The page develops the first correction introduced in [real gases](real-gases.md). $B(T)$ also controls the [Joule–Thomson effect](../thermodynamic-potentials/joule-thomson-effect.md) at low pressure, whose sign depends on $T\,\dd B/\dd T - B$, and it takes a nearly common form for simple gases in reduced units, by the [law of corresponding states](law-of-corresponding-states.md).
