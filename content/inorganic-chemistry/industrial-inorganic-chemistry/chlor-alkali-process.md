---
id: inorganic-chemistry/industrial-inorganic-chemistry/chlor-alkali-process
title: "Chlor-alkali process"
summary: "The electrolysis of brine into chlorine, hydrogen and sodium hydroxide, why chlorine forms instead of oxygen, and the membrane cell."
prerequisites: [physical-chemistry/electrochemistry/electrolysis, inorganic-chemistry/main-group-elements/halogens]
tags: [industrial-chemistry, electrolysis, chlorine, sodium-hydroxide, overpotential]
aliases: [processo cloro-soda, elettrolisi della salamoia, impianto cloro-soda]
references:
  - title: "A clean and membrane-free chlor-alkali process with decoupled Cl2 and H2/NaOH production"
    author: "Mengyan Hou, Long Chen, Zhaowei Guo, Xiaoli Dong, Yonggang Wang, Yongyao Xia"
    url: "https://doi.org/10.1038/s41467-018-02877-x"
    license: "CC-BY-4.0"
    note: "Diaphragm, mercury and membrane cells, usual current densities, oxygen as side product, damage by calcium and magnesium, oxygen cathodes."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard potentials of chlorine, of oxygen in acid and base, and of water reduction to hydrogen."
  - title: "Chemistry 2e, Electrolysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68827/index.cnxml"
    license: "CC-BY-4.0"
    note: "Electrolysis of aqueous sodium chloride and its industrial use for chlorine and sodium hydroxide."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Salt, water and electricity go in; chlorine, sodium hydroxide and hydrogen come out. The chlorine ends up in PVC, solvents and disinfectants, the hydroxide in paper, soap, alumina and a thousand other products. The **chlor-alkali process** is one of the largest applications of [electrolysis](../../physical-chemistry/electrochemistry/electrolysis.md):

$$
\mathrm{2\,NaCl(aq) + 2\,H_2O(l) \rightarrow Cl_2(g) + H_2(g) + 2\,NaOH(aq)}
$$

Two questions give it its scientific interest. Oxygen should form at the anode more easily than chlorine; why does it not? And the three products react with one another as soon as they meet; how can they be kept apart while current flows between the electrodes?

## Electrodes and minimum voltage

At the **anode** chloride is oxidised, at the **cathode** water is reduced:

$$
\mathrm{2\,Cl^- \rightarrow Cl_2 + 2\,e^-}\qquad\qquad \mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,OH^-}
$$

The standard potentials are $+1.358\unit{V}$ and $-0.828\unit{V}$, but a cell does not work with standard solutions. Take $5\unit{mol/L}$ of chloride at the anode and $10.8\unit{mol/L}$ of sodium hydroxide (about $32\%$ by mass) at the cathode, gases at $1\unit{bar}$, and concentrations in place of activities. More chloride makes chlorine easier to form, more hydroxide makes hydrogen harder to form. By the Nernst equation, at $25\unit{^\circ C}$,

$$
E_\text{anode} = 1.358 - 0.0592\log_{10}5 = 1.317\unit{V}
$$

$$
E_\text{cathode} = -0.828 - 0.0592\log_{10}10.8 = -0.889\unit{V}
$$

The reaction has $E_\text{cell} = E_\text{cathode} - E_\text{anode} = -2.21\unit{V}$. It is far from spontaneous, and the source must supply at least $2.21\unit{V}$. This corresponds to $2F\times2.21 = 426\unit{kJ}$ per mole of chlorine, where $F = 96\,485\unit{C/mol}$ is the Faraday constant.

## Why chlorine and not oxygen

Water can also be oxidised at the anode,

$$
\mathrm{2\,H_2O \rightarrow O_2 + 4\,H^+ + 4\,e^-},\qquad E = 1.229 - 0.0592\,\mathrm{pH}
$$

At pH $3$, a plausible value for the anode brine, this gives $E = 1.05\unit{V}$. Oxygen would need $0.27\unit{V}$ *less* than chlorine. Thermodynamics votes for oxygen, and the reason why chlorine wins is speed.

The **overpotential** $\eta$ is the difference between the potential applied and the equilibrium potential of a reaction. Over a wide range the current density $j$, in $\mathrm{A/m^2}$, grows exponentially with it:

$$
j = j_0\,10^{\eta/b}
$$

Here $j_0$ is the *exchange current density*, a measure of the intrinsic speed on a given electrode, and $b$ is the *Tafel slope*, the overpotential that multiplies the current by ten. This law is studied in *electrode kinetics*.

- **Chlorine** needs two electrons and the joining of two chlorine atoms, with intermediates such as an adsorbed $\mathrm{Cl}$. On a suitable oxide $j_0$ is large and $b$ is small.
- **Oxygen** needs four electrons, the loss of four protons and the formation of an O–O bond, through several intermediates bound to the surface. At least one of them is always badly placed in energy, and $j_0$ is many powers of ten smaller.

**A model with numbers.** Suppose $j_0 = 10\unit{A/m^2}$ and $b = 0.040\unit{V}$ for chlorine, $j_0 = 6\times10^{-5}\unit{A/m^2}$ and $b = 0.060\unit{V}$ for oxygen. These are assumed values of a realistic size. To drive $5000\unit{A/m^2}$ of chlorine,

$$
\eta = 0.040\log_{10}\frac{5000}{10} = 0.108\unit{V}\quad\Rightarrow\quad E = 1.317 + 0.108 = 1.425\unit{V}
$$

At this potential the overpotential of oxygen is much larger, $1.425 - 1.052 = 0.373\unit{V}$, and yet its current is only $6\times10^{-5}\times10^{0.373/0.060} \approx 100\unit{A/m^2}$. Of the total current $98\%$ makes chlorine.

![Left: model of the two reactions at the anode. Oxygen has the lower equilibrium potential (arrows), but its current (dashed) stays small; at 1.42 V chlorine carries 5000 and oxygen 100 amperes per square metre. Right: voltage of a membrane cell. An equilibrium part of 2.21 V, small overpotentials and resistance add to 3.0 V; a cathode that consumes oxygen lowers the equilibrium part to 0.98 V and the total to 2.0 V.](../../../figures/inorganic-chemistry/industrial-inorganic-chemistry/chlorine-against-oxygen-and-cell-voltage.svg)

The model shows how to protect the selectivity.

- **Concentrated brine** lowers the potential needed for chlorine. In dilute solution oxygen gains ground.
- **An acidic anode solution** raises the potential of oxygen. Acid also prevents chlorine from dissolving as hypochlorite.
- **The electrode material.** Modern anodes are titanium coated with a mixture of ruthenium oxide and other oxides. They replaced graphite, which burnt away slowly, and are called *dimensionally stable anodes* because they keep their shape for years. The coating is good at both reactions, so a few per cent of oxygen cannot be avoided completely.

## Keeping the products apart

Chlorine reacts with hydroxide,

$$
\mathrm{Cl_2 + 2\,OH^- \rightarrow ClO^- + Cl^- + H_2O}
$$

with the enormous constant calculated in the page on the [halogens](../main-group-elements/halogens.md), and mixtures of chlorine and hydrogen can explode. A wall is needed between the two halves of the cell, but one that lets current pass. Three answers have been given.

1. **Mercury cell.** Sodium is discharged into liquid mercury and forms an amalgam, which reacts with water in a second vessel. The hydroxide is very pure, but mercury escapes into the environment, and the method is being abandoned.
2. **Diaphragm cell.** A porous wall, once made of asbestos, slows down the mixing. Brine seeps through it, and the hydroxide comes out dilute and full of salt.
3. **Membrane cell**, now the dominant one. The wall is a thin sheet of a fluorinated polymer that resists both chlorine and hot alkali.

**How the membrane works.** The polymer carries negative groups, sulfonate and carboxylate, fixed to its chains, with mobile sodium ions to balance them. Positive ions can hop through; anions are repelled by the fixed charges. At the anode chloride is used up and $\mathrm{Na^+}$ is left over, at the cathode $\mathrm{OH^-}$ appears. Sodium ions cross from the first side to the second, carry the current through the wall and restore neutrality on both sides. Chloride stays behind, so the hydroxide is nearly free of salt. Some water travels with the sodium ions.

The exclusion is not perfect. A few per cent of the current is carried by $\mathrm{OH^-}$ moving the wrong way, driven by its high concentration and by the electric field. These ions are lost as product, and in the anode chamber they consume chlorine and help oxygen to form. For this reason the hydroxide is not made as concentrated as one might wish: about one third by mass, and the rest of the water is evaporated.

The membrane is sensitive. Calcium and magnesium ions enter it and precipitate as hydroxides where they meet the alkali, blocking the channels and raising the voltage. The brine must therefore be purified far beyond what a diaphragm cell needs, with ion-exchange resins as the last step.

## Worked example: charge and energy for one tonne

How much electricity is needed for $1.00\unit{t}$ of chlorine? With two electrons per molecule and $M = 70.90\unit{g/mol}$,

$$
Q = \frac{2F\,m}{M} = \frac{2\times96\,485\times1.00\times10^{6}}{70.90} = 2.72\times10^{9}\unit{C} = 756\unit{kA\,h}
$$

This is fixed by Faraday's law. The energy depends on the voltage. At equilibrium it would be $756\times2.21 = 1.67\times10^{3}\unit{kW\,h}$; a real membrane cell works near $3.0\unit{V}$ and needs

$$
756\unit{kA\,h}\times3.0\unit{V} = 2.27\times10^{3}\unit{kW\,h}
$$

or slightly more, since the current efficiency is around $95\%$. The difference is heat, which keeps the cell at $80$ to $90\unit{^\circ C}$. As a check on size, a production of some $70$ million tonnes of chlorine a year at this rate takes about $160\unit{TW\,h}$, more than many countries consume.

Together with the tonne of chlorine come $2\times40.00/70.90 = 1.13\unit{t}$ of sodium hydroxide and $28\unit{kg}$ of hydrogen, and $1.65\unit{t}$ of salt is used. The proportions cannot be changed. If the demand for chlorine falls, hydroxide becomes scarce, and the two markets are tied together by stoichiometry.

## Saving energy at the cathode

The largest part of the voltage in the figure is not a loss but the equilibrium term, and part of it is spent to make hydrogen. If hydrogen is not wanted, the cathode can reduce oxygen instead:

$$
\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-}\qquad E^\circ = +0.401\unit{V}
$$

The standard potential is $1.23\unit{V}$ higher, and the equilibrium voltage falls from $2.21$ to $0.98\unit{V}$. In practice about $1\unit{V}$ is gained, because the reduction of oxygen is slow and needs a larger overpotential. The hydrogen given up could have returned, as heat of combustion (with water leaving as vapour), about $950\unit{kW\,h}$ per tonne of chlorine. Which choice is better depends on what the hydrogen would have been used for.

## Common mistakes and limits

- **"Chlorine forms because chloride has the lower potential."** Under these conditions it has the higher one. Kinetics decides, helped by the high chloride concentration.
- **Expecting sodium at the cathode.** Its couple lies near $-2.7\unit{V}$. Only the mercury cell deposits it, because hydrogen evolves very slowly on mercury and the amalgam stabilises the metal.
- **Mixing up voltage and charge.** A better electrode lowers the energy per tonne, never the charge per tonne.
- **Reading the calculated potentials too precisely.** Activities in concentrated solutions differ from concentrations, and working cells are hot. The figures are good to a few hundredths of a volt.

## Connections

The page extends the competition between electrode reactions introduced in [electrolysis](../../physical-chemistry/electrochemistry/electrolysis.md), and depends on the disproportionation described with the [halogens](../main-group-elements/halogens.md). *Electrode kinetics* derives the exponential law used here. *Fuel cells* use the same kind of membrane and the oxygen electrode in the opposite direction, to deliver energy instead of consuming it.
