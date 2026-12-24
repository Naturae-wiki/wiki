---
id: electromagnetism/radiation/retarded-potentials
title: Retarded potentials
summary: Solutions of the wave equations for the potentials in which the source is evaluated at the earlier retarded time.
prerequisites: [electromagnetism/maxwells-equations/potentials-and-gauges, electromagnetism/boundary-value-problems/greens-functions-in-electrostatics]
tags: [electromagnetism, radiation, retarded-potentials, retarded-time, causality, greens-functions]
aliases: [potenziali ritardati, tempo ritardato]
references:
  - title: "Doppler Signature in Electrodynamic Retarded Potentials"
    author: "G. Perosa, S. Di Mitri, W. A. Barletta, F. Parmigiani"
    url: https://arxiv.org/abs/2202.05393
    license: CC-BY-4.0
    note: "Checked the Lorenz-gauge wave equations, the retarded Green's function, the retarded time, and the rejection of the advanced solution."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at the Sun and you see it as it was about eight minutes ago. Look at the night sky and every star shows a different past. Electric and magnetic influences work in the same way. What a charge does now is felt at a distance $d$ only after the time $d/c$, so the potential here and now is made up of contributions from the charges *as they were*, each at its own moment in the past.

The retarded potentials say this in one formula. It is Coulomb's integral with a single change: the density of each source element is read at the earlier time at which a signal had to leave it in order to arrive now. From this small change come all electromagnetic radiation and every antenna.

## Statement

In the [Lorenz gauge](../maxwells-equations/potentials-and-gauges.md) the potentials in vacuum satisfy

$$
\nabla^2\phi - \frac{1}{c^2}\frac{\partial^2\phi}{\partial t^2} = -\frac{\rho}{\varepsilon_0},\qquad \nabla^2\vec A - \frac{1}{c^2}\frac{\partial^2\vec A}{\partial t^2} = -\mu_0\vec J
$$

Let $\rho(\vec r\,', t)$, in $\mathrm{C/m^3}$, and $\vec J(\vec r\,', t)$, in $\mathrm{A/m^2}$, be confined to a finite region with no conductors or boundaries around. The **retarded potentials** at the point $\vec r$ and time $t$ are

$$
\phi(\vec r, t) = \frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\vec r\,', t_r)}{d}\,\dd V',\qquad \vec A(\vec r, t) = \frac{\mu_0}{4\pi}\int\frac{\vec J(\vec r\,', t_r)}{d}\,\dd V'
$$

with

$$
d = |\vec r - \vec r\,'|,\qquad t_r = t - \frac dc
$$

The **retarded time** $t_r$ is different for each source element, because each lies at its own distance. The formulas give the field produced by these sources alone. Any wave arriving from elsewhere, a solution of the equations without sources, must be added.

## Derivation

Each Cartesian component obeys the same equation, so $\phi$ is enough. Since the equation is linear, divide the source into small elements and find the potential of one of them.

**Step 1: away from the element.** Put the origin at an element of volume $\Delta V$, holding the charge $q(t) = \rho(t)\,\Delta V$. Its potential can depend only on the distance $d$ and on time. (A single element with a varying charge does not conserve charge; only the complete source must. The equation for $\phi$ can be solved piece by piece all the same.) For $d \ne 0$, with the radial form of the Laplacian,

$$
\frac1d\frac{\partial^2(d\,\phi)}{\partial d^2} - \frac{1}{c^2}\frac{\partial^2\phi}{\partial t^2} = 0
$$

Multiply by $d$: the function $d\,\phi$ satisfies the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) in one dimension, whose solutions are $f(t - d/c) + h(t + d/c)$. The second describes waves that converge on the element from far away, before it has done anything. We require that effects follow their cause and set $h = 0$:

$$
\phi = \frac{f(t - d/c)}{d}
$$

**Step 2: close to the element.** The function $f$ is fixed by the source. As $d \to 0$, $\phi$ grows like $1/d$ and its second space derivatives like $1/d^3$, while $\partial^2\phi/\partial t^2$ grows only like $1/d$. So near the element the time term is negligible, and the equation becomes Poisson's equation, whose solution is the [electrostatic one](../boundary-value-problems/greens-functions-in-electrostatics.md):

$$
\phi \to \frac{1}{4\pi\varepsilon_0}\,\frac{\rho(t)\,\Delta V}{d}
$$

Comparison gives $f(t) = \rho(t)\,\Delta V/4\pi\varepsilon_0$, and hence $f(t - d/c)$ at any distance.

**Step 3: add the elements.** The sum over all elements is the integral in the statement. In the language of Green's functions, the factor $1/(4\pi d)$ of electrostatics is replaced by $\delta(t - t' - d/c)/(4\pi d)$, the [retarded Green's function](../../differential-equations/greens-functions/retarded-and-advanced-greens-functions.md).

**Step 4: check the gauge.** The equations are those of the Lorenz gauge, so the solution must satisfy $\nabla\cdot\vec A + \dot\phi/c^2 = 0$. Write $\nabla'$ for derivatives with respect to $\vec r\,'$. In $\vec J(\vec r\,', t_r)/d$ the point $\vec r$ enters only through $d$, and $\nabla d = -\nabla'd$. So $\nabla\cdot(\vec J/d) = -\nabla'\cdot(\vec J/d) + (\nabla'\cdot\vec J)_{t_r}/d$, where the last divergence acts on the explicit position at fixed retarded time. The first term integrates to zero over a volume larger than the source. In the second, conservation of charge gives $(\nabla'\cdot\vec J)_{t_r} = -\dot\rho(\vec r\,', t_r)$, so $\nabla\cdot\vec A = -\frac{\mu_0}{4\pi}\int\frac{\dot\rho}{d}\,\dd V' = -\dot\phi/c^2$, using $\mu_0\varepsilon_0 = 1/c^2$. The condition holds.

## The fields, and why radiation appears

To obtain $\vec B = \nabla\times\vec A$, note that $\vec r$ enters twice, in $1/d$ and in $t_r$. With $\vers d$ the unit vector from the source element to the observer, $\nabla(1/d) = -\vers d/d^2$ and $\nabla t_r = -\vers d/c$. Hence

$$
\vec B(\vec r, t) = \frac{\mu_0}{4\pi}\int\left[\frac{\vec J(\vec r\,', t_r)}{d^2} + \frac{\dot{\vec J}(\vec r\,', t_r)}{c\,d}\right]\times\vers d\,\dd V'
$$

and in the same way, from $\vec E = -\nabla\phi - \partial\vec A/\partial t$,

$$
\vec E(\vec r, t) = \frac{1}{4\pi\varepsilon_0}\int\left[\frac{\rho}{d^2}\,\vers d + \frac{\dot\rho}{c\,d}\,\vers d - \frac{\dot{\vec J}}{c^2d}\right]_{t_r}\dd V'
$$

These are often called **Jefimenko's equations**. The first terms are Coulomb's and Biot-Savart's laws read at the retarded time. The others contain time derivatives and fall only as $1/d$. The energy flux is proportional to $EB$, thus to $1/d^2$, and through a sphere of area $4\pi d^2$ a finite power can pass however large the sphere. That is radiation. In $\vec B$ the second term is $d\,\dot J/(cJ)$ times the first: for a source of angular frequency $\omega$ it takes over beyond $d \approx c/\omega = \lambda/2\pi$.

It is therefore *not* enough to put the retarded time into Coulomb's law and stop there.

## Worked example: a current switched on

A long, straight, neutral wire carries no current until $t = 0$, and a constant current $I$ afterwards, along its whole length at once. (The wire is infinite, but at any finite time only a finite part counts.) The point $P$ is at distance $s$ from it.

$P$ "sees" current in the element at height $z$ only if $t_r > 0$, that is $\sqrt{s^2 + z^2} < ct$. For $t < s/c$ there is none, and $\vec A = 0$. Afterwards the visible part extends to $z = \pm\sqrt{c^2t^2 - s^2}$, and

$$
A = \frac{\mu_0I}{4\pi}\,2\int_0^{\sqrt{c^2t^2-s^2}}\frac{\dd z}{\sqrt{s^2 + z^2}} = \frac{\mu_0I}{2\pi}\ln\frac{ct + \sqrt{c^2t^2 - s^2}}{s}
$$

along the wire. The wire is neutral, so $\phi = 0$. With $X = \sqrt{c^2t^2 - s^2}$, the derivatives are $\partial\ln(ct + X)/\partial t = c/X$ and $\partial\ln(ct + X)/\partial s = -s/[X(ct + X)]$. For $t > s/c$,

$$
E = -\frac{\partial A}{\partial t} = -\frac{\mu_0Ic}{2\pi X},\qquad B = -\frac{\partial A}{\partial s} = \frac{\mu_0I}{2\pi s}\,\frac{ct}{X}
$$

For $B$ the bracket $\frac{s}{X(ct + X)} + \frac1s$ was combined using $s^2 = (ct - X)(ct + X)$.

Take $I = 10\unit{A}$ and $s = 1.0\unit{m}$. Nothing happens at $P$ for $3.3\unit{ns}$. At $t = 5.0\unit{ns}$, $ct = 1.50\unit{m}$ and $X = 1.12\unit{m}$, so $B = 1.34\times2.0\unit{\mu T} = 2.7\unit{\mu T}$ and $E = -540\unit{V/m}$, opposite to the current. At $100\unit{ns}$ $B$ is within $0.06\%$ of the static value $\mu_0I/2\pi s = 2.0\unit{\mu T}$, and $E$ has fallen to $-20\unit{V/m}$.

At the front both fields are infinite. This comes from the sudden jump of the current, and a current that rises in a finite time gives a finite peak.

![Left: a long wire in which a current is switched on everywhere at the same instant, as it appears from the point P when ct is 1.8 times the distance s. Only the thick part, within ct of P, is seen to carry current. Right: magnetic field at P against time, relative to the final static value (dashed). It is zero until the front arrives, jumps, and settles towards the static value from above](../../../figures/electromagnetism/radiation/current-switched-on-in-wire.svg)

## Worked example: when can the delay be ignored?

If the sources vary with period $T$, a delay $d/c$ matters little when $d/c \ll T$, or $d \ll \lambda$.

- Mains frequency, $50\unit{Hz}$: $\lambda = 6000\unit{km}$. In a house the delay is irrelevant.
- A circuit board of $10\unit{cm}$ at $1\unit{GHz}$: the delay in vacuum is $0.33\unit{ns}$, a third of a period, or $120^\circ$ of phase. Ordinary circuit theory fails.

## Checks

- **Static limit.** If $\rho$ and $\vec J$ do not depend on time, $t_r$ disappears and the formulas become Coulomb's integral and that of magnetostatics. The same happens for $c \to \infty$.
- **Wire at late times.** For $ct \gg s$, $X \to ct$: $B \to \mu_0I/2\pi s$ and $E \to 0$.
- **Dimensions.** $\mu_0Ic/X$ has units $\mathrm{(T\,m/A)\,A\,(m/s)/m} = \mathrm{T\,m/s} = \mathrm{V/m}$. In the brackets for $\vec B$, $\dot J/(cd)$ is in $\mathrm{(A/(m^2\,s))/(m^2/s)} = \mathrm{A/m^4}$, like $J/d^2$.

## Common mistakes and limits

- **Using one retarded time for the whole source.** It varies from point to point. For a small, slowly varying source a single value is a good approximation, but it must be justified.
- **Taking $\int\rho(\vec r\,', t_r)\,\dd V'$ for the total charge.** The elements are read at different times, and a moving charge may be counted for longer or shorter than its size suggests. For a moving point charge this gives a factor that does not vanish even as its size goes to zero.
- **Using the formula in another gauge.** In the Coulomb gauge $\phi$ is instantaneous. The fields are the same.
- **Thinking that the equations forbid the advanced solution.** With $t + d/c$ they are satisfied as well. It is discarded because it does not describe sources that act on a field at rest before them.
- **Adding conductors or dielectrics.** Their induced charges and currents are sources too, and must be included in $\rho$ and $\vec J$, or a different Green's function must be used.

## Connections

The page solves the equations of [potentials and gauge choices](../maxwells-equations/potentials-and-gauges.md) with the method of [Green's functions in electrostatics](../boundary-value-problems/greens-functions-in-electrostatics.md), extended to time. For a single moving point charge the integrals can be done exactly and give the *Lienard-Wiechert potentials*. For a small oscillating source, expanding in the size over the wavelength leads to *oscillating dipole radiation*, and the power carried by the $1/d$ fields of an accelerated charge is the *Larmor formula*.
