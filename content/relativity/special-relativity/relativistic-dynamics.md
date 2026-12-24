---
id: relativity/special-relativity/relativistic-dynamics
title: Relativistic dynamics
summary: Relativistic momentum, energy and force, and the four-momentum.
prerequisites: [relativity/special-relativity/four-vectors]
tags: [relativity, special-relativity, momentum, energy, four-momentum, force]
aliases: [dinamica relativistica, quantità di moto relativistica]
references:
  - title: Tests of relativistic energy and momentum
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tests_of_relativistic_energy_and_momentum
    license: CC-BY-SA-4.0
    note: Checked Bertozzi's experiment (1962 and 1964, 0.5 to 15 MeV, 8.4 m flight, calorimetry, 10 per cent errors) and the test by Rogers et al. (1940, within 1 per cent).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Push a body with a constant force for long enough and Newton's second law takes it past the speed of light. Something in the law must give way. What survives is its deepest part: momentum is conserved, and force is the rate at which momentum is transferred. What changes is the relation between momentum and velocity. Near the speed of light a body keeps gaining momentum and energy without limit, while its speed hardly grows. Relativistic dynamics makes this precise, and finds that energy and momentum are the time and space parts of a single four-vector.

## Definitions

A particle of mass $m$ (in kilograms) moves with velocity $\vec u$ in an inertial frame, and $\gamma_u = 1/\sqrt{1-u^2/c^2}$. Its **momentum** and **total energy** are

$$
\vec p = \gamma_u m\vec u,\qquad E = \gamma_u mc^2 ,
$$

in $\mathrm{kg\,m/s}$ and joules. They form the **four-momentum**, the mass times the [four-velocity](four-vectors.md):

$$
P = mU = \left(\frac{E}{c}, \vec p\right).
$$

Here $m$ is the mass measured in the rest frame of the particle, a number on which all frames agree. The law of motion keeps the form that Newton gave it,

$$
\vec F = \frac{\dd\vec p}{\dd t} ,
$$

with $\vec F$ in newtons. The **kinetic energy** is the part of the energy due to motion,

$$
K = E - mc^2 = (\gamma_u - 1)\,mc^2 .
$$

## Why the momentum is not $m\vec u$

Assume that some momentum is conserved in collisions, in every inertial frame. By isotropy it must point along $\vec u$, so write $\vec p = f(u)\,\vec u$, with $f(u) \to m$ at low speed. A symmetric collision fixes $f$.

Two identical balls graze each other elastically. In the frame $S$, ball $A$ moves up along $y$ at speed $w$ and bounces back at speed $w$. The frame $S'$ moves at $v$ along $x$. In it, ball $B$ does exactly the mirror image: it moves along $y'$ at the same speed $w$, downwards, and bounces back. Such a collision exists by symmetry, since the balls are identical and neither frame is privileged.

What does $S$ say of ball $B$? The transverse velocity transforms as $u_y = u'_y/\gamma_v$ when $u'_x = 0$ (from the components of the four-velocity: $\gamma_u u_y$ is unchanged by the boost, and $\gamma_u = \gamma_v\gamma_{u'}$). So $B$ has $u_x = v$ and a transverse speed $w/\gamma_v$. Conservation of the $y$ momentum in $S$ requires the two balls to exchange equal amounts:

$$
2f(w)\,w = 2f(u_B)\,\frac{w}{\gamma_v}\quad\Rightarrow\quad f(u_B) = \gamma_v\,f(w).
$$

Now let the collision become a very light touch, $w \to 0$. Then $u_B \to v$, $f(w) \to m$, and

$$
f(v) = \gamma_v\,m .
$$

The Newtonian $m\vec u$ would give $f(v) = m$ and would not be conserved in $S$. The derivation shows that $\gamma_um\vec u$ is the only candidate. That momentum so defined *is* conserved is a fact of experiment, confirmed daily at particle accelerators.

## Why energy comes along

Suppose that the total $\vec p$ of a set of colliding particles is conserved in every frame. In $S'$, by the four-vector rule,

$$
\sum p'_x = \gamma\left(\sum p_x - \beta\,\sum\frac{E}{c}\right).
$$

If $\sum p'_x$ and $\sum p_x$ both keep their values through the collision, so must $\sum E$, with $E = \gamma_umc^2$. Conservation of momentum in all frames is impossible without conservation of the fourth component. We still have to show that this component deserves the name of energy.

**Power.** The squared norm of the four-velocity is $c^2$, so $P\cdot P = m^2c^2$, that is

$$
E^2 = (pc)^2 + (mc^2)^2 .
$$

Differentiate with respect to $t$ at constant $m$: $E\,\dd E/\dd t = c^2\,\vec p\cdot\dd\vec p/\dd t$. Since $c^2\vec p/E = \vec u$,

$$
\frac{\dd E}{\dd t} = \vec F\cdot\vec u .
$$

The right side is the rate at which the force does work. So $E$ grows by exactly the work done on the particle. Starting from rest, where $E = mc^2$, the work is $(\gamma_u - 1)mc^2$, the kinetic energy given above. The constant $mc^2$ cannot be fixed by the work alone; that it is part of $E$ is required by the four-vector rule, and its physical meaning is the subject of *mass-energy equivalence*.

Two relations are worth remembering, because they avoid $\gamma_u$ altogether:

$$
E^2 = (pc)^2 + (mc^2)^2,\qquad \frac{\vec u}{c} = \frac{\vec p\,c}{E}.
$$

They also hold for $m = 0$, where $\gamma_um$ is meaningless. Then $E = pc$ and $u = c$: a massless particle always moves at the speed of light.

![Left: speed against kinetic energy. The Newtonian curve (dashed) passes the speed of light when K is half of the rest energy; the relativistic curve (solid) approaches it and never arrives. Right: total energy against momentum. The solid hyperbola starts at the rest energy with the shape of the Newtonian parabola (dashed) and closes on the line of a massless particle (thick). The dot is an electron with kinetic energy 1 MeV](../../../figures/relativity/special-relativity/energy-momentum-hyperbola.svg)

## Force and acceleration are not parallel

Differentiate $\vec p = \gamma_um\vec u$, with $m$ constant and $\dd\gamma_u/\dd t = \gamma_u^3\,\vec u\cdot\vec a/c^2$:

$$
\vec F = \gamma_u m\vec a + \gamma_u^3m\,\frac{\vec u\cdot\vec a}{c^2}\,\vec u .
$$

The second term points along the velocity, so in general $\vec F$ and $\vec a$ have different directions. To solve for $\vec a$, use $\vec F = \dd(E\vec u/c^2)/\dd t = (E/c^2)\,\vec a + (\vec F\cdot\vec u)\,\vec u/c^2$, and therefore

$$
\vec a = \frac{1}{\gamma_um}\left[\vec F - \frac{(\vec F\cdot\vec u)\,\vec u}{c^2}\right].
$$

Two cases are simple. If $\vec F \perp \vec u$, then $F = \gamma_uma$. If $\vec F \parallel \vec u$, then $F = \gamma_uma\,(1 + \gamma_u^2u^2/c^2) = \gamma_u^3ma$. It is harder to change the speed of a fast body than its direction.

**Four-force.** Dividing by proper time instead of $t$ gives a four-vector,

$$
\mathcal F = \frac{\dd P}{\dd\tau} = \gamma_u\left(\frac{\vec F\cdot\vec u}{c}, \vec F\right).
$$

For constant mass it is $m$ times the four-acceleration, and so $\mathcal F\cdot U = 0$.

## Worked examples

**A constant force.** A particle starts from rest under a constant force $F$. Then $p = Ft$, and $\gamma_uu = Ft/m$ gives

$$
u = \frac{Ft/m}{\sqrt{1 + (Ft/mc)^2}} .
$$

At first $u \approx Ft/m$; at long times $u \to c$. An electron in an electric field of $1\unit{MV/m}$ feels $F = 1.602\times10^{-13}\unit{N}$, and with $m = 9.109\times10^{-31}\unit{kg}$ the ratio $Ft/mc$ is $0.587$ after $1\unit{ns}$. The speed is $0.506\,c$, against $0.587\,c$ in Newtonian mechanics. After $10\unit{ns}$ it is $0.986\,c$, and Newton would say $5.9\,c$.

**An electron with 1 MeV of kinetic energy.** The electron has $mc^2 = 0.511\unit{MeV}$. After crossing $1$ million volts, $E = 1.511\unit{MeV}$ and $\gamma_u = 2.957$. The momentum follows from

$$
pc = \sqrt{1.511^2 - 0.511^2}\unit{MeV} = 1.422\unit{MeV},
$$

and the speed is $u/c = 1.422/1.511 = 0.941$. Newton's $K = \tfrac12mu^2$ would give $1.98\,c$.

**The same electron in a magnetic field.** A magnetic field $B$ at right angles to the velocity gives a force $euB$, always perpendicular to $\vec u$. The speed is constant and the path a circle of radius $r$, with $a = u^2/r$. From $euB = \gamma_umu^2/r$,

$$
r = \frac{\gamma_umu}{eB} = \frac{p}{eB} .
$$

With $p = 1.422\unit{MeV}/c = 7.60\times10^{-22}\unit{kg\,m/s}$ and $B = 0.1\unit{T}$, $r = 4.7\unit{cm}$. The Newtonian momentum for this kinetic energy, $\sqrt{2mK}$, would give $3.4\unit{cm}$. Curvature in a magnetic field measures momentum directly, which is how particle detectors use it.

## Experimental evidence

Deflection of fast electrons in magnetic and electric fields tests $\vec p = \gamma_um\vec u$. After less precise work from 1901 on, Rogers and collaborators confirmed it within $1\,\%$ in 1940. The left curve of the figure was measured directly by Bertozzi in the early 1960s. Electrons with kinetic energies from $0.5$ to $15\unit{MeV}$ were timed over a flight of $8.4\unit{m}$, and their energy was checked by the heat they released in an aluminium disc. The speeds followed the relativistic curve, within errors of about $10\,\%$.

## Checks and limiting cases

- **Dimensions.** $\gamma_umc^2$ is in $\mathrm{kg\,m^2/s^2} = \mathrm{J}$, and $pc$ too.
- **Low speed.** Expanding, $K = \tfrac12mu^2\left(1 + \tfrac34\,u^2/c^2 + \dots\right)$. At $u = 0.1\,c$ the Newtonian value is too small by about $0.75\,\%$.
- **High energy.** When $E \gg mc^2$, $E \approx pc$. Going from $0.99\,c$ to $0.999\,c$ raises $\gamma_u$ from $7.1$ to $22.4$: the speed changes by $1\,\%$, the energy by a factor of three.
- **Speed limit.** $K \to \infty$ as $u \to c$, so no finite work brings a massive particle to $c$.

## Common mistakes

- **Using $K = \tfrac12\gamma_umu^2$.** Putting $\gamma_u$ into Newton's formula is wrong. Use $K = (\gamma_u - 1)mc^2$.
- **Writing $\vec F = \gamma_um\vec a$ in general.** It holds only when the force is perpendicular to the velocity.
- **"The mass grows with speed."** Some older books call $\gamma_um$ the relativistic mass. It works in $\vec p$ but not in $\vec F = m\vec a$, where no single mass does. In this wiki $m$ is always the invariant mass.
- **Confusing $E$ with $K$.** For the electron above they are $1.511$ and $1\unit{MeV}$. "A 1 MeV electron" conventionally refers to $K$.
- **Forgetting the assumptions.** The equation $\dd E/\dd t = \vec F\cdot\vec u$ and the orthogonality $\mathcal F\cdot U = 0$ need constant $m$. A body that is heated changes its mass.

## Connections

The page applies the algebra of [four-vectors](four-vectors.md) to [momentum](../../mechanics/newtonian-dynamics/momentum.md) and [Newton's laws](../../mechanics/newtonian-dynamics/newtons-laws.md). The term $mc^2$ leads to *mass-energy equivalence*. Conservation of $P$ is the tool for *relativistic collisions* and for the *kinematics of reactions and decays*. The magnetic example is an application of the *Lorentz force*, and the uniformly accelerated particle is the rocket of the four-vector page seen from the ground.
