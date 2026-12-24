---
id: relativity/solutions/event-horizons
title: Event horizons and black holes
summary: Boundaries of spacetime regions from which nothing can escape, and the structure of the Schwarzschild black hole.
prerequisites: [relativity/solutions/schwarzschild-solution]
tags: [general-relativity, event-horizon, black-holes, eddington-finkelstein-coordinates, singularity, photon-sphere]
aliases: [orizzonte degli eventi, buchi neri, buco nero di Schwarzschild]
references:
  - title: "Semiclassical causal geodesics: Schwarzschild spacetime case"
    author: Aleksandra Pędrak, Andrzej Góźdź, Patryk Mach, Włodzimierz Piechocki
    url: https://arxiv.org/abs/2611.34358
    license: CC-BY-4.0
    note: "Ingoing Eddington-Finkelstein coordinates, regular at the horizon, and the metric in them with the time coordinate v - r (eqs. 2 to 4)."
  - title: "Oppenheimer-Snyder type collapse for a collisionless gas"
    author: Håkan Andréasson, Gerhard Rein
    url: https://arxiv.org/abs/2410.06701
    license: CC-BY-4.0
    note: "Oppenheimer and Snyder 1939: a homogeneous ball of matter without pressure collapses to a singularity hidden behind an event horizon."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine a river that flows faster and faster towards a waterfall. Fish swim at a fixed top speed. Upstream they can go where they like, but beyond a certain line the water moves faster than any fish, and whoever crosses the line goes over the edge. Nothing marks the line: no wall, no foam. The event horizon of a black hole is such a line for light. It is not a surface made of something, but a limit in the pattern of light rays. Inside it, all paths that respect the speed of light lead towards the centre.

## Definition

An **event horizon** is the boundary of the region of spacetime from which no light ray can ever reach an observer arbitrarily far away. The region behind it is a **black hole**. Since nothing overtakes light, nothing else gets out either.

The definition assumes that spacetime becomes flat far away, and it speaks of the whole future: to know whether a light ray escapes, one must follow it for ever. For the [Schwarzschild solution](schwarzschild-solution.md), which is static outside the horizon, the answer is simple. If the whole mass $M$ lies inside

$$
r_\text s = \frac{2GM}{c^2},
$$

in metres, the horizon is the sphere $r = r_\text s$. Its area is $A = 4\pi r_\text s^2 = 16\pi G^2M^2/c^4$. We assume throughout no rotation, no charge and vacuum around the hole.

## The coordinates fail, not spacetime

With signature $(-,+,+,+)$ and $\dd\Omega^2 = \dd\theta^2+\sin^2\theta\,\dd\varphi^2$ the metric is

$$
\dd s^2 = -\left(1-\frac{r_\text s}r\right)c^2\dd t^2+\frac{\dd r^2}{1-r_\text s/r}+r^2\dd\Omega^2 .
$$

At $r = r_\text s$ one coefficient is infinite. The curvature there is finite, which suggests that $t$ is a bad label. Let us replace it with one carried by light. A radial ray going inwards has $\dd s = 0$ and $c\,\dd t = -\dd r/(1-r_\text s/r)$. Integrating,

$$
ct = -r-r_\text s\ln\left|\frac r{r_\text s}-1\right|+\text{const} .
$$

So the combination

$$
v = ct+r+r_\text s\ln\left|\frac r{r_\text s}-1\right|
$$

is constant along each ingoing ray. Use $v$, a length, in place of $t$. From $c\,\dd t = \dd v-\dd r/(1-r_\text s/r)$,

$$
-\left(1-\frac{r_\text s}r\right)c^2\dd t^2 = -\left(1-\frac{r_\text s}r\right)\dd v^2+2\,\dd v\,\dd r-\frac{\dd r^2}{1-r_\text s/r} .
$$

The last term cancels the one that diverges, and

$$
\dd s^2 = -\left(1-\frac{r_\text s}r\right)\dd v^2+2\,\dd v\,\dd r+r^2\dd\Omega^2 .
$$

These are the **ingoing Eddington-Finkelstein coordinates**. Nothing is infinite at $r_\text s$. Although the coefficient of $\dd v^2$ vanishes there, the mixed term keeps the metric invertible. The formula solves the vacuum equations for all $r>0$, so it extends the solution smoothly across the horizon. Only $r = 0$ remains, where the curvature truly diverges.

## Why nothing comes back

**Light.** For radial rays $\dd s = 0$ gives two families:

$$
\dd v = 0\quad\text{(ingoing)},\qquad \frac{\dd r}{\dd v} = \frac12\left(1-\frac{r_\text s}{r}\right)\quad\text{(outgoing)} .
$$

Outside, the second family moves to larger $r$. At $r_\text s$ it stands still. Inside, $\dd r/\dd v<0$: even light emitted outwards moves inwards.

**Everything else.** Let any body or ray move towards the future, with $\dd s^2\le0$. Solve the metric for the mixed term:

$$
2\,\dd v\,\dd r = \dd s^2+\left(1-\frac{r_\text s}r\right)\dd v^2-r^2\dd\Omega^2 .
$$

For $r<r_\text s$ no term on the right is positive. Towards the future $v$ never decreases: ingoing light keeps it constant, and everything else crosses ingoing rays from earlier to later ones. So $\dd r\le0$ whatever the motion or the thrust of the engines; and the ingoing ray itself, with $\dd v = 0$, falls by construction. Inside the horizon, decreasing $r$ is not a direction in space but the direction of time. The centre is not a place that one may avoid. It is a moment that arrives.

![Left: light near the horizon, with the time coordinate ct* equal to v minus r. Blue triangles are future light cones: their left edges are always at 45 degrees, while the right edges tilt inwards, are vertical at the horizon and point to the singularity inside. Dashed red lines are light rays sent outwards. Right: radius of a body falling from rest at great distance. In its own time (solid) it crosses the horizon and reaches the centre; in the time t of a distant observer (dashed) it only approaches the horizon](../../../figures/relativity/solutions/horizon-light-cones-and-fall.svg)

## Two accounts of one fall

**The falling observer.** For a radial fall from rest at infinity $\mathcal E = c^2$ and $L = 0$, and the radial equation of the Schwarzschild page reduces to $(\dd r/\dd\tau)^2 = c^2r_\text s/r$. The proper time from radius $r$ to the centre is

$$
\tau = \frac1c\int_0^r\sqrt{\frac{r'}{r_\text s}}\,\dd r' = \frac{2}{3}\,\frac{r^{3/2}}{c\,r_\text s^{1/2}} ,
$$

finite, and nothing special happens at $r_\text s$. From the horizon to the centre it takes $2r_\text s/3c$.

Engines cannot gain much. Inside, the metric gives

$$
c^2\dd\tau^2 = \frac{\dd r^2}{r_\text s/r-1}-\left(\frac{r_\text s}r-1\right)c^2\dd t^2-r^2\dd\Omega^2\le\frac{\dd r^2}{r_\text s/r-1} .
$$

With $r = r_\text s\sin^2\eta$ the integral is elementary, and the longest possible time inside is

$$
\tau_\text{max} = \frac1c\int_0^{r_\text s}\frac{\dd r}{\sqrt{r_\text s/r-1}} = \frac{2r_\text s}{c}\int_0^{\pi/2}\sin^2\eta\,\dd\eta = \frac{\pi r_\text s}{2c} .
$$

**The distant observer** never sees the crossing. Light sent out from a radius just above $r_\text s$ has $u = ct-r-r_\text s\ln(r/r_\text s-1)$ constant along it. Near the horizon $v$ of the falling source is nearly constant, so $u = v-2r-2r_\text s\ln(r/r_\text s-1)$ grows without limit as $r\to r_\text s$, and $r-r_\text s\propto e^{-u/2r_\text s}$. Light sent at equal intervals of the source's own time arrives more and more spread out, and the frequency received falls as

$$
\nu\propto e^{-ct/2r_\text s} .
$$

The image does not hover visibly for ever. It turns red and fades with a time constant $2r_\text s/c$, a fraction of a millisecond for a stellar mass.

## Other landmarks

**Light orbit.** The equation for light is $u'^2 = 1/b^2-u^2+r_\text su^3$, with $u = 1/r$ here, the prime for $\dd/\dd\varphi$, and $b$ the impact parameter. A circle needs the derivative of the right side to vanish, $-2u+3r_\text su^2 = 0$, so $r = \tfrac32r_\text s$, and then $u' = 0$ gives $b = \tfrac{3\sqrt3}2r_\text s = 2.60\,r_\text s$. The orbit is unstable. Rays from far away aimed closer than this $b$ are captured.

**Surface gravity.** To hold a body at rest at $r$ takes the acceleration $\frac{GM}{r^2}/\sqrt{1-r_\text s/r}$ on the spot, which diverges at $r_\text s$. Measured by the tension of a long massless rope held far away, it is smaller by the redshift factor $\sqrt{1-r_\text s/r}$, and at the horizon it tends to the finite value

$$
\kappa = \frac{GM}{r_\text s^2} = \frac{c^4}{4GM} .
$$

**Collapse.** By Birkhoff's theorem the vacuum outside a collapsing spherical star is the Schwarzschild metric. When the surface passes $r_\text s$ the horizon is complete and the star's matter cannot stop short of the centre, as Oppenheimer and Snyder found in 1939 for matter without pressure.

## Worked example

| | $10\,M_\odot$ | $4.3\times10^6\,M_\odot$ |
|---|---|---|
| $r_\text s$ | $29.5\unit{km}$ | $1.27\times10^7\unit{km}$ |
| free fall, horizon to centre | $66\unit{\mu s}$ | $28\unit s$ |
| longest time inside | $155\unit{\mu s}$ | $67\unit s$ |
| fading time $2r_\text s/c$ | $0.20\unit{ms}$ | $85\unit s$ |
| tidal stretch over $2\unit m$ at $r_\text s$ | $2.1\times10^8\unit{m/s^2}$ | $1.1\times10^{-3}\unit{m/s^2}$ |

The second column corresponds to the mass at the centre of our Galaxy. The last row uses $2GMh/r^3$ with $h = 2\unit m$, which for radial fall holds exactly in this metric for small $h$. The larger the hole, the gentler its horizon. A traveller could cross the second one without noticing.

## Checks and common mistakes

- **Dimensions.** $r_\text s/c$ is a time, and $c^4/(GM)$ is $\mathrm{(m^4/s^4)/(m^3/s^2)} = \mathrm{m/s^2}$.
- **Limit.** For $r_\text s\to0$, $v = ct+r$ and the outgoing speed is $\dd r/\dd v = \tfrac12$, that is $\dd r = c\,\dd t$: flat spacetime.
- **"Matter piles up at the horizon."** It only looks so in the coordinate $t$. In its own time it falls through.
- **"The horizon is where gravity is infinite."** Curvature there is finite. What diverges is the thrust needed to stay at rest.
- **"A black hole sucks."** At distances large compared with $r_\text s$ it attracts like any body of the same mass.
- **"Escape velocity $c$ explains it."** Newton's formula gives the same radius, but a Newtonian projectile could leave, rise and fall back, or escape with a rocket. Here it cannot even start outwards.
- **Taking $r = 0$ literally.** Infinite curvature signals that the theory has reached its limit. Quantum effects, not included here, are expected to matter.

## Connections

The page completes the [Schwarzschild solution](schwarzschild-solution.md), whose [Riemann tensor](../foundations-of-general-relativity/riemann-curvature-tensor.md) shows that $r_\text s$ is harmless. *Penrose diagrams* draw the same causal structure on a finite sheet. The *Kerr* and *Reissner-Nordstrom* solutions add rotation and charge, with two horizons. *Singularity theorems* show that collapse to a singularity does not need perfect symmetry. The area $A$ and the surface gravity $\kappa$ are the starting point of *black hole thermodynamics*.
