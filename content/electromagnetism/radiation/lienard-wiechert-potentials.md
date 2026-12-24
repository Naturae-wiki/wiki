---
id: electromagnetism/radiation/lienard-wiechert-potentials
title: Lienard-Wiechert potentials
summary: The potentials and fields of a point charge in arbitrary motion.
prerequisites:
- electromagnetism/radiation/retarded-potentials
tags: [electromagnetism, radiation, point-charge, retarded-time, relativistic-beaming, moving-charges]
aliases: [potenziali di Liénard-Wiechert, campi di una carica in moto arbitrario]
references:
- title: Liénard–Wiechert potential
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Li%C3%A9nard%E2%80%93Wiechert_potential
  license: CC-BY-SA-4.0
  note: Checked the names and dates (Liénard 1898, Wiechert 1900), the single retarded time below light speed, and in words the fall-off of the velocity and acceleration fields.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

What is the field of one point charge that moves in any way it likes? Coulomb's law answers for a charge at rest. For a moving one, the field here and now cannot depend on where the charge is now, because that news has not arrived. It depends on where the charge was, and how it was moving, at one particular moment in the past.

Alfred-Marie Liénard in 1898 and, independently, Emil Wiechert in 1900 found the exact answer. The potentials look like Coulomb's, with the distance taken at the past moment and with one surprising extra factor that depends on the velocity. The fields that follow contain everything: Coulomb's law, the magnetic field of a moving charge, and radiation.

## Retarded time of a moving charge

A charge $q$ moves in vacuum along a known path $\vec w(t)$, always slower than light. An observer is at the fixed point $\vec r$. The field at time $t$ is determined by the **retarded time** $t_r$, at which a light signal must leave the charge to arrive at $\vec r$ at time $t$:

$$
t_r = t - \frac dc,\qquad d = |\vec d|,\qquad \vec d = \vec r - \vec w(t_r)
$$

This is an equation for $t_r$, since $d$ depends on it. For a charge slower than light it has at most one solution. If there were two, signals sent from two points of the path would arrive together, and the charge would have covered the distance between the points at an average speed of at least $c$.

Below, $\vec\beta = \vec v/c$ is the velocity in units of $c$, $\vec a$ the acceleration in $\mathrm{m/s^2}$, $\vers d = \vec d/d$ the direction from the charge to the observer, and $\gamma = 1/\sqrt{1 - \beta^2}$. All are taken **at the retarded time**. A key quantity is the number

$$
\kappa = 1 - \vers d\cdot\vec\beta
$$

which is less than 1 for a charge that approaches the observer and more than 1 for one that recedes.

## The potentials

For a point charge the density is $\rho(\vec r\,', t') = q\,\delta^3(\vec r\,' - \vec w(t'))$. Write the [retarded potential](retarded-potentials.md) with an integral over the emission time $t'$ and a delta function that selects the retarded one. The integral over space then puts $\vec r\,'$ at $\vec w(t')$:

$$
\phi = \frac{q}{4\pi\varepsilon_0}\int\frac{\delta(g(t'))}{|\vec r - \vec w(t')|}\,\dd t',\qquad g(t') = t' - t + \frac{|\vec r - \vec w(t')|}{c}
$$

The function $g$ vanishes at $t' = t_r$. For a delta function of a function, $\int\delta(g(t'))F(t')\,\dd t' = F(t_r)/|g'(t_r)|$. The distance changes at the rate $-\vers d\cdot\vec v$, so $g' = 1 - \vers d\cdot\vec\beta = \kappa$, which is positive. Hence

$$
\phi(\vec r, t) = \frac{1}{4\pi\varepsilon_0}\,\frac{q}{\kappa\,d},\qquad \vec A(\vec r, t) = \frac{\vec\beta}{c}\,\phi(\vec r, t)
$$

The second follows in the same way from $\vec J = \rho\vec v$ and $\mu_0 = 1/\varepsilon_0c^2$. These are the **Liénard-Wiechert potentials**, in the Lorenz gauge.

**Where the factor comes from.** Think of the charge as a small rod of length $L$ coming straight at you. Light from its rear end must start earlier to arrive together with that from the front, and at that earlier moment the rear was farther back. The rod you "read" with a single arrival time has length $L'$, where the rod moves $L' - L$ while light covers $L'$. So $(L' - L)/v = L'/c$ and $L' = L/(1 - \beta)$. The integral of the density over this apparent volume is $q/(1 - \beta)$, not $q$. The ratio does not depend on $L$, and stays when the rod shrinks to a point.

## The fields

Now compute $\vec E = -\nabla\phi - \partial\vec A/\partial t$. The difficulty is that $\vec r$ and $t$ also act through $t_r$. Differentiate the definition $c(t - t_r) = d$:

$$
\frac{\partial t_r}{\partial t} = \frac1\kappa,\qquad \nabla t_r = -\frac{\vers d}{c\kappa}
$$

(For the first, $c(1 - \dot t_r) = -\vers d\cdot\vec v\,\dot t_r$. For the second, $-c\nabla t_r = \vers d - (\vers d\cdot\vec v)\nabla t_r$.)

Let $s = \kappa d = d - \vec d\cdot\vec\beta$. Its derivatives are $\vers d - \vec\beta$ with respect to $\vec r$ at fixed $t_r$, and, with respect to $t_r$ at fixed $\vec r$,

$$
s' = -\vers d\cdot\vec v + \frac{v^2}{c} - \frac{\vec d\cdot\vec a}{c}
$$

With $K = q/4\pi\varepsilon_0$, $\phi = K/s$ and $\vec A = K\vec\beta/cs$,

$$
\vec E = \frac{K}{s^2}\left(\vers d - \vec\beta - \frac{s'}{c\kappa}\vers d\right) - \frac{K}{c\kappa}\left(\frac{\vec a}{cs} - \frac{\vec\beta s'}{s^2}\right) = \frac{K}{s^2}\left[(\vers d - \vec\beta)\left(1 - \frac{s'}{c\kappa}\right) - \frac{d\,\vec a}{c^2}\right]
$$

The bracket $1 - s'/c\kappa = (c\kappa - s')/c\kappa$ simplifies, because $c\kappa = c - \vers d\cdot\vec v$: it equals $(1 - \beta^2 + \vec d\cdot\vec a/c^2)/\kappa$. Finally, $(\vers d\cdot\vec a)(\vers d - \vec\beta) - \kappa\vec a$ is the double product $\vers d\times[(\vers d - \vec\beta)\times\vec a]$. So

$$
\vec E = \frac{q}{4\pi\varepsilon_0}\left[\frac{\vers d - \vec\beta}{\gamma^2\kappa^3d^2} + \frac{\vers d\times[(\vers d - \vec\beta)\times\vec a]}{c^2\kappa^3d}\right],\qquad \vec B = \frac1c\,\vers d\times\vec E
$$

The result for $\vec B = \nabla\times\vec A$ follows from the same derivatives. The two terms are very different.

- The **velocity field** falls as $1/d^2$ and does not contain $\vec a$. It is the field that the charge carries with it.
- The **acceleration field** falls as $1/d$, is perpendicular to $\vers d$, and is proportional to $a$. It is radiation.

![Left: a charge moving at 0.8 c passes 3 m below the observer. The field that arrives at this moment left it when it was 4 m back, 5 m away; yet the field points away from the present position. Right: angular pattern of the radiation of a charge accelerated along its velocity, for three speeds, each drawn with the same maximum. As the speed grows, the two lobes lean forward](../../../figures/electromagnetism/radiation/retarded-position-and-beaming.svg)

## Uniform motion: a surprise

If $\vec a = 0$ only the first term is left, along $\vers d - \vec\beta$. Multiply by $d$: $\vec d - \vec\beta d$. During the time $d/c$ that the signal has travelled, the charge has moved by $\vec vd/c = \vec\beta d$. So $\vec R = \vec d - \vec\beta d$ is the vector from the **present** position of the charge to the observer. The field points away from where the charge *is*, although it was produced by the charge where it *was*.

Express it by $R$ and the angle $\psi$ between $\vec R$ and $\vec v$. Squaring, $R^2 = d^2 - 2d\,\vec d\cdot\vec\beta + \beta^2d^2$ and $(\kappa d)^2 = d^2 - 2d\,\vec d\cdot\vec\beta + (\vec d\cdot\vec\beta)^2$. Their difference is $\beta^2d^2 - (\vec d\cdot\vec\beta)^2 = |\vec d\times\vec\beta|^2 = |\vec R\times\vec\beta|^2 = R^2\beta^2\sin^2\psi$. Therefore

$$
\vec E = \frac{q}{4\pi\varepsilon_0}\,\frac{1 - \beta^2}{(1 - \beta^2\sin^2\psi)^{3/2}}\,\frac{\vers R}{R^2}
$$

The field is that of Coulomb, weakened by $1 - \beta^2$ ahead of and behind the charge and strengthened by $\gamma$ at its sides. At $\beta = 0.9$ the two factors are $0.19$ and $2.29$.

There is no signal faster than light here. The field "extrapolates" the uniform motion. If the charge had stopped a moment ago, the distant field would still point to where it would have been.

## Worked example: a fast charge passing by

A charge $q = 1.0\unit{nC}$ moves along the $x$ axis at $0.80c$ and passes the origin at $t = 0$. What is the field at that instant at $y = 3.0\unit m$?

**Retarded position.** At $t_r = -d/c$ the charge was at $x = -0.80d$, so $d^2 = (3.0\unit m)^2 + 0.64d^2$. This gives $d = 5.0\unit m$, $x = -4.0\unit m$ and $t_r = -17\unit{ns}$.

**Potential.** $\vers d = (0.80, 0.60)$, $\kappa = 1 - 0.80\times0.80 = 0.36$ and $\kappa d = 1.8\unit m$. Then $\phi = 8.99\unit{V\,m}/1.8\unit m = 5.0\unit V$, against $3.0\unit V$ if the charge were at rest at the origin.

**Field.** $\vers d - \vec\beta = (0, 0.60)$: straight up, away from the origin. With $1/\gamma^2 = 0.36$,

$$
E = 8.99\unit{V\,m}\times\frac{0.60\times0.36}{0.36^3\times(5.0\unit m)^2} = 1.66\unit{V/m}
$$

This is $\gamma = 1/0.60$ times the static value of $1.00\unit{V/m}$, as the formula in $R$ and $\psi$ gives directly. The magnetic field is $B = \beta E/c = 4.4\unit{nT}$.

## Radiation at high speed

Far away the acceleration field dominates, with energy flux $S = \varepsilon_0cE^2$. An energy that the charge emits during $\dd t_r$ passes the observer during $\dd t = \kappa\,\dd t_r$. Per unit time *of the charge*, the power per unit solid angle is therefore $Sd^2\kappa$:

$$
\frac{\dd P}{\dd\Omega} = \frac{q^2}{16\pi^2\varepsilon_0c^3}\,\frac{\left|\vers d\times[(\vers d - \vec\beta)\times\vec a]\right|^2}{\kappa^5}
$$

If $\vec a$ is parallel to $\vec v$, and $\theta$ is the angle from $\vec v$, this is proportional to

$$
\frac{\sin^2\theta}{(1 - \beta\cos\theta)^5}
$$

For small $\beta$ the maximum is at $90^\circ$. Setting the derivative to zero gives $\cos\theta_\text{max} = (\sqrt{1 + 15\beta^2} - 1)/3\beta$: $38^\circ$ for $\beta = 0.5$, $13^\circ$ for $\beta = 0.9$ and $4^\circ$ for $\beta = 0.99$. At high speed the radiation is thrown forward into a cone whose opening is of order $1/\gamma$, whatever the direction of $\vec a$.

## Checks and limiting cases

- **At rest.** $\vec\beta = 0$, $\vec a = 0$: $\kappa = 1$, $\phi = q/4\pi\varepsilon_0d$, $\vec E$ is Coulomb's field, $\vec B = 0$.
- **Slow uniform motion.** To first order in $\beta$, $\vec E$ is the Coulomb field of the present position and $\vec B = \frac{\mu_0}{4\pi}q\vec v\times\vers R/R^2$, the form of the Biot-Savart law.
- **Slow acceleration.** For $\beta \to 0$ the second term is $-q\vec a_\perp/(4\pi\varepsilon_0c^2d)$, with $\vec a_\perp$ perpendicular to $\vers d$: the field from which the *Larmor formula* is derived.
- **Dimensions.** $a/(c^2d)$ is in $\mathrm{(m/s^2)/(m^3/s^2) = m^{-2}}$, like $1/d^2$.

## Common mistakes and limits

- **Putting $t_r$ into Coulomb's potential and forgetting $\kappa$.** In the example it would give $1.8\unit V$ instead of $5.0\unit V$.
- **Mixing times.** $\vec d$, $\vec v$ and $\vec a$ all belong to $t_r$; $\vec R$ belongs to the present and is useful only for uniform motion.
- **Using $\vec B = \vers R\times\vec E/c$.** The unit vector is $\vers d$, from the retarded position.
- **Applying the fields to the charge itself.** At the position of the charge they are infinite. How it responds to its own radiation is a separate problem.
- **Going beyond classical physics.** The charge must have a definite path, and must lose energy in portions much smaller than its own energy.

## Connections

The page evaluates the [retarded potentials](retarded-potentials.md) for one point charge. The acceleration field at low speed gives the *Larmor formula*. At high speed, with $\vec a$ perpendicular to $\vec v$, the factors $\kappa$ explain the narrow beam and the short pulses of *synchrotron radiation*. The flattened field of a uniformly moving charge agrees with what the *Lorentz transformations* give when applied to Coulomb's field, a sign that Maxwell's equations are already relativistic.
