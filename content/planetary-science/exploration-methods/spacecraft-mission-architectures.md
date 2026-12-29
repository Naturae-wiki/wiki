---
id: planetary-science/exploration-methods/spacecraft-mission-architectures
title: Flybys, orbiters, landers and sample return
summary: The main kinds of planetary mission, what each can measure, and how the velocity change, propellant mass, distance and risk of each one decide which is chosen for a given target.
prerequisites: [aerospace-engineering/spaceflight/interplanetary-trajectories]
tags: [planetary-science, spaceflight, exploration]
aliases: [missioni spaziali planetarie, sonde spaziali, missioni di ritorno campioni]
references:
  - title: "Exploring the Outer Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59853/index.cnxml
    license: CC-BY-4.0
    note: Checked the list of giant planet missions by type and date, the Voyager Grand Tour, light-time delays and the need for autonomy and onboard power.
  - title: "The Nearest Planets: An Overview"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59845/index.cnxml
    license: CC-BY-4.0
    note: Took the semimajor axis of Mars, 1.52 AU, its diameter, 6,790 km, and its escape velocity, 5.0 km/s, for the worked example.
  - title: "Asteroids"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59866/index.cnxml
    license: CC-BY-4.0
    note: Checked that Hayabusa returned samples of Itokawa and the visits to Bennu and Ryugu.
  - title: "Water and Life on Mars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59856/index.cnxml
    license: CC-BY-4.0
    note: Checked that no Mars samples have yet been returned and the planetary protection requirements for a sample return.
  - title: "The Long-Haired Comets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59868/index.cnxml
    license: CC-BY-4.0
    note: Checked that comet Wild 2 was the target of the Stardust sample return mission.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every planetary mission answers the same question in a different way: how close to the target can we get, for how long, and what do we bring back? A spacecraft that simply flies past sees a planet for a few days. One that brakes into orbit watches it for years. One that lands can touch, drill and analyse the ground, but only at one spot. One that returns brings material to laboratories on Earth that no spacecraft could carry. Each step closer costs more velocity change, and through the rocket equation velocity change costs mass. That trade, together with distance and risk, sets the order in which the solar system has been explored.

## The four kinds of mission

A **flyby** follows a hyperbolic trajectory past the target, as described on the page on *interplanetary trajectories*. It needs no braking, so it can reach far targets quickly, and the encounter can bend the path towards another target. Its weakness is time: the closest approach lasts hours, the instruments see one hemisphere at one season, and slowly varying phenomena are missed. The first spacecraft at every giant planet were flybys: Pioneer 10 and 11 at Jupiter in 1973 and 1974, then the two Voyagers, and Voyager 2 remains the only spacecraft to have visited Uranus (1986) and Neptune (1989).

An **orbiter** fires its engine near closest approach to shed enough speed to be captured. It can then map the whole surface, follow the weather, measure the gravity field by tracking its own orbit, and watch a magnetosphere change with time. Galileo (from 1995) and Juno (from 2016) orbited Jupiter, and Cassini orbited Saturn from 2004.

An **atmospheric probe or lander** goes down to the surface or into the atmosphere. It measures composition, pressure and temperature in place, and on a solid surface can dig, drill and run laboratory instruments. Its view is local, and its lifetime may be minutes (the Galileo probe in Jupiter's atmosphere) or years (rovers on Mars). Landing also needs a way to lose the orbital speed: a heat shield and parachute where there is an atmosphere, rockets alone where there is none.

A **sample return** mission collects material and brings it to Earth. Laboratories can then date rocks by radioactive decay, measure isotope ratios to parts per million and repeat measurements for decades with instruments not yet invented. Apollo astronauts brought back lunar rock, Stardust returned dust from comet Wild 2, and Hayabusa returned grains from asteroid Itokawa. No samples have yet been returned from Mars.

## Why each step costs more

A spacecraft arrives at a planet of mass $M$ with speed $v_\infty$ relative to the planet, far from it. By energy conservation its speed at a periapsis distance $r_p$ is

$$
v_p = \sqrt{v_\infty^2 + \frac{2GM}{r_p}},
$$

since $2GM/r_p$ is the square of the escape speed at $r_p$. A flyby keeps this speed and leaves again. To stay, the spacecraft must slow down at periapsis to the speed of a bound orbit. For an ellipse with periapsis $r_p$ and apoapsis $r_a$, semi-major axis $a = (r_p + r_a)/2$, the vis-viva equation gives

$$
v_\text{ell} = \sqrt{GM\left(\frac{2}{r_p} - \frac{1}{a}\right)},
$$

which for a circular orbit ($a = r_p$) becomes $v_\text{circ} = \sqrt{GM/r_p}$. The capture burn is $\Delta v = v_p - v_\text{ell}$, smallest for a very long ellipse and largest for a low circular orbit.

The [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md) turns this into mass. With exhaust speed $v_e$, a burn $\Delta v$ needs a fraction

$$
\frac{m_\text{prop}}{m_0} = 1 - e^{-\Delta v / v_e}
$$

of the spacecraft's mass before the burn to be propellant. The fraction grows exponentially, so mission stages multiply. A lander must carry its descent system to orbit, the orbiter must carry the lander, and for sample return the ascent vehicle and the return stage ride along for every burn before their own.

## Worked example: arriving at Mars

Take a Hohmann transfer from Earth at $1.00\unit{AU}$ to Mars at $1.52\unit{AU}$, with circular orbits. Earth's orbital speed, a circumference of $2\pi\unit{AU}$ covered in one year, is $29.8\unit{km/s}$, and circular speeds scale as $r^{-1/2}$, so Mars moves at $29.8/\sqrt{1.52} = 24.17\unit{km/s}$. At aphelion of the transfer orbit the spacecraft moves at

$$
v_\text{a} = 29.8\unit{km/s}\times\sqrt{\frac{2 \times 1.00}{1.52\,(1.00 + 1.52)}} = 21.53\unit{km/s},
$$

so it arrives with $v_\infty = 24.17 - 21.53 = 2.64\unit{km/s}$.

Mars has a diameter of $6790\unit{km}$, so $R = 3395\unit{km}$, and an escape speed of $5.0\unit{km/s}$ at its surface. Since $v_\text{esc}^2 = 2GM/R$, $GM = (5.0\times10^3)^2 \times 3.395\times10^6 / 2 = 4.24\times10^{13}\unit{m^3/s^2}$. Choose a periapsis $300\unit{km}$ above the surface, $r_p = 3695\unit{km}$.

```python
import math
GM, R = 4.244e13, 3.395e6           # Mars, m^3/s^2 and m
vinf, rp, ve = 2.64e3, R + 300e3, 3.1e3
vp = math.sqrt(vinf**2 + 2*GM/rp)
a_ell = (rp + R + 33000e3) / 2      # ellipse with apoapsis 33,000 km up
for name, v in [("ellipse", math.sqrt(GM*(2/rp - 1/a_ell))), ("circle", math.sqrt(GM/rp))]:
    dv = vp - v
    print(f"{name}: dv = {dv/1e3:.2f} km/s, propellant {100*(1-math.exp(-dv/ve)):.0f} %")
```

```output
ellipse: dv = 0.91 km/s, propellant 25 %
circle: dv = 2.08 km/s, propellant 49 %
```

The speed at periapsis is $5.47\unit{km/s}$. With an exhaust speed of $3.1\unit{km/s}$, typical of storable bipropellant engines and assumed here, capture into a long ellipse costs a quarter of the arriving mass, while going straight into a low circular orbit costs half. This is why orbiters at Mars usually capture into an ellipse and then lower the apoapsis gradually by dipping into the upper atmosphere, a technique called aerobraking, which trades propellant for months of time.

Now an idealized sample return using one vehicle: capture into low orbit ($2.08\unit{km/s}$), land using the atmosphere (taken as free here), climb back to low orbit (at least the circular speed at the surface, $\sqrt{GM/R} = 3.54\unit{km/s}$, before gravity and drag losses), and leave on the return transfer ($2.08\unit{km/s}$ again, by symmetry). The total is about $7.7\unit{km/s}$, and $1 - e^{-7.7/3.1} = 0.92$: the propellant would be 92 percent of the mass, leaving 8 percent for everything else. Real designs split the work between several vehicles to escape that exponential, but the comparison shows why sample return from a planet with strong gravity is so much harder than from a small asteroid, where landing and leaving cost almost nothing.

![Propellant as a percentage of spacecraft mass against the velocity change needed after leaving Earth, for an exhaust speed of 3.1 km per second. The four marked points are the Mars cases of the worked example: a flyby needs none, capture into a long ellipse about a quarter, capture into a low circular orbit about half, and an idealized single-vehicle sample return more than nine tenths.](../../../figures/planetary-science/exploration-methods/mission-propellant-fraction.svg)

## Checks

As $v_\infty \to 0$ the arrival speed at periapsis tends to the local escape speed, and capture into a near-parabolic orbit costs almost nothing, as it should. For a body with negligible mass, $GM \to 0$, and $v_p \to v_\infty$: the spacecraft must cancel its whole approach speed to stay, which is why missions to small asteroids spend months matching orbits before arrival. The dimensions of $GM/r$ are $\mathrm{m^2/s^2}$, a speed squared, as each formula requires.

## Distance, power and risk

Velocity change is not the only constraint. Light takes hours to reach the outer planets, so a spacecraft there cannot be steered in real time and must handle faults on its own. Sunlight falls as the inverse square of distance, so outer solar system missions carry radioisotope power sources or very large solar arrays. Data rates fall with distance in the same way, which limits how much a flyby can send home while it passes. Each added stage, from entry to landing to ascent, is a new way to fail, so missions to a new target usually follow the sequence flyby, orbiter, lander, sample return, with each one finding where and what the next should study.

## Common misconceptions

**"An orbiter is always better than a flyby."** For a distant target an orbiter may need more propellant than can be launched, or a much longer trip on a slower trajectory to lower $v_\infty$. Voyager 2's flybys reached Uranus and Neptune within twelve years using gravity assists that an orbiter could not have used to stop.

**"Landing is the hard part, so it costs the most propellant."** On a body with an atmosphere most of the landing speed is removed by drag on a heat shield. The propellant cost comes from leaving again.

**"Laboratory analysis on a rover makes sample return unnecessary."** A rover carries a fixed set of instruments chosen years before launch, limited by mass and power. Returned samples can be studied by any technique, including future ones, and must be handled under strict planetary protection rules in case they hold life.

## Connections

The arrival speed comes from the *interplanetary trajectories* page and the burn costs from the [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md); changing an orbit once captured is the subject of [orbital manoeuvres](../../aerospace-engineering/spaceflight/orbital-manoeuvres.md). Later pages describe what the spacecraft carry: *in situ instruments*, *radio science and gravity mapping* from tracking orbiters, and *planetary radar*.
