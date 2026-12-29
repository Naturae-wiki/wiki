---
id: planetary-science/small-bodies/trojans-and-centaurs
title: Trojan asteroids and centaurs
summary: Asteroids that share a planet's orbit by clustering around its triangular Lagrange points, and centaurs, icy bodies on unstable orbits between the giant planets, contrasted as the most stable and least stable small-body populations.
prerequisites: [mechanics/gravitation-and-central-forces/lagrange-points, planetary-science/small-bodies/main-asteroid-belt]
tags: [planetary-science, small-bodies, asteroids, celestial-mechanics]
aliases: [asteroidi troiani, centauri]
references:
  - title: "Asteroids"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59866/index.cnxml
    license: CC-BY-4.0
    note: Checked that the Trojans form two clouds preceding and following Jupiter, and the Lucy mission (launched 2021, 12-year journey, eight asteroids).
  - title: "The Origin and Fate of Comets and Related Objects"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59869/index.cnxml
    license: CC-BY-4.0
    note: Checked Chiron (found 1977, about 200 km, 50-year orbit from inside Saturn's orbit to near Uranus), Pholus (1992, red surface) and the naming of centaurs.
  - title: "Physical and Orbital Data for the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Took the masses and semimajor axes of Jupiter, Saturn and Uranus, and Earth's orbital speed, for the mass ratio, Hill sphere and orbit calculations.
  - title: "Origin and Evolution of Jupiter's Trojan Asteroids"
    author: Bottke, Marschall, Nesvorný, Vokrouhlický
    url: https://arxiv.org/abs/2312.02864
    license: CC-BY-4.0
    note: Checked libration around L4 and L5 60 degrees from Jupiter, capture early in solar system history, and outer-solar-system-like spectra.
  - title: "Evolutionary Processes in the Centaur Region"
    author: Kokotanekova, Guilbert-Lepoutre, Knight, Vincent
    url: https://arxiv.org/abs/2511.19554
    license: CC-BY-4.0
    note: Checked that centaurs have short-lived orbits among the giant planets, come mostly from the trans-Neptunian region and are a phase on the way to Jupiter-family comets.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Jupiter does not travel alone. Two large swarms of asteroids share its orbit, one about $60^\circ$ ahead of the planet and one about $60^\circ$ behind, held there by the combined gravity of the Sun and Jupiter. These are the Trojan asteroids, and they can stay in place for billions of years. Farther out, between Jupiter and Neptune, is a population with the opposite character: the centaurs, icy bodies on orbits that cross those of the giant planets and are therefore doomed to be scattered within a time short compared with the age of the solar system. Putting the two together shows how the same planetary gravity can protect one population and destroy another, depending only on where an orbit lies.

## The Trojan swarms

In the frame that rotates with Jupiter around the Sun, there are five points where a small body can stay at rest, the [Lagrange points](../../mechanics/gravitation-and-central-forces/lagrange-points.md). Two of them, L4 and L5, lie on Jupiter's orbit at the third corners of equilateral triangles whose other corners are the Sun and Jupiter. L4 leads Jupiter by $60^\circ$ and L5 trails it by $60^\circ$. A body at either point is the same distance from the Sun as Jupiter, $5.20\unit{au}$, and also $5.20\unit{au}$ from Jupiter itself.

The asteroids around Jupiter's L4 and L5 points are named after heroes of the Trojan War, with one swarm often called the Greeks, though the whole population is usually called Trojans. Their spectra resemble those of bodies in the outer solar system, and they are thought to have been captured into their orbits early in solar system history rather than to have formed where they are. NASA's Lucy mission, launched in 2021, is on a 12-year journey to visit eight asteroids, including members of both swarms.

![Left: in the frame rotating with Jupiter, the Lagrange points L4 and L5 sit at the corners of equilateral triangles with the Sun and Jupiter, and the Trojans librate in elongated regions around them along Jupiter's orbit. Right: the orbit of the centaur Chiron drawn to scale crosses Saturn's orbit and reaches out to that of Uranus.](../../../figures/planetary-science/small-bodies/trojans-and-centaurs.svg)

## Why the triangular points can hold asteroids

At L4 and L5, the net gravitational pull of the Sun and the planet points towards their centre of mass and supplies exactly the centripetal force needed to orbit with the planet's period. That makes the points equilibria. Whether they are stable is a separate question, answered on the Lagrange points page: the points are linearly stable when the planet's share of the total mass, $\mu = m/(M + m)$, satisfies

$$
\mu < \tfrac12\left(1 - \sqrt{\tfrac{23}{27}}\right) \approx 0.0385.
$$

Stability here is not the stability of a marble in a bowl. The points sit at maxima of the effective potential in the rotating frame, and a displaced body is kept nearby by the Coriolis force, which turns its drift into a closed loop. An asteroid that is not exactly at L4 therefore librates around it. Over many orbits the libration traces an elongated, curved region along the planet's orbit, called a tadpole orbit from its shape, which is why the swarms are spread over tens of degrees of longitude rather than concentrated at points. In the language of resonances, Trojans are in a 1:1 mean-motion resonance with Jupiter: they have the same period as the planet, and their conjunctions with it never happen because they never catch it up.

## Worked example: does Jupiter qualify, and how big is its reach?

Jupiter's mass is $318$ Earth masses. With $M_\oplus = 5.974\times10^{24}\unit{kg}$ and $M_\odot = 1.989\times10^{30}\unit{kg}$,

$$
\mu \approx \frac{318 \times 5.974\times10^{24}}{1.989\times10^{30}} = 9.55\times10^{-4},
$$

about $40$ times smaller than the critical value $0.0385$. The Sun-Jupiter triangular points are therefore stable, and so are those of every other planet, since all have smaller mass ratios. Stability of the points is necessary but not sufficient: other planets also perturb the region, and swarms are well populated only where those perturbations are weak.

It is worth comparing the Trojans with Jupiter's zone of direct gravitational control, the Hill sphere, with radius $r_\text{H} = a\,(m/3M)^{1/3}$. For Jupiter this is

$$
r_\text{H} = 5.20\unit{au} \times \left(\frac{9.55\times10^{-4}}{3}\right)^{1/3} = 0.36\unit{au}.
$$

The Trojans sit $5.20\unit{au}$ from Jupiter, fifteen Hill radii away. They are not satellites of Jupiter; they orbit the Sun, with Jupiter's influence acting as a gentle steering force.

## Centaurs: bodies in transit

A centaur is a small body whose orbit lies mainly between the orbits of Jupiter and Neptune and crosses the orbit of at least one giant planet. The first, Chiron, was found in 1977. It is about $200\unit{km}$ across, larger than any known comet nucleus, and it has a period of about $50$ years, carrying it from just inside Saturn's orbit to almost the distance of Uranus. Another, Pholus, found in 1992, has one of the reddest surfaces known in the solar system. The class is named after the centaurs of mythology, half human and half horse, because these objects behave partly like asteroids and partly like comets.

Chiron's orbit can be reconstructed from those two facts. Kepler's third law with $T = 50$ years gives $a = 50^{2/3} = 13.6\unit{au}$. Placing the aphelion at Uranus's distance, $Q = 19.2\unit{au}$, the perihelion is $q = 2a - Q = 7.9\unit{au}$ and the eccentricity $e = (Q-q)/(Q+q) = 0.41$. That perihelion lies inside Saturn's orbit at $9.54\unit{au}$, as the figure shows. These are estimates from rounded data, but they make the point: Chiron's path crosses Saturn's.

The Hill sphere of Saturn, with $95.2$ Earth masses at $9.54\unit{au}$, has radius $9.54 \times (2.86\times10^{-4}/3)^{1/3} \approx 0.44\unit{au}$. A body that crosses Saturn's orbit on an orbit not protected by resonance will sooner or later pass within such a distance, and a single close passage can change its orbit completely. Centaurs therefore cannot have been where they are for the age of the solar system. They must be continually resupplied, and the accepted source is the region beyond Neptune: bodies perturbed inwards from the Kuiper belt and scattered disc pass through the centaur region, and some are handed on inwards until Jupiter captures them as short-period comets.

## Checks and limiting cases

As $\mu \to 0$, the triangular points remain stable and the Trojan picture reduces to a test particle sharing the planet's orbit, as it should. As $\mu$ grows past $0.0385$, the Coriolis force can no longer contain the drift and L4 and L5 become unstable; the Earth-Moon system, with $\mu \approx 0.012$, is still on the stable side. The Hill sphere formula scales as $m^{1/3}$, so Saturn, with less than a third of Jupiter's mass, still has a Hill sphere larger than Jupiter's because it is farther from the Sun.

## Common misconceptions

Trojans are not clustered tightly at a point; they wander over large regions around L4 and L5. Nor are they captured by the Lagrange points as by an attracting body: the points exert no pull of their own. And "Trojan" is not peculiar to Jupiter in principle: the worked example shows that every planet has stable triangular points, although whether bodies survive there depends on the perturbations from other planets. Centaurs, for their part, are not a distinct kind of body. They are a dynamical class, defined by where their orbits are now, and the same object may later be a comet.

## Connections

The resonance language here builds on the page on [solar system dynamics](../../astrophysics/planetary-systems-and-exoplanets/solar-system-dynamics.md), and the gaps that unstable resonances open in the asteroid belt are described in *Kirkwood gaps and asteroid families*. The origin of the Trojans is tied to the history traced in the page on [giant planet migration and the Nice model](../solar-system-overview/giant-planet-migration-and-the-nice-model.md). Centaurs connect the [Kuiper belt](kuiper-belt.md) to the comets described in *Comets: nuclei, comae and tails* and to their dynamical classes in *Short- and long-period comets and their reservoirs*.
