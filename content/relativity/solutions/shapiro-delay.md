---
id: relativity/solutions/shapiro-delay
title: Shapiro delay
summary: The extra travel time of signals passing near a massive body.
prerequisites: [relativity/solutions/schwarzschild-solution]
tags: [general-relativity, shapiro-delay, radar-ranging, binary-pulsars, tests-of-relativity]
aliases: [ritardo di Shapiro, effetto Shapiro, ritardo gravitazionale]
references:
  - title: "Shapiro Delay Measurements from Fifteen Years of PSR J1231-1411 Radio Observations"
    author: H. Thankful Cromartie and others
    url: https://arxiv.org/abs/2511.10529
    license: CC-BY-4.0
    note: "Shapiro 1964; GM/c^3 of the Sun, 4.925 microseconds; delay greatest with the pulsar behind its companion; range and shape give the companion mass and sin i, hence both masses."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Send a radar pulse to a planet on the far side of the Sun and time the echo. The echo comes back late, by up to a quarter of a thousandth of a second in a journey of some forty minutes. The signal did not take a detour worth mentioning, and at every point a local observer would have measured its speed as $c$. But near the Sun clocks run slow and radial distances are stretched, so that, by the time of a distant clock, each kilometre there takes a little longer. Irwin Shapiro proposed the measurement in 1964. It is often called the fourth classic test of general relativity.

## Statement

A signal goes from a point E to a point P, both at rest and far from a spherical non-rotating mass $M$ that lies near the line joining them. Let $r_\text E$ and $r_\text P$ be the distances of the two points from the mass, $b$ the shortest distance between the mass and the straight line, and $x_\text E = \sqrt{r_\text E^2-b^2}$, $x_\text P = \sqrt{r_\text P^2-b^2}$ the two parts of the line. All are in metres. To first order in $GM/(c^2b)$, the coordinate time of the one-way trip is

$$
t = \frac{x_\text E+x_\text P}{c}+\Delta t,\qquad
\Delta t = \frac{2GM}{c^3}\ln\frac{(x_\text E+r_\text E)(x_\text P+r_\text P)}{b^2} .
$$

When $b$ is much smaller than both distances, and the mass lies between the points, this becomes

$$
\Delta t\approx\frac{2GM}{c^3}\ln\frac{4r_\text Er_\text P}{b^2} .
$$

An echo takes twice as long. The distances here are measured in the *isotropic* radial coordinate introduced below. The choice matters, and we return to it.

## Derivation

Start from the [Schwarzschild solution](schwarzschild-solution.md) and replace $r$ by $\rho = r-GM/c^2$. For $\rho\gg GM/c^2$ and to first order,

$$
\frac{1}{1-2GM/(c^2r)}\approx1+\frac{2GM}{c^2\rho},\qquad
r^2 = \left(\rho+\frac{GM}{c^2}\right)^2\approx\rho^2\left(1+\frac{2GM}{c^2\rho}\right).
$$

The radial and the angular part of the metric have acquired the same factor. So space is the ordinary Euclidean one, with length element $\dd\ell$, multiplied by a function of position:

$$
\dd s^2\approx-\left(1-\frac{2GM}{c^2\rho}\right)c^2\,\dd t^2+\left(1+\frac{2GM}{c^2\rho}\right)\dd\ell^2 .
$$

For light $\dd s^2 = 0$. Solve for $\dd t$ and expand the square root to first order:

$$
c\,\dd t = \sqrt{\frac{1+2GM/(c^2\rho)}{1-2GM/(c^2\rho)}}\;\dd\ell\approx\left(1+\frac{2GM}{c^2\rho}\right)\dd\ell .
$$

Half of the correction comes from the time coefficient and half from the space coefficient. In these coordinates light behaves as in a medium of refractive index $n = 1+2GM/(c^2\rho)$.

The true path is slightly curved, but we may integrate along the straight line. By [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md) the travel time is stationary for the true path, so a path that differs from it by a first-order amount changes the time only at second order. Put the $x$ axis along the line, with the origin at the closest point. Then $\rho = \sqrt{x^2+b^2}$ and

$$
\Delta t = \frac{2GM}{c^3}\int_{-x_\text E}^{x_\text P}\frac{\dd x}{\sqrt{x^2+b^2}} = \frac{2GM}{c^3}\left[\ln\left(x+\sqrt{x^2+b^2}\right)\right]_{-x_\text E}^{x_\text P} = \frac{2GM}{c^3}\ln\frac{r_\text P+x_\text P}{r_\text E-x_\text E} .
$$

Since $(r_\text E-x_\text E)(r_\text E+x_\text E) = b^2$, multiplying numerator and denominator by $r_\text E+x_\text E$ gives the formula of the statement.

## What is actually measured

The logarithm is not directly observable. With the usual Schwarzschild $r$ in place of $\rho$, the same procedure gives a different constant beside the logarithm. In an echo from a planet the difference amounts to $4GM/c^3$, about $20\unit{\mu s}$. Neither is wrong: "the distance the signal would have covered without the Sun" is not something one can measure, because the Sun is there.

What can be measured is the *change* of the echo time from day to day. As the line of sight sweeps past the Sun, $b$ changes and the delay rises and falls in a sharp peak. The orbits of the Earth and the planet are fitted to all the data at once, together with the size of the peak. No smooth orbital motion can imitate the shape of the logarithm.

One more conversion is small and often omitted: the observer's clock shows proper time, not $t$. This changes the total time by a fraction of about $10^{-8}$ but does not produce the peak.

![Left: a signal from the Earth to Mars passes the Sun at distance b; the two parts of the path and the distances from the Sun are marked, with P standing for Mars. Right: computed extra round-trip time against the days before and after conjunction, for circular orbits in one plane. The delay has a sharp peak, interrupted for the short time in which the solar disc hides the planet](../../../figures/relativity/solutions/radar-echo-delay.svg)

## Worked examples

**Mars behind the Sun.** For the Sun $GM/c^3 = 4.925\unit{\mu s}$. Let the signal graze the solar edge, $b = 6.957\times10^8\unit m$, with $r_\text E = 1.496\times10^{11}\unit m$ and $r_\text P = 2.279\times10^{11}\unit m$. The logarithm is

$$
\ln\frac{4\times1.496\times10^{11}\times2.279\times10^{11}}{(6.957\times10^8)^2} = \ln(2.82\times10^5) = 12.55 ,
$$

and the echo is late by $4\times4.925\times12.55 = 247\unit{\mu s}$. The echo itself takes $2520\unit s$, or 42 minutes. The effect is one part in $10^7$ of the total time. In distance, $247\unit{\mu s}$ of round trip correspond to $37\unit{km}$. With $b$ twice as large the delay is still $220\unit{\mu s}$: a logarithm forgets slowly.

**Following the frequency.** While $b$ changes, the delay changes, and the frequency of the echo is shifted. For small $b$, $\frac{\dd}{\dd t}(2\Delta t) = -\frac{8GM}{c^3}\frac{\dot b}{b}$. With $b$ equal to $1.6$ solar radii and $\dot b = 30\unit{km/s}$, close to the orbital speed of the Earth, the relative shift is $1.1\times10^{-9}$. This is easily seen in the radio link with a spacecraft. The method was used with the Cassini probe in 2002, on its way to Saturn, and gave one of the most precise confirmations of the theory, at the level of a few parts in $10^5$.

**A pulsar with a companion.** Let a pulsar move on a circular orbit of radius $a$ relative to its companion of mass $M_\text c$, in a plane inclined at an angle $i$ to the plane of the sky. Let $\phi$ be the orbital phase, zero when the pulsar is directly behind the companion. Its distance behind the companion, along the line of sight, is $x = a\sin i\cos\phi$. We are at a very large distance $D$. The first form of the integral gives

$$
\Delta t = \frac{2GM_\text c}{c^3}\ln\frac{2D}{a-a\sin i\cos\phi} = \text{const}-\frac{2GM_\text c}{c^3}\ln(1-\sin i\cos\phi).
$$

The constant is unobservable. The variation has two parameters: its height gives the companion's mass and its shape the inclination. With $M_\text c = 0.50\,M_\odot$ and $i = 89.17^\circ$, the difference between the greatest and the least delay is

$$
\frac{2GM_\text c}{c^3}\ln\frac{1+\sin i}{1-\sin i} = 4.93\unit{\mu s}\times9.86 = 49\unit{\mu s}.
$$

The formula supposes that $b$ remains much larger than the Schwarzschild radius of the companion. For $i = 60^\circ$ it would be only $13\unit{\mu s}$. Together with the orbital motion, the companion's mass gives that of the pulsar. This is how some of the heaviest *neutron stars* have been weighed.

## Checks and limiting cases

- **Dimensions.** $GM/c^3$ is $\mathrm{(m^3/s^2)/(m^3/s^3)} = \mathrm s$; the argument of the logarithm is a pure number.
- **No mass.** $\Delta t = 0$ and the time is distance over $c$.
- **Numerical check.** For a ray from closest approach $10^4\,r_\text s$ out to $10^6\,r_\text s$, exact integration in the Schwarzschild metric gives an excess of $5.794\,r_\text s/c$. The first-order formula in the same coordinate gives $5.793$.
- **Link with bending.** Differentiating, $-c\,\partial(\Delta t)/\partial b$ tends to $4GM/(c^2b)$ for small $b$. This is the angle of deflection of light: the wavefront turns because the parts closer to the mass are more delayed.

## Common mistakes

- **Saying that light slows down.** Locally its speed is always $c$. Only $\dd\ell/\dd t$, a ratio of coordinates, is smaller.
- **Attributing the delay to the longer curved path.** The bending adds a length of second order in $GM/(c^2b)$, negligible here.
- **Using half the effect.** Clock slowing alone would give $GM/c^3$ in place of $2GM/c^3$ before the logarithm.
- **Ignoring the corona.** The plasma near the Sun delays radio signals too. That delay depends on frequency, so two frequencies allow it to be subtracted.
- **Forgetting the factor 2 for echoes.** Radar has a round trip; a pulsar signal goes one way.

## Connections

The delay is the third use of the light rays of the [Schwarzschild solution](schwarzschild-solution.md), after *gravitational redshift* and the *gravitational deflection of light*, with which it shares the refractive index. In *gravitational lensing* the images of one source arrive at different times, partly for this reason. Near the Schwarzschild radius the coordinate time of a signal grows without limit, and the approximation gives way to the subject of *event horizons*.
