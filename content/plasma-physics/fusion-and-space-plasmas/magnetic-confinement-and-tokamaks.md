---
id: plasma-physics/fusion-and-space-plasmas/magnetic-confinement-and-tokamaks
title: Magnetic confinement and tokamaks
summary: "Toroidal magnetic configurations that confine hot plasma, with the tokamak as the leading design."
prerequisites: [plasma-physics/fusion-and-space-plasmas/fusion-energy-conditions, plasma-physics/basic-concepts/guiding-center-drifts]
tags: [plasma-physics, nuclear-fusion, tokamak, magnetic-confinement, safety-factor, stellarator]
aliases: [confinamento magnetico, tokamak]
references:
  - title: "Tokamak"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tokamak"
    license: "CC-BY-SA-4.0"
    note: "Origin of the idea, T-3 results of 1968 and their check in 1969, JET records (16 MW, Q = 0.67, 69 MJ), ITER current of 15 MA, disruptions, density limit, stellarators."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Deuterium and tritium fuse usefully at temperatures above a hundred million kelvin. No solid can hold such a gas: contact would cool the plasma and damage the wall. But the particles of a plasma are charged, and a magnetic field bends charged particles into tight circles around its lines. Across the field, a deuteron at $10\unit{keV}$ in a field of $5\unit{T}$ strays only a few millimetres. **Magnetic confinement** uses the field as the wall of the vessel.

Along the field nothing holds the particles, so a straight tube of field leaks at its ends. The obvious remedy is to bend the tube into a ring, a **torus**, which has no ends. As the page on [guiding-centre drifts](../basic-concepts/guiding-center-drifts.md) shows, this alone fails: the curvature of the lines makes ions drift one way and electrons the other, and the electric field that results throws the plasma outwards. The remedy for *that* is to twist the lines, so that each one winds helically around the ring. How to produce the twist distinguishes one machine from another. The **tokamak** does it with a large electric current in the plasma itself.

## Pressure against magnetic field

In a steady plasma at rest, with one scalar pressure $p$ (in $\mathrm{Pa}$), the magnetic force on the current density $\vec J$ must balance the pressure gradient:

$$
\vec J\times\vec B=\nabla p .
$$

Take the scalar product with $\vec B$. The left side vanishes, because $\vec J\times\vec B$ is perpendicular to $\vec B$, so $\vec B\cdot\nabla p=0$: the pressure is constant along each field line. In a well-designed torus a line does not wander through the whole volume. It stays on a surface shaped like the skin of a doughnut, and these **magnetic surfaces** are nested one inside another. Temperature and density can then be high on the innermost surface and low on the outermost, with all the insulation in the direction *across* the surfaces.

The usual measure of how well the field is used is

$$
\beta=\frac{\langle p\rangle}{B^2/2\mu_0},
$$

the ratio of the average plasma pressure to the magnetic pressure. In conventional tokamaks it is typically a few per cent, because instabilities appear at higher values.

## The two fields and the safety factor

Call $R$ the distance from the vertical axis of the torus, $R_0$ the **major radius** (axis to centre of the tube) and $a$ the **minor radius** (of the tube). Positions in the cross-section, the *poloidal* section, are given by the distance $r$ from its centre and the angle $\theta$, measured from the outer side.

**Toroidal field.** External coils surround the tube like the rings of a curtain and carry in total the current $I_c$ through the central hole. Ampère's law on a circle of radius $R$ inside the tube gives $2\pi RB_\varphi=\mu_0I_c$, so

$$
B_\varphi=\frac{B_0R_0}{R}.
$$

The field is stronger on the inner side of the ring, and no arrangement of the coils can avoid this.

**Poloidal field.** A current $I$ in the plasma, flowing the long way round, makes a field $B_\theta$ the short way round. For a thin torus ($a\ll R_0$) with circular section, Ampère's law on a circle of radius $r$ enclosing the current $I(r)$ gives

$$
B_\theta=\frac{\mu_0I(r)}{2\pi r}.
$$

**The pitch.** Along a field line the displacements are proportional to the field components, $r\,\dd\theta/B_\theta=R\,\dd\varphi/B_\varphi$. The **safety factor** $q$ is the number of turns the long way for each turn the short way. For a thin torus,

$$
q(r)=\frac{\dd\varphi}{\dd\theta}=\frac{rB_\varphi}{R_0B_\theta}=\frac{2\pi r^2B_0}{\mu_0R_0I(r)} .
$$

The name comes from stability. A current-carrying column buckles into a helix, the *kink*, if a line at its edge completes a turn the short way within one turn the long way, $q(a)\le1$. Tokamaks work in practice with $q$ at the edge above 2, commonly around 3. For a given field and size this limits the current.

## Why the twist cures the drift

Follow an ion of mass $m$ and charge $e$ along a twisted line. Assume a thin torus, a constant parallel speed $v_\parallel$, and a vertical drift $v_d$ that is the same everywhere. In the poloidal section let $x$ point outwards and $z$ upwards from the centre of the surfaces.

Sliding along the line carries the ion round the section. One poloidal turn takes $q$ toroidal turns, a path of $2\pi qR_0$, so the angular velocity is $\omega=v_\parallel/(qR_0)$. Adding the drift,

$$
\dot x=-\omega z,\qquad\dot z=\omega x+v_d=\omega\left(x+\frac{v_d}{\omega}\right).
$$

Multiply the first equation by $x+v_d/\omega$ and the second by $z$, and add:

$$
\frac{\dd}{\dd t}\left[\left(x+\frac{v_d}\omega\right)^2+z^2\right]=0 .
$$

The orbit is a closed circle. It is merely displaced sideways, by $\Delta=v_d/\omega$. When most of the energy is in the parallel motion, $v_d=mv_\parallel^2/(eB_0R_0)$ and

$$
\Delta=\frac{mv_\parallel^2}{eB_0R_0}\,\frac{qR_0}{v_\parallel}=q\,\frac{mv_\parallel}{eB_0}=q\,r_L ,
$$

where $r_L$ is the Larmor radius calculated with $v_\parallel$. The drift that would have carried the ion out of the machine now costs a shift of a few Larmor radii. Without a twist, $q\to\infty$ and the shift diverges, as it must.

![Left: a field line with safety factor 3 winds three times the long way round the torus while going once the short way; it is dotted where it passes on the underside. Right: computed guiding-centre orbits of two ions that start from the same point (dot) in the cross-section, with a Larmor radius exaggerated to 1/75 of the major radius. The passing ion (solid) follows a circle displaced from the magnetic surface (dotted). The trapped ion (dashed) is reflected on its way to the inner side, where the field is stronger, and draws a banana](../../../figures/plasma-physics/fusion-and-space-plasmas/tokamak-field-line-and-orbits.svg)

**Trapped particles.** The parallel speed is not really constant. A line passes from the weak field outside to the strong field inside, and since $\mu=mv_\perp^2/(2B)$ is conserved, a particle with little parallel speed is reflected, as in a magnetic mirror. On a surface of radius $r$, with $\varepsilon=r/R_0$, the field ratio is $B_\text{min}/B_\text{max}=(1-\varepsilon)/(1+\varepsilon)$. If the velocities at the outer side are distributed isotropically, the trapped fraction there is

$$
f_t=\sqrt{1-\frac{B_\text{min}}{B_\text{max}}}=\sqrt{\frac{2\varepsilon}{1+\varepsilon}} .
$$

For $\varepsilon=0.16$ this is already $53\,\%$. The orbits of these particles look like bananas in the poloidal section. A typical parallel speed is $\sqrt\varepsilon\,v$, with $v$ the total speed, so the ion takes a time of order $qR_0/(\sqrt\varepsilon\,v)$ between reflections and drifts by about $q\,mv/(eB_0\sqrt\varepsilon)$, which is wider than the shift of a passing ion. Collisions make particles jump between orbits. The wider the orbits, the faster the plasma leaks.

## The machine

A tokamak has three sets of coils: the toroidal field coils; a central solenoid, whose changing flux induces the plasma current as in a transformer; and horizontal rings that shape the plasma and supply a vertical field, needed because a current ring tends to expand. The current heats the plasma through its resistance. That heating weakens as the temperature rises, since the resistivity falls as $T^{-3/2}$, so beams of fast neutral atoms and radio waves must supply the rest.

A transformer cannot ramp for ever. Long operation needs current driven by beams or waves, or the *bootstrap current*, which the pressure gradient drives by itself with the help of the trapped particles.

The concept came from Igor Tamm and Andrei Sakharov around 1950. In 1968 the Soviet T-3 machine reported electron temperatures of about $1\unit{keV}$, a British team confirmed them in 1969, and tokamaks spread through the world's laboratories.

## Worked example: an ITER-sized plasma

Take the design values $R_0=6.2\unit{m}$, $a=2.0\unit{m}$, $B_0=5.3\unit{T}$, $I=15\unit{MA}$.

- **Safety factor.** With a circular section $B_\theta(a)=1.5\unit{T}$ and $q(a)=aB_0/(R_0B_\theta)=(2.0\times5.3)/(6.2\times1.5)=1.14$, far too low. Stretching the section vertically by a factor $\kappa$ lengthens the way round, and multiplies $q$ by roughly $(1+\kappa^2)/2$. For $\kappa=1.7$ this gives $2.2$. The finite thickness of the torus and the triangular shape bring the real value to about 3. This is one reason why modern tokamaks are D-shaped.
- **Shift of the orbits.** A deuteron with $v_\parallel=\sqrt{k_BT/m}=6.9\times10^5\unit{m/s}$ at $10\unit{keV}$ has $r_L=2.7\unit{mm}$. With $q=2$ the shift is $5.5\unit{mm}$. Untwisted, a drift of $300\unit{m/s}$ would carry it $2\unit{m}$ in $6.6\unit{ms}$. An alpha particle of $3.5\unit{MeV}$ moving along the field has $r_L=5.1\unit{cm}$ (its charge is $2e$), and is shifted by $10\unit{cm}$: confining the alphas is one reason why a current of many megaamperes is needed.
- **Pressure.** For an average $n=10^{20}\unit{m^{-3}}$ and $T=9\unit{keV}$, $p=2nk_BT=0.29\unit{MPa}$, about three atmospheres. The magnetic pressure is $11.2\unit{MPa}$, so $\beta=2.6\,\%$.
- **Confinement time.** The volume is about $2\pi^2R_0a^2\kappa=830\unit{m^3}$ and the thermal energy $\tfrac32pV=360\unit{MJ}$. At $Q=10$ the heating is $50\unit{MW}$ from outside plus $100\unit{MW}$ from alphas. All losses together, radiation included, must then take $360/150=2.4\unit{s}$ to drain the plasma.

## What limits performance

**Turbulence.** Collisions alone would give very long confinement times in a large machine. Measured losses are much higher, especially through the electrons, because the gradients of temperature and density drive small-scale turbulence. Confinement times are extrapolated with empirical laws and, increasingly, simulations.

**Operating limits.** Too much current gives kinks, too much pressure gives pressure-driven modes. Density has an empirical ceiling near $I/(\pi a^2)$, in units of $10^{20}\unit{m^{-3}}$ with $I$ in $\mathrm{MA}$ and $a$ in metres; here it is $1.2$. Beyond these limits a **disruption** may follow: the plasma loses first its energy and then its current, in a time between milliseconds and tenths of a second depending on the size of the machine, with large forces on the vessel.

**Magnetic field.** At fixed temperature between about 10 and 20 keV, the fusion power density varies roughly as $p^2=\beta^2B^4/(2\mu_0)^2$. Doubling the field at constant $\beta$ gives sixteen times the power. This is the reason for the interest in high-temperature superconductors, which stand higher fields.

## Where the experiments are

- **Fusion energy.** The Joint European Torus (JET) reached $16\unit{MW}$ of fusion power with $Q=0.67$ in 1997, and in its final deuterium–tritium campaign, in autumn 2023, released $69\unit{MJ}$ in a single pulse.
- **Duration.** On 12 February 2025 the French tokamak WEST held a plasma for $1337\unit{s}$, at that date the record for a tokamak. It contained no tritium and was far from reactor conditions: duration and triple product are separate achievements.
- **Machines being built.** ITER, in France, is designed for $Q=10$. SPARC, in the United States, is smaller, uses a higher field and aims at $Q>2$. Both were still under construction in early 2026.

**Stellarators** produce the twist with external coils of complicated shape. They need no net plasma current, so they are suited to continuous operation and avoid the disruptions that a large current causes. The price is a geometry without axial symmetry, in which confining trapped particles requires careful optimization.

## Checks

- **Dimensions.** $v_d/\omega$ is $\mathrm{(m/s)/s^{-1}=m}$; $a^2B/(\mu_0RI)$ is $\mathrm{T\,m/(\mu_0A)}$, a pure number, since $\mu_0I$ is in $\mathrm{T\,m}$.
- **Numerical orbit.** The figure integrates the drift equations without assuming constant speed. The passing ion crosses the midplane at $+0.600a$ and $-0.756a$, a shift of $0.078a$, against $0.076a$ from $\Delta=q\,r_L$.
- **Opposite motion.** For $v_\parallel<0$ the shift changes sign and the orbit is still closed.

## Common mistakes

- **"The twist removes the drift."** The drift is still there. Its effect averages out.
- **Reading a large $q$ as a strong twist.** It is the reverse: large $q$ means a gentle twist.
- **Confusing the energy confinement time with the pulse length.** WEST's plasma lasted $22$ minutes, but its heat was replaced continually.
- **Confusing plasma gain with electricity.** $Q=10$ ignores the power consumed by magnets, cooling and heating systems.

## Connections

The target values of $n$, $T$ and $\tau_E$ come from the [conditions for fusion](fusion-energy-conditions.md), and the leaking torus from [guiding-centre drifts](../basic-concepts/guiding-center-drifts.md). *Magnetic mirrors and adiabatic invariants* explains the reflection of trapped particles, and *MHD instabilities* derives the limit $q(a)>1$. The alternative strategy, very high density for a very short time, is *inertial confinement fusion*.
