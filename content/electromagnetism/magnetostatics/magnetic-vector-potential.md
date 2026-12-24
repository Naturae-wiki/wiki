---
id: electromagnetism/magnetostatics/magnetic-vector-potential
title: Magnetic vector potential
summary: A vector field whose curl is the magnetic field, defined up to a gradient.
prerequisites: [electromagnetism/magnetostatics/amperes-law]
tags: [electromagnetism, magnetostatics, vector-potential, gauge-freedom, curl]
aliases: [potenziale vettore, potenziale vettore magnetico, potenziale magnetico vettore]
references:
  - title: Magnetic vector potential
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magnetic_vector_potential
    license: CC-BY-SA-4.0
    note: Checked the definition, the unit Wb/m as momentum per unit charge, the freedom to add curl-free fields, the Coulomb gauge and the solenoid switched off near a charge.
  - title: Aharonov–Bohm effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Aharonov%E2%80%93Bohm_effect
    license: CC-BY-SA-4.0
    note: Checked the dates (1949, 1959), Tonomura's 1986 experiment with the field kept off the electron paths, and that the fringe shift depends only on the enclosed flux.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The electrostatic field is the slope of a landscape, the potential $\phi$. One number at each point replaces three components, and the work is half done. The magnetic field allows no such landscape where currents flow: go once round a wire and the field has pushed you along all the way, so you cannot come back to the same height.

It has another property that is just as useful. Its lines never begin or end, so whatever flux enters a closed surface also leaves it. A field of this kind can always be written as the *curl* of a second field, the vector potential $\vec A$. The picture to keep in mind is that of a bookkeeper for flux. The circulation of $\vec A$ round any loop tells how much magnetic flux passes through it.

## Definition and meaning

The **magnetic vector potential** is a vector field $\vec A(\vec r)$ such that

$$
\vec B = \nabla\times\vec A
$$

with $\vec B$ in teslas. The curl is a derivative with respect to distance, so $\vec A$ is measured in $\mathrm{T\,m}$, which is the same as $\mathrm{Wb/m}$. For any such $\vec A$ the equation $\nabla\cdot\vec B = 0$ holds automatically, because the divergence of a [curl](../../geometry/vector-and-tensor-calculus/curl.md) is zero.

Take a loop $C$ and a surface $S$ with $C$ as its edge. By [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) the flux through the loop is

$$
\Phi = \int_S\vec B\cdot\vers n\,\dd A = \int_S(\nabla\times\vec A)\cdot\vers n\,\dd A = \oint_C\vec A\cdot\dd\vec\ell
$$

This is the property that gives $\vec A$ its meaning, and it is often the fastest way to find it.

## Why it always exists

The derivation of [Ampere's law](amperes-law.md) produced one vector potential from the Biot-Savart law. Here is an argument that uses nothing but $\nabla\cdot\vec B = 0$. Define

$$
\vec A(\vec r) = \int_0^1\lambda\,\vec B(\lambda\vec r)\times\vec r\,\dd\lambda
$$

which adds up the field along the straight segment from the origin to $\vec r$. To take its curl, fix $\lambda$ and write $\vec F(\vec r) = \vec B(\lambda\vec r)$. The product rule for the curl of a cross product is

$$
\nabla\times(\vec F\times\vec r) = \vec F\,(\nabla\cdot\vec r) - \vec r\,(\nabla\cdot\vec F) + (\vec r\cdot\nabla)\vec F - (\vec F\cdot\nabla)\vec r
$$

Now $\nabla\cdot\vec r = 3$, $(\vec F\cdot\nabla)\vec r = \vec F$, and $\nabla\cdot\vec F = 0$ because $\vec B$ has no divergence. So

$$
\nabla\times(\vec F\times\vec r) = 2\vec F + (\vec r\cdot\nabla)\vec F
$$

Since $\vec F$ depends on position only through $\lambda\vec r$, moving outwards along $\vec r$ and increasing $\lambda$ are the same thing: $(\vec r\cdot\nabla)\vec F = \lambda\,\dfrac{\dd}{\dd\lambda}\vec B(\lambda\vec r)$. Therefore

$$
\nabla\times\vec A = \int_0^1\left[2\lambda\,\vec B(\lambda\vec r) + \lambda^2\frac{\dd}{\dd\lambda}\vec B(\lambda\vec r)\right]\dd\lambda = \int_0^1\frac{\dd}{\dd\lambda}\left[\lambda^2\vec B(\lambda\vec r)\right]\dd\lambda = \vec B(\vec r)
$$

The construction works wherever the segments stay inside the region in which $\vec B$ is known and free of divergence, in particular in all of space. For a uniform field it gives $\vec A = \tfrac12\vec B\times\vec r$.

## Gauge freedom

The potential is not unique. The curl of a gradient is zero, so for any smooth function $\chi(\vec r)$

$$
\vec A' = \vec A + \nabla\chi
$$

has the same curl as $\vec A$ and describes the same magnetic field. Conversely, if two potentials give the same $\vec B$, their difference has zero curl and, in a region without holes, is a gradient. The passage from $\vec A$ to $\vec A'$ is a **gauge transformation**. It is the counterpart of adding a constant to $\phi$, but far larger: a whole function is free. The flux does not change, because $\oint\nabla\chi\cdot\dd\vec\ell = 0$ round any closed loop.

For example, a uniform field $\vec B = B\,\uK$ comes equally from

$$
\vec A_1 = \frac B2(-y\,\uI + x\,\uJ),\qquad \vec A_2 = Bx\,\uJ
$$

They look different, one circling the origin and the other pointing along $y$ everywhere. Yet $\vec A_2 - \vec A_1 = \tfrac B2(y\,\uI + x\,\uJ) = \nabla(\tfrac12Bxy)$.

**The Coulomb gauge.** The freedom lets us impose a convenient condition, most often

$$
\nabla\cdot\vec A = 0
$$

This can always be arranged. If a given $\vec A$ has some other divergence, choose $\chi$ to satisfy $\nabla^2\chi = -\nabla\cdot\vec A$. This is [Poisson's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), which has a solution, and $\nabla\cdot\vec A' = \nabla\cdot\vec A + \nabla^2\chi = 0$.

## The equation for the potential

Insert $\vec B = \nabla\times\vec A$ into Ampere's law $\nabla\times\vec B = \mu_0\vec J$ and use $\nabla\times(\nabla\times\vec A) = \nabla(\nabla\cdot\vec A) - \nabla^2\vec A$. In the Coulomb gauge the first term is absent and

$$
\nabla^2\vec A = -\mu_0\vec J
$$

In Cartesian components these are three separate Poisson equations, each like $\nabla^2\phi = -\rho/\varepsilon_0$ with $\rho/\varepsilon_0$ replaced by $\mu_0J_x$, $\mu_0J_y$ or $\mu_0J_z$. The solution can be copied from electrostatics. For currents confined to a finite region,

$$
\vec A(\vec r) = \frac{\mu_0}{4\pi}\int\frac{\vec J(\vec r\,')}{|\vec r - \vec r\,'|}\,\dd V',\qquad \vec A(\vec r) = \frac{\mu_0I}{4\pi}\oint\frac{\dd\vec\ell}{|\vec r - \vec r\,'|}
$$

the second form being for a thin wire, with $\vec r\,'$ the position of the element $\dd\vec\ell$. This solution does satisfy $\nabla\cdot\vec A = 0$, as assumed, because steady currents have $\nabla\cdot\vec J = 0$. There is no cross product: each element of current contributes a piece of $\vec A$ *parallel to itself*. The potential therefore tends to follow the current, while $\vec B$ circles round it.

## Worked example: a long solenoid

A long solenoid of radius $R$ has $n$ turns per metre and current $I$. Inside, $B = \mu_0nI$ along the axis; outside, $B = 0$. The current runs in circles, and by symmetry so does $\vec A$, with a size $A(r)$ that depends only on the distance from the axis. On a circle of radius $r$ the circulation is $2\pi rA$ and equals the flux:

$$
2\pi rA = B\,\pi r^2\quad(r < R),\qquad 2\pi rA = B\,\pi R^2\quad(r > R)
$$

$$
A = \frac{Br}{2}\quad(r < R),\qquad A = \frac{BR^2}{2r}\quad(r > R)
$$

Outside there is a potential although there is no field: its curl vanishes there, but its circulation does not. For $n = 2000\unit{m^{-1}}$, $I = 3.0\unit{A}$ and $R = 2.0\unit{cm}$, $B = 7.54\unit{mT}$. The potential is $7.5\times10^{-5}\unit{T\,m}$ at the winding and $3.0\times10^{-5}\unit{T\,m}$ at $r = 5.0\unit{cm}$.

**What it does to a charge.** Put a charge $q$ at rest at $r = 5.0\unit{cm}$ and switch the current off, so quickly that the charge hardly moves in the meantime. The falling flux induces an electric field in circles, $2\pi rE = -\pi R^2\,\dd B/\dd t$ (*Faraday's law*), so $E = -\dd A/\dd t$. The charge receives the impulse $\int qE\,\dd t = qA$, with $A$ the value before switching off. So $\vec A$, in this gauge, is the momentum per unit charge that the field can hand over; its unit is indeed $\mathrm{(kg\,m/s)/C}$. For an electron the impulse is $4.8\times10^{-24}\unit{kg\,m/s}$, enough for a speed of $5.3\times10^6\unit{m/s}$.

![Left: a long solenoid. The field (dashed) is uniform inside and zero outside, while the vector potential (solid), in units of its value at the winding, grows to the winding and falls as 1/r beyond it. Right: section across two long wires with opposite currents. Curves of constant potential, drawn at equal steps, are the lines of the magnetic field, so equal flux passes between neighbouring curves](../../../figures/electromagnetism/magnetostatics/vector-potential-solenoid-and-wires.svg)

## Worked example: two parallel wires

A long straight wire along $z$ has a potential along $z$ too. Its field $B = \mu_0I/2\pi r$ circles the wire, and in cylindrical coordinates the curl of $A_z(r)\,\uK$ is $-\dd A_z/\dd r$ round the axis. Integrating,

$$
A_z = -\frac{\mu_0I}{2\pi}\ln\frac r{r_0}
$$

The distance $r_0$ is arbitrary, a constant that changes nothing. (The integral of $\vec J/|\vec r - \vec r\,'|$ diverges here, because the current is not confined to a finite region.) For two wires with currents $+I$ and $-I$, at distances $r_1$ and $r_2$ from the point considered, $r_0$ cancels:

$$
A_z = \frac{\mu_0I}{2\pi}\ln\frac{r_2}{r_1}
$$

Since $B_x = \partial A_z/\partial y$ and $B_y = -\partial A_z/\partial x$, we have $\vec B\cdot\nabla A_z = 0$: the field runs along the curves of constant $A_z$, as on the right of the figure. The flux per metre between two points is simply the difference of $A_z$. For wires of radius $a = 0.50\unit{mm}$ with centres $d = 10\unit{mm}$ apart, the flux passing between them is $\frac{\mu_0I}{\pi}\ln\frac{d - a}{a}$ per metre, or $1.18\unit{\mu Wb/m}$ for each ampere.

## Checks and limiting cases

- **Dimensions.** $\mu_0J\,\dd V/r$ has units $(\mathrm{T\,m/A})(\mathrm{A/m^2})\,\mathrm{m^3/m} = \mathrm{T\,m}$.
- **Solenoid.** Inside, $\frac1r\frac{\dd}{\dd r}(rA) = \frac1r\frac{\dd}{\dd r}\left(\tfrac12Br^2\right) = B$. Outside, $rA$ is constant and the curl is zero. At $r = R$ the two formulas agree.
- **Uniform field.** The solenoid result inside is $\tfrac12\vec B\times\vec r$, as the general construction gave.
- **Wires brought together.** As $d \to 0$ the ratio $r_2/r_1$ tends to 1 and $\vec A \to 0$, since the currents cancel.

## Common mistakes and limits

- **Asking for "the" value of $\vec A$ at a point.** It depends on the gauge. Only $\vec B$, circulations of $\vec A$ and other gauge-independent quantities can be measured.
- **Concluding that $\vec A = 0$ where $\vec B = 0$.** The solenoid shows otherwise.
- **Reading $\nabla^2\vec A$ as the Laplacian of each component in curvilinear coordinates.** The separation into three equations holds for Cartesian components, whose unit vectors are constant.
- **Taking $\vec A$ for a potential energy.** It is a vector, and $\vec B$ does no work on charges. Its natural partner is momentum, not energy.
- **Using these integrals for fast-changing currents.** They need steady or slowly varying ones.

In classical physics $\vec A$ can be seen as a tool, since forces depend on $\vec E$ and $\vec B$ only. In quantum mechanics it cannot be avoided so easily. Electrons that pass on the two sides of a solenoid, always outside the field, acquire a relative phase $q\Phi/\hbar$, where $\Phi$ is the enclosed flux, and their interference fringes shift. Werner Ehrenberg and Raymond Siday predicted this in 1949, Yakir Aharonov and David Bohm analysed it in 1959, and in 1986 Akira Tonomura and colleagues observed it with the field kept away from the electron paths. The phase depends on $\oint\vec A\cdot\dd\vec\ell$, and so is independent of the gauge.

## Connections

This page takes the auxiliary field in the proof of [Ampere's law](amperes-law.md) and gives it a life of its own. Expanding $1/|\vec r - \vec r\,'|$ far from a small loop leads to the *magnetic dipole*. For fields that vary in time, $\vec A$ and $\phi$ together give both $\vec E$ and $\vec B$, and the Coulomb gauge gains a rival, as described in *potentials and gauge choices*. *Retarded potentials* then repair the integral above for changing currents.
