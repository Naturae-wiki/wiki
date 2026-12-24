---
id: electromagnetism/maxwells-equations/poynting-theorem
title: Poynting's theorem
summary: Energy conservation for the electromagnetic field, with the Poynting vector as the energy flux.
prerequisites: [electromagnetism/maxwells-equations/maxwells-equations]
tags: [electromagnetism, poynting-vector, energy-conservation, energy-flux, intensity]
aliases: [teorema di Poynting, vettore di Poynting]
references:
  - title: Poynting's theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Poynting's_theorem
    license: CC-BY-SA-4.0
    note: Checked the differential and integral statements with their signs, the energy density, the steps of the derivation and Poynting's 1884 paper.
  - title: Poynting vector
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Poynting_vector
    license: CC-BY-SA-4.0
    note: Checked the unit, the flow into a resistive wire, the power VI of a coaxial cable, circulating flow in static fields, the freedom to add a curl, and the roles of Umov and Heaviside.
  - title: Solar constant
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Solar_constant
    license: CC-BY-SA-4.0
    note: Checked the solar energy flux above the atmosphere, 1361 W/m2, and that it varies by only about 0.1 percent over the sunspot cycle.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Sunlight crosses empty space and warms your hand. The energy left the Sun some eight minutes earlier; in between it was in neither body. It was in the field, and it was moving. If energy is really conserved, we should be able to do for it what the continuity equation does for charge: say how much there is in each cubic metre, how fast it flows through each square metre, and check that the accounts balance everywhere.

Poynting's theorem does this. It follows from Maxwell's equations and the Lorentz force, and it brings some surprises. The energy that heats a wire, for example, does not come along the metal. It enters from the side.

## Statement

The electromagnetic field in vacuum has an **energy density**, in $\mathrm{J/m^3}$,

$$
u = \frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0}
$$

and an energy flux, the **Poynting vector**, in $\mathrm{W/m^2}$,

$$
\vec S = \frac{1}{\mu_0}\,\vec E\times\vec B
$$

The energy crossing a small area $\dd A$ with unit normal $\vers n$ per unit time is $\vec S\cdot\vers n\,\dd A$. With $\vec J$ the current density, **Poynting's theorem** says that at every point

$$
\frac{\partial u}{\partial t} + \nabla\cdot\vec S = -\vec J\cdot\vec E
$$

or, for a fixed volume $V$ with closed boundary $\Sigma$ and outward normal,

$$
-\frac{\dd}{\dd t}\int_Vu\,\dd V = \oint_\Sigma\vec S\cdot\vers n\,\dd A + \int_V\vec J\cdot\vec E\,\dd V
$$

In words: the field energy lost by a region per unit time is what flows out through its boundary plus what the field hands over to the charges inside. Without the last term this would be the continuity equation of a conserved quantity. With it, field energy alone is not conserved; field and charges together are.

## Derivation

**Step 1: the work done on charges.** The [Lorentz force](../magnetostatics/lorentz-force.md) on a charge $q$ of velocity $\vec v$ does work at the rate $q(\vec E + \vec v\times\vec B)\cdot\vec v = q\vec E\cdot\vec v$, since $\vec v\times\vec B$ is perpendicular to $\vec v$. With $n$ such charges per unit volume the rate per unit volume is $nq\vec v\cdot\vec E = \vec J\cdot\vec E$. For several kinds of charge the terms add up to the same expression. When the charges drift through a resistive material this power becomes heat, but the formula holds for any motion.

**Step 2: eliminate the current.** The Ampere-Maxwell law among [Maxwell's equations](maxwells-equations.md) gives $\vec J = \frac{1}{\mu_0}\nabla\times\vec B - \varepsilon_0\,\partial\vec E/\partial t$. Hence

$$
\vec J\cdot\vec E = \frac{1}{\mu_0}\,\vec E\cdot(\nabla\times\vec B) - \varepsilon_0\vec E\cdot\frac{\partial\vec E}{\partial t}
$$

**Step 3: bring in the divergence.** For any two fields, $\nabla\cdot(\vec E\times\vec B) = \vec B\cdot(\nabla\times\vec E) - \vec E\cdot(\nabla\times\vec B)$, so

$$
\vec E\cdot(\nabla\times\vec B) = \vec B\cdot(\nabla\times\vec E) - \nabla\cdot(\vec E\times\vec B)
$$

**Step 4: use Faraday's law,** $\nabla\times\vec E = -\partial\vec B/\partial t$:

$$
\vec J\cdot\vec E = -\frac{1}{\mu_0}\vec B\cdot\frac{\partial\vec B}{\partial t} - \varepsilon_0\vec E\cdot\frac{\partial\vec E}{\partial t} - \frac{1}{\mu_0}\nabla\cdot(\vec E\times\vec B)
$$

**Step 5: recognize time derivatives.** Since $E^2 = \vec E\cdot\vec E$, $\frac{\partial}{\partial t}\left(\tfrac12E^2\right) = \vec E\cdot\partial\vec E/\partial t$, and likewise for $\vec B$. Therefore

$$
\vec J\cdot\vec E = -\frac{\partial}{\partial t}\left(\frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0}\right) - \nabla\cdot\vec S
$$

which is the theorem. The integral form follows from the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md).

The identification of $u$ as energy density rests on agreement with statics: the first term is the energy density found from the work of assembling charges (*electrostatic energy*), the second the corresponding result for currents (*magnetic energy*).

## Worked example: a wire that gets hot

A copper wire of section $1.5\unit{mm^2}$, so of radius $a = 0.691\unit{mm}$, carries $I = 10\unit{A}$. With resistivity $1.68\times10^{-8}\unit{\Omega\,m}$ the field along it is $E = 0.112\unit{V/m}$. This component is the same just outside, because the circulation of $\vec E$ round a thin loop across the surface must vanish.

At the surface $B = \mu_0I/2\pi a = 2.89\unit{mT}$, in circles round the wire. $\vec E$ is along the current and $\vec B$ round it, so $\vec E\times\vec B$ points straight **into** the wire from all sides, with

$$
S = \frac{EB}{\mu_0} = \frac{EI}{2\pi a} = 258\unit{W/m^2}
$$

A length $\ell$ has side area $2\pi a\ell$, so the power entering is $S\,2\pi a\ell = (E\ell)I = VI$, where $V$ is the voltage along it: here $1.12\unit{W}$ per metre. This is exactly the heat $RI^2$ released inside. In the steady state $\partial u/\partial t = 0$, and the inflow balances $\vec J\cdot\vec E$. (Charges on the surface of the wire usually add a radial field outside. With $\vec B$ it gives a flow *along* the wire, from the battery towards the rest of the circuit, which does not enter the metal.)

![Left: a resistive wire. The electric field points along the current and the magnetic field circles it, so the energy flux S enters the wire from all sides. Right: a coaxial cable with outer radius five times the inner one. The energy flux (dashed, relative to its value at the inner conductor) falls as the inverse square of the distance; the solid curve is the fraction of the total power carried within a distance r of the axis](../../../figures/electromagnetism/maxwells-equations/energy-flow-wire-and-coax.svg)

## Worked example: power along a coaxial cable

An inner conductor of radius $a$ and an outer tube of radius $b$, both of negligible resistance, connect a source of voltage $V$ to a load that draws the current $I$. Between them, with $\lambda$ the charge per unit length, [Gauss's law](../electrostatics-in-vacuum/gauss-law.md) gives $E = \lambda/(2\pi\varepsilon_0r)$. The voltage is $V = \int_a^bE\,\dd r = \lambda\ln(b/a)/(2\pi\varepsilon_0)$, so

$$
E = \frac{V}{r\ln(b/a)},\qquad B = \frac{\mu_0I}{2\pi r}
$$

$\vec E$ is radial and $\vec B$ circular, so $\vec S$ runs parallel to the axis, from the source to the load. Integrated over the space between the conductors,

$$
P = \int_a^b\frac{EB}{\mu_0}\,2\pi r\,\dd r = \int_a^b\frac{VI}{2\pi r^2\ln(b/a)}\,2\pi r\,\dd r = \frac{VI}{\ln(b/a)}\int_a^b\frac{\dd r}{r} = VI
$$

All the power travels in the insulating space, none in the metal, where $\vec E = 0$. For $V = 230\unit{V}$ and $I = 2.0\unit{A}$ the total is $460\unit{W}$. With $a = 0.50\unit{mm}$ and $b = 2.5\unit{mm}$, $43\%$ of it passes within $1.0\unit{mm}$ of the axis.

## Worked example: the intensity of light

In a plane wave travelling along $\vers k$, $\vec B = \vers k\times\vec E/c$ with $\vec E \perp \vers k$. Then $B^2/2\mu_0 = \varepsilon_0E^2/2$, and

$$
u = \varepsilon_0E^2,\qquad \vec S = \frac{1}{\mu_0c}\,\vec E\times(\vers k\times\vec E) = \frac{E^2}{\mu_0c}\,\vers k = c\,u\,\vers k
$$

using $1/(\mu_0c) = \varepsilon_0c$. The energy moves with the wave, at speed $c$. For a sinusoidal wave of amplitude $E_0$ the average of $\cos^2$ is $\tfrac12$, and the mean flux, the **intensity**, is

$$
\mathcal I = \tfrac12\,\varepsilon_0c\,E_0^2
$$

Sunlight above the atmosphere brings about $1.36\unit{kW/m^2}$. A single wave of that intensity would have $E_0 = \sqrt{2\mu_0c\,\mathcal I} = 1.0\times10^3\unit{V/m}$ and $B_0 = E_0/c = 3.4\unit{\mu T}$, with a mean energy density $\mathcal I/c = 4.5\unit{\mu J/m^3}$.

## Checks and limiting cases

- **Dimensions.** $EB/\mu_0$ has units $\mathrm{(V/m)(T)/(T\,m/A)} = \mathrm{V\,A/m^2} = \mathrm{W/m^2}$, and $\nabla\cdot\vec S$ has $\mathrm{W/m^3}$, like $\vec J\cdot\vec E$.
- **A charging capacitor.** In the gap between circular plates of radius $R$ at a distance $d$, the [changing field](displacement-current.md) gives $B = \mu_0\varepsilon_0R\dot E/2$ at the rim. Energy enters through the side at the rate $\frac{EB}{\mu_0}2\pi Rd = \pi R^2d\,\varepsilon_0E\dot E = \frac{\dd}{\dd t}\left(\tfrac12\varepsilon_0E^2\,\pi R^2d\right)$, just the growth of the stored energy.
- **Empty space.** With $\vec J = 0$ the theorem becomes $\partial u/\partial t + \nabla\cdot\vec S = 0$: field energy is conserved by itself.

## Common mistakes and limits

- **Thinking that the drifting electrons carry the energy to the lamp.** They drift at far less than a metre per second. The energy travels in the surrounding field, and the wires guide it.
- **Averaging the fields instead of the flux.** The mean of $\vec E$ in a wave is zero; that of $\vec S$ is not. And because $\vec S$ is quadratic, that of a sum of waves is in general not the sum of the separate ones.
- **Using complex fields directly.** Take real parts first, or use $\langle\vec S\rangle = \frac{1}{2\mu_0}\text{Re}(\vec{\mathcal E}\times\vec{\mathcal B}^*)$ for complex amplitudes of the same frequency.
- **Reading too much into $\vec S$ at one point.** The theorem contains only $\nabla\cdot\vec S$, so adding the curl of any field to $\vec S$ would leave it true. Only the net flux through a closed surface follows from the theorem.
- **Assuming that static fields have no energy flow.** A charged capacitor between the poles of a magnet has $\vec S \ne 0$. The energy goes round in closed paths, and no region gains or loses any.
- **Applying the vacuum form with only the free current.** Here $\vec J$ includes the bound currents in matter. With the free current alone, *D* and *H* must appear in $u$ and $\vec S$.

John Henry Poynting published the theorem in 1884. Oliver Heaviside found it independently, in a more general form, and Nikolay Umov had introduced the idea of an energy flux for elastic and liquid media in 1874.

## Connections

The theorem does for energy what the continuity equation does for [charge](../electrostatics-in-vacuum/electric-charge.md), starting from [Maxwell's equations](maxwells-equations.md). The field also carries momentum, with density $\vec S/c^2$, and its balance leads to the *Maxwell stress tensor*. The flux of $\vec S$ through a distant sphere is the power radiated by a source: the *Larmor formula* gives it for an accelerated charge, and the same method applies to *antennas*. The [transport of energy by mechanical waves](../../mechanics/mechanical-waves/energy-transport-by-waves.md) follows the same pattern.
