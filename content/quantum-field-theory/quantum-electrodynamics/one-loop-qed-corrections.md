---
id: quantum-field-theory/quantum-electrodynamics/one-loop-qed-corrections
title: One-loop QED corrections
summary: 'Radiative corrections from loop diagrams: vacuum polarization, electron self-energy and vertex correction.'
prerequisites: [quantum-field-theory/quantum-electrodynamics/tree-level-qed-processes]
tags: [quantum-field-theory, quantum-electrodynamics, vacuum-polarization, self-energy, vertex-correction, running-coupling]
aliases: [correzioni radiative a un loop, correzioni a un loop in elettrodinamica quantistica]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 14: transverse vacuum polarization, divergent parts of the three diagrams, Z1 = Z2, one-loop running and 1/129 at the Z mass."
  - title: Uehling potential
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Uehling_potential
    license: CC-BY-SA-4.0
    note: "Found by E. A. Uehling in 1935; vacuum-polarization correction to the Coulomb potential, important at short distance."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At [tree level](tree-level-qed-processes.md) an electron is a point with a fixed mass and charge, and a photon crosses empty space undisturbed. The next order in $\alpha$ corrects each part of this picture. A photon can turn for a moment into an electron–positron pair. An electron can emit a photon and take it back. Both changes also affect the point where the two meet. The picture to keep in mind is that a charge is always seen through a cloud of its own making: measuring it from far away or from close by gives different values. These **radiative corrections** contain a closed loop, whose momentum is not fixed by the external ones and must be integrated over. The integrals diverge. This page computes them and shows that the infinities enter only the relation between the parameters of the Lagrangian and the measured mass and charge.

Natural units $\hbar = c = 1$, the metric $\operatorname{diag}(1,-1,-1,-1)$, Feynman gauge and ${\not a} = \gamma^\mu a_\mu$ are used. The electron has charge $-e$ and mass $m$, and $\alpha = e^2/4\pi$.

## The three diagrams

![Left: the three one-loop corrections, with straight lines for electrons and wavy lines for photons. Right: inverse effective coupling against momentum transfer; it falls from 137.0 to 134.6 at the Z mass with the electron loop alone, solid, and to 132.7 with electron, muon and tau loops, dashed](../../../figures/quantum-field-theory/quantum-electrodynamics/one-loop-diagrams-and-running.svg)

- **Vacuum polarization** (a) corrects the photon propagator.
- The **electron self-energy** (b) corrects the electron propagator.
- The **vertex correction** (c) changes the coupling of an electron to a photon.

**Two tools.** Products of denominators are combined with *Feynman parameters*,

$$
\frac{1}{AB} = \int_0^1\frac{\dd x}{[xA + (1-x)B]^2} .
$$

After a shift of the loop momentum to a new variable $\ell$, the denominator depends only on $\ell^2$. To give the divergent integral a meaning, compute it in $d = 4 - 2\varepsilon$ spacetime dimensions, where it converges, and let $\varepsilon \to 0$ at the end. A factor $\mu^{2\varepsilon}$, with $\mu$ an arbitrary mass, keeps the units right. The basic integral, after the rotation to Euclidean momentum used for the tadpole on the [Feynman diagrams](../interactions/feynman-diagrams.md) page, is

$$
\mu^{2\varepsilon}\int\frac{\dd^d\ell}{(2\pi)^d}\frac{1}{(\ell^2 - \Delta)^2} = \frac{i}{16\pi^2}\left[\frac{1}{\bar\varepsilon} + \ln\frac{\mu^2}{\Delta}\right], \qquad \frac{1}{\bar\varepsilon} = \frac1\varepsilon - \gamma_\text{E} + \ln4\pi ,
$$

with $\gamma_\text{E} = 0.5772$ Euler's constant. With a momentum cutoff $\Lambda$ instead, $\ln\Lambda^2$ takes the place of $1/\bar\varepsilon + \ln\mu^2$, up to a constant.

## Vacuum polarization

Call $i\Pi^{\mu\nu}(q)$ the loop (a) without its external propagators. A closed fermion loop brings a factor $-1$ and a trace:

$$
i\Pi^{\mu\nu}(q) = -e^2\int\frac{\dd^dk}{(2\pi)^d}\,\frac{\operatorname{Tr}\left[\gamma^\mu({\not k} + m)\gamma^\nu({\not k} + {\not q} + m)\right]}{(k^2 - m^2)\,((k+q)^2 - m^2)} .
$$

The trace is $4[k^\mu(k+q)^\nu + k^\nu(k+q)^\mu - g^{\mu\nu}(k\cdot(k+q) - m^2)]$. Combine the denominators and set $k = \ell - xq$. The denominator becomes $(\ell^2 - \Delta)^2$ with $\Delta = m^2 - x(1-x)q^2$. Terms linear in $\ell$ integrate to zero, and $\ell^\mu\ell^\nu$ can be replaced by $g^{\mu\nu}\ell^2/d$. The numerator is then

$$
4\left[-\Big(1 - \frac2d\Big)g^{\mu\nu}\ell^2 - 2x(1-x)q^\mu q^\nu + g^{\mu\nu}\big(m^2 + x(1-x)q^2\big)\right].
$$

In $d$ dimensions, integrating $(1 - \frac2d)\ell^2/(\ell^2 - \Delta)^2$ gives the same as integrating $\Delta/(\ell^2 - \Delta)^2$. The first term therefore becomes $-g^{\mu\nu}\Delta$, the masses cancel, and

$$
\Pi^{\mu\nu}(q) = (q^2g^{\mu\nu} - q^\mu q^\nu)\,\Pi(q^2), \qquad
\Pi(q^2) = -\frac{2\alpha}{\pi}\int_0^1\dd x\,x(1-x)\left[\frac{1}{\bar\varepsilon} + \ln\frac{\mu^2}{\Delta}\right].
$$

The tensor gives zero when contracted with $q_\mu$, as gauge invariance requires. Between conserved currents, the chain of repeated loops is a geometric series:

$$
\frac{-ig_{\mu\nu}}{q^2}\left(1 + \Pi + \Pi^2 + \cdots\right) = \frac{-ig_{\mu\nu}}{q^2\,[1 - \Pi(q^2)]} .
$$

The pole stays at $q^2 = 0$, so the photon remains massless. Its strength changes, and with it the charge: if $e_0$ is the parameter in the Lagrangian, the force at large distance is governed by $e^2 = e_0^2/(1 - \Pi(0))$. This $e$ is what experiments call the charge. At other momenta, to this order in $\alpha$,

$$
\alpha(q^2) = \frac{\alpha}{1 - \hat\Pi(q^2)}, \qquad \hat\Pi(q^2) = \Pi(q^2) - \Pi(0) = -\frac{2\alpha}{\pi}\int_0^1\dd x\,x(1-x)\ln\frac{m^2}{\Delta} .
$$

The divergence has cancelled. For a scattering process with $q^2 = -Q^2 < 0$, $\hat\Pi$ is positive and has two limits:

$$
\hat\Pi \approx \frac{\alpha}{15\pi}\frac{Q^2}{m^2}\quad(Q \ll m), \qquad \hat\Pi \approx \frac{\alpha}{3\pi}\left(\ln\frac{Q^2}{m^2} - \frac53\right)\quad(Q \gg m) .
$$

The effective coupling grows with $Q$. Pairs in the vacuum screen the charge, as the molecules of a dielectric do, and a short-wavelength probe sees more of the bare value.

## Electron self-energy

Call $-i\Sigma(p)$ the loop (b) without external lines. Chains of it add up to $i/({\not p} - m_0 - \Sigma)$, where $m_0$ is the mass parameter of the Lagrangian. With $\gamma^\mu\gamma_\mu = d$ and $\gamma^\mu{\not k}\gamma_\mu = (2 - d){\not k}$, the same steps give

$$
\Sigma(p) = \frac{\alpha}{2\pi}\int_0^1\dd x\left[(2m - x{\not p})\Big(\frac{1}{\bar\varepsilon} + \ln\frac{\mu^2}{\Delta'}\Big) - m + x{\not p}\right], \qquad \Delta' = (1-x)m^2 - x(1-x)p^2 .
$$

The measured mass is where the propagator has its pole, $m = m_0 + \Sigma$ at ${\not p} = m$. There $\Delta' = (1-x)^2m^2$, and with $\int_0^1(2 - x)\ln(1-x)\,\dd x = -\frac54$,

$$
\delta m = m - m_0 = \frac{3\alpha}{4\pi}\,m\left(\frac{1}{\bar\varepsilon} + \ln\frac{\mu^2}{m^2} + \frac43\right).
$$

Only $m$ is measured. The split into $m_0$ and $\delta m$ depends on the regularization and has no physical meaning. The residue of the pole is no longer 1 but $Z_2$, with $Z_2^{-1} = 1 - \dd\Sigma/\dd{\not p}$ at ${\not p} = m$. By the [LSZ formula](../interactions/lsz-reduction-formula.md), each external electron line carries $\sqrt{Z_2}$.

## Vertex correction and the Ward identity

Diagram (c) replaces $\gamma^\mu$ by a function $\Gamma^\mu(p', p)$. For electrons on shell, Lorentz invariance, parity and current conservation leave two **form factors**, functions of $q^2$ with $q = p' - p$:

$$
\bar u(p')\Gamma^\mu u(p) = \bar u(p')\left[\gamma^\mu F_1(q^2) + \frac{i\sigma^{\mu\nu}q_\nu}{2m}F_2(q^2)\right]u(p), \qquad \sigma^{\mu\nu} = \tfrac i2[\gamma^\mu, \gamma^\nu] .
$$

$F_1(0)$ is the charge in units of $-e$, and $F_2(0)$ is an additional magnetic moment, computed on the page *Anomalous magnetic moment*. The loop integral for $F_2$ converges, while that for $F_1$ diverges. The divergence is linked to the self-energy. From the identity

$$
\frac{1}{{\not p} + {\not q} - m}\,{\not q}\,\frac{1}{{\not p} - m} = \frac{1}{{\not p} - m} - \frac{1}{{\not p} + {\not q} - m} ,
$$

applied inside the loop, attaching a photon of momentum $q$ gives $q_\mu\Gamma^\mu(p + q, p) = {\not q} - \Sigma(p + q) + \Sigma(p)$. This is the **Ward–Takahashi identity**. For $q \to 0$ it becomes $\Gamma^\mu(p, p) = \gamma^\mu - \partial\Sigma/\partial p_\mu$. On shell, the bracket $1 - \dd\Sigma/\dd{\not p}$ is $Z_2^{-1}$, and the two external legs give $(\sqrt{Z_2})^2 = Z_2$. Therefore

$$
Z_2\,Z_2^{-1} = 1 \quad\Longrightarrow\quad F_1(0) = 1 .
$$

The vertex and self-energy divergences cancel, and vacuum polarization alone changes the charge. The correction from the photon propagator is common to all particles. This is why the electron and the muon, whose self-energies differ, keep equal measured charges if their charges in the Lagrangian are equal.

After this subtraction $F_1$ is finite in the ultraviolet, but for $q^2 \ne 0$ it diverges when the virtual photon is very soft. A small photon mass regulates it. The divergence cancels in cross sections that also include the emission of real photons too soft for the detector to see.

## Worked example: the coupling at the Z mass

Take $Q = M_Z = 91.19\unit{GeV}$ and $m = 0.5110\unit{MeV}$. Then $\ln(Q^2/m^2) = 24.18$ and

$$
\hat\Pi = \frac{1}{3\pi\times137.036}\,(24.18 - 1.67) = 0.01743, \qquad \frac{1}{\alpha(Q)} = 137.036\,(1 - 0.01743) = 134.6 .
$$

The muon and tau loops add to it and bring the inverse coupling to $132.7$. Quark loops, which cannot be computed reliably in this way at low momentum, lower it further, to about $129$.

At long distance the effect is tiny. For $Q = 10\unit{keV}$, a few times the inverse Bohr radius of $3.7\unit{keV}$, $\hat\Pi = \alpha Q^2/(15\pi m^2) = 5.9\times10^{-8}$. Transforming $\alpha(q^2)/|\vec q|^2$ to position space gives the potential found by Edwin Uehling in 1935. It exceeds the Coulomb value by $0.70\%$ at $1\unit{fm}$ and by $0.0056\%$ at the reduced Compton wavelength of $386\unit{fm}$.

**The mass shift.** With a cutoff, $\delta m/m \approx \frac{3\alpha}{2\pi}\ln(\Lambda/m)$. For $\Lambda = 1\unit{TeV}$ this is $0.050$, and even for $\Lambda = 1.22\times10^{19}\unit{GeV}$, the Planck energy, only $0.18$. The divergence is logarithmic, much milder than the $\Lambda^2$ of the scalar tadpole.

## Checks

- **Symmetry.** $\delta m$ is proportional to $m$. For $m = 0$ the Lagrangian has a chiral symmetry, which forbids a mass at every order.
- **Dimensions.** $\Pi$, $F_1$ and $F_2$ are pure numbers, and $\Sigma$ is a mass.
- **Decoupling.** For a loop of mass $M \gg Q$, $\hat\Pi \approx \alpha Q^2/(15\pi M^2)$ vanishes: heavy particles do not affect low-energy measurements, once the charge is defined at $Q = 0$.
- **Threshold.** For timelike $q^2 > 4m^2$, $\Delta$ becomes negative for some $x$ and $\hat\Pi$ has an imaginary part. The photon then has enough energy to create a real pair.

## Common mistakes and limits

- **Saying that the loop makes the electron charge infinite.** The measured charge is an input. What diverges is its relation to $e_0$.
- **Regularizing with a plain momentum cutoff.** It breaks the shift of the loop momentum and spoils $q_\mu\Pi^{\mu\nu} = 0$, giving the photon a false mass term of order $\Lambda^2$.
- **Attributing physical meaning to one diagram.** $\Sigma$ and $Z_2$ depend on the gauge. $m$, $\hat\Pi$, $F_1$ and $F_2$ on shell do not.
- **Extrapolating the running for ever.** With the electron loop alone $\alpha(Q)$ would become infinite at $Q \sim 10^{280}\unit{MeV}$. Long before that perturbation theory fails, and QED is part of a larger theory.

## Connections

The external parts of the diagrams follow the rules for [tree-level processes](tree-level-qed-processes.md). The form factor $F_2(0)$ is the subject of *Anomalous magnetic moment*. All three corrections together shift the levels of hydrogen, as derived in *Lamb shift in QED* and described on the page on the [Lamb shift](../../atomic-molecular-optical-physics/one-electron-atoms/lamb-shift.md). The treatment of the infinities is made systematic in *regularization* and *counterterms*, and the growth of $\alpha(Q)$ is the first example of a *beta function*.
