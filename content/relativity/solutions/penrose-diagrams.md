---
id: relativity/solutions/penrose-diagrams
title: Penrose diagrams
summary: Conformal diagrams that compactify spacetime to display causal structure and horizons.
prerequisites: [relativity/solutions/event-horizons]
tags: [general-relativity, penrose-diagrams, causal-structure, conformal-map, kruskal-coordinates, black-holes]
aliases: [diagrammi di Penrose, diagrammi di Carter-Penrose, diagrammi conformi]
references:
  - title: Penrose diagram
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Penrose_diagram
    license: CC-BY-SA-4.0
    note: Checked the conformal factor, light at 45 degrees, the infinities, the spacelike Schwarzschild singularity, the collapse diagram and the vertical singularity of charged holes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A map of the world on one sheet distorts distances, and we accept it, because we want to see everything at once. A Penrose diagram does the same for spacetime. It brings infinity to a finite distance and gives up lengths and durations, but keeps one thing exact: light always travels at 45 degrees. Whether one event can influence another is then read with a ruler. The definition of an event horizon speaks of light that escapes to infinity, and here infinity is a line on the paper.

## The principle: rescaling keeps light cones

Multiply a metric by a positive function, $\dd\tilde s^2 = \Omega^2\,\dd s^2$, with $\Omega$ a pure number that depends on the point. Such a change is called **conformal**. All intervals change, but not their sign: timelike paths stay timelike, and $\dd s^2 = 0$ if and only if $\dd\tilde s^2 = 0$. The two metrics have the same light cones. We may therefore choose $\Omega$ to go to zero at infinity, fast enough to make the whole spacetime fit in a finite figure.

A two-dimensional drawing can show all this when spacetime is spherically symmetric. We draw time and radius, and every point of the paper stands for a sphere of area $4\pi r^2$. A diagram follows this recipe:

1. find coordinates $u$ and $v$ that are constant along outgoing and ingoing radial light;
2. compress each with a function such as the arctangent, which sends $\pm\infty$ to $\pm\pi/2$;
3. draw $T = U+V$ upwards and $X = V-U$ to the right.

Since $-4\,\dd U\,\dd V = -\dd T^2+\dd X^2$, radial light moves along $\dd T = \pm\dd X$. Paths that turn around the centre are steeper than 45 degrees in the drawing, so nothing physical is ever flatter.

## Flat spacetime

With signature $(-,+,+,+)$, let $u = ct-r$ and $v = ct+r$, both lengths. As $r = (v-u)/2$,

$$
\dd s^2 = -c^2\dd t^2+\dd r^2+r^2\dd\Omega_2^2 = -\dd u\,\dd v+\tfrac14(v-u)^2\,\dd\Omega_2^2,
$$

where $\dd\Omega_2^2 = \dd\theta^2+\sin^2\theta\,\dd\varphi^2$. Choose any length $\ell$ and set $u = \ell\tan U$, $v = \ell\tan V$. Then $\dd u = \ell\,\dd U/\cos^2U$, and

$$
v-u = \ell\,\frac{\sin V\cos U-\sin U\cos V}{\cos U\cos V} = \frac{\ell\sin(V-U)}{\cos U\cos V} .
$$

Inserting,

$$
\dd s^2 = \frac{\ell^2}{4\cos^2U\cos^2V}\left(-\dd T^2+\dd X^2+\sin^2X\,\dd\Omega_2^2\right).
$$

The bracket is a regular metric, and the factor in front becomes infinite only at $U$ or $V = \pm\pi/2$. All of flat spacetime is the triangle $-\pi/2<U\le V<\pi/2$. Its edges have names:

- $r = 0$, the vertical side, is the centre and not a boundary. Light that arrives there continues outwards.
- $\mathcal I^+$, *future null infinity* ($V = \pi/2$), is where outgoing light ends.
- $\mathcal I^-$, *past null infinity* ($U = -\pi/2$), is where ingoing light comes from.
- $i^+$ and $i^-$ are the points where bodies at rest end and begin. $i^0$ is infinite distance at finite time.

## The Schwarzschild black hole

**Coordinates that cover everything.** The page on [event horizons](event-horizons.md) used $v$, constant along ingoing light, and $u$, constant along outgoing light. For $r>r_\text s$

$$
v = ct+r_*,\qquad u = ct-r_*,\qquad r_* = r+r_\text s\ln\left(\frac r{r_\text s}-1\right),
$$

with $r_\text s = 2GM/c^2$. From $\dd r_* = \dd r/(1-r_\text s/r)$, the metric of the $(t,r)$ part is $-(1-r_\text s/r)\,\dd u\,\dd v$. At the horizon $u\to+\infty$, which is why $u$ and $v$ together do not cross it. The cure is to stretch them by exponentials. Define the **Kruskal coordinates**

$$
\tilde U = -e^{-u/2r_\text s},\qquad \tilde V = e^{v/2r_\text s},
$$

pure numbers. Their product depends on $r$ only:

$$
\tilde U\tilde V = -e^{r_*/r_\text s} = \left(1-\frac r{r_\text s}\right)e^{r/r_\text s} .
$$

Differentiating, $\dd\tilde U = -\tilde U\,\dd u/2r_\text s$ and $\dd\tilde V = \tilde V\,\dd v/2r_\text s$, so $\dd u\,\dd v = -4r_\text s^2\,\dd\tilde U\,\dd\tilde V/(\tilde U\tilde V)$. With $1-r_\text s/r = -(r_\text s/r)(1-r/r_\text s)$ the dangerous factor cancels:

$$
\dd s^2 = -\frac{4r_\text s^3}{r}\,e^{-r/r_\text s}\,\dd\tilde U\,\dd\tilde V+r^2\dd\Omega_2^2 .
$$

This is regular for every $r>0$. We started with $\tilde U<0$ and $\tilde V>0$, but nothing happens at $\tilde U = 0$ or $\tilde V = 0$. We may let both take all values with $\tilde U\tilde V<1$, that is $r>0$. This is the largest possible extension of the solution.

**The diagram.** Put $\tilde U = \tan U$ and $\tilde V = \tan V$. The horizon $r = r_\text s$ is $\tilde U\tilde V = 0$: the two lines $U = 0$ and $V = 0$, at 45 degrees. The singularity is $\tan U\tan V = 1$, or $\cos(U+V) = 0$: the straight lines $T = \pm\pi/2$. The figure has four regions.

- **I**, $\tilde U<0<\tilde V$: the outside, where we live.
- **II**, both positive: the black hole. The singularity closes it from above.
- **III**, both negative: the time reverse of II, a **white hole**, which things can leave and not enter.
- **IV**: a second outside, with its own infinity. No signal can pass between I and IV, since the two are nowhere within each other's light cones.

![Upper left: flat spacetime, with lines of constant r (solid) and constant t (dashed blue). Upper right: the extended Schwarzschild solution, with lines of constant r, dashed horizons and jagged singularities; the thick green line is a body released from rest at twice the Schwarzschild radius, the dotted line the last light sent from that radius that reaches it. Below: a collapsing star, whose surface is only sketched; regions III and IV are absent](../../../figures/relativity/solutions/penrose-diagrams-flat-and-schwarzschild.svg)

## Reading a diagram

**The horizon.** From a point in I, a ray at 45 degrees to the right reaches $\mathcal I^+$. From a point in II both rays end on the singularity. The event horizon is the boundary of the set of points from which $\mathcal I^+$ can be reached. This is the definition for any spacetime that is flat far away, and in the drawing it is the line that runs back from $i^+$.

**The singularity is horizontal.** It is not a line in time, like the centre of a star, but an instant of the future. Asking how to avoid it in region II is like asking how to avoid tomorrow.

**Real black holes.** Regions III and IV are solutions of the equations but need not exist. A hole formed by collapse has a star in its past. Outside the star the diagram is Schwarzschild's, inside it is regular, with an ordinary centre $r = 0$. Only parts of I and II remain. In the last panel the horizon begins at the centre of the star *before* the surface has shrunk to $r_\text s$: light sent from the centre after that moment will be too late. The horizon depends on the future, and no local measurement reveals it.

**Charge.** For $r_Q<r_\text s/2$, the metric of the *Reissner-Nordstrom solution* near $r = 0$ has the signs of an ordinary region. Its singularity is drawn vertical, and can be avoided. The full extension repeats without end upwards.

## Worked example: the last call

Two astronauts hover at $r = 2r_\text s$ outside a hole of ten solar masses, $r_\text s = 29.5\unit{km}$. At $t = 0$ one lets go. How long can the other wait before sending a message that still arrives?

*In the diagram.* The fall ends at a point of the singularity. The last useful signal is the 45 degree line that ends at the same point. All we need is the $v$ of that point.

*Computation.* Divide the metric in the coordinates $(v,r)$ by $\dd\tau^2$ and use the conserved energy of a body at rest at $2r_\text s$, $\mathcal E^2/c^4 = 1-\frac12 = \frac12$. With $\rho = r/r_\text s$ and $s = \sqrt{\frac1\rho-\frac12}$, the fall has $\dd r/\dd\tau = -cs$ and $\dd v/\dd\tau = c/(\sqrt{1/2}+s)$. Put $\rho = 2\sin^2x$, so that $s = \sqrt{1/2}\,\cot x$. Then

$$
\Delta v = r_\text s\int_0^2\frac{\dd\rho}{s\left(\sqrt{1/2}+s\right)} = 8r_\text s\int_0^{\pi/2}\frac{\sin^3x}{\sin x+\cos x}\,\dd x = 2(\pi-1)\,r_\text s .
$$

(By the symmetry $x\to\pi/2-x$ the last integral is half that of $(\sin^3x+\cos^3x)/(\sin x+\cos x) = 1-\sin x\cos x$, that is $(\pi-1)/4$.) At $r = 2r_\text s$, $v = ct+r_*$ with $r_*$ fixed. So the message must leave before

$$
t = \frac{2(\pi-1)\,r_\text s}{c} = 4.28\,\frac{r_\text s}{c} = 422\unit{\mu s},
$$

or $\sqrt{1/2}\times422 = 298\unit{\mu s}$ on the sender's own clock. To arrive before the horizon is crossed it must leave by $t = 378\unit{\mu s}$. No reply sent from inside comes back, yet the sender sees the fall slow down for ever and never sees the crossing.

## Checks

- **Dimensions.** $\tilde U$, $\tilde V$, $U$, $V$ are pure numbers, and $r_\text s^3/r$ is an area, as $\dd s^2$ requires.
- **Far away.** For $r\gg r_\text s$ region I has the same edges near $i^0$ as flat spacetime.
- **A point.** At $r = 2r_\text s$, $t = 0$, $\tilde V = -\tilde U = e = 2.718$. The product is $-e^2$, equal to $(1-2)e^2$. The point is at $T = 0$, $X = 2\arctan e = 2.44$.

## Common mistakes

- **Reading lengths or times off the paper.** Equal lengths on the drawing are not equal intervals. Only light cones are faithful.
- **Taking $i^0$, $i^\pm$ or $\mathcal I^\pm$ for places.** They are limits, not points of spacetime.
- **Expecting to travel to region IV.** It would need a path flatter than 45 degrees.
- **Drawing a rotating hole as if it were spherical.** The Kerr metric depends on $\theta$. The usual diagram shows only the axis.
- **Forgetting that angles are hidden.** Each point is a sphere, except on the line $r = 0$ of regular regions.

## Connections

The page completes the account of [event horizons](event-horizons.md) and the [Schwarzschild solution](schwarzschild-solution.md). The diagram of collapse is the setting of *Hawking radiation*, which compares fields on $\mathcal I^-$ and on $\mathcal I^+$. *Singularity theorems* use the same causal language without any symmetry. The *Reissner-Nordstrom* and *Kerr* solutions have richer diagrams.
