---
id: electromagnetism/electrostatics-in-vacuum/electric-potential
title: Electric potential
summary: The scalar field whose negative gradient is the electrostatic field, measuring potential energy per unit charge.
prerequisites: [electromagnetism/electrostatics-in-vacuum/electric-field]
tags: [electromagnetism, electrostatics, potential, voltage, conservative-field, equipotential]
aliases: [potenziale elettrico, potenziale elettrostatico]
references:
  - title: Electric potential
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electric_potential
    license: CC-BY-SA-4.0
    note: Checked the definition as a line integral, the unit, the potential of a point charge, superposition, the choice of reference point and the failure for time-varying magnetic fields.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A hiking map does not draw an arrow for the pull of gravity along every slope. It gives one number per point, the height, and the contour lines tell you the rest: which way is downhill, and how steep it is. The electric potential does the same for the electric field. Instead of three components at each point there is a single number, and the field is the slope of the resulting landscape, pointing downhill.

The number also has a direct physical meaning. It is the potential energy a charge would have at that point, divided by the charge. Differences of potential, or **voltages**, are what batteries supply and voltmeters read.

## Why a potential exists

A landscape is possible only if going round a closed path brings you back to the same height. We have to show that the electrostatic field allows this: the work it does on a charge must not depend on the path.

Start with the [electric field](electric-field.md) of one point charge $q$ at the origin, $\vec E = q\,\vers r/(4\pi\varepsilon_0r^2)$. Move a test charge along any curve from $A$ to $B$. A small step $\dd\vec\ell$ has a part along $\vers r$, which changes the distance from the origin by $\dd r$, and a part perpendicular to $\vers r$, which does not. Hence $\vers r\cdot\dd\vec\ell = \dd r$ and

$$
\int_A^B\vec E\cdot\dd\vec\ell = \frac{q}{4\pi\varepsilon_0}\int_{r_A}^{r_B}\frac{\dd r}{r^2} = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{r_A} - \frac{1}{r_B}\right)
$$

Only the end points appear: every path from $A$ to $B$ gives the same value. For many charges the field is a sum, the integral of a sum is the sum of the integrals, and each one is independent of the path. So every electrostatic field is conservative:

$$
\oint\vec E\cdot\dd\vec\ell = 0\qquad\text{and, by Stokes' theorem,}\qquad \nabla\times\vec E = 0
$$

where the second form uses [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) on arbitrarily small loops. Note that the argument needs only a field that points along $\vers r$ with a size depending on $r$ alone; the inverse square decides the *form* of the potential, not its existence.

## Precise statement

Choose a reference point $O$. The **electric potential** at the point $P$ is

$$
\phi(P) = -\int_O^P\vec E\cdot\dd\vec\ell
$$

taken along any path. Its unit is the **volt**: $1\unit{V} = 1\unit{J/C} = 1\unit{N\,m/C}$. Many books write $V$ for the potential; here $V$ is kept for volumes and for the unit. The potential difference between two points does not depend on $O$:

$$
\phi(A) - \phi(B) = \int_A^B\vec E\cdot\dd\vec\ell
$$

**From potential to field.** Take two points separated by a small step $\dd\vec\ell$. The definition gives $\dd\phi = -\vec E\cdot\dd\vec\ell$, while for any smooth function $\dd\phi = \nabla\phi\cdot\dd\vec\ell$. Since the step can point in any direction, the two vectors must coincide up to the sign:

$$
\vec E = -\nabla\phi
$$

The minus sign is the "downhill" of the map: the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md) points towards higher potential, the field towards lower. This also explains the unit $\mathrm{V/m}$ for the field.

**Energy.** The force on a charge $q$ is $q\vec E = -\nabla(q\phi)$, so its [potential energy](../../mechanics/work-and-energy/potential-energy.md) is

$$
U = q\phi
$$

and the work done by the field in moving it from $A$ to $B$ is $q[\phi(A) - \phi(B)]$. A positive charge released from rest runs towards lower potential; an electron runs towards higher potential, which for it is lower energy.

## The potential of given charges

For charges confined to a finite region the usual reference is infinitely far away. Letting $r_A \to \infty$ in the integral above gives, for a **point charge**,

$$
\phi(r) = \frac{1}{4\pi\varepsilon_0}\,\frac{q}{r}
$$

Potentials superpose, as fields do, but they are plain numbers, so there are no components to handle:

$$
\phi(\vec r) = \frac{1}{4\pi\varepsilon_0}\sum_i\frac{q_i}{|\vec r - \vec r_i|},\qquad \phi(\vec r) = \frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\vec r')}{|\vec r - \vec r'|}\,\dd V'
$$

with the charge density $\rho$ in $\mathrm{C/m^3}$. This is usually the easiest route to the field: one scalar integral, then a derivative.

As an illustration, take the ring of radius $a$ and charge $Q$ from the page on the field. Every element lies at the same distance $\sqrt{x^2 + a^2}$ from a point on the axis, so $\phi = Q/(4\pi\varepsilon_0\sqrt{x^2 + a^2})$ with no integration at all, and

$$
E_x = -\frac{\dd\phi}{\dd x} = \frac{1}{4\pi\varepsilon_0}\,\frac{Qx}{(x^2 + a^2)^{3/2}}
$$

in agreement with the direct calculation.

**The equation for the potential.** The divergence of the field is $\rho/\varepsilon_0$ (*Gauss's law* in differential form). Inserting $\vec E = -\nabla\phi$ gives $\nabla^2\phi = -\rho/\varepsilon_0$, [Poisson's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), the starting point when the charges are not known in advance.

## Equipotential surfaces

A surface on which $\phi$ is constant is an **equipotential**. For a step along it $0 = \dd\phi = -\vec E\cdot\dd\vec\ell$, so the field has no component along the surface: field lines cross equipotentials at right angles. Moving a charge along an equipotential takes no work. If equipotentials are drawn at equal steps of $\phi$, they crowd together where the field is strong, like contour lines on a cliff.

![Left: equipotentials (solid, labelled in volts) and field lines (dashed) for charges +3 nC and −1 nC placed 10 cm apart; the two families cross at right angles. Right: potential along the line through the charges. It is zero at 7.5 cm and 15 cm, while the field is zero at 23.7 cm, where the curve is flat but the potential is 48 V](../../../figures/electromagnetism/electrostatics-in-vacuum/equipotentials-two-charges.svg)

## Worked examples

**Two charges.** Put $+3.0\unit{nC}$ at $x = 0$ and $-1.0\unit{nC}$ at $x = 10\unit{cm}$. On the axis

$$
\phi(x) = 8.988\times10^9\left(\frac{3.0\times10^{-9}}{|x|} - \frac{1.0\times10^{-9}}{|x - 0.10|}\right)\unit{V}
$$

with $x$ in metres. It vanishes where $3|x - 0.10| = |x|$: at $x = 7.5\unit{cm}$, between the charges, and at $x = 15\unit{cm}$, beyond the negative one. The field is far from zero there: at $7.5\unit{cm}$ the fields of both charges point to the right and $E = 1.92\times10^4\unit{V/m}$.

The field vanishes instead where $3/x^2 = 1/(x - 0.10)^2$ beyond the negative charge, at $x = 0.10\sqrt3/(\sqrt3 - 1)\unit{m} = 23.7\unit{cm}$. The potential at that point is $48\unit{V}$. Zero potential and zero field are unrelated conditions: one concerns the height, the other the slope.

**Accelerating an electron.** An electron starts from rest and crosses a potential difference of $100\unit{V}$ towards the positive electrode. It gains the kinetic energy

$$
K = e\,\Delta\phi = (1.602\times10^{-19}\unit{C})(100\unit{V}) = 1.60\times10^{-17}\unit{J}
$$

and its speed becomes $v = \sqrt{2K/m_e} = \sqrt{3.20\times10^{-17}\unit{J}/9.11\times10^{-31}\unit{kg}} = 5.93\times10^6\unit{m/s}$, about 2% of the speed of light, so the classical formula is adequate. The shape of the electrodes and the distance between them do not matter. Such energies are conveniently measured in **electronvolts**: $1\unit{eV} = 1.602\times10^{-19}\unit{J}$ is the energy an elementary charge gains across one volt, and this electron has $100\unit{eV}$.

**A uniform field.** Between two wide parallel plates a distance $d$ apart the field $E$ is uniform, so the potential difference is simply $\Delta\phi = Ed$. With $12\unit{V}$ across $1.0\unit{mm}$, $E = 1.2\times10^4\unit{V/m}$.

## Checks

- **Dimensions.** $q/(\varepsilon_0r)$ has units $\mathrm{C}/[\mathrm{C^2/(N\,m^2)}\cdot\mathrm{m}] = \mathrm{N\,m/C} = \mathrm{V}$.
- **Point charge.** $-\dd/\dd r$ of $q/(4\pi\varepsilon_0r)$ is $q/(4\pi\varepsilon_0r^2)$, Coulomb's field.
- **Far away.** For $x \gg 10\unit{cm}$ the potential of the two charges tends to that of their total, $+2.0\unit{nC}$, seen as one point.

## Common mistakes and limits

- **Confusing potential with potential energy.** The potential belongs to the point; the energy $q\phi$ belongs to a charge placed there and changes sign with $q$.
- **Giving meaning to the value at one point.** Only differences are measurable. Adding a constant to $\phi$ everywhere changes no field and no force.
- **Putting zero at infinity when charge extends to infinity.** For an infinite line, $\int\dd r/r$ is a logarithm that diverges, so the zero must be set at some finite distance.
- **Losing a sign.** The field points from high to low potential, whatever the sign of the charge that feels it.
- **Using $\phi$ alone when magnetic fields change.** By *Faraday's law* the circulation of $\vec E$ is then not zero, and a scalar potential is no longer enough.

## Connections

This page rests on the [electric field](electric-field.md) and on the idea of a [conservative force](../../mechanics/work-and-energy/conservative-forces.md); the [gravitational potential](../../mechanics/gravitation-and-central-forces/gravitational-potential.md) is its closest relative. Next, the *electric dipole* applies superposition to two opposite charges, *conductors in electrostatics* turn out to be equipotential bodies, *capacitance* relates charge to potential difference, and *electrostatic energy* adds up $q\phi$ over a whole distribution.
