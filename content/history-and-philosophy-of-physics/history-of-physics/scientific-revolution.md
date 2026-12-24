---
id: history-and-philosophy-of-physics/history-of-physics/scientific-revolution
title: "Scientific revolution"
summary: "The 16th and 17th century transformation of physics by Copernicus, Galileo, Kepler and Newton."
prerequisites: [history-and-philosophy-of-physics/history-of-physics/ancient-and-medieval-physics]
tags: [history-of-physics, copernicus, galileo, kepler, newton]
aliases: [rivoluzione scientifica]
references:
  - title: "Scientific Revolution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Scientific_Revolution"
    license: "CC-BY-SA-4.0"
    note: "Checked the dates of Copernicus's, Galileo's and Newton's books, the telescopic discoveries, and the debate among historians over the term."
  - title: "Kepler's laws of planetary motion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kepler%27s_laws_of_planetary_motion"
    license: "CC-BY-SA-4.0"
    note: "Checked where and when each law was published, and took from it the 1618 table of distances and periods used in the worked example."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In 1543 most educated Europeans placed a motionless Earth at the centre of the world and explained motion with the physics of Aristotle, described on the page on [ancient and medieval physics](ancient-and-medieval-physics.md). By 1687 the Earth was a planet, the planets moved on ellipses, and one set of mathematical laws covered both a falling stone and the Moon. The name *scientific revolution* covers this change. The picture to keep in mind is a wall coming down. Aristotle had separated the heavens, with their eternal circles, from the region below the Moon, with its weights and frictions. In a century and a half that division disappeared, and the last part of it fell to a calculation that we can repeat here.

## The idea in words

Three habits, each older than the period, came together and reinforced each other.

- **Mathematics as the language of physical law.** A theory had to give numbers, and the numbers had to agree with measurement.
- **Better observation and deliberate experiment.** Tycho Brahe's naked-eye measurements of the planets, Galileo's telescope and his inclined planes supplied facts that a theory could fail to match.
- **One physics for Earth and sky.** If the Earth is a planet, then the rules for planets and the rules for stones ought to be the same rules.

The third habit was the most radical. It turned astronomy, until then mainly the art of predicting positions, into a branch of mechanics.

## The main steps

**Copernicus (1543).** In *De revolutionibus* Nicolaus Copernicus put the Sun near the centre and made the Earth a planet that spins daily and orbits yearly. The backward loops of the planets became an effect of watching from a moving platform. The scheme also fixed the relative sizes of the orbits, which the Earth-centred model left open. It still used combinations of uniform circular motions, so it was not simple in its details, and a moving Earth contradicted the accepted physics.

**Kepler (1609 to 1621).** Johannes Kepler worked from Tycho Brahe's observations. *Astronomia nova* (1609) announced that Mars moves on an ellipse with the Sun at one focus. The rule that the line from the Sun to the planet sweeps equal areas in equal times came out of the same work, and its clear modern statement appeared in the *Epitome* (1621). The third law, relating the period of a planet to its distance, was published in *Harmonice mundi* (1619). The modern form of all three is on the page on [Kepler's laws](../../mechanics/gravitation-and-central-forces/keplers-laws.md).

**Galileo (from 1609).** Galileo Galilei turned a telescope to the sky in 1609 and published *Sidereus nuncius* in 1610. He described mountains on the Moon and four moons circling Jupiter, so not everything circles the Earth. The phases of Venus, which run through a full cycle, showed that Venus goes around the Sun. On the ground, he found that the distance covered from rest in [free fall](../../mechanics/kinematics/free-fall.md) or on a smooth incline grows as the square of the time, and he treated a projectile as a combination of a horizontal and a vertical motion.

**Newton (1687).** Isaac Newton's *Principia*, published on 5 July 1687 with Edmond Halley's help, stated the [laws of motion](../../mechanics/newtonian-dynamics/newtons-laws.md) and the law of [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md), and derived the planetary motions from them.

## The argument from evidence

How can a force be read off from observed orbits? Here is the reasoning in modern notation, for orbits simplified to circles.

**Step 1: circular motion needs an inward acceleration.** A body moving on a circle of radius $r$ (in $\mathrm{m}$) with period $T$ (in $\mathrm{s}$) has speed $v = 2\pi r/T$. The acceleration of [uniform circular motion](../../mechanics/kinematics/uniform-circular-motion.md) points to the centre and has magnitude

$$
a_\text{c} = \frac{v^2}{r} = \frac{4\pi^2 r}{T^2}
$$

**Step 2: insert the third law.** Kepler's rule says that $T^2 = K r^3$, with the same constant $K$ (in $\mathrm{s^2/m^3}$) for every planet. Substituting,

$$
a_\text{c} = \frac{4\pi^2 r}{K r^3} = \frac{4\pi^2}{K}\,\frac{1}{r^2}
$$

The acceleration towards the Sun falls as the inverse square of the distance. No mass of the planet appears: at a given distance every planet would accelerate equally.

**Step 3: ask whether earthly weight is the same thing.** Suppose the Earth's attraction, seen as the acceleration $g = 9.81\unit{m/s^2}$ at one Earth radius $R$, also weakens as $1/r^2$. Then a body at distance $r$ must accelerate towards the Earth by

$$
a = g\left(\frac{R}{r}\right)^2
$$

The Moon is such a body, and its acceleration follows independently from Step 1. If the two numbers agree, the force that holds the Moon is ordinary weight. This is Newton's Moon test, which appears in Book III of the *Principia*.

![Left: period against mean distance for six planets, with Kepler's values of 1618, on logarithmic axes; the points lie on the solid line of slope 3/2 and not on the dashed line of slope 1 or the dotted line of slope 2. Right: a stone falls 4.91 m in one second, and the Moon falls 4.90 m towards the Earth in one minute](../../../figures/history-and-philosophy-of-physics/history-of-physics/harmonic-law-and-moon-test.svg)

## Worked example 1: the third law with Kepler's numbers

The table uses the distances and periods that Kepler had in 1618. The mean distance $a$ is in units of the Earth's distance from the Sun, and $T$ is the period in days divided by $365.25$.

| Planet | $a$ | period (days) | $T$ (years) | $T^2$ | $a^3$ | $T^2/a^3$ |
|---|---|---|---|---|---|---|
| Mercury | 0.389 | 87.77 | 0.2403 | 0.0577 | 0.0589 | 0.981 |
| Venus | 0.724 | 224.70 | 0.6152 | 0.3785 | 0.3795 | 0.997 |
| Earth | 1 | 365.25 | 1 | 1 | 1 | 1 |
| Mars | 1.524 | 686.95 | 1.8808 | 3.537 | 3.540 | 0.999 |
| Jupiter | 5.20 | 4332.62 | 11.862 | 140.7 | 140.6 | 1.001 |
| Saturn | 9.510 | 10759.2 | 29.457 | 867.7 | 860.1 | 1.009 |

The last column stays within 2% of 1, while $T^2$ itself changes by a factor of about 15,000. Other simple rules fail badly: the ratio $T/a$ runs from 0.62 to 3.10, and $T/a^2$ from 1.59 down to 0.33. The small deviations come mostly from the distances. For Mercury, $0.389$ in place of the modern $0.387$ shifts $a^3$ by 1.6%.

## Worked example 2: the Moon test

Take modern values: Earth radius $R = 6.371\times10^6\unit{m}$, mean distance of the Moon $r = 3.844\times10^8\unit{m}$, and period relative to the stars $T = 27.322\unit{d} = 2.3606\times10^6\unit{s}$.

From the orbit,

$$
a_\text{Moon} = \frac{4\pi^2 r}{T^2} = \frac{39.478\times3.844\times10^8}{(2.3606\times10^6)^2} = 2.723\times10^{-3}\unit{m/s^2}
$$

From weight, with $r/R = 60.34$,

$$
g\left(\frac Rr\right)^2 = \frac{9.81}{3640} = 2.695\times10^{-3}\unit{m/s^2}
$$

The two agree to 1%, with no adjustable number. The same result can be told as a fall. In one second a stone at the Earth's surface falls $\tfrac12(9.81)(1)^2 = 4.91\unit{m}$. In one minute the Moon departs from its straight tangent line by $\tfrac12(2.723\times10^{-3})(60)^2 = 4.90\unit{m}$. A force $60^2$ times weaker acting for a time 60 times longer gives the same fall.

## Checks and limits

**Dimensions.** $4\pi^2 r/T^2$ is a length over a time squared, an acceleration, and $R/r$ is a pure number.

**The remaining 1%.** The model holds the Earth's centre fixed. In fact both bodies circle their common centre of mass, which raises the relative acceleration by the ratio of the Moon's mass to the Earth's, about $1/81$ or 1.2%. The Sun's pull changes the result by a smaller amount.

**A second system.** If the argument is general, Jupiter's moons must obey the same rule with their own constant. Callisto orbits 4.463 times farther out than Io and takes 9.434 times longer. Then $9.434^2 = 89.0$ and $4.463^3 = 88.9$, as required.

**What the argument does not give.** Circles and the third law suggest the inverse square, but ellipses need the full [orbit equation](../../mechanics/gravitation-and-central-forces/orbit-equation.md). Treating the Earth as if its attraction came from its centre needs the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md). And neither explains why masses attract, a question that Newton left open.

## Common mistakes

- **"Copernicus proved that the Earth moves."** He offered a coherent alternative. The strong evidence came later, from the telescope and above all from Newton's mechanics.
- **"The phases of Venus proved Copernicus right."** They ruled out Ptolemy's arrangement. They fit equally well with Tycho's compromise, in which the planets circle the Sun while the Sun circles the Earth.
- **"Kepler explained the orbits."** His laws describe them with great accuracy. The dynamical explanation is Newton's.
- **"Galileo stated Newton's first law."** He came close, for motion along the horizontal. The general statement for straight lines took shape later in the century, in the work of Descartes and Newton.
- **"The Moon does not fall."** It falls continually. Its sideways motion carries it along the curve of the orbit as it does so.
- **"It was a sudden break."** Many historians stress continuity with medieval work on motion and with the mathematics and astronomy of the Islamic world, and some reject the word *revolution* altogether. The label itself was made popular by twentieth-century historians.

## Connections

The page builds on [ancient and medieval physics](ancient-and-medieval-physics.md), which supplies both the Aristotelian picture that was replaced and the mean speed theorem that Galileo's law of fall extends. The physics is developed in [dynamics of circular motion](../../mechanics/newtonian-dynamics/dynamics-of-circular-motion.md) and [circular orbits](../../mechanics/gravitation-and-central-forces/circular-orbits.md). The story continues in *Nineteenth-century classical physics*, where the Newtonian programme is extended to heat, electricity and light, and in *History of Italian physics*. Whether such episodes follow a common pattern is the subject of *Kuhn and scientific revolutions*.
