---
id: particle-physics/overview/particle-decays
title: Particle decays
summary: Decay rates, lifetimes, branching ratios and the Fermi golden rule for unstable particles.
prerequisites: [particle-physics/overview/natural-units]
tags: [particle-physics, decay-rate, lifetime, branching-ratio, fermi-golden-rule]
aliases: [decadimenti di particelle, larghezza di decadimento, rapporto di decadimento]
references:
  - title: Particle decay
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Particle_decay
    license: CC-BY-SA-4.0
    note: Checked the exponential survival law, the total rate as a sum over modes, branching ratios, the ingredients of the golden-rule decay rate, and the neutral-pion lifetime.
  - title: Pion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pion
    license: CC-BY-SA-4.0
    note: Checked the charged-pion mass, lifetime and branching fractions, and the measured ratio of electron to muon decays of the charged pion.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most known particles are unstable. Left alone, a charged pion lives on average for 26 billionths of a second, a neutral pion for a few billionths of that, and a $Z$ boson for a time so short that light would not cross a proton. Each turns into lighter particles whenever the conservation laws allow it. A decay cannot be predicted for an individual particle, but its probability per unit time can, and that single number connects three things measured in very different ways: the average lifetime, the shares of the different decay modes, and the spread in the mass of the particle. This page defines them, shows how they are related, and explains how theory computes them.

## The idea in words

An unstable particle does not age. A pion that has survived for a microsecond is exactly like a newborn one and has the same chance of decaying in the next nanosecond. A constant chance per unit time leads to an exponential law, just as repeated tosses of a coin eliminate half of the remaining players each round.

If several decay modes are open, they act like several leaks in the same tank. Each has its own rate, the rates add, and the tank has only one emptying time. The fraction of water leaving through one leak is the *branching ratio* of that mode.

Quantum mechanics adds the last link. A state that lasts only a short time cannot have a sharply defined energy. A particle with lifetime $\tau$ therefore has a mass spread over a *width* of order $1/\tau$ in natural units.

## Precise statement

Let $\Gamma$ be the **decay rate**, the probability per unit time that a particle at rest decays. The mean number of particles left from $N_0$ after a time $t$, and the mean lifetime $\tau$, are

$$
N(t)=N_0\,e^{-\Gamma t},\qquad\tau=\frac1\Gamma .
$$

In [natural units](natural-units.md), $\hbar=c=1$, a rate is an energy, and $\Gamma$ is also called the **decay width**. In ordinary units $\tau=\hbar/\Gamma$ with $\hbar=6.582\times10^{-22}\unit{MeV\,s}$.

If the particle has several modes $f$ with **partial widths** $\Gamma_f$, then

$$
\Gamma=\sum_f\Gamma_f,\qquad B_f=\frac{\Gamma_f}{\Gamma},\qquad\sum_fB_f=1,
$$

where $B_f$ is the **branching ratio**. **Fermi's golden rule** gives each partial rate in terms of an interaction $V$:

$$
\Gamma_f=2\pi\,|\langle f|V|i\rangle|^2\,\rho(E_f)\Big|_{E_f=E_i},
$$

where $i$ and $f$ are the initial and final states and $\rho$ is the number of final states per unit energy.

## Where the relations come from

**Exponential law.** In a short time $\dd t$ each of the $N$ particles decays with probability $\Gamma\,\dd t$, so $\dd N=-\Gamma N\,\dd t$, which integrates to the exponential. The probability of decaying between $t$ and $t+\dd t$ is $\Gamma e^{-\Gamma t}\,\dd t$, and the mean of $t$ is $\int_0^\infty t\,\Gamma e^{-\Gamma t}\,\dd t=1/\Gamma$. The half-life is shorter than the mean life: $t_{1/2}=\tau\ln2=0.693\,\tau$.

**Decay in flight.** For a particle moving at speed $v$ the lifetime seen in the laboratory is $\gamma\tau$, with $\gamma=1/\sqrt{1-v^2/c^2}$, by time dilation. The mean distance covered before decay is

$$
L=\gamma v\tau=\frac{p}{m}\,\tau,
$$

where $p=\gamma mv$ is the momentum. In a beam the surviving fraction after a distance $x$ is $e^{-x/L}$.

**Golden rule.** Start in the state $i$ at $t=0$ and treat $V$ as small. To first order, the amplitude for being in $f$ at time $t$ is

$$
c_f(t)=-\mathrm i\,\langle f|V|i\rangle\int_0^te^{\mathrm i\omega t'}\,\dd t',\qquad\omega=E_f-E_i ,
$$

and its squared modulus is $|\langle f|V|i\rangle|^2\,\sin^2(\omega t/2)/(\omega/2)^2$. As $t$ grows, this function of $\omega$ becomes a peak of height $t^2$ and width of order $1/t$ around $\omega=0$, which enforces energy conservation. Summing over final states means multiplying by $\rho\,\dd\omega$ and integrating. Over the narrow peak, $\rho$ and the matrix element are constant, and $\int_{-\infty}^{\infty}\sin^2(\omega t/2)/(\omega/2)^2\,\dd\omega=2\pi t$. The probability grows in proportion to $t$, and its coefficient is the golden rule. The argument holds for times long enough for the peak to be narrow, but short enough for the initial state to be hardly depleted.

**Line shape.** The amplitude of a decaying state of mass $M$ at rest is $e^{-\mathrm iMt}e^{-\Gamma t/2}$, whose square falls as $e^{-\Gamma t}$. Its component of energy $E$ is

$$
\int_0^\infty e^{\mathrm iEt}e^{-\mathrm iMt-\Gamma t/2}\,\dd t=\frac{1}{\Gamma/2-\mathrm i(E-M)},
$$

so the energy distribution is

$$
P(E)=\frac{\Gamma}{2\pi}\,\frac{1}{(E-M)^2+\Gamma^2/4}.
$$

This is the **Breit-Wigner** curve. It falls to half its maximum at $E=M\pm\Gamma/2$, so its full width at half maximum is exactly $\Gamma$. This is why the rate deserves the name "width".

![Left: surviving fraction of charged pions against distance for three momenta; at 1 GeV/c it falls to 1/e after 55.9 m. Right: Breit-Wigner line shape of the Z boson, whose full width at half maximum is the decay width of 2.495 GeV](../../../figures/particle-physics/overview/decay-in-flight-and-width.svg)

## Two-body decays

For relativistic particles the golden rule is written with a Lorentz-invariant amplitude $\mathcal M$, in which each state is normalized to $2E$ particles per unit volume. For a parent of mass $M$ at rest,

$$
\Gamma=\frac1{2M}\int|\mathcal M|^2\,(2\pi)^4\delta^4(P-p_1-p_2)\,\frac{\dd^3p_1}{(2\pi)^32E_1}\,\frac{\dd^3p_2}{(2\pi)^32E_2},
$$

where $P$, $p_1$, $p_2$ are the four-momenta (energy and momentum together) and $\delta^4$ enforces conservation. The integral over $\vec p_2$ uses up three delta functions and sets $\vec p_2=-\vec p_1$. If $|\mathcal M|^2$ does not depend on direction, the angles give $4\pi$ and there remains

$$
\int\frac{4\pi p^2\,\dd p}{16\pi^2E_1E_2}\,\delta(M-E_1-E_2)=\frac{p^*}{4\pi M},
$$

because $\dd(E_1+E_2)/\dd p=p(E_1+E_2)/(E_1E_2)$, and $E_1+E_2=M$. Here $p^*$ is the momentum of either product. The result is

$$
\Gamma=\frac{p^*}{8\pi M^2}\,|\mathcal M|^2 ,
$$

with an extra factor $\tfrac12$ if the two products are identical. The rate splits into dynamics, $|\mathcal M|^2$, and available room, called *phase space*, here proportional to $p^*$.

## Worked example: the charged pion

**Width.** The $\pi^+$ has $\tau=2.603\times10^{-8}\unit{s}$, so $\Gamma=6.582\times10^{-22}/2.603\times10^{-8}\unit{MeV}=2.53\times10^{-14}\unit{MeV}$. Compared with its mass of $139.57\unit{MeV}$ this is far too narrow to measure directly, so one measures the lifetime.

**Flight.** With $c\tau=7.80\unit{m}$ and $p=10\unit{GeV}$, $L=(10\,000/139.57)\times7.80\unit{m}=559\unit{m}$. After $1\unit{km}$ a fraction $e^{-1000/559}=0.17$ survives. Without time dilation it would be $e^{-128}$, in practice none.

**Branching ratios.** The decay to $\mu^+\nu_\mu$ has $B=0.99988$ and that to $e^+\nu_e$ only $1.23\times10^{-4}$. Phase space favours the electron: $p^*=69.8\unit{MeV}$ against $29.8\unit{MeV}$ for the muon, a factor $2.34$. The suppression must come from $|\mathcal M|^2$. The pion has spin zero, so the charged lepton and the neutrino need opposite spins, and this forces the lepton into the handedness that the weak interaction disfavours, by an amount that vanishes with the lepton mass. The lowest-order prediction of weak-interaction theory is

$$
\frac{\Gamma(e\nu)}{\Gamma(\mu\nu)}=\frac{m_e^2}{m_\mu^2}\left(\frac{m_\pi^2-m_e^2}{m_\pi^2-m_\mu^2}\right)^2=1.28\times10^{-4},
$$

and corrections of a few percent bring it to the measured value.

**Two extremes.** The neutral pion decays electromagnetically with $\tau=8.4\times10^{-17}\unit{s}$, a width of $7.8\unit{eV}$. The $Z$ boson has $\Gamma=2.495\unit{GeV}$, so $\tau=2.6\times10^{-25}\unit{s}$: here the width is easy to measure and the lifetime is deduced from it.

## Checks

- **Dimensions.** In the two-body formula $p^*/M^2$ is an inverse energy and $\mathcal M$ has the dimension of energy, so $\Gamma$ is an energy. In the golden rule, energy squared times states per energy is again an energy.
- **Closing a channel.** As the products' masses approach $M$, $p^*\to0$ and the rate vanishes.
- **Stable limit.** For $\Gamma\to0$ the Breit-Wigner curve becomes a delta function at $E=M$: a stable particle has a sharp mass.

## Common mistakes and limits

- **Giving each mode its own lifetime.** Selecting pions that decay to electrons shows the same exponential, with the same $\tau$, as all the others. A partial width sets the share of a mode, not a separate clock.
- **Confusing mean life with half-life.** Particle tables quote $\tau$, nuclear tables usually $t_{1/2}$.
- **Forgetting $\gamma$, or using it twice.** In $L=(p/m)\tau$ the lifetime is the one at rest, and time dilation is already included.
- **Judging a rate by phase space alone.** The pion shows how a matrix element can overturn it by four orders of magnitude.
- **Taking the exponential and the Breit-Wigner as exact.** Both assume $\Gamma\ll M$ and a matrix element that hardly varies across the peak. For broad states, or close to a threshold, the line shape is distorted.

## Connections

The conversion between widths and lifetimes uses [natural units](natural-units.md), and the families of particles that decay are introduced in [particles and interactions](particles-and-interactions.md). Rates for collisions are expressed by [cross sections](cross-sections.md), which come from the same golden rule with a different initial state. The momenta $p^*$ follow from *relativistic kinematics*. *Fermi theory* applies the golden rule to beta and muon decay, and the *W and Z bosons* page uses the width of the $Z$. The same exponential, for nuclei, is the *radioactive decay law*.
