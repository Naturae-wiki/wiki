---
id: aerospace-engineering/spaceflight/interplanetary-trajectories
title: "Interplanetary trajectories and gravity assists"
summary: "Patched conics, launch windows, departure energy, and how a planet's flyby changes a spacecraft's speed."
prerequisites: [aerospace-engineering/spaceflight/orbital-manoeuvres]
tags: [spaceflight, patched-conics, gravity-assist, launch-window, orbital-mechanics]
aliases: [traiettorie interplanetarie, fionda gravitazionale, coniche raccordate]
references:
  - title: Gravity assist
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gravity_assist
    license: CC-BY-SA-4.0
    note: "Checked: speed relative to the planet is equal before and after, speed relative to the Sun changes, momentum is exchanged with the planet, the atmosphere limits the closest approach."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spacecraft on its way to Mars is pulled by the Earth, the Sun and Mars together, and this problem has no simple exact solution. But the pulls take turns. Near the Earth the Earth decides the motion, for months in between the Sun does, and near Mars, Mars does. So we solve three easy two-body problems and join them end to end. This is the method of **patched conics**. The same picture explains the gravity assist: seen from a planet, a flyby only turns the velocity, but seen from the Sun, it can change the speed a great deal.

## Where one body hands over to the next

Let a planet of gravitational parameter $\mu_p = GM_p$ (in $\mathrm{m^3/s^2}$) circle the Sun, of parameter $\mu_s$, at distance $R$. A spacecraft is at distance $r \ll R$ from the planet. It can be described in two ways.

- **Around the planet:** the main acceleration is $\mu_p/r^2$. The Sun disturbs it only through the *difference* of its pull on spacecraft and planet, a [tidal](../../mechanics/gravitation-and-central-forces/tides.md) term of about $\mu_sr/R^3$.
- **Around the Sun:** the main acceleration is $\mu_s/R^2$, and the planet disturbs it by $\mu_p/r^2$.

The better description has the smaller ratio of disturbance to main term. The two ratios are equal when

$$
\frac{\mu_sr/R^3}{\mu_p/r^2} = \frac{\mu_p/r^2}{\mu_s/R^2} \quad\Rightarrow\quad r^5 = R^5\left(\frac{\mu_p}{\mu_s}\right)^2,
$$

which defines the radius of the **sphere of influence**,

$$
r_\text{SOI} = R\left(\frac{\mu_p}{\mu_s}\right)^{2/5} .
$$

It is $9.2\times10^5\unit{km}$ for the Earth, $5.8\times10^5\unit{km}$ for Mars and $4.8\times10^7\unit{km}$ for Jupiter. This is large compared with the planet, so from the planet's side it counts as infinity. It is small compared with $R$ ($0.6\,\%$ for the Earth), so from the Sun's side it counts as a point.

## Leaving the Earth

In the Sun's frame, the spacecraft must leave the Earth's position with some velocity $\vec v$, while the Earth moves with $\vec V$. The velocity relative to the Earth when its pull has faded is the **hyperbolic excess velocity**

$$
\vec v_\infty = \vec v - \vec V .
$$

Near the Earth the path is a hyperbola with energy per unit mass $\tfrac12v_\infty^2 > 0$. Launch vehicles are rated by the **characteristic energy** $C_3 = v_\infty^2$, usually quoted in $\mathrm{km^2/s^2}$. From a circular parking orbit of radius $r_1$, [energy conservation](../../mechanics/gravitation-and-central-forces/orbital-energy.md) gives the speed needed just after the burn, and the cost:

$$
\frac{v_1^2}{2} - \frac{\mu}{r_1} = \frac{v_\infty^2}{2} \quad\Rightarrow\quad
\Delta v = \sqrt{v_\infty^2 + \frac{2\mu}{r_1}} - \sqrt{\frac{\mu}{r_1}} .
$$

**Launch windows.** For a [Hohmann transfer](orbital-manoeuvres.md) around the Sun the target planet must be ahead of the Earth by the angle $\alpha = \pi - \omega_2t_t$ at departure, where $\omega_2$ is its angular speed and $t_t$ the time of flight. This arrangement returns once every synodic period, $2\pi/|\omega_1 - \omega_2|$, where $\omega_1$ is the Earth's angular speed.

## Worked example: Earth to Mars

Take circular, coplanar orbits of radii $1.496\times10^8\unit{km}$ and $2.279\times10^8\unit{km}$, with $\mu_s = 1.3271\times10^{11}\unit{km^3/s^2}$.

1. **Around the Sun.** The planets move at $29.78$ and $24.13\unit{km/s}$. The transfer ellipse has $a = 1.888\times10^8\unit{km}$, speed $32.73\unit{km/s}$ at the Earth and $21.48\unit{km/s}$ at Mars. It takes $259$ days.
2. **Departure.** $v_\infty = 32.73 - 29.78 = 2.94\unit{km/s}$, so $C_3 = 8.66\unit{km^2/s^2}$. From a parking orbit with $r_1 = 6678\unit{km}$ ($\mu = 398\,600\unit{km^3/s^2}$), the speed after the burn is $11.32\unit{km/s}$ and $\Delta v = 3.59\unit{km/s}$.
3. **Window.** Mars must be $44.3^\circ$ ahead at launch, and the opportunity returns every $780$ days, a little over two years.
4. **Arrival.** Mars catches up with the slower spacecraft at $v_\infty = 24.13 - 21.48 = 2.65\unit{km/s}$. Braking into a circular orbit of radius $3690\unit{km}$ ($\mu = 42\,828\unit{km^3/s^2}$) costs $2.09\unit{km/s}$.

Step 2 hides a surprise. Merely escaping from the parking orbit costs $3.20\unit{km/s}$. Only $0.39\unit{km/s}$ more leaves $2.94\unit{km/s}$ at infinity, because the energy gained in a burn is proportional to the speed at which it is made. This is the Oberth effect, and it is why one burns deep in the planet's field and not after leaving it.

## Gravity assist

During a flyby the planet's gravity does no net work in the planet's frame: the spacecraft leaves with the same $v_\infty$ with which it arrived. Only the direction turns, by an angle $\delta$.

To find $\delta$, use the [orbit equation](../../mechanics/gravitation-and-central-forces/orbit-equation.md) $r = p/(1 + e\cos\theta)$, where $p$ is a constant length, $e$ the eccentricity and $\theta$ the angle from periapsis. The distance becomes infinite at $\cos\theta_\infty = -1/e$. The two asymptotes make the angle $2\theta_\infty$ at the planet; without deflection it would be $\pi$, so $\delta = 2\theta_\infty - \pi$ and $\sin(\delta/2) = -\cos\theta_\infty = 1/e$. The periapsis distance is $r_p = |a|(e - 1)$, and the energy $\tfrac12v_\infty^2 = \mu_p/(2|a|)$ gives $|a| = \mu_p/v_\infty^2$. Therefore

$$
\sin\frac\delta2 = \frac1e, \qquad e = 1 + \frac{r_pv_\infty^2}{\mu_p} .
$$

A slow, close pass by a massive planet turns most. In the Sun's frame the velocity is $\vec v = \vec V + \vec v_\infty$. The planet's velocity $\vec V$ hardly changes during the encounter, so the change is the base of an isosceles triangle:

$$
|\Delta\vec v| = |\vec v_{\infty,\text{out}} - \vec v_{\infty,\text{in}}| = 2v_\infty\sin\frac\delta2 .
$$

The energy per unit mass around the Sun changes by $\tfrac12|\vec V + \vec v_{\infty,\text{out}}|^2 - \tfrac12|\vec V + \vec v_{\infty,\text{in}}|^2$. The squares of $V$ and $v_\infty$ cancel, leaving

$$
\Delta\varepsilon = \vec V\cdot\Delta\vec v .
$$

The spacecraft gains energy if it is turned towards the planet's direction of motion, which happens when it passes *behind* the planet. Passing in front, it loses energy, which is useful for going inward.

![Left: Hohmann transfer from Earth to Mars, orbits to scale. Filled markers are the planets at departure, open markers at arrival. Mars starts ahead by the angle $\alpha = 44.3$ degrees. Right: velocities at the Jupiter flyby of the text, to scale, in km/s. The velocity relative to Jupiter keeps its length and moves along the dotted circle by the angle $\delta = 116$ degrees, while the velocity relative to the Sun more than doubles.](../../../figures/aerospace-engineering/spaceflight/earth-mars-transfer-and-jupiter-flyby.svg)

**Example.** A Hohmann transfer to Jupiter ($V = 13.06\unit{km/s}$, $\mu_p = 1.267\times10^8\unit{km^3/s^2}$) arrives with $7.41\unit{km/s}$, so $v_\infty = 5.64\unit{km/s}$, directed backwards relative to $\vec V$. Let it pass at $r_p = 7.15\times10^5\unit{km}$, ten Jupiter radii. Then $e = 1.180$, $\delta = 115.9^\circ$ and $|\Delta\vec v| = 9.57\unit{km/s}$. The components after the flyby are $13.06 - 5.64\cos115.9^\circ = 15.52\unit{km/s}$ along $\vec V$ and $5.08\unit{km/s}$ across it, a speed of $16.33\unit{km/s}$. The aphelion moves from Jupiter's orbit at $5.2$ to $19.4$ astronomical units, without propellant.

## Checks, mistakes and connections

- **Distant flyby.** For $r_p\to\infty$, $e\to\infty$ and $\delta\to0$: nothing happens.
- **Largest effect.** At fixed $r_p$, $|\Delta\vec v| = 2v_\infty/(1 + r_pv_\infty^2/\mu_p)$ is greatest at $v_\infty = \sqrt{\mu_p/r_p}$, where it equals $\sqrt{\mu_p/r_p}$. A very fast spacecraft is hardly turned, and a very slow one has little velocity to turn.
- **"The planet's pull accelerates it going in, so it leaves faster."** What it gains falling in, it loses climbing out. The gain exists because the planet *moves*. It is an [elastic collision](../../mechanics/newtonian-dynamics/elastic-collisions.md) without contact, and the planet loses the same energy, a negligible part of its own.
- **Adding speeds as numbers.** Away from tangent transfers, $\vec v_\infty$ must be found by subtracting vectors.
- **Limits.** The closest approach must stay above the surface and any dense atmosphere. Real orbits are elliptical and slightly inclined, so each launch window has a different $C_3$. Patched conics are a first design, later refined by numerical integration. They fail for slow paths near the [Lagrange points](../../mechanics/gravitation-and-central-forces/lagrange-points.md), where two bodies matter equally.

Engines with continuous low thrust, treated in [electric propulsion](../propulsion/electric-propulsion.md), need a different method, because their burns are not short.
