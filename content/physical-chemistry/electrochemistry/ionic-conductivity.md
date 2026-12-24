---
id: physical-chemistry/electrochemistry/ionic-conductivity
title: "Conductivity of electrolyte solutions"
summary: "Molar conductivity, ionic mobilities and Kohlrausch's law, and what conductivity tells about weak electrolytes and ion transport."
prerequisites: [general-chemistry/chemical-reactions/electrolytes-in-solution]
tags: [physical-chemistry, electrochemistry, conductivity, ionic-mobility, electrolytes]
aliases: [conducibilità delle soluzioni elettrolitiche, conducibilità molare, legge di Kohlrausch]
references:
  - title: "Molar conductivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Molar_conductivity"
    license: "CC-BY-SA-4.0"
    note: "Limiting ionic conductivities, independent migration, square-root law at low concentration, proton hopping. Its formulas were not readable and are derived here."
  - title: "Conductivity (electrolytic)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Conductivity_(electrolytic)"
    license: "CC-BY-SA-4.0"
    note: "Temperature (298 K) of the ionic values, cell constant, conductivity of ultrapure water, rise of about 2% per kelvin."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ionisation constant of ethanoic acid at 25 °C, used for the curve and the comparison in the example."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A solution conducts because its ions drift when a voltage is applied. How well it conducts depends on two things: how many ions there are, and how fast each kind moves. A single measurement mixes the two. The purpose of this page is to separate them, so that a simple electrical measurement can tell us how mobile an ion is, or, if that is known, how many ions a solution contains.

The picture is a crowd moving through a thick liquid. The electric field pulls each ion forward, friction with the water holds it back, and almost at once the ion settles at a steady drift speed. In very dilute solution every ion drifts as if the others were not there. At higher concentration the ions disturb one another, and each carries a little less current.

## Conductivity and how it is measured

A sample of length $l$ and cross-section $A$ between two electrodes has a resistance $R$, in ohms. The **conductivity** $\kappa$ removes the dependence on shape:

$$
\kappa = \frac{1}{R}\,\frac{l}{A}
$$

Its unit is the siemens per metre, $1\unit{S/m} = 1\unit{\Omega^{-1}\,m^{-1}}$. The ratio $l/A$ is the **cell constant**, usually found by filling the cell with a solution of known conductivity. An alternating voltage is used, so that products do not build up at the electrodes.

In terms of local quantities, $\kappa$ relates the current density $J$, in $\mathrm{A/m^2}$, to the field strength $\mathcal E$, in $\mathrm{V/m}$, by $J = \kappa\mathcal E$. This is Ohm's law, and ordinary electrolyte solutions obey it at moderate fields.

Since $\kappa$ grows with the amount of solute, solutions are compared through the **molar conductivity**

$$
\Lambda_m = \frac{\kappa}{c}
$$

where $c$ is the concentration of dissolved electrolyte, whether ionised or not. With $c$ in $\mathrm{mol/m^3}$, the unit of $\Lambda_m$ is $\mathrm{S\,m^2/mol}$. Convenient sizes come with $1\unit{mS\,m^2/mol} = 10\unit{S\,cm^2/mol}$.

## From drift speed to conductivity

**One ion.** An ion of charge number $z$ in a field $\mathcal E$ feels the force $|z|e\mathcal E$, with $e$ the elementary charge. Friction grows in proportion to the speed $v$. When the two balance, $v$ is proportional to the field:

$$
v = u\,\mathcal E
$$

The constant $u$, in $\mathrm{m^2\,V^{-1}\,s^{-1}}$, is the **ionic mobility**. It is taken positive for both signs of charge.

**Many ions.** In a time $\Delta t$ all ions of kind $i$ within a distance $v_i\Delta t$ cross a plane of area $A$. Their amount is $c_iAv_i\Delta t$, and each mole carries the charge $|z_i|F$, where $F = 96485\unit{C/mol}$ is the Faraday constant. Cations moving one way and anions moving the other give currents in the same direction, so the contributions add:

$$
J = \sum_i |z_i|\,F\,c_i\,u_i\,\mathcal E \qquad\Rightarrow\qquad \kappa = \sum_i c_i\lambda_i,\quad \lambda_i = |z_i|\,F\,u_i
$$

$\lambda_i$ is the **ionic molar conductivity**. Units: $\mathrm{(C/mol)\,(m^2\,V^{-1}\,s^{-1})} = \mathrm{A\,V^{-1}\,m^2/mol} = \mathrm{S\,m^2/mol}$, as required.

For $\mathrm{Na^+}$ in very dilute solution at $25\,^\circ\mathrm{C}$, $\lambda = 5.01\unit{mS\,m^2/mol}$ and therefore $u = 5.01\times10^{-3}/96485 = 5.19\times10^{-8}\unit{m^2\,V^{-1}\,s^{-1}}$. In a field of $100\unit{V/m}$ the ion drifts at $5.2\unit{\mu m/s}$, about two centimetres an hour. The current starts at once when the circuit is closed because all the ions start moving together, not because any ion crosses the cell quickly.

## Kohlrausch's two laws

In the last decades of the nineteenth century Friedrich Kohlrausch found two regularities in accurate measurements on dilute solutions.

**Square-root law.** For strong electrolytes at low concentration

$$
\Lambda_m = \Lambda_m^\circ - \mathcal K\sqrt{c}
$$

Here $\mathcal K$ is a positive coefficient, and $\Lambda_m^\circ$ is the **limiting molar conductivity**, reached as $c\to0$. (In this symbol the circle means infinite dilution, not a standard state.) A straight line against $\sqrt c$, extrapolated to zero, gives $\Lambda_m^\circ$.

The decrease does not come from incomplete dissociation, as the square root shows: it has the form expected for the forces between ions. Around each ion there is on average a slight excess of opposite charge, the *ionic atmosphere*. In a field the atmosphere is pulled backwards and drags water with it, against which the ion must swim; and it lags behind the moving ion, holding it back. Its effect grows as $\sqrt c$, because the thickness of the atmosphere falls as $1/\sqrt c$.

**Independent migration.** If a formula unit gives $\nu_+$ cations and $\nu_-$ anions,

$$
\Lambda_m^\circ = \nu_+\lambda_+^\circ + \nu_-\lambda_-^\circ
$$

with $\lambda^\circ$ values that belong to each ion in the given solvent and at the given temperature, whatever its partner. The evidence is that replacing $\mathrm{Na^+}$ by $\mathrm{K^+}$ raises $\Lambda_m^\circ$ by the same $2.34\unit{mS\,m^2/mol}$ in chlorides and in iodides.

![Left: molar conductivity in water at 25 °C against the square root of concentration. The strong electrolytes HCl, KCl and NaCl follow lines that descend gently (limiting slopes from theory); ethanoic acid starts at 39.07 at zero concentration and falls steeply, because fewer of its molecules are ionised. Right: limiting ionic molar conductivities, with hydrogen and hydroxide ions far ahead of the others.](../../../figures/physical-chemistry/electrochemistry/molar-conductivity-and-ion-mobility.svg)

## What the mobilities reveal

For a sphere of radius $r$ in a liquid of viscosity $\eta$, Stokes' law gives the friction $6\pi\eta rv$. Setting it equal to $|z|e\mathcal E$,

$$
u = \frac{|z|e}{6\pi\eta r}
$$

One would then expect the smallest ion to be the fastest. The figure shows the opposite: $\mathrm{Li^+}$ is slower than $\mathrm{Na^+}$, and $\mathrm{Na^+}$ slower than $\mathrm{K^+}$. With $\eta = 0.89\times10^{-3}\unit{Pa\,s}$ the formula gives effective radii of $239$, $184$ and $125\unit{pm}$. The small lithium ion holds the surrounding water more strongly, so the water increases its resistance to motion. The numbers are only effective ones, since a law for large spheres is being applied to objects the size of the solvent molecules.

$\mathrm{H^+}$ and $\mathrm{OH^-}$ break the pattern altogether. Their radius from Stokes' law would be a meaningless $26$ and $46\unit{pm}$. They do not need to push through the water: a proton passes along a hydrogen bond from $\mathrm{H_3O^+}$ to the next molecule, and another proton moves on from there. Charge travels farther than any single nucleus. This is the **Grotthuss mechanism**.

The fraction of the current carried by one kind of ion is its **transport number**, $t_i = c_i\lambda_i/\kappa$, and the transport numbers of all ions add to 1. In dilute $\mathrm{NaCl}$ the cation carries $5.01/12.64 = 0.40$ of the current, in $\mathrm{HCl}$ $34.98/42.61 = 0.82$.

## Weak electrolytes

In a weak acid only the fraction $\alpha$, the degree of [dissociation](../../general-chemistry/chemical-reactions/electrolytes-in-solution.md), is present as ions. If the ions are few enough for their mutual influence to be neglected, $\kappa = \alpha c\,(\lambda_+^\circ+\lambda_-^\circ)$ and

$$
\alpha = \frac{\Lambda_m}{\Lambda_m^\circ}
$$

Inserting this in $K = \alpha^2(c/c^\circ)/(1-\alpha)$, with $c^\circ = 1\unit{mol/L}$, gives **Ostwald's dilution law** in terms of measurable quantities:

$$
K = \frac{c}{c^\circ}\,\frac{\Lambda_m^2}{\Lambda_m^\circ\,(\Lambda_m^\circ-\Lambda_m)}
$$

$\Lambda_m^\circ$ cannot be found by extrapolation here: the curve in the figure is steepest exactly where the line would have to be drawn. Independent migration solves the problem, because three strong electrolytes supply the same ions:

$$
\Lambda_m^\circ(\mathrm{CH_3COOH}) = \Lambda_m^\circ(\mathrm{HCl})+\Lambda_m^\circ(\mathrm{CH_3COONa})-\Lambda_m^\circ(\mathrm{NaCl})
$$

With the ionic values this is $42.61+9.10-12.64 = 39.07\unit{mS\,m^2/mol}$.

**Worked example.** Suppose that a solution of ethanoic acid (acetic acid) with $c = 0.0200\unit{mol/L}$, that is $20.0\unit{mol/m^3}$, shows $\kappa = 23.2\unit{mS/m}$ at $25\,^\circ\mathrm{C}$.

1. $\Lambda_m = 23.2/20.0 = 1.16\unit{mS\,m^2/mol}$.
2. $\alpha = 1.16/39.07 = 0.0297$: about 3 molecules in 100 are ionised.
3. $K = 0.0297^2\times0.0200/(1-0.0297) = 1.82\times10^{-5}$, in agreement with the tabulated $1.8\times10^{-5}$.

**A second check: water itself.** At $25\,^\circ\mathrm{C}$ pure water holds $1.0\times10^{-7}\unit{mol/L}$, or $1.0\times10^{-4}\unit{mol/m^3}$, of each of its ions. So $\kappa = 1.0\times10^{-4}\times(34.98+19.86) = 5.5\times10^{-3}\unit{mS/m}$. The purest water that can be prepared has just this value, $0.055\unit{\mu S/cm}$. No purification can lower it further at this temperature.

## Common mistakes and limits

- **Mixing units.** $c$ must be in $\mathrm{mol/m^3}$ when $\kappa$ is in $\mathrm{S/m}$. Forgetting the factor $1000$ is the most frequent error.
- **Concluding that dilution improves conduction.** $\Lambda_m$ rises on dilution, but $\kappa$, which measures what the solution does, normally falls, since there are fewer ions per volume. (In very concentrated solutions $\kappa$ can instead rise on dilution.)
- **Forgetting the temperature.** Conductivity rises by about 2% per kelvin, mostly because water becomes less viscous. Values must be compared at one temperature.
- **Comparing tables with different conventions.** For $\mathrm{SO_4^{2-}}$ some list $\lambda$ per mole of ions, others per mole of charge, half as large.
- **Extending the square-root law.** It is a limiting law. For concentrations of the order of $0.1\unit{mol/L}$ curvature and, for highly charged ions, ion pairs make it unreliable.
- **Expecting to identify ions.** Conductivity gives a sum over all ions present; it does not say which ones they are.

## Connections

The page develops the additive formula introduced for [electrolytes in solution](../../general-chemistry/chemical-reactions/electrolytes-in-solution.md). The interactions behind the square root also change equilibria, as described in *activity and ionic strength*, and the ionic atmosphere is calculated in *Debye-Hückel theory*. *Conductometric titrations* exploit the great mobility of $\mathrm{H^+}$ and $\mathrm{OH^-}$ to find an equivalence point, and the resistance of the electrolyte is one of the losses in *batteries* and *fuel cells*.
