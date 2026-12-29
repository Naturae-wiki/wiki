---
id: planetary-science/magnetospheres-and-tides/mean-motion-resonances-among-satellites
title: Mean-motion resonances among satellites
summary: Why the orbital periods of some moons lock into ratios of small whole numbers, how the three-body Laplace resonance of Io, Europa and Ganymede works, and how tides push moons into resonances and keep them there.
prerequisites: [astrophysics/planetary-systems-and-exoplanets/solar-system-dynamics, planetary-science/magnetospheres-and-tides/tidal-locking-and-spin-orbit-resonance]
tags: [planetary-science, satellites, orbital-resonance, tides, celestial-mechanics]
aliases: [risonanza di Laplace, risonanze orbitali dei satelliti, risonanza di moto medio]
references:
  - title: "Selected Moons of the Planets (Astronomy 2e, appendix)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59999/index.cnxml
    license: CC-BY-4.0
    note: Took the semi-major axes and periods of Io, Europa, Ganymede, Mimas, Tethys, Enceladus, Dione, Titan and Hyperion used in the example and checks.
  - title: "The Galilean Moons of Jupiter (Astronomy 2e, section 12.2)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59862/index.cnxml
    license: CC-BY-4.0
    note: Checked that Io's orbit is kept slightly eccentric by Europa and Ganymede and that the resulting tidal flexing heats Io.
  - title: "The recent crossing of the 7:3 resonance between Ganymede and Callisto"
    author: Lari, Rossi
    url: https://arxiv.org/abs/2607.03505
    license: CC-BY-4.0
    note: Checked the Laplace relation and angle, its libration about 180 degrees with a small amplitude, forced eccentricities and tidal dissipation, and that the resonance's origin is still uncertain.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Io goes round Jupiter almost exactly twice while Europa goes round once, and Europa twice while Ganymede goes round once. This is not a coincidence of the present moment. The three moons are held in a configuration in which their gravitational tugs on one another repeat at the same places in their orbits, so that the tugs add up instead of averaging away, and the repetition corrects any drift. Such a lock between orbital periods in a ratio of small whole numbers is a **mean-motion resonance**. Among satellites it has a particular origin: tides raised on the planet slowly push the moons outwards at different rates, and as their period ratios change, the moons can be captured into a resonance and then carried along together.

## Two-body resonances and the resonant angle

Write $n = 2\pi/P$ for the mean motion of a moon with period $P$, and $\lambda$ for its mean longitude, the angle it would have if it moved uniformly. As on the page on [solar system dynamics](../../astrophysics/planetary-systems-and-exoplanets/solar-system-dynamics.md), two moons are in a $(p+q):p$ resonance when $p\,n_1\approx(p+q)\,n_2$, or $P_2/P_1\approx(p+q)/p$, where moon 1 is the inner one. The combination that varies slowly is the resonant angle

$$
\theta = (p+q)\lambda_2 - p\lambda_1 - q\varpi,
$$

where $\varpi$ is the longitude of pericentre of one of the moons. A conjunction happens when $\lambda_1 = \lambda_2$. Between successive conjunctions the inner moon gains one full lap on the outer one, which takes the synodic period $P_\text{syn} = 1/(1/P_1 - 1/P_2)$. For a 2:1 resonance $P_2 = 2P_1$, so $P_\text{syn} = 2P_1 = P_2$: the next conjunction falls at the same place in the outer moon's orbit, and every conjunction after it too. If the orbits are slightly eccentric, the moons always meet at the same orbital phase relative to pericentre, and the radial kick at each meeting always has the same sign. That is how a resonance pumps or maintains eccentricity.

When $\theta$ oscillates about a fixed value instead of circulating through all angles, the pair is *in* resonance. The restoring effect works like a pendulum: if the conjunction drifts ahead of the stable point, the tug it gives changes the orbital energy, and with it the period, in the direction that moves the conjunction back. Kepler's third law converts a period ratio into a ratio of distances, $a_2/a_1 = (P_2/P_1)^{2/3}$, which for 2:1 is $2^{2/3} = 1.587$.

## The Laplace resonance

Io (I), Europa (E) and Ganymede (G) are in two 2:1 resonances, Io with Europa and Europa with Ganymede. Subtracting the two conditions $n_\text{I}\approx2n_\text{E}$ and $n_\text{E}\approx2n_\text{G}$ in a particular way gives a relation that holds far more precisely than either one alone:

$$
n_\text{I} - 3n_\text{E} + 2n_\text{G} = 0 .
$$

It is not just $(n_\text{I}-2n_\text{E}) - (n_\text{E}-2n_\text{G})$ being small; the two small quantities are equal, because both are set by the slow motion of the pericentres that the resonances themselves drive. Integrating in time gives the **Laplace angle**

$$
\phi_\text{L} = \lambda_\text{I} - 3\lambda_\text{E} + 2\lambda_\text{G},
$$

which stays near $180^\circ$, with a small libration around it. This value has a striking consequence. Suppose all three moons were in a line on the same side of Jupiter, with equal longitudes $\lambda$. Then $\phi_\text{L} = \lambda - 3\lambda + 2\lambda = 0$, which is excluded. So a triple conjunction never happens. Instead, setting $\lambda_\text{I} = \lambda_\text{E}$ in $\phi_\text{L} = 180^\circ$ gives $\lambda_\text{G} - \lambda_\text{E} = 90^\circ$: at every Io–Europa conjunction Ganymede is a quarter of a turn away. Setting $\lambda_\text{E} = \lambda_\text{G}$ gives $\lambda_\text{I} - \lambda_\text{E} = 180^\circ$: at every Europa–Ganymede conjunction Io is on the far side of the planet. The figure shows both configurations.

![Two views of Jupiter with the orbits of Io, Europa and Ganymede drawn to scale: on the left Io and Europa are lined up on one side of the planet while Ganymede is a quarter turn away, and on the right Europa and Ganymede are lined up while Io is on the opposite side, as required by a Laplace angle of 180 degrees.](../../../figures/planetary-science/magnetospheres-and-tides/laplace-resonance-conjunctions.svg)

## How tides build and keep the resonance

A moon raises a tidal bulge on its planet. If the planet spins faster than the moon orbits, as Jupiter does, friction inside the planet carries the bulge slightly ahead of the moon, and the bulge's gravity pulls the moon forwards. This is the same torque that, acting the other way, slows a planet's spin in [tidal locking](tidal-locking-and-spin-orbit-resonance.md). The moon gains orbital angular momentum and spirals outwards. The torque falls steeply with distance, so the innermost moon moves out fastest. As Io recedes faster than Europa, the ratio $P_\text{E}/P_\text{I}$ shrinks towards 2. When two orbits converge like this, they can be captured: on reaching the resonance, the pair stays in it and moves outwards together, Io handing part of the angular momentum it receives from Jupiter to Europa through their resonant tugs. In one scenario Io and Europa were captured first and the pair then converged on Ganymede; other histories have been proposed, and the timing is still debated.

Once in resonance, the repeated tugs force a small eccentricity on Io's orbit that would otherwise decay. Tides raised by Jupiter on Io then flex it every orbit, and the flexing dissipates energy as heat, the subject of *tidal heating of moons*. Dissipation inside Io tends to circularise its orbit, the resonance keeps re-exciting the eccentricity, and Jupiter's tides keep supplying the energy. The resonance is therefore not a static configuration but a channel through which Jupiter's rotational energy reaches Io's interior.

## A worked check with real periods

Take the periods $P_\text{I} = 1.77\,\mathrm{d}$, $P_\text{E} = 3.55\,\mathrm{d}$ and $P_\text{G} = 7.16\,\mathrm{d}$. The mean motions, in turns per day, are $n_\text{I} = 0.5650$, $n_\text{E} = 0.2817$ and $n_\text{G} = 0.1397$. Then

$$
n_\text{I} - 2n_\text{E} = 0.0016,\quad n_\text{E} - 2n_\text{G} = 0.0024,\quad
n_\text{I} - 3n_\text{E} + 2n_\text{G} = -0.0008\ \text{turns per day}.
$$

The rounding of the periods to three figures changes each mean motion by up to about $0.0016$ turns per day, so with these data the two-body offsets are only marginally resolved, and the Laplace combination is zero within the precision of the numbers. More precise periods show that the two offsets are equal and the Laplace combination vanishes to much better accuracy.

The Io–Europa synodic period is $1/(0.5650 - 0.2817) = 3.53\,\mathrm{d}$, close to Europa's period, as a 2:1 resonance requires. Between conjunctions Io advances through $360^\circ\times(3.53/1.77)\approx718^\circ$, two turns less about two degrees, so the meeting point drifts slowly backwards: this is the precession of the line of conjunctions that accompanies the motion of the pericentres. As a distance check, $a_\text{E}/a_\text{I} = 671/422 = 1.590$ and $a_\text{G}/a_\text{E} = 1070/671 = 1.595$, both close to $2^{2/3} = 1.587$.

## Other examples and limiting cases

Saturn's moons show several two-body resonances. Mimas ($0.94\,\mathrm{d}$) and Tethys ($1.89\,\mathrm{d}$) are near 2:1, as are Enceladus ($1.37\,\mathrm{d}$) and Dione ($2.74\,\mathrm{d}$); Titan ($15.95\,\mathrm{d}$) and Hyperion ($21.3\,\mathrm{d}$) are near 4:3, since $15.95\times4/3 = 21.27$. A period ratio close to a small-number ratio is necessary but not sufficient: membership is shown by a resonant angle that librates, which needs the full orbital elements over time. Inside planetary rings, the same physics clears gaps and launches waves, as the page on [planetary ring systems](../planetary-rings/planetary-ring-systems.md) describes. In the limit of vanishing eccentricity the eccentricity-type resonant terms vanish, which is why a resonance and a non-zero eccentricity come together.

## Misconceptions

A resonance does not mean the moons tug hardest because they are close; the tugs are weak, and what matters is that they repeat in phase over thousands of orbits. Resonances are not always stabilising: in the asteroid belt the same mechanism raises eccentricities until bodies are removed. Nor is the Laplace relation a triple 4:2:1 lock in which all three moons meet: the $180^\circ$ value of the Laplace angle forbids triple conjunctions. Finally, being in resonance today does not mean the moons formed there; the tidal history that put them there is the subject of active research, and later pages on *tidal heating* and on *Io's plasma torus* build on the resonance as a given.
