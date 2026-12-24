---
id: electromagnetism/maxwells-equations/potentials-and-gauges
title: Potentials and gauge choices
summary: Scalar and vector potentials for time-dependent fields, gauge freedom, and the Coulomb and Lorenz gauges.
prerequisites: [electromagnetism/maxwells-equations/maxwells-equations, electromagnetism/magnetostatics/magnetic-vector-potential]
tags: [electromagnetism, maxwells-equations, vector-potential, scalar-potential, gauge-freedom, lorenz-gauge]
aliases: [potenziali elettromagnetici, trasformazioni di gauge, gauge di Lorenz, gauge di Coulomb]
references:
  - title: "Note on the transformation from the Lorenz gauge to the Coulomb gauge"
    author: "V. Hnizdo, G. Vaman"
    url: https://arxiv.org/abs/2405.16530
    license: CC-BY-4.0
    note: "Checked the signs of the gauge transformation, the instantaneous Coulomb potential, and that one gauge function links the Lorenz and Coulomb potentials."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In statics the electric field is the slope of a potential $\phi$, and the magnetic field the curl of a potential $\vec A$. When things change in time the first statement breaks down: a changing magnetic field makes $\vec E$ circulate, and a field that circulates is not a slope. It would be a pity to lose potentials just when the equations become harder.

They can be saved. A small addition, the time derivative of $\vec A$, repairs the electric field, and two of Maxwell's equations are then satisfied before we start. The price is that the potentials are not unique. Many pairs $(\phi, \vec A)$ describe exactly the same fields, as many labels may be stuck on the same jar. The art is to choose the label that makes the problem easy, and never to mistake the label for the contents.

## Fields from potentials

The magnetic law $\nabla\cdot\vec B = 0$ among [Maxwell's equations](maxwells-equations.md) holds at every instant. So, as in the static case, there is a [vector potential](../magnetostatics/magnetic-vector-potential.md) $\vec A(\vec r, t)$, in $\mathrm{T\,m}$, with

$$
\vec B = \nabla\times\vec A
$$

Put this into Faraday's law and exchange the order of the derivatives:

$$
\nabla\times\vec E = -\frac{\partial}{\partial t}\,\nabla\times\vec A\quad\Rightarrow\quad\nabla\times\left(\vec E + \frac{\partial\vec A}{\partial t}\right) = 0
$$

It is the *combination* in brackets, not $\vec E$, that has no curl. In all of space, or in any region without holes, a field without curl is a gradient. Call it $-\nabla\phi$, with $\phi(\vec r, t)$ in volts. Then

$$
\vec E = -\nabla\phi - \frac{\partial\vec A}{\partial t}
$$

For steady fields the last term vanishes and $\phi$ is the electrostatic potential. In general $\phi$ no longer gives the work done on a charge along a path, since the second term contributes too.

## Equations for the potentials

The two laws without sources are now automatic. The other two become equations for $\phi$ and $\vec A$. Gauss's law gives

$$
\nabla^2\phi + \frac{\partial}{\partial t}(\nabla\cdot\vec A) = -\frac{\rho}{\varepsilon_0}
$$

In the Ampere-Maxwell law use $\nabla\times(\nabla\times\vec A) = \nabla(\nabla\cdot\vec A) - \nabla^2\vec A$ and $\mu_0\varepsilon_0 = 1/c^2$:

$$
\nabla(\nabla\cdot\vec A) - \nabla^2\vec A = \mu_0\vec J - \frac{1}{c^2}\nabla\frac{\partial\phi}{\partial t} - \frac{1}{c^2}\frac{\partial^2\vec A}{\partial t^2}
$$

or, collecting the gradients,

$$
\nabla^2\vec A - \frac{1}{c^2}\frac{\partial^2\vec A}{\partial t^2} = -\mu_0\vec J + \nabla\left(\nabla\cdot\vec A + \frac{1}{c^2}\frac{\partial\phi}{\partial t}\right)
$$

Six field components have been replaced by four functions, but the equations are tangled. Gauge freedom untangles them.

## Gauge freedom

Take any smooth function $\chi(\vec r, t)$, in $\mathrm{T\,m^2}$, and define

$$
\vec A' = \vec A + \nabla\chi,\qquad \phi' = \phi - \frac{\partial\chi}{\partial t}
$$

The new pair gives the same fields. For $\vec B$, the curl of a gradient is zero. For $\vec E$,

$$
-\nabla\phi' - \frac{\partial\vec A'}{\partial t} = -\nabla\phi + \nabla\frac{\partial\chi}{\partial t} - \frac{\partial\vec A}{\partial t} - \frac{\partial}{\partial t}\nabla\chi = \vec E
$$

because the two terms in $\chi$ cancel. Both changes must be made together, with the *same* $\chi$.

There is no further freedom, in a region without holes. If two pairs give the same $\vec B$, then $\vec A' - \vec A$ has no curl and equals $\nabla\chi$ for some $\chi$. Equal $\vec E$ then requires $\nabla(\phi' - \phi + \partial\chi/\partial t) = 0$, so the bracket is a function of time only, $f(t)$. Subtracting from $\chi$ the integral of $f$ over time leaves $\nabla\chi$ as it was and makes the bracket zero.

Passing from one pair to another is a **gauge transformation**, and a condition that restricts the choice is a **gauge**.

## The Lorenz gauge

The bracket in the equation for $\vec A$ invites the condition

$$
\nabla\cdot\vec A + \frac{1}{c^2}\frac{\partial\phi}{\partial t} = 0
$$

With it, $\nabla\cdot\vec A$ can also be eliminated from the equation for $\phi$, and the two separate:

$$
\nabla^2\phi - \frac{1}{c^2}\frac{\partial^2\phi}{\partial t^2} = -\frac{\rho}{\varepsilon_0},\qquad \nabla^2\vec A - \frac{1}{c^2}\frac{\partial^2\vec A}{\partial t^2} = -\mu_0\vec J
$$

These are four independent [wave equations](../../differential-equations/partial-differential-equations/wave-equation.md) of the same form, each with its own source. Influence spreads from charges and currents at speed $c$. The solutions, the *retarded potentials*, are the starting point of the theory of radiation.

**It can always be imposed.** If a given pair has $\nabla\cdot\vec A + \dot\phi/c^2 = h$, the transformed pair has $h + \nabla^2\chi - \ddot\chi/c^2$. It suffices to choose $\chi$ as a solution of the wave equation with source $-h$. Some freedom remains: any $\chi$ that satisfies the wave equation without source can still be added.

**It agrees with conservation of charge.** Take $\mu_0$ times the continuity equation, $\nabla\cdot\vec J + \partial\rho/\partial t = 0$, and replace the sources using the wave equations. The result is that $h$ satisfies the wave equation without source. If $h$ and $\partial h/\partial t$ vanish everywhere at one instant, $h$ vanishes always.

The name is that of the Danish physicist Ludvig Lorenz, not of Hendrik Lorentz of the Lorentz force.

## The Coulomb gauge

The other common choice is $\nabla\cdot\vec A = 0$. Then

$$
\nabla^2\phi = -\frac{\rho}{\varepsilon_0},\qquad \nabla^2\vec A - \frac{1}{c^2}\frac{\partial^2\vec A}{\partial t^2} = -\mu_0\vec J + \frac{1}{c^2}\nabla\frac{\partial\phi}{\partial t}
$$

The scalar potential obeys Poisson's equation at each instant. For a localized charge it is Coulomb's integral, with the charge density *at the same instant*:

$$
\phi(\vec r, t) = \frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\vec r\,', t)}{|\vec r - \vec r\,'|}\,\dd V'
$$

Hence the name. The complications go into $\vec A$. Where there are no charges and $\phi = 0$, this gauge is ideal: only a transverse $\vec A$ remains, with $\vec E = -\partial\vec A/\partial t$. It is the usual starting point for quantizing light.

**Does $\phi$ travel faster than light?** Move a charge here, and in the Coulomb gauge $\phi$ changes at once on the Moon. But $\phi$ is not observable. The term $-\partial\vec A/\partial t$ changes at once as well, and cancels the effect in $\vec E$ until a light signal could have arrived. The figure shows this for a dipole that is switched on.

![A dipole is switched on at time zero and observed on its axis at distance r. Top: the scalar potential reacts at once in the Coulomb gauge (dashed), and after the delay r/c in the Lorenz gauge (solid). Bottom: in the Coulomb gauge the two parts of the electric field (dashed and dotted) also start at once, but they cancel, and their sum (solid) stays zero until r/c. The potential is in units of its final static value, and the field in units of that value divided by r, so the final static field is 2](../../../figures/electromagnetism/maxwells-equations/potentials-of-switched-dipole.svg)

## Worked example: one uniform field, many potentials

A uniform steady field $\vec E = E\,\uI$ with $E = 100\unit{V/m}$ and no magnetic field can be described by $\phi = -Ex$, $\vec A = 0$. Transform with $\chi = -Ext$:

$$
\phi' = -Ex + Ex = 0,\qquad \vec A' = -Et\,\uI
$$

Now the scalar potential is zero everywhere, and the field comes from a vector potential that grows steadily, reaching $1.0\times10^{-4}\unit{T\,m}$ in magnitude after $1.0\unit{\mu s}$. A steady field has a time-dependent potential. With $\chi = -\tfrac12Ext$ each potential supplies half of $E$. All three pairs satisfy the Lorenz condition ($\nabla\cdot\vec A = 0$ and $\partial\phi/\partial t = 0$), which shows the freedom left within that gauge.

## Worked example: potentials of a light wave

For the plane wave $\vec E = E_0\cos(kz - \omega t)\,\uI$ with $\omega = ck$, look for potentials with $\phi = 0$. Integrating $\vec E = -\partial\vec A/\partial t$ and dropping a static term,

$$
\vec A = \frac{E_0}{\omega}\sin(kz - \omega t)\,\uI
$$

Check: $B_y = \partial A_x/\partial z = (kE_0/\omega)\cos(kz - \omega t) = (E_0/c)\cos(kz - \omega t)$, as it should be. Since $\nabla\cdot\vec A = \partial A_x/\partial x = 0$ and $\phi = 0$, this pair satisfies *both* gauge conditions.

For green light of $500\unit{nm}$, $\omega = 3.77\times10^{15}\unit{rad/s}$. With $E_0 = 1.0\times10^3\unit{V/m}$, about the amplitude of a wave as intense as sunlight, the amplitude of $\vec A$ is $2.7\times10^{-13}\unit{T\,m}$, and that of $\vec B$ is $3.3\unit{\mu T}$.

## Checks

- **Dimensions.** $\partial A/\partial t$ has units $\mathrm{T\,m/s} = \mathrm{V/m}$. In the Lorenz condition $\nabla\cdot\vec A$ is in $\mathrm T$, and $\phi/(c^2t)$ in $\mathrm{V\,s/m^2} = \mathrm T$.
- **Static limit.** If neither the sources nor the potentials depend on time, the two gauges coincide, and the equations become the two Poisson equations of electrostatics and magnetostatics.
- **Slow changes.** In the Lorenz gauge $\ddot\phi/c^2$ is smaller than $\nabla^2\phi$ by about $(L/cT)^2$, with $L$ the size of the system and $T$ the time scale. At $50\unit{Hz}$ over a few metres it is utterly negligible, which is why circuits can use $\phi$ as in statics.

## Common mistakes and limits

- **Writing $\vec E = -\nabla\phi$ when the fields vary.** The term $-\partial\vec A/\partial t$ *is* the induced field.
- **Transforming only one of the potentials.** With a time-dependent $\chi$ this changes $\vec E$.
- **Treating the gauge condition as a law of nature.** It is a choice. Only quantities that do not depend on it can be measured.
- **Mixing gauges.** Taking $\phi$ from the Coulomb gauge and $\vec A$ from the Lorenz gauge gives wrong fields.
- **Ignoring holes.** Outside a long solenoid $\vec A$ has no curl but a circulation, and is not the gradient of a single-valued function. There the enclosed flux matters, as in the Aharonov-Bohm effect.

## Connections

The page extends the static [vector potential](../magnetostatics/magnetic-vector-potential.md) to all of [Maxwell's equations](maxwells-equations.md). The Lorenz equations are solved in *retarded potentials*. In relativity $\phi/c$ and $\vec A$ merge into one four-component object, and the Lorenz condition keeps its form for every inertial observer, as the *covariant formulation of Maxwell's equations* shows. In quantum theory gauge freedom becomes a principle from which interactions are built.
