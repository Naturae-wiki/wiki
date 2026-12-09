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
Dissolving a non-volatile solute in a solvent lowers the vapour pressure, raises the boiling point, lowers the freezing point and creates an osmotic pressure. These **colligative properties** depend only on the **number** of dissolved particles, not on their nature.

## Origin

The solute lowers the solvent's chemical potential in the liquid, $\mu = \mu^* + RT\ln x_\text{solvent}$, while the vapour and the solid (pure solvent) are unaffected. For a dilute solution with solute mole fraction $x_s \ll 1$, $\ln x_\text{solvent} \approx -x_s$, so the liquid's chemical potential is lowered by $RTx_s$. The liquid becomes more stable relative to both vapour and solid.

![Chemical potential of solvent in solid, liquid and gas versus temperature: lowering the liquid line widens the range where the liquid is stable, raising the boiling point and lowering the freezing point.](../../../figures/thermodynamics/open-and-chemical-systems/colligative.svg)

## Vapour-pressure lowering

From Raoult's law, $\Delta p = -x_sp^*$: the relative lowering equals the mole fraction of solute.

## Boiling-point elevation

$$
\Delta T_b = K_b\,m
$$

where $m$ is the molality (moles of solute per kilogram of solvent) and $K_b = RT_b^2M/L_v$ the **ebullioscopic constant**, with $M$ the molar mass of the solvent and $L_v$ its molar latent heat. For water $K_b = 0.512\unit{K\,kg/mol}$.

## Freezing-point depression

$$
\Delta T_f = -K_f\,m, \qquad K_f = \frac{RT_f^2M}{L_f}
$$

For water $K_f = 1.86\unit{K\,kg/mol}$.

**Derivation sketch.** At the new freezing point the solid's chemical potential equals the lowered liquid one: $\mu_\text{s}^*(T) = \mu_\text{l}^*(T) - RTx_s$. Expanding both around $T_f$ with $\partial\mu/\partial T = -s$ gives $(s_\text{l} - s_\text{s})\,\Delta T = -RT_fx_s$, and $s_\text{l} - s_\text{s} = L_f/T_f$.

**Example.** Sea water has about $1.1\unit{mol}$ of dissolved ions per kilogram of water. Its freezing point is about $-1.86\cdot1.1 \approx -2.0^\circ\mathrm{C}$, close to the observed $-1.9^\circ\mathrm{C}$. Road salt works the same way: NaCl gives two ions per formula unit, doubling the effect.

## Uses

Measuring $\Delta T_f$ or $\Delta T_b$ for a known mass of solute gives its molar mass (cryoscopy), historically important for determining molecular formulas and for showing that electrolytes dissociate into ions (van 't Hoff factor). The most sensitive colligative property, used for large molecules such as proteins and polymers, is the [osmotic pressure](osmotic-pressure.md).
