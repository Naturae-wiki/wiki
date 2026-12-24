---
id: nuclear-physics/nuclear-models/deformed-nuclei
title: Deformed nuclei
summary: Nuclei with non-spherical shapes show rotational bands and large quadrupole moments.
prerequisites:
  - nuclear-physics/nuclear-models/collective-model
  - nuclear-physics/nuclear-properties/nuclear-electromagnetic-moments
tags: [nuclear-physics, nuclear-deformation, rotational-bands, quadrupole-moment, nilsson-model]
aliases: [nuclei deformati, deformazione nucleare]
references:
  - title: Ab initio computations of strongly deformed nuclei around 80Zr
    author: B. S. Hu, Z. H. Sun, G. Hagen, T. Papenbrock
    url: https://arxiv.org/abs/2405.05052
    license: CC-BY-4.0
    note: Checked that the ratio of the 4+ and 2+ energies and B(E2) are the standard signs of deformation, and the definition of the deformation parameter with R = 1.2 A^(1/3) fm.
  - title: "Moments of inertia in light deformed nuclei: pairing and mean-field impacts"
    author: V. O. Nesterenko, M. A. Mardyban, P.-G. Reinhard, A. Repko, J. Kvasil
    url: https://arxiv.org/abs/2304.10873
    license: CC-BY-4.0
    note: Checked the rotational energy formula and that pairing lowers the moment of inertia while deformation raises it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Between the closed shells there are wide regions, the rare earths and the actinides above all, where nuclei are not spheres. Most of them are **prolate**, stretched like a rugby ball, with one axis some 20 to 35 percent longer than the other two. No microscope shows this shape. It is inferred from three kinds of measurement: the pattern of the excited states, the electric quadrupole moment, and the speed at which gamma rays are emitted. This page shows how each one is connected to the shape, and tests on one nucleus whether they agree.

## The idea in words

A nucleon in an orbit does not fill space evenly. If a shell is full, the orbits together make a sphere. If it is partly full, the occupied orbits can share a preferred direction, and the average potential created by all the nucleons stretches along it. The stretched potential in turn lowers the energy of just those orbits. When enough nucleons take part, the nucleus gains energy by staying deformed.

Such a nucleus has an orientation, so it can rotate, and each internal state becomes the lowest member of a family of states that differ only in the speed of rotation. This is a **rotational band**.

The picture has two frames of reference. In the **intrinsic frame**, attached to the nucleus, the shape is fixed and the charge distribution is elongated. In the **laboratory frame** the axis points in all directions with certain probabilities, and only averages can be measured. Most mistakes about deformed nuclei come from mixing the two.

## Precise statement

**Shape.** For a nucleus with a symmetry axis, the distance of the surface from the centre at the angle $\theta'$ from that axis is $R(\theta')=R_0[1+\beta\,Y_{20}(\theta')]$. Here $R_0=1.2A^{1/3}\unit{fm}$ is the radius of the sphere, $A$ the mass number, $Y_{20}$ the spherical harmonic and $\beta$ the dimensionless **deformation parameter**, positive for a prolate and negative for an *oblate* (flattened) shape.

**Intrinsic quadrupole moment.** To first order in $\beta$, with $Z$ protons,

$$
Q_0=\frac{3}{\sqrt{5\pi}}\,ZR_0^2\,\beta .
$$

**Bands.** Let $I$ be the nuclear spin and $K$ its projection on the symmetry axis. A band has a fixed $K$ and

$$
E_I=E_0+\frac{\hbar^2}{2\mathcal I}\left[I(I+1)-K^2\right],\qquad I=K,\;K+1,\;K+2,\dots
$$

with $\mathcal I$ the moment of inertia about an axis perpendicular to the symmetry axis. For $K=0$ in the ground state of an even-even nucleus only $I=0,2,4,\dots$ occur, as shown for the [collective model](collective-model.md).

**Measured quadrupole moment.** In the state $I$ of a band $K$,

$$
Q=\frac{3K^2-I(I+1)}{(I+1)(2I+3)}\,Q_0 .
$$

## Derivations

**Quadrupole moment from the shape.** The page on [electromagnetic moments](../nuclear-properties/nuclear-electromagnetic-moments.md) found $Q_0=\tfrac25Z(c^2-a^2)$ for a uniform spheroid of half-axis $c$ along the symmetry axis and $a$ across it. For small deformation, $Y_{20}(0)=\sqrt{5/4\pi}$ gives $c=R_0(1+\epsilon)$ with $\epsilon=\sqrt{5/4\pi}\,\beta$. Constant volume requires $a=R_0(1-\epsilon/2)$. Then $c^2-a^2\approx3\epsilon R_0^2$, and $Q_0=\tfrac65ZR_0^2\sqrt{5/4\pi}\,\beta$, which is the formula above.

**Energy of a band.** The total spin is $\vec I=\vec{\mathcal R}+\vec\jmath$, where $\vec\jmath$ belongs to the internal motion and $\vec{\mathcal R}$ to the rotation. Turning a quantum object about its own symmetry axis changes nothing, so $\vec{\mathcal R}$ is perpendicular to that axis and the component $K$ comes entirely from $\vec\jmath$. Neglect the perpendicular part of $\vec\jmath$. Then $\mathcal R^2=I^2-K^2$, whose quantum value is $\hbar^2[I(I+1)-K^2]$, and the energy is $\mathcal R^2/2\mathcal I$. The projection of a vector cannot exceed its length, so the band starts at $I=K$.

**From the intrinsic to the measured moment.** The laboratory moment is taken in the substate with projection $I$ along $z$. For a symmetric charge distribution whose axis makes the angle $\theta$ with $z$, only the average

$$
Q=Q_0\,\Big\langle\tfrac12(3\cos^2\theta-1)\Big\rangle
$$

survives. Two cases can be done by elementary integration, with $u=\cos\theta$.

*Lowest state of a band, $I=K$.* The probability density of the axis is proportional to $(1+u)^{2I}$: the axis prefers to point along the spin, but is not fixed to it. Using $w=1+u$, the integrals of $w^{2I+n}$ from $0$ to $2$ are $2^{2I+n+1}/(2I+n+1)$, so

$$
\langle w\rangle=\frac{2(2I+1)}{2I+2},\qquad\langle w^2\rangle=\frac{4(2I+1)}{2I+3},
$$

$$
\tfrac12\left(3\langle w^2\rangle-6\langle w\rangle+2\right)=\frac{I(2I-1)}{(I+1)(2I+3)} .
$$

*Rotation without internal spin, $K=0$.* Now the density is $|Y_{II}|^2\propto(1-u^2)^I$, for which $\langle u^2\rangle=1/(2I+3)$. The average is $-I/(2I+3)$. It is negative: a prolate nucleus turning end over end sweeps out a flattened distribution.

Both results agree with the general formula, which follows from the rules for [tensor operators](../../quantum-mechanics/angular-momentum/tensor-operators.md).

**Gamma rays.** A rotating charged spheroid radiates electric quadrupole photons, and the strength of the transition measures $Q_0$ directly. For the first step of an even-even band,

$$
B(E2;0^+\to2^+)=\frac5{16\pi}\,e^2Q_0^2 ,
$$

where $B(E2)$, the *reduced transition probability*, is the squared matrix element of the quadrupole operator and $e$ the elementary charge. We quote this result without proof. It gives $Q_0$ for nuclei of spin zero, whose own quadrupole moment vanishes.

## Worked example: hafnium-177

This nucleus has $Z=72$, a ground state with $I^\pi=\tfrac72^-$ and a measured moment $Q=3.37\unit{b}$ ($1\unit{b}=100\unit{fm^2}$).

**Shape from the moment.** With $I=K=\tfrac72$ the factor is $3.5\times6/(4.5\times10)=0.467$, so $Q_0=7.22\unit{b}$. The radius is $R_0=6.74\unit{fm}$, and the first-order formula gives

$$
\beta=\frac{\sqrt{5\pi}\times722\unit{fm^2}}{3\times72\times(6.74\unit{fm})^2}=0.29 .
$$

Solving $Q_0=\tfrac25Z(c^2-a^2)$ exactly, at fixed volume, gives $c=7.97\unit{fm}$ and $a=6.20\unit{fm}$, a ratio of $1.29$.

**Independent check.** The neighbours hafnium-176 and hafnium-178 have $B(E2;0^+\to2^+)=5.42$ and $4.74\unit{e^2b^2}$. The formula gives $Q_0=7.38$ and $6.90\unit{b}$, with mean $7.14\unit{b}$. One number comes from a static moment and the other from transition strengths. They differ by $1\%$.

**The band.** The spacing between $I=\tfrac72$ and $\tfrac92$ is $113.0\unit{keV}$ and must equal $9\hbar^2/2\mathcal I$, so $\hbar^2/2\mathcal I=12.55\unit{keV}$. The next levels are then predicted:

| $I$ | $\tfrac{11}2$ | $\tfrac{13}2$ | $\tfrac{15}2$ | $\tfrac{17}2$ |
|---|---|---|---|---|
| predicted (keV) | 251.0 | 414.1 | 602.4 | 815.7 |
| measured (keV) | 249.7 | 409.4 | 591.3 | 794.4 |

The error grows from $0.5\%$ to $2.7\%$. A second band, with $K=\tfrac92$ and positive parity, starts at $321\unit{keV}$. It has another odd neutron orbit in the same rotating shape.

**Moment of inertia.** $\mathcal I=39.8\,\hbar^2/\mathrm{MeV}$, against $86.2$ for a rigid spheroid of these dimensions. As in even nuclei, pairing keeps the value near half of the rigid one.

![Left: two rotational bands of hafnium-177, with K = 7/2 and K = 9/2; solid lines are measured levels, dashed lines the rotor formula fixed by the first spacing. Right: deformation parameter from measured transition strengths. In samarium (circles) and erbium (squares) it rises steeply around 90 neutrons; tungsten (triangles) falls slowly beyond 102; lead (diamonds), near the closed shell of 126, stays below 0.06](../../../figures/nuclear-physics/nuclear-models/hafnium-bands-and-deformation.svg)

## Which orbits, and where

In a deformed potential a nucleon's total angular momentum $j$ is no longer conserved, but its projection $\Omega$ on the symmetry axis is. The energies of the $2j+1$ substates, equal in a sphere, separate. To first order the shift is proportional to the quadrupole moment of the orbit with reversed sign, that is, for a prolate shape, to $+\beta\,[3\Omega^2-j(j+1)]$. Orbits with small $\Omega$, which run along the axis, go down; those with $\Omega=j$, around the equator, go up. Calculating the levels as functions of $\beta$ is the *Nilsson model*. The odd nucleon occupies one of them, and normally $K=\Omega$ for the ground state. That is how the spins of deformed odd nuclei are explained.

The right half of the figure shows that deformation arrives suddenly. Between samarium-148 and samarium-152, only four neutrons apart, $\beta$ goes from $0.14$ to $0.31$.

## Checks

- **Dimensions.** $ZR_0^2$ is an area, like $Q_0$. $\hbar^2/\mathcal I$ is an energy.
- **Spin zero and one half.** The formula gives $Q=0$ for $I=K=\tfrac12$ and for $I=0$, as angular momentum requires.
- **Classical limit.** For $I=K\to\infty$ the factor tends to $1$: the axis lines up with the spin.
- **Spherical limit.** If $\beta\to0$, $Q_0$ and $B(E2)$ vanish, and there is no band.

## Common mistakes and limits

- **Equating a zero moment with a sphere.** Hafnium-178 has $I=0$ and no measurable $Q$, yet $\beta=0.28$.
- **Expecting a prolate nucleus always to have $Q>0$.** In the $2^+$ state of a prolate even-even nucleus $Q=-\tfrac27Q_0$.
- **Using the band formula for $K=\tfrac12$.** The neglected coupling between $\vec\jmath$ and the rotation (the *Coriolis* effect) then contributes at first order and shifts alternate levels. For larger $K$ it mixes bands and causes part of the deviations seen above.
- **Taking the shape as rigid.** The surface fluctuates, and some nuclei have two shapes at nearly the same energy. A few have no symmetry axis or are slightly pear-shaped, and need more parameters than $\beta$.

## Connections

This page joins the [collective model](collective-model.md), the orbits of the [shell model](nuclear-shell-model.md) and the moments of [nuclear electromagnetic moments](../nuclear-properties/nuclear-electromagnetic-moments.md). The enhanced quadrupole transitions are among the gamma rays described in *Gamma decay*, and at low energy they compete with *Internal conversion*. A much larger stretching leads to *Nuclear fission*.
