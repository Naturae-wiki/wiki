---
id: thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation
title: "Fundamental thermodynamic relation"
summary: "dU = T dS - p dV, with U(S, V) as a fundamental relation."
prerequisites: [thermodynamics/second-law/entropy, thermodynamics/first-law/first-law-of-thermodynamics]
tags: [thermodynamics, entropy, state-functions]
aliases: [relazione fondamentale della termodinamica]
references:
  - title: "Fundamental thermodynamic relation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fundamental_thermodynamic_relation"
    license: "CC-BY-SA-4.0"
    note: "Validity for irreversible changes between equilibrium states, constant composition, and extra terms for other variables."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The first law counts energy; the second law introduces entropy. Each on its own speaks partly about *processes*, through heat and work, which depend on the route taken. Put the two together and the route drops out. What remains is one equation about *states*: how the internal energy of a body differs between two neighbouring equilibrium states whose entropy and volume differ slightly. The picture to keep in mind is a landscape. Entropy and volume are the two map coordinates, the internal energy is the height, and temperature and pressure are the slopes of the ground in the two directions. Whoever has the full map of the landscape knows everything about the substance in equilibrium.

## The relation and its symbols

For a closed system of fixed composition whose only work is that of expansion,

$$
\dd U = T\,\dd S - p\,\dd V .
$$

Here $U$ is the internal energy in joules, $T$ the absolute temperature in kelvins, $S$ the [entropy](../second-law/entropy.md) in $\mathrm{J/K}$, $p$ the pressure in pascals and $V$ the volume in cubic metres. Both products are energies: $\mathrm{K}\times\mathrm{J/K} = \mathrm{J}$ and $\mathrm{Pa}\times\mathrm{m^3} = \mathrm{N\,m} = \mathrm{J}$. In each product one factor is **intensive** (the same for half the body as for the whole) and the other **extensive** (proportional to the size of the body). Such a pair, $(T, S)$ or $(p, V)$, is called *conjugate*.

## Derivation

Take two equilibrium states very close to each other and join them by a *reversible* process. Let $\delta Q$ be the heat absorbed by the system and $\delta W$ the work done by it.

1. The [first law](../first-law/first-law-of-thermodynamics.md) says $\dd U = \delta Q - \delta W$.
2. The definition of entropy says $\delta Q = T\,\dd S$, because the process is reversible.
3. For a fluid that expands reversibly, $\delta W = p\,\dd V$.

Substituting 2 and 3 into 1 gives $\dd U = T\,\dd S - p\,\dd V$.

Now look at what the result contains. $U$, $S$ and $V$ are state functions, and $T$ and $p$ are properties of the state. Nothing refers any longer to the process that was used. So the relation holds between any two neighbouring equilibrium states, **even if the change that actually took place was irreversible**. In that case only the identification of the single terms fails: $T\,\dd S$ is no longer the heat, and $p\,\dd V$ is no longer the work.

## A map of the energy

The relation tells us that the natural variables of $U$ are $S$ and $V$. Compare it with the general differential of a function of two variables,

$$
\dd U = \left(\frac{\partial U}{\partial S}\right)_V\dd S + \left(\frac{\partial U}{\partial V}\right)_S\dd V ,
$$

where the subscript names the variable held fixed. Since $\dd S$ and $\dd V$ can be chosen independently, the coefficients must agree:

$$
T = \left(\frac{\partial U}{\partial S}\right)_V, \qquad p = -\left(\frac{\partial U}{\partial V}\right)_S .
$$

![Two cuts through the energy function of 1 mol of monatomic ideal gas. Left: internal energy against entropy at fixed volume; the slope of the dashed tangent is the temperature, 300 K. Right: internal energy against volume at fixed entropy; the slope of the tangent is minus the pressure, −104 kPa. The dot is the same state in both.](../../../figures/thermodynamics/thermodynamic-potentials/energy-surface-slopes.svg)

The figure shows the two cuts through one state of a gas. On the left the curve grows steeper to the right: adding entropy at fixed volume makes the gas hotter. On the right it falls and flattens: a gas expanding without exchanging heat reversibly loses energy as work, and its pressure drops.

A function $U(S, V)$ of this kind is called a **fundamental relation** of the substance. One differentiation gives the temperature and pressure, and eliminating $S$ between them gives the equation of state. A second differentiation gives heat capacities and compressibilities. An equation of state such as $pV = nRT$ says less: it does not fix the heat capacity, which for a monatomic and a diatomic gas is different. The information is complete only in the natural variables; $U$ written as a function of $T$ and $V$ leaves the entropy undetermined by a function of volume.

**Example: the monatomic ideal gas.** Solving the [entropy of an ideal gas](../second-law/entropy-of-an-ideal-gas.md) for the energy gives, for $n$ moles and a reference state $(U_0, S_0, V_0)$,

$$
U(S, V) = U_0\left(\frac{V_0}{V}\right)^{2/3}\exp\left[\frac{2(S - S_0)}{3nR}\right],
$$

with $R = 8.314\unit{J/(mol\,K)}$. The derivative with respect to $S$ multiplies $U$ by $2/(3nR)$, so $T = 2U/(3nR)$, that is $U = \tfrac32nRT$. The derivative with respect to $V$ multiplies it by $-2/(3V)$, so $p = 2U/(3V)$. Together they give $pV = \tfrac23U = nRT$. The energy and the equation of state both come out of one function.

## Worked example: a small step and an irreversible one

Take $1\unit{mol}$ of this gas at $T = 300\unit{K}$, $V = 24.0\unit{L}$. Its pressure is $p = RT/V = 103.9\unit{kPa}$. Let the state change to $303\unit{K}$ and $24.3\unit{L}$.

- The exact energy change is $\Delta U = \tfrac32R\times3 = 37.4\unit{J}$.
- The entropy change is $\Delta S = \tfrac32R\ln\frac{303}{300} + R\ln\frac{24.3}{24.0} = 0.2274\unit{J/K}$, so $T\,\Delta S = 68.2\unit{J}$.
- The second term is $p\,\Delta V = 103.9\times0.3 = 31.2\unit{J}$.

The relation predicts $68.2 - 31.2 = 37.0\unit{J}$, about $1\,\%$ below the exact value. The small gap is there because the relation is differential: $T$ and $p$ change slightly during a finite step. For larger steps it has to be integrated.

Now let the same gas expand *freely* into a vacuum, from $24.00$ to $24.24\unit{L}$, inside an insulated container. No heat enters and no work is done: $Q = W = 0$, so $U$ and $T$ do not change. Yet $\Delta S = R\ln1.01 = 0.0827\unit{J/K}$, which gives $T\,\Delta S = 24.8\unit{J}$, and $p\,\Delta V = 24.9\unit{J}$. The two terms cancel to first order, as $\dd U = 0$ requires, although neither is the heat or the work of the real process.

## Other forms

**Entropy as the unknown.** Solving for $\dd S$,

$$
\dd S = \frac1T\,\dd U + \frac pT\,\dd V, \qquad \frac1T = \left(\frac{\partial S}{\partial U}\right)_V .
$$

This is the bridge to statistical mechanics, which counts the microscopic states $\Omega$ of given energy and volume, sets $S = k_\text{B}\ln\Omega$ and then reads the temperature from the slope.

**More variables.** If the number of particles $N$ can change, or if there are other kinds of work, each adds a conjugate pair:

$$
\dd U = T\,\dd S - p\,\dd V + \mu\,\dd N + \sum_iY_i\,\dd X_i .
$$

Here $\mu$ is the [chemical potential](../open-and-chemical-systems/chemical-potential.md), and $Y_i\,\dd X_i$ stands, for example, for tension times change of length or surface tension times change of area.

**Other natural variables.** In the laboratory it is easier to fix temperature or pressure than entropy. Exchanging a variable for its conjugate produces the [enthalpy](enthalpy.md) $H(S, p)$, the [Helmholtz free energy](helmholtz-free-energy.md) $F(T, V)$ and the [Gibbs free energy](gibbs-free-energy.md) $G(T, p)$, each carrying the same information as $U(S, V)$.

## Limits and common mistakes

- **Reading $T\,\dd S$ as "the heat" in every process.** This is true only for reversible changes, as the free expansion shows.
- **Believing that the relation itself needs reversibility.** Only the derivation uses a reversible path; the result does not.
- **Applying it to states out of equilibrium.** During a violent expansion the gas has no single $T$ or $p$. The relation links the end states, or small regions that are each close to equilibrium.
- **Forgetting the variable held fixed.** $(\partial U/\partial V)_S = -p$, but $(\partial U/\partial V)_T$ is zero for an ideal gas. The general formula for the second is the [energy equation](energy-equation.md).
- **Ignoring composition.** If a reaction changes the amounts of substance, the terms in $\mu$ are needed.

As a check, set $\dd S = 0$. Then $\dd U = -p\,\dd V$: in a reversible [adiabatic process](../first-law/adiabatic-process.md) all the work comes from the internal energy. Set $\dd V = 0$ and $\dd U = T\,\dd S$, the heat absorbed at constant volume.
