---
id: thermodynamics/first-law/isothermal-process
title: "Isothermal process"
summary: "Expansion at constant temperature: pV = const and work n R T ln(V2/V1)."
prerequisites: [thermodynamics/first-law/ideal-gas-processes]
tags: [thermodynamics, ideal-gas, processes]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\"."
  - title: "Isothermal process"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Isothermal_process"
    license: "CC-BY-SA-4.0"
    note: "Definition with a thermal reservoir and a slow change, reversible work, entropy change, and examples (Carnot steps, phase changes, free expansion)."
aliases: [trasformazione isoterma, processo isotermo]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Push slowly on the piston of a metal cylinder standing in a tub of water. Your work goes into the gas, yet a thermometer inside it hardly moves: as fast as the gas tries to warm, the surplus leaks through the walls into the water. An **isothermal process** is one in which the temperature of the system stays constant. The picture to keep in mind is a gas as a middleman. In an expansion it takes heat from the bath with one hand and passes it on as work with the other, keeping nothing for itself. This page describes the path, computes the work and heat for an ideal gas, and asks what it takes to come close to this ideal in practice.

## Conditions for constant temperature

Two things are needed. The system must be in thermal contact with a **reservoir**, a body so large that its temperature $T$ does not change when it gives or takes heat. And the process must be slow, so that heat has time to flow. If the piston moves too fast, the gas warms or cools before the bath can respond.

"Slow" is relative to the time heat needs to cross the gas, which is much longer than the time pressure needs to even out. A process can thus be [quasi-static](quasi-static-processes.md) and still far from isothermal; in the extreme case where no heat crosses at all it is an [adiabatic process](adiabatic-process.md).

For an **ideal gas** of $n$ moles, $pV = nRT$ with $R = 8.314\unit{J/(mol\,K)}$. At constant $T$ this becomes Boyle's law,

$$
pV = nRT = \text{const},
$$

where $p$ is the pressure in pascals and $V$ the volume in cubic metres. On the $p$–$V$ diagram the path is a branch of a hyperbola, called an **isotherm**. Halving the volume doubles the pressure. A higher temperature gives an isotherm farther from the axes.

## Work

Let the volume go slowly from $V_1$ to $V_2$. The [work](thermodynamic-work.md) done by the gas is the area under the isotherm. Put $p = nRT/V$ in the integral, and take the constant $nRT$ out:

$$
W = \int_{V_1}^{V_2}p\,\dd V = nRT\int_{V_1}^{V_2}\frac{\dd V}{V} = nRT\ln\frac{V_2}{V_1} .
$$

Since $p_1V_1 = p_2V_2$, the ratio $V_2/V_1$ equals $p_1/p_2$, and the same work is $nRT\ln(p_1/p_2)$. It is positive for expansion and negative for compression.

The logarithm has a simple meaning: only the *ratio* of the volumes matters. In the figure, one mole at $300\unit{K}$ expands from $5$ to $10\unit{L}$, from $10$ to $20\unit{L}$, and from $20$ to $40\unit{L}$. Each doubling gives $RT\ln2 = 8.314\times300\times0.6931 = 1729\unit{J}$. The later strips are wider, but the pressure is lower in just the right proportion.

![Left: an isotherm of one mole of ideal gas at 300 K. The areas under three successive doublings of the volume, each hatched differently, are all equal to RT ln 2 = 1729 J. Right: in the expansion the gas takes heat Q from the bath and delivers the same energy as work W, while its internal energy does not change.](../../../figures/thermodynamics/first-law/isothermal-doublings.svg)

## Heat and internal energy

The [internal energy](internal-energy.md) $U$ of an ideal gas depends only on its temperature, so $\Delta U = 0$. The first law, $\Delta U = Q - W$, then gives the heat absorbed:

$$
Q = W = nRT\ln\frac{V_2}{V_1} .
$$

In an expansion all the heat drawn from the bath becomes work. In a compression all the work done on the gas leaves as heat.

On the molecular scale, a molecule that bounces off a receding piston comes back slower. The gas would cool, except that collisions with the warm walls keep restoring the lost energy. The mean kinetic energy per molecule, which measures the temperature, stays the same.

**A common worry.** Does complete conversion of heat into work break the [second law](../second-law/kelvin-planck-statement.md)? No. That law forbids complete conversion as the *only* result, and here the gas has also ended up in a larger volume. To repeat the trick it must be brought back, and compressing it along the same isotherm costs all the work gained.

## Worked example: compression to a third

$0.50\unit{mol}$ of a diatomic gas at $300\unit{K}$ is compressed slowly in a water bath to one third of its volume:

$$
W = 0.50\times8.314\times300\times\ln\tfrac13 = 1247\times(-1.0986) = -1370\unit{J}.
$$

We must do $1370\unit{J}$ of work on the gas, and the gas hands $1370\unit{J}$ of heat to the bath ($Q = -1370\unit{J}$). The pressure becomes three times larger.

**Comparison.** Do the same compression with the cylinder insulated. With $\gamma = 1.40$ the gas ends at $300\times3^{0.4} = 466\unit{K}$, and the work done on it is $0.50\times\frac52R\times165.6 = 1721\unit{J}$, a quarter more. The hot gas pushes back harder. This is why large air compressors are cooled between stages: the closer the compression is to isothermal, the cheaper it is.

## Entropy and compressibility

The temperature is constant, so the [entropy](../second-law/entropy.md) change in a reversible isothermal process is simply the heat divided by $T$:

$$
\Delta S = \frac QT = nR\ln\frac{V_2}{V_1},
$$

for an [ideal gas](../second-law/entropy-of-an-ideal-gas.md). The bath changes by the opposite amount, and the total is zero, as reversibility requires. In the example the gas loses $1370/300 = 4.57\unit{J/K}$ and the bath gains as much.

The steepness of the isotherm tells how hard the gas is to squeeze. Differentiating $p = nRT/V$ gives $(\partial p/\partial V)_T = -nRT/V^2 = -p/V$. The **isothermal compressibility** is therefore

$$
\kappa_T = -\frac1V\left(\frac{\partial V}{\partial p}\right)_T = \frac1p .
$$

At $10^5\unit{Pa}$ it is $10^{-5}\unit{Pa^{-1}}$: a pressure increase of $1\%$ reduces the volume by about $1\%$. An adiabat through the same point is steeper by the factor $\gamma$, because without heat exchange the gas also warms as it is squeezed.

## Checks and limits

- **Dimensions.** $nRT$ is in $\mathrm{mol\cdot J/(mol\,K)\cdot K = J}$, and the logarithm is a pure number.
- **Small change.** With $V_2 = V_1 + \Delta V$ and $\Delta V \ll V_1$, $\ln(1 + \Delta V/V_1) \approx \Delta V/V_1$, so $W \approx nRT\,\Delta V/V_1 = p_1\,\Delta V$, the constant-pressure result.
- **No upper bound.** $W$ grows without limit as $V_2/V_1 \to \infty$, though ever more slowly. The energy comes from the bath, not from the gas.
- **Real substances.** When molecules attract each other, $U$ depends on volume, and $Q \ne W$ even at constant temperature. Boiling at constant pressure is isothermal too, but there most of the heat goes into $U$.

## Common mistakes

- **"Isothermal means no heat."** That is *adiabatic*. An isothermal expansion of an ideal gas needs heat; without it the gas would cool.
- **"Constant temperature means no energy exchange."** Heat and work both cross the boundary and balance.
- **Using common logarithms.** The formula has the natural logarithm; $\log_{10}$ gives a result $2.3$ times too small.
- **Using the formula for every process with equal end temperatures.** A [free expansion](free-expansion.md) of an ideal gas starts and ends at the same $T$, but does no work.

## Connections

The isotherm is one of the four basic [ideal gas processes](ideal-gas-processes.md) and the case $k = 1$ of the [polytropic process](polytropic-process.md). Two isotherms and two adiabats form the [Carnot cycle](../second-law/carnot-cycle.md), in which the isothermal steps are the only ones that exchange heat. At constant temperature, the maximum work a system can deliver is the decrease of its [Helmholtz free energy](../thermodynamic-potentials/helmholtz-free-energy.md), and the logarithm above is its value for an ideal gas.
