---
id: electromagnetism/maxwells-equations/maxwell-stress-tensor
title: Maxwell stress tensor
summary: A tensor describing the force and momentum flux carried by electromagnetic fields.
prerequisites: [electromagnetism/maxwells-equations/poynting-theorem]
tags: [electromagnetism, stress-tensor, field-momentum, radiation-pressure, magnetic-pressure, conservation-laws]
aliases: [tensore degli sforzi di Maxwell, tensore di Maxwell, tensore degli sforzi elettromagnetici]
references:
  - title: "Maxwell stress tensor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Maxwell_stress_tensor"
    license: "CC-BY-SA-4.0"
    note: "Symmetric tensor, force per unit area or momentum flux, diagonal terms as tension, off-diagonal as shear, momentum conservation, opposite sign in the stress-energy tensor."
  - title: "Magnetic pressure"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Magnetic_pressure"
    license: "CC-BY-SA-4.0"
    note: "Magnetic pressure as an energy density, its place in the Maxwell stress tensor beside magnetic tension, outward push on the wire of a coil and limits for strong magnets."
  - title: "Multipole Engineering of Attractive-Repulsive and Bending Optical Forces"
    author: "Denis A. Kislov, Egor A. Gurvitz, Alexander A. Pavlov, Dmitrii N. Redka, Manuel I. Marques, Pavel Ginzburg, Alexander S. Shalin"
    url: "https://arxiv.org/abs/2102.09509"
    license: "CC-BY-4.0"
    note: "Eqs. 1 and 2: force as the integral of the tensor over a closed surface with outward normal, vacuum form of the tensor, use of the total fields."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two charges attract across empty space. How does the pull get from one to the other? Faraday imagined that the field lines between them behave like stretched elastic bands, which tend to shorten and at the same time push their neighbours sideways. The Maxwell stress tensor turns this image into an exact statement. The force on everything inside a closed surface can be computed by looking *only at the field on the surface*, as if the field were a medium that pulls and pushes across it.

There is a second reading. [Poynting's theorem](poynting-theorem.md) keeps the accounts of energy; the stress tensor does the same for momentum. The field stores momentum, and the stress tells how fast momentum crosses each square metre.

## Statement

Let $\vec E$ and $\vec B$ be the total fields in vacuum, produced by all charges and currents. The **Maxwell stress tensor** has the nine components

$$
T_{ij} = \varepsilon_0\left(E_iE_j - \tfrac12\delta_{ij}E^2\right) + \frac{1}{\mu_0}\left(B_iB_j - \tfrac12\delta_{ij}B^2\right)
$$

with $i$ and $j$ running over $x$, $y$, $z$, and $\delta_{ij} = 1$ if $i = j$, otherwise 0. Its unit is $\mathrm{N/m^2}$. It is symmetric, $T_{ij} = T_{ji}$. The **momentum density** of the field, in $\mathrm{kg/(m^2\,s)}$, is

$$
\vec g = \varepsilon_0\,\vec E\times\vec B = \frac{\vec S}{c^2}
$$

with $\vec S$ the Poynting vector. For a fixed volume $V$ with closed boundary $\Sigma$ and outward unit normal $\vers n$, the total electromagnetic force $\vec F$ on the charges and currents inside satisfies

$$
F_i = \oint_\Sigma\sum_jT_{ij}\,n_j\,\dd A - \frac{\dd}{\dd t}\int_Vg_i\,\dd V
$$

So $T_{ij}n_j$, summed over $j$, is the $i$ component of the force per unit area that the field *outside* exerts, through the surface, on what is *inside*. When the fields are steady the last term vanishes, and the surface integral is the whole force.

## Derivation

**Step 1: the force on a volume.** Adding the [Lorentz force](../magnetostatics/lorentz-force.md) on all charges in a unit volume gives the force density

$$
\vec f = \rho\vec E + \vec J\times\vec B
$$

**Step 2: eliminate the sources.** [Maxwell's equations](maxwells-equations.md) give $\rho = \varepsilon_0\nabla\cdot\vec E$ and $\vec J = \frac{1}{\mu_0}\nabla\times\vec B - \varepsilon_0\,\partial\vec E/\partial t$, so

$$
\vec f = \varepsilon_0(\nabla\cdot\vec E)\vec E + \frac{1}{\mu_0}(\nabla\times\vec B)\times\vec B - \varepsilon_0\frac{\partial\vec E}{\partial t}\times\vec B
$$

**Step 3: isolate a time derivative.** By the product rule and Faraday's law,

$$
\frac{\partial}{\partial t}(\vec E\times\vec B) = \frac{\partial\vec E}{\partial t}\times\vec B + \vec E\times\frac{\partial\vec B}{\partial t} = \frac{\partial\vec E}{\partial t}\times\vec B - \vec E\times(\nabla\times\vec E)
$$

Substitute, and add the term $\frac{1}{\mu_0}(\nabla\cdot\vec B)\vec B$, which is zero, to make the two fields look alike:

$$
\vec f = \varepsilon_0\left[(\nabla\cdot\vec E)\vec E - \vec E\times(\nabla\times\vec E)\right] + \frac{1}{\mu_0}\left[(\nabla\cdot\vec B)\vec B - \vec B\times(\nabla\times\vec B)\right] - \frac{\partial\vec g}{\partial t}
$$

**Step 4: write each bracket as a divergence.** The identity $\nabla(E^2) = 2\vec E\times(\nabla\times\vec E) + 2(\vec E\cdot\nabla)\vec E$ gives, for the $i$ component of the first bracket,

$$
(\nabla\cdot\vec E)E_i + (\vec E\cdot\nabla)E_i - \tfrac12\frac{\partial E^2}{\partial x_i} = \sum_j\frac{\partial}{\partial x_j}\left(E_iE_j - \tfrac12\delta_{ij}E^2\right)
$$

because $\sum_j\partial(E_iE_j)/\partial x_j$ is, by the product rule, the sum of the first two terms. The same holds for $\vec B$. Therefore

$$
f_i = \sum_j\frac{\partial T_{ij}}{\partial x_j} - \frac{\partial g_i}{\partial t}
$$

**Step 5: integrate.** Over a fixed volume the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md), applied for each $i$ to the vector with components $T_{i1}, T_{i2}, T_{i3}$, gives the statement.

**Momentum conservation.** The force $\vec F$ is the rate at which the momentum $\vec P$ of the matter in $V$ grows, if no other forces act. So

$$
\frac{\dd}{\dd t}\left(P_i + \int_Vg_i\,\dd V\right) = \oint_\Sigma\sum_jT_{ij}n_j\,\dd A
$$

The momentum of matter plus field changes only by what flows in through the boundary. This is why $\vec g$ is called a momentum density, and $-T_{ij}$ the flux of momentum outwards.

## Tension along the lines, pressure across

Choose the $x$ axis along $\vec E$ at some point, with $\vec B = 0$. Then

$$
T_{xx} = +\tfrac12\varepsilon_0E^2,\qquad T_{yy} = T_{zz} = -\tfrac12\varepsilon_0E^2
$$

and the other components vanish. On a surface *perpendicular* to the lines the force is along the outward normal: a **tension**, a pull. On a surface *parallel* to the lines it is against the normal: a **pressure**, a push. Both have the size of the energy density. This is Faraday's image, made exact. For $\vec B$ the same is true with $B^2/2\mu_0$, called the **magnetic pressure**.

On a surface inclined to the field the force is inclined too: if $\vec E$ makes an angle $\theta$ with the normal, the force makes the angle $2\theta$ with it, on the same side.

![Two charges of the same size, with their field lines and the plane halfway between them (dashed). Thick arrows show the force per unit area that the field transmits across the plane to the right-hand half, drawn in proportion to its size, on a different scale in each panel. Left: opposite charges, whose lines cross the plane and pull the right half towards the left. Right: equal charges, whose lines bend to run along the plane and push the right half away; at the centre the field, and the push, are zero](../../../figures/electromagnetism/maxwells-equations/stress-on-midplane.svg)

## Worked example: Coulomb's law from the plane between the charges

Two equal charges $q$ sit at $z = \pm a$. Enclose the upper one with the plane $z = 0$ and a hemisphere of very large radius. On the hemisphere the field falls as $1/r^2$, its square as $1/r^4$, and the area grows as $r^2$, so its contribution vanishes. On the plane, at distance $s$ from the axis, the components along $z$ cancel and

$$
E = \frac{2q}{4\pi\varepsilon_0}\,\frac{s}{(s^2 + a^2)^{3/2}}
$$

lies in the plane. The outward normal is $-\uK$, so the force along $z$ per unit area is $-T_{zz} = +\tfrac12\varepsilon_0E^2$. Adding rings of area $2\pi s\,\dd s$,

$$
F_z = \frac{\varepsilon_0}{2}\left(\frac{2q}{4\pi\varepsilon_0}\right)^2\int_0^\infty\frac{s^2\,2\pi s\,\dd s}{(s^2 + a^2)^3} = \frac{q^2}{8\pi^2\varepsilon_0}\cdot\frac{\pi}{2a^2} = \frac{q^2}{4\pi\varepsilon_0(2a)^2}
$$

The integral follows from $w = s^2 + a^2$: $\pi\int_{a^2}^\infty(w - a^2)w^{-3}\,\dd w = \pi\left(\frac{1}{a^2} - \frac{1}{2a^2}\right)$. The result is Coulomb's repulsion for a distance $2a$, and we never looked at the charge itself. For $q = 1.0\unit{\mu C}$ and $2a = 10\unit{cm}$, $F = 0.90\unit{N}$, spread over the plane with a greatest pressure of $34\unit{Pa}$ at $s = a/\sqrt2 = 3.5\unit{cm}$.

## Worked example: pressures of real fields

**A magnet.** Inside a long solenoid with $B = 1.5\unit{T}$ the lines run along the winding and there is almost no field outside. The winding is pushed outwards with

$$
\frac{B^2}{2\mu_0} = \frac{1.5^2}{2\times1.257\times10^{-6}}\unit{Pa} = 9.0\times10^5\unit{Pa}
$$

about nine atmospheres. At $3\unit{T}$ it is four times as much, and in strong magnets the winding must be held by a solid structure.

**A capacitor plate.** In air the field cannot much exceed $3\times10^6\unit{V/m}$, so the tension that pulls the plates together is at most about $\tfrac12\varepsilon_0E^2 = 40\unit{Pa}$. The large gap between these two numbers is one reason why most motors are magnetic.

**Sunlight.** In a plane wave along $z$, with $\vec E$ along $x$ and $\vec B$ along $y$ and $B = E/c$, $T_{zz} = -\tfrac12\varepsilon_0E^2 - \tfrac{1}{2\mu_0}B^2 = -u$, where $u$ is the energy density, while the electric and magnetic parts of $T_{xx}$ and $T_{yy}$ cancel. The wave carries momentum forward at the rate $u$ per unit area. A black surface facing it absorbs that momentum and feels the pressure $\mathcal I/c$, with $\mathcal I$ the intensity; a perfect mirror, which reverses the momentum, feels twice as much. For sunlight above the atmosphere, $1.36\unit{kW/m^2}$, the pressure on a black surface is $4.5\unit{\mu Pa}$.

## Checks

- **Dimensions.** $\varepsilon_0E^2$ is in $\mathrm{(C^2/(N\,m^2))(N^2/C^2)} = \mathrm{N/m^2}$. The derivative $\partial g/\partial t$ is in $\mathrm{N/m^3}$, like $\vec f$.
- **Uniform field in empty space.** $T_{ij}$ is constant, so the integral over any closed surface is zero: no charge inside, no force.
- **Charged conductor.** Just outside a surface with charge density $\sigma$, $E = \sigma/\varepsilon_0$ along the normal, and $\vec E = 0$ inside. The stress is $\sigma^2/2\varepsilon_0$ outwards, the known electrostatic pressure, including its factor $\tfrac12$.

## Common mistakes and limits

- **Using only the external field.** $T_{ij}$ needs the *total* field, including that of the body on which the force is sought. The external field alone gives zero.
- **Using a surface that is not closed.** One face gives the force only if the rest contributes nothing, which must be shown.
- **Forgetting the sign convention.** Here positive $T_{xx}$ is a tension. Some books define the tensor with the opposite sign, as momentum flux.
- **Forgetting the momentum of the field.** For fast changes the term in $\vec g$ counts.
- **Applying the vacuum form inside matter.** With $\rho$ and $\vec J$ including the bound charges and currents the algebra stands, but how the force divides between field and material in a dielectric or a magnet is a subtler question. A surface drawn in the vacuum around the body avoids it: it always gives the total force on the body.

## Connections

The page completes, for momentum, what [Poynting's theorem](poynting-theorem.md) did for energy. Together with angular momentum they form the *electromagnetic conservation laws*. In relativity energy density, energy flux, momentum density and stress fit into a single object, the *electromagnetic stress-energy tensor*. Magnetic pressure and the tension of field lines are everyday tools in plasma physics, and radiation pressure matters in stars and in trapping atoms with light.
