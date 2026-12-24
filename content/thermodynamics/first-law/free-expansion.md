---
id: thermodynamics/first-law/free-expansion
title: "Free expansion"
summary: "Joule's free expansion of a gas and why the internal energy of an ideal gas depends only on T."
prerequisites: [thermodynamics/first-law/first-law-of-thermodynamics, thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [thermodynamics, ideal-gas, irreversibility]
references:
  - title: "Joule expansion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Joule_expansion"
    license: "CC-BY-SA-4.0"
    note: "Joule 1845, air at about 22 bar and the expected 3 K drop he could not detect; cooling or warming of real gases; entropy change nR ln 2."
aliases: [espansione libera, espansione libera di Joule]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Open a valve between a bottle of compressed gas and an empty bottle. The gas rushes across, and in a moment both bottles are full. Nothing has been pushed back: there was no piston, no atmosphere, only empty space. A **free expansion** is the expansion of a gas into a vacuum, without heat exchange and without work. The picture to keep in mind is a crowd let into an empty hall: people spread out, but nobody has had to shove a wall aside. The process answers a basic question about gases: does their internal energy depend on the volume, or only on the temperature?

## The experiment

James Joule studied it in 1845. Two rigid vessels, one holding gas and one evacuated, are joined by a tube with a closed valve. The whole is thermally insulated. The valve is opened and we wait until everything has come to rest.

- The heat absorbed is $Q = 0$, because of the insulation.
- The work done by the gas is $W = 0$. The outer walls do not move, so nothing outside is displaced.

The [first law](first-law-of-thermodynamics.md), $\Delta U = Q - W$, then gives

$$
\Delta U = 0,
$$

where $U$ is the internal energy in joules. This holds for **any** gas. It compares the initial and final equilibrium states and says nothing about the turmoil in between.

![Free expansion: gas initially confined to one side expands into a vacuum with no work and no heat; for an ideal gas the temperature is unchanged.](../../../figures/thermodynamics/first-law/free-expansion.svg)

During the rush, parts of the gas do push on other parts. The gas left behind drives the rest through the valve and cools, while the gas arriving in the second vessel is compressed and warms. These are internal exchanges. They cancel in the total, and the temperatures even out by the end.

## What it says about internal energy

Joule found no measurable change of temperature. Write a small change of internal energy as

$$
\dd U = \left(\frac{\partial U}{\partial T}\right)_V\dd T + \left(\frac{\partial U}{\partial V}\right)_T\dd V .
$$

In the experiment $\dd U = 0$ and, within its accuracy, $\dd T = 0$, while $\dd V \neq 0$. The only way to satisfy the equation is

$$
\left(\frac{\partial U}{\partial V}\right)_T = 0 \qquad \text{(ideal gas)}.
$$

The internal energy of an ideal gas depends on $T$ alone: $U = U(T)$. The molecular reason is that an ideal gas has no forces between its molecules. Its energy is all in the motion of the molecules, none in their mutual distances, so moving them apart costs nothing.

Thermodynamics later turned this observation into a theorem. The [energy equation](../thermodynamic-potentials/energy-equation.md) shows that any substance obeying $pV = nRT$ exactly must have $(\partial U/\partial V)_T = 0$.

## Worked example: three ways to double the volume

One mole of a diatomic ideal gas ($C_V = \frac52R$, with $R = 8.314\unit{J/(mol\,K)}$) starts at $300\unit{K}$ in $10\unit{L}$ and ends in $20\unit{L}$.

- **Free expansion.** $W = Q = \Delta U = 0$, and the final temperature is $300\unit{K}$. By the gas law the pressure falls from $2.49$ to $1.25\unit{bar}$.
- **Reversible [isothermal](isothermal-process.md) expansion.** The end state is the same, but the gas does work $W = RT\ln2 = 8.314\times300\times0.6931 = 1729\unit{J}$ and absorbs as much heat.
- **Reversible [adiabatic](adiabatic-process.md) expansion.** $Q = 0$, but the gas pushes a piston and cools to $300\times2^{-0.4} = 227\unit{K}$. The work is $W = \frac52R\times72.6 = 1510\unit{J}$.

![Left: pressure against volume for one mole of diatomic ideal gas doubling its volume from 300 K. The reversible isotherm (solid) joins the same two states as the free expansion, which has no curve; the reversible adiabat (dashed) ends lower. Right: work, heat and energy change for each, and the total entropy change.](../../../figures/thermodynamics/first-law/free-versus-reversible-expansion.svg)

The figure sets them side by side. The free expansion is adiabatic, like the third process, yet it ends where the second does. That is why "adiabatic" alone does not tell us the final temperature: we also need to know how much work was done.

## Real gases and Joule's thermometer

In a real gas the molecules attract each other weakly at ordinary distances. Moving apart, they climb out of each other's attraction. Potential energy rises, so at constant $U$ the kinetic energy falls and the gas cools. For a van der Waals gas with attraction constant $a$ and $n$ moles,

$$
\Delta T = -\frac{an}{C_V}\left(\frac1{V_1} - \frac1{V_2}\right),
$$

as derived from the [energy equation](../thermodynamic-potentials/energy-equation.md), where $C_V$ is molar.

**Example.** Take nitrogen, with $a = 0.137\unit{Pa\,m^6/mol^2}$, at $22\unit{bar}$ and $293\unit{K}$ in $1.0\unit{L}$. This is about the pressure Joule used for air. The amount is $n = pV/RT = 0.903\unit{mol}$. Doubling the volume gives

$$
\Delta T = -\frac{0.137\times0.903}{20.8}\,(1000 - 500) = -3.0\unit{K}.
$$

Three kelvins sounds easy to detect. But the heat capacity of this gas is only $0.903\times20.8 = 18.8\unit{J/K}$, so warming it back takes $56\unit{J}$. If the vessels sit in, say, $5\unit{kg}$ of water, whose heat capacity is $20.9\unit{kJ/K}$, the water cools by a mere $0.003\unit{K}$. The effect drowned in the bath. The steady-flow [Joule–Thomson experiment](../thermodynamic-potentials/joule-thomson-effect.md) avoids this problem, because fresh gas keeps passing the thermometer.

At high enough temperature, molecules collide hard and repulsion wins; a gas then warms slightly in a free expansion. Helium at room temperature does so.

## Why it is irreversible

The gas never gathers itself back into the first vessel. To put it back we must compress it, which costs at least $1729\unit{J}$ in the example, and leaves that energy in the surroundings as heat. The world is not restored.

In between, the gas has no single pressure or temperature. The process is therefore not [quasi-static](quasi-static-processes.md) and has no curve on a $p$–$V$ diagram, only end points. Its entropy change is found along the reversible isotherm between those points:

$$
\Delta S = nR\ln\frac{V_2}{V_1},
$$

here $R\ln2 = 5.76\unit{J/K}$. The surroundings are untouched, so this is also the total change. See [entropy change in irreversible processes](../second-law/entropy-change-in-irreversible-processes.md).

**Checks.** If $V_2 = V_1$, nothing has happened and $\Delta S = 0$. In the van der Waals formula, $a \to 0$ or $V_1, V_2 \to \infty$ gives $\Delta T = 0$, the ideal-gas result. Its units are $\mathrm{Pa\,m^6\,mol^{-2}\cdot mol\cdot m^{-3}}$ divided by $\mathrm{J\,mol^{-1}\,K^{-1}}$, which is kelvin, since $1\unit{Pa\,m^3} = 1\unit{J}$.

## Common mistakes

- **"The gas expands, so it does work."** Work needs something outside to be pushed. The integral $\int p\,\dd V$ with the pressure of the gas gives the work only in a quasi-static process.
- **Using $pV^\gamma = \text{const}$ because $Q = 0$.** That law also needs reversibility.
- **"$Q = 0$, so $\Delta S = 0$."** Only in a reversible process.
- **Confusing it with air leaking from a tyre.** That air pushes back the atmosphere, does work and cools.
- **Drawing the isotherm as the path.** It only joins the same end states.

## Connections

This page builds on the [first law](first-law-of-thermodynamics.md) and the [ideal gas law](../temperature-and-heat/ideal-gas-law.md). The result $U = U(T)$ is used for all [ideal gas processes](ideal-gas-processes.md), and in the proof that $C_p - C_V = R$ in [specific heats of gases](specific-heats-of-gases.md). Why the gas spreads out and never returns is a question of counting, answered in [entropy and irreversibility](../second-law/entropy-and-irreversibility.md).
