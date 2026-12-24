---
id: quantum-field-theory/electroweak-theory/electroweak-renormalization
title: Electroweak renormalization
summary: Renormalization of the Glashow-Weinberg-Salam theory and its relations among masses and couplings.
prerequisites: [quantum-field-theory/electroweak-theory/higgs-mechanism, quantum-field-theory/renormalization/renormalizability]
tags: [quantum-field-theory, electroweak-theory, renormalization, radiative-corrections, rho-parameter]
aliases: [rinormalizzazione elettrodebole, correzioni radiative elettrodeboli]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Checked the gauge-boson propagator in a general R-xi gauge and the two large classes of corrections, running coupling and squared top mass."
  - title: The Higgs boson through the lens of electroweak precision data
    author: Y. Fischer, J. Haller, A. Hoecker, R. Kogler, F. Labe, K. Mönig, D. Schwarz, J. Stelzer
    url: https://arxiv.org/abs/2607.09861
    license: CC-BY-4.0
    note: "Source of the measured and predicted W mass, the Z and top masses, the hadronic part of the running coupling and the effective mixing angle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The electroweak theory of Sheldon Glashow, Steven Weinberg and Abdus Salam has very few parameters in its gauge sector: two couplings and the vacuum value of the scalar field. From them follow the electric charge, the strength of the weak force at low energy, the masses of the $W$ and the $Z$, and the coupling of the $Z$ to every fermion. More quantities than parameters means that the quantities are related. **Electroweak renormalization** is the work of computing loop corrections in this theory. It shows that the infinite parts can be absorbed in the parameters, while the relations among measured quantities receive finite corrections that can be calculated. Those corrections depend on particles too heavy to be produced in the process.

Natural units $\hbar = c = 1$ are used, with the notation of the page on the [Higgs mechanism](higgs-mechanism.md).

## The idea in words

In QED the loops shift the relation between the charge in the Lagrangian and the measured charge. Once the measured charge is used, the infinities are gone. Here the same step is taken with three measured numbers. They fix $g$, $g'$ and $v$ including their infinite parts. Every further quantity is then a prediction, and its loop corrections must come out finite, because no free parameter is left to absorb an infinity.

The mass of the $W$ is the standard example. At lowest order it follows from the fine-structure constant, the Fermi constant and the mass of the $Z$. The result misses the measured value by $0.6\unit{GeV}$, more than seventy times the experimental error. The loops repair the disagreement.

## Why the theory is renormalizable

A massive vector field seems a poor start. In the unitary gauge its propagator contains $k_\mu k_\nu/M^2$, which does not fall at large momentum $k$, and by power counting the divergences grow with each order. The page on [renormalizability](../renormalization/renormalizability.md) explains that such a theory would need infinitely many counterterms.

The [Higgs mechanism](higgs-mechanism.md) allows other gauges, in which the Goldstone fields are kept. In the family called $R_\xi$, labelled by a number $\xi$, the propagator is

$$
\frac{-i}{k^2 - M^2}\left[g_{\mu\nu} - (1 - \xi)\frac{k_\mu k_\nu}{k^2 - \xi M^2}\right].
$$

For finite $\xi$ it falls as $1/k^2$, like that of a photon, and all couplings have non-negative mass dimension. The [power counting](../renormalization/renormalizability.md) of that page then allows only a finite number of divergent structures. The unitary gauge is the limit $\xi \to \infty$. Physical amplitudes do not depend on $\xi$, so the good behaviour of one gauge and the absence of unphysical particles in the other hold together. Gerard 't Hooft and Martinus Veltman established this at the beginning of the 1970s.

**What the counterterms are.** At momenta far above $v$ the vacuum value is negligible, so the divergences are those of the symmetric theory. They have the form of the terms already in the symmetric Lagrangian. For the gauge and scalar sector it is enough to renormalize $g$, $g'$, $\mu^2$, $\lambda$ and the normalization of the fields. No separate counterterm for $M_W$, $M_Z$ or the photon mass is allowed. One further condition concerns the fermions: their triangle diagrams must not spoil the gauge symmetry. The contributions of quarks and leptons cancel within each generation, as discussed under *chiral anomalies*.

## Precise statement

Take three precisely measured inputs: $\alpha = 1/137.036$, $G_F = 1.16638\times10^{-5}\unit{GeV^{-2}}$ from muon decay, and $M_Z = 91.188\unit{GeV}$. Define the mixing angle through the measured masses,

$$
s_W^2 = 1 - \frac{M_W^2}{M_Z^2} , \qquad c_W^2 = \frac{M_W^2}{M_Z^2} .
$$

This is the **on-shell** definition. Then to all orders one can write

$$
M_W^2\,s_W^2 = \frac{\pi\alpha}{\sqrt2\,G_F}\,\frac{1}{1 - \Delta r} ,
$$

where the pure number $\Delta r$ collects the loop corrections. It is finite and depends on all masses of the theory. At one loop

$$
\Delta r = \Delta\alpha - \frac{c_W^2}{s_W^2}\,\Delta\rho + \Delta r_\text{rem} .
$$

Here $\Delta\alpha$ is the growth of the electric coupling between zero momentum and $M_Z$, $\Delta\rho$ measures how much heavy particles spoil the relation $M_W = M_Z\cos\theta_W$, and $\Delta r_\text{rem}$ is a smaller remainder.

## Derivation

**Lowest order.** The exchange of a $W$ gives $G_F/\sqrt2 = g^2/(8M_W^2)$. With $g = e/\sin\theta_W$ and $e^2 = 4\pi\alpha$,

$$
M_W^2\sin^2\theta_W = \frac{\pi\alpha}{\sqrt2\,G_F} = (37.28\unit{GeV})^2 .
$$

**Running charge.** The electric charge that enters at the scale of the $W$ is not that of a slow electron. Loops of charged fermions screen it, as computed for [one-loop QED](../quantum-electrodynamics/one-loop-qed-corrections.md), so $\alpha$ is replaced by $\alpha/(1 - \Delta\alpha)$. The leptons contribute $0.0315$. The five lighter quarks contribute $0.0276$, taken from measured rates of $e^+e^- \to$ hadrons, because perturbation theory fails at low momentum. The total is $\Delta\alpha = 0.0591$.

**Unequal masses in a doublet.** The top and bottom quarks form a doublet with very different masses. A $W$ turns into a $t\bar b$ pair, the neutral $W^3$ into $t\bar t$ or $b\bar b$. Consider these loops at zero momentum. For a pair of masses $m_1$, $m_2$ and a left-chiral coupling $c$ at each vertex, the trace with projectors keeps only the terms with two loop momenta $\gamma^\mu k_\mu$. After rotation to Euclidean momentum $k$, the shift of the squared boson mass is

$$
\delta M^2 = -N_c\,c^2\int\frac{\dd^4k}{(2\pi)^4}\,\frac{k^2}{(k^2 + m_1^2)(k^2 + m_2^2)} ,
$$

with $N_c = 3$ colours. The vertices are $g/2$ times Pauli matrices. For $W^1$ the pairs $t\bar b$ and $b\bar t$ contribute, for $W^3$ the pairs $t\bar t$ and $b\bar b$. Each integral diverges, but the difference is

$$
\delta M^2_{11} - \delta M^2_{33} = \frac{g^2N_c}{4}\int\frac{\dd^4k}{(2\pi)^4}\,k^2\left(\frac{1}{k^2 + m_t^2} - \frac{1}{k^2 + m_b^2}\right)^2 ,
$$

which converges. The photon stays massless, so at zero momentum the $Z$ receives its shift through $W^3$ alone. Dividing by $g^2v^2/4$ gives the correction to $M_W^2/(M_Z^2\cos^2\theta_W)$. For $m_b \to 0$ the integral is $m_t^2/(16\pi^2)$, and

$$
\Delta\rho = \frac{3m_t^2}{16\pi^2v^2} = \frac{3G_Fm_t^2}{8\sqrt2\,\pi^2} .
$$

**Putting the two together.** Let $\bar s^2$ and $\bar c^2$ belong to the angle that appears in the couplings. Then $M_W^2 = (1 + \Delta\rho)\,\bar c^2M_Z^2$, hence $s_W^2 = \bar s^2 - \bar c^2\Delta\rho$. The lowest-order relation with the running charge reads $M_W^2\bar s^2 = \pi\alpha(1 + \Delta\alpha)/(\sqrt2\,G_F)$. Replacing $\bar s^2$ by $s_W^2$ multiplies the right side by $1 - (c_W^2/s_W^2)\Delta\rho$, which is the formula for $\Delta r$ above.

![Left: the loops behind the rho correction; a W turning into a top and a bottom quark, and a neutral W3 turning into pairs of equal quarks. Right: predicted W mass in steps, 80.94 GeV at lowest order, 79.97 after the running of the charge, 80.50 after the top-bottom loops, 80.356 with all known corrections, next to the measured 80.3625 plus or minus 0.0077 GeV shown as a vertical band](../../../figures/quantum-field-theory/electroweak-theory/w-mass-loop-by-loop.svg)

## Worked example: the W mass in steps

Solving $M_W^2(1 - M_W^2/M_Z^2) = (37.28\unit{GeV})^2$ for the larger root gives $\sin^2\theta_W = 0.2121$ and $M_W = 80.94\unit{GeV}$.

1. **Running charge.** Replace $\alpha$ by $1/128.94$. The angle becomes $0.2310$ and $M_W = 79.97\unit{GeV}$.
2. **Top and bottom.** With $m_t = 172.5\unit{GeV}$, $\Delta\rho = 0.00932$. Solving again with $M_W^2 = (1 + \Delta\rho)\bar c^2M_Z^2$ gives $M_W = 80.50\unit{GeV}$.
3. **Everything else.** The remaining one-loop terms, gluon exchange inside the quark loops and higher orders lower the value. The complete calculation gives $80.356 \pm 0.006\unit{GeV}$.

The measured mass is $80.3625 \pm 0.0077\unit{GeV}$. Seen in the other direction, the data require $\Delta r = 0.0364$. The two leading terms give $0.0591 - 3.48\times0.00932 = 0.0267$, so the remainder is about $0.010$.

**Two mixing angles.** The measured masses give $s_W^2 = 0.2233$, while the couplings of the $Z$ to leptons give an effective value of $0.2315$. The difference is not a contradiction. By the formula above the two definitions should differ by about $c_W^2\Delta\rho = 0.0072$, most of the observed $0.0082$.

## Heavy particles that do not disappear

In QED the effect of a heavy particle of mass $M$ at low energy falls as $1/M^2$. Here $\Delta\rho$ *grows* as $m_t^2$. The reason is that a fermion mass is a coupling times $v$. A heavier top at fixed $v$ means a stronger coupling to the Higgs field, not a more remote particle. A heavy particle whose mass does not come from $v$ does decouple.

The Higgs boson also enters. Its one-loop effect grows only as $\ln m_h$, which made the indirect determination of its mass much less precise than that of the top quark.

## Checks

- **Finiteness by symmetry.** The simplest gauge-invariant term that would change $\Delta\rho$ is $|\phi^\dagger D_\mu\phi|^2$. It has dimension 6, and the renormalizable Lagrangian does not contain it. There is no counterterm for $\Delta\rho$, so the loop integral had to converge.
- **Equal masses.** For $m_t = m_b$ the integrand vanishes and $\Delta\rho = 0$: a doublet with equal masses respects the symmetry that rotates $W^1$, $W^2$ and $W^3$.
- **Bottom mass.** With $m_b = 4.18\unit{GeV}$ the full integral is $0.8\%$ smaller than for $m_b = 0$.
- **Dimensions.** $G_Fm_t^2$ is a pure number.

## Common mistakes and limits

- **Comparing mixing angles from different definitions.** A value of $\sin^2\theta_W$ has a meaning at the percent level only with its definition. The masses, the couplings of the $Z$ and the $\overline{\text{MS}}$ scheme give different numbers.
- **Using $\alpha = 1/137$ at high energy.** This single choice shifts the predicted $M_W$ by about $1\unit{GeV}$.
- **Counting $M_W$ as a free parameter.** After $\alpha$, $G_F$ and $M_Z$ are fixed, $M_W$ depends on the masses of the top quark and the Higgs boson and on the strong coupling, through loops.
- **Reading the steps as separate physical effects.** The division into $\Delta\alpha$, $\Delta\rho$ and a remainder is convenient, but only the total is measured.
- **Zero momentum.** The formula for $\Delta\rho$ keeps the leading power of $m_t^2$. Terms with $M_Z^2/m_t^2$ belong to the remainder.

## Connections

The page combines the masses of the [Higgs mechanism](higgs-mechanism.md) with the power counting of [renormalizability](../renormalization/renormalizability.md). The dependence of $g$ and $g'$ on the energy scale is described by *beta functions* and extended to very high energy in *grand unification*. The comparison of many observables with the predicted corrections is the subject of *precision tests of the Standard Model*.
