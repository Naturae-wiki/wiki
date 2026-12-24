---
id: relativity/foundations-of-general-relativity/equivalence-principle
title: Equivalence principle
summary: Locally, gravitation is indistinguishable from acceleration, and inertial and gravitational mass are equal.
prerequisites: []
tags: [general-relativity, gravitation, equivalence-principle, free-fall]
aliases: [principio di equivalenza]
references:
  - title: Equivalence principle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Equivalence_principle
    license: CC-BY-SA-4.0
    note: Weak, Einstein and strong forms; historical bounds on the Eötvös parameter; Einstein's falling-observer remark.
  - title: Pound–Rebka experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pound%E2%80%93Rebka_experiment
    license: CC-BY-SA-4.0
    note: 22.5 m path, predicted and measured shifts, 10 percent (1960) and 1 percent (1964) precision.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Drop a hammer and a feather on the Moon and they land together. Every body, whatever it is made of, falls with the same acceleration in a given gravitational field. Einstein read this ordinary fact as a clue: if everything falls the same way, then an observer falling along with the objects sees nothing fall at all, and gravity seems to vanish. Conversely, an observer in a box pushed by a rocket in empty space sees released objects "fall" towards the floor, all at the same rate, exactly as on the Earth. The **equivalence principle** says that, in a small enough region, these situations cannot be told apart by any experiment. Gravity is then not a force like the others but a property of the reference frames in which bodies move freely. That idea is the foundation of general relativity.

## Statement

The principle comes in three strengths, each containing the previous one.

- **Weak equivalence principle (universality of free fall).** The trajectory of a small, uncharged test body in a gravitational field depends only on its initial position and velocity, not on its mass, composition or internal structure. In Newtonian language, the gravitational mass $m_\text{g}$ and the [inertial mass](../../mechanics/newtonian-dynamics/inertial-and-gravitational-mass.md) $m_\text{i}$ have the same ratio for every body, and units are chosen so that $m_\text{g}=m_\text{i}$.
- **Einstein equivalence principle.** The weak principle holds, and in a freely falling, non-rotating laboratory small enough that the field is uniform across it, every non-gravitational experiment (mechanics, electromagnetism, atomic physics) gives the same result as in an inertial frame of special relativity, wherever and whenever it is done.
- **Strong equivalence principle.** The same is true for gravitational experiments too, and for bodies held together by their own gravity, such as planets and stars.

The tests are quantified by the **Eötvös parameter** of two bodies $A$ and $B$ falling in the same field with accelerations $a_A$ and $a_B$:

$$
\eta=\frac{2\,|a_A-a_B|}{a_A+a_B},
$$

a pure number, equal to the difference of the two ratios $m_\text{g}/m_\text{i}$ divided by their mean. The weak principle says $\eta=0$.

## Why free fall removes gravity

Take bodies of masses $m_\text{i}=m_\text{g}$ in a uniform field $\vec g$ (units $\mathrm{m/s^2}$), with other forces $\vec F$ acting as well. In an inertial frame, [Newton's second law](../../mechanics/newtonian-dynamics/newtons-laws.md) reads

$$
m_\text{i}\,\ddot{\vec r}=m_\text{g}\,\vec g+\vec F .
$$

Now describe the motion from a box that falls freely, with position $\vec R(t)=\vec R_0+\vec V_0t+\tfrac12\vec gt^2$. The position relative to the box is $\vec r\,'=\vec r-\vec R$, so $\ddot{\vec r}\,'=\ddot{\vec r}-\vec g$ and

$$
m_\text{i}\,\ddot{\vec r}\,'=(m_\text{g}-m_\text{i})\,\vec g+\vec F=\vec F .
$$

The gravitational term cancels exactly, for every body at once, because $m_\text{g}=m_\text{i}$. Inside the box the laws of motion are those of an inertial frame with no gravity. Run the argument backwards and a box accelerating with $-\vec g$ in empty space shows a [fictitious force](../../mechanics/kinematics/fictitious-forces.md) $m_\text{i}\vec g$ on everything, indistinguishable from weight. If the ratio differed between materials, the cancellation would fail for some of them and a falling observer could detect the field: this is why the weak principle is the experimental heart of the whole idea.

![Einstein's elevator: (a) a box at rest on the Earth and (b) a box accelerated at $g$ by a rocket in empty space give identical results for a released ball. (c) In a large freely falling box, balls side by side drift together (solid arrows) and balls one above the other drift apart twice as fast (dashed arrows), because each falls towards the Earth's centre: these tidal effects show that the equivalence holds only locally](../../../figures/relativity/foundations-of-general-relativity/elevator-and-tides.svg)

## Why "locally": tidal effects

A real field is not uniform. The cancellation above leaves behind the difference between the field at a body and at the box's centre, $\vec g(\vec r)-\vec g(\vec R)$. For the Earth, with $g=GM/R^2$ at distance $R$ from the centre, two bodies a small distance $\Delta x$ apart horizontally fall along lines that meet at the centre, so they approach each other with relative acceleration $g\,\Delta x/R$. Two bodies a vertical distance $\Delta z$ apart separate with relative acceleration $2g\,\Delta z/R$, since $\dd g/\dd R=-2g/R$. These are the [tidal](../../mechanics/gravitation-and-central-forces/tides.md) accelerations, and no choice of frame removes them, because they differ from place to place. They set the size of a "small enough" laboratory: its size and the duration of the experiment must make the tidal effects smaller than the precision of the measurement. In general relativity these unremovable relative accelerations are exactly what spacetime curvature describes.

For a box $1\unit{m}$ across at the Earth's surface, with $g=9.81\unit{m/s^2}$ and $R=6.37\times10^6\unit{m}$, the horizontal relative acceleration is $9.81\times1/6.37\times10^6\approx1.5\times10^{-6}\unit{m/s^2}$. In one second of free fall the two bodies close in by $\tfrac12\times1.5\times10^{-6}\times1^2\approx0.8\unit{\mu m}$: invisible to the eye, measurable with care.

## Worked example: gravitational redshift

Light climbing out of a gravitational field loses frequency, and the equivalence principle gives the size of the effect without any theory of gravity. Put an emitter on the floor of a box accelerating upwards at $g$ in empty space, and a receiver at height $h$. Light emitted when the box is momentarily at rest takes $t\approx h/c$ to reach the receiver, which by then moves away at $v=gt=gh/c$. The [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md) for $v\ll c$ gives a received frequency lower by

$$
\frac{\Delta\nu}{\nu}\approx-\frac{v}{c}=-\frac{gh}{c^2}.
$$

By equivalence, the same shift appears between the bottom and top of a tower on the Earth. In terms of the [gravitational potential](../../mechanics/gravitation-and-central-forces/gravitational-potential.md) difference $\Delta\Phi=gh$, the result is $\Delta\nu/\nu=-\Delta\Phi/c^2$. The dimensional check: $gh$ is in $\mathrm{m^2/s^2}$, as is $c^2$, so the ratio is a pure number.

Pound and Rebka used a $22.5\unit{m}$ path in a building at Harvard, with $14.4\unit{keV}$ gamma rays from iron-57. The prediction is

$$
\frac{gh}{c^2}=\frac{9.81\times22.5}{(3.00\times10^8)^2}=\frac{221}{9.00\times10^{16}}\approx2.5\times10^{-15}.
$$

In 1960 they measured $(2.56\pm0.25)\times10^{-15}$, agreement within 10 percent, improved to 1 percent by Pound and Snider in 1964.

The same reasoning, applied to clocks, says a clock higher in the potential runs faster by $\Delta\Phi/c^2$. For a satellite at $26\,600\unit{km}$ from the Earth's centre, the potential difference from the ground is $GM(1/R_\text{E}-1/r)=3.99\times10^{14}\times(1/6.37\times10^6-1/2.66\times10^7)\approx4.8\times10^7\unit{m^2/s^2}$, so its clock gains $4.8\times10^7/9.0\times10^{16}\approx5.3\times10^{-10}$, about $46\unit{\mu s}$ a day from gravity alone, before the opposite effect of its orbital speed is included.

## Checks and limiting cases

- **Bending of light.** In the accelerating box, a light ray crossing a width $L$ horizontally falls by $\tfrac12g(L/c)^2$, so gravity must bend light too. For $L=1\unit{m}$ that is $\tfrac12\times9.81\times(3.3\times10^{-9}\unit{s})^2\approx5\times10^{-17}\unit{m}$, far too small to see in a laboratory. For starlight passing the Sun, this argument alone gives only half the deflection that general relativity predicts and that is observed; the other half comes from the curvature of space, which the principle does not capture.
- **Uniform field.** When $\nabla\vec g=0$ the tidal terms vanish and the equivalence becomes exact over any region.
- **No gravity.** With $\vec g=0$ the freely falling box is just an inertial frame, and the statement reduces to special relativity.

## Experimental status

Torsion balances have tested the weak principle with steadily improving precision: Eötvös reached $\eta\sim10^{-9}$ in experiments from 1908, Roll, Krotkov and Dicke about $10^{-11}$ in 1964, Braginsky and Panov $10^{-12}$ in 1972, and later torsion-balance experiments a few parts in $10^{14}$. The MICROSCOPE satellite, comparing test masses of titanium alloy and platinum alloy in Earth orbit, reached the $10^{-15}$ level. Lunar laser ranging shows that the Earth and the Moon, whose gravitational self-energies differ, fall towards the Sun alike, a test of the strong principle. No violation has been found.

## Common mistakes

- **"Gravity is the same as acceleration" everywhere.** Only locally. Over a region where the field varies, tidal effects reveal real gravity, and no accelerating frame mimics the field of a planet over its whole extent.
- **Ignoring rotation.** A freely falling laboratory must also not rotate; otherwise centrifugal and Coriolis forces appear.
- **Applying it to charged bodies or to large ones.** The weak principle speaks of small, uncharged test bodies; a charge interacts with its own field, and a large body feels tidal forces.
- **Thinking $m_\text{g}=m_\text{i}$ is a definition.** It is an experimental fact, tested to parts in $10^{15}$; Newtonian theory would work equally well with a different ratio for each material.
- **Taking the redshift as evidence of curvature.** The redshift follows from the principle alone, in any theory that respects it; light bending at the full observed value and the precession of orbits are what need curvature.

## Connections

The page builds on Newtonian ideas: [free fall](../../mechanics/kinematics/free-fall.md), [non-inertial frames](../../mechanics/kinematics/non-inertial-frames.md), [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md) and the equality of [inertial and gravitational mass](../../mechanics/newtonian-dynamics/inertial-and-gravitational-mass.md). It sets up the next steps of general relativity. Since freely falling frames are the local inertial frames, and they differ from point to point, spacetime is described by a metric that is flat only locally, the subject of *curved spacetime and the metric*. The tidal accelerations that the principle cannot remove become the curvature that the *Einstein field equations* link to matter and energy.
