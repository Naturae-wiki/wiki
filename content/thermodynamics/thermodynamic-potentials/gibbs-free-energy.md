---
id: thermodynamics/thermodynamic-potentials/gibbs-free-energy
title: "Gibbs free energy"
summary: "G = H - TS and equilibrium at fixed T and p."
prerequisites: [thermodynamics/thermodynamic-potentials/helmholtz-free-energy, thermodynamics/thermodynamic-potentials/enthalpy]
tags: [thermodynamics, potentials, free-energy]
aliases: [energia libera di Gibbs, entalpia libera]
references:
  - title: "Gibbs free energy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gibbs_free_energy"
    license: "CC-BY-SA-4.0"
    note: "Definition, criterion at fixed T and p, maximum non-expansion work, and the Gibbs energy of formation of liquid water."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Ice in a warm room melts, although melting absorbs heat. Water in a freezer solidifies, although its entropy falls. Neither "energy goes down" nor "entropy goes up", applied to the water alone, tells which way a process runs. The **Gibbs free energy** combines the two into a single quantity that does, under the conditions that matter most in chemistry, biology and daily life: temperature and pressure fixed by the surroundings. The picture is a tug of war between enthalpy, which measures the heat a process demands from the surroundings, and entropy, whose pull grows in proportion to the temperature. Whichever side wins decides the direction, and equilibrium is where they balance.

## Definition and differential

With $U$ the internal energy, $p$ the pressure, $V$ the volume, $T$ the absolute temperature, $S$ the entropy (in $\mathrm{J/K}$) and $H = U + pV$ the [enthalpy](enthalpy.md),

$$
G = H - TS = U + pV - TS .
$$

$G$ is an extensive state function, in joules. It is also $F + pV$, where $F = U - TS$ is the [Helmholtz free energy](helmholtz-free-energy.md). From $\dd H = T\,\dd S + V\,\dd p$, subtracting $\dd(TS) = T\,\dd S + S\,\dd T$ gives

$$
\dd G = -S\,\dd T + V\,\dd p ,
$$

for fixed composition. So $G$ is naturally a function of $T$ and $p$, the two easiest variables to control, and

$$
S = -\left(\frac{\partial G}{\partial T}\right)_p, \qquad V = \left(\frac{\partial G}{\partial p}\right)_T .
$$

If the number of particles $N$ varies, a term $\mu\,\dd N$ is added, where $\mu$ is the [chemical potential](../open-and-chemical-systems/chemical-potential.md). In a pure substance $G$ is proportional to $N$ at given $T$ and $p$, so $\mu = G/N$.

## Why G decreases at fixed T and p

Let the surroundings be a large reservoir at temperature $T$ and pressure $p$, and let the system start and end at the same $T$ and $p$. It absorbs heat $Q$, and the [Clausius inequality](../second-law/clausius-inequality.md) requires $Q \le T\,\Delta S$. The total work it does is $p\,\Delta V$ against the surroundings plus possibly some other work $W'$, for example electrical. The first law reads

$$
Q = \Delta U + p\,\Delta V + W' = \Delta H + W' .
$$

Putting this in the inequality, $\Delta H + W' \le T\,\Delta S$, or

$$
W' \le -(\Delta H - T\,\Delta S) = -\Delta G .
$$

This one line contains two results.

- **Direction and equilibrium.** If there is no other work, $W' = 0$, then $\Delta G \le 0$. A process at fixed $T$ and $p$ can run by itself only if it lowers $G$, and equilibrium is the **minimum** of $G$.
- **Maximum useful work.** Otherwise $-\Delta G$ is the most work, beyond that of expansion, that the process can deliver. It is reached in the reversible limit.

The criterion is again the increase of total entropy. With $W' = 0$ the surroundings give up heat $\Delta H$, so their entropy changes by $-\Delta H/T$, and $\Delta S_\text{tot} = \Delta S - \Delta H/T = -\Delta G/T$.

## Enthalpy against entropy

The sign of $\Delta G = \Delta H - T\,\Delta S$ depends on two signs and on the temperature.

| $\Delta H$ | $\Delta S$ | Spontaneous | Example |
|---|---|---|---|
| $-$ | $+$ | at every temperature | hydrogen peroxide decomposing |
| $+$ | $+$ | above $T = \Delta H/\Delta S$ | ice melting |
| $-$ | $-$ | below $T = \Delta H/\Delta S$ | water freezing |
| $+$ | $-$ | at no temperature | the reverse of the first case |

![Left: for the melting of ice, the enthalpy of fusion (solid) and temperature times entropy of fusion (dashed) against temperature. They cross at 273 K; the vertical gap is the change in Gibbs free energy, positive below and negative above. Right: the change in Gibbs free energy against temperature for the four combinations of signs; two of the lines cross zero, two never do.](../../../figures/thermodynamics/thermodynamic-potentials/gibbs-energy-competition.svg)

**Worked example: ice.** At atmospheric pressure the enthalpy of fusion is $\Delta H = 6010\unit{J/mol}$, and ice and water are in equilibrium at $273.15\unit{K}$. There $\Delta G = 0$, so the entropy of fusion is $\Delta S = 6010/273.15 = 22.0\unit{J/(mol\,K)}$. Treat both as constant over a narrow range, as in the left panel of the figure.

- At $263.15\unit{K}$ ($-10^\circ\mathrm{C}$): $\Delta G = 6010 - 263.15\times22.00 = +220\unit{J/mol}$. Ice does not melt; the reverse process, freezing, has $\Delta G = -220\unit{J/mol}$ and is spontaneous.
- At $283.15\unit{K}$ ($10^\circ\mathrm{C}$): $\Delta G = -220\unit{J/mol}$. Ice melts.

**How good is the approximation?** The molar heat capacity of water exceeds that of ice by about $38\unit{J/(mol\,K)}$, so $\Delta H$ and $\Delta S$ do change a little. Including this gives $+213\unit{J/mol}$ at $-10^\circ\mathrm{C}$, a correction of $3\,\%$. The changes in $\Delta H$ and in $T\,\Delta S$ almost cancel.

## Useful work: the hydrogen fuel cell

A fuel cell combines hydrogen and oxygen at fixed temperature and pressure and delivers electrical work. For $\mathrm{H_2 + \tfrac12O_2 \to H_2O}$ (liquid) at $25^\circ\mathrm{C}$ and standard pressure, $\Delta H = -285.8\unit{kJ/mol}$ and $\Delta S = -163.3\unit{J/(mol\,K)}$. Hence

$$
\Delta G = -285.8 + 298.15\times0.1633 = -237.1\unit{kJ/mol} .
$$

Two moles of electrons pass through the circuit for each mole of water. Their charge is $2\mathcal F$, with $\mathcal F = 96\,485\unit{C/mol}$ the Faraday constant, and the electrical work at voltage $E$ is $2\mathcal FE$. The largest possible voltage is

$$
E = \frac{-\Delta G}{2\mathcal F} = \frac{237\,100}{192\,971} = 1.23\unit{V} .
$$

Of the $285.8\unit{kJ}$ that burning the hydrogen would give as heat, at most $237.1\unit{kJ}$, or $83\,\%$, can become electrical work. The other $48.7\unit{kJ}$ must be released as heat even by a perfect cell: the reaction uses up gas and lowers the entropy of the chemicals, and the surroundings must gain at least as much. A real cell under load gives a lower voltage and more heat.

## Phases and temperature dependence

Two phases of a pure substance at the same $T$ and $p$ can exchange molecules. Moving one from the phase with higher $\mu$ to the other lowers $G$, so the phase with the lower $\mu$ is the stable one. They coexist when the two values are equal, as developed in [conditions for phase equilibrium](../thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md). The slopes of $G$ explain the usual order: since $(\partial G/\partial T)_p = -S$, the curve of the phase with more entropy falls faster, and heating favours liquid over solid and gas over liquid. In the same way $(\partial G/\partial p)_T = V$ makes high pressure favour the denser phase.

A related formula shows how $G$ yields the enthalpy. Differentiate $G/T$ at constant pressure and use $\partial G/\partial T = -S$:

$$
\left(\frac{\partial(G/T)}{\partial T}\right)_p = -\frac{S}{T} - \frac{G}{T^2} = -\frac{TS + G}{T^2} = -\frac{H}{T^2} .
$$

This is the **Gibbs–Helmholtz equation**. Applied to differences, it says how $\Delta G$ of a reaction shifts with temperature when $\Delta H$ is known, which is what makes [chemical equilibrium](../open-and-chemical-systems/chemical-equilibrium.md) depend on temperature.

## Common mistakes

- **Reading "spontaneous" as "fast".** $\Delta G < 0$ says that a process may run, not how quickly. Hydrogen and oxygen can stay mixed for years until a spark starts the reaction.
- **Thinking that $\Delta G > 0$ makes a process impossible.** It cannot run *alone* at that $T$ and $p$. Work from outside drives it, as in the electrolysis of water, or a second process with a larger drop in $G$.
- **Applying the criterion outside its conditions.** At fixed $T$ and $V$ use $F$; for an isolated system use the entropy. When the system differs in temperature or pressure from its environment, see [availability and maximum work](availability-and-maximum-work.md).
- **Mixing units.** $\Delta H$ is usually given in $\mathrm{kJ/mol}$ and $\Delta S$ in $\mathrm{J/(mol\,K)}$: convert before subtracting, and use kelvins.
