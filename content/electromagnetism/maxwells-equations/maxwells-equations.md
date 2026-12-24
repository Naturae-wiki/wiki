---
id: electromagnetism/maxwells-equations/maxwells-equations
title: Maxwell's equations
summary: The four equations, in integral and differential form, that govern all classical electromagnetic fields.
prerequisites: [electromagnetism/maxwells-equations/displacement-current]
tags: [electromagnetism, maxwells-equations, field-equations, charge-conservation, speed-of-light]
aliases: [equazioni di Maxwell, equazioni di Maxwell nel vuoto]
references:
  - title: Maxwell's equations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Maxwell%27s_equations
    license: CC-BY-SA-4.0
    note: Checked the meaning of the four laws, eight equations for six unknowns, the Weber-Kohlrausch value, Maxwell's 20 equations and Heaviside's vector form, monopoles and the quantum limits.
  - title: Electromagnetic wave equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electromagnetic_wave_equation
    license: CC-BY-SA-4.0
    note: Checked the value of c, that the two curl equations combine into a wave equation, and the 1865 paper with Maxwell's conclusion about light.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Coulomb measured forces between charged balls, Ampere forces between wires, Faraday currents in coils. Each law seemed to concern its own kind of apparatus. Maxwell's equations say that there is a single object behind them all, the electromagnetic field, and that four statements are enough to say how it arises and how it changes.

Two kinds of question are enough to pin down a vector field that fades away at large distances: how much of it flows out of a closed surface, and how much it circulates round a closed loop. There are two fields, $\vec E$ and $\vec B$, and so there are four questions. Each equation answers one of them. Charges make $\vec E$ flow outwards; nothing makes $\vec B$ do so. A changing $\vec B$ makes $\vec E$ circulate; currents and a changing $\vec E$ make $\vec B$ circulate.

![The four laws in pictures. Gauss: field lines leave a closed surface (dashed) that contains a positive charge. Magnetic Gauss: every line of B that enters a closed surface leaves it again. Faraday: round a magnetic field growing out of the page, E circles clockwise. Ampere-Maxwell: round a current out of the page, or an electric field growing in that direction, B circles anticlockwise](../../../figures/electromagnetism/maxwells-equations/four-equations-in-pictures.svg)

## The equations

Let $\rho$ be the charge density, in $\mathrm{C/m^3}$, and $\vec J$ the current density, in $\mathrm{A/m^2}$, of *all* charges. In differential form, at every point and every instant,

$$
\nabla\cdot\vec E = \frac{\rho}{\varepsilon_0}\qquad\qquad \nabla\cdot\vec B = 0
$$

$$
\nabla\times\vec E = -\frac{\partial\vec B}{\partial t}\qquad\qquad \nabla\times\vec B = \mu_0\vec J + \mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}
$$

with $\vec E$ in $\mathrm{V/m}$, $\vec B$ in $\mathrm T$, $\varepsilon_0 = 8.854\times10^{-12}\unit{F/m}$ and $\mu_0 = 1.2566\times10^{-6}\unit{N/A^2}$.

In integral form, for a closed surface $\Sigma$ and for a loop $C$ at rest that is the edge of a surface $S$,

$$
\oint_\Sigma\vec E\cdot\vers n\,\dd A = \frac{Q_\text{in}}{\varepsilon_0}\qquad\qquad \oint_\Sigma\vec B\cdot\vers n\,\dd A = 0
$$

$$
\oint_C\vec E\cdot\dd\vec\ell = -\frac{\dd}{\dd t}\int_S\vec B\cdot\vers n\,\dd A\qquad\qquad \oint_C\vec B\cdot\dd\vec\ell = \mu_0I + \mu_0\varepsilon_0\frac{\dd}{\dd t}\int_S\vec E\cdot\vers n\,\dd A
$$

where $Q_\text{in}$ is the charge inside $\Sigma$ and $I$ the current through $S$. In order, they are [Gauss's law](../electrostatics-in-vacuum/gauss-law.md), the absence of magnetic charges, [Faraday's law](../induction/faradays-law.md) and [Ampere's law](../magnetostatics/amperes-law.md) with the [displacement current](displacement-current.md).

They tell how charges produce fields. How fields move charges is a separate statement, the [Lorentz force](../magnetostatics/lorentz-force.md) $\vec F = q(\vec E + \vec v\times\vec B)$. The five together, with the laws of motion, make up classical electrodynamics.

## From one form to the other

The two forms say the same thing. The passage uses the two integral theorems of vector calculus.

**Surfaces.** The [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) turns the flux into a volume integral, so Gauss's law reads

$$
\int_V\left(\nabla\cdot\vec E - \frac{\rho}{\varepsilon_0}\right)\dd V = 0
$$

This is true for *every* volume $V$. If the bracket were positive at some point it would, being continuous, be positive in a small ball around it, and the integral over that ball would not vanish. So it is zero everywhere. The same argument gives $\nabla\cdot\vec B = 0$.

**Loops.** [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) turns the circulation into the flux of the [curl](../../geometry/vector-and-tensor-calculus/curl.md). With $S$ at rest the time derivative goes under the integral, and Faraday's law reads

$$
\int_S\left(\nabla\times\vec E + \frac{\partial\vec B}{\partial t}\right)\cdot\vers n\,\dd A = 0
$$

for every surface $S$, however small and however oriented; hence the bracket vanishes. The fourth law follows in the same way. Read backwards, each step leads from the differential to the integral form.

The integral form is best when symmetry gives the field at once. The differential form is best for everything else: it is local, relating the fields at a point only to what happens at that point.

## Do four equations fit together?

The divergence equations are one condition each and the curl equations three each: eight conditions for the six components of $\vec E$ and $\vec B$. Too many, it would seem. They are compatible because they are not independent.

Take the divergence of Faraday's law. The left side is the divergence of a curl, which is zero:

$$
0 = -\nabla\cdot\frac{\partial\vec B}{\partial t}\quad\Rightarrow\quad \frac{\partial}{\partial t}\left(\nabla\cdot\vec B\right) = 0
$$

If $\nabla\cdot\vec B$ is zero at one instant, it stays zero. Do the same with the fourth equation, divide by $\mu_0$, and use conservation of charge, $\nabla\cdot\vec J = -\partial\rho/\partial t$:

$$
0 = \nabla\cdot\vec J + \varepsilon_0\frac{\partial}{\partial t}\nabla\cdot\vec E\quad\Rightarrow\quad \frac{\partial}{\partial t}\left(\nabla\cdot\vec E - \frac{\rho}{\varepsilon_0}\right) = 0
$$

So the two Gauss laws are conditions on the *initial* state, and the two curl equations carry them forward. The curl equations do the moving: they give $\partial\vec B/\partial t$ and $\partial\vec E/\partial t$ at each instant from the fields and currents at that instant.

Reading the last argument the other way, if all four equations hold then charge *must* be conserved. Conservation is built into them, thanks to the displacement current.

Finally, the equations are linear. The sum of two solutions, with the sum of their sources, is again a solution: this is the superposition principle.

## Worked example: a field that lives in empty space

Is an electric field possible with no charges or currents anywhere? Try

$$
\vec E = E_0\cos(kz)\cos(\omega t)\,\uI
$$

with constants $E_0$, $k$ and $\omega$, and put it through the four equations.

**Gauss.** $\nabla\cdot\vec E = \partial E_x/\partial x = 0$, as $E_x$ depends only on $z$ and $t$. Satisfied with $\rho = 0$.

**Faraday.** The only component of the curl is $(\nabla\times\vec E)_y = \partial E_x/\partial z = -kE_0\sin(kz)\cos(\omega t)$. So $\partial B_y/\partial t = kE_0\sin(kz)\cos(\omega t)$ and, leaving out any static field,

$$
\vec B = \frac{kE_0}{\omega}\sin(kz)\sin(\omega t)\,\uJ
$$

**Magnetic Gauss.** $\nabla\cdot\vec B = \partial B_y/\partial y = 0$. Satisfied.

**Ampere-Maxwell.** With $\vec J = 0$ the $x$ component is $-\partial B_y/\partial z = \mu_0\varepsilon_0\,\partial E_x/\partial t$, that is

$$
-\frac{k^2E_0}{\omega}\cos(kz)\sin(\omega t) = -\mu_0\varepsilon_0\,\omega E_0\cos(kz)\sin(\omega t)
$$

This holds everywhere and always only if

$$
\frac{\omega}{k} = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = 2.998\times10^8\unit{m/s}
$$

The field can exist, but only with a fixed ratio of frequency to wavenumber, a speed made of two constants measured with capacitors and coils. It is the speed of light, $c$. The field is a standing wave, like the one between the walls of a microwave oven. At $f = 2.45\unit{GHz}$ the wavelength $2\pi/k = c/f$ is $12.2\unit{cm}$, and the planes where $\vec E$ vanishes are $6.1\unit{cm}$ apart. For $E_0 = 2.0\unit{kV/m}$ the magnetic amplitude is $E_0/c = 6.7\unit{\mu T}$. Without the displacement current the last step would have demanded $E_0 = 0$.

## Worked example: a field that cannot exist

The field between two charged plates is often drawn as uniform inside and zero outside, stopping sharply at the edge. Take a rectangular loop with one side of length $\ell$ inside, along $\vec E$, the opposite side outside, and the other two perpendicular to the field. Its circulation is $E\ell$. In a static situation Faraday's law requires zero. So the sharp edge is impossible, and a fringing field must bulge out of the gap. The equations restrict fields even where nobody has solved them.

## Checks and limiting cases

- **Dimensions.** $\nabla\times\vec E$ has units $\mathrm{V/m^2}$, and $\partial B/\partial t$ has $\mathrm{T/s} = \mathrm{V\,s/(m^2\,s)}$, the same. $\mu_0\varepsilon_0$ is an inverse speed squared, $\mathrm{s^2/m^2}$.
- **Statics.** With no time dependence the set splits into two unrelated halves: $\nabla\cdot\vec E = \rho/\varepsilon_0$ and $\nabla\times\vec E = 0$ for electrostatics, $\nabla\cdot\vec B = 0$ and $\nabla\times\vec B = \mu_0\vec J$ for magnetostatics. Electricity and magnetism look like separate subjects only here.
- **Slow changes.** In circuits much smaller than the wavelength $c/f$ the displacement current matters mainly inside capacitors.

## Common mistakes and limits

- **Reading the equations as a list of causes.** They relate fields and their rates of change at the same instant. The true sources are charges and currents, whose influence travels at speed $c$.
- **Forgetting bound charges and currents.** The form given here is always valid if $\rho$ and $\vec J$ include those inside matter. The version with the auxiliary fields *D* and *H* separates them out, and then needs a description of the material.
- **Applying the integral laws to a moving loop.** With $C$ in motion, Faraday's law as written needs the extra force $\vec v\times\vec B$.
- **Thinking that $\nabla\cdot\vec B = 0$ is a theorem.** It is a fact of experience: no magnetic charge has ever been found. If one were, this law and Faraday's would need new terms.
- **Pushing them too far.** They are the classical limit of quantum electrodynamics. The photoelectric effect and the spectrum of a hot body lie beyond them, as do fields of extreme strength.

High speeds, on the other hand, call for no correction: the equations already agree with relativity. That $c$ is the same in every inertial frame is one of the [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md).

Maxwell published an early form in 1861 and 1862; his paper of 1865 had twenty equations written out in components. Oliver Heaviside gave them the compact vector form used today. Already in 1855 Weber and Kohlrausch had found, by electrical measurements alone, a value of $3.107\times10^8\unit{m/s}$ for the constant $1/\sqrt{\mu_0\varepsilon_0}$, close to the speed of light. Maxwell drew the conclusion that light is an electromagnetic wave.

## Connections

This page collects [Gauss's law](../electrostatics-in-vacuum/gauss-law.md), [Faraday's law](../induction/faradays-law.md) and [Ampere's law](../magnetostatics/amperes-law.md), completed by the [displacement current](displacement-current.md). From here three roads lead on. *Electromagnetic plane waves* solve the equations in empty space. *Poynting's theorem* extracts from them the balance of energy. *Potentials and gauge choices* solve the two equations without sources once and for all.
