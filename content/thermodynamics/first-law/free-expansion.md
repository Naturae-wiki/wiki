---
id: thermodynamics/first-law/free-expansion
title: "Free expansion"
summary: "Joule's free expansion of a gas and why the internal energy of an ideal gas depends only on T."
prerequisites: [thermodynamics/first-law/first-law-of-thermodynamics, thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [thermodynamics, ideal-gas, irreversibility]
aliases: [espansione libera, espansione libera di Joule]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In a **free expansion** a gas expands into an evacuated space without pushing anything and without exchanging heat. Joule used it (1845) to show that the internal energy of a dilute gas depends only on its temperature.

## The experiment

Two vessels, one filled with gas and one evacuated, are connected by a closed valve, the whole system being thermally insulated. The valve is opened and the gas fills both vessels. Then:

- $Q = 0$ (insulated, or the experiment is too fast for heat exchange);
- $W = 0$ (the gas pushes on nothing; the walls are rigid).

By the [first law](first-law-of-thermodynamics.md), $\Delta U = 0$.

![Free expansion: gas initially confined to one side expands into a vacuum with no work and no heat; for an ideal gas the temperature is unchanged.](../../../figures/thermodynamics/first-law/free-expansion.svg)

## Result: U depends only on T

Joule observed no measurable change of temperature. Since $U$ is unchanged while $V$ has changed, $U$ does not depend on $V$ at fixed $T$:

$$
\left(\frac{\partial U}{\partial V}\right)_T = 0 \qquad \text{(ideal gas)}
$$

So for an ideal gas $U = U(T)$ only. This is consistent with kinetic theory: without intermolecular forces, there is no potential energy depending on the distance between molecules.

Joule's apparatus was not sensitive enough to see the small effect present in real gases: when attractive forces act, the molecules lose kinetic energy as they move apart, and the gas cools slightly. The more sensitive Joule–Thomson throttling experiment detects it ([Joule–Thomson effect](../thermodynamic-potentials/joule-thomson-effect.md)).

## An irreversible process

Free expansion is the classic irreversible process: the gas never spontaneously returns to one side. It is not quasi-static, so it cannot be drawn on a $p$–$V$ diagram. Its entropy change is found along a reversible isothermal path between the same states: $\Delta S = nR\ln(V_2/V_1) > 0$ ([entropy change in irreversible processes](../second-law/entropy-change-in-irreversible-processes.md)).

**Example.** $1\unit{mol}$ doubling its volume: $\Delta U = 0$, $\Delta T = 0$, $\Delta S = R\ln2 \approx 5.76\unit{J/K}$. The same final state reached by a reversible isothermal expansion would deliver $RT\ln2 \approx 1.7\unit{kJ}$ of work at $300\unit{K}$, which the free expansion wastes.
