---
id: quantum-field-theory/quantum-electrodynamics/tree-level-qed-processes
title: Tree-level QED processes
summary: Lowest-order amplitudes for processes such as Compton scattering, Moller scattering and pair annihilation.
prerequisites: [quantum-field-theory/interactions/s-matrix-and-cross-sections, quantum-field-theory/canonical-quantization/dirac-field, quantum-field-theory/canonical-quantization/electromagnetic-field-quantization]
tags: [quantum-field-theory, quantum-electrodynamics, compton-scattering, moller-scattering, pair-annihilation, trace-technology]
aliases: [processi QED ad albero, processi elementari dell'elettrodinamica quantistica]
references:
  - title: Klein–Nishina formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Klein%E2%80%93Nishina_formula
    license: CC-BY-SA-4.0
    note: "Derived in 1928 by Klein and Nishina, lowest order of QED, Thomson limit at low energy, forward peak at high energy."
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 9: factors for external fermions and propagators, spin sums and polarization sums for squared amplitudes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Quantum electrodynamics (QED) is the theory of electrons, positrons and photons. It has a single interaction: an electron line emits or absorbs a photon. Every process is built from this one event, and the simplest processes need it twice. Compton scattering, the collision of two electrons and the annihilation of an electron with a positron are then all described by two vertices joined by one internal line. The picture to keep in mind is that they are *the same* few drawings turned around in time. This page gives the rules that translate the drawings into amplitudes, and works out the three processes at **tree level**, that is without closed loops.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used. The electron has charge $q = -e$ with $e > 0$ and mass $m$, and $\alpha = e^2/4\pi \approx 1/137.04$. The notation ${\not a} = \gamma^\mu a_\mu$ is used for any four-vector $a$. It obeys ${\not a}{\not b} + {\not b}{\not a} = 2a\cdot b$, so ${\not a}{\not a} = a^2$.

## Rules

Replace $\partial_\mu$ by $D_\mu = \partial_\mu + iqA_\mu$ in the Lagrangian of the [Dirac field](../canonical-quantization/dirac-field.md) and add that of the [photon](../canonical-quantization/electromagnetic-field-quantization.md):

$$
\mathcal L = \bar\psi(i\gamma^\mu D_\mu - m)\psi - \tfrac14F_{\mu\nu}F^{\mu\nu} = \mathcal L_\text{free} - q\,\bar\psi\gamma^\mu\psi\,A_\mu .
$$

It is invariant under $\psi \to e^{-iq\Lambda}\psi$, $A_\mu \to A_\mu + \partial_\mu\Lambda$. By the reasoning of the page on [Feynman diagrams](../interactions/feynman-diagrams.md), the amplitude $i\mathcal M$ is the product of:

- $-iq\gamma^\mu$ for each vertex;
- $\dfrac{i({\not p} + m)}{p^2 - m^2 + i\epsilon}$ for an internal electron and $\dfrac{-ig_{\mu\nu}}{k^2 + i\epsilon}$ for an internal photon (Feynman gauge);
- $u(p)$ for an incoming electron, $\bar u(p)$ for an outgoing one, $\bar v(p)$ for an incoming positron, $v(p)$ for an outgoing one;
- $\epsilon_\mu(k)$ for an incoming photon and $\epsilon^*_\mu(k)$ for an outgoing one;
- a relative minus sign between diagrams that differ by the exchange of two identical fermions.

The matrices are written against the arrow of each electron line. For unpolarized particles $|\mathcal M|^2$ is summed over final spins and averaged over initial ones. The sums $\sum_su\bar u = {\not p} + m$ and $\sum_sv\bar v = {\not p} - m$ turn products of spinors into traces, and photon sums use $\sum\epsilon_\mu\epsilon^*_\nu \to -g_{\mu\nu}$. The basic traces are $\operatorname{Tr}{\not a}{\not b} = 4a\cdot b$ and $\operatorname{Tr}{\not a}{\not b}{\not c}{\not d} = 4[(a\cdot b)(c\cdot d) - (a\cdot c)(b\cdot d) + (a\cdot d)(b\cdot c)]$. A trace of an odd number of $\gamma$ matrices is zero.

![The two tree diagrams of each process, with time running from left to right; straight lines with arrows are electrons and wavy lines are photons. Top: Compton scattering. Middle: Møller scattering, whose two amplitudes are subtracted. Bottom: annihilation into two photons, which is the Compton pair of diagrams turned on its side](../../../figures/quantum-field-theory/quantum-electrodynamics/tree-level-diagrams.svg)

## Compton scattering

For $e^-(p) + \gamma(k) \to e^-(p') + \gamma(k')$ the electron can absorb first or emit first. The propagator denominators are $(p + k)^2 - m^2 = 2p\cdot k$ and $(p - k')^2 - m^2 = -2p\cdot k'$, so

$$
\mathcal M = -e^2\,\epsilon'^*_\mu\epsilon_\nu\,\bar u(p')\left[\frac{\gamma^\mu({\not p} + {\not k} + m)\gamma^\nu}{2p\cdot k} - \frac{\gamma^\nu({\not p} - {\not k}' + m)\gamma^\mu}{2p\cdot k'}\right]u(p) .
$$

**Gauge invariance needs both diagrams.** Replace $\epsilon_\nu$ by $k_\nu$. The Dirac equation $({\not p} - m)u(p) = 0$ gives $({\not p} + {\not k} + m){\not k}\,u(p) = 2p\cdot k\,u(p)$, so the first term becomes $\bar u'\gamma^\mu u$. In the second, $p - k' = p' - k$ and $\bar u(p')({\not p}' - m) = 0$ give $\bar u(p'){\not k}({\not p}' - {\not k} + m) = 2p'\cdot k\,\bar u(p')$. Since $p'\cdot k = p\cdot k'$, this term is $-\bar u'\gamma^\mu u$. The sum is zero, and neither diagram vanishes alone.

**Squared amplitude.** Work in the frame where the initial electron is at rest and choose real polarization vectors without time component. Then $p\cdot\epsilon = p\cdot\epsilon' = 0$, and moving ${\not p}$ to the right with ${\not p}{\not\epsilon} = -{\not\epsilon}{\not p}$ gives $({\not p} + m){\not\epsilon}\,u(p) = 0$. The amplitude shrinks to

$$
\mathcal M = -e^2\,\bar u(p')\left[\frac{{\not\epsilon}'{\not k}{\not\epsilon}}{2p\cdot k} + \frac{{\not\epsilon}{\not k}'{\not\epsilon}'}{2p\cdot k'}\right]u(p) .
$$

Its square is a trace of up to eight matrices, which reduces with the rules above and ${\not k}{\not k} = 0$. With $\omega = p\cdot k/m$ and $\omega' = p\cdot k'/m$, the photon energies in this frame, the average over electron spins is

$$
\tfrac12\sum_\text{spins}|\mathcal M|^2 = e^4\left[\frac{\omega'}{\omega} + \frac{\omega}{\omega'} + 4(\vec\epsilon\cdot\vec\epsilon\,')^2 - 2\right].
$$

Now sum over the two $\vec\epsilon\,'$ and average over the two $\vec\epsilon$. The polarization sum $\delta_{ij} - \hat k_i\hat k_j$ gives $\sum(\vec\epsilon\cdot\vec\epsilon\,')^2 = 1 + \cos^2\theta$, where $\theta$ is the photon scattering angle, and

$$
\overline{|\mathcal M|^2} = 2e^4\left[\frac{\omega'}{\omega} + \frac{\omega}{\omega'} - \sin^2\theta\right].
$$

**Cross section.** The flux factor of the [cross-section formula](../interactions/s-matrix-and-cross-sections.md) is $4m\omega$. In $\dd\Pi_2$ the energy delta function gives $\int\dd\omega'\,\delta(m + \omega - \omega' - E') = E'\omega'/(m\omega)$, with $E'$ the final electron energy, so $\dd\Pi_2 = \omega'^2\,\dd\Omega/(16\pi^2m\omega)$. The result is the **Klein–Nishina formula**, first derived by Oskar Klein and Yoshio Nishina in 1928:

$$
\frac{\dd\sigma}{\dd\Omega} = \frac{\alpha^2}{2m^2}\left(\frac{\omega'}{\omega}\right)^2\left[\frac{\omega'}{\omega} + \frac{\omega}{\omega'} - \sin^2\theta\right], \qquad \omega' = \frac{\omega}{1 + (\omega/m)(1 - \cos\theta)} .
$$

## Møller scattering

For $e^-(p_1)e^-(p_2) \to e^-(p_3)e^-(p_4)$ let $s = (p_1 + p_2)^2$, $t = (p_1 - p_3)^2$ and $u = (p_1 - p_4)^2$. Either final electron can be the continuation of the first one:

$$
\mathcal M = e^2\left[\frac{(\bar u_3\gamma^\mu u_1)(\bar u_4\gamma_\mu u_2)}{t} - \frac{(\bar u_4\gamma^\mu u_1)(\bar u_3\gamma_\mu u_2)}{u}\right].
$$

Consider energies high enough to neglect $m$. Then $s + t + u = 0$ and $2p_1\cdot p_2 = 2p_3\cdot p_4 = s$, $2p_1\cdot p_3 = 2p_2\cdot p_4 = -t$, $2p_1\cdot p_4 = 2p_2\cdot p_3 = -u$. The square of the first term contains

$$
\operatorname{Tr}({\not p}_3\gamma^\mu{\not p}_1\gamma^\nu)\operatorname{Tr}({\not p}_4\gamma_\mu{\not p}_2\gamma_\nu) = 32\left[(p_1\cdot p_2)(p_3\cdot p_4) + (p_1\cdot p_4)(p_2\cdot p_3)\right] = 8(s^2 + u^2) .
$$

Exchanging $p_3$ and $p_4$ gives $8(s^2 + t^2)$ for the second. The interference is one long trace, $\operatorname{Tr}({\not p}_3\gamma^\mu{\not p}_1\gamma^\nu{\not p}_4\gamma_\mu{\not p}_2\gamma_\nu) = -32(p_1\cdot p_2)(p_3\cdot p_4) = -8s^2$. Its sign and the minus sign in $\mathcal M$ cancel. Dividing by the four initial spin states,

$$
\overline{|\mathcal M|^2} = 2e^4\left[\frac{s^2 + u^2}{t^2} + \frac{s^2 + t^2}{u^2} + \frac{2s^2}{tu}\right], \qquad \left(\frac{\dd\sigma}{\dd\Omega}\right)_\text{CM} = \frac{\overline{|\mathcal M|^2}}{64\pi^2s} .
$$

At $90^\circ$, $t = u = -s/2$ and the bracket is $5 + 5 + 8 = 18$. For $\sqrt s = 10\unit{GeV}$ this gives $9\alpha^2/s = 1.87\unit{nb/sr}$, using $1\unit{GeV^{-2}} = 3.894\times10^5\unit{nb}$. Two distinguishable particles of charge $-e$, with a detector that accepts either, would give $5 + 5 = 10$ and $1.04\unit{nb/sr}$. The difference is the effect of identity.

## Annihilation into two photons

An incoming positron of momentum $p_+$ enters a diagram as an outgoing electron of momentum $-p_+$. Substituting $p' \to -p_+$ and $k \to -k_1$, $k' \to k_2$ in the Compton result, which in invariant form is

$$
\overline{|\mathcal M|^2} = 2e^4\left[\frac{p\cdot k'}{p\cdot k} + \frac{p\cdot k}{p\cdot k'} + 2m^2\Big(\frac{1}{p\cdot k} - \frac{1}{p\cdot k'}\Big) + m^4\Big(\frac{1}{p\cdot k} - \frac{1}{p\cdot k'}\Big)^2\right],
$$

gives the annihilation $e^-(p)e^+(p_+) \to \gamma(k_1)\gamma(k_2)$. This is **crossing**. There is one overall sign change, because one fermion has moved between the initial and the final state:

$$
\overline{|\mathcal M|^2} = 2e^4\left[\frac{p\cdot k_2}{p\cdot k_1} + \frac{p\cdot k_1}{p\cdot k_2} + 2m^2\Big(\frac{1}{p\cdot k_1} + \frac{1}{p\cdot k_2}\Big) - m^4\Big(\frac{1}{p\cdot k_1} + \frac{1}{p\cdot k_2}\Big)^2\right].
$$

**Slow pairs.** At rest $p\cdot k_1 = p\cdot k_2 = m^2$ and the bracket is $1 + 1 + 4 - 4 = 2$, so $\overline{|\mathcal M|^2} = 4e^4$. The flux factor is $4m^2v$, with $v$ the relative velocity, and $\int\dd\Pi_2 = \frac12\cdot\frac{4\pi}{32\pi^2}$, where $\frac12$ accounts for the identical photons. Hence $\sigma = \pi\alpha^2/(m^2v)$. The rate per positron in a gas with $n$ electrons per unit volume is $n\sigma v = \pi r_e^2nc$ in SI units, independent of the velocity.

## Worked example: a 662 keV gamma ray

Caesium-137 sources emit photons of $\omega = 0.662\unit{MeV}$, and $\omega/m = 0.662/0.5110 = 1.2955$. The natural length is the classical electron radius $r_e = \alpha/m = 2.818\unit{fm}$, with $r_e^2 = 7.94\unit{fm^2}$. At $\theta = 90^\circ$, $\omega'/\omega = 1/2.2955 = 0.4356$ and

$$
\frac{\dd\sigma}{\dd\Omega} = \frac{7.94}{2}\,(0.4356)^2\,(0.4356 + 2.2955 - 1)\unit{fm^2/sr} = 1.30\unit{fm^2/sr} .
$$

In the forward direction it is $r_e^2 = 7.94\unit{fm^2/sr}$, six times larger. The integral over all angles is $25.6\unit{fm^2} = 0.256\unit{b}$.

## Checks

- **Thomson limit.** For $\omega \ll m$, $\omega' = \omega$ and $\dd\sigma/\dd\Omega = \frac12r_e^2(1 + \cos^2\theta)$. The total is $\frac{8\pi}{3}r_e^2 = 0.665\unit{b}$, the classical cross section for light on a free charge.
- **Small angles in Møller scattering.** For $t \to 0$ the bracket tends to $2s^2/t^2$. This is the $1/\sin^4(\theta/2)$ law of [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md).
- **Dimensions.** All three $\overline{|\mathcal M|^2}$ are dimensionless, as required for two particles going into two.

## Common mistakes and limits

- **Squaring diagrams separately.** The Compton diagrams are not separately gauge invariant, so their individual sizes have no physical meaning.
- **Forgetting the exchange sign.** With a plus sign in Møller scattering, the factor 18 at $90^\circ$ would be 2.
- **Averaging over final spins.** Average over initial states and sum over final ones.
- **Integrating the Møller or two-photon cross section over the whole sphere without the factor $\frac12$.** The Møller total diverges anyway, because of the massless photon at $t = 0$ and $u = 0$.
- **Trusting tree level too far.** Corrections are of relative order $\alpha/\pi \approx 0.2\%$, often enhanced by logarithms of energy ratios. For slow charged particles, the repeated exchange of Coulomb photons also becomes important.

## Connections

The rules join the [Dirac field](../canonical-quantization/dirac-field.md), the [photon propagator](../canonical-quantization/electromagnetic-field-quantization.md) and the [cross-section formulas](../interactions/s-matrix-and-cross-sections.md). The experiment that revealed the photon's momentum is on the page *Compton scattering*, and further processes with their angular distributions are on the page *Phenomenological QED*. The next order is the subject of *one-loop QED corrections*. Replacing the charge by matrices leads to *Yang–Mills theory*.
