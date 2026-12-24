---
id: electromagnetism/electric-current/ohms-law
title: Ohm's law
summary: The linear relation between current density and electric field in conducting materials.
prerequisites: [electromagnetism/electric-current/current-density]
tags: [electromagnetism, electric-current, conductivity, resistance, constitutive-relations]
aliases: [legge di Ohm, legge di Ohm microscopica, legge di Ohm in forma locale]
references:
  - title: Ohm's law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ohm%27s_law
    license: CC-BY-SA-4.0
    note: Checked Ohm's 1827 book, the vector form and its credit to Kirchhoff, the empirical status, the diode as a non-ohmic case, and the role of temperature.
  - title: Electrical resistivity and conductivity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electrical_resistivity_and_conductivity
    license: CC-BY-SA-4.0
    note: Checked the resistivities of copper and iron at 20 degrees Celsius, the range from metals to glass, and the tensor form for anisotropic materials.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Push on something and see how it responds. In a conductor the push is an electric field and the response is a flow of charge. For a remarkable range of materials the response is simply proportional to the push: double the field and the current density doubles. That proportionality is Ohm's law. It isn't a law of nature on the same footing as charge conservation. It describes how materials behave, and some do not obey it. But where it holds, it turns the physics of conduction into linear equations, and with them the whole theory of resistive circuits.

Schoolbooks write it as $V=RI$. That form belongs to a particular object, with a length and a thickness. The form used here, $\vec J=\sigma\vec E$, belongs to the material and holds point by point; the familiar one follows from it.

## The local law

Let $\vec E$ be the [electric field](../electrostatics-in-vacuum/electric-field.md) inside a conductor (in $\mathrm{V/m}$) and $\vec J$ the [current density](current-density.md) (in $\mathrm{A/m^2}$). Ohm's law states

$$
\vec J=\sigma\vec E,
$$

where $\sigma$, the **conductivity**, depends on the material and its temperature but not on $\vec E$. Its inverse $\rho=1/\sigma$ is the **resistivity**, so that $\vec E=\rho\vec J$. (By custom the letter $\rho$ also stands for charge density; the context tells them apart.)

The unit of $\rho$ is $\mathrm{(V/m)/(A/m^2)=V\,m/A=\Omega\,m}$, with the **ohm** $1\unit{\Omega}=1\unit{V/A}$. The unit of $\sigma$ is $\mathrm{S/m}$, where the siemens is $1\unit{S}=1\unit{\Omega^{-1}}$. At $20\,^\circ\mathrm{C}$ copper has $\rho=1.68\times10^{-8}\unit{\Omega\,m}$, iron $9.70\times10^{-8}\unit{\Omega\,m}$ and glass between $10^{11}$ and $10^{15}\unit{\Omega\,m}$. Few material properties span so wide a range.

## Why proportionality is the natural first guess

Suppose only that $\vec J$ at a point is a smooth function of $\vec E$ at that point, and expand it in powers of the field:

$$
J_i=J_i(0)+\sum_j\sigma_{ij}E_j+\text{terms of second order in }E .
$$

With no field a uniform material at rest in equilibrium carries no current, so $J_i(0)=0$. For weak enough fields the higher terms are negligible, and $J_i=\sum_j\sigma_{ij}E_j$ remains. If the material has no preferred direction, $\vec J$ can only point along $\vec E$, since any other direction would have to be singled out by something. Then $\sigma_{ij}$ reduces to one number and $\vec J=\sigma\vec E$. In a crystal such as graphite, which conducts better along some directions than others, the table $\sigma_{ij}$ (a tensor) is needed, and $\vec J$ need not be parallel to $\vec E$.

This argument explains the form of the law, but not how large $\sigma$ is or how weak "weak" must be. In metals the linear regime holds for all ordinary fields. The reason is that the drift given to the electrons by the field, a fraction of a millimetre per second, is minute next to their random speeds of about $10^{6}\unit{m/s}$, so the field hardly disturbs the motion that sets the resistance.

One feature deserves notice. A constant force in empty space produces constant acceleration, whereas here a constant field produces a constant *velocity* of drift. Something must balance the electric force. It is the momentum the carriers lose in collisions, much as [drag](../../mechanics/newtonian-dynamics/drag-forces.md) balances the weight of a body falling at terminal velocity.

## From the local law to resistance

Take a uniform wire of length $\ell$ and cross-section $A$ that carries a steady current $I$. The current density is uniform along the wire, $J=I/A$, so the field is $E=J/\sigma$, directed along the wire. The **voltage** between the ends, the work per unit charge done by the field on a charge carried from one end to the other, is

$$
V=\int\vec E\cdot\dd\vec\ell=E\ell=\frac{J}{\sigma}\,\ell=\frac{\ell}{\sigma A}\,I .
$$

The factor in front of $I$ depends only on the object. It is its **resistance**:

$$
V=RI,\qquad R=\frac{\ell}{\sigma A}=\frac{\rho\ell}{A}.
$$

For a body of any shape with two contacts, the steady equations $\nabla\cdot\vec J=0$, $\vec J=\sigma\vec E$ are linear. Doubling $\vec E$ everywhere doubles $\vec J$ everywhere, and so doubles both $V$ and $I$. The ratio $R=V/I$ is therefore still a constant, though its value requires solving for the field.

![Left: current against voltage. For the two resistors it is a straight line through the origin, steeper for the smaller resistance; for a diode (dotted) it is strongly curved, so no single resistance describes it. Right: potential along a metre of copper joined to a metre of iron, both of cross-section 1.5 square millimetres and carrying 10 A. The current density is the same in both, so the field, which is the slope, is larger in the poorer conductor.](../../../figures/electromagnetism/electric-current/ohmic-lines-and-series-wire.svg)

## Worked example: a household cable

A copper wire of length $10\unit{m}$ and cross-section $1.5\unit{mm^2}$ carries $10\unit{A}$. The current density is $6.67\times10^{6}\unit{A/m^2}$, so

$$
E=\rho J=1.68\times10^{-8}\times6.67\times10^{6}\unit{V/m}=0.112\unit{V/m}.
$$

The voltage along the wire is $V=E\ell=1.1\unit{V}$ and its resistance $R=V/I=0.11\unit{\Omega}$. A field of a tenth of a volt per metre is enough to drive a large current, because the metal holds so many carriers.

Now join one metre of this wire to one metre of iron wire of the same section. The current is the same, and so is $J$. The field is $0.11\unit{V/m}$ in the copper and $\rho_\text{Fe}J=0.65\unit{V/m}$ in the iron. About $85\%$ of the total voltage of $0.76\unit{V}$ drops along the iron, as on the right of the figure.

## Worked example: current spreading into the ground

A metal hemisphere of radius $a=0.50\unit{m}$ is buried flush with the ground and feeds $I=10\unit{A}$ into soil of conductivity $\sigma$, taken here as $0.010\unit{S/m}$. The current spreads evenly over hemispheres of area $2\pi r^2$, so

$$
J(r)=\frac{I}{2\pi r^2},\qquad E(r)=\frac{I}{2\pi\sigma r^2}.
$$

The voltage between the electrode and distant ground is

$$
V=\int_a^\infty\frac{I}{2\pi\sigma r^2}\,\dd r=\frac{I}{2\pi\sigma a},\qquad R=\frac{1}{2\pi\sigma a}=32\unit{\Omega}.
$$

Although the soil extends for ever, the resistance is finite: far away the current has so much area available that it meets almost no resistance. Close to the electrode the potential falls steeply. Between $r=0.50\unit{m}$ and $r=1.0\unit{m}$ it is $\frac{I}{2\pi\sigma}\left(\frac1{0.50\unit{m}}-\frac1{1.0\unit{m}}\right)=159\unit{V}$.

## Checks and limiting cases

**Dimensions.** $\rho\ell/A$ has units $\mathrm{\Omega\,m\cdot m/m^2=\Omega}$, and $1/(2\pi\sigma a)$ has units $\mathrm{1/((S/m)\,m)=\Omega}$.

**Series and parallel.** Doubling $\ell$ doubles $R$, as for two equal wires end to end. Doubling $A$ halves it, as for two wires side by side.

**Perfect conductor.** As $\sigma\to\infty$ with $J$ finite, $E=J/\sigma\to0$. This is why connecting wires in circuit diagrams are drawn as lines of constant potential. **Perfect insulator.** As $\sigma\to0$, $J\to0$ for any finite field.

**No current.** If $\vec J=0$, then $\vec E=0$ inside the conductor, the result known from electrostatics.

## What keeps a current going

In electrostatics the circulation $\oint\vec E\cdot\dd\vec\ell$ round any closed path is zero. Around a closed circuit of resistive wire, however, $\vec E=\vec J/\sigma$ always points along the current, so its circulation would be positive. An electrostatic field alone cannot drive a steady current round a loop. Somewhere another agent must push charges against the field: the chemistry of a battery, or a changing magnetic flux. If $\vec f$ is its force per unit charge, the law becomes $\vec J=\sigma(\vec E+\vec f)$, with $\vec E$ the electrostatic field, and the circulation of $\vec f$ is the **electromotive force** of the source.

## Common mistakes

- **Taking $V=RI$ as the definition of an ohmic material.** The ratio $V/I$ can be formed for any device. Ohm's law says that this ratio does not depend on $V$. For a diode it does.
- **Applying electrostatics inside a wire with a current.** "The field in a conductor is zero" holds only at equilibrium.
- **Ignoring temperature.** A filament heats up as the current grows and its resistivity rises, so its measured characteristic bends, although at each fixed temperature the metal is ohmic.
- **Thinking the wire with the larger field carries more current.** In series $J$ is common and $E$ adapts. In parallel, between the same two ends, $E$ is common and $J$ adapts.

The law also fails in very strong fields, where insulators break down, and in superconductors, where a current flows with no field. If the conductor moves through a magnetic field, the magnetic part of the *Lorentz force* has to be added to $\vec E$.

Georg Ohm published his results in 1827, from measurements on wires of different lengths, thicknesses and metals; the vector form is credited to Kirchhoff.

## Connections

Ohm's law closes the description begun with [current density](current-density.md): conservation says how $\vec J$ is arranged, and this law links it to the field. *Resistivity* looks at how $\rho$ varies between materials and with temperature, *Joule heating* at the energy delivered, $\vec J\cdot\vec E$ per unit volume, and the *Drude model* derives $\sigma$ from the motion of electrons. *Kirchhoff's laws* apply $V=RI$ to networks, and *waves in conductors* uses $\vec J=\sigma\vec E$ to find how far light enters a metal.
