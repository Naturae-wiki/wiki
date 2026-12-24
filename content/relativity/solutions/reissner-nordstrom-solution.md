---
id: relativity/solutions/reissner-nordstrom-solution
title: Reissner-Nordstrom solution
summary: The spacetime of a charged, non-rotating black hole, with inner and outer horizons.
prerequisites: [relativity/solutions/event-horizons]
tags: [general-relativity, black-holes, exact-solutions, electric-charge, cauchy-horizon]
aliases: [soluzione di Reissner-Nordström, metrica di Reissner-Nordström, buco nero carico]
references:
  - title: Reissner–Nordström metric
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Reissner%E2%80%93Nordstr%C3%B6m_metric
    license: CC-BY-SA-4.0
    note: Checked the discoverers and the years 1916 to 1921, the event and Cauchy horizons, the extremal case and the naked singularity.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A charged ball is surrounded by an electric field, and the field holds energy. In general relativity energy gravitates, so the space outside a charged ball is not empty: it is filled with a thin source that extends to infinity. What metric belongs to it? The answer, found independently between 1916 and 1921 by Hans Reissner, Hermann Weyl, Gunnar Nordström and George Barker Jeffery, differs from Schwarzschild's by a single term. That term matters little far away and changes everything deep inside. A charged black hole has two horizons instead of one, and in the exact solution the centre is no longer a fate that nobody can avoid.

## The metric

Take a mass $M$ with electric charge $Q$, in coulombs, at rest and not rotating, with no other matter around and no cosmological constant. With signature $(-,+,+,+)$ and $\dd\Omega^2 = \dd\theta^2+\sin^2\theta\,\dd\varphi^2$,

$$
\dd s^2 = -A\,c^2\dd t^2+\frac{\dd r^2}{A}+r^2\dd\Omega^2,\qquad
A(r) = 1-\frac{r_\text s}{r}+\frac{r_Q^2}{r^2} .
$$

Two lengths appear, both in metres:

$$
r_\text s = \frac{2GM}{c^2},\qquad r_Q = \sqrt{\frac{GQ^2}{4\pi\varepsilon_0c^4}} .
$$

$G$ is the gravitational constant, $c$ the speed of light and $\varepsilon_0$ the vacuum permittivity. As on the [Schwarzschild page](schwarzschild-solution.md), $4\pi r^2$ is the area of the sphere labelled $r$, and $t$ is the time of clocks at rest far away.

## Derivation

**The source.** Start from the static, spherical form $\dd s^2 = -A\,c^2\dd t^2+B\,\dd r^2+r^2\dd\Omega^2$. By symmetry the electric field measured by an observer at rest is radial. Gauss's law still holds, because it counts flux through a sphere and the area of the sphere is $4\pi r^2$ by definition of $r$:

$$
E = \frac{Q}{4\pi\varepsilon_0r^2} .
$$

The energy density is $u = \frac12\varepsilon_0E^2 = Q^2/(32\pi^2\varepsilon_0r^4)$. An electric field pulls along its lines with tension $u$ and pushes across them with pressure $u$. So in the frame of the observer at rest $T_{\mu\nu}$ is diagonal, with entries $(u,-u,u,u)$ along $(t,r,\theta,\varphi)$. Converted to the coordinates,

$$
T_{00} = A\,u,\qquad T_{rr} = -B\,u,\qquad T_{\theta\theta} = r^2u .
$$

Its trace is $-u-u+u+u = 0$. The [field equations](../foundations-of-general-relativity/einstein-field-equations.md) then simplify to $R_{\mu\nu} = (8\pi G/c^4)\,T_{\mu\nu}$.

**First equation.** The Schwarzschild page computed the [Ricci tensor](../foundations-of-general-relativity/ricci-tensor.md) for this form of the metric, and found

$$
\frac{R_{00}}{A}+\frac{R_{rr}}{B} = \frac1{rB}\left(\frac{A'}{A}+\frac{B'}{B}\right) .
$$

The source contributes $u-u = 0$ to the same combination. Hence $AB$ is constant, as in vacuum, and flatness at infinity makes it $1$.

**Second equation.** With $B = 1/A$ the angular component is $R_{\theta\theta} = 1-A-rA' = 1-(rA)'$. Its source is

$$
\frac{8\pi G}{c^4}\,r^2u = \frac{8\pi G}{c^4}\,\frac{Q^2}{32\pi^2\varepsilon_0r^2} = \frac{GQ^2}{4\pi\varepsilon_0c^4}\,\frac1{r^2} = \frac{r_Q^2}{r^2} .
$$

So $(rA)' = 1-r_Q^2/r^2$. Integrating, $rA = r+r_Q^2/r+C$. Far away the charge term is negligible and the Newtonian limit gives $C = -r_\text s$, which is the result.

**Remaining equation.** With $B = 1/A$, $R_{00} = \frac{A}{2r}(rA)''$. Here $(rA)'' = 2r_Q^2/r^3$, so $R_{00} = A\,r_Q^2/r^4$. This equals $(8\pi G/c^4)\,A\,u$, as required.

**What the new term means.** Write $A = 1-2Gm(r)/(c^2r)$ with

$$
m(r) = M-\frac{Q^2}{8\pi\varepsilon_0c^2\,r} .
$$

The quantity subtracted is $\int_r^\infty4\pi r'^2u\,\dd r'$ divided by $c^2$, the mass of the field outside $r$. $M$ is the total mass seen from infinity, field included. A body at $r$ does not feel the part outside it. Close to the centre gravity repels: $A$ grows inwards for $r<2r_Q^2/r_\text s$, and $m(r)$ is negative below half that radius.

## Two horizons, one or none

Horizons are where $A = 0$, that is $r^2-r_\text sr+r_Q^2 = 0$:

$$
r_\pm = \frac{r_\text s\pm\sqrt{r_\text s^2-4r_Q^2}}{2} .
$$

- **$r_Q<r_\text s/2$: a black hole with two horizons.** Outside $r_+$, $A>0$. Between $r_-$ and $r_+$, $A<0$. Inside $r_-$, $A>0$ again.
- **$r_Q = r_\text s/2$: extremal.** The two merge at $r = r_\text s/2$. The charge is $Q_\text{ext} = \sqrt{4\pi\varepsilon_0G}\,M$.
- **$r_Q>r_\text s/2$: no horizon.** The singularity at $r = 0$ would be visible from afar, a *naked singularity*. The cosmic censorship conjecture, not proved, says that collapse does not produce one.

As with $r_\text s$ in Schwarzschild, $r_\pm$ are failures of the coordinates only. The change $\dd v = c\,\dd t+\dd r/A$, used on the page about [event horizons](event-horizons.md), gives

$$
\dd s^2 = -A\,\dd v^2+2\,\dd v\,\dd r+r^2\dd\Omega^2,
$$

regular at both. The scalar $R_{\alpha\beta\gamma\delta}R^{\alpha\beta\gamma\delta} = 12r_\text s^2/r^6-48r_\text sr_Q^2/r^7+56r_Q^4/r^8$ is finite there and diverges only at $r = 0$.

For motion towards the future, solve for $2\,\dd v\,\dd r = \dd s^2+A\,\dd v^2-r^2\dd\Omega^2$. Between the horizons $A<0$, no term is positive, and $r$ must decrease: $r_+$ is the event horizon. Inside $r_-$ the term $A\,\dd v^2$ is positive again, and moving outwards is allowed. The singularity is there a place, which one can steer away from, and not a moment to come.

![Left: the coefficient A(r) for four charges. Without charge (dotted) it has one zero; with r_Q = 0.4 (solid) two, marked r₊ and r₋; at 0.5 (long dashes) it just touches zero; at 0.6 (dash-dot) it never vanishes, and there is no horizon. Right: a neutral body falling from rest at great distance. Without charge (dotted) it reaches the centre. With r_Q = 0.4 (solid) it crosses both horizons and turns back; the dashed branch is the continuation in the ideal solution, not a prediction for real black holes](../../../figures/relativity/solutions/charged-black-hole-horizons-and-bounce.svg)

## The fall that does not reach the centre

Let a neutral body fall radially from rest at infinity. The energy per unit mass $\mathcal E = c^2A\,\dd t/\dd\tau$ is conserved and equals $c^2$. Dividing the metric by $\dd\tau^2$,

$$
\left(\frac{\dd r}{\dd\tau}\right)^2 = \frac{\mathcal E^2}{c^2}-c^2A = c^2\left(\frac{r_\text s}{r}-\frac{r_Q^2}{r^2}\right) .
$$

The right side vanishes at $r_\text t = r_Q^2/r_\text s$. Since $r_+r_- = r_Q^2$ and $r_++r_- = r_\text s$, this is $r_+r_-/(r_++r_-)$, always less than $r_-$. The body crosses both horizons, stops and is pushed back.

It cannot return through the $r_+$ by which it came in, as we have just shown. In the exact solution, extended as far as possible, it emerges in another region outside another horizon. *Penrose diagrams* make such statements precise.

**Why this should not be believed.** The surface $r_-$ is also a **Cauchy horizon**: beyond it, what happens is no longer fixed by the data given outside. Moreover, light that falls in at ever later times $t$ reaches an observer who approaches one branch of $r_-$ within a finite proper time, and its frequency grows without limit. Even a small perturbation becomes large there. The interior near $r_-$ is unstable, and the solution is trusted only outside it.

## Worked example

**A strongly charged hole.** Let $M = 10\,M_\odot$ and $Q = 0.8\,Q_\text{ext}$. Then $r_\text s = 29.5\unit{km}$ and $r_Q = 0.4\,r_\text s = 11.8\unit{km}$. The square root is $\sqrt{1-0.64} = 0.6$, so $r_+ = 0.8\,r_\text s = 23.6\unit{km}$, $r_- = 0.2\,r_\text s = 5.9\unit{km}$ and $r_\text t = 0.16\,r_\text s = 4.7\unit{km}$. Integrating the equation of the fall, the body goes from $r_+$ to $r_-$ in $52\unit{\mu s}$.

The charge needed is $Q = 0.8\times8.62\times10^{-11}\unit{C/kg}\times1.99\times10^{31}\unit{kg} = 1.4\times10^{21}\unit C$, and the field at $r_+$ is $2.2\times10^{22}\unit{V/m}$. In quantum electrodynamics fields above about $10^{18}\unit{V/m}$ create electron-positron pairs in abundance, and these would discharge such a hole.

**A realistic charge.** A positive hole repels protons. With Newtonian forces, a distant proton of mass $m_\text p$ is no longer attracted once $Qe/(4\pi\varepsilon_0) = GMm_\text p$, or

$$
\frac{Q}{Q_\text{ext}} = \sqrt{4\pi\varepsilon_0G}\;\frac{m_\text p}{e} = 9.0\times10^{-19} .
$$

For ten solar masses that is only $1.5\times10^3\unit C$. For negative charge and electrons the limit is about $1800$ times smaller. A hole in ordinary plasma therefore stays neutral for all gravitational purposes. The rotation of the *Kerr solution*, instead, is large in nature.

## Checks

- **Dimensions.** $Q^2/(4\pi\varepsilon_0)$ is in $\mathrm{J\,m}$, and $G/c^4$ in $\mathrm{m/J}$. The product is $\mathrm{m^2}$, so $r_Q$ is a length.
- **No charge.** For $Q\to0$, $r_+\to r_\text s$ and $r_-\to0$: Schwarzschild.
- **No gravity.** For $G\to0$ both lengths vanish. A charge in flat spacetime remains.
- **Surface gravity.** With $\kappa = \frac12c^2A'(r_+) = c^2(r_+-r_-)/(2r_+^2)$, zero charge gives $c^2/(2r_\text s) = c^4/(4GM)$, as it should. In the extremal case $\kappa = 0$.

## Common mistakes

- **"Charge makes gravity stronger, since the field has energy."** At fixed $M$ the field's energy is already counted in $M$, and the effect at finite $r$ is a weaker pull.
- **"The sign of $Q$ matters."** The metric contains $Q^2$. The sign matters only for the forces on charged bodies, which do not follow geodesics.
- **Calling $r_-$ a second event horizon.** Nothing inside $r_+$ can reach infinity. $r_-$ is an inner boundary of another kind.
- **Using the metric inside a charged star.** It holds outside the matter.
- **Taking the bounce as a way of travel.** It belongs to an exactly symmetric and empty solution, and disappears with the instability.

## Connections

The derivation repeats that of the [Schwarzschild solution](schwarzschild-solution.md) with a source, the *electromagnetic stress-energy tensor*. The horizons are read with the tools of the page on [event horizons](event-horizons.md). The *Kerr solution* also has two horizons, for a different reason. *Black hole thermodynamics* links $\kappa = 0$ of the extremal case to zero temperature.
