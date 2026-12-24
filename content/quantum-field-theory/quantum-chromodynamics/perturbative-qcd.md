---
id: quantum-field-theory/quantum-chromodynamics/perturbative-qcd
title: Perturbative QCD
summary: Calculation of strong interaction processes at high energies, where the coupling is small.
prerequisites: [quantum-field-theory/non-abelian-gauge-theories/yang-mills-theory, quantum-field-theory/renormalization/asymptotic-freedom]
tags: [quantum-field-theory, qcd, perturbation-theory, infrared-safety, gluon-radiation]
aliases: [QCD perturbativa, cromodinamica quantistica perturbativa]
references:
  - title: The Discovery of the Gluon
    author: John Ellis
    url: https://arxiv.org/abs/2612.04547
    license: CC-BY-4.0
    note: Checked the three-jet formula and R = 2 for three light quarks of three colours.
  - title: "The strong coupling constant: State of the art and the decade ahead"
    author: D. d'Enterria et al.
    url: https://arxiv.org/abs/2203.08271
    license: CC-BY-4.0
    note: Checked the beta coefficients and the need for pi-squared terms when the Adler function is turned into R.
  - title: Determination of the strong coupling and its running from measurements of inclusive jet production
    author: CMS Collaboration
    url: https://arxiv.org/abs/2412.16665
    license: CC-BY-4.0
    note: Source of the coupling 0.1176 at the Z mass.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Quantum chromodynamics (QCD) is the [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md) of quarks and gluons, with the group SU(3). Detectors see neither of them, only hadrons, whose formation involves a large coupling that no expansion can handle. **Perturbative QCD** is the art of asking questions that do not depend on that last stage. [Asymptotic freedom](../renormalization/asymptotic-freedom.md) makes the coupling small when the energy exchanged is large, so the violent part of a process can be computed with [Feynman diagrams](../interactions/feynman-diagrams.md).

The picture to keep in mind is an explosion filmed in two takes. The first lasts a time of order $1/Q$, with $Q$ the energy involved. In it a few quarks and gluons are created. The second is much longer, of order $1\unit{fm}/c$ or more, and turns them into hadrons. The second take rearranges the debris but hardly changes how much energy went in each direction, or how often explosions happen.

Natural units $\hbar = c = 1$ are used.

## The theory and when it can be expanded

For quark flavours $f$ with masses $m_f$,

$$
\mathcal L = -\tfrac14F^a_{\mu\nu}F^{a\,\mu\nu} + \sum_f\bar\psi_f(i\gamma^\mu D_\mu - m_f)\psi_f, \qquad D_\mu = \partial_\mu + igA^a_\mu T^a .
$$

The index $a$ runs from 1 to 8, and each $\psi_f$ has three colour components. The quark–gluon vertex is $-ig\gamma^\mu T^a$. Rates contain products of generators summed over colours. The one needed below follows from $\operatorname{Tr}(T^aT^b) = \frac12\delta^{ab}$: the matrix $\sum_aT^aT^a$ is a number $C_F$ times the identity, and its trace gives $3C_F = 8\cdot\frac12$, so $C_F = \frac43$.

An observable $\mathcal O$ that depends on one large energy $Q$, and is insensitive to the slow stage, has the form

$$
\mathcal O = \sum_{n}c_n(\mu/Q)\,\alpha_s(\mu)^n + O\!\left(\frac{\Lambda^p}{Q^p}\right), \qquad \alpha_s = \frac{g^2}{4\pi} .
$$

The numbers $c_n$ come from diagrams. The scale $\mu$ is chosen of order $Q$. The last term stands for the effects of hadron formation, called **power corrections**. $\Lambda$ is a few hundred MeV and the power $p > 0$ depends on the observable. Quark masses much smaller than $Q$ are neglected.

## Electron–positron annihilation

The simplest case is $e^+e^- \to$ hadrons through a virtual photon of energy $Q$. At lowest order the photon creates a quark pair. The rate is that of $\mu^+\mu^-$ production multiplied by the square of the quark charge $e_q$ (in units of $e$) and by the number of colours. The ratio of the two [cross sections](../../particle-physics/overview/cross-sections.md) is therefore

$$
R_0 = 3\sum_qe_q^2 ,
$$

summed over the flavours light enough to be produced. For $u, d, s, c, b$ it is $\frac{11}{3} = 3.667$.

![Left: a virtual photon makes a quark pair, at lowest order, with emission of a real gluon, and with exchange of a virtual gluon. Right: predicted ratio R at 34 GeV against the renormalization scale; the first-order curve, dashed, falls from 3.88 to 3.80, while the second-order curve, dotted, and the third-order curve, solid, stay between 3.827 and 3.840](../../../figures/quantum-field-theory/quantum-chromodynamics/electron-positron-to-hadrons.svg)

## Emission of a real gluon

At the next order the quark $p_1$ or the antiquark $p_2$ can emit a gluon $k$. Let $x_1, x_2, x_3$ be the energies of quark, antiquark and gluon divided by $Q/2$, so $x_1 + x_2 + x_3 = 2$. For massless particles

$$
(p_1 + k)^2 = 2p_1\cdot k = Q^2(1 - x_2), \qquad (p_2 + k)^2 = Q^2(1 - x_1), \qquad (p_1 + p_2)^2 = Q^2(1 - x_3) .
$$

The two diagrams have propagators $1/(p_1 + k)^2$ and $1/(p_2 + k)^2$. Average over the orientation of the event, which replaces the photon spin sum by $-g_{\mu\nu}$. The squared amplitude, summed over spins and divided by the common charges and colours, is a trace of gamma matrices, with the result

$$
8g^2C_F\left[\frac{1 - x_1}{1 - x_2} + \frac{1 - x_2}{1 - x_1} + \frac{2(1 - x_3)}{(1 - x_1)(1 - x_2)}\right] = 8g^2C_F\,\frac{x_1^2 + x_2^2}{(1 - x_1)(1 - x_2)} .
$$

The first two terms are the squares of the diagrams and the third is their interference. To combine them, put all over $(1-x_1)(1-x_2)$ and use $1 - x_3 = x_1 + x_2 - 1$. The numerator $(1 - x_1)^2 + (1 - x_2)^2 + 2(x_1 + x_2 - 1)$ is $x_1^2 + x_2^2$.

The same trace for the quark pair alone gives $4Q^2$. The phase space of three massless particles is $Q^2\dd x_1\dd x_2/128\pi^3$, and that of two is $1/8\pi$. Dividing by the lowest-order cross section $\sigma_0$,

$$
\frac{1}{\sigma_0}\frac{\dd^2\sigma}{\dd x_1\dd x_2} = \frac{8g^2C_F}{4Q^2}\cdot\frac{8\pi Q^2}{128\pi^3}\,\frac{x_1^2 + x_2^2}{(1 - x_1)(1 - x_2)} = \frac{2\alpha_s}{3\pi}\,\frac{x_1^2 + x_2^2}{(1 - x_1)(1 - x_2)} .
$$

When the gluon carries large energy at a large angle, three separate jets of hadrons appear. Such events, seen in 1979, established the gluon.

## Infinities that cancel

The formula diverges for $x_1 \to 1$ or $x_2 \to 1$. This happens when the gluon is **soft** ($x_3 \to 0$) or **collinear**, parallel to the quark or the antiquark. A propagator is then nearly on its mass shell: the emission takes place long after the pair was created, in the second take of the film.

The infinity is not in nature but in the question. No detector can distinguish a quark from a quark with a gluon of zero energy, or from two parallel massless particles sharing its momentum. These states have the same energy flow, and their rates must be added. Dimensional regularization, with $d = 4 - 2\varepsilon$, makes each part finite. Integrating the emission over all energies gives

$$
\sigma_\text{real} = \sigma_0\frac{\alpha_sC_F}{2\pi}H\left[\frac{2}{\varepsilon^2} + \frac3\varepsilon + \frac{19}{2} - \pi^2\right],
$$

where $H \to 1$ for $\varepsilon \to 0$. The exchange of a virtual gluon, which interferes with the lowest-order diagram, gives

$$
\sigma_\text{virtual} = \sigma_0\frac{\alpha_sC_F}{2\pi}H\left[-\frac{2}{\varepsilon^2} - \frac3\varepsilon - 8 + \pi^2\right].
$$

We quote the second result without derivation. In the sum the poles cancel and the bracket is $\frac32$. With $C_F = \frac43$,

$$
R = R_0\left(1 + \frac{\alpha_s}{\pi} + \cdots\right).
$$

An observable is **infrared and collinear safe** if it does not change when a particle of zero energy is added or when a particle splits into two parallel ones. For such observables the cancellation works at every order. The total rate and the energy flow into a wide cone are safe. The number of gluons is not.

## Worked example: R at 34 GeV

Take $\alpha_s = 0.1176$ at $M_Z$ and run it with two loops and five flavours. At $\mu = Q = 34\unit{GeV}$ it is $0.1382$, and $a = \alpha_s/\pi = 0.0440$. The next two coefficients are known; for five flavours

$$
\frac{R}{R_0} = 1 + a + 1.409\,a^2 - 12.80\,a^3 = 1 + 0.0440 + 0.0027 - 0.0011 .
$$

The successive predictions are $R = 3.667$, $3.828$, $3.838$ and $3.834$. All gluon effects together change the rate by only $4.6\,\%$. Exchange of a $Z$ boson, neglected here, must be added before a comparison with data.

**The choice of scale.** The value of $\mu$ is arbitrary. If $\mu$ is changed, $\alpha_s(\mu)$ changes, and the coefficients must change to compensate. From the running, $a(Q) = a(\mu) + \frac{b_0}{4}a(\mu)^2\ln(\mu^2/Q^2) + \cdots$ with $b_0 = 11 - \frac23n_f$. The coefficient of $a^2$ becomes $1.409 + \frac{23}{12}\ln(\mu^2/Q^2)$. The compensation is exact only for the whole series. In a truncated one a dependence on $\mu$ remains, of the size of the first omitted term. For $\mu$ between $Q/2$ and $2Q$ the first-order result varies by $0.040$, the second-order one by $0.006$ and the third-order one by $0.003$. This variation is the usual estimate of the theoretical uncertainty. It is a convention, not a statistical error.

## Checks

- **No coupling.** For $\alpha_s \to 0$ the ratio is $3\sum e_q^2$, that of free quarks. The factor 3 is a count of colours.
- **Electrodynamics.** Replacing $C_F$ by 1 and $\alpha_s$ by $\alpha$ gives the correction from photons, $1 + 3\alpha/4\pi$, for a pair of unit charge.
- **Dimensions.** $\alpha_s$, $x_i$ and $R$ are pure numbers.
- **Numerical test.** Evaluating the trace with explicit $4\times4$ matrices for random momenta reproduces the formula.

## Common mistakes and limits

- **Expanding in $\alpha_s$ when two scales are very different.** If a jet of mass $m_\text{J} \ll Q$ is required, terms such as $\alpha_s\ln^2(Q/m_\text{J})$ appear and can be of order 1. They must be summed to all orders.
- **Expecting convergence.** The coefficients eventually grow like factorials, and the series is asymptotic. Its best accuracy is limited by a power of $\Lambda/Q$.
- **Using it for the mass of the proton.** That energy is about $1\unit{GeV}$ and the coupling is large. *Lattice QCD* is the method there.
- **Applying it directly to protons in the initial state.** Collinear infinities from incoming quarks do not cancel. They are absorbed in the parton distributions, as shown in *factorization theorems*.
- **Omitting ghosts.** In covariant gauges, *Faddeev–Popov ghosts* contribute to loops of gluons. They do not appear at the order derived here.

## Connections

The method unites the vertices of [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md) with the running coupling of [asymptotic freedom](../renormalization/asymptotic-freedom.md). The cancellation of soft singularities extends the one met in [one-loop QED](../quantum-electrodynamics/one-loop-qed-corrections.md). The three-parton formula is used on the page on *jets*. *Factorization theorems* extend the method to collisions of protons.
