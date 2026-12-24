---
id: thermodynamics/open-and-chemical-systems/entropy-of-mixing
title: "Entropy of mixing"
summary: "Mixing of ideal gases, partial pressures and the entropy increase."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-potential, thermodynamics/second-law/entropy-of-an-ideal-gas]
tags: [thermodynamics, entropy, mixtures]
aliases: [entropia di mescolamento]
references:
  - title: "Entropy of mixing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Entropy_of_mixing"
    license: "CC-BY-SA-4.0"
    note: "Expansion as the origin of the increase, zero change when each gas keeps its volume (Gibbs' theorem), and the Gibbs paradox."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Pull out the wall between a box of nitrogen and a box of oxygen, and in a while both gases are everywhere. Nobody has ever seen them sort themselves out again. No heat has flowed, the temperature and pressure are what they were, and the energy has not changed. Only the entropy has grown. This increase is the **entropy of mixing**. The picture to keep in mind is that nothing happens *between* the two gases: each simply spreads into more room, and there are vastly more ways to be spread out than to be confined to one side. That is why mixtures form by themselves, and why taking them apart at the same temperature and pressure always costs work.

## Derivation for ideal gases

Let $n_A$ moles of gas A occupy a volume $V_A$ and $n_B$ moles of gas B a volume $V_B$, both at the same temperature $T$ and pressure $p$. The box is rigid and insulated. Remove the partition. No heat enters and no work is done, so the internal energy is unchanged. For ideal gases, whose energy depends only on temperature, $T$ is unchanged too.

In an ideal gas the molecules do not interact, so each gas behaves as if the other were absent. Gas A goes from $V_A$ to $V = V_A + V_B$ at constant temperature. The process is irreversible, but entropy is a state function, so its change equals that of a reversible isothermal expansion between the same states ([entropy of an ideal gas](../second-law/entropy-of-an-ideal-gas.md)): $n_AR\ln(V/V_A)$, with $R = 8.314\unit{J/(mol\,K)}$. Adding both gases,

$$
\Delta S_\text{mix} = n_AR\ln\frac{V}{V_A} + n_BR\ln\frac{V}{V_B} .
$$

At equal $T$ and $p$ the volumes are proportional to the amounts, so $V_A/V = n_A/n = x_A$, the **mole fraction** of A, with $n = n_A + n_B$; likewise for B. With $n_A = nx_A$ and $\ln(1/x) = -\ln x$,

$$
\Delta S_\text{mix} = -nR\left(x_A\ln x_A + x_B\ln x_B\right), \qquad \Delta S_\text{mix} = -nR\sum_ix_i\ln x_i
$$

for two components and for any number. Every $x_i$ lies between $0$ and $1$, so every logarithm is negative and $\Delta S_\text{mix} > 0$.

![Molar entropy of mixing of two ideal gases as a function of the mole fraction: maximum $R\ln2$ for an equimolar mixture.](../../../figures/thermodynamics/open-and-chemical-systems/mixing-entropy.svg)

**Checks.** The result is in $\mathrm{J/K}$, since mole fractions have no dimensions. As $x_A \to 0$, $x_A\ln x_A \to 0$ and the entropy of mixing vanishes: there is nothing to mix. The curve is steepest at the ends, which means that the first traces of an impurity gain the most entropy per mole. This is why perfectly pure substances are so hard to make.

## Worked examples

**Equal amounts.** Mixing $1\unit{mol}$ of N₂ with $1\unit{mol}$ of O₂ doubles the volume of each: $\Delta S = 2R\ln2 = 11.5\unit{J/K}$.

**Dry air** from its components, with mole fractions $0.781$ of N₂, $0.210$ of O₂ and $0.009$ of Ar. Per mole of air the terms $-Rx_i\ln x_i$ are $1.61$, $2.72$ and $0.35\unit{J/K}$, in total

$$
\Delta S = 4.68\unit{J/K} .
$$

At $298.15\unit{K}$ the product $T\,\Delta S$ is $1.40\unit{kJ}$ per mole of air. Argon, less than $1\,\%$ of the molecules, provides $8\,\%$ of the entropy.

## Gibbs energy and partial pressures

In the mixture each gas has the partial pressure $p_i = x_ip$. Its [chemical potential](chemical-potential.md) therefore falls from the value $\mu_i^*(T, p)$ of the pure gas at the full pressure to $\mu_i^* + RT\ln x_i$. Summing over all components, the change of the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md) is

$$
\Delta G_\text{mix} = \sum_in_i(\mu_i - \mu_i^*) = nRT\sum_ix_i\ln x_i = -T\,\Delta S_\text{mix} .
$$

Comparing with $\Delta G = \Delta H - T\,\Delta S$ confirms that the enthalpy of mixing is zero: ideal mixing is driven by entropy alone. In real liquids molecules attract each other, $\Delta H_\text{mix}$ is not zero, and if it is large and positive the liquids refuse to mix. That case belongs to [solutions](solutions.md).

## What really raises the entropy

The name suggests that the mixing itself creates entropy. Three experiments, each with one mole of gas in each of two equal boxes, show that it does not.

![Three experiments with one mole of gas in each of two equal boxes, all at one temperature. Top: different gases (dots and squares) with the partition removed; each doubles its volume and the entropy grows by 11.5 J/K. Middle: the same gas on both sides; nothing changes. Bottom: two different gases put together into the volume of one box; each keeps its volume and the entropy does not change.](../../../figures/thermodynamics/open-and-chemical-systems/three-ways-of-mixing.svg)

1. **Different gases, partition removed.** Each gas doubles its volume, and $\Delta S = 2R\ln2$.
2. **Same gas, partition removed.** Nothing observable happens, and putting the partition back restores the initial state. $\Delta S = 0$.
3. **Different gases brought into the volume of one box.** The gases are now thoroughly mixed, but each has the same volume and temperature as before, so $\Delta S = 0$. The total pressure has doubled. In principle this can be done reversibly with semipermeable membranes; the result is known as Gibbs' theorem.

The entropy increase in case 1 comes from expansion. Mixing matters only because, at fixed total pressure, sharing a box means having more room.

## The Gibbs paradox

Case 2 looks as if it contradicts the formula, which contains no measure of how different the gases are. Two gases that are almost alike give $2R\ln2$; two identical ones give $0$. This jump is the **Gibbs paradox**.

Counting arrangements resolves it. Put $N$ molecules in $N$ places, $N_A$ of kind A and $N_B$ of kind B. The number of distinct patterns is $W = N!/(N_A!\,N_B!)$. With $S = k_\text{B}\ln W$, where $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$ is Boltzmann's constant (the gas constant $R$ per molecule), and Stirling's approximation $\ln N! \approx N\ln N - N$,

$$
\ln W \approx N\ln N - N_A\ln N_A - N_B\ln N_B = -N\left(x_A\ln x_A + x_B\ln x_B\right) ,
$$

where the linear terms cancel and $N = N_A + N_B$ was used. This is the formula above. But if A and B are the same, exchanging two molecules gives no new pattern: there is only *one*, $W = 1$, and $S = 0$. Whether two kinds of molecule can be told apart has a yes-or-no answer, so a jump is no contradiction. Quantum mechanics makes this precise: identical particles are indistinguishable in principle, not just in practice.

## The price of separation

Undoing the mixing at constant $T$ and $p$ needs at least the work $-\Delta G_\text{mix} = T\,\Delta S_\text{mix}$. For the two moles of N₂ and O₂ at $298\unit{K}$ that is $3.4\unit{kJ}$.

When only a little of one component is taken from a large amount of mixture, the composition stays constant and the minimum is $RT\ln(1/x)$ per mole extracted. For CO₂ in air, with $x = 4.2\times10^{-4}$, this is $2.479\times7.78 = 19.3\unit{kJ/mol}$. The logarithm is gentle: a gas ten times more dilute costs only $5.7\unit{kJ/mol}$ more. Real plants use several times the minimum, mostly because of irreversibility and because huge volumes of air must be moved.

For sea water, the same kind of minimum is the work against its [osmotic pressure](osmotic-pressure.md), about $27\unit{bar}$. That is $2.7\unit{MJ}$, or $0.75\unit{kWh}$, per cubic metre of fresh water when only a small fraction is extracted, and about $1\unit{kWh}$ when half of the water is, because the remaining brine becomes more concentrated.

## Common mistakes

- **Applying the formula to identical gases.** It counts distinguishable species only.
- **Using it at unequal pressures or temperatures.** Then $V_A/V \ne x_A$, and the volume and temperature terms must be computed for each gas.
- **Looking for a force that pulls A towards B.** There is none. The gases spread because of random motion.
- **Confusing the thermodynamic minimum with the actual cost.** It is a lower bound that no real process reaches.
