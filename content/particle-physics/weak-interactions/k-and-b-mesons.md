---
id: particle-physics/weak-interactions/k-and-b-mesons
title: K and B mesons
summary: Neutral meson systems showing flavor oscillation and CP violation, key to studying the weak interaction.
prerequisites: [particle-physics/weak-interactions/cp-violation]
tags: [particle-physics, weak-interaction, kaons, b-mesons, flavor-oscillations]
aliases: [mesoni K e B, oscillazioni dei mesoni neutri, sistema dei kaoni neutri]
references:
  - title: "The Curious Early History of CKM Matrix -- miracles happen!"
    author: Stephen Lars Olsen
    url: https://arxiv.org/abs/2309.06042
    license: CC-BY-4.0
    note: Checked the 1964 experiment, the ARGUS discovery of B mixing in 1987, the decay modes of the neutral kaons and the 2001 results of BaBar and Belle.
  - title: CP violation and material interaction of neutral kaons in measurements of the CKM angle gamma
    author: Mikkel Bjørn, Sneha Malde
    url: https://arxiv.org/abs/1904.01129
    license: CC-BY-4.0
    note: Source of the size and phase of epsilon and of the convention for the CP eigenstates and mass eigenstates of the neutral kaons.
  - title: Precise determination of the Bs0 oscillation frequency
    author: LHCb Collaboration
    url: https://arxiv.org/abs/2104.04421
    license: CC-BY-4.0
    note: Source of the mass difference 17.7656 per picosecond of the strange B mesons and of the form of the oscillation law.
  - title: "Heavy Flavour Physics and CP Violation at LHCb: a Ten-Year Review"
    author: Shanzhen Chen, Yiming Li, Wenbin Qian and others
    url: https://arxiv.org/abs/2111.14360
    license: CC-BY-4.0
    note: Source of the world average 0.5065 per picosecond for the B0 and of the mixing parameters of the D0.
  - title: Measurement of CP violation in B0 to psi K0S decays
    author: LHCb Collaboration
    url: https://arxiv.org/abs/2309.09728
    license: CC-BY-4.0
    note: Source of the measured amplitude 0.717 of the time-dependent asymmetry.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A $K^0$ meson, made of a down quark and a strange antiquark, can turn into its own antiparticle while it flies. So can the $B^0$, made of $d\bar b$, and the $B^0_s$, made of $s\bar b$. No electric charge or other exactly conserved quantity forbids it, and the weak interaction makes it happen. The consequences are remarkable: a neutral kaon has two lifetimes that differ by a factor of 571, a $B^0_s$ turns into its antiparticle and back once every $0.35\unit{ps}$, and both reveal the violation of $CP$ symmetry.

## The idea in words

Think of two identical pendulums joined by a weak spring. Start one of them, and after a while its motion has passed to the other, then it comes back. The motions that keep a steady pattern are those in which the pendulums swing together or in opposition, and these have slightly different frequencies.

The meson $P^0$ and its antiparticle $\bar P^0$ are the pendulums. The weak interaction, by exchanging two $W$ bosons, is the spring. The steady patterns are two mixtures of $P^0$ and $\bar P^0$ with definite and slightly different masses. A meson produced as $P^0$ is a superposition of the two, and the superposition changes as their phases drift apart. The difference from the pendulums is that mesons also decay, and the two mixtures may decay at different rates.

## Precise statement

The state is $a(t)|P^0\rangle+b(t)|\bar P^0\rangle$. In its rest frame, with $\hbar=c=1$, the two amplitudes obey

$$
\mathrm i\frac{\dd}{\dd t}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}M-\frac{\mathrm i}2\Gamma&H_{12}\\H_{21}&M-\frac{\mathrm i}2\Gamma\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}.
$$

$M$ is the mass and $\Gamma$ the average decay rate. The term $-\frac{\mathrm i}2\Gamma$ makes the probability fall as $e^{-\Gamma t}$. The diagonal entries are equal by *CPT* symmetry. $H_{12}$ and $H_{21}$ are the complex amplitudes for $\bar P^0\to P^0$ and $P^0\to\bar P^0$. The states of definite mass and lifetime are the eigenvectors,

$$
|P_{1,2}\rangle=p\,|P^0\rangle\pm q\,|\bar P^0\rangle,\qquad\frac qp=\sqrt{\frac{H_{21}}{H_{12}}},\qquad|p|^2+|q|^2=1,
$$

with eigenvalues $M-\frac{\mathrm i}2\Gamma\pm\sqrt{H_{12}H_{21}}$, which we write $m_{1,2}-\frac{\mathrm i}2\Gamma_{1,2}$. The sign of the root is chosen as needed. Two dimensionless numbers characterize each system:

$$
x=\frac{\Delta m}\Gamma,\qquad y=\frac{\Delta\Gamma}{2\Gamma},
$$

where $\Delta m>0$ is the mass difference and $\Delta\Gamma$ the difference of the two rates.

## Derivation of the oscillation

Start with a pure $P^0=(|P_1\rangle+|P_2\rangle)/2p$. Each term evolves with its own exponential. Going back to the original basis, the state at time $t$ is $g_+|P^0\rangle+\frac qp\,g_-|\bar P^0\rangle$ with

$$
g_\pm=\tfrac12\left(e^{-\mathrm im_1t-\Gamma_1t/2}\pm e^{-\mathrm im_2t-\Gamma_2t/2}\right).
$$

Squaring gives the probabilities of finding the meson undecayed at time $t$ with the original or with the opposite flavor:

$$
|g_\pm|^2=\tfrac14\left[e^{-\Gamma_1t}+e^{-\Gamma_2t}\pm2e^{-\Gamma t}\cos(\Delta m\,t)\right],\qquad\Gamma=\tfrac12(\Gamma_1+\Gamma_2),
$$

with an extra factor $|q/p|^2$ in the second case. If the two rates are equal, these become $\frac12e^{-\Gamma t}(1\pm\cos\Delta m\,t)$. Some decays reveal the flavor at the moment of decay, for example those into a charged lepton, a neutrino and a hadron. Integrating over all times, the fraction of these that show the opposite flavor (for $|q/p|=1$) is

$$
\chi=\frac{x^2+y^2}{2(1+x^2)} .
$$

![Three panels with the probability of finding a neutral K, B or strange B meson with its original flavor (solid) or the opposite one (dashed), and their sum (dotted). The K settles at one quarter each after the short-lived part has died, the B barely completes half an oscillation, the strange B oscillates many times](../../../figures/particle-physics/weak-interactions/neutral-meson-oscillations.svg)

| | $\Delta m$ (eV) | $\Delta m$ ($\mathrm{ps^{-1}}$) | mean life | $x$ | $\lvert y\rvert$ | $\chi$ |
|---|---|---|---|---|---|---|
| $K^0$ | $3.483\times10^{-6}$ | $0.00529$ | $89.5\unit{ps}$ and $51.1\unit{ns}$ | $0.946$ | $0.997$ | $0.498$ |
| $B^0$ | $3.33\times10^{-4}$ | $0.5065$ | $1.51\unit{ps}$ | $0.766$ | small | $0.185$ |
| $B^0_s$ | $1.17\times10^{-2}$ | $17.766$ | $1.51\unit{ps}$ | $26.9$ | small | $0.499$ |

The kaon mass difference is $7\times10^{-15}$ of the kaon mass. It is measured through the frequency, not with a balance. The $D^0$ meson also oscillates, with $x$ and $y$ of only $0.4\,\%$ and $0.6\,\%$.

## Kaons: two lifetimes

If $CP$ were conserved, the states of definite mass would also have definite $CP$. With the convention $CP|K^0\rangle=|\bar K^0\rangle$,

$$
|K_{1}\rangle=\frac{|K^0\rangle+|\bar K^0\rangle}{\sqrt2}\ (CP=+1),\qquad|K_{2}\rangle=\frac{|K^0\rangle-|\bar K^0\rangle}{\sqrt2}\ (CP=-1).
$$

A pair of pions from a spin-0 meson has $CP=+1$, so $K_1$ can decay into two pions. $K_2$ must use other channels, such as three pions, for which only $83$ to $93\unit{MeV}$ of energy is available instead of about $220\unit{MeV}$, or a pion with two leptons. It lives much longer. The real particles are called $K^0_S$ (short) and $K^0_L$ (long).

A kaon beam therefore purifies itself. At a momentum of $6\unit{GeV}$ the mean decay lengths $(|\vec p|/m)c\tau$ are $0.324\unit{m}$ for $K_S^0$ and $185\unit{m}$ for $K_L^0$. After $5\unit{m}$ a fraction $e^{-15.4}=2\times10^{-7}$ of the $K_S^0$ is left, and $97\,\%$ of the $K_L^0$.

In 1964 such a beam still produced pion pairs. The long-lived state is not pure $K_2$:

$$
|K^0_L\rangle=\frac{|K_2\rangle+\varepsilon|K_1\rangle}{\sqrt{1+|\varepsilon|^2}},\qquad|\varepsilon|=2.23\times10^{-3},\quad\arg\varepsilon=43.5°.
$$

**A check with numbers.** The rate of $K_L^0\to\pi\pi$ is $|\varepsilon|^2$ times that of $K^0_S\to\pi\pi$, which is nearly the whole $K_S^0$ rate. The branching fraction is therefore $|\varepsilon|^2\tau_L/\tau_S=4.96\times10^{-6}\times571=2.8\times10^{-3}$. About two thirds of it, $1.9\times10^{-3}$, is $\pi^+\pi^-$. This is the effect of about $0.2\,\%$ that was discovered. The tiny admixture shows up because the $K_L^0$ has so little else to do.

## B mesons: a clock for the angle beta

The two $B^0$ states have nearly equal lifetimes, so no beam can separate them. The interference must be followed in time. Take the final state $f=J/\psi K_S^0$, which both $B^0$ and $\bar B^0$ can reach. A $B^0$ gets there directly, with amplitude $A$, or after turning into $\bar B^0$, with amplitude $\bar A$. Neglecting $\Delta\Gamma$, and with the heavier state taken as $P_2$, $g_+$ and $g_-$ are proportional to $\cos(\Delta m\,t/2)$ and $\mathrm i\sin(\Delta m\,t/2)$, and the rate is

$$
\propto e^{-\Gamma t}\left|\cos\frac{\Delta m\,t}2+\mathrm i\lambda_f\sin\frac{\Delta m\,t}2\right|^2=e^{-\Gamma t}\left[1-\mathrm{Im}\lambda_f\sin(\Delta m\,t)\right],\qquad\lambda_f=\frac qp\,\frac{\bar A}A,
$$

where the last step uses $|\lambda_f|=1$. For an initial $\bar B^0$ the sign of the sine is reversed. The mixing goes through a loop with top quarks, so $q/p=V_{tb}^*V_{td}/(V_{tb}V_{td}^*)=e^{-2\mathrm i\beta}$ in the usual phase convention. The decay involves $V_{cb}$ and $V_{cs}$, which are real there, and $\bar A/A=-1$ because $J/\psi K_S^0$ has $CP=-1$ (with $CP|B^0\rangle=|\bar B^0\rangle$, as for the kaons). Then $\lambda_f=-e^{-2\mathrm i\beta}$ and

$$
\frac{\Gamma(\bar B^0\to f)-\Gamma(B^0\to f)}{\Gamma(\bar B^0\to f)+\Gamma(B^0\to f)}=\sin2\beta\,\sin(\Delta m\,t) .
$$

No strong phase appears. The oscillation supplies the second phase that [CP violation](cp-violation.md) needs, as the factor $\mathrm i$. This makes the measurement clean.

**Numbers.** LHCb found an amplitude of $0.717\pm0.015$, so $2\beta=45.8°$ and $\beta=22.9°\pm0.6°$. The asymmetry is greatest at $t=\pi/2\Delta m=3.1\unit{ps}$, when $87\,\%$ of the mesons have already decayed. BaBar and Belle first established it in 2001.

## What the frequencies tell

$\Delta m$ is proportional to $|V_{td}|^2$ for the $B^0$ and to $|V_{ts}|^2$ for the $B_s^0$, multiplied by factors of the strong interaction. The matrix elements from the [CKM matrix](ckm-matrix.md) give $(0.04111/0.00858)^2=23.0$, and the measured ratio is $17.766/0.5065=35.1$. The remaining factor $1.53$ is a strong-interaction correction, which numerical calculations must supply.

The loops contain the heaviest quark. When the ARGUS experiment saw strong $B^0$ mixing in 1987, it was a sign that the top quark was much heavier than expected, years before it was produced. Unknown heavy particles could enter in the same way.

## Checks

- **No coupling.** For $H_{12}=H_{21}=0$, $x=y=0$ and $\chi=0$.
- **Fast oscillation.** For $x\to\infty$, $\chi\to\frac12$: the meson forgets its origin.
- **Probability.** $|g_+|^2+|g_-|^2=\frac12(e^{-\Gamma_1t}+e^{-\Gamma_2t})$, which starts at 1 and falls.

## Common mistakes

- **Taking $K^0$ and $K_S^0$ as different particles in a list.** They are different bases of the same two-dimensional space. The strong interaction produces $K^0$ and $\bar K^0$; lifetimes belong to $K^0_S$ and $K^0_L$.
- **"Oscillation is CP violation."** A symmetric world would have oscillations too.
- **Applying one lifetime to a $K^0$.** Its decay curve is a sum of two exponentials, with an interference term in the pion channel.
- **Expecting charged mesons to oscillate.** Charge conservation forbids it.
- **Using $\varepsilon$ for the B system.** There $|q/p|$ is very close to 1, and the large effect comes from interference between mixing and decay.

## Connections

This page applies [CP violation](cp-violation.md) and the [CKM matrix](ckm-matrix.md) to real particles. The same two-state mathematics, without decay, describes *neutrino oscillations*. The energies available in the decays follow from [particle decays](../overview/particle-decays.md).
