---
id: general-chemistry/chemical-reactions/gas-stoichiometry
title: "Gas mixtures and gas stoichiometry"
summary: "Molar volume, Dalton's law of partial pressures and mole fractions, and reaction calculations in which reactants or products are gases."
prerequisites: [general-chemistry/chemical-reactions/stoichiometry, thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [chemistry, gases, partial-pressure, daltons-law, molar-volume, stoichiometry]
aliases: [stechiometria dei gas, legge di Dalton delle pressioni parziali, volume molare dei gas]
references:
  - title: "Chemistry 2e, Stoichiometry of Gaseous Substances, Mixtures, and Reactions"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68752/index.cnxml"
    license: "CC-BY-4.0"
    note: "Dalton's law, mole fractions, gases collected over water, reacting volumes in the ratio of the coefficients."
  - title: "Chemistry 2e, Water Properties"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68863/index.cnxml"
    license: "CC-BY-4.0"
    note: "Vapour pressure of water at 22 °C, 2.64 kPa."
  - title: "Chemistry 2e, Non-Ideal Gas Behavior"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68759/index.cnxml"
    license: "CC-BY-4.0"
    note: "Van der Waals constants of carbon dioxide, used to estimate the error of the ideal gas law; where the law fails."
  - title: "Chemistry 2e, Gas Pressure"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68750/index.cnxml"
    license: "CC-BY-4.0"
    note: "Air is roughly 21 % oxygen."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Gases are awkward to weigh but easy to measure by volume, pressure and temperature. For them these three quantities are enough to give the amount of substance, and the identity of the gas does not matter: at low pressure a mole of helium and a mole of carbon dioxide, at the same temperature and pressure, fill almost the same volume. This makes gases the simplest case of [stoichiometry](stoichiometry.md). In a reaction between gases, the coefficients of the equation can be read directly as volumes.

The same indifference makes mixtures simple. Each gas in a mixture behaves nearly as though it were alone in the container, and contributes its own share of the pressure.

## From volume to amount

The [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) $pV = nRT$ gives the amount in a sample,

$$
n = \frac{pV}{RT}
$$

with $p$ the pressure in $\mathrm{Pa}$, $V$ the volume in $\mathrm{m^3}$, $T$ the absolute temperature in $\mathrm{K}$ and $R = 8.314\unit{J/(mol\,K)}$. The **molar volume** $V_m = V/n = RT/p$ is the volume of one mole. It depends on the conditions, which must be stated:

- at $0^\circ\mathrm{C}$ and $1\unit{bar}$, $V_m = 22.71\unit{L/mol}$;
- at $0^\circ\mathrm{C}$ and $1\unit{atm} = 1.01325\unit{bar}$, $V_m = 22.41\unit{L/mol}$;
- at $25^\circ\mathrm{C}$ and $1\unit{bar}$, $V_m = 24.79\unit{L/mol}$.

The familiar "22.4 litres" belongs to the second set of conditions only.

## Partial pressures and Dalton's law

Put several gases in one container of volume $V$ at temperature $T$, and suppose that the mixture is ideal: the molecules take up negligible volume and do not attract each other, whatever their kind. The pressure then depends on how many molecules there are, not on which. With $n = \sum_i n_i$ the total amount,

$$
p = \frac{nRT}{V} = \frac{n_1RT}{V} + \frac{n_2RT}{V} + \dots = \sum_i p_i, \qquad p_i = \frac{n_iRT}{V}
$$

The term $p_i$ is the pressure that gas $i$ would exert if it filled the container alone at the same temperature. That the total pressure is the sum of these terms is **Dalton's law**. Dividing $p_i$ by $p$, the factor $RT/V$ cancels:

$$
p_i = x_i\,p, \qquad x_i = \frac{n_i}{n}
$$

The number $x_i$ is the **mole fraction** of gas $i$, dimensionless, with $\sum_i x_i = 1$. In general the **partial pressure** is defined as $x_i\,p$. For an ideal mixture it coincides with the pressure the gas would have alone.

The mole fraction is also the fraction by volume, in this sense: if the components are separated and each is brought to the pressure and temperature of the mixture, their volumes are $n_iRT/p = x_iV$. "Air is 21 per cent oxygen by volume" therefore means $x(\mathrm{O_2}) = 0.21$. At a total pressure of $1.00\unit{bar}$ the partial pressure of oxygen is $0.21\unit{bar}$.

## Reactions between gases

Take gases that react and form other gases, all measured at the same $p$ and $T$. They share one molar volume, so $V_i = n_iV_m$, and volumes stand in the same ratio as amounts, that is, as the coefficients. In

$$
2\,\mathrm{CO(g)} + \mathrm{O_2(g)} \rightarrow 2\,\mathrm{CO_2(g)}
$$

two litres of carbon monoxide consume one litre of oxygen and give two litres of carbon dioxide. Volume is not conserved: three litres become two, because three molecules become two.

If the container is rigid and the temperature is brought back to its starting value, the change shows in the pressure instead. Each partial pressure is proportional to the amount, $p_i = n_iRT/V$ with a common factor, so the calculation of the limiting reactant can be done with pressures. Start from $0.60\unit{bar}$ of $\mathrm{CO}$ and $0.50\unit{bar}$ of $\mathrm{O_2}$. Dividing by the coefficients gives $0.30$ and $0.50$: $\mathrm{CO}$ is limiting. The final values are

$$
p(\mathrm{CO}) = 0, \qquad p(\mathrm{O_2}) = 0.50 - 0.30 = 0.20\unit{bar}, \qquad p(\mathrm{CO_2}) = 2\times0.30 = 0.60\unit{bar}
$$

The total falls from $1.10$ to $0.80\unit{bar}$. More generally, for an extent of reaction $\xi$ at constant $V$ and $T$,

$$
\Delta p = \frac{RT}{V}\,\xi\sum_{\text{gases}}\nu_i
$$

where $\nu_i$ are the stoichiometric numbers (negative for reactants) of the gaseous substances alone. When their sum is zero, as in $\mathrm{H_2} + \mathrm{Cl_2} \rightarrow 2\,\mathrm{HCl}$ in the gas phase, the pressure does not reveal the progress of the reaction at all.

![Partial pressures stacked on top of one another while carbon monoxide burns in a rigid container, compared at one temperature. The thickness of each band is a partial pressure and the thick upper line is the total. The band of CO shrinks to nothing, that of oxygen from 0.50 to 0.20 bar, that of carbon dioxide grows to 0.60 bar, and the total falls from 1.10 to 0.80 bar.](../../../figures/general-chemistry/chemical-reactions/partial-pressures-during-a-reaction.svg)

## Worked example: hydrogen collected over water

Magnesium dissolves in an excess of dilute hydrochloric acid:

$$
\mathrm{Mg(s)} + 2\,\mathrm{HCl(aq)} \rightarrow \mathrm{MgCl_2(aq)} + \mathrm{H_2(g)}
$$

The hydrogen is led into an inverted tube filled with water, where it pushes the water out. The gas in the tube is then a mixture: it contains water vapour as well, close to the vapour pressure of water at that temperature. If the water levels inside and outside are equal, the total pressure equals that of the atmosphere, and by Dalton's law

$$
p(\mathrm{H_2}) = p_\text{atm} - p(\mathrm{H_2O})
$$

Let $0.100\unit{g}$ of magnesium ($M = 24.305\unit{g/mol}$) react at $22^\circ\mathrm{C}$ and $p_\text{atm} = 100.8\unit{kPa}$. The vapour pressure of water at this temperature is $2.64\unit{kPa}$.

1. Amount of hydrogen expected: $n = 0.100/24.305 = 4.11\times10^{-3}\unit{mol}$, since one mole of $\mathrm{Mg}$ gives one of $\mathrm{H_2}$.
2. Partial pressure of hydrogen: $100.8 - 2.64 = 98.16\unit{kPa}$.
3. Expected volume of moist gas:

$$
V = \frac{nRT}{p(\mathrm{H_2})} = \frac{4.114\times10^{-3}\times8.314\times295.15}{98.16\times10^{3}}\unit{m^3} = 1.029\times10^{-4}\unit{m^3} = 102.9\unit{mL}
$$

If $98.4\unit{mL}$ is collected, the ratio $98.4/102.9 = 0.956$ is the percentage yield, $95.6\,\%$. Had the vapour been ignored, the expected volume would have come out as $100.2\unit{mL}$, an error of $2.6\,\%$, which is just the share of water vapour in the total pressure.

## Worked example: air needed by a gas burner

How much air does the combustion of $1.00\unit{kg}$ of butane require?

$$
2\,\mathrm{C_4H_{10}(g)} + 13\,\mathrm{O_2(g)} \rightarrow 8\,\mathrm{CO_2(g)} + 10\,\mathrm{H_2O(g)}
$$

The amount of butane ($M = 58.12\unit{g/mol}$) is $1000/58.12 = 17.2\unit{mol}$, so $17.2\times13/2 = 112\unit{mol}$ of $\mathrm{O_2}$ is consumed. At $20^\circ\mathrm{C}$ and $1.00\unit{bar}$ this is a volume of $2.73\unit{m^3}$, and with $x(\mathrm{O_2}) = 0.21$ the air needed is $2.73/0.21 = 13.0\unit{m^3}$. Burning one kilogram takes as much oxygen as $13\unit{m^3}$ of air contain, which is why such burners need ventilation. The calculation gives the minimum. With less oxygen, combustion is incomplete and part of the carbon forms $\mathrm{CO}$.

## How good is the ideal assumption?

For a real gas the molar volume differs from $RT/p$. An estimate for carbon dioxide at $25^\circ\mathrm{C}$ and $1\unit{bar}$ with the [van der Waals equation](../../thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation.md) gives a volume about $0.4\,\%$ smaller than the ideal one, less than the usual errors of a simple experiment. Deviations grow with pressure and near condensation, and then Dalton's law fails together with the ideal gas law, because unlike molecules also attract each other. In the limit $p \to 0$ both become exact.

## Common mistakes

- **Using $22.4\unit{L/mol}$ at room temperature.** At $25^\circ\mathrm{C}$ and $1\unit{bar}$ the true value is about $11\,\%$ larger.
- **Reading volumes from coefficients for liquids and solids.** The rule holds only for gases at a common $p$ and $T$. If water condenses, its volume practically vanishes from the gas count.
- **Confusing mole fraction and mass fraction.** In air, $21\,\%$ of the molecules are $\mathrm{O_2}$, but its share of the mass is larger, about $23\,\%$, as its molecules are heavier than the average.
- **Thinking that partial pressures change when an inert gas is added.** At constant $V$ and $T$ the total pressure rises and $x_i$ falls, while $p_i = n_iRT/V$ stays the same.

## Connections

The page joins the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) to [stoichiometry](stoichiometry.md). Partial pressures return in the [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md) of gases, where they are divided by the standard pressure of $1\unit{bar}$, and in the solubility of gases in liquids. The irreversible mixing of ideal gases is treated under [entropy of mixing](../../thermodynamics/open-and-chemical-systems/entropy-of-mixing.md). In *kinetics*, the total pressure of a reacting gas is a way to follow its progress.
