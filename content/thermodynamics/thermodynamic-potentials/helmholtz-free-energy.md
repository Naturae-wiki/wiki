---
id: thermodynamics/thermodynamic-potentials/helmholtz-free-energy
title: "Helmholtz free energy"
summary: "F = U - TS, maximum work at constant temperature and equilibrium at fixed T and V."
prerequisites: [thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation, mechanics/hamiltonian-mechanics/legendre-transform]
tags: [thermodynamics, potentials, free-energy]
aliases: [energia libera di Helmholtz]
references:
  - title: "Helmholtz free energy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Helmholtz_free_energy"
    license: "CC-BY-SA-4.0"
    note: "Definition, maximum work at constant temperature, minimum principle, partition function, and the symbol A from Arbeit."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A gas in a cylinder can do work even when its internal energy does not change: at constant temperature it draws heat from its surroundings and turns it into work. So the internal energy is the wrong measure of what a system kept at fixed temperature can deliver. The right one subtracts the part of the balance that is tied to entropy and has to be settled as heat. This is the **Helmholtz free energy**, the amount "free" to become work at constant temperature. It plays for a system in a heat bath the part that potential energy plays in mechanics: the system slides downhill in it, the drop is the most work that can be extracted, and equilibrium lies at the bottom.

## Definition and differential

For a system with internal energy $U$ (in joules), absolute temperature $T$ (in kelvins) and entropy $S$ (in $\mathrm{J/K}$),

$$
F = U - TS .
$$

$F$ is a state function, extensive, and measured in joules. Chemists often write $A$, from the German *Arbeit*, work. Differentiating, $\dd F = \dd U - T\,\dd S - S\,\dd T$, and inserting the [fundamental relation](fundamental-thermodynamic-relation.md) $\dd U = T\,\dd S - p\,\dd V$, the terms in $\dd S$ cancel:

$$
\dd F = -S\,\dd T - p\,\dd V .
$$

The natural variables of $F$ are thus the temperature and the volume $V$, and its slopes are

$$
S = -\left(\frac{\partial F}{\partial T}\right)_V, \qquad p = -\left(\frac{\partial F}{\partial V}\right)_T .
$$

$F$ is the [Legendre transform](../../mechanics/hamiltonian-mechanics/legendre-transform.md) of $U(S, V)$ with respect to $S$, up to a sign: it exchanges the entropy, which no instrument can hold fixed directly, for its slope $T$, which a thermostat can. Geometrically, $F$ is the height at which the tangent to the curve $U(S)$, whose slope is $T$, meets the axis $S = 0$. Nothing is lost in the exchange: $F(T, V)$ determines the entropy, the pressure and, from $U = F + TS$, the energy.

## Maximum work at constant temperature

Let the system exchange heat only with a reservoir at temperature $T$, and take it from one equilibrium state at temperature $T$ to another at the same temperature. The [Clausius inequality](../second-law/clausius-inequality.md) limits the heat $Q$ it can absorb:

$$
Q \le T\,\Delta S .
$$

The first law gives the work done *by* the system, $W = Q - \Delta U$. Therefore

$$
W \le T\,\Delta S - \Delta U = -\Delta F ,
$$

where the last step uses the fact that $T$ is the same at the start and the end, so that $\Delta(TS) = T\,\Delta S$. The work of a system in a heat bath cannot exceed the *decrease* of its free energy; the limit is reached when the process is reversible.

Two remarks. First, only the end states need to be at temperature $T$; in between, the system may heat up or cool down. Second, $W$ is the total work, including that done against the atmosphere. When the surroundings are at constant pressure and only the other work is useful, the [Gibbs free energy](gibbs-free-energy.md) is the convenient quantity.

## Equilibrium: the minimum of F

Now fix the volume and allow no other work, so $W = 0$. The inequality becomes $\Delta F \le 0$: whatever happens spontaneously lowers $F$, and when $F$ can fall no further the system is in **equilibrium**. At fixed $T$ and $V$, equilibrium is the minimum of $F$ over all the states that the internal constraints allow.

This is not a new principle but the increase of entropy seen from inside the system. The reservoir loses the heat $Q = \Delta U$ (no work is done), so its entropy changes by $-\Delta U/T$. The total change is

$$
\Delta S_\text{tot} = \Delta S - \frac{\Delta U}{T} = -\frac{\Delta F}{T} .
$$

Maximum total entropy and minimum $F$ are the same condition.

The two terms of $U - TS$ compete. At low temperature the energy matters most, and states of low energy win, such as an ordered crystal. At high temperature the term $TS$ takes over, and states of high entropy win, such as a gas filling its container.

## Worked example: a piston between two gases

For $n$ moles of ideal gas at temperature $T$, integrate $(\partial F/\partial V)_T = -p = -nRT/V$ to get $F = -nRT\ln V + f(T)$, with $R = 8.314\unit{J/(mol\,K)}$ and $f$ a function of temperature alone.

A closed cylinder of $30\unit{L}$, with walls at $300\unit{K}$, is divided by a movable piston. On one side is $1\unit{mol}$ of gas in a volume $V_1$, on the other $2\unit{mol}$ in $30\unit{L} - V_1$. The free energies add:

$$
F(V_1) = -RT\left[\ln V_1 + 2\ln(30\unit{L} - V_1)\right] + \text{const} .
$$

Setting the derivative to zero, $1/V_1 = 2/(30\unit{L} - V_1)$, so $V_1 = 10\unit{L}$. Since each side's $\partial F/\partial V$ is minus its pressure, this is the condition of **equal pressures**: $249\unit{kPa}$ on both sides.

![Left: a closed cylinder at 300 K with a piston between 1 mol and 2 mol of gas, at the start (pressures 166 and 333 kPa) and at equilibrium (249 kPa on both sides). Right: the total free energy against the volume of the 1 mol side. It has its minimum at 10 L; from the starting point at 15 L it can fall by 424 J, the most work the piston can deliver.](../../../figures/thermodynamics/thermodynamic-potentials/free-energy-minimum.svg)

Start with the piston held at $V_1 = 15\unit{L}$. With $RT = 2494\unit{J/mol}$,

$$
\Delta F = -2494\left[\ln\frac{10}{15} + 2\ln\frac{20}{15}\right] = -2494\times(-0.4055 + 0.5754) = -424\unit{J} .
$$

If the piston drives a machine slowly enough, it delivers $424\unit{J}$. The internal energy of the gases does not change, since their temperature is the same at the end; all the work comes from heat supplied by the walls. If the piston is simply let go, it swings back and forth until friction stops it at the same place. Then no work is obtained, and the total entropy grows by $424/300 = 1.41\unit{J/K}$.

**Check.** The work can also be found directly. The large side expands from $15$ to $20\unit{L}$ and does $2RT\ln(20/15) = 1435\unit{J}$; the small side is compressed and absorbs $RT\ln(15/10) = 1011\unit{J}$. The difference is $424\unit{J}$.

## From the partition function

In statistical mechanics $F$ is the potential that comes out first. For a system in a heat bath with energy levels $E_i$, the *partition function* is $Z = \sum_i e^{-E_i/(k_\text{B}T)}$, with $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$, and

$$
F = -k_\text{B}T\ln Z .
$$

One consequence can be checked. The mean energy is $\sum_i E_ie^{-E_i/(k_\text{B}T)}/Z = k_\text{B}T^2\,\partial\ln Z/\partial T$ at fixed volume. Thermodynamics gives, from $U = F + TS$ and $S = -\partial F/\partial T$,

$$
U = F - T\left(\frac{\partial F}{\partial T}\right)_V = -T^2\left(\frac{\partial(F/T)}{\partial T}\right)_V .
$$

With $F/T = -k_\text{B}\ln Z$ the two agree. The equation of state follows from $p = -(\partial F/\partial V)_T$, so computing $Z$ is enough to know the substance.

## Limits and common mistakes

- **Using $W \le -\Delta F$ when the end temperatures differ.** The proof needs both end states at the temperature of the single reservoir. For the general case see [availability and maximum work](availability-and-maximum-work.md).
- **"F always decreases."** Only at fixed $T$ and $V$ with no work exchanged. Compress a gas at constant temperature and its free energy increases, at the expense of whoever pushes.
- **"The free energy is a part of the internal energy."** In the example $U$ stays constant while $F$ falls by $424\unit{J}$: the work comes from the reservoir's heat.
- **Minimizing $F$ over $V$ in a system open to the atmosphere.** At fixed pressure the quantity that is minimal is $G$, not $F$.
- **Forgetting the sign of the slopes.** Both are negative: $F$ decreases with $T$ at fixed $V$ when $S > 0$, and with $V$ at fixed $T$ when $p > 0$.
