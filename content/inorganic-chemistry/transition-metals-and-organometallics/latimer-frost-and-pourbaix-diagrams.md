---
id: inorganic-chemistry/transition-metals-and-organometallics/latimer-frost-and-pourbaix-diagrams
title: "Latimer, Frost and Pourbaix diagrams"
summary: "Three ways to summarise the redox chemistry of an element, showing which oxidation states disproportionate and what is stable at each pH."
prerequisites: [physical-chemistry/electrochemistry/nernst-equation, inorganic-chemistry/transition-metals-and-organometallics/transition-metals]
tags: [inorganic-chemistry, electrochemistry, oxidation-states, disproportionation, electrode-potentials]
aliases: [diagrammi di Latimer, diagrammi di Frost, diagrammi di Pourbaix]
references:
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard potentials of the manganese, iron and oxygen couples from which both diagrams and all examples are computed."
  - title: "Chemistry 2e, Solubility Products"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68868/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solubility products of iron(II) and iron(III) hydroxide used for the boundaries of the iron diagram."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Manganese has at least three common forms in contact with water, and a table of electrode potentials lists its couples one by one, mixed with those of all other elements. The questions a chemist asks are more global. Which form is the end point of a reduction? Does an intermediate state last, or does it split into a higher and a lower one? What changes when the solution becomes basic?

Three diagrams answer them. A **Latimer diagram** is a line of potentials, the most compact record. A **Frost diagram** turns the same numbers into a graph of Gibbs energy, where stability can be seen. A **Pourbaix diagram** adds the pH and shows which form dominates in each region. None contains new data: all come from standard potentials, and the last one also from equilibrium constants.

## Latimer diagrams: potentials in a row

Write the forms of the element from the highest oxidation state to the lowest, and put over each arrow the standard reduction potential of that step. For manganese at pH 0 and $25\,^\circ\mathrm{C}$:

$$
\mathrm{MnO_4^-} \xrightarrow{+1.69\unit{V}} \mathrm{MnO_2} \xrightarrow{+1.23\unit{V}} \mathrm{Mn^{2+}} \xrightarrow{-1.185\unit{V}} \mathrm{Mn}
$$

Two less common forms, $\mathrm{Mn^{3+}}$ and manganate $\mathrm{MnO_4^{2-}}$, are left out here: both disproportionate in acid. The electrons, $\mathrm{H^+}$ and $\mathrm{H_2O}$ needed to balance each step are understood. The first arrow means

$$
\mathrm{MnO_4^- + 4\,H^+ + 3\,e^- \rightarrow MnO_2 + 2\,H_2O}.
$$

Its potential was not read from a table; it was calculated from the other steps, which shows the main rule. Potentials are voltages, energies per unit charge, and cannot be added directly. Gibbs energies can. A step with $n$ electrons and potential $E^\circ$ has $\Delta_r G^\circ = -nFE^\circ$, with $F = 96\,485\unit{C/mol}$. If a reduction with $n_1$ electrons is followed by one with $n_2$, the sum of the two energies gives

$$
-(n_1+n_2)FE^\circ = -n_1FE_1^\circ - n_2FE_2^\circ
\quad\Rightarrow\quad
E^\circ = \frac{n_1E_1^\circ + n_2E_2^\circ}{n_1+n_2}.
$$

The overall potential is an average weighted by the electrons. Tables give $1.507\unit{V}$ for the five-electron reduction of $\mathrm{MnO_4^-}$ to $\mathrm{Mn^{2+}}$, so the missing step is $(5\times1.507-2\times1.23)/3 = 1.69\unit{V}$.

## Frost diagrams: the same data as energies

For each form with oxidation number $N$, consider its reduction to the element in its standard state, with $n = N$ electrons per atom and potential $E^\circ$. A Frost diagram plots $nE^\circ$, in volts, against $N$. Since $nE^\circ = -\Delta_r G^\circ/F$ for the reduction, it equals $+\Delta_r G^\circ/F$ for the formation from the element. Height is therefore Gibbs energy: one volt on the axis is $96.5\unit{kJ/mol}$ per mole of atoms. The element lies at the origin. For negative $N$ the same definition holds, with $n$ negative.

For manganese the points are $2\times(-1.185) = -2.37\unit{V}$ at $N=2$, then $-2.37+2\times1.23 = 0.09\unit{V}$ at $N=4$, and $-2.37+5\times1.507 = 5.17\unit{V}$ at $N=7$.

Two reading rules follow.

**The slope is a potential.** The line between two points has the slope $\Delta(nE^\circ)/\Delta N$, which is the standard potential of the couple they form. A steep rise to the right marks a strong oxidant.

**A point above the line joining two others is unstable to disproportionation.** Take states $L<M<H$. One mole of $M$ can split into $x$ moles of $H$ and $1-x$ of $L$; conserving electrons requires $M = xH+(1-x)L$. The products have the mean energy $xG_H+(1-x)G_L$, and this is exactly the height at $M$ of the straight line from $L$ to $H$. If the point $M$ is above the line, the split lowers the Gibbs energy. If it is below, the reverse reaction, **comproportionation**, is favoured. In Latimer terms, $M$ disproportionates when the potential on its right is larger than the one on its left.

![Left: Frost diagram at pH 0. Manganese(II) is the lowest point of the manganese line, and manganese dioxide lies below the dashed line from manganese(II) to permanganate, so it does not disproportionate. Hydrogen peroxide lies above the dashed line from water to oxygen, so it does. Right: fields of iron for dissolved iron at 0.00001 mol/L. Horizontal lines are pure electron transfers, vertical ones acid-base steps, sloping ones involve both; between the dashed blue lines water is stable.](../../../figures/inorganic-chemistry/transition-metals-and-organometallics/frost-manganese-oxygen-and-pourbaix-iron.svg)

## Worked example: hydrogen peroxide and manganese dioxide

For oxygen in acid the Latimer diagram is

$$
\mathrm{O_2} \xrightarrow{+0.695\unit{V}} \mathrm{H_2O_2} \xrightarrow{+1.776\unit{V}} \mathrm{H_2O}
$$

The right-hand potential is the larger, so hydrogen peroxide is unstable towards

$$
\mathrm{2\,H_2O_2(aq) \rightarrow O_2(g) + 2\,H_2O(l)}.
$$

Two electrons pass from one molecule to the other, driven by $1.776-0.695 = 1.081\unit{V}$. Hence $\Delta_r G^\circ = -2\times96\,485\times1.081 = -209\unit{kJ/mol}$. Yet a dilute solution can be kept for a long time, because without a catalyst the reaction is slow. The diagram gives the direction and not the rate.

As a check, the weighted mean of the two steps, $(0.695+1.776)/2 = 1.236\unit{V}$, should equal the tabulated four-electron potential from $\mathrm{O_2}$ to $\mathrm{H_2O}$, $1.229\unit{V}$. The agreement is within $0.01\unit{V}$, the consistency to expect from separately tabulated values.

Manganese dioxide is the opposite case. On the line from $\mathrm{Mn^{2+}}$ to $\mathrm{MnO_4^-}$ the height at $N=4$ is $-2.37+2\times1.507 = 0.64\unit{V}$, well above the point at $0.09\unit{V}$. So permanganate and manganese(II) comproportionate:

$$
\mathrm{2\,MnO_4^- + 3\,Mn^{2+} + 2\,H_2O \rightarrow 5\,MnO_2 + 4\,H^+}
$$

Six electrons are exchanged, with $E^\circ = 1.69-1.23 = 0.46\unit{V}$.

## The effect of pH

A Latimer or Frost diagram holds for one pH, usually 0 or 14. Suppose a couple consumes $m$ protons and $n$ electrons. With all other activities equal to one, the [Nernst equation](../../physical-chemistry/electrochemistry/nernst-equation.md) at $25\,^\circ\mathrm{C}$ gives

$$
E = E^\circ - (0.0592\unit{V})\,\frac{m}{n}\,\mathrm{pH}.
$$

For the step from permanganate to manganese dioxide $m/n = 4/3$. At pH 14 the potential falls from $1.69$ to $0.59\unit{V}$; the table value in base is $0.558\unit{V}$, so two independent data agree within about $0.03\unit{V}$. Permanganate is a much weaker oxidant in base. When a species itself changes with pH, for instance because a hydroxide precipitates, its own equilibrium must be included too.

## Pourbaix diagrams: a map of pH and potential

Now let the pH and the potential $E$ of the solution be the two axes. For each pair of values one form of the element has the lowest Gibbs energy; the plane divides into fields, and the lines between them are equilibria. Three kinds of line occur.

- **Horizontal:** electrons but no protons. For $\mathrm{Fe^{3+}+e^-\rightleftharpoons Fe^{2+}}$ at equal concentrations, $E = 0.771\unit{V}$.
- **Vertical:** protons but no electrons. For $\mathrm{Fe(OH)_3(s)\rightleftharpoons Fe^{3+}+3\,OH^-}$, with $K_{sp} = 4\times10^{-38}$ and $[\mathrm{Fe^{3+}}] = 10^{-5}$, we find $[\mathrm{OH^-}] = (4\times10^{-33})^{1/3} = 1.6\times10^{-11}$, that is pH 3.2.
- **Sloping:** both. For $\mathrm{Fe(OH)_3+3\,H^++e^-\rightleftharpoons Fe^{2+}+3\,H_2O}$ the slope is $-3\times0.0592 = -0.178\unit{V}$ per pH unit.

The same calculation with $K_{sp} = 1.8\times10^{-15}$ puts the start of $\mathrm{Fe(OH)_2}$ at pH 9.1. The concentration chosen for the dissolved forms matters, and must be stated: more dilute iron widens the fields of the ions.

Water sets two limits of its own. Above $E = 1.229-0.0592\,\mathrm{pH}$ (in volts, gases at $1\unit{bar}$) it can be oxidised to $\mathrm{O_2}$; below $E = -0.0592\,\mathrm{pH}$ it can be reduced to $\mathrm{H_2}$. On the map the whole field of metallic iron lies below the hydrogen line: at no pH are iron and water in equilibrium under these conditions. In water with air at pH 7 the potential of the oxygen couple is $0.81\unit{V}$ (for $1\unit{bar}$ of $\mathrm{O_2}$), deep inside the field of $\mathrm{Fe(OH)_3}$. That is the thermodynamic reason why iron rusts and why iron(II) is found in waters poor in oxygen.

## Common mistakes and limits

- **Adding potentials.** Only $nE^\circ$ adds. For a net reaction in which the electrons cancel, the two weights are equal and the plain difference is right.
- **Taking the lowest Frost point as inert.** $\mathrm{Mn^{2+}}$ is the most stable form at pH 0 with respect to its neighbours at unit activity; a strong enough oxidant still converts it.
- **Using a diagram at the wrong pH, or with ligands.** A complexing agent binds one oxidation state more strongly than another and moves the lines.
- **Reading rates.** Permanganate lies above the oxygen line and should oxidise water; it does so slowly.
- **Trusting the lines to the last digit.** The iron map uses only two hydroxides. Real rust and passive films contain other oxides, such as $\mathrm{Fe_2O_3}$ and $\mathrm{Fe_3O_4}$, which change the fields; very basic solutions contain dissolved hydroxo complexes, omitted here.

## Connections

The three diagrams reorganise the [standard electrode potentials](../../physical-chemistry/electrochemistry/standard-electrode-potentials.md) with the help of the [Nernst equation](../../physical-chemistry/electrochemistry/nernst-equation.md), and they extend to any element the copper example of [transition metals](transition-metals.md). The iron map is the starting point for *Corrosion*, where rates and passive films are added. The tuning of iron and copper potentials by their ligands is one of the themes of *Metals in biology*.
