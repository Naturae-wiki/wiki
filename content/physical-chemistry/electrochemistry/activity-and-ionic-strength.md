---
id: physical-chemistry/electrochemistry/activity-and-ionic-strength
title: "Activity and ionic strength"
summary: "Effective concentrations that keep equilibrium expressions exact in real solutions, activity coefficients and the ionic strength."
prerequisites: [general-chemistry/chemical-reactions/electrolytes-in-solution, thermodynamics/open-and-chemical-systems/solutions]
tags: [physical-chemistry, electrochemistry, activity, ionic-strength, electrolytes]
aliases: [attività, coefficiente di attività, forza ionica]
references:
  - title: "Traceable Values for Activity and Osmotic Coefficients in Aqueous Sodium Chloride Solutions at Temperatures from 273.15 to 373.15 K up to the Saturated Solutions"
    author: "Lauri J. Partanen, Jaakko I. Partanen"
    url: "https://acris.aalto.fi/ws/portalfiles/portal/53170593/acs.jced.0c00402.pdf"
    license: "CC-BY-4.0"
    note: "Mean activity coefficients of NaCl at 25 °C from 0.2 to 6 mol/kg and the fitted equation below 0.2 mol/kg, used for the figure."
  - title: "Activity coefficient"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Activity_coefficient"
    license: "CC-BY-SA-4.0"
    note: "Why single-ion coefficients cannot be measured separately, mean coefficient, methods of measurement, rise at high concentration and hydration."
  - title: "Theoretical Mean Activity Coefficients of Strong Electrolytes in Aqueous Solutions from 0 to 100 °C"
    author: "Walter J. Hamer"
    url: "https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds24.pdf"
    license: "public-domain"
    note: "NSRDS-NBS 24 (1968). Constant A = 0.51 at 25 °C; Davies and other equations tabulated up to an ionic strength of 0.1; they are estimates."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Equilibrium constants are often written with concentrations, and in very dilute solutions this works. In a solution that contains many ions it does not. Silver chloride dissolves somewhat better in a potassium nitrate solution than in pure water, although neither potassium nor nitrate ions appear in the reaction. If the product of the concentrations were the constant, this could not happen.

What has changed is the surroundings of the silver and chloride ions. Ions of opposite charge are, on average, a little closer to each other than ions of like charge, and this lowers their energy. An ion in such company has less tendency to react, precipitate or change electrode potentials than its concentration suggests. The **activity** is the effective concentration that takes this into account. It is defined so that the thermodynamic equations keep their simple form, and all the complications are gathered in one correction factor.

## Definition

The chemical potential of a solute $i$ is written

$$
\mu_i = \mu_i^\circ + RT\ln a_i, \qquad a_i = \gamma_i\,\frac{c_i}{c^\circ}
$$

- $\mu_i$ is in $\mathrm{J/mol}$, $R$ is the gas constant and $T$ the temperature;
- $a_i$ is the **activity**, a pure number;
- $c_i$ is the concentration and $c^\circ = 1\unit{mol/L}$ the standard one;
- $\gamma_i$ is the **activity coefficient**, also a pure number.

The definition is completed by a reference: $\gamma_i\to1$ when the solution becomes infinitely dilute. This differs from the choice made for liquid mixtures in [solutions](../../thermodynamics/open-and-chemical-systems/solutions.md), where $a = \gamma x$ and the coefficient is 1 for the *pure* substance. For a dissolved ion a pure state is of no use, so Henry's-law behaviour is the reference. The standard state is therefore a hypothetical one: a solution at $1\unit{mol/L}$ in which the ions behave as if they were still far apart.

Precise measurements use the molality $b$, in $\mathrm{mol/kg}$ of solvent, because it does not vary with temperature. Then $a_i = \gamma_ib_i/b^\circ$ with $b^\circ = 1\unit{mol/kg}$. In dilute aqueous solutions near room temperature the two scales nearly coincide.

Splitting the logarithm shows the meaning of $\gamma_i$:

$$
\mu_i = \underbrace{\mu_i^\circ + RT\ln\frac{c_i}{c^\circ}}_{\text{ideal}} + RT\ln\gamma_i
$$

The last term is the molar work of the interactions. For $\gamma = 0.78$ at $25\,^\circ\mathrm{C}$ it is $-0.62\unit{kJ/mol}$, small beside the energies of chemical bonds but enough to shift an equilibrium.

## The mean activity coefficient

Cations cannot be added to a solution without anions, so measurements give only combinations of the coefficients of both. Consider a salt that yields $\nu_+$ cations and $\nu_-$ anions, with $\nu = \nu_++\nu_-$. The non-ideal part of its chemical potential is

$$
RT\,(\nu_+\ln\gamma_++\nu_-\ln\gamma_-) = \nu RT\ln\gamma_\pm
$$

which defines the **mean activity coefficient**

$$
\gamma_\pm = \left(\gamma_+^{\nu_+}\,\gamma_-^{\nu_-}\right)^{1/\nu}
$$

For $\mathrm{NaCl}$ it is $\sqrt{\gamma_+\gamma_-}$, for $\mathrm{CaCl_2}$ it is $(\gamma_+\gamma_-^2)^{1/3}$. Values for single ions, as used below, rest on a model or a convention that divides $\gamma_\pm$ between the ions.

How is $\gamma_\pm$ measured? The voltage of a suitable *galvanic cell* depends on the activities of the ions directly. Alternatively one measures the solvent, through its vapour pressure, osmotic pressure or freezing point. The activities of solvent and solute are tied together by the [Gibbs-Duhem relation](../../thermodynamics/open-and-chemical-systems/euler-relation-and-gibbs-duhem.md), so one gives the other.

## Ionic strength

In dilute solution the effect of the surrounding ions depends mostly on how many there are and on their charges, and little on which ions they are. The quantity that sums them up is the **ionic strength**

$$
I = \frac12\sum_i c_i\,z_i^2
$$

where the sum runs over *all* ions in the solution and $z_i$ is the charge number. It has the unit of a concentration, $\mathrm{mol/L}$. The square gives multiply charged ions a large weight, and makes the sign irrelevant. The factor $\frac12$ makes $I = c$ for a fully dissociated salt of singly charged ions. For other salts at concentration $c$:

| Salt | $I$ | $I$ at $c = 0.010\unit{mol/L}$ |
|---|---|---|
| $\mathrm{NaCl}$ | $\frac12(c+c) = c$ | $0.010$ |
| $\mathrm{CaCl_2}$ | $\frac12(4c+2c) = 3c$ | $0.030$ |
| $\mathrm{MgSO_4}$ | $\frac12(4c+4c) = 4c$ | $0.040$ |
| $\mathrm{LaCl_3}$ | $\frac12(9c+3c) = 6c$ | $0.060$ |

These figures assume complete dissociation. In $\mathrm{MgSO_4}$ part of the ions form pairs, and the true value is lower. For a weak electrolyte only the ionised fraction counts.

## How the coefficient varies

For small $I$ the logarithm of $\gamma$ falls as $z^2\sqrt I$, a result derived in *Debye-Hückel theory*. For quick estimates up to about $0.1\unit{mol/L}$ a common empirical extension is the **Davies equation**, for water at $25\,^\circ\mathrm{C}$:

$$
\log_{10}\gamma_i = -0.51\,z_i^2\left(\frac{\sqrt I}{1+\sqrt I}-0.3\,I\right), \qquad I \text{ in } \mathrm{mol/L}
$$

![Left: measured mean activity coefficient of sodium chloride in water at 25 °C. It falls quickly from 1, has a flat minimum of 0.661 near 1.2 mol/kg and climbs back to 0.99 at 6 mol/kg. Right: estimates from the Davies equation for ions of charge one, two and three; at an ionic strength of 0.1 mol/L they are 0.78, 0.37 and 0.11.](../../../figures/physical-chemistry/electrochemistry/activity-coefficients-of-ions.svg)

The left panel shows real data. Attraction dominates at first and $\gamma_\pm$ drops. At higher molality it rises again, and in very concentrated solutions of several salts it exceeds 1. The usual explanation has two parts. Ions at close quarters repel one another by their size; and they bind water, so that less is left to act as solvent. At $6\unit{mol/kg}$ there are $55.5\unit{mol}$ of water for $12\unit{mol}$ of ions, fewer than five molecules for each. A value of $\gamma$ near 1 at that point does not mean ideal behaviour: two large effects happen to cancel.

## Worked example: the salt effect on solubility

For silver chloride the exact condition of equilibrium is

$$
K_{sp} = a_\mathrm{Ag^+}\,a_\mathrm{Cl^-} = \gamma_\pm^2\,\left(\frac{s}{c^\circ}\right)^2 \qquad\Rightarrow\qquad \frac{s}{c^\circ} = \frac{\sqrt{K_{sp}}}{\gamma_\pm}
$$

with $s$ the solubility. $K_{sp} = 1.6\times10^{-10}$ at $25\,^\circ\mathrm{C}$ is a true constant.

1. In pure water the ions are so few that $\gamma_\pm\approx1$ and $s = 1.26\times10^{-5}\unit{mol/L}$.
2. In $0.100\unit{mol/L}$ $\mathrm{KNO_3}$ the ionic strength is $0.100\unit{mol/L}$; the dissolved silver chloride adds nothing noticeable.
3. The Davies equation gives $\sqrt I/(1+\sqrt I) = 0.2403$, then $0.2403-0.0300 = 0.2103$, and $\log_{10}\gamma = -0.1072$, so $\gamma_\pm = 0.781$. Measured sodium chloride at the same strength has $0.779$.
4. Hence $s = 1.26\times10^{-5}/0.781 = 1.62\times10^{-5}\unit{mol/L}$, an increase of 28%.

For a salt of two *doubly* charged ions the coefficient is $0.37$ and the solubility rises by a factor of $2.7$. Conversely, adding a salt that shares an ion, such as $\mathrm{KCl}$, lowers the solubility of silver chloride at first by the common-ion effect, which is far stronger.

**What a pH meter sees.** Ethanoic acid at $0.100\unit{mol/L}$, with $K_a = 1.8\times10^{-5}$, has $[\mathrm{H_3O^+}] = 1.33\times10^{-3}$ if activity coefficients are ignored. In $0.100\unit{mol/L}$ $\mathrm{NaCl}$ the condition $\gamma_\pm^2x^2/(c-x) = K_a$, with the coefficient of the neutral acid set to 1, gives $x = 1.70\times10^{-3}\unit{mol/L}$, 28% more. But the pH is defined by the activity, and $-\log_{10}(0.781\times1.70\times10^{-3}) = 2.88$, the same as before. The ionisation has increased while the pH hardly moves.

## Checks

- **Dilution.** As $I\to0$, $\gamma\to1$ and $a_i\to c_i/c^\circ$: the elementary expressions return.
- **Neutral molecules.** With $z = 0$ the electrostatic formula gives $\gamma = 1$. In reality the coefficient of a neutral solute changes slowly, usually rising with the salt content (*salting out*), but far less than that of ions in dilute solution.
- **Electroneutrality.** In a list of ions used to compute $I$, $\sum_ic_iz_i$ must vanish. $\mathrm{CaCl_2}$ at $0.0500$ with $\mathrm{NaCl}$ at $0.100\unit{mol/L}$ gives $\frac12(4\times0.0500+0.100+0.200) = 0.250\unit{mol/L}$.

## Common mistakes

- **Leaving out the bystanders.** All ions count in $I$, including those that take no part in the reaction.
- **Confusing ionic strength with total ion concentration.** They are different sums; for $\mathrm{NaCl}$ the first is half the second.
- **Saying that the equilibrium constant changes with added salt.** The constant in activities does not. What changes is the ratio of concentrations, sometimes tabulated as a *conditional constant* for a given ionic strength.
- **Taking activity as the fraction of "free" ions.** All the ions are present. The coefficient measures an energy, and it can exceed 1.
- **Using the Davies equation at any concentration.** Beyond a few tenths of $\mathrm{mol/L}$ each salt has its own behaviour and needs measured data.

## Connections

The page extends [electrolytes in solution](../../general-chemistry/chemical-reactions/electrolytes-in-solution.md) and the idea of activity from [solutions](../../thermodynamics/open-and-chemical-systems/solutions.md). *Debye-Hückel theory* explains the $\sqrt I$ and the constant $0.51$. Activities, not concentrations, enter the *Nernst equation*, and for that reason the electrodes of *potentiometry and ion-selective electrodes* are calibrated with solutions of controlled ionic strength.
