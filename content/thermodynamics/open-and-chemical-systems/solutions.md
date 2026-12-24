---
id: thermodynamics/open-and-chemical-systems/solutions
title: "Solutions"
summary: "Ideal and dilute solutions, Raoult's and Henry's laws."
prerequisites: [thermodynamics/open-and-chemical-systems/entropy-of-mixing]
tags: [thermodynamics, mixtures, solutions]
aliases: [soluzioni]
references:
  - title: "Raoult's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Raoult%27s_law"
    license: "CC-BY-SA-4.0"
    note: "Statement, ideal-solution assumptions, derivation from chemical potentials, and examples of positive and negative deviations."
  - title: "Henry's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Henry%27s_law"
    license: "CC-BY-SA-4.0"
    note: "Constants for oxygen and carbon dioxide in water at 298.15 K, the different forms of the constant, and the limits of the law."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Sugar in tea, oxygen in a river and alcohol in wine are all **solutions**: homogeneous mixtures, usually of a little **solute** in a lot of **solvent**. How strongly does each substance try to escape from the mixture into the air above it? For very similar molecules the answer is simple: in proportion to its share of the molecules. This is Raoult's law. For a small amount of a different substance, the escape is still proportional to its concentration but with another constant, and that is Henry's law. The picture to keep in mind is a crowd at an exit: the fewer the molecules of one kind, the fewer reach the surface each second, and how willingly each one leaves depends on its neighbours.

## Ideal solutions

Let $x_i$ be the **mole fraction** of component $i$, its share of the total number of moles. A liquid solution is **ideal** if at every composition each component has the [chemical potential](chemical-potential.md)

$$
\mu_i = \mu_i^*(T, p) + RT\ln x_i ,
$$

where $\mu_i^*$ is that of the pure liquid at the same temperature $T$ and pressure $p$, in $\mathrm{J/mol}$, and $R = 8.314\unit{J/(mol\,K)}$. The logarithm is the one found for mixed ideal gases in [entropy of mixing](entropy-of-mixing.md). Since $x_i < 1$, mixing always lowers $\mu_i$.

The Gibbs energy of mixing $n_i$ moles of each component is

$$
\Delta G_\text{mix} = \sum_in_i(\mu_i - \mu_i^*) = RT\sum_in_i\ln x_i < 0 .
$$

It does not depend on pressure, so the volume change $\partial\Delta G_\text{mix}/\partial p$ is zero. It is proportional to $T$, so the entropy change is $-\partial\Delta G_\text{mix}/\partial T = -R\sum_in_i\ln x_i$, and the enthalpy change $\Delta G_\text{mix} + T\,\Delta S_\text{mix}$ is zero. An ideal solution forms without giving off or absorbing heat and without shrinking or swelling. This is what one expects when unlike molecules attract each other as strongly as like ones and have similar sizes. It is not a gas: the molecules do interact, but every neighbour is equivalent. Benzene and toluene come close.

## Raoult's law

Let the solution be in equilibrium with its vapour, treated as an ideal gas. Each component has the same chemical potential in both, so with $p_i$ its partial pressure and $\mu_i^\circ$ its value in the gas at the standard pressure $p^\circ$,

$$
\mu_i^* + RT\ln x_i = \mu_i^\circ + RT\ln\frac{p_i}{p^\circ} .
$$

For the pure liquid, $x_i = 1$ and the vapour pressure is $p_i^*$, so $\mu_i^* = \mu_i^\circ + RT\ln(p_i^*/p^\circ)$. Subtracting the second equation from the first leaves $\ln x_i = \ln(p_i/p_i^*)$, or

$$
p_i = x_i\,p_i^* .
$$

The derivation neglects the slight dependence of $\mu_i^*$ on the total pressure, a good approximation for liquids well below the critical point.

![Raoult's law for an ideal binary solution: the partial pressures are linear in the mole fraction and add up to the total vapour pressure.](../../../figures/thermodynamics/open-and-chemical-systems/raoult.svg)

**Check.** For $x_i = 1$ the law gives the vapour pressure of the pure liquid, and for $x_i = 0$ none.

## Worked example: benzene, toluene and distillation

At $80^\circ\mathrm{C}$ pure benzene has a vapour pressure of about $101\unit{kPa}$ and pure toluene about $39\unit{kPa}$. In an equimolar solution the partial pressures are $0.5\times101 = 50.5\unit{kPa}$ and $0.5\times39 = 19.5\unit{kPa}$, in total $70\unit{kPa}$. By Dalton's law the mole fraction of benzene in the *vapour* is

$$
y = \frac{50.5}{70.0} = 0.72 .
$$

The vapour is richer in the more volatile component. Condense it, and the new liquid with $x = 0.72$ has a vapour pressure of $83.7\unit{kPa}$ and a vapour with $y = 0.87$. A third stage gives $y = 0.95$. This is **distillation**, shown as a staircase in the left panel below. In a distillation column the stages follow each other continuously, usually at constant pressure rather than at constant temperature.

![Left: benzene and toluene at 80 °C as an ideal solution. The solid line gives the pressure against the composition of the liquid, the dashed curve against that of the vapour; the arrows are three stages of evaporation and condensation starting from equal amounts. Right: partial pressure of a component of a non-ideal solution (solid). It approaches Raoult's line (dotted) when nearly pure and Henry's line (dashed) when very dilute.](../../../figures/thermodynamics/open-and-chemical-systems/distillation-and-henry-limit.svg)

## Dilute solutions and Henry's law

Most solutions are not ideal, but dilute ones are simple all the same. When solute molecules are rare, each is surrounded by solvent only. Adding a few more does not change that environment, so the partial pressure is proportional to the number present:

$$
p_\text{solute} = k_\text{H}\,x_\text{solute} .
$$

This is **Henry's law**. The constant $k_\text{H}$, in pascals, depends on temperature and on *both* substances. It differs from $p^*$, because it describes a solute molecule among solvent molecules rather than among its own kind.

The solvent then obeys Raoult's law. At fixed $T$ and $p$ the [Gibbs–Duhem equation](euler-relation-and-gibbs-duhem.md) for solvent 1 and solute 2 reads $x_1\,\dd\mu_1 = -x_2\,\dd\mu_2$. Henry's law means $\mu_2 = \text{const} + RT\ln x_2$, so $x_2\,\dd\mu_2 = RT\,\dd x_2 = -RT\,\dd x_1$. Hence $\dd\mu_1 = RT\,\dd x_1/x_1$, which integrates from the pure solvent to $\mu_1 = \mu_1^* + RT\ln x_1$. The two laws are two sides of one fact.

**Example: oxygen in a river.** For gases in water, tables often give the ratio of partial pressure to concentration: $770\unit{L\,atm/mol}$ for O₂ at $25^\circ\mathrm{C}$. Moist air at $1\unit{atm}$ contains O₂ at about $0.203\unit{atm}$, so the concentration is $0.203/770 = 2.6\times10^{-4}\unit{mol/L}$, or $8.4\unit{mg/L}$. That is all that fish have to breathe, and it falls as the water warms.

**Example: soda.** For CO₂ the ratio is $29\unit{L\,atm/mol}$. Under $4\unit{atm}$ of CO₂ the water holds $0.14\unit{mol/L}$, about $6\unit{g}$ per litre. In contact with open air, where CO₂ has only $4.2\times10^{-4}\unit{atm}$, the equilibrium amount is $0.6\unit{mg/L}$: nearly all of it eventually leaves. Nitrogen dissolved in a diver's body at high pressure forms bubbles for the same reason if the ascent is too fast.

## Non-ideal solutions

In general one writes $\mu_i = \mu_i^* + RT\ln a_i$, with $a_i = \gamma_ix_i$ the **activity** and $\gamma_i$ the **activity coefficient**; then $p_i = \gamma_ix_ip_i^*$. If unlike molecules attract less than like ones, $\gamma_i > 1$ and the vapour pressures lie above Raoult's line (ethanol–water). If they attract more, $\gamma_i < 1$ (chloroform–acetone).

The simplest model is $\ln\gamma_1 = w\,x_2^2$ and $\ln\gamma_2 = w\,x_1^2$, with $w$ a number measuring the mismatch. The right panel uses $w = 1$. At the two ends it reproduces the limiting laws: $\gamma \to 1$ for the nearly pure component and $\gamma \to e^w$ for the very dilute one, so $k_\text{H} = e^w\,p^* = 2.72\,p^*$.

Large deviations have visible effects.

- **Separation into two liquids.** The Gibbs energy of mixing per mole is $RT(x_1\ln x_1 + x_2\ln x_2 + w\,x_1x_2)$. Its second derivative with respect to $x_1$ is $RT\,(1/(x_1x_2) - 2w)$, which at $x_1 = \frac12$ becomes negative for $w > 2$. The uniform mixture is then unstable and splits, as oil and water do.
- **Azeotropes.** At some compositions liquid and vapour are equal, and simple distillation can go no further. For ethanol and water at atmospheric pressure this happens at about $96\,\%$ ethanol by mass.

## Limits and common mistakes

- **Using $p_i^*$ for a dilute solute.** Henry's constant is needed. For O₂ in water at $25^\circ\mathrm{C}$ there is no liquid oxygen to define $p^*$ at all, since the temperature is above its critical point.
- **Mixing up forms of Henry's constant.** Some tables give pressure over concentration, others the inverse, others use mole fractions. Read the units first.
- **Forgetting reactions.** The law concerns the dissolved molecule itself. Where CO₂ becomes bicarbonate, or oxygen binds to haemoglobin, the total amount taken up is larger and not proportional to pressure.
- **Counting formula units of salts.** Dissolved NaCl is present as separate ions, which must be counted one by one.

## Connections

This page extends the [entropy of mixing](entropy-of-mixing.md) to liquids. The lowering of the solvent's chemical potential by $-RT\ln x_\text{solvent}$ causes the [colligative properties](colligative-properties.md) and the [osmotic pressure](osmotic-pressure.md).
