---
id: physical-chemistry/electrochemistry/fuel-cells
title: "Fuel cells"
summary: "Cells fed continuously with fuel and oxidant, the hydrogen-oxygen cell, its ideal efficiency and the losses at real currents."
prerequisites: [physical-chemistry/electrochemistry/electrode-kinetics]
tags: [physical-chemistry, electrochemistry, fuel-cells, hydrogen, efficiency]
aliases: [celle a combustibile, pile a combustibile]
references:
  - title: "Chemistry 2e, Batteries and Fuel Cells"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68825/index.cnxml"
    license: "CC-BY-4.0"
    note: "Principle of the fuel cell, electrode reactions of the hydrogen-oxygen cell in acid, platinum-based catalysts."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies, Gibbs energies and entropies of hydrogen, oxygen, liquid water and water vapour."
  - title: "Proton-exchange membrane fuel cell"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Proton-exchange_membrane_fuel_cell"
    license: "CC-BY-SA-4.0"
    note: "Working temperature 50 to 100 °C, ideal efficiency 83% at 298 K and 50 to 60% in practice, three kinds of loss, poisoning by carbon monoxide, water balance."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Burn hydrogen in oxygen and the energy comes out as heat. An engine can turn part of the heat into work, but it must waste the rest. A fuel cell makes the same reaction go by another road: hydrogen gives up its electrons at one electrode, oxygen takes them at another, and on the way they do electrical work. No flame, no hot gas pushing a piston.

It is a galvanic cell with one difference from a battery. A battery carries its reactants inside and is flat when they are used up. A fuel cell is a converter: fuel and oxidant flow in, the product flows out, and it works as long as it is fed. The picture to keep in mind is an engine with a tank, not a tank.

## The hydrogen-oxygen cell

In the type used in vehicles the electrolyte is a thin polymer membrane that lets hydrogen ions through but not electrons (*proton-exchange membrane*). On each side there is a porous electrode carrying small particles of platinum catalyst. The reactions are

$$
\mathrm{H_2 \rightarrow 2\,H^+ + 2\,e^-} \qquad\text{(anode)}
$$

$$
\mathrm{O_2 + 4\,H^+ + 4\,e^- \rightarrow 2\,H_2O} \qquad\text{(cathode)}
$$

and their sum, with the first taken twice, is $\mathrm{2\,H_2+O_2\rightarrow 2\,H_2O}$. The hydrogen ions cross the membrane while the electrons go round through the load.

The electrodes must be porous for a geometrical reason. The reaction needs three things in one place: gas, a path for ions, and a conductor for electrons. Only where all three meet does the catalyst work, and a fine porous structure multiplies such places.

Other cells carry charge with other ions. In alkaline cells it is $\mathrm{OH^-}$. In solid-oxide cells, at several hundred degrees, it is the oxide ion moving through a ceramic: $\mathrm{O_2+4\,e^-\rightarrow 2\,O^{2-}}$ at the cathode and $\mathrm{H_2+O^{2-}\rightarrow H_2O+2\,e^-}$ at the anode. The overall reaction does not change, but the side on which water appears does.

## The equilibrium voltage

For one mole of hydrogen, $\mathrm{H_2+\tfrac12 O_2\rightarrow H_2O(l)}$, tables give at $298.15\unit{K}$ $\Delta_r H^\circ=-285.8\unit{kJ/mol}$ and $\Delta_r G^\circ=-237.1\unit{kJ/mol}$, and two electrons are exchanged. From $\Delta_r G=-nFE_\text{cell}$, as in the [Nernst equation](nernst-equation.md),

$$
E^\circ_\text{cell} = \frac{237\,100\unit{J/mol}}{2\times96485\unit{C/mol}} = 1.229\unit{V}
$$

The reaction turns gases into a liquid, so its entropy falls: $\Delta_r S^\circ = 70.0-130.7-\tfrac12(205.2) = -163.3\unit{J/(mol\,K)}$. The voltage therefore decreases on heating, by $\Delta_r S^\circ/(2F)=-0.85\unit{mV/K}$. At $80\unit{°C}$ it is about $1.18\unit{V}$. Using air at $1\unit{bar}$ instead of pure oxygen lowers it by $(RT/4F)\ln(1/0.21)$, only $12\unit{mV}$, to $1.17\unit{V}$.

## Ideal efficiency

The energy available from the fuel, by convention, is the heat of combustion $-\Delta_r H$. The largest electrical work is $-\Delta_r G$. The ideal efficiency is

$$
\varepsilon_\text{ideal} = \frac{\Delta_r G}{\Delta_r H} = 1-\frac{T\Delta_r S}{\Delta_r H}
$$

At $25\unit{°C}$ this is $237.1/285.8=83\%$. The missing $48.7\unit{kJ/mol}$ equals $T\Delta_r S^\circ$, heat that the cell gives to the surroundings even when it works reversibly, because the entropy lost by the substances must go somewhere.

The limit is not Carnot's, since the cell does not take heat from a hot source and works at one temperature. That does not mean that it breaks the second law. A heat engine becomes better in principle as its source gets hotter, whereas the ideal efficiency of a hydrogen cell gets *worse*: at $800\unit{°C}$, with water as vapour, the voltage is only about $1.0\unit{V}$. High-temperature cells have other merits: fast reactions, cheap catalysts, and waste heat hot enough to be used.

**A warning about definitions.** If the product is counted as vapour, $\Delta_r H^\circ=-241.8\unit{kJ/mol}$ and the same cell seems more efficient. The first choice is called the *higher heating value* and the second the *lower heating value*. Efficiencies can be compared only on the same basis. This page uses the higher one.

## Losses at real currents

Every hydrogen molecule that reacts as intended supplies two electrons, whatever the voltage. If the cell delivers the voltage $V$ under load, the work per mole is $2FV$, and the efficiency is

$$
\varepsilon = \frac{2FV}{-\Delta_r H^\circ} = \frac{V}{1.481\unit{V}}
$$

for hydrogen that is entirely used. Losing voltage is losing efficiency. As a function of the current density $j$ (current per unit area of electrode, taken here as a positive magnitude and given in $\mathrm{A/cm^2}$, with $1\unit{A/cm^2}=10^4\unit{A/m^2}$), a simple model writes

$$
V(j) = E_\text{cell} - b\log_{10}\frac{j+j_x}{j_0} - r\,j + b_\text{tr}\ln\left(1-\frac{j}{j_\text{lim}}\right)
$$

- **Activation.** $E_\text{cell}$ is the equilibrium voltage. The first loss is the magnitude $|\eta|$ of the overpotential described by the Tafel equation of [electrode kinetics](electrode-kinetics.md). It belongs almost entirely to the reduction of oxygen, which must break a strong bond and transfer four electrons, and whose exchange current density $j_0$ is very small even on platinum. The Tafel slope $b$ is a voltage per tenfold increase of current.
- **Crossover.** Some hydrogen leaks through the membrane and reacts directly at the cathode, as if the cell were already delivering a small current density $j_x$. Hence even with no load the voltage is well below $E_\text{cell}$.
- **Ohmic loss.** Ions move through the membrane, whose resistance times area is $r$. This gives the nearly straight middle part.
- **Transport loss.** Oxygen must diffuse through pores partly filled with water. At the limiting current density $j_\text{lim}$ it is consumed as fast as it arrives, and the voltage collapses. The empirical voltage $b_\text{tr}$ sets the size of this loss.

![Left: hydrogen-air cell with a proton-conducting membrane. Hydrogen ions cross the membrane and electrons go through the load. Right: calculated voltage against current density for assumed, typical parameters at 80 °C. Activation is by far the largest loss; the ohmic loss grows in proportion to the current; the transport loss appears near the limiting current. At 1 ampere per square centimetre the voltage is 0.63 V.](../../../figures/physical-chemistry/electrochemistry/fuel-cell-polarisation-curve.svg)

With $E_\text{cell}=1.17\unit{V}$, $b=0.070\unit{V}$, $j_0=10^{-6}\unit{A/cm^2}$, $j_x=2\times10^{-3}\unit{A/cm^2}$, $r=0.10\unit{\Omega\,cm^2}$, $b_\text{tr}=0.030\unit{V}$ and $j_\text{lim}=2.0\unit{A/cm^2}$ (assumed values of a reasonable size), the open-circuit voltage is $0.94\unit{V}$. At $j=1.0\unit{A/cm^2}$ the losses are $0.42$, $0.10$ and $0.02\unit{V}$, and $V=0.63\unit{V}$.

The power per unit area, $jV$, first grows with the current, passes a maximum close to $j_\text{lim}$ and then drops. The efficiency is highest at a low current, though not at zero, where the leak would dominate. The designer has to choose between a small cell working hard and a large, more expensive one that uses less hydrogen.

## Worked example: a one-kilowatt stack

Forty cells in series work at $0.63\unit{V}$ each, so the stack gives $25.2\unit{V}$. For $1000\unit{W}$ it must deliver $39.7\unit{A}$; at $1.0\unit{A/cm^2}$ each cell needs $39.7\unit{cm^2}$. The same current passes through all forty cells, so the hydrogen consumed is

$$
\frac{40\times39.7\unit{A}}{2F} = 8.23\times10^{-3}\unit{mol/s} = 59.7\unit{g/h}
$$

and the water produced is $0.53\unit{kg/h}$. The efficiency is $0.63/1.481 = 43\%$, or $50\%$ on the lower heating value. The remaining $57\%$ is heat:

$$
P_\text{heat} = 1000\unit{W}\left(\frac{1.481}{0.63}-1\right) = 1350\unit{W}
$$

if all the water leaves as liquid. More heat than electricity has to be removed, at a temperature not far above that of the surroundings.

**Check.** As $V\to1.229\unit{V}$ at $25\unit{°C}$ the formula gives $1.229/1.481=83\%$, the ideal value. If the voltage went to zero, all the energy would become heat, as in a flame.

## Common mistakes and limits

- **Claiming that a fuel cell can reach 100% because it is not a heat engine.** For hydrogen the bound is $\Delta_r G/\Delta_r H<1$, and practical membrane cells reach roughly $50$ to $60\%$, a range for which sources often do not state the heating value used.
- **Calling hydrogen an energy source.** It has to be made, from water or from other fuels, with a further loss. A cell fed with hydrogen emits only water, spent air and heat, but the whole chain must be counted.
- **Ignoring purity.** On platinum below about $100\unit{°C}$, a few parts per million of carbon monoxide bind to the surface and block it.
- **Forgetting water.** The membrane conducts only when moist, yet too much liquid floods the pores.
- **Reading the model as a law.** The formula for $V(j)$ is a useful fit; its parameters lump together many processes.

## Connections

This page combines the equilibrium voltage of the [Nernst equation](nernst-equation.md) with the overpotentials of [electrode kinetics](electrode-kinetics.md). Run backwards, the cell is an *electrolysis* cell for water, in which the same losses add to the voltage instead of reducing it. *Batteries* store what fuel cells convert, and *heterogeneous catalysis* deals with the platinum surface on which the reactions happen.
