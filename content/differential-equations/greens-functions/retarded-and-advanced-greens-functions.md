---
id: differential-equations/greens-functions/retarded-and-advanced-greens-functions
title: "Retarded and advanced Green's functions"
summary: "The causal and anticausal solutions to the wave equation with a point source."
prerequisites: [differential-equations/greens-functions/propagators, differential-equations/partial-differential-equations/wave-equation]
tags: [green-functions, wave-equation, causality, electrodynamics]
aliases: [funzioni di Green ritardate e avanzate]
references:
  - title: "Propagator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Propagator"
    license: "CC-BY-SA-4.0"
    note: "Relativistic propagators: choice of contour around the two poles, and the vanishing of the retarded and advanced functions before and after the source."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

See the lightning, count the seconds, hear the thunder. The delay tells you that what you hear now left the storm earlier: a wave brings news of its source as it *was*, not as it is. The **retarded Green's function** turns this into a formula. It is the wave produced by a single flash at one point and one instant, spreading outward at speed $c$ and zero before the flash. The wave equation has another solution, the **advanced** one, in which a wave converges on the point and vanishes at the instant of the flash. The equation allows both. Causality, not the equation, makes us choose the first. This page derives both functions, uses the retarded one to solve for any source, and shows why three-dimensional space gives clean echoes.

## Definition

Let $c$ be the wave speed, in $\mathrm{m/s}$. The field $\phi$ of a source $s(\vec r,t)$ obeys the [wave equation](../partial-differential-equations/wave-equation.md) with a source term, and the Green's function is the response to a flash at the origin at $t=0$:

$$
\left(\frac1{c^2}\frac{\partial^2}{\partial t^2}-\nabla^2\right)G(\vec r,t)=\delta^3(\vec r)\,\delta(t).
$$

- $G_\text{ret}$ is the solution that vanishes for $t<0$.
- $G_\text{adv}$ is the solution that vanishes for $t>0$.

A flash at $\vec r'$ and $t'$ gives $G(\vec r-\vec r',t-t')$. The equation does not fix $G$ by itself, because any source-free wave can be added. The condition in time removes this freedom.

## Derivation in three dimensions

**Step 1: one frequency at a time.** Write $G=\int\frac{\dd\omega}{2\pi}\,e^{-\mathrm i\omega t}\,g_\omega(\vec r)$ and use $\delta(t)=\int\frac{\dd\omega}{2\pi}\,e^{-\mathrm i\omega t}$. Two time derivatives give $-\omega^2$, so with $k=\omega/c$

$$
-\nabla^2g_\omega-k^2g_\omega=\delta^3(\vec r).
$$

**Step 2: the spatial problem.** This is the [Helmholtz equation](../partial-differential-equations/helmholtz-equation.md) with a point source. For $r>0$ a spherically symmetric $g$ satisfies $(rg)''+k^2(rg)=0$, so $rg$ is a combination of $e^{\mathrm ikr}$ and $e^{-\mathrm ikr}$. Near the origin $g$ must behave as $1/(4\pi r)$ to produce the delta. The two basic choices are

$$
g_\omega=\frac{e^{\pm\mathrm ikr}}{4\pi r}.
$$

**Step 3: back to time.** With $k=\omega/c$,

$$
\int\frac{\dd\omega}{2\pi}\,\frac{e^{-\mathrm i\omega(t\mp r/c)}}{4\pi r}=\frac{\delta(t\mp r/c)}{4\pi r}.
$$

The upper sign is zero for $t<0$ and the lower one for $t>0$, so

$$
G_\text{ret}=\frac{\delta(t-r/c)}{4\pi r},\qquad G_\text{adv}=\frac{\delta(t+r/c)}{4\pi r}.
$$

The retarded wave is a thin shell of radius $r=ct$ whose strength falls as $1/r$. The advanced one is the same film run backwards.

**Units.** $\delta(t)$ is in $\mathrm{s^{-1}}$, so $G$ is in $\mathrm{m^{-1}\,s^{-1}}$. The operator multiplies by $\mathrm{m^{-2}}$ and gives $\mathrm{m^{-3}\,s^{-1}}$, the units of $\delta^3(\vec r)\,\delta(t)$.

## Any source: the retarded time

Superposing flashes, $\phi=\int\!\!\int G_\text{ret}(\vec r-\vec r',t-t')\,s(\vec r',t')\,\dd^3r'\,\dd t'$. The delta does the time integral:

$$
\phi(\vec r,t)=\int\frac{s(\vec r',t_\text{r})}{4\pi\,|\vec r-\vec r'|}\,\dd^3r',\qquad t_\text{r}=t-\frac{|\vec r-\vec r'|}{c}.
$$

Each part of the source counts with the value it had at its own **retarded time** $t_\text{r}$, when a signal had to leave in order to arrive now. In space-time these events form the *past light cone* of the observer, shown in the left panel of the figure. In electrodynamics, with $s=\rho/\varepsilon_0$ this is the scalar potential in the Lorenz gauge, and each component of the vector potential has the same form with $s=\mu_0J_i$.

If a wave $\phi_\text{in}$ was already present before the source acted, it is added to this integral.

![Left: an observer at the event P receives signals from the past light cone (shaded edge). A source moving slower than the waves crosses that cone once, at the retarded event (filled dot); the advanced solution would use the crossing with the future cone (open dot). Right: the signal at distance r from a flash. In three dimensions it is a single pulse, in two dimensions a pulse followed by a long tail, in one dimension a step that never goes away.](../../../figures/differential-equations/greens-functions/light-cone-and-wave-tails.svg)

## Worked example: a small loudspeaker

A closed-box loudspeaker, small compared with the wavelength, pushes air in and out with volume flow $Q(t)=Q_0\sin\omega t$, in $\mathrm{m^3/s}$. For the sound pressure $p$ the source term is $\rho_0\,\dot Q(t)\,\delta^3(\vec r)$, with $\rho_0$ the density of air, so

$$
p(r,t)=\frac{\rho_0\,\dot Q(t-r/c)}{4\pi r}=\frac{\rho_0\,\omega\,Q_0}{4\pi r}\cos\omega\!\left(t-\frac rc\right).
$$

Take $Q_0=1.0\times10^{-3}\unit{m^3/s}$, a frequency of $500\unit{Hz}$, $\rho_0=1.2\unit{kg/m^3}$, $c=343\unit{m/s}$ and a listener at $r=5\unit{m}$.

- **Delay:** $r/c=14.6\unit{ms}$. During this time the speaker goes through $500\times0.0146=7.3$ cycles, so its present phase is not the one being heard.
- **Amplitude:** $\omega Q_0=3.14\unit{m^3/s^2}$, so $p_0=1.2\times3.14/(4\pi\times5)\unit{Pa}=0.060\unit{Pa}$. This is a sound level of about $67\unit{dB}$, a loud conversation.
- **Units:** $\mathrm{(kg/m^3)(m^3/s^2)/m=kg/(m\,s^2)=Pa}$.

**Limit $c\to\infty$.** The delay disappears and $p\to\rho_0\dot Q(t)/(4\pi r)$, the solution of a Poisson equation at each instant. The static formula is good when the source changes little during $r/c$.

## One and two dimensions: waves with tails

A flash along an infinite straight line is a two-dimensional point source. Its field is the sum of three-dimensional flashes at all positions $z$ on the line, whose distance is $R=\sqrt{r^2+z^2}$. The shell condition $R=ct$ picks out $z=\pm\sqrt{c^2t^2-r^2}$. Since $\dd z=(R/z)\,\dd R$,

$$
G_\text{ret}^{(2)}=2\int_0^\infty\frac{\delta(t-R/c)}{4\pi R}\,\dd z=\frac{c}{2\pi\sqrt{c^2t^2-r^2}},\qquad ct>r .
$$

First arrives the nearest point of the line, then ever more distant ones: hence a tail that fades only as $1/t$. Summing again over a plane of flashes gives the one-dimensional case,

$$
G_\text{ret}^{(1)}=\int_{-\sqrt{c^2t^2-x^2}}^{\sqrt{c^2t^2-x^2}}\frac{c\,\dd y}{2\pi\sqrt{c^2t^2-x^2-y^2}}=\frac c2,\qquad ct>|x| ,
$$

a constant that never fades. All three functions vanish for $r>ct$: nothing outruns $c$. But of the three cases, only in three dimensions is the signal also gone once it has passed. That is why a clap in the open is heard as a clap.

## Choosing the contour

In Fourier space the operator becomes multiplication by $|\vec k|^2-\omega^2/c^2$, which vanishes at $\omega=\pm c|\vec k|$. These poles sit on the path of the $\omega$ integral, so the inverse is ambiguous, and a rule for avoiding them is a choice of Green's function.

Replace $\omega$ by $\omega+\mathrm i\epsilon$ with $\epsilon\to0^+$. Both poles move just below the real axis. For $t<0$ the factor $e^{-\mathrm i\omega t}$ decays in the upper half-plane, so the contour can be closed there. It encloses no pole, and the [residue theorem](../../analysis/complex-analysis/residue-theorem.md) gives zero: this is $G_\text{ret}$. With $\omega-\mathrm i\epsilon$ the poles move above the axis and the result is $G_\text{adv}$. The link between causality and the absence of poles in the upper half-plane is also the basis of the [Kramers–Kronig relations](../../analysis/complex-analysis/kramers-kronig-relations.md).

## Common mistakes

- **"The advanced solution is mathematically wrong."** It satisfies the same equation. It is useful for a problem with known *final* data, and in time-symmetric formulations such as that of Wheeler and Feynman. It is discarded because sources do not usually act on waves arranged in advance.
- **Using one retarded time for the whole source.** Each point has its own distance and its own $t_\text{r}$. Replacing them all by one value is an approximation for small, slowly varying sources.
- **Inserting $t_\text{r}$ in a static field.** Coulomb's *field* evaluated at the retarded time is not the field of a changing charge distribution. The retarded integral is for the potentials; differentiating them gives extra terms, among them the radiation.
- **Losing the sign convention.** With $e^{+\mathrm i\omega t}$ the outgoing wave is $e^{-\mathrm ikr}/(4\pi r)$.
- **Forgetting that $G_\text{ret}-G_\text{adv}$ is not a Green's function.** The deltas cancel, so it is a source-free wave.

## Connections

The page extends the [propagators](propagators.md) of first-order evolution to the [wave equation](../partial-differential-equations/wave-equation.md). In sound, the source term used in the example is added to the [acoustic wave equation](../../acoustics/acoustics/acoustic-wave-equation.md). In optics, the outgoing wave $e^{\mathrm ikr}/r$ is the elementary wavelet of the [Huygens–Fresnel principle](../../optics/wave-optics/huygens-fresnel-principle.md). The quantum version of "zero outside the light cone" is treated in [causality and microcausality](../../quantum-field-theory/canonical-quantization/causality-and-microcausality.md).
