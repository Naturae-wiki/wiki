---
id: thermodynamics/temperature-and-heat/equations-of-state
title: "Equations of state"
summary: "Relations among p, V and T for a substance, and the p-V-T surface."
prerequisites: [thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [thermodynamics, equation-of-state]
references:
  - title: "Van der Waals constants (data page)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Van_der_Waals_constants_(data_page)"
    license: "CC-BY-SA-4.0"
    note: "Van der Waals constants a and b for carbon dioxide and nitrogen."
  - title: "Thermal expansion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermal_expansion"
    license: "CC-BY-SA-4.0"
    note: "Volumetric expansion coefficient of water at 20 °C."
  - title: "Properties of water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Properties_of_water"
    license: "CC-BY-SA-4.0"
    note: "Isothermal compressibility of liquid water: 5.1e-10 per Pa at 0 °C, minimum 4.4e-10 near 45 °C."
aliases: [equazioni di stato, equazione di stato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An **equation of state** is a relation $f(p, V, T) = 0$ among the state variables of a substance in equilibrium. It answers the most basic question one can ask about a material: if I fix its temperature and its volume, what pressure does it exert? The answer is a property of the particular substance, a gas, a liquid, a crystal, and thermodynamics on its own cannot derive it. It has to come from measurement or from a microscopic model. What thermodynamics does provide is a set of rules that any equation of state must obey, and a way to extract from it measurable coefficients such as the expansivity and the compressibility.

## Statement: two variables fix the state

For a fixed amount of a simple substance (one component, one phase, no electric or magnetic work) experiment shows that only **two** of $p$, $V$, $T$ can be chosen freely; the third then takes a definite value. The equation of state is that constraint, written in whichever form is convenient:

$$
f(p, V, T) = 0 \quad\Longleftrightarrow\quad p = p(V, T) \quad\Longleftrightarrow\quad V = V(p, T)
$$

It holds only for *equilibrium* states. During a rapid compression the pressure is not uniform and there is no single $p$ to insert. Systems with more kinds of work need more variables: a paramagnet has its own equation of state linking magnetization $M$, field $B$ and $T$, such as Curie's law $M = CB/T$. For mixtures and several phases the count of free variables is given by the [Gibbs phase rule](../thermodynamic-phase-transitions/gibbs-phase-rule.md).

## The p–V–T surface

Because one relation links three variables, the equilibrium states form a surface in the space $(p, V, T)$. A process that passes through equilibrium states is a curve on that surface. Projections of the surface give the familiar diagrams: isotherms on the $p$–$V$ plane, the [phase diagram](../thermodynamic-phase-transitions/phase-diagrams.md) on the $p$–$T$ plane. For a real substance the surface has regions for solid, liquid and gas, joined by ruled regions where two phases coexist; those project onto the lines of the phase diagram.

![The p–V–T surface of an ideal gas: each point of the surface is an equilibrium state, and curves of constant temperature on it are hyperbolas in the p–V plane.](../../../figures/thermodynamics/temperature-and-heat/pvt-surface.svg)

The figure shows the simplest case: the ideal gas, whose surface has no phase regions at all, because ideal molecules never attract one another and so never condense.

## A catalogue of equations of state

- **Ideal gas:** $pV = nRT$ ([ideal gas law](ideal-gas-law.md)). Exact in the limit of low density.
- **Van der Waals gas:** $\left(p + a\frac{n^2}{V^2}\right)(V - nb) = nRT$. The constant $b$ is the volume excluded per mole by the finite size of the molecules, and $a$ measures their mutual attraction, which reduces the pressure on the walls ([van der Waals equation](../thermodynamic-phase-transitions/van-der-waals-equation.md)).
- **Virial expansion:** $\frac{pV}{nRT} = 1 + \frac{B(T)\,n}{V} + \frac{C(T)\,n^2}{V^2} + \dots$, a systematic series in the density whose coefficients can be measured or computed from molecular interactions ([virial equation of state](../thermodynamic-phase-transitions/virial-equation-of-state.md)).
- **Solids and liquids**, near a reference state: $V = V_0\left[1 + \beta(T - T_0) - \kappa_T(p - p_0)\right]$, the linearization of $V(p, T)$.
- **Paramagnet:** Curie's law, as above.

The van der Waals and virial forms are related. Expanding $\frac{1}{V - nb} = \frac1V\left(1 + \frac{nb}{V} + \frac{n^2b^2}{V^2} + \dots\right)$ in the van der Waals pressure $p = \frac{nRT}{V - nb} - \frac{an^2}{V^2}$ gives

$$
\frac{pV}{nRT} = 1 + \left(b - \frac{a}{RT}\right)\frac nV + b^2\frac{n^2}{V^2} + \dots
$$

so the model predicts a second virial coefficient $B(T) = b - a/(RT)$: negative at low temperature, where attraction wins, and positive at high temperature, where molecular size wins. It vanishes at the **Boyle temperature** $T_\text{B} = a/(Rb)$, where the gas behaves ideally to first order in density.

## Worked example: how ideal is carbon dioxide?

Put $1.00\unit{mol}$ of CO₂ in a $1.00\unit{L}$ vessel at $300\unit{K}$. The ideal gas law gives

$$
p_\text{ideal} = \frac{nRT}{V} = \frac{1.00\times8.314\times300}{1.00\times10^{-3}}\unit{Pa} = 24.9\unit{bar}
$$

With the van der Waals constants $a = 0.364\unit{Pa\,m^6/mol^2}$ and $b = 4.27\times10^{-5}\unit{m^3/mol}$, the excluded volume *raises* the first term to $nRT/(V - nb) = 26.1\unit{bar}$, and the attraction subtracts $an^2/V^2 = 3.64\unit{bar}$, leaving

$$
p_\text{vdW} = 22.4\unit{bar}
$$

about $10\%$ below the ideal value: the compressibility factor $Z = pV/(nRT)$ is $0.90$. The two-term virial form with $B = b - a/(RT) = -1.03\times10^{-4}\unit{m^3/mol}$ gives $22.4\unit{bar}$ as well, showing that at this density the first correction does nearly all the work.

**Check (low-density limit).** Spread the same mole over $24.0\unit{L}$: the ideal value is $1.039\unit{bar}$ and van der Waals gives $1.035\unit{bar}$, a difference of $0.4\%$. As $V\to\infty$ both corrections, $nb/V$ and $an/(RTV)$, go to zero and every equation of state must reduce to the ideal gas law. **Check (dimensions).** $an^2/V^2$ has units $\mathrm{Pa\,m^6\,mol^{-2}\cdot mol^2\cdot m^{-6}} = \mathrm{Pa}$, and $nb$ is a volume, as each must be to be added to $p$ and subtracted from $V$.

## Response coefficients and the cyclic rule

Partial derivatives of the equation of state are measurable material properties:

$$
\beta = \frac1V\left(\frac{\partial V}{\partial T}\right)_p, \qquad \kappa_T = -\frac1V\left(\frac{\partial V}{\partial p}\right)_T
$$

the volume [expansion coefficient](thermal-expansion.md) (in $\mathrm{K^{-1}}$) and the isothermal compressibility (in $\mathrm{Pa^{-1}}$; the minus sign makes it positive, since volume falls when pressure rises). For an ideal gas $\beta = 1/T$ and $\kappa_T = 1/p$.

A third coefficient, the pressure rise per kelvin at constant volume, is not independent. Write the total differential of $V(p, T)$:

$$
\dd V = \left(\frac{\partial V}{\partial T}\right)_p\dd T + \left(\frac{\partial V}{\partial p}\right)_T\dd p = V\beta\,\dd T - V\kappa_T\,\dd p
$$

Along a path at constant volume $\dd V = 0$, so

$$
\left(\frac{\partial p}{\partial T}\right)_V = \frac{\beta}{\kappa_T}
$$

which is the same as the cyclic rule $\left(\frac{\partial p}{\partial T}\right)_V\left(\frac{\partial T}{\partial V}\right)_p\left(\frac{\partial V}{\partial p}\right)_T = -1$. For an ideal gas it gives $p/T$, exactly what $p = nRT/V$ yields directly. Because $\dd V/V = \beta\,\dd T - \kappa_T\,\dd p$ is the exact differential of $\ln V$, the two coefficients are also tied by equal mixed derivatives: $(\partial\beta/\partial p)_T = -(\partial\kappa_T/\partial T)_p$. A proposed equation of state that violates this is not a function of state.

**Example.** Water at room temperature has $\beta \approx 2.07\times10^{-4}\unit{K^{-1}}$ and $\kappa_T \approx 4.6\times10^{-10}\unit{Pa^{-1}}$. Heating water in a rigid, completely full container by $1\unit{K}$ raises its pressure by $\beta/\kappa_T \approx 4.5\times10^5\unit{Pa}$, nearly $5\unit{bar}$. A few kelvin can be enough to burst a sealed, completely full vessel; hot-water systems therefore need expansion tanks and relief valves.

## Common mistakes and limits

- **Applying an equation of state out of equilibrium.** It describes equilibrium states only.
- **Treating the ideal gas law as universal.** It fails at high density and near condensation; the van der Waals form is qualitatively right there but quantitatively rough (it predicts a critical compressibility factor of $0.375$, against about $0.23$ – $0.31$ for real gases).
- **Expecting an equation of state to give energies.** It does not. Heat capacities and internal energy need a second, independent piece of information.

That last point is where the rest of thermodynamics comes in. The [energy equation](../thermodynamic-potentials/energy-equation.md) shows how the volume dependence of the internal energy follows from the equation of state, the [response functions](../thermodynamic-potentials/response-functions.md) page relates $\beta$ and $\kappa_T$ to heat capacities, and statistical mechanics derives both relations from the microscopic interactions. Real-gas behaviour is developed further in [real gases](../thermodynamic-phase-transitions/real-gases.md) and the [law of corresponding states](../thermodynamic-phase-transitions/law-of-corresponding-states.md).
