---
id: electromagnetism/induction/self-and-mutual-inductance
title: Self-inductance and mutual inductance
summary: Coefficients linking the flux through a circuit to the currents in itself and in other circuits.
prerequisites:
- electromagnetism/induction/faradays-law
tags: [electromagnetism, induction, inductance, magnetic-flux, solenoid, coupled-circuits]
aliases: [autoinduzione e mutua induzione, coefficiente di autoinduzione, coefficiente di mutua induzione]
references:
- title: Inductance
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Inductance
  license: CC-BY-SA-4.0
  note: Checked definitions of L and M, Neumann's formula as a double integral over both wires, symmetry of M, range of the coupling coefficient, long-solenoid model, the henry and sign conventions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Switch off the current in a large coil and a spark jumps across the switch. Bring a phone near a charging pad and its battery fills, with no metal contact. Both effects are Faraday's law at work in circuits whose magnetic field is made by their own currents. A current produces a field, the field produces a flux through the circuit, and when the current changes the flux changes and an electromotive force appears.

Inductance is the number that summarises this chain. It answers the question: how much flux do I get for each ampere? If the flux is through the same circuit that carries the current, the number is the *self-inductance*; if it is through another circuit, the *mutual inductance*. All the geometry of the coils is packed into these numbers, so that a circuit can be analysed without computing a magnetic field again.

A useful picture is inertia. A coil opposes changes of its current as a mass opposes changes of its velocity: a steady current costs it nothing, a rapid change demands a large voltage.

## Definitions

Take two circuits carrying currents $I_1$ and $I_2$, with no magnetic materials around. The magnetic field $\vec B$ of a current is proportional to the current (this is the *Biot-Savart law*), and the fields of different currents add. The flux through each circuit is therefore a linear combination of the two currents:

$$
\begin{aligned}
\Phi_1 &= L_1I_1 + M_{12}I_2\\
\Phi_2 &= M_{21}I_1 + L_2I_2
\end{aligned}
$$

Here $\Phi_1$ and $\Phi_2$ are the total magnetic fluxes linked with each circuit, in webers. For a coil of $N$ turns the flux is counted once for each turn, so $\Phi = N\Phi_\text{turn}$ if every turn receives the same flux. The coefficients $L_1$, $L_2$ are the **self-inductances** and $M_{12}$, $M_{21}$ the **mutual inductances**. Their unit is the **henry**:

$$
1\unit H = 1\unit{Wb/A} = 1\unit{V\,s/A} = 1\unit{\Omega\,s}
$$

Choose for each circuit a positive direction of travel. It fixes the sign of the current, and through the right-hand rule the sign of the flux. With this rule $L$ is always positive, because a current gives a positive flux through its own circuit. $M$ can have either sign: reversing the positive direction in one of the circuits changes it.

If the circuits are rigid and fixed, the coefficients are constant, and [Faraday's law](faradays-law.md) $\mathcal E = -\dd\Phi/\dd t$ gives the induced electromotive forces:

$$
\mathcal E_1 = -L_1\frac{\dd I_1}{\dd t} - M_{12}\frac{\dd I_2}{\dd t},\qquad
\mathcal E_2 = -M_{21}\frac{\dd I_1}{\dd t} - L_2\frac{\dd I_2}{\dd t}
$$

One henry is thus the inductance in which a current changing by one ampere per second induces one volt. The minus sign is Lenz's law: when $I_1$ grows, its self-induced electromotive force pushes against the growth. In circuit diagrams one normally uses the voltage *drop* across a coil in the direction of the current, which is $V = +L\,\dd I/\dd t$.

## Why the two mutual inductances are equal

There is no obvious reason why the flux of a small coil through a large one should have anything to do with the reverse, yet $M_{12} = M_{21}$ always. The proof computes $M_{21}$ for two thin wires forming closed curves $C_1$ and $C_2$.

**Step 1.** By the Biot-Savart law, the field of circuit 1 at a point $\vec r$ is

$$
\vec B(\vec r) = \frac{\mu_0I_1}{4\pi}\oint_{C_1}\frac{\dd\vec\ell_1\times(\vec r - \vec r_1)}{|\vec r - \vec r_1|^3}
$$

where $\mu_0 \approx 4\pi\times10^{-7}\unit{H/m}$ is the vacuum permeability.

**Step 2.** This field is the [curl](../../geometry/vector-and-tensor-calculus/curl.md) of another vector field, the *magnetic vector potential*

$$
\vec A(\vec r) = \frac{\mu_0I_1}{4\pi}\oint_{C_1}\frac{\dd\vec\ell_1}{|\vec r - \vec r_1|}
$$

To see it, take the curl with respect to $\vec r$. Since $\dd\vec\ell_1$ does not depend on $\vec r$, $\nabla\times(\dd\vec\ell_1/s) = \nabla(1/s)\times\dd\vec\ell_1$, with $\vec s = \vec r - \vec r_1$. And $\nabla(1/s) = -\vec s/s^3$, so the result is $-\vec s\times\dd\vec\ell_1/s^3 = \dd\vec\ell_1\times\vec s/s^3$, the integrand of step 1.

**Step 3.** The flux through circuit 2 is, by [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md),

$$
\Phi_2 = \int_{S_2}(\nabla\times\vec A)\cdot\vers n\,\dd A = \oint_{C_2}\vec A\cdot\dd\vec\ell_2
$$

**Step 4.** Inserting $\vec A$ and dividing by $I_1$ gives **Neumann's formula**:

$$
M_{21} = \frac{\mu_0}{4\pi}\oint_{C_2}\oint_{C_1}\frac{\dd\vec\ell_1\cdot\dd\vec\ell_2}{|\vec r_2 - \vec r_1|}
$$

Exchanging the labels 1 and 2 leaves the right-hand side unchanged, so $M_{21} = M_{12} = M$. The formula also shows that $M$ depends only on shape, size and relative position. Dimensional check: the double integral is a length, and $\mu_0$ in $\mathrm{H/m}$ times a length is a henry.

![Left: a plane through the axis of two equal loops of radius 5 cm, 5 cm apart. The small circles are the cut wires; in loop 1 the current comes out of the page at the top (dot) and enters it at the bottom (cross). Solid field lines also thread loop 2, dashed ones miss it. Right: mutual inductance of the two loops against their distance, exact (solid) and with loop 1 treated as a magnetic dipole (dashed); the dot marks the arrangement on the left](../../../figures/electromagnetism/induction/coaxial-loops-mutual-inductance.svg)

## How large M can be

Not all the flux made by one circuit passes through the other, and this limits $M$. To drive the currents, external sources must work against the induced electromotive forces, at the rate $P = -\mathcal E_1I_1 - \mathcal E_2I_2$. Substituting,

$$
P = L_1I_1\dot I_1 + M(I_1\dot I_2 + I_2\dot I_1) + L_2I_2\dot I_2 = \frac{\dd}{\dd t}\left(\tfrac12L_1I_1^2 + MI_1I_2 + \tfrac12L_2I_2^2\right)
$$

The bracket is the energy $W$ stored in the magnetic field, and it cannot be negative (the page on *magnetic energy* writes it as the integral of $B^2/2\mu_0$). Choose $I_2 = -MI_1/L_2$. Then $W = \tfrac12\left(L_1 - M^2/L_2\right)I_1^2 \ge 0$, which requires

$$
|M| \le \sqrt{L_1L_2},\qquad k = \frac{|M|}{\sqrt{L_1L_2}}\in[0, 1]
$$

The **coupling coefficient** $k$ is close to 1 for two windings on the same iron core and small for distant coils. For a single coil the same calculation gives $W = \tfrac12LI^2$.

## Worked examples

**A long solenoid.** A coil of $N$ turns, length $\ell$ and cross-section $S$ carries a current $I$. If $\ell$ is much larger than the radius, *Ampere's law* gives a uniform field $B = \mu_0NI/\ell$ inside. Each turn receives the flux $BS$ and there are $N$ turns, so $\Phi = NBS = \mu_0N^2SI/\ell$ and

$$
L = \frac{\mu_0N^2S}{\ell}
$$

The number of turns appears squared: once because more turns make a stronger field, once because more turns collect it. Take $N = 500$, $\ell = 25\unit{cm}$ and radius $2.0\unit{cm}$, so $S = 1.26\times10^{-3}\unit{m^2}$. Then $L = 1.58\unit{mH}$. The field weakens near the ends, which the formula ignores; summing the Neumann integral over the winding numerically gives $1.48\unit{mH}$, about $6\%$ less.

If a current of $2.0\unit A$ is brought steadily to zero in $10\unit{ms}$, the electromotive force is $1.58\times10^{-3}\times200 = 0.32\unit V$. If a switch interrupts it in $10\unit{\mu s}$, a thousand times faster, the same coil produces about $320\unit V$. The faster the break, the higher the voltage: that is where the spark comes from.

**A second winding.** Wrap $N_2 = 50$ turns closely around the whole solenoid. Each receives the flux $BS$, so $M = \mu_0NN_2S/\ell = 0.158\unit{mH}$, and the slow switch-off induces $32\unit{mV}$ in it. In this ideal model $L_2 = \mu_0N_2^2S/\ell$, hence $M = \sqrt{L_1L_2}$ and $k = 1$. Computing $M$ the other way, from a current in the 50-turn winding, would give the same value, as it must.

**Two loops in air.** For the single loops of the figure, Neumann's integral evaluated numerically gives $M = 24.7\unit{nH}$. A current of amplitude $1\unit A$ at $1\unit{MHz}$ in one induces an amplitude $2\pi fMI_0 = 0.155\unit V$ in the other. This is the principle of wireless charging, and it shows why high frequencies and many turns are needed.

**Limiting case.** Far away, loop 1 acts as a dipole of moment $I_1\pi a^2$ whose field on the axis is $\mu_0I_1a^2/(2d^3)$, so for loops of radii $a$ and $b$, $M\to\mu_0\pi a^2b^2/(2d^3)$. The dashed curve shows how the exact result approaches it.

## Common mistakes and limits

- **Linking the electromotive force to the current.** It depends on how fast the current *changes*. A steady current, however large, induces nothing.
- **Forgetting that flux is counted per turn.** Leaving out one factor of $N$ gives an $L$ too small by the number of turns.
- **Thinking $L$ depends on the current.** In air it is pure geometry. With an iron core the flux is no longer proportional to $I$, and a constant $L$ is only an approximation for small currents.
- **Using Neumann's formula for a self-inductance of an ideally thin wire.** With $C_1 = C_2$ the denominator vanishes and the integral diverges. The finite thickness of the wire must be taken into account.
- **Moving circuits.** If the geometry changes, $L$ and $M$ vary in time and $\dd\Phi/\dd t$ has extra terms such as $I\,\dd L/\dd t$.

## Connections

This page applies [Faraday's law](faradays-law.md) to the flux made by the currents themselves. *Magnetic energy* starts from $\tfrac12LI^2$ and turns it into an energy density of the field. *RC and RL circuits* use $V = L\,\dd I/\dd t$ to find how a current grows and dies away, and *RLC circuits* combine it with a capacitor to obtain oscillations. The mutual inductance is the working principle of the transformer.
