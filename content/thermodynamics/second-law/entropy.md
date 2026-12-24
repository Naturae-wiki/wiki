---
id: thermodynamics/second-law/entropy
title: "Entropy"
summary: "The state function S with dS = delta Q_rev / T, defined from the Clausius equality."
prerequisites: [thermodynamics/second-law/clausius-inequality]
tags: [thermodynamics, entropy, second-law]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Entropy\" and \"Entropy as a Macroscopic Quantity\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.3 \"Second Law of Thermodynamics: Entropy\"."
  - title: "Entropy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Entropy"
    license: "CC-BY-SA-4.0"
    note: "Definition, unit, Clausius's naming of entropy in 1865, and phase changes."
aliases: [entropia]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Heat is not a property of a body. How much of it a gas absorbs on the way from one state to another depends on the route. But divide each small amount of heat by the temperature at which it enters, add up along a reversible route, and something remarkable happens: the total is the same for every route. Whatever is the same for all routes must be a property of the end states. Rudolf Clausius recognized this property and in 1865 named it **entropy**, from the Greek word for transformation. The picture to keep in mind is a climb between two camps: the distance walked depends on the path, the difference in altitude does not. Heat is like the distance, entropy like the altitude. It is the quantity in which the second law is most simply written.

## Definition

Let a system pass reversibly from an equilibrium state $A$ to an equilibrium state $B$. At each stage it absorbs a small heat $\delta Q_\text{rev}$, in joules, at absolute temperature $T$, in kelvins. The change of its **entropy** $S$ is

$$
\dd S = \frac{\delta Q_\text{rev}}{T}, \qquad S_B - S_A = \int_A^B\frac{\delta Q_\text{rev}}{T} .
$$

The unit is the joule per kelvin, $\mathrm{J/K}$. The symbol $\delta Q$ is a reminder that heat is not the change of anything, whereas $\dd S$ is. Entropy is **extensive**: two identical bodies absorb twice the heat at the same temperature, so they gain twice the entropy. The definition gives only differences; fixing an absolute value takes the [third law](../thermodynamic-potentials/third-law.md).

## Why it is a state function

The proof rests on the [Clausius inequality](clausius-inequality.md), which for a *reversible* cycle becomes an equality:

$$
\oint\frac{\delta Q_\text{rev}}{T} = 0 .
$$

Take two reversible paths, $a$ and $b$, from $A$ to $B$. Go out along $a$ and return along $b$ reversed. This is a reversible cycle, so

$$
\int_{A,\,a}^{B}\frac{\delta Q_\text{rev}}{T} + \int_{B,\,b}^{A}\frac{\delta Q_\text{rev}}{T} = 0 .
$$

Reversing a path changes the sign of every $\delta Q_\text{rev}$, so the second integral is minus the integral along $b$ from $A$ to $B$. Therefore

$$
\int_{A,\,a}^{B}\frac{\delta Q_\text{rev}}{T} = \int_{A,\,b}^{B}\frac{\delta Q_\text{rev}}{T} .
$$

The value depends only on $A$ and $B$. Choose a reference state $O$, set $S_O$ by convention, and every other state has a definite entropy.

## A test with numbers

Take $1\unit{mol}$ of a monatomic ideal gas from $A$ ($300\unit{K}$, volume $V$) to $B$ ($600\unit{K}$, volume $2V$). Since $p = nRT/V$, the pressure is the same in both states. The molar heat capacities are $C_V = \tfrac32R$ and $C_p = \tfrac52R$, with $R = 8.314\unit{J/(mol\,K)}$.

**Path a, at constant pressure.** The heat is $Q = C_p\,\Delta T = 6236\unit{J}$, and

$$
\Delta S = \int_{300}^{600}\frac{C_p\,\dd T}{T} = C_p\ln2 = 14.4\unit{J/K} .
$$

**Path b, isothermal expansion to $2V$, then heating at constant volume.** The heats are $R\times300\times\ln2 = 1729\unit{J}$ and $C_V\times300 = 3741\unit{J}$, together $5470\unit{J}$. The entropy change is

$$
\Delta S = R\ln2 + C_V\ln2 = 5.76 + 8.64 = 14.4\unit{J/K} .
$$

The heats differ by $765\unit{J}$, the entropy changes not at all. The agreement is exact, because $C_p = C_V + R$.

![Left: two reversible paths from A to B on the pressure–volume plane, an isobar (solid) and an isotherm followed by an isochore (dashed). Right: the running sum of heat over temperature against the heat absorbed. The paths take in different heats but end at the same total, 14.4 J/K.](../../../figures/thermodynamics/second-law/entropy-path-independence.svg)

The right-hand graph also shows why the temperature matters. The slope of each curve is $1/T$: heat absorbed while the gas is cool raises the entropy more than the same heat absorbed when it is hot. Path b takes in its first $1729\unit{J}$ at the lowest temperature, $300\unit{K}$, so it climbs faster at first and needs less heat in all to reach the same height.

## Computing entropy changes

Because $S$ is a state function, $\Delta S$ for **any** process between equilibrium states, reversible or not, can be computed on whatever reversible path between the same states is convenient.

- **Heating** with constant heat capacity $C$ (in $\mathrm{J/K}$) from $T_1$ to $T_2$: $\Delta S = \int C\,\dd T/T = C\ln(T_2/T_1)$.
- **Phase change** of a mass $m$ with latent heat $L$ (in $\mathrm{J/kg}$) at temperature $T$: $T$ is constant, so $\Delta S = mL/T$.
- **Isothermal expansion of an ideal gas**: $Q = nRT\ln(V_2/V_1)$, so $\Delta S = nR\ln(V_2/V_1)$.
- **Reversible adiabatic process**: $\delta Q_\text{rev} = 0$ throughout, so $\Delta S = 0$. Such a process is called *isentropic*.

**Example: from ice to steam.** Take $1.0\unit{kg}$ of ice at $273\unit{K}$, at atmospheric pressure.

| Stage | Heat | $\Delta S$ |
|---|---|---|
| melting at $273.15\unit{K}$ | $334\unit{kJ}$ | $334/273.15 = 1.22\unit{kJ/K}$ |
| warming to $373.15\unit{K}$ | $419\unit{kJ}$ | $4.186\ln(373.15/273.15) = 1.31\unit{kJ/K}$ |
| boiling at $373.15\unit{K}$ | $2256\unit{kJ}$ | $2256/373.15 = 6.05\unit{kJ/K}$ |

The total is $8.57\unit{kJ/K}$. Boiling dominates: molecules that were packed together become free to roam over a volume more than a thousand times larger.

## Entropy and the second law

Along an irreversible path the integral of $\delta Q/T$, with $T$ the temperature of the source of heat, is *smaller* than $\Delta S$. Close such a path with a reversible return and the Clausius inequality gives

$$
\int_A^B\frac{\delta Q}{T} \le S_B - S_A .
$$

For an isolated system $\delta Q = 0$, hence $\Delta S \ge 0$: the [principle of increase of entropy](principle-of-increase-of-entropy.md).

The ice above shows it. Suppose that all the heat, $3009\unit{kJ}$, came from a hotplate at $500\unit{K}$. The plate loses $3009/500 = 6.017\unit{kJ/K}$ while the water gains $8.574\unit{kJ/K}$. The total rises by $2.56\unit{kJ/K}$, the mark of heat having crossed a large temperature gap.

For a closed system whose only work is $p\,\dd V$, put $\delta Q_\text{rev} = T\,\dd S$ into the first law. This gives the [fundamental thermodynamic relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md), $\dd U = T\,\dd S - p\,\dd V$, where only state variables appear.

## Microscopic meaning

Boltzmann connected entropy with counting. If $\Omega$ is the number of microscopic arrangements compatible with the macroscopic state, then

$$
S = k_\text{B}\ln\Omega,
$$

with $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$. The logarithm makes entropy additive: for two independent bodies the numbers of arrangements multiply, so the entropies add. The isothermal result fits: when the volume doubles, each of the $N$ molecules has twice as many places to be, $\Omega$ grows by a factor $2^N$, and $\Delta S = Nk_\text{B}\ln2 = nR\ln2$, as found above. More is said in [entropy and irreversibility](entropy-and-irreversibility.md).

## Common mistakes

- **Using the actual heat in an irreversible process.** In a free expansion $Q = 0$, yet $\Delta S = nR\ln(V_2/V_1) > 0$. Only a reversible path gives the right integral.
- **"Entropy can never decrease."** That of an *isolated* system cannot. Water freezing in a freezer loses entropy, and its surroundings gain at least as much.
- **"Adiabatic means constant entropy."** Only if the process is also reversible.
- **Using Celsius temperatures**, in $Q/T$ or inside the logarithm.
- **Taking "disorder" too literally.** It is a rough image. The number of arrangements is the precise idea.

## Connections

This page builds on the [Clausius inequality](clausius-inequality.md). The [entropy of an ideal gas](entropy-of-an-ideal-gas.md) works out $S(T, V)$, [entropy change in irreversible processes](entropy-change-in-irreversible-processes.md) treats conduction, mixing and free expansion, and [temperature–entropy diagrams](temperature-entropy-diagrams.md) turn heat into an area.
