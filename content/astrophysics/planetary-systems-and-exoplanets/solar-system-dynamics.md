---
id: astrophysics/planetary-systems-and-exoplanets/solar-system-dynamics
title: Solar system dynamics
summary: Orbital mechanics, resonances and long-term stability of planets, moons and small bodies.
prerequisites: [astrophysics/planetary-systems-and-exoplanets/planet-formation]
tags: [astrophysics, solar-system, orbital-resonance, secular-perturbations, hill-sphere, chaos]
aliases: [dinamica del sistema solare, risonanze orbitali]
references:
  - title: Kirkwood gap
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kirkwood_gap
    license: CC-BY-SA-4.0
    note: Checked Kirkwood 1866, the resonances and distances of the main gaps, the Hilda group at 3:2, and the loss of asteroids onto planet-crossing orbits within a few million years.
  - title: Stability of the Solar System
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stability_of_the_Solar_System
    license: CC-BY-SA-4.0
    note: Checked the 3:2 resonance of Neptune and Pluto (Cohen and Hubbard 1965), and the 1 to 2 percent chance that Mercury's orbit is disrupted in 3 to 4 billion years.
  - title: "Timescales of Chaos in the Inner Solar System: Lyapunov Spectrum and Quasi-integrals of Motion"
    author: Federico Mogavero, Nam H. Hoang, Jacques Laskar
    url: https://arxiv.org/abs/2305.01683
    license: CC-BY-4.0
    note: Abstract only. Checked the Lyapunov time of 5 million years for the inner planets and their observed stability over billions of years.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To a first approximation each planet moves as if the others did not exist, on an ellipse with the Sun at one focus. The Sun has more than $99.8\%$ of the mass, so this is a very good approximation over a century. But the solar system is $4.6$ billion years old, and the planets have made up to twenty billion revolutions. Small pushes that repeat in step can add up over that time.

The dynamics of the solar system is the study of these small pushes. Three questions organize it. How close to a planet does the planet win over the Sun? When do the pushes add up instead of averaging out? And what does the average itself do over millions of years?

We write $M$ for the mass of the Sun, $m$ for that of a planet, $G$ for the gravitational constant, $a$ for a semi-major axis, $e$ for an eccentricity, $P$ for a period and $n = 2\pi/P$ for the mean angular speed, the *mean motion*. [Kepler's third law](../../mechanics/gravitation-and-central-forces/keplers-laws.md) reads $n^2a^3 = GM$ when $m \ll M$. Distances are in astronomical units, $1\unit{au} = 1.496\times10^{11}\unit m$.

## The Hill sphere: where a planet rules

A moon at distance $r$ from its planet feels the planet's pull $Gm/r^2$. It also feels the difference between the Sun's effect on itself and on the planet. Take the moon on the line from the Sun through the planet, on the far side, in the frame that turns with the planet at angular speed $n$. The Sun's pull there is weaker by $2GMr/a^3$, to first order in $r/a$, and the centrifugal term is stronger by $n^2r = GMr/a^3$. The outward total is $3GMr/a^3$. It balances the planet's pull when

$$
\frac{Gm}{r^2} = \frac{3GMr}{a^3}
\quad\Rightarrow\quad
r_\text{H} = a\left(\frac{m}{3M}\right)^{1/3} .
$$

This **Hill radius** assumes a circular planetary orbit and $m \ll M$. It is also the distance of the [Lagrange points](../../mechanics/gravitation-and-central-forces/lagrange-points.md) $L_1$ and $L_2$.

For the Earth, $m/M = 3.0\times10^{-6}$ gives $r_\text{H} = 0.0100\unit{au} = 1.50\times10^6\unit{km}$. The Moon, at $384\,400\unit{km}$, is at $26\%$ of this. For Jupiter $r_\text{H} = 0.355\unit{au}$, and for Neptune $0.78\unit{au}$, because distance from the Sun matters more than mass. Not every orbit inside the sphere is stable: numerical studies find that long-lived moons that circle in the same sense as the planet stay within about half of $r_\text{H}$.

The Hill radius also measures how crowded a planetary system is. Two small planets on nearly circular, coplanar orbits can never come close to each other if their separation exceeds $2\sqrt3 \approx 3.5$ times their common Hill radius, $[(m_1+m_2)/3M]^{1/3}(a_1+a_2)/2$. (We quote this result. It holds for two planets, not for more.) Jupiter and Saturn are $7.9$ such radii apart, and Venus and the Earth $26$.

## Mean-motion resonance

Two planets push each other hardest at **conjunction**, when they are lined up on the same side of the Sun. In general conjunctions occur at ever different places on the orbits, and their effects tend to cancel. If the periods are in a ratio of small integers, conjunctions return to the same few places and the pushes accumulate. This is a **mean-motion resonance**, a case of [resonance in Hamiltonian systems](../../mechanics/integrable-systems-and-perturbations/resonances-in-hamiltonian-systems.md).

If a small body makes $p$ revolutions while a planet makes $q$, then $n/n' = p/q$ (the prime marks the planet), and Kepler's third law gives the place of the resonance:

$$
a = a'\left(\frac{q}{p}\right)^{2/3} .
$$

**Asteroids.** With $a' = 5.203\unit{au}$ for Jupiter, the $3:1$, $5:2$, $7:3$ and $2:1$ resonances are at $2.50$, $2.82$, $2.96$ and $3.28\unit{au}$. Asteroids are rare at exactly these semi-major axes. Daniel Kirkwood noticed the gaps in 1866. In a gap the resonance, together with slow changes of Jupiter's orbit, raises the eccentricity of an asteroid until it crosses the path of a planet, and a close encounter or a fall into the Sun removes it.

**Protection.** The same mechanism can also preserve. The Hilda asteroids sit in the $3:2$ resonance at $3.97\unit{au}$. Pluto is the best known example. Its perihelion, at $29.7\unit{au}$, is inside the orbit of Neptune, at $30.1\unit{au}$. But Neptune makes three revolutions while Pluto makes two.

To describe the lock, let $\lambda$ be the *mean longitude*, the angle that a body would have if it moved uniformly with its true period, and $\varpi$ the longitude of perihelion. The **resonant angle** of Pluto (P) and Neptune (N) is

$$
\varphi = 3\lambda_\text{P} - 2\lambda_\text{N} - \varpi_\text{P} .
$$

At the perihelion of Pluto $\lambda_\text{P} = \varpi_\text{P}$, so $\varphi = 2(\varpi_\text{P} - \lambda_\text{N})$. If $\varphi = 180^\circ$, then at that moment Neptune is $90^\circ$ away, ahead or behind. In the real system $\varphi$ is not fixed. It *librates*, swinging about $180^\circ$ like a pendulum.

![(a) The path of a body with Pluto's eccentricity and three halves of Neptune's period, seen in the frame that turns with Neptune. It reaches Neptune's distance from the Sun (dashed circle) only at two places 90 degrees from the planet. (b) The resonant angle in a planar computation with the Sun and Neptune only. Started in the resonance, it librates about 180 degrees (line). Started 1.2 per cent farther out, it takes all values (dots, one per revolution of Neptune) and the body meets Neptune.](../../../figures/astrophysics/planetary-systems-and-exoplanets/pluto-neptune-resonance.svg)

Panel (b) is a numerical integration with a massless Pluto, a circular orbit for Neptune, and all motion in one plane. The resonant body, started $82^\circ$ from the centre, swings by that much on each side with a period of about $19\,000$ years and never comes within $16\unit{au}$ of Neptune in the $60\,000$ years computed. The body started $1.2\%$ farther out has no protection. It passes within $0.3\unit{au}$ of Neptune in the first $20\,000$ years, and its orbit changes completely.

**Moons.** The mean motions of Io, Europa and Ganymede, from periods of $1.769138$, $3.551181$ and $7.154553$ days, are $203.489$, $101.375$ and $50.318$ degrees per day. Neighbours are near $2:1$ but miss it by the same amount, $0.739$ degrees per day in both pairs. So $n_1 - 3n_2 + 2n_3 = 0$ within the precision of the data. The combination of longitudes $\lambda_1 - 3\lambda_2 + 2\lambda_3$ therefore stays constant, and observation gives the value $180^\circ$, apart from a tiny libration. If the three moons were in line on the same side of Jupiter it would be $0$, so that never happens.

**Near misses.** Jupiter and Saturn have periods of $4332.6$ and $10759.2$ days, with ratio $2.483$, close to $5/2$ but not locked. The combination $5\lambda_\text{S} - 2\lambda_\text{J}$ turns once in $1/(5/P_\text{S} - 2/P_\text{J}) = 883$ years, and the two planets run slightly ahead and behind their mean positions with that period.

## Secular change: the slow average

Far from resonance, average the pushes over many revolutions. Each perturbing planet is then spread along its orbit into a ring of matter. The ring is a *fixed* mass distribution, so its potential does not depend on time and the energy of a body moving in it is conserved. Since the orbital energy is $-GMm/2a$, this means that, to first order in the planetary masses, **semi-major axes do not drift**. Eccentricities, inclinations and orientations do change.

The simplest effect is precession. Take a body on a nearly circular orbit of radius $r$ inside a circular ring of mass $m'$ and radius $a'$, with $r \ll a'$. In its plane the potential of the ring, up to second order, is

$$
\Phi' = -\frac{Gm'}{a'}\left(1 + \frac{r^2}{4a'^2}\right),
$$

which gives an *outward* acceleration $Gm'r/2a'^3$. The angular speed $\Omega$ of a circular orbit follows from $\Omega^2r = GM/r^2 - Gm'r/2a'^3$:

$$
\Omega^2 = \frac{GM}{r^3} - \frac{Gm'}{2a'^3} .
$$

Small radial oscillations have a frequency $\kappa$ with $\kappa^2 = 4\Omega^2 + r\,\dd\Omega^2/\dd r$. The second term is $-3GM/r^3$, so

$$
\kappa^2 = \frac{GM}{r^3} - \frac{2Gm'}{a'^3},
\qquad
\Omega^2 - \kappa^2 = \frac{3Gm'}{2a'^3} .
$$

The perihelion advances by the difference between the two rates. As they are nearly equal, $\Omega^2 - \kappa^2 \approx 2n(\Omega-\kappa)$, and with $GM = n^2r^3$

$$
\dot\varpi = \Omega - \kappa \approx \frac34\,n\,\frac{m'}{M}\left(\frac{r}{a'}\right)^3 .
$$

**Numbers.** For the Earth perturbed by Jupiter, $m'/M = 1/1047$ and $r/a' = 0.192$ give $6.6$ arcseconds per year, or one turn in $197\,000$ years. Keeping all powers of $r/a'$ gives $7.1$ arcseconds per year. The other planets add to this. Changes of this kind in the Earth's orbit and axis, over tens to hundreds of thousands of years, modulate the sunlight received by each latitude and are recorded in past climates.

When all planets have eccentric, inclined orbits, they trade eccentricity and inclination. The total angular momentum is fixed, and with constant $a$ this fixes the **angular momentum deficit**

$$
C = \sum_k m_k\sqrt{GMa_k}\left(1 - \sqrt{1-e_k^2}\cos i_k\right),
$$

where $i_k$ is the inclination to the plane perpendicular to the total angular momentum. If the orbit of one planet becomes more circular without becoming more inclined, another must become more eccentric or more inclined.

## Is the solar system stable?

Conservation of $C$ does not by itself protect the small planets. Mercury would cross the mean distance of Venus with $e = 0.87$. In units of solar mass, au and years this needs a deficit of $3.3\times10^{-7}$ in Mercury's orbit, while Jupiter's present eccentricity alone holds $1.6\times10^{-5}$, about fifty times more. What protects Mercury is that the exchange is slow and inefficient.

Numerical integrations show that the inner planets are **chaotic**. Two nearly equal initial states separate as $e^{t/T_\text{L}}$ with a *Lyapunov time* $T_\text{L}$ of about $5$ million years. An error of $15\unit m$ in the position of a planet would grow to $1\unit{au}$ in

$$
t = T_\text{L}\ln\frac{1.496\times10^{11}}{15} \approx 5\unit{Myr}\times 23.0 = 115\unit{Myr},
$$

if growth stayed exponential. So no computation can say where the Earth will be on its orbit in a few hundred million years.

Chaotic does not mean about to break apart. The shapes of the orbits wander within limits, and integrations of thousands of slightly different copies give only statistical answers. In about $1\%$ of them Mercury's eccentricity grows so much, within the next five billion years, that it can hit Venus or the Sun. The giant planets show no sign of disruption over such times.

## Checks

- **Dimensions.** In $\dot\varpi$ the factors after $n$ are pure numbers. $m\sqrt{GMa}$ is $\mathrm{kg\,m^2/s}$, an angular momentum.
- **No perturber.** As $m' \to 0$, $\Omega = \kappa$: the ellipse closes and does not turn.
- **Hill radius.** It goes to zero with $m$, and grows in proportion to $a$.
- **Pluto.** $30.07\times(3/2)^{2/3} = 39.4\unit{au}$, close to its measured mean value of $39.5\unit{au}$.

## Common mistakes

- **"Resonance always destabilizes."** The $3:1$ resonance with Jupiter empties a zone, the $3:2$ resonance with Neptune shelters Pluto. The geometry of conjunctions decides.
- **Seeing the Kirkwood gaps as empty rings in space.** They are gaps in *semi-major axis*. Eccentric asteroids cross those distances all the time.
- **Comparing the Sun's whole pull with the planet's.** The Sun pulls the Moon about twice as strongly as the Earth does. The Moon stays because the Earth falls with it, so what counts is the difference.
- **Forgetting non-gravitational forces.** Kilometre-sized asteroids drift because they re-emit sunlight unevenly (the Yarkovsky effect), and this feeds the resonances. [Tides](../../mechanics/gravitation-and-central-forces/tides.md) move moons outward or inward.

## Connections

The starting state, with nearly circular and coplanar orbits, is inherited from the disk described in [planet formation](planet-formation.md). The general methods are those of the [three-body problem](../../mechanics/gravitation-and-central-forces/three-body-problem.md) and of [canonical perturbation theory](../../mechanics/integrable-systems-and-perturbations/canonical-perturbation-theory.md), and the exponential separation is that of [Hamiltonian chaos](../../mechanics/nonlinear-dynamics-and-chaos/hamiltonian-chaos.md). The same resonances and Hill radii are used to read the architecture of the systems found by *exoplanet detection methods*.
