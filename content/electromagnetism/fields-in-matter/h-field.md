---
id: electromagnetism/fields-in-matter/h-field
title: The auxiliary field H
summary: The field H, defined so that free currents are the only source in Ampere's law.
prerequisites:
- electromagnetism/fields-in-matter/magnetization
- electromagnetism/magnetostatics/amperes-law
tags: [electromagnetism, fields-in-matter, h-field, free-current, amperes-law, boundary-conditions]
aliases: [campo magnetizzante, campo H, intensità del campo magnetico]
references:
  - title: "Physics and measurements of magnetic materials"
    author: "S. Sgobba"
    url: https://arxiv.org/abs/1103.1069
    license: CC-BY-3.0
    note: "Checked the definitions and units of H, M, susceptibility and permeability, and that the permeability of iron depends on field and history."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Wind a coil round an iron ring and send a current through it. You can read the current in the coil on a meter. The current that circulates round the surface of the iron, the bound current of its [magnetization](magnetization.md), is far larger and can't be read on any meter. To find the magnetic field you need both, and the second depends on the field you are looking for.

The field $\vec H$ is a way round this circle. It combines the magnetic field and the magnetization so that the bound currents drop out of [Ampere's law](../magnetostatics/amperes-law.md), and only the currents sent through wires are left. In symmetric arrangements $\vec H$ follows from the current in the coil alone, whatever the material.

As with any shortcut, it's worth knowing what it is not. The field that acts on a moving charge, and whose changing flux induces voltages, is $\vec B$. $\vec H$ is an auxiliary quantity, extremely useful for calculations.

## Definition

Divide the current into two parts. **Free current**, with density $\vec J_\text{f}$ in $\mathrm{A/m^2}$, is carried by charge that moves through the material, as in a wire. **Bound current**, $\vec J_\text{b} = \nabla\times\vec M$, comes from the atomic moments, whose density is the magnetization $\vec M$ in $\mathrm{A/m}$. For steady currents Ampere's law contains both:

$$
\frac{1}{\mu_0}\nabla\times\vec B = \vec J_\text{f} + \nabla\times\vec M
$$

Move the second [curl](../../geometry/vector-and-tensor-calculus/curl.md) to the left. Since $\mu_0$ is constant,

$$
\nabla\times\left(\frac{\vec B}{\mu_0} - \vec M\right) = \vec J_\text{f}
$$

The quantity in brackets is the **auxiliary field**

$$
\vec H = \frac{\vec B}{\mu_0} - \vec M,\qquad \vec B = \mu_0(\vec H + \vec M)
$$

and it satisfies

$$
\nabla\times\vec H = \vec J_\text{f}
$$

Integrate over a surface $S$ with edge $C$ and use [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md):

$$
\oint_C\vec H\cdot\dd\vec\ell = I_\text{f}
$$

The circulation of $\vec H$ round a closed path equals the free current through it. The unit of $\vec H$ is $\mathrm{A/m}$, like that of $\vec M$. In vacuum $\vec M = 0$ and $\vec H = \vec B/\mu_0$, so there the two fields carry the same information.

No property of the material has been assumed. The equations hold for a permanent magnet as for a piece of copper. The only restriction is that the currents are steady; with changing fields a further term, the *displacement current*, appears.

**Names.** Many books call $\vec H$ the "magnetic field" or "magnetic field strength" and $\vec B$ the "magnetic induction" or "magnetic flux density". In this wiki "magnetic field" means $\vec B$.

## What H does not tell you

It is tempting to say that $\vec H$ is the field of the free currents alone. In general it isn't. The curl of a field does not determine it: the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) counts too. From $\nabla\cdot\vec B = 0$,

$$
\nabla\cdot\vec H = -\nabla\cdot\vec M
$$

So $\vec H$ has sources wherever $\vec M$ begins, ends or spreads out. They play the part of magnetic charges, with density $-\nabla\cdot\vec M$ in the volume and $\vec M\cdot\vers n$ on a surface with outward normal $\vers n$, just as $\vec P$ produces bound electric charge. These **poles** are a mathematical device, since no single magnetic charge has been found, but they explain the behaviour of magnets well.

Where there are no free currents, $\nabla\times\vec H = 0$. There $\vec H$ behaves like an electrostatic field, running from the positive poles to the negative ones.

![Left: a cylindrical bar magnet of length 5 cm and radius 1 cm with uniform magnetization, and the fields on its axis. B is continuous through the end faces; H jumps there and, inside the magnet, points against M. Outside, the two curves coincide (drawn slightly apart). Right: an iron ring with a coil and a narrow gap, and how the circulation of H is shared: most of it is spent in 1 mm of air](../../../figures/electromagnetism/fields-in-matter/h-in-magnet-and-ring.svg)

## Conditions at a surface

Let $\vers n$ point from medium 1 to medium 2.

**Normal component of B.** Take a flat box across the surface, with faces of area $A$ and negligible height. The flux of $\vec B$ out of it is zero, so $B_{2n}A - B_{1n}A = 0$:

$$
B_{2n} = B_{1n}
$$

**Tangential component of H.** Take a narrow rectangle with two sides of length $\ell$ parallel to the surface, one in each medium, and negligible height. If a free current flows on the surface, with density $K_\text{f}$ (in $\mathrm{A/m}$) perpendicular to the rectangle, the current enclosed is $K_\text{f}\ell$. Hence $|H_{2t} - H_{1t}| = K_\text{f}$ or, with directions,

$$
\vers n\times(\vec H_2 - \vec H_1) = \vec K_\text{f}
$$

Without free surface current the tangential component of $\vec H$ is continuous. The normal component of $\vec H$ and the tangential one of $\vec B$ generally jump.

## Linear materials

To find $\vec B$ from $\vec H$ one needs to know how the material responds. In many materials, in fields that are not too strong, the magnetization is proportional to the field and parallel to it:

$$
\vec M = \chi_m\vec H,\qquad \vec B = \mu_0(1 + \chi_m)\vec H = \mu\vec H
$$

The pure number $\chi_m$ is the **magnetic susceptibility**, $\mu_r = 1 + \chi_m$ the **relative permeability** and $\mu = \mu_0\mu_r$ the **permeability**. For most substances $|\chi_m|$ is very small, and $\vec B$ is almost $\mu_0\vec H$. In iron $\vec M$ can be thousands of times larger than $\vec H$, but it is not proportional to it and depends on the past history of the sample. A "permeability" of iron is then only the ratio $B/\mu_0H$ under stated conditions.

## Worked examples

**A wire in an iron pipe.** A long straight wire carrying $I = 10\unit A$ runs along the axis of an iron pipe. By symmetry $\vec H$ circles the wire, and on a circle of radius $r$, $H = I/2\pi r$. At $r = 5.0\unit{mm}$ this is $318\unit{A/m}$, whether the point is in air or in iron. In air, $B = \mu_0H = 0.40\unit{mT}$. If the iron has $\mu_r = 500$ at this field, $B = 0.20\unit T$ inside it.

**An iron ring.** A ring of mean radius $10\unit{cm}$ is wound with $N = 500$ turns carrying $0.50\unit A$. A circle inside the iron is linked with $NI = 250\unit A$:

$$
H = \frac{NI}{2\pi r} = \frac{250\unit A}{0.628\unit m} = 398\unit{A/m}
$$

Without iron, $B$ would be $0.50\unit{mT}$. Suppose that a measurement in the iron gives $B = 1.2\unit T$. Then

$$
M = \frac{B}{\mu_0} - H = 9.55\times10^5\unit{A/m} - 398\unit{A/m} \approx 9.5\times10^5\unit{A/m}
$$

Practically all of the field comes from the iron. The coil supplies only the small $\vec H$ that keeps the atomic moments in line. The ratio $B/\mu_0H$ is $2400$.

**The same ring with a gap.** Now cut a gap of width $g = 1.0\unit{mm}$. If the gap is narrow, the field lines cross it without spreading much, and since the normal component of $\vec B$ is continuous, $B$ is the same in iron and air. But $H$ is $B/\mu_0\mu_r$ in the iron, of length $\ell = 0.627\unit m$, and $B/\mu_0$ in the gap. Treating $\mu_r = 2400$ as constant, the circulation gives

$$
\frac{B}{\mu_0}\left(\frac{\ell}{\mu_r} + g\right) = NI\quad\Rightarrow\quad B = \frac{\mu_0NI}{\ell/\mu_r + g} = 0.25\unit T
$$

One millimetre of air cuts the field to about a fifth. In the iron $H = 83\unit{A/m}$, in the gap $1.98\times10^5\unit{A/m}$. The gap uses $198\unit A$ of the $250\unit A$ available, as the figure shows. In reality $\mu_r$ also changes with the field, so this is an estimate.

**A magnet without free current.** For the bar magnet of the page on magnetization, with $M = 1.0\times10^6\unit{A/m}$, the field on the axis at the centre is $B = 1.17\unit T$. So

$$
H = \frac{1.17\unit T}{\mu_0} - M = -7\times10^4\unit{A/m}
$$

opposite to $\vec M$. Just inside an end face it reaches $-0.51M$, and just outside it is $+0.49M$: the jump equals $M$, the pole density of the face. For this reason $\vec H$ inside a magnet is called the **demagnetizing field**. For a uniformly magnetized sphere $\vec B = \tfrac23\mu_0\vec M$, so $\vec H = -\tfrac13\vec M$.

## Checks

- **Dimensions.** $B/\mu_0$ is in $\mathrm{T/(T\,m/A) = A/m}$, and $\oint\vec H\cdot\dd\vec\ell$ in $\mathrm A$.
- **No free current in the magnet.** Follow the axis of the bar and close the path far away. The negative $H$ inside and the positive $H$ outside must add up to zero circulation. That is why $\vec H$ has to reverse, while $\vec B$ does not.
- **Gap limits.** For $g \to 0$ the ring formula returns to $B = \mu_0\mu_rNI/\ell$. For $\mu_r\to\infty$ it gives $B = \mu_0NI/g$, independent of the iron.
- **Perfect diamagnet.** With $\chi_m = -1$, $\vec M = -\vec H$ and $\vec B = 0$, the behaviour of the interior of a [superconductor](../../condensed-matter-physics/superconductivity/superconductivity-phenomenology.md) in a weak field.

## Common mistakes

- **Saying "no free current, so $\vec H = 0$".** The bar magnet is the counterexample.
- **Using $\vec H$ in the force law.** The force on a charge is $q\vec v\times\vec B$.
- **Applying $\oint\vec H\cdot\dd\vec\ell = I_\text{f}$ without symmetry.** The law is always true for steady currents, but it gives $\vec H$ at each point only if the coil *and* the material share the symmetry. A short iron rod in a coil has poles at its ends that reduce $\vec H$ inside it.
- **Using $\vec B = \mu\vec H$ for a permanent magnet.** There $\vec B$ and $\vec H$ may even point in opposite directions.
- **Mixing unit systems.** In Gaussian units $\vec B = \vec H + 4\pi\vec M$, and formulas can't be copied across.

## Connections

This page rewrites the Ampere's law of [magnetization](magnetization.md) in terms of free current, as the *electric displacement* does for Gauss's law. The parallel isn't exact: $\vec H$ corresponds to $\vec D$ in its use, but among the averaged true fields $\vec B$ goes with $\vec E$. The susceptibility is calculated in *diamagnetism and paramagnetism*, the relation between $\vec B$ and $\vec H$ in iron is the hysteresis loop of *ferromagnetism*, and the two surface rules are used in *boundary conditions at interfaces*.
