---
id: electromagnetism/electric-current/current-density
title: Current density
summary: The vector field describing charge flow per unit area, with the continuity equation expressing charge conservation.
prerequisites: [electromagnetism/electrostatics-in-vacuum/electric-field]
tags: [electromagnetism, electric-current, drift-velocity, continuity-equation, conservation-laws]
aliases: [densità di corrente, densità di corrente elettrica]
references:
  - title: Drift velocity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Drift_velocity
    license: CC-BY-SA-4.0
    note: Checked J = n q v, the density and molar mass of copper, its carrier density of about 8.5e28 per cubic metre, the 23 micrometre per second example and the Fermi speed.
  - title: Continuity equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Continuity_equation
    license: CC-BY-SA-4.0
    note: Checked the integral and differential forms, the sign convention, and local charge conservation as a consequence of Maxwell's equations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An ammeter gives one number for a whole wire: so many amperes. That is enough for a circuit diagram, but it hides where in the wire the charge flows, how fast it moves, and what happens where the wire narrows, bends or spreads into a wide plate. Current density answers those questions. It is a vector attached to every point of space: its direction is the direction in which charge is flowing there, and its size says how much charge crosses each square metre per second. It stands to the current in a wire as the velocity field of a river stands to the total flow under a bridge.

With this local description, the fact that charge is never created or destroyed becomes an equation that holds at every point, the continuity equation.

## Current and current density

The **electric current** through a surface is the net charge that crosses it per unit time,

$$
I=\frac{\dd Q}{\dd t},
$$

measured in amperes, $1\unit{A}=1\unit{C/s}$. It is a scalar with a sign, and the sign depends on which way across the surface is counted as positive.

The **current density** $\vec J(\vec r,t)$ is the vector field whose flux gives the current. Through a small surface element of area $\dd A$ with unit normal $\vers n$ the current is $\dd I=\vec J\cdot\vers n\,\dd A$, and through a finite surface $S$

$$
I=\int_S\vec J\cdot\vers n\,\dd A .
$$

Its unit is $\mathrm{A/m^2}$. Only the component of $\vec J$ along the normal counts: charge that slides parallel to a surface does not cross it. If $\vec J$ is uniform and perpendicular to a flat cross-section of area $A$, the integral reduces to $I=JA$.

## From moving carriers to J

Suppose the current is carried by identical particles of charge $q$, with $n$ of them per unit volume. They move about at random, but on average they advance with the **drift velocity** $\vec v_\text{d}$. How much charge crosses $\dd A$ in a time $\dd t$?

A carrier that moves with $\vec v_\text{d}$ covers the displacement $\vec v_\text{d}\,\dd t$. The carriers that cross $\dd A$ during $\dd t$ are therefore those that start inside the slanted prism with base $\dd A$ and side $\vec v_\text{d}\,\dd t$, shown on the left of the figure. If $\theta$ is the angle between $\vec v_\text{d}$ and $\vers n$, the height of the prism is $v_\text{d}\,\dd t\cos\theta$, so its volume is

$$
\dd A\,v_\text{d}\,\dd t\cos\theta=\vec v_\text{d}\cdot\vers n\,\dd A\,\dd t .
$$

It contains $n$ carriers per unit volume, each with charge $q$. The charge that crosses is

$$
\dd Q=nq\,\vec v_\text{d}\cdot\vers n\,\dd A\,\dd t .
$$

Dividing by $\dd t$ gives $\dd I=(nq\,\vec v_\text{d})\cdot\vers n\,\dd A$. Comparing with the definition, for every orientation of $\vers n$,

$$
\vec J=nq\,\vec v_\text{d}.
$$

With several kinds of carrier, such as the positive and negative ions of salt water, the contributions add: $\vec J=\sum_k n_kq_k\vec v_k$. For a single species the product $nq$ is the charge density $\rho$ of the moving charge, so $\vec J=\rho\,\vec v_\text{d}$.

The sign of $q$ matters. Electrons have $q=-e$, so $\vec J=-ne\,\vec v_\text{d}$ points opposite to their drift. Negative charge moving left and positive charge moving right give the same direction of $\vec J$.

![Left: the carriers that cross the tilted surface dA during dt are those in the shaded prism, whose slanted side is the drift displacement. Right: flow lines in a round conductor that narrows to half its diameter. The same current passes through every section, so where the area is four times smaller the current density is four times larger.](../../../figures/electromagnetism/electric-current/drift-and-narrowing-wire.svg)

## Charge conservation as a local law

The page on [electric charge](../electrostatics-in-vacuum/electric-charge.md) derives the continuity equation from local conservation. Here is the argument again in brief, because $\vec J$ is what makes it possible. In a fixed volume $V$ bounded by a closed surface $S$ with outward normal, the charge can change only by crossing $S$:

$$
\frac{\dd}{\dd t}\int_V\rho\,\dd V=-\oint_S\vec J\cdot\vers n\,\dd A .
$$

Here $\rho$ is the total charge density, fixed charges included. The [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) turns the right-hand side into $-\int_V\nabla\cdot\vec J\,\dd V$, and since $V$ is arbitrary,

$$
\frac{\partial\rho}{\partial t}+\nabla\cdot\vec J=0 .
$$

Where $\vec J$ [diverges](../../geometry/vector-and-tensor-calculus/divergence.md), more charge leaves than arrives, and the charge density falls.

**Steady currents.** A current is steady when nothing depends on time. Then $\partial\rho/\partial t=0$ and

$$
\nabla\cdot\vec J=0,\qquad \oint_S\vec J\cdot\vers n\,\dd A=0 .
$$

Apply the second form to a piece of wire closed off by two cross-sections. No current leaves through the sides, so what enters at one end leaves at the other: $I$ is the same through every section, however the wire bends or narrows. Where the section shrinks from $A_1$ to $A_2$, the average current density grows by $A_1/A_2$, as on the right of the figure. Applied to a point where several wires meet, the same statement says that the currents entering add up to the currents leaving, which is Kirchhoff's current law.

## Worked example: how fast do electrons drift?

A copper wire of cross-section $1.5\unit{mm^2}$ carries $10\unit{A}$. The current density is

$$
J=\frac{10\unit{A}}{1.5\times10^{-6}\unit{m^2}}=6.7\times10^{6}\unit{A/m^2}.
$$

Copper has density $8.94\times10^{3}\unit{kg/m^3}$ and molar mass $63.55\unit{g/mol}$, and gives about one conduction electron per atom, so

$$
n=\frac{8.94\times10^{6}\unit{g/m^3}}{63.55\unit{g/mol}}\times6.022\times10^{23}\unit{mol^{-1}}=8.47\times10^{28}\unit{m^{-3}} .
$$

The drift speed is

$$
v_\text{d}=\frac{J}{ne}=\frac{6.67\times10^{6}}{8.47\times10^{28}\times1.602\times10^{-19}}\unit{m/s}=4.9\times10^{-4}\unit{m/s},
$$

about half a millimetre per second. An electron needs some 34 minutes to advance one metre. Its random motion is far faster, about $1.6\times10^{6}\unit{m/s}$, but averages to zero and carries no net current. The lamp still lights at once, because the electric field that sets all the electrons drifting spreads along the circuit at a speed comparable to that of light; nobody waits for electrons to arrive from the switch.

## Worked example: a current that is not uniform

A beam of radius $a=2.0\unit{mm}$ has current density $J(r)=J_0\left(1-r^2/a^2\right)$ along its axis, largest at the centre and zero at the edge. The total current follows by adding rings of area $2\pi r\,\dd r$:

$$
I=\int_0^aJ_0\left(1-\frac{r^2}{a^2}\right)2\pi r\,\dd r=2\pi J_0\left(\frac{a^2}{2}-\frac{a^2}{4}\right)=\frac{\pi a^2J_0}{2}.
$$

For $I=1.0\unit{mA}$ the peak is $J_0=2I/(\pi a^2)=159\unit{A/m^2}$, twice the average $I/(\pi a^2)=80\unit{A/m^2}$. Dividing current by area gives only an average; the local value may be quite different.

## Checks

**Dimensions.** In $\vec J=nq\,\vec v_\text{d}$ the units are $\mathrm{m^{-3}\cdot C\cdot m/s}=\mathrm{C/(m^2\,s)}=\mathrm{A/m^2}$, as they should be.

**Continuity in a solvable case.** Let a ball of radius $a$ have uniform charge density $\rho(t)$ that drains outwards. By symmetry $\vec J=J(r)\,\vers r$, and conservation for a sphere of radius $r<a$ gives $4\pi r^2J=-\tfrac43\pi r^3\,\dot\rho$, so $\vec J=-\tfrac13\dot\rho\,\vec r$. Since $\nabla\cdot\vec r=3$, its divergence is $-\dot\rho$, and the continuity equation is satisfied. If $\dot\rho=0$, the current vanishes.

**Zero drift.** If $\vec v_\text{d}=0$ there is no current, even though the carriers may still move at random at great speed.

## Common mistakes

- **Calling current a vector.** $I$ is a flux, a signed scalar. The arrow on a circuit diagram fixes the sign convention; the vector is $\vec J$.
- **Assuming a current means a net charge.** A copper wire with a current is very nearly neutral: the moving electrons are balanced by the ions at rest. The density of moving charge $nq$ enters $\vec J$, while the total $\rho$ enters the continuity equation.
- **Thinking current is used up.** In a steady state the same current leaves a lamp as enters it. What the lamp takes is energy.
- **Using $I=JA$ without looking.** It needs a uniform $\vec J$ normal to the section. Rapidly alternating currents, for instance, crowd towards the surface of a wire.

There is also a limit of scale. $\vec J$ is an average over volumes that hold many carriers and yet are small compared with the conductor. In a channel a few atoms wide, a smooth current density is no longer a safe description.

## Connections

This page builds on [electric charge](../electrostatics-in-vacuum/electric-charge.md) and on the [electric field](../electrostatics-in-vacuum/electric-field.md), which is what drives the drift. *Ohm's law* says how large $\vec J$ is for a given field in a material, and *Joule heating* gives the power it delivers. Steady currents, with $\nabla\cdot\vec J=0$, are the sources of the magnetic field in the *Biot-Savart law* and *Ampere's law*. When charge does pile up, the continuity equation shows that Ampere's law is incomplete and leads to the *displacement current*.
