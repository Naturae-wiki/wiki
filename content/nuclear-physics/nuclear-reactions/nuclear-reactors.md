---
id: nuclear-physics/nuclear-reactions/nuclear-reactors
title: Nuclear reactors
summary: Devices sustaining a controlled fission chain reaction, with moderators, criticality and control.
prerequisites:
  - nuclear-physics/nuclear-reactions/nuclear-fission
tags: [nuclear-physics, reactor, chain-reaction, moderator, delayed-neutrons]
aliases: [reattore nucleare, reattori nucleari a fissione]
references:
  - title: Nuclear reactor physics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_reactor_physics
    license: CC-BY-SA-4.0
    note: "Checked the definition of k, the delayed fraction 0.65%, the list of moderators, the sign of the temperature effect and the xenon transient 6 to 8 hours after shutdown."
  - title: "Physics, section 22.4: Nuclear Fission and Fusion"
    author: Paul Peter Urone, Roger Hinrichs (OpenStax)
    url: https://openstax.org/books/physics/pages/22-4-nuclear-fission-and-fusion
    license: CC-BY-4.0
    note: Checked the role of water as moderator, the control rods, the effect of losing the water and the need to cool the fuel after shutdown.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A nuclear reactor is a machine in which fission proceeds at a constant, chosen rate. Each fission of uranium-235 releases about $200\unit{MeV}$ and usually two or three neutrons. If on average exactly one of those neutrons causes another fission, the process sustains itself without growing or dying out. In a power station the heat makes steam and the steam drives a turbine. This page explains the physics of that balance: how neutrons are slowed down, how they are counted, why the balance can be controlled at human speed, and why a reactor still needs cooling after it has been switched off.

## The idea in words

Think of the neutrons as a population. Each generation is born in fission, travels through the core, and ends by causing a fission, by being absorbed without fission, or by escaping. The ratio of the size of one generation to the size of the one before decides everything. Above one the population grows, below one it dies away.

Three ideas make a reactor work. The first is **moderation**. Slow neutrons are hundreds of times more likely to split uranium-235 than fast ones, so most reactors contain a material made of light nuclei that slows them down. The second is **delay**. A small fraction of the neutrons appears seconds after the fission, and this slows the response of the whole system. The third is **feedback**. In a well-designed reactor a rise in temperature reduces the ratio, so the power limits itself.

## Precise statement

The **multiplication factor** $k$ is the number of neutrons in one generation divided by the number in the previous generation. The reactor is *critical* if $k=1$, *supercritical* if $k>1$ and *subcritical* if $k<1$. Critical is the normal state of steady operation, not a dangerous one. The distance from it is measured by the **reactivity**

$$
\rho=\frac{k-1}{k},
$$

a pure number, zero in the steady state.

For a reactor with slow neutrons $k$ is often written as a product that follows the life of a generation:

$$
k=\eta\,\varepsilon\,p\,f\,P .
$$

- $\eta$ is the mean number of fission neutrons emitted per slow neutron absorbed in the fuel. It is smaller than the $2.4$ neutrons per fission, because some absorptions do not lead to fission.
- $\varepsilon$, slightly above one, adds the fissions caused by neutrons that are still fast.
- $p$ is the probability of slowing down without being captured in the strong absorption resonances of uranium-238.
- $f$ is the fraction of slow neutrons absorbed in the fuel rather than in water, structure or control rods.
- $P$ is the probability of not leaking out of the core.

For example, $\eta=1.84$, $\varepsilon=1.03$, $p=0.75$, $f=0.80$ and $P=0.96$ give $k=1.09$. These are illustrative values for a water-cooled core. The excess over one is deliberate, since fuel is consumed over months. It is cancelled by absorbers, such as control rods containing boron or cadmium, which lower $f$. Leakage falls as the core gets larger, because volume grows faster than surface.

## Slowing neutrons down

Fission neutrons are born with about $2\unit{MeV}$. In thermal equilibrium with matter at room temperature they would have about $0.025\unit{eV}$. They lose the difference mainly in elastic collisions.

Let a neutron of energy $E$ hit a nucleus at rest whose mass is $A$ neutron masses. In the centre-of-mass frame the collision only turns the velocities, by an angle $\theta$. Transforming back to the laboratory, the energy after the collision is

$$
E'=E\,\frac{A^2+1+2A\cos\theta}{(A+1)^2}.
$$

It ranges from $E$, for $\theta=0$, down to $\alpha E$ for a head-on collision, with

$$
\alpha=\left(\frac{A-1}{A+1}\right)^2 .
$$

If the scattering is isotropic in the centre-of-mass frame, a good approximation at these energies for light nuclei, $\cos\theta$ is uniformly distributed. $E'$ depends linearly on $\cos\theta$, so $x=E'/E$ is uniform between $\alpha$ and $1$. The mean logarithmic loss per collision is therefore

$$
\xi=\left\langle\ln\frac{E}{E'}\right\rangle=\frac1{1-\alpha}\int_\alpha^1(-\ln x)\,\dd x=1+\frac{\alpha\ln\alpha}{1-\alpha}.
$$

It does not depend on $E$. On average, $n=\ln(E_0/E_1)/\xi$ collisions take the energy from $E_0$ to $E_1$. Here $\ln(2\times10^6/0.0253)=18.2$.

| Nucleus | $\xi$ | Collisions, $2\unit{MeV}$ to thermal |
|---|---|---|
| $^1\mathrm H$ | $1$ | $18$ |
| $^2\mathrm H$ | $0.725$ | $25$ |
| $^{12}\mathrm C$ | $0.158$ | $115$ |
| $^{238}\mathrm U$ | $0.0084$ | $2170$ |

A good moderator must also absorb little. Ordinary water slows neutrons best, but its hydrogen captures some of them. For the pure materials, the ratio of $\xi$ times the scattering cross section to the absorption cross section is about $60$ for water, $200$ for graphite and over $4000$ for heavy water. This is why reactors with heavy water or graphite can run on natural uranium, which contains $0.7\%$ of uranium-235, while ordinary water requires a few per cent.

![Left: energy of a 2 MeV neutron against number of collisions; it reaches 0.025 eV after about 18 collisions with hydrogen, 25 with deuterium and 115 with carbon-12. Right: after a reactivity step of +0.001 the power jumps slightly and then grows slowly, whereas with prompt neutrons only it would rise tenfold in 0.23 s; after a step of −0.05 it falls at once to about a tenth, then slowly](../../../figures/nuclear-physics/nuclear-reactions/moderation-and-delayed-neutrons.svg)

## Why control is possible

Let $\Lambda$ be the **generation time**, the mean time between the birth of a neutron and the birth of its successors. In water-moderated reactors it is roughly $10^{-4}\unit{s}$ or less. If all neutrons were prompt, their number $n$ would obey

$$
\frac{\dd n}{\dd t}=\frac{\rho}{\Lambda}\,n .
$$

With $\rho=0.001$ and $\Lambda=10^{-4}\unit{s}$ the growth time is $\Lambda/\rho=0.1\unit{s}$. The power would be multiplied by $e^{10}\approx22000$ in one second. No mechanical system could follow it.

In fact a fraction $\beta\approx0.0065$ of the neutrons from uranium-235 is **delayed**: it is emitted after the beta decay of certain fragments, the *precursors*. Group them all together, with number $C$ and a mean decay constant $\lambda$. Then

$$
\frac{\dd n}{\dd t}=\frac{\rho-\beta}{\Lambda}\,n+\lambda C,\qquad
\frac{\dd C}{\dd t}=\frac{\beta}{\Lambda}\,n-\lambda C .
$$

Look for a solution in which both grow as $e^{t/\tau}$, where $\tau$ is the **reactor period**. The second equation gives $C=\beta n/[\Lambda(\lambda+1/\tau)]$. Inserting it in the first and multiplying by $\Lambda$,

$$
\rho=\frac{\Lambda}{\tau}+\frac{\beta}{1+\lambda\tau}.
$$

For $0<\rho<\beta$ and small $\Lambda$ the first term is negligible, and

$$
\tau\approx\frac{\beta-\rho}{\lambda\rho}.
$$

With a mean precursor life $1/\lambda=13\unit{s}$ and $\rho=0.001$ this is $72\unit{s}$, some seven hundred times longer than $0.1\unit{s}$. The real precursors form about six groups with half-lives from $0.2$ to $56\unit{s}$; solving the equations with all six gives $55\unit{s}$. The figure shows this solution. There is a small quick jump, by a factor of about $\beta/(\beta-\rho)=1.18$, and then a slow rise.

The formula also shows the limit. When $\rho$ approaches $\beta$, the period collapses. For $\rho>\beta$ the reactor is **prompt critical**: the prompt neutrons alone sustain the growth. Reactors are designed and operated so as to stay well below this condition.

## Feedback and safety

**Temperature.** Two effects dominate in water reactors. Hotter fuel nuclei move faster, which broadens the absorption resonances of uranium-238 as the neutrons see them; more neutrons are captured and $p$ falls. This *Doppler effect* acts immediately, because the heat is produced in the fuel. Hotter water is less dense and moderates less, so in a core with less moderator than the optimum $k$ falls again. Write the total effect as $\rho=\rho_0-a\,\Delta T$ with $a>0$. After a step $\rho_0$ the power rises until $\rho=0$, that is until

$$
\Delta T=\frac{\rho_0}{a}.
$$

For $\rho_0=0.001$ and $a=4\times10^{-5}\unit{K^{-1}}$, a typical size, the temperature settles $25\unit{K}$ higher without any intervention. If $a$ were negative, the same step would grow. The graphite-moderated reactors of the Chernobyl type could be in this situation: water there acted mainly as an absorber, and its boiling raised the reactivity. This was one of the causes of the accident of 1986.

**Xenon.** The fission product iodine-135 decays, with a half-life of $6.6\unit{h}$, into xenon-135, an extremely strong absorber with a half-life of $9.1\unit{h}$. In operation neutrons destroy xenon as it forms. After a shutdown it accumulates for several hours and can prevent an early restart.

**Decay heat.** Inserting the control rods stops the chain reaction, but not the beta and gamma decays of the fragments. An old empirical fit, due to Way and Wigner, gives the ratio of this heat to the earlier power $P_0$, for times in seconds:

$$
\frac{P}{P_0}\approx0.062\left[t^{-0.2}-(t+t_0)^{-0.2}\right],
$$

where $t_0$ is the time of operation and $t$ the time since shutdown. After a year at $3000\unit{MW}$ of heat, it predicts about $110\unit{MW}$ after ten seconds, $30\unit{MW}$ after one hour and $13\unit{MW}$ after one day. At Fukushima in 2011 the operating reactors shut down correctly after the earthquake. The damage came from the loss of this later cooling.

## Checks

- **Fission rate.** A thermal power of $3000\unit{MW}$ at $203\unit{MeV}$ per fission needs $9.2\times10^{19}$ fissions per second, about $3.1\unit{kg}$ of nuclei split per day.
- **Dimensions.** $\rho$ and $\beta$ are pure numbers, so $(\beta-\rho)/(\lambda\rho)$ is a time.
- **Limits.** For $\beta\to0$ the equation for the period returns $\tau=\Lambda/\rho$. For $A=1$, $\alpha=0$ and $\xi=1$, since $\alpha\ln\alpha\to0$. For large $A$, $\xi\approx2/A$: a heavy nucleus hardly takes any energy.

## Common mistakes and limits

- **Thinking that critical means out of control.** It means constant power, at any level.
- **Thinking that the moderator slows the reaction.** It slows the neutrons, which makes fission more probable.
- **Thinking that the few delayed neutrons are unimportant.** They set the time scale of control.
- **Forgetting what the model leaves out.** The kinetic equations treat the core as a point. Real cores need the distribution of neutrons in space and energy. Thermal motion of the moderator nuclei also matters below about $1\unit{eV}$.

## Connections

The energy per fission, the prompt and delayed neutrons and the difference between uranium-235 and uranium-238 come from [nuclear fission](nuclear-fission.md). The collision formula is an application of [reaction kinematics](nuclear-reaction-kinematics.md), and the probabilities rest on [cross sections](../../particle-physics/overview/cross-sections.md). Precursors, xenon and decay heat follow the [radioactive decay law](../decays/radioactive-decay-law.md). *Nuclear fusion* has no neutron chain reaction, and so none of the problems of criticality.
