---
id: quantum-field-theory/quantum-electrodynamics/anomalous-magnetic-moment
title: Anomalous magnetic moment
summary: Deviation of the electron's g factor from 2, first computed by Schwinger from the one-loop vertex correction.
prerequisites: [quantum-field-theory/quantum-electrodynamics/one-loop-qed-corrections]
tags: [quantum-field-theory, quantum-electrodynamics, magnetic-moment, g-factor, schwinger-term, muon-g-2]
aliases: [momento magnetico anomalo, momento magnetico anomalo dell'elettrone]
references:
  - title: Anomalous magnetic dipole moment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Anomalous_magnetic_dipole_moment
    license: CC-BY-SA-4.0
    note: "Schwinger's one-loop result of 1948; electroweak and hadronic parts of the muon anomaly; status of the muon experiments up to 2025."
  - title: Measurement of the Positive Muon Anomalous Magnetic Moment to 127 ppb
    author: Muon g-2 Collaboration
    url: https://arxiv.org/abs/2506.03069
    license: CC-BY-4.0
    note: "World average of the muon anomaly, 1.45 T field and 3.1 GeV/c design momentum of the storage ring."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An electron is a small magnet. Its magnetic moment is proportional to its spin, and the *Dirac equation* predicts the constant of proportionality: the number called $g$ should be exactly 2. The measured value is larger by about one part in a thousand. The excess is the **anomalous magnetic moment**. It exists because the electron is never alone: while it interacts with an external magnetic field it can be in the middle of emitting and reabsorbing a photon, and the field then acts on an electron whose momentum and spin have been changed by the recoil. In 1948 Julian Schwinger computed this effect and found $\alpha/2\pi$, one of the first successes of quantum electrodynamics with radiative corrections. This page derives his number.

Natural units $\hbar = c = 1$ and the conventions of the page on [one-loop corrections](one-loop-qed-corrections.md) are used, with ${\not a} = \gamma^\mu a_\mu$. The lepton has charge $q_\ell = -e$, mass $m$ and spin $\vec S$, and $\alpha = e^2/4\pi$.

## Definition

The magnetic moment of a lepton is written

$$
\vec\mu = g\,\frac{q_\ell}{2m}\,\vec S, \qquad a = \frac{g - 2}{2} .
$$

In SI units, $\vec\mu$ is measured in joules per tesla, and its size for an electron is $\frac g2\mu_\text{B}$, with $\mu_\text{B} = e\hbar/2m_\text{e}$ the Bohr magneton. The numbers $g$ and $a$ are dimensionless.

In field theory the coupling of an electron to a weak external field is described by the two form factors of the vertex, with $q = p' - p$ the momentum supplied by the field:

$$
\bar u(p')\Gamma^\mu u(p) = \bar u(p')\left[\gamma^\mu F_1(q^2) + \frac{i\sigma^{\mu\nu}q_\nu}{2m}F_2(q^2)\right]u(p) .
$$

**Which combination is $g$?** The **Gordon identity** rewrites the first term. For spinors that satisfy ${\not p}u(p) = mu(p)$ and $\bar u(p'){\not p}' = m\bar u(p')$,

$$
\bar u(p')\gamma^\mu u(p) = \bar u(p')\left[\frac{(p + p')^\mu}{2m} + \frac{i\sigma^{\mu\nu}q_\nu}{2m}\right]u(p) .
$$

It follows from $\gamma^\mu{\not p} = p^\mu - i\sigma^{\mu\nu}p_\nu$ and ${\not p}'\gamma^\mu = p'^\mu + i\sigma^{\mu\nu}p'_\nu$, added together. The term $(p + p')^\mu$ is the current of a spinless particle. The term with $\sigma^{\mu\nu}$ is the interaction with the spin, and by itself it gives the Dirac value $g = 2$. In the full vertex its coefficient is $F_1 + F_2$. For a static, uniform field $q \to 0$, so

$$
g = 2\,[F_1(0) + F_2(0)] = 2 + 2F_2(0), \qquad a = F_2(0) .
$$

The Ward identity was used here: $F_1(0) = 1$, because the charge is not changed by the vertex.

## Derivation of Schwinger's result

The one-loop vertex, with the internal momenta of the figure, is

$$
\delta\Gamma^\mu = -ie^2\int\frac{\dd^4k}{(2\pi)^4}\,\frac{\gamma^\nu({\not k}' + m)\gamma^\mu({\not k} + m)\gamma_\nu}{(k^2 - m^2)(k'^2 - m^2)(p - k)^2}, \qquad k' = k + q .
$$

![Left: the vertex diagram, with its internal momenta and, in brackets, the Feynman parameter of each internal line. Right: distance between the measured electron anomaly and the QED series cut off after n loops, on a logarithmic scale; it falls from 1.2 times ten to the minus 3 for the Dirac value to 5.1 times ten to the minus 11 after three loops](../../../figures/quantum-field-theory/quantum-electrodynamics/electron-anomaly-by-order.svg)

**Step 1: denominators.** Use the Feynman parameters $x$, $y$, $z$ with $x + y + z = 1$:

$$
\frac{1}{ABC} = \int_0^1\dd x\,\dd y\,\dd z\,\delta(x + y + z - 1)\,\frac{2}{(xA + yB + zC)^3} .
$$

Completing the square with $\ell = k + yq - zp$ turns the bracket into $\ell^2 - \Delta$, where $\Delta = (1-z)^2m^2 - xy\,q^2$.

**Step 2: numerator.** Contracting $\nu$ in four dimensions gives

$$
N^\mu = -2{\not k}\gamma^\mu{\not k}' + 4m(k + k')^\mu - 2m^2\gamma^\mu .
$$

Terms with two powers of $\ell$ produce only $\gamma^\mu$, so they belong to $F_1$. For $F_2$ set $\ell = 0$ and keep terms linear in $q$. The denominator is symmetric in $x$ and $y$, so in these linear terms $y$ can be replaced by its average with $x$, $(1-z)/2$. With $P = p + p'$ and $p = (P - q)/2$ this gives

$$
k \to \tfrac12(zP - q), \qquad k' \to \tfrac12(zP + q) .
$$

Now use the Dirac equation: ${\not P}u(p) = (2m + {\not q})u(p)$ and $\bar u(p'){\not P} = \bar u(p')(2m - {\not q})$. Then $\bar u(p'){\not k} = \bar u(p')[zm - \frac{1+z}{2}{\not q}]$ and ${\not k}'u(p) = [zm + \frac{1+z}{2}{\not q}]u(p)$. Their product, to first order in $q$, contains the commutator $[\gamma^\mu, {\not q}] = -2i\sigma^{\mu\nu}q_\nu$:

$$
-2{\not k}\gamma^\mu{\not k}' \to -2z^2m^2\gamma^\mu + 2z(1+z)\,m\,i\sigma^{\mu\nu}q_\nu .
$$

The second term of $N^\mu$ is $4mzP^\mu$. By the Gordon identity $P^\mu \to 2m\gamma^\mu - i\sigma^{\mu\nu}q_\nu$, so it contributes $-4mz\,i\sigma^{\mu\nu}q_\nu$. The sum of the $\sigma$ terms is

$$
\left[2z(1+z) - 4z\right]m\,i\sigma^{\mu\nu}q_\nu = -4m^2z(1-z)\,\frac{i\sigma^{\mu\nu}q_\nu}{2m} .
$$

**Step 3: integrals.** The momentum integral converges: $\int\frac{\dd^4\ell}{(2\pi)^4}\frac{1}{(\ell^2 - \Delta)^3} = \frac{-i}{32\pi^2\Delta}$. Collecting factors, $-ie^2\cdot2\cdot\frac{-i}{32\pi^2\Delta} = -\frac{\alpha}{4\pi\Delta}$. At $q^2 = 0$, $\Delta = (1-z)^2m^2$, and the integral over $x$ and $y$ at fixed $z$ gives a factor $1 - z$:

$$
F_2(0) = \frac\alpha\pi\int_0^1\dd z\,(1-z)\,\frac{m^2z(1-z)}{(1-z)^2m^2} = \frac\alpha\pi\int_0^1z\,\dd z = \frac{\alpha}{2\pi} .
$$

No divergence appeared, and the mass has cancelled. The result is **the same for the electron, the muon and the tau**.

## Worked example: numbers for the electron

With $\alpha = 1/137.035999$,

$$
a^{(1)} = \frac{\alpha}{2\pi} = 0.00116141, \qquad g = 2.00232282 .
$$

A measurement published in 2023, made with a single electron in a magnetic trap, gives $a_\text{e} = 0.00115965218059(13)$. The one-loop value is too large by $1.76\times10^{-6}$, which is $0.15\%$ of $a_\text{e}$. Two and three loops have the known coefficients

$$
a = \frac12\,\frac\alpha\pi - 0.328479\left(\frac\alpha\pi\right)^2 + 1.181241\left(\frac\alpha\pi\right)^3 + \cdots
$$

The second term is $-1.7723\times10^{-6}$ and brings the sum to $0.0011596374$. The third adds $1.4804\times10^{-8}$, and the difference from experiment falls to $5\times10^{-11}$. The figure shows this convergence. The calculation has been carried to five loops, where small contributions of heavier leptons, hadrons and the weak interaction also count. The comparison is then limited by the value of $\alpha$, because the best direct measurements of it disagree with one another by more than their uncertainties.

**How it is measured.** In a field $B$ the momentum of a slow electron rotates at the cyclotron frequency $eB/m$ and its spin at $\frac g2eB/m$. The difference is $\omega_a = a\,eB/m$, so the anomaly is observed directly, not as a small difference between two large numbers. For $B = 5\unit{T}$ the cyclotron frequency is $140\unit{GHz}$ and $\omega_a/2\pi = 162\unit{MHz}$. The expression for $\omega_a$ also holds at relativistic speed, for motion perpendicular to $\vec B$ without electric field.

## The muon

The muon has the same one-loop term, but $a_\mu = 0.0011659207$ is slightly larger than $a_\text{e}$. Electron loops inside the photon line of the vertex diagram are easier to excite at the muon's mass scale. Unknown particles of large mass $M$ typically contribute in proportion to $m^2/M^2$. The muon is then more sensitive than the electron by $(m_\mu/m_\text{e})^2 = 4.28\times10^4$, and this is why it is studied although it decays.

The final Fermilab result, published in 2025, brought the experimental average to $a_\mu = 1165920715(145)\times10^{-12}$. In the storage ring, of $1.45\unit{T}$, $\omega_a/2\pi = 229\unit{kHz}$: the spin gains one full turn on the momentum every $4.37\unit{\mu s}$. A theoretical compilation of the same year gives $116592033(62)\times10^{-11}$, lower by $38(63)\times10^{-11}$, so the two agree. Its uncertainty comes from hadrons in the photon line. Estimates of this part from lattice calculations and from several sets of electron–positron data have not been fully reconciled.

## Checks

- **Dimensions.** $z(1-z)m^2/\Delta$ is a pure number, and $F_2$ depends on $q^2/m^2$ only.
- **Large momentum transfer.** Keeping $q^2 = -Q^2$, $F_2 = \frac\alpha\pi\int\frac{z(1-z)m^2}{(1-z)^2m^2 + xyQ^2}$, integrated over the parameters, decreases with $Q$: to $0.86$ of its value at $Q = m$ and to $0.09$ at $Q = 10m$. The extra moment is spread over a region of size about $1/m$.
- **Switching off the loop.** For $\alpha \to 0$, $g \to 2$, the Dirac value.

## Common mistakes and limits

- **Adding a term to the Lagrangian to fit $g$.** A coupling $\bar\psi\sigma^{\mu\nu}\psi F_{\mu\nu}$ has a coefficient of dimension $1/\text{mass}$ and would spoil renormalizability. In QED $a$ is a prediction, not a parameter.
- **Calling every deviation from 2 a radiative correction.** The proton has $g = 5.586$ because it is made of quarks, not because of photon loops.
- **Confusing $a$ with the change of $g$ in atoms.** An electron bound in an atom has a slightly different effective $g$ from binding effects.
- **Reading $\alpha/2\pi$ as exact.** It is the first term of a series, and its value also depends on the measured $\alpha$.

## Connections

The calculation completes the vertex part of the [one-loop corrections](one-loop-qed-corrections.md). The anomaly shifts atomic levels, a contribution included in *Lamb shift in QED*, and enters precise descriptions of the [Zeeman effect](../../atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect.md) and of [hyperfine structure](../../atomic-molecular-optical-physics/one-electron-atoms/hyperfine-structure.md). The argument about heavy particles is developed on the page *Effective field theories*.
