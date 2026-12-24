---
id: quantum-mechanics/one-dimensional-problems/potential-barrier-and-tunneling
title: Potential barrier and tunneling
summary: Transmission of a particle through a classically forbidden region, with probability decaying with barrier width.
prerequisites:
  - quantum-mechanics/one-dimensional-problems/finite-square-well
tags: [quantum-mechanics, tunneling, transmission, scattering]
aliases: [effetto tunnel, barriera di potenziale]
references:
  - title: Rectangular potential barrier
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rectangular_potential_barrier
    license: CC-BY-SA-4.0
    note: Checked the exponential suppression with width, partial reflection above the barrier, the transmission resonances and the listed applications.
  - title: Quantum tunnelling
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_tunnelling
    license: CC-BY-SA-4.0
    note: Checked the history (Hund 1927; Gamow, Gurney and Condon 1928) and the date of the scanning tunnelling microscope (Binnig and Rohrer, 1981).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A particle meets a region where the potential energy is higher than its total energy. Classical mechanics says that it always turns back. Quantum mechanics gives it a small but nonzero probability of appearing on the far side with the same energy it had before. This is **tunneling**. The probability falls roughly exponentially with the width of the barrier, so tunneling is imperceptible for everyday objects and decisive for electrons over fractions of a nanometre.

## The idea in words

On the [finite square well](finite-square-well.md) page the wave function of a bound particle extends into the walls as a decaying exponential. There the walls were infinitely thick and the tail died out. If the wall is thin, the tail still has a finite size when it reaches the far edge. Beyond that edge the particle is free again, so the wave function continues as a travelling wave of small amplitude. That wave is the transmitted particle.

A particle is not split by this process. The incoming wave divides into a reflected and a transmitted part, and a detector finds the whole particle on one side or the other, with probabilities given by the two parts.

## Precise statement

A particle of mass $m$ and energy $E>0$ arrives from the left on the barrier

$$
V(x)=\begin{cases}V_0 & 0<x<a\\ 0 & \text{elsewhere}\end{cases}
$$

where $V_0>0$ is the height (joules) and $a$ the width (metres). The **transmission probability** $T$ is the ratio of the transmitted to the incident probability current, and the **reflection probability** $R$ is the same ratio for the reflected current. For $E<V_0$,

$$
T=\left[1+\frac{V_0^2\,\sinh^2(\kappa a)}{4E(V_0-E)}\right]^{-1},\qquad \kappa=\frac{\sqrt{2m(V_0-E)}}{\hbar}
$$

and $R=1-T$. When $\kappa a\gg1$ this simplifies to

$$
T\approx16\,\frac{E}{V_0}\left(1-\frac{E}{V_0}\right)e^{-2\kappa a}
$$

The length $1/(2\kappa)$ is the extra width that reduces $T$ by a factor $e$.

## Derivation

**Solutions in the three regions.** Let $k=\sqrt{2mE}/\hbar$. For a wave of unit amplitude arriving from the left,

$$
\psi(x)=\begin{cases}e^{\mathrm ikx}+r\,e^{-\mathrm ikx} & x<0\\ \text{combination of }e^{\kappa x}\text{ and }e^{-\kappa x} & 0<x<a\\ t\,e^{\mathrm ikx} & x>a\end{cases}
$$

The complex numbers $r$ and $t$ are the reflected and transmitted amplitudes. There is no wave $e^{-\mathrm ikx}$ on the right because nothing arrives from there.

**Currents.** The probability current is $j=\frac{\hbar}{m}\mathrm{Im}(\psi^*\psi')$. A wave $A\,e^{\pm\mathrm ikx}$ carries $\pm\frac{\hbar k}{m}|A|^2$. Since $k$ is the same on both sides, $T=|t|^2$ and $R=|r|^2$. For a stationary state the current does not depend on $x$, so $1-|r|^2=|t|^2$, that is $R+T=1$.

**Matching at $x=a$.** As for the finite well, $\psi$ and $\psi'$ are continuous at each edge. Write $\tau=t\,e^{\mathrm ika}$ for the value of $\psi$ at $x=a$; the slope there is $\mathrm ik\tau$. The solution inside the barrier with this value and this slope is

$$
\psi(x)=\tau\left[\cosh\kappa(x-a)+\frac{\mathrm ik}{\kappa}\sinh\kappa(x-a)\right]
$$

**Matching at $x=0$.** Write $C=\cosh\kappa a$ and $S=\sinh\kappa a$. Continuity of $\psi$ gives the first equation below. Continuity of $\psi'$, divided by $\mathrm ik$, gives the second:

$$
1+r=\tau\left(C-\frac{\mathrm ik}{\kappa}S\right),\qquad 1-r=\tau\left(C+\frac{\mathrm i\kappa}{k}S\right)
$$

Adding them eliminates $r$:

$$
\frac1\tau=C+\frac{\mathrm i}{2}\left(\frac\kappa k-\frac k\kappa\right)S
$$

Take the squared modulus, with $|\tau|=|t|$ and $C^2=1+S^2$:

$$
\frac1T=1+S^2\left[1+\frac14\left(\frac\kappa k-\frac k\kappa\right)^2\right]=1+\frac{(k^2+\kappa^2)^2}{4k^2\kappa^2}\,S^2
$$

Finally $k^2+\kappa^2=2mV_0/\hbar^2$ and $k^2\kappa^2=(2m/\hbar^2)^2E(V_0-E)$, which gives the formula for $T$. For large $\kappa a$, $\sinh\kappa a\approx\tfrac12e^{\kappa a}$ and the $1$ is negligible, which gives the approximation.

**Above the barrier.** For $E>V_0$, $\kappa$ becomes $\mathrm iq$ with $q=\sqrt{2m(E-V_0)}/\hbar$, and $\sinh^2\kappa a$ becomes $-\sin^2qa$. Hence

$$
T=\left[1+\frac{V_0^2\sin^2(qa)}{4E(E-V_0)}\right]^{-1}
$$

![Left: probability density for a 1 eV electron meeting a barrier 2 eV high and 0.5 nm wide; incident and reflected waves interfere on the left, the density decays inside, and a constant 0.0235 emerges. Right: transmission against energy for widths 0.5 nm and 1.0 nm, with maxima equal to 1 above the barrier](../../../figures/quantum-mechanics/one-dimensional-problems/barrier-transmission.svg)

## Worked example: one electron, then one proton

An electron with $E=1\unit{eV}$ meets a barrier with $V_0=2\unit{eV}$ and $a=0.50\unit{nm}$. Here $V_0-E=1\unit{eV}$, so $\kappa=5.123\unit{nm^{-1}}$ and $\kappa a=2.562$. Then $\sinh^2(2.562)=41.5$, and with $V_0^2/[4E(V_0-E)]=1$,

$$
T=\frac{1}{1+41.5}=0.0235
$$

The approximate formula gives $4\,e^{-5.123}=0.0238$, within about one percent. Doubling the width to $1.0\unit{nm}$ lowers $T$ to $1.4\times10^{-4}$, a factor of about $166$.

A proton with the same energy and barrier has a mass $1836$ times larger, so $\kappa$ is $\sqrt{1836}\approx42.8$ times larger, $219.5\unit{nm^{-1}}$. Now $T\approx4\,e^{-219.5}\approx2\times10^{-95}$. The mass sits in the exponent, and this is why tunneling is mainly an effect of light particles.

**A microscope based on the exponent.** In a scanning tunneling microscope electrons cross a vacuum gap between a sharp tip and a surface. For a barrier $4.5\unit{eV}$ above the electron energy, a value typical of metals, $\kappa=10.9\unit{nm^{-1}}$. Increasing the gap by $0.1\unit{nm}$, less than the size of an atom, reduces the current by $e^{2\times10.87\times0.1}\approx8.8$. Such sensitivity is what makes single atoms visible.

## What controls the probability

For a thick barrier the logarithm of $T$ is dominated by $-2\kappa a=-2a\sqrt{2m(V_0-E)}/\hbar$. The three physical inputs enter differently:

- **Width** enters linearly. For an electron $1\unit{eV}$ below the top, each additional $0.22\unit{nm}$ costs a factor of ten.
- **Height above the energy** and **mass** enter through a square root. Multiplying either by four has the same effect on the exponent as doubling the width.

The prefactor $16\frac{E}{V_0}(1-\frac{E}{V_0})$ is at most $4$, reached at $E=V_0/2$. It varies slowly with energy compared with the exponential, except near $E=0$ and $E=V_0$, so estimates often omit it when only the order of magnitude matters.

## Checks

**Dimensions.** $\sqrt{2m(V_0-E)}$ is a momentum, and dividing it by $\hbar$ gives an inverse length, so $\kappa a$ is a pure number. The prefactor is a ratio of energies squared.

**Vanishing barrier.** When $a\to0$, $\sinh\kappa a\to0$ and $T\to1$.

**Classical limit.** Letting $\hbar\to0$ with everything else fixed makes $\kappa\to\infty$ and $T\to0$, the classical total reflection.

**Continuity at $E=V_0$.** There $\sinh^2(\kappa a)/(V_0-E)\to2ma^2/\hbar^2$, so $T=[1+mV_0a^2/(2\hbar^2)]^{-1}$. The formula for $E>V_0$ has the same limit. With $V_0=2\unit{eV}$ and $a=0.5\unit{nm}$ it gives $0.234$: classically marginal, quantum mechanically mostly reflected.

**Resonances.** For $E>V_0$, $T=1$ whenever $qa=n\pi$ with $n=1,2,\dots$, a whole number of half wavelengths across the barrier. For $a=1.0\unit{nm}$ this occurs at $2.38$, $3.50$ and $5.38\unit{eV}$, the dashed maxima in the figure.

## Common mistakes

- **Thinking that the particle loses energy.** The wave numbers on the two sides are equal. What decreases is the probability, not the energy of the particle that emerges.
- **Forgetting the factor $2$ in the exponent.** The amplitude decays as $e^{-\kappa a}$ and the probability as $e^{-2\kappa a}$.
- **Using the approximate formula for thin barriers.** For $a=0.10\unit{nm}$ in the example it gives $1.44$, which is not a probability. The exact value is $0.78$.
- **Assuming that $E>V_0$ guarantees passage.** Partial reflection occurs above the barrier, except at the resonances.
- **Reading the stationary state as a film of the event.** It describes a steady beam of definite energy. A single arriving particle is a wave packet, and its transmission probability is the average of $T(E)$ over the energies it contains.

## Limits and connections

Real barriers are not rectangular. For a smooth and wide barrier $V(x)$ the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md) replaces $\kappa a$ by an integral, $T\sim\exp\left(-\frac2\hbar\int\sqrt{2m(V-E)}\,\dd x\right)$ over the forbidden region. The model also ignores any exchange of energy with the barrier and any interaction between particles.

Friedrich Hund applied tunneling to double wells and molecular spectra in 1927. In 1928 George Gamow, and independently Ronald Gurney and Edward Condon, used it to explain alpha decay, in which the exponent turns modest changes of energy into enormous changes of lifetime. The scanning tunneling microscope was developed by Gerd Binnig and Heinrich Rohrer in 1981. In this wiki, *Periodic potentials* repeats the barrier many times and finds energy bands, and *Scattering* generalizes $r$ and $t$ to three dimensions.
