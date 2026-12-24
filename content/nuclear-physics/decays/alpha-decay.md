---
id: nuclear-physics/decays/alpha-decay
title: Alpha decay
summary: Emission of a helium nucleus by quantum tunneling through the Coulomb barrier, with Gamow's theory.
prerequisites: [nuclear-physics/decays/radioactive-decay-law, nuclear-physics/nuclear-properties/nuclear-binding-energy]
tags: [nuclear-physics, radioactivity, alpha-decay, tunneling, coulomb-barrier]
aliases: [decadimento alfa, teoria di Gamow]
references:
  - title: Alpha decay
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Alpha_decay
    license: CC-BY-SA-4.0
    note: Checked the 1928 theory of Gamow and of Gurney and Condon, the empirical Geiger-Nuttall law, typical alpha energies, the barrier height and the recoil share.
  - title: Decay chain
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Decay_chain
    license: CC-BY-SA-4.0
    note: Checked the half-lives of the eight alpha emitters of the uranium-238 chain used in the figure and in the comparison.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In alpha decay a heavy nucleus emits a helium-4 nucleus, two protons and two neutrons bound together, and becomes a nucleus with $Z$ smaller by two and $A$ smaller by four. The energies released hardly vary: most lie between $4$ and $9\unit{MeV}$. The half-lives vary beyond all proportion, from less than a microsecond to more than $10^{19}$ years. Explaining how a factor of two in energy becomes more than twenty powers of ten in time was one of the first successes of quantum mechanics applied to the nucleus.

## The idea in words

Imagine that an alpha particle already exists inside the nucleus. The nuclear force holds it in a well. Just outside the surface that force has died out and only the electric repulsion from the remaining protons is left, which pushes the alpha particle away. Together they make a wall: a steep inner side at the nuclear surface and a long outer slope that falls as $1/r$.

The alpha particle has less energy than the top of the wall. By classical mechanics it would stay inside for ever. In quantum mechanics its wave function does not stop at the wall but decays through it, and a small amplitude emerges on the far side. This is *tunneling*. The particle strikes the wall about $10^{21}$ times per second, and each time it has the same tiny probability of getting through. A constant probability per unit time is exactly the assumption of the [radioactive decay law](radioactive-decay-law.md).

## Precise statement

The decay is

$$
{}^{A}_{Z_0}\mathrm X\to{}^{A-4}_{Z_0-2}\mathrm Y+{}^{4}_{2}\mathrm{He}.
$$

**Energy.** With atomic masses $M$, the energy released is

$$
Q=\left[M(\mathrm X)-M(\mathrm Y)-M(^4\mathrm{He})\right]c^2=B(\mathrm Y)+B(^4\mathrm{He})-B(\mathrm X),
$$

where $c$ is the speed of light and $B$ is the [binding energy](../nuclear-properties/nuclear-binding-energy.md). The numbers of protons, neutrons and electrons are the same on both sides, so the differences of masses and of binding energies agree, up to small electronic corrections. Decay requires $Q>0$.

If the parent is at rest, the two products have opposite momenta of equal size $p$. Their kinetic energies $p^2/2m$ are then inversely proportional to their masses, and the alpha particle receives

$$
T_\alpha=Q\,\frac{M_\mathrm Y}{M_\mathrm Y+M_\alpha}\approx Q\left(1-\frac4A\right).
$$

Two bodies share a fixed energy in only one way, so alpha particles from a transition between two given states all have the same energy.

**Rate.** In Gamow's model the decay constant is

$$
\lambda=f\,P,\qquad P=e^{-2G},\qquad G=\frac1\hbar\int_R^b\sqrt{2\mu\left[V(r)-Q\right]}\,\dd r .
$$

Here $f$ is the number of attempts per second, $P$ the probability of crossing the barrier, $G$ the dimensionless *Gamow factor* and $\mu=M_\mathrm YM_\alpha/(M_\mathrm Y+M_\alpha)$ the reduced mass. $V(r)$ is the potential energy at distance $r$ and $R$ the distance at which the two nuclei touch. The outer turning point $b$ is where $V(b)=Q$. The half-life is $t_{1/2}=\ln2/\lambda$.

![Left: potential energy of an alpha particle and thorium-234. The dashed energy line Q meets the shaded barrier at the contact radius 9.3 fm and leaves it at 60.7 fm; the well depth is schematic. Right: measured half-lives (dots) and Gamow formula (squares) for eight alpha emitters against Z of the daughter over the square root of Q](../../../figures/nuclear-physics/decays/alpha-barrier-and-geiger-nuttall.svg)

## Derivation of the Gamow factor

**Exponential decay in a barrier.** Where $V>Q$, the Schrödinger equation for the radial motion with no angular momentum is $u''=\kappa^2u$, with $\kappa(r)=\sqrt{2\mu(V-Q)}/\hbar$ and $u=r\psi$. If $V$ is nearly constant over a slice of thickness $\dd r$, the decaying solution falls by $e^{-\kappa\,\dd r}$. Multiplying the factors of all slices gives $\exp(-\int_R^b\kappa\,\dd r)=e^{-G}$ for the amplitude, and $e^{-2G}$ for the probability. This is the leading term of the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md). Factors of order one in front of the exponential are dropped.

**The integral.** Let $Z$ be the atomic number of the daughter and $k_e=e^2/(4\pi\varepsilon_0)=1.440\unit{MeV\,fm}$, with $e$ the elementary charge and $\varepsilon_0$ the vacuum permittivity. Outside the contact radius $V(r)=2Zk_e/r$, and therefore $b=2Zk_e/Q$. Since $V=Qb/r$,

$$
G=\frac{\sqrt{2\mu Q}}{\hbar}\int_R^b\sqrt{\frac br-1}\;\dd r .
$$

Substitute $r=b\cos^2\theta$, so that $\sqrt{b/r-1}=\tan\theta$ and $\dd r=-2b\cos\theta\sin\theta\,\dd\theta$. The limits are $\theta=0$ at $r=b$ and $\theta_0=\arccos\sqrt{R/b}$ at $r=R$. The integral becomes $2b\int_0^{\theta_0}\sin^2\theta\,\dd\theta=b\,(\theta_0-\sin\theta_0\cos\theta_0)$. With $x=R/b$,

$$
2G=\frac{2b\sqrt{2\mu Q}}{\hbar}\left[\arccos\sqrt x-\sqrt{x(1-x)}\right].
$$

**The Geiger-Nuttall law.** For $x\ll1$, $\arccos\sqrt x\approx\frac\pi2-\sqrt x$ and $\sqrt{x(1-x)}\approx\sqrt x$, so the bracket is $\frac\pi2-2\sqrt x$. Inserting $b$,

$$
2G\approx\frac{2\pi Zk_e\sqrt{2\mu}}{\hbar}\,\frac1{\sqrt Q}-\frac8\hbar\sqrt{\mu Zk_eR}.
$$

The second term does not contain $Q$. Hence, for isotopes of one element, $\log_{10}t_{1/2}\approx a/\sqrt Q+\text{const}$ with $a$ proportional to $Z$. Hans Geiger and John Nuttall had found a relation of this kind between half-life and energy by experiment. The theory was given in 1928 by George Gamow and, independently, by Ronald Gurney and Edward Condon.

**The attempt rate.** An alpha particle of speed $v$ crossing a nucleus of diameter $2R$ meets the surface $f=v/(2R)$ times per second. As a rough estimate take $v=\sqrt{2Q/\mu}$. The true speed inside the well is larger, but this changes $f$ only by a factor of a few.

## Worked example: uranium-238

The atomic masses are $238.050787\unit{u}$ for uranium-238, $234.043600\unit{u}$ for thorium-234 and $4.002603\unit{u}$ for helium-4.

1. **Energy.** The difference is $0.004584\unit{u}$, so $Q=4.270\unit{MeV}$. The alpha particle carries $T_\alpha=4.198\unit{MeV}$ and the thorium nucleus recoils with the other $0.072\unit{MeV}$.
2. **Barrier.** Take $R=1.2\,(234^{1/3}+4^{1/3})\unit{fm}=9.30\unit{fm}$. The top is $V(R)=2\times90\times1.440/9.30=27.9\unit{MeV}$, more than six times $Q$. The outer turning point is $b=259.2/4.270=60.7\unit{fm}$, so the particle tunnels through about $51\unit{fm}$.
3. **Exponent.** With $\mu c^2=3666\unit{MeV}$, $\sqrt{2\mu Q}=176.9\unit{MeV}/c$. For $x=0.153$ the bracket is $0.808$, and $2G=2\times60.7\times176.9\times0.808/197.3=88.0$. Hence $P=6.0\times10^{-39}$.
4. **Attempts.** $v=1.45\times10^{7}\unit{m/s}$ gives $f=7.8\times10^{20}\unit{s^{-1}}$.
5. **Half-life.** $t_{1/2}=0.693/(fP)=1.5\times10^{17}\unit{s}$, or $4.7\times10^9$ years. The measured value is $4.46\times10^9$ years.

Agreement this close is partly luck. Using $1.25$ instead of $1.2\unit{fm}$ in $R$ shortens the result by a factor $4.8$. The convincing evidence is the trend. For polonium-214, with $Q=7.83\unit{MeV}$, the same recipe gives $5.6\times10^{-5}\unit{s}$ against a measured $1.6\times10^{-4}\unit{s}$. Over 21 powers of ten, seven of the eight nuclides in the figure agree within a factor of three. The exception is polonium-210, which lives 40 times longer than computed. It has $126$ neutrons, a closed shell, and the model knows nothing about shells.

## Why alpha particles

Removing a single neutron from uranium-238 costs $6.15\unit{MeV}$ and a single proton $7.51\unit{MeV}$, so neither can leave on its own. An alpha particle takes away four nucleons, but its own binding energy of $28.3\unit{MeV}$ is regained, and $Q$ becomes positive. This happens mainly in heavy nuclei, where Coulomb repulsion has lowered the binding energy per nucleon. Many nuclei with a small positive $Q$ are observed as stable because the barrier makes their half-lives too long to measure.

## Checks

- **Dimensions.** $b\sqrt{2\mu Q}/\hbar$ is length times momentum over action, a pure number. $f$ is a speed over a length, in $\mathrm{s^{-1}}$.
- **No barrier.** If $Q\to V(R)$, then $x\to1$, the bracket vanishes and $P\to1$: the particle leaves at the first attempt.
- **No energy.** If $Q\to0$, then $G\to\infty$ and the half-life becomes infinite, as it must when there is no energy to release.
- **Sensitivity.** Differentiating the first term of the approximate $2G$ for uranium-238 gives about $-20$ per $\mathrm{MeV}$. An increase of $Q$ by only $0.1\unit{MeV}$ shortens the half-life about seven times.

## Common mistakes

- **Setting $T_\alpha$ equal to $Q$.** The daughter takes a share $4/A$, about $2\%$. It is small but easily measured.
- **Using the charge of the parent in the barrier.** The alpha particle is repelled by the daughter, with $Z=Z_0-2$.
- **Thinking that the particle borrows energy to climb over the barrier.** Its energy is $Q$ throughout.
- **Reading $P$ as the probability of decay per second.** It is the probability per attempt; the rate is $fP$.
- **Forgetting the limits of the model.** It assumes a ready-made alpha particle. In reality it must first form, and the probability of that is below one and depends on nuclear structure. Transitions that carry away angular momentum face an extra centrifugal barrier. Decays of nuclei with odd $Z$ or $N$ are often much slower than the formula says.

## Connections

This page combines the [radioactive decay law](radioactive-decay-law.md) with [binding energies](../nuclear-properties/nuclear-binding-energy.md). The contact radius comes from the rule for [nuclear size](../nuclear-properties/nuclear-size.md), and the one-dimensional case is treated under *Potential barrier and tunneling*. *Nuclear fusion* uses the same factor in the opposite direction, for nuclei that tunnel towards each other in stars. *Decay chains* follows the successive alpha and beta decays of uranium, and *gamma decay* describes what happens when the daughter is left in an excited state. The way alpha particles then lose their energy in matter is the subject of the [Bethe-Bloch formula](../radiation-matter-interaction/energy-loss-bethe-bloch.md).
