---
id: electromagnetism/maxwells-equations/displacement-current
title: Displacement current
summary: A time-varying electric field acts as a source of magnetic field, restoring consistency with charge conservation.
prerequisites: [electromagnetism/magnetostatics/amperes-law, electromagnetism/induction/faradays-law, electromagnetism/electrostatics-in-vacuum/gauss-law]
tags: [electromagnetism, displacement-current, charge-conservation, ampere-maxwell-law, capacitors]
aliases: [corrente di spostamento, legge di Ampère-Maxwell]
references:
  - title: Displacement current
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Displacement_current
    license: CC-BY-SA-4.0
    note: Checked the capacitor argument, the conflict of Ampere's law with the continuity equation, the part due to polarization, and Maxwell's papers of 1861 and 1865 with the debate on his motives.
  - title: Maxwell's equations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Maxwell%27s_equations
    license: CC-BY-SA-4.0
    note: Checked that in the Ampere-Maxwell law both electric current and displacement current accompany a magnetic field round any enclosing curve.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Connect a capacitor to a battery. While it charges, a current flows in the wire on one side and in the wire on the other, and a compass needle near either wire feels a magnetic field. In the gap between the plates no charge moves at all. Does the magnetic field stop there too?

It does not. Something else is happening in the gap: the electric field between the plates is growing. Maxwell's proposal was that a changing electric field is accompanied by a magnetic field, just as a current is. The rate of change of the electric field, multiplied by $\varepsilon_0$, takes over exactly where the current leaves off. He called it the displacement current. Nothing is displaced in empty space, and the name is a relic of his mechanical picture of the vacuum. What survives is a term in an equation, without which the equations would contradict the conservation of charge and would not allow light.

## What is wrong with Ampere's law

[Ampere's law](../magnetostatics/amperes-law.md) for steady currents says that for any surface $S$ with edge $C$

$$
\oint_C\vec B\cdot\dd\vec\ell = \mu_0\int_S\vec J\cdot\vers n\,\dd A
$$

**A contradiction in a picture.** Draw a loop $C$ round the wire of the charging capacitor, as on the left of the figure. The flat surface $S_1$ is crossed by the wire, so the right-hand side is $\mu_0I$. The bag $S_2$ has the same edge but passes between the plates, where $\vec J = 0$, so the right-hand side is zero. The left-hand side is one number. It cannot be both.

**The same contradiction in an equation.** The local form is $\nabla\times\vec B = \mu_0\vec J$. The [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) of a curl is always zero, so the law requires $\nabla\cdot\vec J = 0$ everywhere, always. But conservation of [charge](../electrostatics-in-vacuum/electric-charge.md) requires

$$
\nabla\cdot\vec J = -\frac{\partial\rho}{\partial t}
$$

The two agree only if $\rho$ does not change in time. On the plates of the capacitor it does.

![Left: a charging capacitor. The loop C is the edge of the flat surface S1, crossed by the current in the wire, and of the bag S2, crossed only by the growing electric field. Right: magnetic field against the distance from the axis. Between the plates (solid) it rises in proportion to r and beyond the edge of the plates falls as 1/r, joining the field round the thin wire far from the plates (dashed)](../../../figures/electromagnetism/maxwells-equations/capacitor-surfaces-and-field.svg)

## The missing term

Look for a term $\vec X$ to be added to $\vec J$ so that the sum has no divergence. Two facts are enough.

**Step 1.** [Gauss's law](../electrostatics-in-vacuum/gauss-law.md), $\rho = \varepsilon_0\nabla\cdot\vec E$, holds also when things change. Differentiate it with respect to time, exchanging the order of the derivatives:

$$
\frac{\partial\rho}{\partial t} = \nabla\cdot\left(\varepsilon_0\frac{\partial\vec E}{\partial t}\right)
$$

**Step 2.** Put this into the continuity equation:

$$
\nabla\cdot\vec J + \frac{\partial\rho}{\partial t} = \nabla\cdot\left(\vec J + \varepsilon_0\frac{\partial\vec E}{\partial t}\right) = 0
$$

The combination in brackets never has a divergence, whatever the charges do. So the simplest repair is to put it in the place of $\vec J$:

$$
\nabla\times\vec B = \mu_0\left(\vec J + \varepsilon_0\frac{\partial\vec E}{\partial t}\right)
$$

This is the **Ampere-Maxwell law**. The quantity

$$
\vec J_\text{d} = \varepsilon_0\frac{\partial\vec E}{\partial t}
$$

is the **displacement current density**, in $\mathrm{A/m^2}$. Integrated over a surface and combined with [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md), the law reads

$$
\oint_C\vec B\cdot\dd\vec\ell = \mu_0(I + I_\text{d}),\qquad I_\text{d} = \varepsilon_0\frac{\dd\Phi_E}{\dd t}
$$

where $I$ is the current through $S$ and $\Phi_E = \int_S\vec E\cdot\vers n\,\dd A$ is the electric flux through the same surface, at rest.

Is this a proof? Not entirely. Charge conservation fixes the divergence of the missing term, not the term itself: any field without divergence could have been added as well. The choice is the simplest one, and what confirms it is experiment, above all the existence of electromagnetic waves with the predicted speed.

## Any surface will do

Now the choice of surface no longer matters. Two surfaces with the same edge form together a closed surface, and the total flux of $\vec J + \vec J_\text{d}$ out of it is zero by the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md). What enters through one leaves through the other.

For the capacitor this can be checked directly. Let plates of area $A$ have charge $\pm Q$, with the field $E = Q/(\varepsilon_0A)$ confined between them. Then

$$
I_\text{d} = \varepsilon_0A\,\frac{\dd E}{\dd t} = \varepsilon_0A\,\frac{1}{\varepsilon_0A}\frac{\dd Q}{\dd t} = \frac{\dd Q}{\dd t} = I
$$

The displacement current through $S_2$ equals the current through $S_1$. For $S_1$ the electric flux is negligible, since the field is almost all in the gap. If the field spreads out at the edges, both surfaces catch some of it, and the general argument guarantees that the totals still agree.

## Worked example: the field inside a capacitor

Circular plates of radius $R = 5.0\unit{cm}$, a distance $d = 1.0\unit{mm}$ apart, are charged by a steady current $I = 10\unit{mA}$. Neglect the spreading of the field at the rim.

**How fast the field grows.**

$$
\frac{\dd E}{\dd t} = \frac{I}{\varepsilon_0\pi R^2} = \frac{0.010}{(8.854\times10^{-12})(7.854\times10^{-3})}\unit{V/(m\,s)} = 1.44\times10^{11}\unit{V/(m\,s)}
$$

The voltage across the gap rises by $1.44\times10^8$ volts per second, so it takes only $0.70\unit{\mu s}$ to reach $100\unit{V}$. The displacement current density is $I/\pi R^2 = 1.27\unit{A/m^2}$.

**The magnetic field.** By symmetry $\vec B$ runs in circles round the axis. A circle of radius $r < R$ in the gap encloses the fraction $r^2/R^2$ of the displacement current; for $r > R$ it encloses all of it:

$$
B = \frac{\mu_0I\,r}{2\pi R^2}\quad(r < R),\qquad B = \frac{\mu_0I}{2\pi r}\quad(r > R)
$$

At $r = 2.5\unit{cm}$ this is $20\unit{nT}$, at the rim it reaches its maximum of $40\unit{nT}$, and at $10\unit{cm}$ it is $20\unit{nT}$ again. These are the formulas for a thick [wire](../magnetostatics/amperes-law.md) of radius $R$ carrying the current $I$: magnetically, the gap behaves as if the wire had been made as wide as the plates. The direction is also the same. With $\vec E$ growing to the right, $\vec B$ circles as it would round a current to the right.

## Worked example: when the two terms cancel

A small charged ball loses its charge $Q(t)$ equally in all directions into a conducting medium around it, so that $\vec J$ is radial. Through a sphere of radius $r$ the outward current is $4\pi r^2J = -\dot Q$, where $Q$ is the charge still inside the sphere. The field is $E = Q/(4\pi\varepsilon_0r^2)$, so

$$
J_\text{d} = \varepsilon_0\frac{\partial E}{\partial t} = \frac{\dot Q}{4\pi r^2} = -J
$$

The sum is zero at every point, and so $\nabla\times\vec B = 0$: this current makes no magnetic field at all. Symmetry agrees, because a field unchanged by every rotation about the centre could only be radial, and a radial field would have a net flux through the sphere, which $\nabla\cdot\vec B = 0$ forbids. The old Ampere's law would have given a nonzero curl where symmetry allows no field.

## Checks and limiting cases

- **Dimensions.** $\varepsilon_0\,\partial E/\partial t$ has units $(\mathrm{C/(V\,m)})(\mathrm{V/(m\,s)}) = \mathrm{C/(m^2\,s)} = \mathrm{A/m^2}$, those of $\vec J$.
- **Steady state.** With $\partial\vec E/\partial t = 0$ Ampere's law returns.
- **Inside a metal.** For a field oscillating as $\cos\omega t$ in a conductor with $\vec J = \vec E/\rho_\text{r}$, where $\rho_\text{r}$ is the resistivity, the ratio of the amplitudes is $J_\text{d}/J = \omega\varepsilon_0\rho_\text{r}$. For copper, $\rho_\text{r} = 1.68\times10^{-8}\unit{\Omega\,m}$, this is $4.7\times10^{-17}$ at $50\unit{Hz}$ and $9\times10^{-10}$ at $1\unit{GHz}$. In wires the term is utterly negligible, which helps to explain why it was not found by experiments with circuits.
- **In empty space** $\vec J = 0$ and it is the only term left: $\nabla\times\vec B = \mu_0\varepsilon_0\,\partial\vec E/\partial t$.

## Common mistakes and limits

- **Imagining charges crossing the gap.** The displacement current in vacuum moves no charge and produces no heat. It is a rate of change of the field.
- **Looking at the field instead of its change.** A capacitor charged to a high voltage and left alone has a strong $\vec E$ and no displacement current. The largest value comes when $\vec E$ changes fastest.
- **Counting it twice.** Through $S_1$ one has the current, through $S_2$ the displacement current. The magnetic field is $\mu_0I/2\pi r$, not twice that.
- **Adding it to the Biot-Savart integral.** When currents change slowly, $\vec E$ is nearly a gradient and so is $\vec J_\text{d}$, which then adds nothing to that integral. The Biot-Savart law with the real currents alone, in the wires and in the plates, gives the right $\vec B$ in the gap too. The Ampere-Maxwell law relates the fields at one place and time; it need not be read as saying that one produces the other.
- **Taking $E$ and $B$ here as exact.** The changing $\vec B$ in turn induces an electric field, by [Faraday's law](../induction/faradays-law.md). The correction is negligible while the current changes little in the time light takes to cross the plates.
- **Forgetting matter.** In a dielectric, bound charges do shift, and their motion adds a genuine current to the vacuum term.

Maxwell introduced the idea in a paper published in parts in 1861 and 1862, arguing from an elastic medium rather than from charge conservation as here; historians still discuss his motives. In 1865 he used it to derive the wave equation.

## Connections

The displacement current completes [Ampere's law](../magnetostatics/amperes-law.md) as induction completes electrostatics: changing $\vec B$ goes with circulating $\vec E$, changing $\vec E$ with circulating $\vec B$. With both, the set of *Maxwell's equations* is complete, and fields can sustain each other far from any charge, as *electromagnetic plane waves*. The flow of energy into the charging capacitor is an instructive case of *Poynting's theorem*.
