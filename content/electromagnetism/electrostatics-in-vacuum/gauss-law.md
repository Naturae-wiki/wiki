---
id: electromagnetism/electrostatics-in-vacuum/gauss-law
title: Gauss's law
summary: The electric flux through a closed surface equals the enclosed charge divided by the vacuum permittivity.
prerequisites: [electromagnetism/electrostatics-in-vacuum/electric-field]
tags: [electromagnetism, electrostatics, flux, symmetry, divergence]
aliases: [legge di Gauss, teorema di Gauss, teorema del flusso]
references:
  - title: Gauss's law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gauss%27s_law
    license: CC-BY-SA-4.0
    note: Checked the integral and differential forms, the history (Lagrange 1773, Gauss 1835), the relation to Coulomb's law and the validity for moving charges.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine a garden sprinkler inside a closed net. However the net is shaped, all the water the sprinkler sends out must cross it, so by measuring what crosses the net you learn how strong the sprinkler is without looking inside. A sprinkler outside the net tells a different story: its water comes in on one side and goes out on the other, and adds nothing to the balance. Gauss's law says that electric fields behave in the same way. What plays the part of the water is the flux of the field, and the sprinklers are the charges.

The law was formulated by Joseph-Louis Lagrange in 1773 and by Carl Friedrich Gauss in 1835, both working on the gravitational attraction of ellipsoids. It is one of Maxwell's four equations.

## Flux of the electric field

Take a small flat piece of surface with area $\dd A$ and unit normal $\vers n$. The **flux** of $\vec E$ through it is

$$
\dd\Phi_E = \vec E\cdot\vers n\,\dd A = E\cos\theta\,\dd A
$$

where $\theta$ is the angle between $\vec E$ and $\vers n$. Only the component of the field perpendicular to the surface counts; a field skimming along the surface gives no flux. The unit is $\mathrm{N\,m^2/C}$, or equally $\mathrm{V\,m}$. For a closed surface $S$ the normal is always taken **outward**, so field leaving the volume counts as positive and field entering as negative.

## Precise statement

For any closed surface $S$ in vacuum,

$$
\oint_S \vec E\cdot\vers n\,\dd A = \frac{Q_\text{in}}{\varepsilon_0}
$$

where $Q_\text{in}$ is the total charge inside $S$, in coulombs, counted with its sign, and $\varepsilon_0 = 8.854\times10^{-12}\unit{C^2/(N\,m^2)}$. The shape of the surface does not matter, nor do the positions of the charges inside. The field $\vec E$ on the left is the full field, produced by *all* charges, inside and outside; the outside ones affect $\vec E$ at each point of the surface but not the total flux.

## Derivation from Coulomb's law

**Step 1: a charge at the centre of a sphere.** On a sphere of radius $r$ around a point charge $q$, the [electric field](electric-field.md) is $q/(4\pi\varepsilon_0r^2)$, constant in size and parallel to $\vers n$. The flux is

$$
\frac{q}{4\pi\varepsilon_0r^2}\times4\pi r^2 = \frac{q}{\varepsilon_0}
$$

The radius has cancelled: the area grows as $r^2$ exactly as the field weakens as $1/r^2$. This is where the inverse square enters, and with any other power the law would fail.

**Step 2: any surface around the charge.** From $q$, draw a narrow cone. It cuts a small area $\dd A$ from the surface $S$, at distance $r$, where the outward normal makes an angle $\theta$ with the axis of the cone. The part of $\dd A$ that faces the charge is $\cos\theta\,\dd A$. The **solid angle** of the cone, the area it cuts from a sphere of radius 1, is therefore

$$
\dd\Omega = \frac{\cos\theta\,\dd A}{r^2}
$$

and the flux through the piece is

$$
\dd\Phi_E = \frac{q}{4\pi\varepsilon_0}\,\frac{\cos\theta\,\dd A}{r^2} = \frac{q}{4\pi\varepsilon_0}\,\dd\Omega
$$

It depends only on the cone, not on the distance or tilt of the surface. If the surface folds back so that the cone crosses it three times, two crossings are outward ($+\dd\Omega$) and one inward ($-\dd\Omega$), and the net is still one $\dd\Omega$. Summing over all directions, whose solid angles add up to $4\pi$, gives $\Phi_E = q/\varepsilon_0$.

**Step 3: a charge outside.** A cone from an external charge that enters the volume must also leave it. The crossings come in pairs, $-\dd\Omega$ and $+\dd\Omega$, and cancel. The total flux is zero.

**Step 4: many charges.** Fields superpose, so fluxes add. Each charge inside contributes $q_i/\varepsilon_0$, each charge outside contributes nothing, and the sum is $Q_\text{in}/\varepsilon_0$. For a continuous distribution the sum is $Q_\text{in} = \int_V\rho\,\dd V$, with $\rho$ the charge density in $\mathrm{C/m^3}$.

![Left: a closed surface with one charge inside and one outside. Filled dots mark where a straight field direction leaves the surface, open dots where it enters. Every ray of the inner charge leaves once more than it enters, even where the surface folds; the rays of the outer charge enter as often as they leave. Right: field of a sphere with charge spread through its volume (solid) and on its surface only (dashed), against distance from the centre](../../../figures/electromagnetism/electrostatics-in-vacuum/gauss-flux-and-sphere.svg)

## Differential form

Write the charge as a volume integral and turn the flux into one too, with the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md):

$$
\int_V\nabla\cdot\vec E\,\dd V = \frac{1}{\varepsilon_0}\int_V\rho\,\dd V
$$

This holds for every volume $V$, however small, so the integrands agree at every point:

$$
\nabla\cdot\vec E = \frac{\rho}{\varepsilon_0}
$$

The [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) of the field is zero wherever there is no charge, even though the field itself is not. For a point charge, $\rho$ is a [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md), zero everywhere except at the charge.

## Using the law: three symmetries

Gauss's law is always true, but it yields the field directly only when symmetry tells us in advance the direction of $\vec E$ and where its size is constant. Then $E$ comes out of the integral.

**Spherical symmetry.** A ball of radius $R$ has charge $Q$ spread uniformly through its volume. By symmetry $\vec E = E(r)\,\vers r$. On a sphere of radius $r$ the flux is $4\pi r^2E(r)$. For $r > R$ the enclosed charge is $Q$; for $r < R$ it is the fraction $r^3/R^3$ of it. So

$$
E(r) = \frac{Q}{4\pi\varepsilon_0r^2}\quad(r > R),\qquad E(r) = \frac{Q\,r}{4\pi\varepsilon_0R^3}\quad(r < R)
$$

Outside, the ball acts as a point charge at its centre. If all the charge is on the surface instead, the outside field is the same, but inside $Q_\text{in} = 0$ and the field vanishes.

**Cylindrical symmetry.** An infinitely long straight line has charge $\lambda$ per metre. The field is radial and depends only on the distance $r$ from the line. Take a coaxial cylinder of radius $r$ and length $\ell$: its flat ends give no flux, its side has area $2\pi r\ell$, and it encloses $\lambda\ell$. Then $2\pi r\ell E = \lambda\ell/\varepsilon_0$, so

$$
E(r) = \frac{\lambda}{2\pi\varepsilon_0r}
$$

**Planar symmetry.** An infinite plane has charge $\sigma$ per square metre. The field is perpendicular to it and equal and opposite on the two sides. Take a short cylinder that pierces the plane, with ends of area $A$ parallel to it: each end gives a flux $EA$, the side gives none, and the enclosed charge is $\sigma A$. Then $2EA = \sigma A/\varepsilon_0$ and $E = \sigma/2\varepsilon_0$, the result that needed an integral over rings when [computed by superposition](electric-field.md).

## Worked examples

**Flux through a cube.** A charge of $1.0\unit{nC}$ sits at the centre of a cube. The total flux is

$$
\Phi_E = \frac{1.0\times10^{-9}\unit{C}}{8.854\times10^{-12}\unit{C^2/(N\,m^2)}} = 113\unit{N\,m^2/C}
$$

and by symmetry each of the six faces receives $18.8\unit{N\,m^2/C}$, whatever the size of the cube. Integrating the field over a face directly would be much harder work.

**A charged ball.** Let $Q = 10\unit{nC}$ and $R = 10\unit{cm}$. At the surface $E = 8.988\times10^9\times10^{-8}/0.10^2\unit{V/m} = 8.99\times10^3\unit{V/m}$. Halfway to the centre it is half as large, $4.49\times10^3\unit{V/m}$; at $r = 20\unit{cm}$ it is a quarter, $2.25\times10^3\unit{V/m}$.

**A long wire.** With $\lambda = 2.0\unit{nC/m}$, the field is $3.60\times10^3\unit{V/m}$ at $1.0\unit{cm}$ and $360\unit{V/m}$ at $10\unit{cm}$: ten times farther, ten times weaker, not a hundred.

## Checks

- **Dimensions.** $\vec E\cdot\vers n\,\dd A$ has units $(\mathrm{N/C})\,\mathrm{m^2}$; $Q/\varepsilon_0$ has units $\mathrm{C}/[\mathrm{C^2/(N\,m^2)}] = \mathrm{N\,m^2/C}$.
- **Continuity at $r = R$.** Both formulas for the ball give $Q/(4\pi\varepsilon_0R^2)$ at the surface.
- **Differential form inside the ball.** With $\vec E = Q\vec r/(4\pi\varepsilon_0R^3)$ and $\nabla\cdot\vec r = 3$, $\nabla\cdot\vec E = 3Q/(4\pi\varepsilon_0R^3) = \rho/\varepsilon_0$, since $\rho = Q/(\tfrac43\pi R^3)$.
- **Back to Coulomb.** For a point charge, spherical symmetry plus Gauss's law returns $E = q/(4\pi\varepsilon_0r^2)$. The symmetry is a necessary extra assumption: flux alone does not fix a field.

## Common mistakes and limits

- **Concluding that zero flux means zero field.** A closed surface in a uniform field has zero flux and a field at every point.
- **Thinking that outside charges do not matter.** They do not change the total flux; they do change $\vec E$ on the surface.
- **Pulling $E$ out of the integral without symmetry.** For a cube around a charge the law holds, but $E$ varies over each face, so it gives the flux and not the field.
- **Using infinite formulas near edges.** The line and plane results hold close to long wires and wide sheets, away from their ends and edges.
- **Placing a point charge on the surface.** The law then has no definite meaning; choose another surface.

Unlike [Coulomb's law](coulombs-law.md), Gauss's law remains true for moving charges and changing fields.

## Connections

Gauss's law turns Coulomb's law and superposition into a statement about surfaces; [Gauss's law for gravity](../../mechanics/gravitation-and-central-forces/gausss-law-for-gravity.md) is its twin. Applied inside a metal it shows that all excess charge sits on the surface (*conductors in electrostatics*), and it gives the field of a *capacitor*. Combined with the *electric potential* it becomes [Poisson's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md). In matter it is restated with the *electric displacement field*, and in *Maxwell's equations* it stands unchanged.
