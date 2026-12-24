---
id: thermodynamics/open-and-chemical-systems/colligative-properties
title: "Colligative properties"
summary: "Vapour-pressure lowering, boiling-point elevation and freezing-point depression."
prerequisites: [thermodynamics/open-and-chemical-systems/solutions]
tags: [thermodynamics, solutions]
aliases: [proprietà colligative]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Salt on an icy road, the sea still liquid at $-1^\circ\mathrm{C}$ and syrup boiling above $100^\circ\mathrm{C}$ have one cause. Dissolving something in a liquid makes the liquid state more comfortable for the solvent: its molecules are diluted, and they have less tendency to leave, whether into vapour or into ice. So the solution evaporates less, boils later and freezes later than the pure solvent. In a dilute solution what counts is how *many* particles are dissolved, not what they are. Effects of this kind are called **colligative properties**. There are four: a lower vapour pressure, a higher boiling point, a lower freezing point and the [osmotic pressure](osmotic-pressure.md), which has its own page.

## The common origin

Let a solution contain solvent with mole fraction $x$ and solute with mole fraction $x_s = 1 - x$. If the solution is ideal, or dilute enough, the [chemical potential](chemical-potential.md) of the solvent is ([solutions](solutions.md))

$$
\mu = \mu_\text{l}^* + RT\ln(1 - x_s) \approx \mu_\text{l}^* - RT\,x_s ,
$$

where $\mu_\text{l}^*$ is that of the pure liquid at the same temperature $T$ and pressure, in $\mathrm{J/mol}$, and $R = 8.314\unit{J/(mol\,K)}$. The approximation holds for $x_s \ll 1$. Whatever the solute, the solvent's chemical potential drops by $RT\,x_s$.

Two assumptions complete the picture. The solute is **non-volatile**, so the vapour is pure solvent. And it does not enter the crystal, so the ice is pure solvent too. Then the chemical potentials of vapour and solid are untouched, and only the line of the liquid moves down.

![Chemical potential of solvent in solid, liquid and gas versus temperature: lowering the liquid line widens the range where the liquid is stable, raising the boiling point and lowering the freezing point.](../../../figures/thermodynamics/open-and-chemical-systems/colligative.svg)

The stable phase is the one with the lowest chemical potential, and phases coexist where lines cross. Lowering the liquid line moves both crossings outwards. The liquid gains ground on both sides.

## Lower vapour pressure

The vapour over the solution has the pressure given by Raoult's law, $p = (1 - x_s)\,p^*$, with $p^*$ the vapour pressure of the pure solvent. Hence

$$
\frac{p^* - p}{p^*} = x_s .
$$

**Example.** Dissolve $1\unit{mol}$ of sugar in $1\unit{kg}$ of water, which is $55.5\unit{mol}$. Then $x_s = 1/56.5 = 0.0177$. At $25^\circ\mathrm{C}$ the vapour pressure of water falls from $3.17\unit{kPa}$ by $0.056\unit{kPa}$, less than two per cent.

## Freezing and boiling points

Let the pure solvent freeze at $T_f$, and the solution at $T_f + \Delta T$. At the new freezing point the solid and the solvent in the solution have equal chemical potentials:

$$
\mu_\text{s}^*(T_f + \Delta T) = \mu_\text{l}^*(T_f + \Delta T) - R(T_f + \Delta T)\,x_s .
$$

Expand to first order in the small quantities $\Delta T$ and $x_s$, using $\partial\mu/\partial T = -s$, with $s$ the molar entropy. At $T_f$ itself $\mu_\text{s}^* = \mu_\text{l}^*$, so these terms cancel and

$$
-s_\text{s}\,\Delta T = -s_\text{l}\,\Delta T - RT_f\,x_s \quad\Longrightarrow\quad (s_\text{l} - s_\text{s})\,\Delta T = -RT_f\,x_s .
$$

The entropy of melting is $s_\text{l} - s_\text{s} = L_f/T_f$, with $L_f$ the molar [latent heat](../temperature-and-heat/latent-heat.md) in $\mathrm{J/mol}$. Therefore $\Delta T = -RT_f^2x_s/L_f$.

For boiling, replace the solid by the vapour. Now $(s_\text{g} - s_\text{l})\,\Delta T = +RT_b\,x_s$: the vapour has *more* entropy than the liquid, the solid has less, and this is why the two shifts have opposite signs.

Chemists count the solute by **molality** $m$, the moles of dissolved particles per kilogram of solvent. One kilogram of solvent of molar mass $M$ contains $1/M$ moles, so for a dilute solution $x_s \approx mM$. The results become

$$
\Delta T_f = -K_f\,m, \quad K_f = \frac{RT_f^2M}{L_f}, \qquad \Delta T_b = K_b\,m, \quad K_b = \frac{RT_b^2M}{L_v} ,
$$

with $L_v$ the molar latent heat of vaporization at the boiling point $T_b$. $K_f$ is the **cryoscopic** and $K_b$ the **ebullioscopic constant**. Both depend on the solvent and not on the solute; $K_b$ also depends on the pressure, through $T_b$.

**Dimensional check.** $RT^2M/L$ has units $\mathrm{J/(mol\,K)\cdot K^2\cdot(kg/mol)/(J/mol)} = \mathrm{K\,kg/mol}$. Multiplied by a molality it gives kelvins.

## Numbers for water

With $M = 0.01802\unit{kg/mol}$, $L_f = 6.01\unit{kJ/mol}$ at $273.15\unit{K}$ and $L_v = 40.66\unit{kJ/mol}$ at $373.15\unit{K}$,

$$
K_f = 1.86\unit{K\,kg/mol}, \qquad K_b = 0.513\unit{K\,kg/mol} .
$$

![Chemical potential of water relative to the pure liquid, near its freezing point (left) and boiling point (right), for pure water (solid) and for a solution with 1 mol of dissolved particles per kilogram (dashed). The solute lowers the liquid by 41 and 56 J/mol. The ice line is shallow and meets the solution 1.86 K lower; the steam line is steep and meets it only 0.51 K higher.](../../../figures/thermodynamics/open-and-chemical-systems/solvent-chemical-potential-shifts.svg)

Why is freezing affected more than three times as strongly as boiling? The figure gives the answer. The liquid is lowered by similar amounts in the two cases. But the slope of the other line is the entropy change of the transition: $22\unit{J/(mol\,K)}$ for melting, $109$ for boiling. The steeper the line, the smaller the shift needed to reach the crossing.

## Worked examples

**Sea water.** A kilogram of water in average sea water carries about $1.16\unit{mol}$ of ions. The formula gives $\Delta T_f = -1.86\times1.16 = -2.2\unit{K}$. Sea water actually begins to freeze near $-1.9^\circ\mathrm{C}$. The estimate is about $12\,\%$ too large, mainly because at this concentration ions attract each other noticeably and do not act as fully independent particles. The ice that forms is nearly free of salt, and the remaining water becomes saltier.

**Finding a molar mass.** Dissolve $5.0\unit{g}$ of an unknown sugar in $100\unit{g}$ of water and find that it freezes at $-0.52^\circ\mathrm{C}$. The molality is $0.52/1.86 = 0.280\unit{mol/kg}$. There are $50\unit{g}$ of sugar per kilogram of water, so the molar mass is $50/0.280 = 179\unit{g/mol}$. This fits glucose, $\mathrm{C_6H_{12}O_6}$, with $180\unit{g/mol}$. The method is called *cryoscopy*.

## Counting particles: electrolytes

One mole of NaCl gives two moles of particles, one of Na⁺ and one of Cl⁻. The **van 't Hoff factor** $i$ is the number of particles per formula unit, and $m$ becomes $i$ times the molality of the salt. For sugar $i = 1$, for NaCl ideally $2$, for CaCl₂ ideally $3$. Measured values are somewhat lower for salts at moderate concentrations and approach these whole numbers on dilution. For a weak acid such as acetic acid, which splits only in part into two ions, $i$ lies between $1$ and $2$ and measures the degree of dissociation. Such measurements were important evidence that salts exist as ions in solution.

## Limits and common mistakes

- **"Any solute raises the boiling point."** This is certain only if it is not volatile. Ethanol evaporates readily, and adding it to water *lowers* the boiling point.
- **Using the formulas at high concentration.** They are the first term of an expansion in $x_s$. Keeping the logarithm and the exact mole fraction, a solution of $1\unit{mol/kg}$ freezes at $-1.83$ rather than $-1.86^\circ\mathrm{C}$ even if ideal, and real solutions deviate from this in either direction.
- **"Depends only on the number of particles."** For a *given solvent*, in the dilute limit. The constants differ between solvents: $K_f$ of benzene is $5.1\unit{K\,kg/mol}$.
- **Confusing molality with molarity.** The first is per kilogram of solvent, the second per litre of solution.
- **Expecting a sharp freezing point.** As pure ice separates, the solution left behind grows more concentrated and its freezing point goes on falling. $\Delta T_f$ refers to the first crystals.
- **"Salt melts ice by heating it."** It lowers the freezing point. Melting then absorbs latent heat, and the mixture gets *colder*, which is how salted ice freezes ice cream.

## Connections

This page rests on Raoult's law for the solvent, from the page on [solutions](solutions.md), and on equality of chemical potentials, from [conditions for phase equilibrium](../thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md). The shift of the boiling point can equally be obtained from the lower vapour pressure with the [Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md). The next page, on osmotic pressure, uses the same lowering of $\mu$ but restores the balance with pressure instead of temperature.
