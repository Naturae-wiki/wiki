---
id: analytical-chemistry/electroanalytical-and-thermal-methods/thermal-analysis
title: "Thermal analysis"
summary: "Following mass or heat flow while a sample is heated, with thermogravimetry and differential scanning calorimetry, to study decomposition and transitions."
prerequisites: [general-chemistry/thermochemistry/reaction-enthalpy, general-chemistry/chemical-reactions/stoichiometry]
tags: [analytical-chemistry, thermogravimetry, differential-scanning-calorimetry, decomposition, phase-transitions]
aliases: ["Analisi termica", "Termogravimetria", "Calorimetria differenziale a scansione"]
references:
  - title: "Differential scanning calorimetry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Differential_scanning_calorimetry"
    license: "CC-BY-SA-4.0"
    note: "Heat-flux and power-compensation instruments, peak area and calibration constant, two sign conventions, transitions, effects of mass and rate, melting point of indium."
  - title: "Thermogravimetric analysis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermogravimetric_analysis"
    license: "CC-BY-SA-4.0"
    note: "Principle and instrument, derivative curve, atmospheres, kinetics by the Kissinger method."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation and entropies of calcium hydroxide, calcium oxide and water vapour, used for the decomposition."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Heat a substance slowly and record what happens. It may lose water, decompose, melt, crystallise or burn, each at its own temperature. **Thermal analysis** is the family of methods in which one property of a sample is followed while the temperature changes in a programmed way, usually at a constant rate.

Two properties are used most. In **thermogravimetry** (TG, or TGA for the analysis) the sample hangs on a balance inside a furnace, and the *mass* is recorded. It sees anything that brings a gas in or out. In **differential scanning calorimetry** (DSC) the *heat flow* into the sample is recorded. It sees also the events in which nothing is lost, such as melting. A few milligrams are enough for both, and together they tell what happens, at which temperature, and how much heat it takes.

## Thermogravimetry: reading the steps

The curve of mass against temperature is made of plateaus and steps. A plateau is a compound that does not change in that range under those conditions; a step is a reaction that releases (or takes up) a gas. If a solid of molar mass $M$ loses $\nu$ molecules of a gas of molar mass $M_\text{g}$ per formula unit, [stoichiometry](../../general-chemistry/chemical-reactions/stoichiometry.md) gives the height of the step as a fraction of the initial mass:

$$
\frac{\Delta m}{m_0} = \frac{\nu M_\text{g}}{M}
$$

The classic example is calcium oxalate monohydrate, $M = 146.11\unit{g/mol}$, which decomposes in three well-separated steps:

$$
\mathrm{CaC_2O_4\cdot H_2O(s) \rightarrow CaC_2O_4(s) + H_2O(g)}
$$

$$
\mathrm{CaC_2O_4(s) \rightarrow CaCO_3(s) + CO(g)}
$$

$$
\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}
$$

| Gas lost | $M_\text{g}$ / (g/mol) | Step | Mass left |
|---|---|---|---|
| $\mathrm{H_2O}$ | 18.015 | 12.33% | 87.67% |
| $\mathrm{CO}$ | 28.010 | 19.17% | 68.50% |
| $\mathrm{CO_2}$ | 44.009 | 30.12% | 38.38% |

The steps are in the ratio of the molar masses of the gases, since one molecule of each is lost per formula unit. That is how a step is assigned: a measured loss is compared with those of plausible gases. The balance alone cannot distinguish $\mathrm{CO}$ from $\mathrm{N_2}$, both $28\unit{g/mol}$, so the escaping gas is often led into a mass or infrared spectrometer.

![Left: calculated thermogravimetric curve of calcium oxalate monohydrate (solid) with plateaus at 87.7, 68.5 and 38.4% of the initial mass, and the rate of mass loss (dashed), which peaks where the curve is steepest. The step heights are exact; the temperatures come from illustrative kinetic parameters for heating at 10 K per minute. Right: schematic calorimetric curve of a partly crystalline polymer, with a step at the glass transition, a downward peak where it crystallises and an upward one where it melts.](../../../figures/analytical-chemistry/electroanalytical-and-thermal-methods/thermogravimetric-and-calorimetric-curves.svg)

The derivative of the curve, the rate of mass loss (DTG), turns each step into a peak and separates steps that overlap.

## Example: an old hydrated lime

Hydrated lime, $\mathrm{Ca(OH)_2}$, slowly takes up carbon dioxide from the air and becomes $\mathrm{CaCO_3}$. How much is left? A sample of $20.00\unit{mg}$ loses $4.28\unit{mg}$ in a step around $450\unit{^\circ C}$ and $0.53\unit{mg}$ in one around $750\unit{^\circ C}$ (illustrative data). The first is water from the hydroxide, the second carbon dioxide from the carbonate.

- Per gram of $\mathrm{Ca(OH)_2}$ the loss is $18.015/74.09 = 0.2431\unit{g}$. The sample contains $4.28/0.2431 = 17.6\unit{mg}$ of hydroxide, or $88\%$.
- Per gram of $\mathrm{CaCO_3}$ the loss is $44.01/100.09 = 0.4397\unit{g}$. This gives $0.53/0.4397 = 1.2\unit{mg}$, or $6\%$.
- The remaining $6\%$ does not lose mass: inert impurities, or oxide.

Two components of a mixture are determined in one run, without dissolving anything and without a standard of the substance, exactly as in *gravimetric analysis*.

## Why the temperature of a step is not a constant

A melting point is a property of a pure substance. A decomposition temperature read from a TG curve is not: it depends on the experiment in two ways.

**The gas around the sample.** For $\mathrm{Ca(OH)_2(s) \rightleftharpoons CaO(s) + H_2O(g)}$ tabulated data at $25\unit{^\circ C}$ give a [reaction enthalpy](../../general-chemistry/thermochemistry/reaction-enthalpy.md) $\Delta_r H^\circ = -634.9-241.8+985.2 = 108.5\unit{kJ/mol}$ and $\Delta_r S^\circ = 38.1+188.8-83.4 = 143.5\unit{J/(mol\,K)}$. If both are taken as independent of temperature, solid and gas are in equilibrium at the vapour pressure $p$ when the [Gibbs energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md) of reaction vanishes, $\Delta_r H^\circ - T\Delta_r S^\circ + RT\ln(p/p^\circ) = 0$, so

$$
T = \frac{\Delta_r H^\circ}{\Delta_r S^\circ - R\ln(p/p^\circ)}
$$

In steam at $1\unit{bar}$ this is $756\unit{K}$, or $483\unit{^\circ C}$. If the water vapour is held at $0.01\unit{bar}$, it is $597\unit{K}$, or $324\unit{^\circ C}$. A stream of dry gas over the sample therefore lowers the temperature of the step; a closed crucible raises it. For the carbonate the same holds with carbon dioxide.

**The heating rate.** Decomposition takes time. When the temperature rises faster, the sample reaches a higher temperature before it has reacted. In the model used for the figure, the first peak lies at $145$, $170$ and $199\unit{^\circ C}$ for rates of $2$, $10$ and $50\unit{K/min}$. This shift is a nuisance for comparison and a gift for *kinetics*: from peak temperatures at several rates one obtains the activation energy (Kissinger's method).

A thermogram without its heating rate, atmosphere, sample mass and crucible is therefore incomplete.

## Differential scanning calorimetry

In DSC the sample, in a small metal pan, and an empty reference pan are heated by the same programme. Two designs exist. In a *heat-flux* instrument both stand in one furnace, and the small temperature difference between them is converted into a heat flow. In a *power-compensation* instrument each has its own heater, and the difference in electrical power needed to keep them at equal temperature is measured.

Let $m$ be the mass of the sample, $c_p$ its specific heat capacity, $\beta = \dd T/\dd t$ the heating rate, and $\Delta h$ the enthalpy of a transition per unit mass, whose fraction completed is $\alpha(t)$. At constant pressure the heat supplied equals the enthalpy gained, so the heat flow $\Phi$, in watts, is

$$
\Phi = \underbrace{m\,c_p\,\beta}_{\text{baseline}} + \underbrace{m\,\Delta h\,\frac{\dd\alpha}{\dd t}}_{\text{peak}}
$$

**The baseline** measures the heat capacity. For $10\unit{mg}$ of a substance with $c_p = 1.0\unit{J/(g\,K)}$ at $10\unit{K/min}$ it is $0.010\times1.0\times10/60 = 1.7\unit{mW}$. An abrupt rise without a peak is a **glass transition**, in which a rigid amorphous solid becomes a mobile one and its heat capacity increases.

**The peak** measures the enthalpy. Integrate over time and subtract the baseline: since $\alpha$ runs from 0 to 1,

$$
A = \int(\Phi - \Phi_\text{baseline})\,\dd t = m\,\Delta h
$$

The heating rate has disappeared. A faster scan gives a taller, narrower peak in time with the same area. If the curve is plotted against temperature, the area must be divided by $\beta$, because $\dd t = \dd T/\beta$. Units: $\mathrm{W\times s = J}$.

A real instrument needs a correction factor, $m\,\Delta h = K A$, obtained with a substance of known enthalpy. Indium is the usual choice; it melts at $156.6\unit{^\circ C}$ and takes up about $28.5\unit{J/g}$. If $6.20\unit{mg}$ of indium gives an area of $171.5\unit{mJ}$ instead of the expected $6.20\times28.5 = 176.7\unit{mJ}$, then $K = 1.03$. The melting point calibrates the temperature scale at the same time.

**Example: crystallinity.** A polymer sample shows, on heating, a crystallisation peak of $-30\unit{J/g}$ and then a melting peak of $+51\unit{J/g}$. Suppose that the fully crystalline material needs $140\unit{J/g}$ to melt. All crystals melt in the end, but some of them formed during the scan. The original crystalline fraction was

$$
w_\text{c} = \frac{51-30}{140} = 0.15
$$

Ignoring the first peak would have given $0.36$.

## Combining the two methods

| Event | TG | DSC |
|---|---|---|
| melting | no change | endothermic peak |
| crystallisation of an amorphous solid | no change | exothermic peak |
| glass transition | no change | step of the baseline |
| loss of water of crystallisation | step down | endothermic peak, usually |
| burning in air | step down | exothermic peak |
| oxidation of a metal | step *up* | exothermic peak |

An endothermic peak without a loss of mass suggests melting or a solid-solid transition; with a loss, a decomposition or an evaporation. As a check of consistency, the lime decomposition should absorb $108.5\unit{kJ/mol}$ divided by $74.09\unit{g/mol}$, or $1.46\unit{kJ/g}$ of hydroxide, somewhat less at $450\unit{^\circ C}$ than at $25\unit{^\circ C}$ if heat capacities are considered. If TG gives the mass of hydroxide and DSC the heat, the two must agree.

## Common mistakes and limits

- **Reading the sign wrongly.** Some instruments draw endothermic peaks upward, others downward. Every graph must state its convention.
- **Quoting decomposition temperatures as constants.** They need the heating rate and the atmosphere.
- **Using too much sample.** Large samples have temperature gradients and trap their own gases. Peaks broaden and shift; a few milligrams of fine powder in good contact with the pan are better.
- **Forgetting buoyancy.** The density of the surrounding gas falls on heating, and the sample appears to gain weight. A run with the empty crucible corrects this.
- **Identifying a substance by TG alone.** Different reactions can have the same loss.
- **Heating too fast.** Neighbouring transitions merge. Slow scans separate them better but give weaker DSC signals.

## Connections

Mass losses follow from [stoichiometry](../../general-chemistry/chemical-reactions/stoichiometry.md), peak areas from the [reaction enthalpy](../../general-chemistry/thermochemistry/reaction-enthalpy.md). DSC extends classical [calorimetry](../../thermodynamics/temperature-and-heat/calorimetry.md) to milligram samples and to a moving temperature, and its melting peaks measure the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md). *Gravimetric analysis* uses thermogravimetry to choose a safe drying temperature, *solid-liquid phase diagrams* are mapped with DSC, and the *glass transition* of polymers is studied with it.
