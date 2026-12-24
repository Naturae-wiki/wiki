---
id: physical-chemistry/electrochemistry/nernst-equation
title: "Nernst equation"
summary: "The dependence of a cell voltage on composition and temperature, and its link with Gibbs energies and equilibrium constants."
prerequisites: [physical-chemistry/electrochemistry/standard-electrode-potentials, general-chemistry/thermochemistry/gibbs-energy-of-reaction, general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition]
tags: [physical-chemistry, electrochemistry, nernst-equation, gibbs-energy, equilibrium-constant]
aliases: [equazione di Nernst, legge di Nernst, pila a concentrazione]
references:
  - title: "Chemistry 2e, Potential, Free Energy, and Equilibrium"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68824/index.cnxml"
    license: "CC-BY-4.0"
    note: "Relations between Gibbs energy, cell potential and equilibrium constant, Nernst equation with its 0.0592 V form at 25 °C, concentration cells."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard potentials of the zinc, copper, silver, silver chloride and oxygen electrodes used in the examples."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Entropies, enthalpies and Gibbs energies of formation used for the temperature coefficient and the check of the cell voltage."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A fresh battery and a flat one contain the same kinds of substances in different amounts. The voltage must therefore depend on composition. As a cell works, reactants disappear, products build up, and the push on the electrons weakens until, at equilibrium, it vanishes. The Nernst equation says how the voltage falls on the way.

The picture to keep in mind is that a voltmeter connected to a cell reads the *distance from equilibrium* of the reaction inside. The scale is logarithmic: multiplying a concentration by ten shifts the voltage by the same small step, a few hundredths of a volt, wherever one starts.

## Voltage and Gibbs energy

Let the cell reaction, as written, transfer $n$ moles of electrons per mole of reaction. Their charge has magnitude $nF$, with $F = 96\,485\unit{C/mol}$ the Faraday constant. If the cell drives this charge round the circuit across the voltage $E_\text{cell}$, it delivers the electrical work $nFE_\text{cell}$. When the current is so small that the cell is practically in balance with the outside, this is the greatest work it can deliver.

At constant temperature and pressure, the maximum work other than expansion work equals the decrease of the [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md). Per mole of reaction the decrease is $-\Delta_r G$, so

$$
\Delta_r G = -nFE_\text{cell} \qquad\qquad \Delta_r G^\circ = -nFE^\circ_\text{cell}
$$

The second form holds when all species are in their standard states. The units agree: $\mathrm{(C/mol)\times V = J/mol}$. A positive voltage means a negative $\Delta_r G$, a reaction that can proceed as written. Doubling the coefficients doubles both $\Delta_r G$ and $n$, and leaves $E_\text{cell}$ alone, as it must for something a voltmeter reads.

## The equation

For any composition, with $Q$ the [reaction quotient](../../general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition.md),

$$
\Delta_r G = \Delta_r G^\circ + RT\ln Q
$$

Replace both Gibbs energies and divide by $-nF$:

$$
E_\text{cell} = E^\circ_\text{cell} - \frac{RT}{nF}\ln Q
$$

This is the **Nernst equation**. Here $R = 8.314\unit{J/(mol\,K)}$, $T$ is the absolute temperature, and $Q$ is built from activities: in the ideal approximation $c/c^\circ$ for solutes, $p/p^\circ$ for gases, and $1$ for pure solids, pure liquids and the solvent. At $25\unit{°C}$, $RT/F = 25.69\unit{mV}$; with $\ln Q = 2.3026\log_{10}Q$,

$$
E_\text{cell} = E^\circ_\text{cell} - \frac{0.05916\unit{V}}{n}\log_{10}Q
$$

The same argument applies to one half-cell joined to a standard hydrogen electrode, whose activities are all $1$. For a reduction half-reaction the electrode potential is

$$
E = E^\circ - \frac{RT}{nF}\ln\frac{\text{(activities of the reduced side)}}{\text{(activities of the oxidised side)}}
$$

each activity raised to its coefficient. For $\mathrm{Cu^{2+}+2\,e^-\rightarrow Cu}$ this gives $E = E^\circ + (RT/2F)\ln([\mathrm{Cu^{2+}}]/c^\circ)$: diluting the ion makes the metal easier to oxidise.

## Worked example: a zinc-copper cell

Take $\mathrm{Zn + Cu^{2+} \rightarrow Zn^{2+} + Cu}$ with $n=2$, $E^\circ_\text{cell} = 0.337+0.762 = 1.099\unit{V}$, $[\mathrm{Zn^{2+}}] = 0.50\unit{mol/L}$ and $[\mathrm{Cu^{2+}}] = 0.010\unit{mol/L}$. Then $Q = 0.50/0.010 = 50$ and

$$
E_\text{cell} = 1.099\unit{V} - \frac{25.69\unit{mV}}{2}\ln 50 = 1.099\unit{V}-0.050\unit{V} = 1.049\unit{V}
$$

A fiftyfold excess of product over reactant costs less than $5\%$ of the voltage. Now follow a complete discharge that begins with both ions at $1\unit{mol/L}$ in equal volumes. When a fraction $x$ of the copper ions has been consumed, $Q = (1+x)/(1-x)$. The voltage is $1.085\unit{V}$ at $x=0.5$, $1.061\unit{V}$ at $x=0.9$ and still $1.031\unit{V}$ at $x=0.99$. The logarithm produces the long plateau and the sudden fall at the end that are familiar from real batteries, although there resistance and slow reactions also contribute.

![Left: calculated voltage of a zinc-copper cell at 25 °C against the fraction of copper ions consumed, starting from 1 mol/L of both ions. It stays near 1.1 V for most of the discharge and drops steeply only near the end. Right: electrode potentials of silver and copper against the logarithm of the ion concentration. Both are straight lines, twice as steep for the one-electron silver couple.](../../../figures/physical-chemistry/electrochemistry/nernst-discharge-and-concentration.svg)

## When concentrations reverse the reaction

With $E^\circ_\text{cell}$ above one volt no realistic ratio of concentrations can change the direction. When two couples lie close together it is easy. Tin ($-0.1375\unit{V}$) and lead ($-0.1262\unit{V}$) differ by only $0.0113\unit{V}$. For $\mathrm{Sn+Pb^{2+}\rightarrow Sn^{2+}+Pb}$ with $[\mathrm{Sn^{2+}}]=1.0\unit{mol/L}$ and $[\mathrm{Pb^{2+}}]=0.10\unit{mol/L}$, $Q=10$ and

$$
E_\text{cell} = 0.0113\unit{V}-\frac{0.05916\unit{V}}{2}\log_{10}10 = -0.018\unit{V}
$$

The sign has changed: under these conditions it is lead that reduces tin ions. The standard potentials alone would have given the wrong answer. A useful rule is that a tenfold change of $Q$ is worth $59/n$ millivolts at $25\unit{°C}$, so a comparison of $E^\circ$ values is safe only if their difference is several times larger than that.

## Equilibrium constants from voltages

At equilibrium the cell does no work: $E_\text{cell}=0$ and $Q=K$. The Nernst equation becomes

$$
\ln K = \frac{nFE^\circ_\text{cell}}{RT}
$$

For the zinc-copper cell, $\log_{10}K = 2\times1.099/0.05916 = 37.2$, so $K\approx10^{37}$. No chemical analysis could find the trace of copper ions left at equilibrium, but a voltmeter gives $K$ without effort. In this sense a modest voltage is a huge driving force.

The reaction need not be a redox reaction overall. Subtract two half-reactions of silver,

$$
\mathrm{AgCl(s)+e^-\rightarrow Ag(s)+Cl^-}\quad(+0.2223\unit{V}) \qquad \mathrm{Ag^++e^-\rightarrow Ag(s)}\quad(+0.7996\unit{V})
$$

and what remains is the dissolution $\mathrm{AgCl(s)\rightleftharpoons Ag^++Cl^-}$, with $E^\circ_\text{cell} = -0.5773\unit{V}$ and $n=1$. Hence

$$
K_\mathrm{sp} = e^{-0.5773/0.02569} = 1.7\times10^{-10}
$$

in agreement with the solubility product found in tables.

## Concentration cells and pH

If the two half-cells contain the same couple, $E^\circ_\text{cell}=0$ and the voltage comes from the concentrations alone. For two silver electrodes in $0.0010$ and $0.10\unit{mol/L}$ silver ions,

$$
E_\text{cell} = -\,(0.05916\unit{V})\log_{10}\frac{0.0010}{0.10} = 0.118\unit{V}
$$

The electrode in the dilute solution dissolves, the one in the concentrated solution grows, and the two concentrations approach each other. The driving force is the tendency of the solutions to become equal, harnessed by the electrodes.

Hydrogen ions behave in the same way. Since $\log_{10}([\mathrm{H^+}]/c^\circ) = -\mathrm{pH}$ in the ideal approximation, a hydrogen electrode at $1\unit{bar}$ and an oxygen electrode at $1\unit{bar}$, $\mathrm{O_2+4\,H^++4\,e^-\rightarrow 2\,H_2O}$, have at $25\unit{°C}$

$$
E = -\,(0.0592\unit{V})\,\mathrm{pH} \qquad\qquad E = 1.229\unit{V} - (0.0592\unit{V})\,\mathrm{pH}
$$

At $\mathrm{pH}\ 7$ they are $-0.414\unit{V}$ and $+0.815\unit{V}$. A voltage proportional to pH is the basis of the pH electrode.

## The effect of temperature

From $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ and $(\partial\Delta_r G^\circ/\partial T)_p = -\Delta_r S^\circ$,

$$
\frac{\dd E^\circ_\text{cell}}{\dd T} = \frac{\Delta_r S^\circ}{nF}
$$

so a voltmeter and a thermostat measure the reaction entropy, and with it the enthalpy. For the zinc-copper cell tabulated entropies give $\Delta_r S^\circ = 33.15-112.1-41.6+99.6 = -20.9\unit{J/(mol\,K)}$, hence $-0.11\unit{mV/K}$: warming by $10\unit{K}$ changes $E^\circ$ by about a millivolt. As a check, $\Delta_r H^\circ = -218.7\unit{kJ/mol}$ and this entropy give $\Delta_r G^\circ = -212.4\unit{kJ/mol}$ and $E^\circ_\text{cell} = 1.101\unit{V}$, within $2\unit{mV}$ of the electrochemical value.

At fixed $Q\neq1$ temperature also enters through the factor $RT/nF$, so the figure $0.05916\unit{V}$ is valid only at $25\unit{°C}$.

## Common mistakes and limits

- **Inverting $Q$.** Products are in the numerator. Quick test: more reactant must raise the voltage.
- **Mixing $n$ and $Q$.** Both must refer to the same balanced equation.
- **Confusing $E=0$ with $E^\circ=0$.** A flat cell has $E_\text{cell}=0$; its $E^\circ_\text{cell}$ is as large as ever.
- **Using concentrations for concentrated solutions.** Ions interact, and activities can differ from concentrations by tens of per cent already near $0.1\unit{mol/L}$.
- **Taking the logarithm literally to zero concentration.** The formula diverges as $c\to0$, but at extreme dilution traces of other couples fix the potential.
- **Applying it to a working cell.** The equation describes equilibrium at the electrodes with no net current. Under load the voltage differs.

## Connections

This page joins the table of [standard electrode potentials](standard-electrode-potentials.md) with the [Gibbs energy of reaction](../../general-chemistry/thermochemistry/gibbs-energy-of-reaction.md). *Electrode kinetics* describes what happens when current flows. *Batteries* and *corrosion* use the equation at real compositions, *Pourbaix diagrams* draw it against pH, and *potentiometry* and *redox titrations* turn it into methods of analysis. *Activity and ionic strength* supplies the corrections for real solutions.
