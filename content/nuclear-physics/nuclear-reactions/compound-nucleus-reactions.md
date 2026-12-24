---
id: nuclear-physics/nuclear-reactions/compound-nucleus-reactions
title: Compound nucleus reactions
summary: Reactions through a long-lived intermediate state that forgets how it was formed, giving resonances.
prerequisites: [nuclear-physics/nuclear-reactions/nuclear-reaction-kinematics]
tags: [nuclear-physics, nuclear-reactions, compound-nucleus, resonances, breit-wigner]
aliases: [reazioni di nucleo composto, nucleo composto, formula di Breit-Wigner]
references:
  - title: Nuclear reaction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_reaction
    license: CC-BY-SA-4.0
    note: Checked the description of the compound nucleus, its decay by boiling off mostly neutrons, and the time scale of about 1e-19 s against 1e-21 s for quick reactions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Conservation laws say which nuclear reactions are allowed and with what energies the products leave. They do not say how likely each reaction is. For slow projectiles a simple picture answers much of that question. The projectile is absorbed, its energy spreads over all the nucleons, and an excited nucleus is formed that lives very long by nuclear standards. Only later does it decay, and by then it has lost the memory of how it was made. This intermediate state is called the **compound nucleus**. It explains why slow-neutron cross sections have extremely narrow peaks, and why different reactions that make the same excited nucleus end in the same way.

## The idea in words

Imagine a billiard ball rolling into a shallow bowl that already holds many balls. The newcomer hits one ball, which hits others, and soon the energy is shared by all of them. No single ball has enough to climb out. After many collisions, by chance, one ball at the edge collects enough energy and escapes. Which ball leaves, and in which direction, has little to do with where the first one came from.

A nucleus behaves in this way because nucleons interact strongly. A neutron that enters cadmium-113 brings its separation energy, $9.04\unit{MeV}$, even if it was almost at rest outside. Shared among 114 nucleons, that energy is far too little for any one of them to leave. The nucleus must wait, either for a rare concentration of energy on one nucleon or for the emission of a gamma ray.

## Precise statement

The reaction proceeds in two steps,

$$
a+X\;\to\;C^*\;\to\;b+Y ,
$$

where $C^*$ is the compound nucleus in an excited state. Each pair of particles, with their internal states, is a **channel**: $\alpha=(a,X)$ is the entrance channel and $\beta=(b,Y)$ one of the exit channels. The excitation energy of $C^*$ is

$$
E_x=T_\text{cm}+S_a ,
$$

with $T_\text{cm}$ the kinetic energy in the centre-of-mass frame and $S_a=(m_a+m_X-m_C)c^2$ the separation energy of $a$ from $C$.

Niels Bohr's **independence hypothesis** states that the decay depends only on the energy, angular momentum and parity of $C^*$, not on the entrance channel. The [cross section](../../particle-physics/overview/cross-sections.md) then factorizes:

$$
\sigma_{\alpha\beta}=\sigma_\alpha\,\frac{\Gamma_\beta}{\Gamma},\qquad \Gamma=\sum_\beta\Gamma_\beta .
$$

Here $\sigma_\alpha$ is the cross section for forming $C^*$. The **partial width** $\Gamma_\beta$, an energy, is $\hbar$ times the probability per unit time of decay into channel $\beta$. The total width $\Gamma$ is related to the mean life of the state by $\tau=\hbar/\Gamma$, and $\Gamma_\beta/\Gamma$ is the branching ratio.

If the levels of $C^*$ are separated by more than their widths, each gives an isolated peak, described by the **Breit-Wigner formula**

$$
\sigma_{\alpha\beta}(E)=\frac{\pi}{k^2}\,g\,\frac{\Gamma_\alpha\Gamma_\beta}{(E-E_r)^2+\Gamma^2/4},\qquad g=\frac{2J+1}{(2s_a+1)(2s_X+1)} .
$$

$E$ is the kinetic energy, $E_r$ its value at the resonance, $k$ the wave number of the relative motion in $\mathrm{m^{-1}}$, $J$ the spin of the level, and $s_a$, $s_X$ the spins of projectile and target.

## Where the resonance formula comes from

**A decaying state fed from outside.** Let $c(t)$ be the amplitude of the compound state, with $|c|^2$ the probability that it is present. Left alone, it decays with the law $|c|^2\propto e^{-\Gamma t/\hbar}$, so $c\propto e^{-\mathrm iE_rt/\hbar}e^{-\Gamma t/2\hbar}$. An incoming wave of energy $E$ and amplitude $a$ feeds it with some real strength $\kappa$:

$$
\mathrm i\hbar\,\dot c=\left(E_r-\tfrac{\mathrm i}{2}\Gamma\right)c+\kappa\,a\,e^{-\mathrm iEt/\hbar}.
$$

The steady solution has the time dependence of the wave, and its size follows by substitution:

$$
|c|^2=\frac{\kappa^2|a|^2}{(E-E_r)^2+\Gamma^2/4}.
$$

**Fixing the strength.** Normalize $a$ so that $|a|^2/\hbar$ is the number of particles arriving per unit time. The state emits $\Gamma_\beta|c|^2/\hbar$ particles per unit time into channel $\beta$. In the entrance channel the emitted wave adds to the part that never entered, so the outgoing amplitude is $a-\mathrm i\sqrt{\Gamma_\alpha}\,c$, leaving out the common time factor. What arrives must leave:

$$
|a|^2=\left|a-\mathrm i\sqrt{\Gamma_\alpha}\,c\right|^2+(\Gamma-\Gamma_\alpha)|c|^2 .
$$

Expanding the square gives $0=2\,\mathrm{Re}(-\mathrm i\sqrt{\Gamma_\alpha}\,a^*c)+\Gamma|c|^2$. With $c=\kappa a/(E-E_r+\mathrm i\Gamma/2)$ the first term is $-\sqrt{\Gamma_\alpha}\,\kappa\Gamma|a|^2/[(E-E_r)^2+\Gamma^2/4]$ and the second is the same expression with $\kappa^2\Gamma$ in place of $-\sqrt{\Gamma_\alpha}\,\kappa\Gamma$. They cancel only if $\kappa=\sqrt{\Gamma_\alpha}$. A channel through which the state decays easily is also one through which it is easily formed. The probability of passing from $\alpha$ to $\beta$ is therefore

$$
P_{\alpha\beta}=\frac{\Gamma_\beta|c|^2}{|a|^2}=\frac{\Gamma_\alpha\Gamma_\beta}{(E-E_r)^2+\Gamma^2/4}.
$$

**From probability to area.** A particle with orbital angular momentum $\ell\hbar$ passes at a distance of about $\ell/k$ from the centre. The ring between $\ell/k$ and $(\ell+1)/k$ has the area $(2\ell+1)\pi/k^2$, and this turns out to be the exact quantum result for one partial wave. Of the $(2\ell+1)(2s_a+1)(2s_X+1)$ equally likely orientations of the three angular momenta, only $2J+1$ combine to the spin $J$ of the level. The product of ring area and this fraction is $g\pi/k^2$, which completes the formula.

## Worked example: cadmium and slow neutrons

Cadmium-113 has spin $\tfrac12$. It has a resonance with $J=1$ at a neutron energy $E_r=0.1779\unit{eV}$, with measured widths $\Gamma_n=0.638\unit{meV}$ for re-emission of the neutron and $\Gamma_\gamma=112.4\unit{meV}$ for gamma decay. Then $\Gamma=113.0\unit{meV}$ and $g=3/(2\cdot2)=0.75$.

- **Lifetime.** $\tau=\hbar/\Gamma=6.58\times10^{-16}\unit{eV\,s}/0.1130\unit{eV}=5.8\times10^{-15}\unit{s}$. A nucleon with $40\unit{MeV}$ of kinetic energy inside the nucleus crosses its $11.6\unit{fm}$ diameter in about $1.3\times10^{-22}\unit{s}$. The state lasts for some forty million crossings.
- **Peak.** At $0.1779\unit{eV}$, $\pi/k^2=3.72\times10^6\unit{b}$. The capture cross section is $4(\pi/k^2)g\,\Gamma_n\Gamma_\gamma/\Gamma^2=6.3\times10^4\unit{b}$. The geometrical area $\pi R^2$ is only about $1\unit{b}$: the relevant size is the wavelength of the neutron, not the radius of the nucleus.
- **Thermal neutrons.** At $0.0253\unit{eV}$ the neutron width is smaller, because for $\ell=0$ it is proportional to the neutron speed: $\Gamma_n=0.638\sqrt{0.0253/0.1779}=0.241\unit{meV}$. The formula gives $2.01\times10^4\unit{b}$. The measured total cross section is close to $2.0\times10^4\unit{b}$. One resonance accounts for the use of cadmium as an absorber of slow neutrons.

![Left: energy levels of the compound nucleus zinc-64, reached at 20 MeV either from a proton and copper-63 or from an alpha particle and nickel-60, with exit channels that lose one or two nucleons. Right: calculated capture cross section of cadmium-113, a peak at 0.178 eV joined at low energy to the dashed one-over-v law](../../../figures/nuclear-physics/nuclear-reactions/compound-nucleus-and-cd113-resonance.svg)

Far below a resonance the denominator is constant. Since $\pi/k^2\propto1/v^2$ and $\Gamma_n\propto v$, where $v$ is the neutron speed, the capture cross section varies as $1/v$. This is the **$1/v$ law**, visible at the left of the graph.

## Testing the loss of memory

The left panel shows a classic test, carried out by S. N. Ghoshal in 1950. Zinc-64 can be formed from $p+{}^{63}\mathrm{Cu}$, with $S_p=7.71\unit{MeV}$, or from $\alpha+{}^{60}\mathrm{Ni}$, with $S_\alpha=3.96\unit{MeV}$. To reach $E_x=20\unit{MeV}$ one needs protons of $(20-7.71)\times64/63\approx12.5\unit{MeV}$ or alpha particles of $(20-3.96)\times64/60\approx17.1\unit{MeV}$ in the laboratory. Independence then predicts

$$
\frac{\sigma(p,n)}{\sigma(p,pn)}=\frac{\sigma(\alpha,n)}{\sigma(\alpha,pn)},
$$

because $\sigma_\alpha$ cancels in each ratio. The experiment found the ratios equal within its accuracy, after matching the energy scales.

At such energies the levels overlap and single resonances are no longer visible. The decay resembles evaporation from a hot drop. The neutrons have an energy distribution close to $T_ne^{-T_n/\Theta}$, where $T_n$ is their kinetic energy and $\Theta$, typically about $1\unit{MeV}$, is the nuclear temperature expressed as an energy. Neutrons dominate because no Coulomb barrier holds them back. In the centre-of-mass frame they emerge, on average, symmetrically about $90°$.

## Checks

- **Dimensions.** $\pi/k^2$ is an area, and the remaining factor is a ratio of energies squared.
- **Limit of conservation.** The probability $P_{\alpha\beta}$ for $\beta\ne\alpha$ is largest at $E=E_r$, where it is $4\Gamma_\alpha\Gamma_\beta/\Gamma^2$. With only two channels, $\Gamma=\Gamma_\alpha+\Gamma_\beta$, this never exceeds $1$ and reaches it for equal widths.
- **Sum over exits.** Summing over $\beta$ replaces $\Gamma_\beta$ by $\Gamma$ and returns $\sigma_\alpha$, as the factorization requires.

## Common mistakes and limits

- **Confusing the width with the peak position.** $E_r$ locates a level. $\Gamma$ measures its lifetime, and a narrow peak means a *long* life.
- **Thinking that everything is forgotten.** Energy, angular momentum and parity are conserved. Two entrance channels that bring different angular momenta need not decay identically.
- **Reading the resonance energy as the excitation energy.** The cadmium level lies $9.04\unit{MeV}$ above the ground state of $^{114}\mathrm{Cd}$, not at $0.178\unit{eV}$.
- **Applying the picture at high energy.** A projectile of tens of MeV may strike one nucleon and leave before the energy is shared. The formula for one level also fails when levels overlap, or when a smooth background interferes with the peak.

## Connections

The energies used here come from [nuclear reaction kinematics](nuclear-reaction-kinematics.md), and the exponential decay of $C^*$ is the ordinary [decay law](../decays/radioactive-decay-law.md). The mathematics of a driven, damped amplitude is that of [mechanical resonance](../../mechanics/oscillations/resonance.md); its quantum version for a single channel is developed under *scattering resonances*. *Direct reactions* are the opposite extreme, fast and selective. The *nuclear fission* of uranium by slow neutrons passes through a compound nucleus, and *nuclear reactors* depend on the resonances of uranium-238.
