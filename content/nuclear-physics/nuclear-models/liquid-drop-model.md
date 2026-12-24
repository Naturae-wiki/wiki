---
id: nuclear-physics/nuclear-models/liquid-drop-model
title: Liquid drop model
summary: Treats the nucleus as an incompressible charged droplet, explaining binding energies and fission.
prerequisites:
  - nuclear-physics/nuclear-properties/semi-empirical-mass-formula
tags: [nuclear-physics, liquid-drop, surface-tension, fissility, deformation]
aliases: [modello a goccia, modello a goccia di liquido]
references:
  - title: Nuclear fission
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_fission
    license: CC-BY-SA-4.0
    note: Checked the 1939 papers of Meitner and Frisch and of Bohr and Wheeler, the competition of surface and Coulomb energy, the barrier of about 6 MeV near A = 240, and the unequal fragments.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A large nucleus behaves in many ways like a drop of liquid. It has nearly the same density whatever its size, it has a surface that costs energy, and it can change shape without changing volume. Unlike a drop of water, it also carries a strong electric charge. The **liquid drop model** takes this picture literally. For a spherical drop it gives the main terms of the [semi-empirical mass formula](../nuclear-properties/semi-empirical-mass-formula.md). Once the drop is allowed to change shape, the same two constants say something new: which nuclei hold together as spheres, why heavy ones can split in two, and why they usually do not do so at once.

## The idea in words

Two forces compete over the shape of the drop.

- **Surface tension** pulls it towards a sphere, the shape with the least surface for a given volume.
- **Electric repulsion** between the protons pushes it away from a sphere, because stretching the drop moves the charges farther apart.

In a light nucleus the charge is small and the surface wins easily. Since the Coulomb energy grows roughly as $Z^2$ and the surface energy only as $A^{2/3}$, the balance shifts as nuclei become heavier. Beyond a certain charge a sphere would be unstable, and the slightest stretching would grow until the drop broke apart.

## How far the analogy goes

| | Water drop | Nucleus |
|---|---|---|
| Constant density | molecules in contact | $R = r_0A^{1/3}$, with $r_0\approx1.2\unit{fm}$ |
| Energy to remove a particle from the bulk | about $0.4\unit{eV}$ per molecule | $a_v = 15.8\unit{MeV}$ per nucleon |
| Surface energy per unit area | $0.07\unit{J/m^2}$ | about $1\unit{MeV/fm^2} = 1.6\times10^{17}\unit{J/m^2}$ |

In both cases the particles attract only near neighbours. This makes the energy proportional to the number of particles, with a correction for those at the surface. There is one deep difference. Molecules in a liquid are nearly localized and collide all the time. Nucleons are quantum particles that move through the whole nucleus with few collisions, because the states into which they could scatter are already occupied. The drop describes average, bulk properties, and says nothing about the orbits of single nucleons.

## Precise statement

Let the nucleus have $Z$ protons, mass number $A$ and uniform density. At fixed volume, only two terms of the mass formula depend on the shape. For a sphere they are

$$
E_{s0} = a_sA^{2/3},\qquad E_{c0} = a_c\frac{Z(Z-1)}{A^{1/3}},
$$

with $a_s = 18.3\unit{MeV}$ and $a_c = 0.714\unit{MeV}$, the coefficients used on the mass formula page. Define $B_s$ as the surface area of the deformed drop divided by that of the sphere, and $B_c$ as the corresponding ratio of electrostatic energies. Both are pure numbers. The energy needed to deform the drop is

$$
\Delta E = E_{s0}\,(B_s-1)+E_{c0}\,(B_c-1).
$$

The volume, asymmetry and pairing terms cancel, because the model assumes that they do not depend on shape.

The result to be derived is a simple criterion. The spherical shape is stable against small deformations if the **fissility parameter**

$$
x = \frac{E_{c0}}{2E_{s0}}\approx\frac{a_c}{2a_s}\,\frac{Z^2}{A}
$$

is smaller than $1$. With the coefficients above, this means $Z^2/A<2a_s/a_c\approx51$.

## Derivation: stretching the sphere

Take a prolate spheroid, an ellipse rotated about its long axis, with half-length $c$ along the axis and $a$ across it, $c>a$. Its volume equals that of the sphere of radius $R$, so $a^2c = R^3$. Let $e = \sqrt{1-a^2/c^2}$ be the eccentricity. Combining the two relations gives $c = R(1-e^2)^{-1/3}$ and $a = R(1-e^2)^{1/6}$.

**Surface.** The area of a prolate spheroid is $2\pi a^2+2\pi ac\,\arcsin(e)/e$. Dividing by $4\pi R^2$,

$$
B_s = \frac12\left[(1-e^2)^{1/3}+(1-e^2)^{-1/6}\,\frac{\arcsin e}{e}\right].
$$

Now expand for small $e$. The factors are $(1-e^2)^{1/3}\approx1-\tfrac13e^2-\tfrac19e^4$, $(1-e^2)^{-1/6}\approx1+\tfrac16e^2+\tfrac7{72}e^4$ and $\arcsin(e)/e\approx1+\tfrac16e^2+\tfrac3{40}e^4$. The terms in $e^2$ cancel, as they must if the sphere has the least area, and $B_s\approx1+\tfrac2{45}e^4$.

**Coulomb.** Potential theory gives the electrostatic energy of a uniformly charged ellipsoid. For a spheroid with charge $Q$, and with $\varepsilon_0$ the vacuum permittivity, it reads

$$
E_c = \frac{3Q^2}{40\pi\varepsilon_0}\int_0^\infty\frac{\dd s}{(a^2+s)\sqrt{c^2+s}} .
$$

With $t = \sqrt{c^2+s}$ the integral becomes $\int_c^\infty 2\,\dd t/(t^2-c^2e^2) = 2\,\mathrm{artanh}(e)/(ce)$. For $e\to0$ this is $2/c$, and the energy is the familiar $\tfrac35Q^2/(4\pi\varepsilon_0R)$. Hence

$$
B_c = (1-e^2)^{1/3}\,\frac{\mathrm{artanh}\,e}{e}\approx\left(1-\tfrac13e^2-\tfrac19e^4\right)\left(1+\tfrac13e^2+\tfrac15e^4\right)\approx1-\tfrac1{45}e^4 .
$$

**Balance.** It is convenient to use the fractional stretching $\epsilon = c/R-1\approx e^2/3$. Then $B_s\approx1+\tfrac25\epsilon^2$ and $B_c\approx1-\tfrac15\epsilon^2$, so

$$
\Delta E\approx\frac{\epsilon^2}5\left(2E_{s0}-E_{c0}\right) = \frac25E_{s0}\,(1-x)\,\epsilon^2 .
$$

The energy rises with $\epsilon$ if $x<1$ and falls if $x>1$. This is the criterion stated above.

![Left: a sphere, dashed, and a spheroid of the same volume with axis ratio 4/3. Right: energy change against the half-length c in units of R, from the exact formulas. It has a minimum at the sphere for zirconium-90, dotted, and uranium-238, solid. For a hypothetical nucleus with Z = 130 and A = 310, dashed, the sphere is no longer a minimum](../../../figures/nuclear-physics/nuclear-models/spheroid-deformation-energy.svg)

## Worked example: uranium-238

**Stability of the sphere.** The table on the mass formula page gives $E_{s0} = 702.8\unit{MeV}$ and $E_{c0} = 964.6\unit{MeV}$, so $x = 964.6/1405.6 = 0.69$. The sphere is stable, but not by much. Take an axis ratio $c/a = 4/3$, that is $c/R = (4/3)^{2/3} = 1.21$. The exact formulas give a net cost of only $2.8\unit{MeV}$, the small remainder of a larger increase in surface energy and a decrease in Coulomb energy.

**Energy released by splitting.** Compare the sphere with two equal drops of $Z = 46$, $A = 119$, far apart. Two spheres of half the volume have together $2^{1/3}$ times the surface of the original one, an increase of $182.7\unit{MeV}$. The Coulomb energy drops by $363.6\unit{MeV}$. The net release is $181\unit{MeV}$, close to the $200\unit{MeV}$ that Lise Meitner and Otto Frisch estimated in 1939 when they first compared fission to the division of a drop.

**The barrier.** A stretched drop therefore costs energy at first, yet the final state lies far below the start. In between there must be a maximum, the **fission barrier**. An upper estimate comes from two spheres just touching: with $r_0 = 1.21\unit{fm}$, the value that corresponds to $a_c$, their centres are $11.9\unit{fm}$ apart and their mutual repulsion is $1.44\times46^2/11.9 = 256\unit{MeV}$, which places them $256-181 = 75\unit{MeV}$ above the original nucleus. Real drops pass through smoother shapes joined by a neck, and the measured barrier near $A = 240$ is only about $6\unit{MeV}$. In uranium-235 a captured neutron supplies that much. Without it, the nucleus can split only by quantum tunnelling, which is *spontaneous fission*.

## Checks

**When does splitting release energy?** For two equal fragments, neglecting the difference between $Z^2$ and $Z(Z-1)$, the release is $E_{c0}(1-2^{-2/3})-E_{s0}(2^{1/3}-1)$. It is positive when $E_{c0}>0.70\,E_{s0}$, or $Z^2/A>18$, reached just beyond zirconium-90. Nuclei between about $A = 90$ and uranium could gain energy by splitting, but their barriers are so high that the process is not observed from their ground states.

**No charge.** For $Z\to0$, $x\to0$ and any deformation costs energy, as for an ordinary drop.

**Dimensions.** $a_s$ and $a_c$ are both energies, so $x$, $B_s$ and $B_c$ are pure numbers.

**The end of the chart.** Following the most stable $Z$ for each $A$, the formula reaches $x = 1$ only around $Z\approx145$. The barrier becomes small well before that point, which is one reason why the heaviest elements are short-lived.

## Common mistakes and limits

- **Thinking that $x<1$ forbids fission.** It means only that a small deformation costs energy. Uranium has $x = 0.69$ and still releases about $200\unit{MeV}$ when it splits.
- **Forgetting that volume is fixed.** Stretching along one axis must shrink the others. Otherwise density changes, and the volume term no longer cancels.
- **Using spheroids up to the breaking point.** A spheroid has no neck. The formulas here are good for moderate stretching, not for the top of the barrier.
- **Expecting correct ground-state shapes.** The pure drop makes every known nucleus spherical. Uranium-238 is in fact elongated, because the energy of filled orbits changes with shape by a few MeV, as much as the small cost found above.
- **Expecting equal fragments.** The drop favours symmetric splitting, whereas uranium usually gives one heavier and one lighter fragment. Shell structure is again responsible.

## Connections

Niels Bohr and John Wheeler turned the comparison with a drop into a quantitative theory of fission in 1939. The page rests on [nuclear binding energy](../nuclear-properties/nuclear-binding-energy.md) and on the constant density described under [nuclear size](../nuclear-properties/nuclear-size.md). The barrier and its crossing are the starting point of *Nuclear fission*. The stiffness $2E_{s0}-E_{c0}$ found here returns in the *Collective model*, where the drop vibrates around its equilibrium shape. What the drop leaves out, the individual orbits, is the subject of the *Nuclear shell model*.
