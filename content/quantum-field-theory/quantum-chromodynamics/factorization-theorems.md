---
id: quantum-field-theory/quantum-chromodynamics/factorization-theorems
title: Factorization theorems
summary: Separation of a hadronic cross section into a calculable short-distance part and universal parton distributions.
prerequisites: [quantum-field-theory/quantum-chromodynamics/perturbative-qcd]
tags: [quantum-field-theory, qcd, factorization, parton-distributions, evolution-equations]
aliases: [teoremi di fattorizzazione, fattorizzazione collineare]
references:
  - title: "Approximate N3LO Parton Distribution Functions with Theoretical Uncertainties: MSHT20aN3LO PDFs"
    author: J. McGowan, T. Cridge, L. A. Harland-Lang, R. S. Thorne
    url: https://arxiv.org/abs/2207.04739
    license: CC-BY-4.0
    note: Checked the evolution equations (eq. 3.3), the role of the factorization scale and the universality of the splitting functions.
  - title: Determination of the strong coupling and its running from measurements of inclusive jet production
    author: CMS Collaboration
    url: https://arxiv.org/abs/2412.16665
    license: CC-BY-4.0
    note: Checked that one set of distributions is fitted to electron-proton and proton-proton data; source of the coupling 0.1176 at the Z mass.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Perturbative QCD](perturbative-qcd.md) computes what quarks and gluons do in a violent collision. Colliders, however, use protons, and the inside of a proton cannot be computed by expanding in the coupling. **Factorization theorems** say that this does not matter as much as it seems. A cross section with a large momentum transfer splits into a product. One factor is violent and calculable. The other describes how quarks and gluons (**partons**) are distributed in the proton. It is not calculable in this way, but it is the same in different reactions, so it can be measured in one and used in another.

The picture to keep in mind is that of two clocks. The hard collision lasts a time of order $1/Q$, where $Q$ is the momentum transfer. The motion inside a fast proton is slowed by relativity and takes much longer. During the collision the proton is frozen, and what happens later to the fragments cannot change the probability that the collision occurred. The *parton model* takes this as an assumption. The theorems derive it from QCD and correct it.

Natural units $\hbar = c = 1$ are used.

## Precise statement

Let two protons with momenta $P_1$ and $P_2$ collide, with squared energy $s = (P_1 + P_2)^2$, and produce a final state with a large scale $Q$, for example a lepton pair of mass $Q$. Then

$$
\sigma = \sum_{i,j}\int_0^1\!\dd x_1\int_0^1\!\dd x_2\;f_i(x_1, \mu_F)\,f_j(x_2, \mu_F)\;\hat\sigma_{ij}\big(x_1x_2s, Q, \mu_F\big) + O\!\left(\frac{\Lambda^p}{Q^p}\right).
$$

- $f_i(x, \mu_F)\,\dd x$ is the number of partons of type $i$ (a quark flavour, an antiquark or the gluon) with a fraction between $x$ and $x + \dd x$ of the proton momentum. The dimensionless $f_i$ is the **parton distribution**.
- $\hat\sigma_{ij}$ is the **hard cross section**, an area, computed as a series in $\alpha_s$.
- $\mu_F$, the **factorization scale**, is the energy at which we draw the border between the two factors.
- The last term collects **power corrections**, where $\Lambda$ is a few hundred MeV and $p > 0$ depends on the process.

For deep inelastic scattering of an electron on one proton there is one distribution instead of two. Three things are asserted: the separation holds at every order in $\alpha_s$, the $f_i$ are **universal**, and $\hat\sigma$ knows nothing of the proton.

![Left: two protons, each with an oval that emits one parton into the hard collision, a circle, while the spectators, dashed, continue. Right: x times the valence u-quark density of a model proton; at Q = 2 GeV, dashed, it peaks at 0.66 near x = 0.19, and evolved to 100 GeV, solid, it peaks at 0.56 near x = 0.12](../../../figures/quantum-field-theory/quantum-chromodynamics/parton-evolution.svg)

## Why a border is needed

Consider a quark that emits a gluon before it is struck by a photon of virtuality $Q$. The page on perturbative QCD derived the rate for $\gamma^* \to q\bar qg$. Look at that formula when the gluon is nearly parallel to the quark. Then $x_2 \to 1$, and the quark keeps a fraction $z = x_1$ of the energy of the pair, whose squared mass is $m^2 = Q^2(1 - x_2)$. Since $\dd x_2/(1 - x_2) = \dd m^2/m^2$ in magnitude, the rate becomes

$$
\frac{\alpha_s}{2\pi}\,C_F\,\frac{1 + z^2}{1 - z}\,\dd z\,\frac{\dd m^2}{m^2}, \qquad C_F = \frac43 .
$$

The function of $z$ is a property of the splitting $q \to qg$. At this order it is the same when the quark splits before the collision, with $m^2$ replaced by the distance from the mass shell.

The integral over $m^2$ is a logarithm. Its upper limit is of order $Q^2$. At the lower limit a free massless quark gives infinity, and for a quark in a proton some scale $\kappa$ of the order of the inverse proton size cuts it off. For a final quark this infinity is cancelled by the virtual gluon. Here it is not. The struck quark has momentum $zp$ after an emission and $p$ without one, and the photon distinguishes the two.

Let $f_0$ be the distribution without radiation. The number of quarks that the photon meets at fraction $x$ is, to first order,

$$
f_0(x) + \frac{\alpha_s}{2\pi}\ln\frac{Q^2}{\kappa^2}\int_x^1\frac{\dd z}{z}\,P(z)\,f_0\!\left(\frac xz\right) + \frac{\alpha_s}{2\pi}\int_x^1\frac{\dd z}{z}\,C(z)\,f_0\!\left(\frac xz\right).
$$

$C(z)$ is a finite function that contains no logarithm. $P(z)$ is the **splitting function**: the expression above for $z < 1$, plus a term at $z = 1$ for the quarks that did not radiate.

**The step.** Split the logarithm at $\mu_F$:

$$
\ln\frac{Q^2}{\kappa^2} = \ln\frac{Q^2}{\mu_F^2} + \ln\frac{\mu_F^2}{\kappa^2} .
$$

Move the second part, which knows about the proton but not about $Q$, into the distribution:

$$
f(x, \mu_F) = f_0(x) + \frac{\alpha_s}{2\pi}\ln\frac{\mu_F^2}{\kappa^2}\int_x^1\frac{\dd z}{z}\,P(z)\,f_0\!\left(\frac xz\right).
$$

What remains contains $\ln(Q^2/\mu_F^2)$ and $C(z)$, both calculable, and forms $\hat\sigma$. The collinear logarithm is the same whichever process comes next, because the splitting happens long before it. That is why $f$ is universal.

## The evolution equation

Differentiating $f(x, \mu_F)$, and noting that the splitting can be repeated at each new scale, gives

$$
\frac{\partial f(x, \mu)}{\partial\ln\mu^2} = \frac{\alpha_s(\mu)}{2\pi}\int_x^1\frac{\dd z}{z}\,P(z)\,f\!\left(\frac xz, \mu\right).
$$

This is the **DGLAP equation**, after Dokshitzer, Gribov, Lipatov, Altarelli and Parisi, written for a difference $f = q - \bar q$ of quarks and antiquarks. For the individual quarks and the gluon there is a coupled set, because a gluon can split into $q\bar q$. The starting functions must be measured. Their change with scale is predicted.

**The term at $z = 1$.** Emission changes the momentum of a quark, not the number of quarks minus antiquarks. So $\int_0^1P(z)\,\dd z = 0$. Write

$$
P(z) = C_F\left[\frac{1 + z^2}{(1 - z)_+} + \frac32\,\delta(1 - z)\right],
$$

where the symbol $+$ means that $\int_0^1\frac{h(z)}{(1 - z)_+}\dd z = \int_0^1\frac{h(z) - h(1)}{1 - z}\,\dd z$. With $h = 1 + z^2$ this integral is $-\int_0^1(1 + z)\,\dd z = -\frac32$, which the last term cancels.

**Moments.** Define $f_n(\mu) = \int_0^1x^{n-1}f(x, \mu)\,\dd x$, a [Mellin transform](../../analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms.md). It turns the integral into a product, so $\dd f_n/\dd\ln\mu^2 = (\alpha_s/2\pi)P_nf_n$ with

$$
P_n = \int_0^1z^{n-1}P(z)\,\dd z = \frac43\left[\frac32 + \frac{1}{n(n+1)} - 2\sum_{k=1}^n\frac1k\right].
$$

Since $\dd\alpha_s/\dd\ln\mu^2 = -b_0\alpha_s^2/4\pi$ with $b_0 = 11 - \frac23n_f$, dividing the two equations gives

$$
f_n(\mu) = f_n(\mu_0)\left[\frac{\alpha_s(\mu)}{\alpha_s(\mu_0)}\right]^{-2P_n/b_0} .
$$

## Worked example 1: evolving a distribution

Take the valence $u$ quarks of the model proton on the page *parton model*, $x\,u_v = 3.963\,x^{0.7}(1 - x)^3$, as valid at $\mu_0 = 2\unit{GeV}$. The one-loop coupling, fixed to $0.1176$ at $91.19\unit{GeV}$, is $0.266$ at $2\unit{GeV}$, $0.211$ at $4.18\unit{GeV}$ and $0.116$ at $100\unit{GeV}$. We use four flavours below $4.18\unit{GeV}$ and five above.

- **Number**, $n = 1$: $P_1 = 0$, so $\int u_v\,\dd x = 2$ at every scale.
- **Momentum**, $n = 2$: $P_2 = -\frac{16}{9}$, and the exponents are $\frac{32}{75}$ and $\frac{32}{69}$. The factor is $(0.211/0.266)^{0.427}(0.116/0.211)^{0.464} = 0.687$. The share of the proton momentum falls from $0.298$ to $0.205$. The rest went to gluons, and through them to quark pairs.

Inverting all moments numerically gives the curve in the figure. At $x = 0.5$ the density falls from $0.305$ to $0.136$, and at $x = 0.02$ it rises from $0.24$ to $0.32$. The curves cross near $x = 0.085$. Bjorken scaling, exact in the parton model, is broken by logarithms.

## Worked example 2: lepton pairs in proton collisions

In the **Drell–Yan process** a quark and an antiquark annihilate into a pair $\ell^+\ell^-$ of mass $M$. The hard cross section at lowest order follows from $e^+e^- \to \mu^+\mu^-$:

$$
\hat\sigma = \frac13\,\frac{4\pi\alpha^2e_q^2}{3M^2} .
$$

The factor $\frac13$ is the chance that the two colours match. For $M = 8\unit{GeV}$ and $e_q = 1$ it is $452\unit{pb}$. Four-momentum conservation gives $x_1x_2 = M^2/s$. With $\sqrt s = 38.8\unit{GeV}$ and a pair at rest in the centre-of-mass frame, $x_1 = x_2 = 0.206$. With $y$ the rapidity of the pair, here zero,

$$
M^2\frac{\dd^2\sigma}{\dd M^2\dd y} = 452\unit{pb}\times2\sum_qe_q^2\,[xq(x)]\,[x\bar q(x)] .
$$

The model gives $xu = 0.696$, $xd = 0.346$, $x\bar u = x\bar d = 0.0397$ and $xs = x\bar s = 0.0199$. The sum with its factor 2 is $0.0277$ and the result is $12.5\unit{pb}$. It is linear in the antiquarks, so this process measures them. With distributions fitted to electron scattering, nothing would be left to adjust. The number is only illustrative, since the model was used without evolution and $\hat\sigma$ at lowest order.

## Checks

- **Independence of the border.** To first order, the $\mu_F$ in $\hat\sigma$ and in $f$ cancel, as the splitting of the logarithm shows. In a truncated series a residual dependence remains, as for the renormalization scale.
- **Free partons.** For $\alpha_s \to 0$ the evolution stops and the parton model returns.
- **Dimensions.** $f$, $x$ and $P$ are pure numbers. $1/M^2$ is an area, with $1\unit{GeV^{-2}} = 3.894\times10^8\unit{pb}$.

## Common mistakes and limits

- **Taking $f(x, \mu_F)$ for an observable.** Beyond lowest order it depends on the scheme that fixes what is removed from $\hat\sigma$. Both factors must use the same scheme.
- **Reading the scale as a cut on real particles.** $\mu_F$ is a choice of the calculator, usually near $Q$.
- **Assuming it for every process.** Complete proofs exist for a few inclusive cases, such as deep inelastic scattering and Drell–Yan. For jets in proton collisions the formula is applied widely and tested by data. It fails for some processes, for example hard diffraction in proton collisions, where a proton is required to survive: soft exchanges between the spectators then no longer cancel.
- **Using it with two very different scales.** At very small $x$, or for a lepton pair of small transverse momentum, other logarithms become large and need other forms of factorization.

## Connections

The theorems make [perturbative QCD](perturbative-qcd.md) usable at hadron colliders and turn the *parton model* into the first term of a series. The scale $\mu_F$ plays for collinear logarithms the role of $\mu$ in the [renormalization group](../renormalization/renormalization-group.md), and the DGLAP equation that of a [beta function](../renormalization/beta-functions.md). *Lattice QCD* can compute some moments of the distributions.
