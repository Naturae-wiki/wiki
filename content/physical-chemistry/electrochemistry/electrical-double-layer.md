---
id: physical-chemistry/electrochemistry/electrical-double-layer
title: "Electrical double layer"
summary: "The layers of charge at the interface between an electrode or particle and a solution, in the Helmholtz, Gouy-Chapman and Stern models."
prerequisites: [physical-chemistry/electrochemistry/debye-huckel-theory]
tags: [physical-chemistry, electrochemistry, interfaces, double-layer, capacitance, colloids]
aliases: [doppio strato elettrico, doppio strato elettrochimico, modello di Gouy-Chapman-Stern]
references:
  - title: "Double layer (surface science)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Double_layer_(surface_science)"
    license: "CC-BY-SA-4.0"
    note: "Models of Helmholtz 1853, Gouy 1910, Chapman 1913, Stern 1924 and Grahame 1947, their limits, inner and outer planes, zeta potential. Formulas not readable."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Where a metal touches a solution, charges separate. The metal may hold an excess or a lack of electrons, and the solution facing it then collects ions of the opposite sign. The same happens around a grain of clay, a droplet or a protein whose surface has gained or lost ions. As a whole the interface is neutral, but it contains two facing layers of charge, one on the solid and one in the liquid. This is the **electrical double layer**.

It is thin, a few nanometres at most in ordinary salt solutions, yet it matters far beyond its size. The full voltage between an electrode and a solution falls across it, so the field inside is enormous; electrode reactions take place there; it stores charge like a capacitor; and it keeps colloidal particles apart. The question of this page is how the charge in the liquid is arranged. Three models answer it, each correcting the previous one: a rigid layer, a diffuse cloud, and a combination of both.

## Quantities

- $\sigma$: charge per unit area of the solid surface, in $\mathrm{C/m^2}$. The solution side carries $-\sigma$.
- $\psi(x)$: potential at the distance $x$ from the surface, in volts, taken as zero deep in the solution; $\psi_0$ is its value at the surface.
- $C = \dd\sigma/\dd\psi_0$: the **differential capacitance** per unit area, in $\mathrm{F/m^2}$. It is the property most directly measured, by superposing a small alternating voltage on an electrode at which no reaction occurs.

The potential at which $\sigma = 0$ is called the *potential of zero charge*. For an electrode, $\psi_0$ here means the potential relative to that point.

## Helmholtz: a rigid layer

In 1853 Hermann von Helmholtz imagined the ions of the solution lined up against the surface at a fixed distance $d$, like the second plate of a capacitor. In the gap the field is constant and the potential falls in a straight line, so

$$
\sigma = \frac{\varepsilon\psi_0}{d}, \qquad C_\mathrm H = \frac{\varepsilon}{d}
$$

where $\varepsilon = \varepsilon_r\varepsilon_0$ is the permittivity between the plates. With $d = 0.30\unit{nm}$ and the value for bulk water, $\varepsilon_r = 78.4$, this gives $2.3\unit{F/m^2}$. Measured capacitances are typically some tenths of a farad per square metre. The discrepancy is reduced if the water molecules next to the surface, held in place by the strong field, can hardly turn: with $\varepsilon_r\approx6$ the result is $0.18\unit{F/m^2}$. The order of magnitude is then right. But the model predicts a capacitance that depends neither on the potential nor on the concentration, while in dilute solutions experiments show both.

## Gouy and Chapman: a diffuse layer

Ions are not nailed to a plane. Louis Georges Gouy (1910) and David Chapman (1913) let them move under the opposing influences of attraction and thermal agitation, as in [Debye-Hückel theory](debye-huckel-theory.md), with a charged plane in place of the central ion. For a plane, the equation can be solved without the approximation of small potentials.

**Equation.** Take a 1:1 electrolyte of concentration $c$, in $\mathrm{mol/m^3}$. By Boltzmann's law the cations have the concentration $c\,e^{-e\psi/k_\mathrm BT}$, the anions $c\,e^{+e\psi/k_\mathrm BT}$. With the reduced potential $y = e\psi/k_\mathrm BT$, the charge density is $\rho = -2N_\mathrm Aec\,\sinh y$, and Poisson's equation $\dd^2\psi/\dd x^2 = -\rho/\varepsilon$ becomes

$$
\frac{\dd^2y}{\dd x^2} = \kappa^2\sinh y, \qquad \kappa^2 = \frac{2N_\mathrm Ae^2c}{\varepsilon k_\mathrm BT}
$$

with the same $\kappa$, the inverse of the Debye length, as in the theory of ions.

**First integration.** Multiply both sides by $2\,\dd y/\dd x$. The left becomes the derivative of $(\dd y/\dd x)^2$, the right that of $2\kappa^2\cosh y$. Far away both $y$ and its derivative vanish, so

$$
\left(\frac{\dd y}{\dd x}\right)^2 = 2\kappa^2(\cosh y-1) = 4\kappa^2\sinh^2\frac y2 \qquad\Rightarrow\qquad \frac{\dd y}{\dd x} = -2\kappa\sinh\frac y2
$$

The negative root is the one for which the potential decays toward zero.

**Second integration.** Since $\int\dd y/\sinh(y/2) = 2\ln\tanh(y/4)$,

$$
\tanh\frac{y(x)}{4} = \tanh\frac{y_0}{4}\;e^{-\kappa x}
$$

**Charge.** Gauss's law at the surface requires $\sigma = -\varepsilon\,(\dd\psi/\dd x)_{x=0}$. Inserting the first integral gives the **Grahame equation**

$$
\sigma = \sqrt{8\varepsilon k_\mathrm BTN_\mathrm Ac}\;\sinh\frac{e\psi_0}{2k_\mathrm BT}
$$

and its derivative the capacitance

$$
C_\mathrm{GC} = \varepsilon\kappa\,\cosh\frac{e\psi_0}{2k_\mathrm BT}
$$

For water at $25\,^\circ\mathrm C$, $k_\mathrm BT/e = 25.7\unit{mV}$ and the square root is $0.117\unit{C/m^2}$ at $1\unit{mol/L}$.

**Small potentials.** If $\psi_0\ll25\unit{mV}$, $\tanh$ and $\sinh$ can be replaced by their arguments. Then $\psi = \psi_0e^{-\kappa x}$, $\sigma = \varepsilon\kappa\psi_0$ and $C = \varepsilon\kappa$: a parallel-plate capacitor whose gap is the Debye length. This recovers the linear theory.

**What goes wrong.** At large potentials the model breaks down because its ions have no size. At $\psi_0 = 100\unit{mV}$ the counter-ions at the surface are $e^{3.89} = 49$ times more concentrated than in the bulk. At $300\unit{mV}$ the factor is over $10^5$, and a $0.1\unit{mol/L}$ solution would need more than $10^4\unit{mol/L}$ at the wall. Pure water contains only $55\unit{mol/L}$ of molecules. For the same reason the calculated capacitance grows exponentially, which is not observed.

## Stern: both together

Otto Stern (1924) kept the diffuse cloud but did not allow the centres of the ions to come closer than about an ionic radius. The result has two regions in series.

- A **compact layer** (Stern layer) without charge between the surface and the plane of closest approach, where the potential falls linearly from $\psi_0$ to $\psi_d$.
- A **diffuse layer** beyond that plane, following the Gouy-Chapman equations with $\psi_d$ in place of $\psi_0$.

David Grahame (1947) refined the picture for electrodes. Ions that keep their hydration shell can approach as far as the **outer Helmholtz plane** (OHP). Some ions, often anions, lose part of the shell and touch the metal; their centres define the **inner Helmholtz plane** (IHP), and they are said to be *specifically adsorbed*.

![Left: schematic double layer at a positive electrode. Hydrated anions stand at the outer Helmholtz plane, one anion without its shell touches the metal at the inner Helmholtz plane, and beyond lies the diffuse layer, where anions outnumber cations. Right: computed potentials for 100 mV and a 1:1 electrolyte at 0.01 mol/L. In the Helmholtz model the potential is zero after 0.35 nm; in the Gouy-Chapman model it decays over several nanometres; in the Stern model it falls to 44 mV in the compact layer and the rest decays outside.](../../../figures/physical-chemistry/electrochemistry/double-layer-structure-and-potential.svg)

**Capacitance in series.** The potential drops add, $\psi_0 = (\psi_0-\psi_d)+\psi_d$. Without specific adsorption both regions see the same charge $\sigma$, so differentiating with respect to $\sigma$ gives

$$
\frac1C = \frac{1}{C_\mathrm H}+\frac{1}{C_\mathrm{GC}(\psi_d)}
$$

As for all capacitors in series, the smaller one dominates. In dilute solution near zero charge this is the diffuse layer, and the capacitance has a minimum at the potential of zero charge, which offers a way to locate it. In concentrated solution or far from zero charge the compact layer dominates, and $C$ levels off toward $C_\mathrm H$ instead of diverging.

![Differential capacitance against electrode potential for a 1:1 electrolyte with a compact layer of 0.20 F per square metre. Solid curves, Stern model: the minimum at zero charge is deep at 0.001 mol/L (0.05) and almost absent at 0.1 mol/L (0.16). The dashed Gouy-Chapman curve at 0.01 mol/L starts above 0.2 and rises steeply.](../../../figures/physical-chemistry/electrochemistry/double-layer-capacitance.svg)

## Worked example

An electrode is held at $\psi_0 = 100\unit{mV}$ in a $0.0100\unit{mol/L}$ solution of a 1:1 salt at $25\,^\circ\mathrm C$. The compact layer has $C_\mathrm H = 0.20\unit{F/m^2}$ and a thickness of $0.35\unit{nm}$.

1. *Debye length*: $0.304/\sqrt{0.0100} = 3.04\unit{nm}$.
2. *Diffuse layer*: the Grahame prefactor is $0.117\sqrt{0.0100} = 0.0117\unit{C/m^2}$.
3. *Balance*: $\psi_d$ must satisfy $\psi_d+\sigma/C_\mathrm H = 100\unit{mV}$ with $\sigma = 0.0117\sinh(\psi_d/51.4\unit{mV})$. Trial values lead to $\psi_d = 43.8\unit{mV}$ and $\sigma = 0.0112\unit{C/m^2}$. Check: $43.8+0.0112/0.20\times1000 = 100\unit{mV}$.
4. *Field in the compact layer*: $(0.100-0.0438)\unit{V}/(0.35\unit{nm}) = 1.6\times10^8\unit{V/m}$, about fifty times the field at which air breaks down.

The charge is one elementary charge for every $14\unit{nm^2}$, a small fraction of a charge per surface atom. A Gouy-Chapman calculation without the compact layer would give $0.040\unit{C/m^2}$, almost four times too much.

## Particles and the zeta potential

Around a colloidal particle much larger than the Debye length the surface is nearly flat, and the same equations apply. When the particle moves, a thin film of liquid goes with it, and the potential at the *slipping plane* where the liquid begins to shear is the **zeta potential**. It is obtained from the speed of the particle in an electric field (electrophoresis). It is usually lower in magnitude than the surface potential, since part of the charge moves with the particle.

Salt compresses the diffuse layer. Between $0.001$ and $0.1\unit{mol/L}$ the Debye length shrinks from $9.6$ to $0.96\unit{nm}$; particles can then come close enough for attraction to win, and [colloids](../../condensed-matter-physics/soft-matter/colloids.md) coagulate.

## Common mistakes and limits

- **Placing all the voltage of a cell in the solution.** Without current the bulk of the solution is at a uniform potential; the changes are at the interfaces.
- **Treating $1/\kappa$ as the end of the layer.** For small potentials 37% of the potential remains at that distance.
- **Adding capacitances in parallel.** The two regions are in series: their reciprocals add.
- **Confusing charging current with reaction current.** Changing the potential makes a current flow to charge the layer, even if no substance reacts.
- **Asking too much of the models.** Even Stern's ions in the diffuse layer are points in a uniform solvent. Real capacitance curves depend on the metal, on specific adsorption and on the structure of water near the surface.

## Connections

The diffuse layer is the plane version of the ionic atmosphere of [Debye-Hückel theory](debye-huckel-theory.md). In *electrode kinetics* the voltage across the compact layer changes the barrier of electron transfer. In *voltammetry* the charging current is the background to be subtracted.
