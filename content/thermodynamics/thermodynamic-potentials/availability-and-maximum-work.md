---
id: thermodynamics/thermodynamic-potentials/availability-and-maximum-work
title: "Availability and maximum work"
summary: "Exergy: the maximum useful work obtainable from a system in a given environment."
prerequisites: [thermodynamics/thermodynamic-potentials/gibbs-free-energy, thermodynamics/second-law/entropy-and-irreversibility]
tags: [thermodynamics, exergy, efficiency]
aliases: [exergia, lavoro massimo]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A tank of compressed air at room temperature can drive a drill for a while. A bathtub of lukewarm water, which holds far more thermal energy relative to the room, can give up only a few percent of it as work. So energy alone does not say how much work a system can deliver. What counts is how far the system is from equilibrium with its surroundings, and in what way. The measure of this is the **availability**, also called **exergy**: the most useful work that can be obtained while the system comes to rest with its environment. The picture is that of a stone on a hill, whose value as a source of work depends on the depth of the valley around it. For thermodynamics the valley floor is the temperature and pressure of the surroundings.

## Setting: system, environment, dead state

A closed system has internal energy $U$, volume $V$ and entropy $S$. Around it is an **environment** so large that its absolute temperature $T_0$ and pressure $p_0$ do not change: the atmosphere, or the sea. The system exchanges heat with the environment only. It may pass its work to a machine.

Part of that work is not usable. When the system expands by $\Delta V$ it must push the environment back, which costs $p_0\,\Delta V$. If it shrinks, the environment does work on it instead. **Useful work** is the total work $W$ minus this term:

$$
W_\text{u} = W - p_0\,\Delta V .
$$

The process can deliver no more once the system has temperature $T_0$ and pressure $p_0$. This is the **dead state**. Here its chemical composition is taken as fixed.

## Derivation of the maximum work

Let the system go from a state 1 to a state 2, with $\Delta$ meaning final minus initial, and let $Q$ be the heat it receives from the environment. The first law gives $W = Q - \Delta U$. The environment gives up $Q$ at temperature $T_0$, so its entropy changes by $-Q/T_0$, and the total entropy generated is

$$
S_\text{gen} = \Delta S - \frac{Q}{T_0} \ge 0 .
$$

Solve this for the heat, $Q = T_0\,\Delta S - T_0S_\text{gen}$, and insert it in the useful work:

$$
W_\text{u} = Q - \Delta U - p_0\,\Delta V = -\left(\Delta U + p_0\,\Delta V - T_0\,\Delta S\right) - T_0S_\text{gen} .
$$

Since $T_0$ and $p_0$ are constants, the bracket is the change of a single quantity,

$$
A = U + p_0V - T_0S , \qquad W_\text{u} = -\Delta A - T_0S_\text{gen} .
$$

$A$ is the **availability function**, in joules. The largest useful work is reached when nothing irreversible happens and the final state is the dead state, with value $A_0$:

$$
W_\text{max} = A - A_0 .
$$

This difference is the exergy of the system. It is never negative. A system left alone in its environment settles into the dead state with $W_\text{u} = 0$, and the equation then says $-\Delta A = T_0S_\text{gen} \ge 0$: the dead state is the minimum of $A$.

**Not a new Gibbs energy.** $A$ looks like $G = U + pV - TS$, but it contains the *environment's* temperature and pressure. The two changes agree in special cases:

- if the system is at $T_0$ at the start and the end, with the same volume, then $-\Delta A = -\Delta F$, the result for the [Helmholtz free energy](helmholtz-free-energy.md);
- if it is at $T_0$ and $p_0$ at both ends, $-\Delta A = -\Delta G$, the non-expansion work of the [Gibbs free energy](gibbs-free-energy.md). This is the case of a battery.

## Worked example: a tank of compressed air

A tank of $1.00\unit{m^3}$ holds air at $10\unit{bar}$ and $300\unit{K}$. The environment is at $300\unit{K}$ and $1\unit{bar}$. In the dead state the air, treated as an ideal gas, fills $10.0\unit{m^3}$. The three terms of $A - A_0$ are:

- $U - U_0 = 0$, since the temperature is the same;
- $p_0(V - V_0) = 10^5\times(1 - 10) = -0.90\unit{MJ}$;
- $-T_0(S - S_0) = nRT_0\ln(V_0/V) = pV\ln10 = 10^6\times2.303 = 2.30\unit{MJ}$.

The exergy is $2.30 - 0.90 = 1.40\unit{MJ}$, although the air ends with the internal energy it had. The work is paid for by $2.30\unit{MJ}$ of heat drawn from the surroundings; the compressed air is what makes that heat usable.

![Left: pressure against volume for 1 cubic metre of air expanding at 300 K from 10 bar to 1 bar. The area under the curve and above the line of atmospheric pressure is the useful work, 1.40 MJ; the strip below the line, 0.90 MJ, is spent pushing back the atmosphere. Right: exergy per joule of heat against temperature, for a source held at fixed temperature (solid) and for a body that cools to the environment at 300 K (dashed). Both vanish at 300 K.](../../../figures/thermodynamics/thermodynamic-potentials/exergy-of-tank-and-heat.svg)

The left panel of the figure shows the same sum as areas. **Check:** a tank at $1\unit{bar}$ would give $\ln1 = 0$ and $V = V_0$, hence no exergy, as it should.

## Exergy of heat

Heat $Q$ from a source that stays at temperature $T > T_0$ can feed a Carnot engine that rejects heat to the environment. Its exergy is the work of that engine:

$$
W_\text{max} = Q\left(1 - \frac{T_0}{T}\right) .
$$

With $T_0 = 300\unit{K}$, a heat of $1\unit{MJ}$ is worth $0.50\unit{MJ}$ at $600\unit{K}$ but only $0.09\unit{MJ}$ at $330\unit{K}$.

A body of finite size cools as it gives up its heat, and the later joules are worth less. For constant heat capacity $C$ and constant volume, $U - U_0 = C(T - T_0)$ and $S - S_0 = C\ln(T/T_0)$, so

$$
A - A_0 = C\left[(T - T_0) - T_0\ln\frac{T}{T_0}\right] .
$$

**Example.** For $100\unit{kg}$ of water, $C = 418\unit{kJ/K}$. Cooling from $350\unit{K}$ to $300\unit{K}$ releases $20.9\unit{MJ}$, but the exergy is $418\times(50 - 46.25) = 1.57\unit{MJ}$, or $7.5\,\%$. That is close to the exergy of the air tank, whose internal energy does not change at all. A body *colder* than the environment has positive exergy too, because an engine can run between the environment and the body.

**Limit.** For a small difference $\Delta T = T - T_0$, expanding the logarithm gives $A - A_0 \approx C(\Delta T)^2/(2T_0)$. The exergy is quadratic in the difference, so halving $\Delta T$ divides it by four. The sea holds an enormous amount of energy, yet a ship surrounded by water at a single temperature cannot run on it.

## Where the work is lost

The term $T_0S_\text{gen}$ is the **exergy destroyed**, the lost work found in [entropy and irreversibility](../second-law/entropy-and-irreversibility.md). Following it through a plant shows which part to improve, and the answer can differ from that of an energy balance.

Take a simplified steam plant with surroundings at $293\unit{K}$. Combustion gases, treated as a source at $1800\unit{K}$, pass $1\unit{MJ}$ of heat to steam at an average $550\unit{K}$. An ideal cycle works between $550\unit{K}$ and a condenser at $313\unit{K}$.

- The heat has exergy $1 - 293/1800 = 0.84\unit{MJ}$ on the hot side and $1 - 293/550 = 0.47\unit{MJ}$ once in the steam. The boiler has destroyed $0.37\unit{MJ}$ without losing any energy.
- The condenser rejects $313/550 = 0.57\unit{MJ}$ of heat, more than half the energy. Its exergy is $0.57\times(1 - 293/313) = 0.04\unit{MJ}$.

The remaining $0.43\unit{MJ}$ is the work. An energy balance would blame the condenser; the exergy balance points to the wide temperature gap in the boiler.

## Common mistakes and limits

- **Using the system's own temperature.** The entropy term carries $T_0$. An object has no exergy by itself, only relative to a stated environment.
- **"Exergy is conserved."** Energy is; exergy is destroyed by every irreversible step.
- **Forgetting the atmosphere.** Without the term $p_0\,\Delta V$ the tank would seem to offer $2.30\unit{MJ}$.
- **Applying $A$ to a flowing stream.** A fluid entering a machine is pushed in from behind. The same proof with the flow equation of [enthalpy](enthalpy.md) gives, per unit mass, $(h - h_0) - T_0(s - s_0)$, where $h$ and $s$ are the specific enthalpy and entropy, if speed and height are neglected.
- **Ignoring chemistry.** A fuel at $T_0$ and $p_0$ is still a source of work, because it can react with the air. That *chemical exergy* needs an environment of stated composition.
- **Expecting to reach the maximum.** It requires reversible, hence very slow, processes.
