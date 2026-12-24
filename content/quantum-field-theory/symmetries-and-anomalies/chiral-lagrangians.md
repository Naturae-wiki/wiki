---
id: quantum-field-theory/symmetries-and-anomalies/chiral-lagrangians
title: Chiral Lagrangians
summary: Effective theory of pions and other Goldstone bosons of chiral symmetry breaking, organized by momentum expansion.
prerequisites: [quantum-field-theory/symmetries-and-anomalies/effective-field-theories, quantum-field-theory/quantum-chromodynamics/chiral-symmetry]
tags: [quantum-field-theory, chiral-lagrangian, chiral-perturbation-theory, pions, effective-field-theory]
aliases: [lagrangiane chirali, lagrangiana chirale, teoria chirale delle perturbazioni]
references:
  - title: "Strong CP and the QCD Axion: Lecture Notes via Effective Field Theory"
    author: F. Sannino
    url: https://arxiv.org/abs/2601.19735
    license: CC-BY-4.0
    note: "Section 3: coset space, transformation of U, leading Lagrangian with the constant B, relation between pion mass, quark masses and condensate."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At energies of a few hundred MeV quantum chromodynamics cannot be expanded in its coupling, which is large there. Quarks and gluons are not even the particles that are observed. Yet the scattering of slow pions can be predicted to a few per cent, starting from a Lagrangian that fits on one line. The reason is that pions are Goldstone bosons, and symmetry fixes how Goldstone bosons interact at low energy. A **chiral Lagrangian** is the [effective field theory](effective-field-theories.md) that expresses this. The picture to keep in mind is a ball resting in a circular valley. A slow motion along the valley can be described by the shape of the valley floor alone, without knowing what the hills are made of. Pion fields are the coordinates along the valley, and the hills are all the heavier hadrons.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used.

## The field

With two massless quarks QCD is unchanged when the left-handed and right-handed doublets $q_L$ and $q_R$ are rotated separately, $q_L \to Lq_L$ and $q_R \to Rq_R$, with $L$ and $R$ two matrices of SU(2), called $U_L$ and $U_R$ on the page on chiral symmetry. This is the [chiral symmetry](../quantum-chromodynamics/chiral-symmetry.md) SU(2)$_L\times$SU(2)$_R$. The vacuum contains a quark condensate, the mean value of $\bar q_Rq_L + \bar q_Lq_R$, which stays unchanged only for $L = R$. Three of the six generators are broken, and there are three pions $\pi^a$, $a = 1, 2, 3$.

The possible vacua correspond to a matrix $U$ of SU(2) that gives the relative orientation of the two rotations. The pion field is a slow variation of this orientation in spacetime. Under the symmetry

$$
U \to LUR^\dagger, \qquad U = \exp\left(\frac{i\tau^a\pi^a}{F}\right) = \mathbb 1 + \frac{i\tau^a\pi^a}{F} + \cdots ,
$$

where $\tau^a$ are the Pauli matrices and $F$ is a constant with the dimension of a mass. The vacuum is $U = \mathbb 1$. Under $L = R$ the three pions rotate as a vector of isospin. Under the broken rotations they are shifted, to lowest order in the fields, by a constant, as Goldstone fields must be. The axial rotation by the angle $\varphi$ of the chiral symmetry page has $L = R^\dagger = e^{-i\varphi\tau^3/2}$ and turns the vacuum into $U = e^{-i\varphi\tau^3}$, that is $\pi^3 = -F\varphi$. That page writes $\pi^0 = +f\varphi$ with $f = F$: the sign of the pion field is a convention and does not affect any result here.

## The Lagrangian of lowest order

**Statement.** The most general Lagrangian with two derivatives, or one power of the quark masses, is

$$
\mathcal L_2 = \frac{F^2}{4}\operatorname{Tr}\left(\partial_\mu U\,\partial^\mu U^\dagger\right) + \frac{F^2B}{2}\operatorname{Tr}\left[M(U + U^\dagger)\right], \qquad M = \begin{pmatrix}m_u&0\\0&m_d\end{pmatrix} ,
$$

when electromagnetism is left out. $F$ and $B$ have the dimension of a mass. They must be measured, or computed on a lattice. The first is $F \approx 92.1\unit{MeV}$, the pion decay constant found from $\pi^+ \to \mu^+\nu$, up to corrections of higher order.

**Derivation.** Without derivatives the invariants of $U \to LUR^\dagger$ are built from $U^\dagger U = \mathbb 1$ and $\det U = 1$, so they are constants. This is why, for massless quarks, interactions vanish at zero momentum. Lorentz invariance requires an even number of derivatives. With two, $\operatorname{Tr}(\partial_\mu U\partial^\mu U^\dagger)$ is invariant, and other combinations either equal it, up to total derivatives, or vanish, such as $[\operatorname{Tr}(U^\dagger\partial_\mu U)]^2$.

The quark mass term $-\bar q_LMq_R + \text{h.c.}$ breaks the symmetry in a known way. It would be invariant if $M$ transformed as $M \to LMR^\dagger$. The effective Lagrangian must have the same property. The invariant linear in $M$ is $\operatorname{Tr}(MU^\dagger + UM^\dagger)$, up to a constant factor, which conservation of parity makes real. Inserting the real $M$ gives the second term.

**The pion mass.** Expanding to second order in $\pi^a$, with $\operatorname{Tr}(\tau^a\tau^b) = 2\delta^{ab}$,

$$
\mathcal L_2 = \tfrac12\partial_\mu\pi^a\,\partial^\mu\pi^a - \tfrac12B(m_u + m_d)\,\pi^a\pi^a + \text{const} + O(\pi^4) .
$$

The factor $F^2/4$ was chosen to give the first term its standard form. So

$$
m_\pi^2 = B\,(m_u + m_d) .
$$

The squared mass is proportional to the quark masses. The energy density of the vacuum is $-F^2B(m_u + m_d)$ plus a constant. Its derivative with respect to $m_u$ is the condensate $\langle\bar uu\rangle = -F^2B$, and hence $F^2m_\pi^2 = -(m_u + m_d)\langle\bar uu\rangle$. This is the Gell-Mann–Oakes–Renner relation, with $F^2B = \Sigma$ in the notation of the chiral symmetry page.

## Power counting

A quark mass counts as two powers of momentum $p$, because $m_\pi^2 \propto m_q$. Take a diagram with $L$ loops, $I$ internal lines and $N_d$ vertices of order $p^d$. Each loop integral brings $p^4$ and each propagator $p^{-2}$. With $L = I - \sum_dN_d + 1$ the total power is

$$
D = 4L - 2I + \sum_dN_d\,d = 2 + 2L + \sum_dN_d\,(d - 2) .
$$

No term is negative. At order $p^2$ only tree diagrams of $\mathcal L_2$ contribute. At order $p^4$ there are one-loop diagrams of $\mathcal L_2$ and trees with one vertex of $\mathcal L_4$, whose constants also absorb the divergences of the loops. This scheme, due to Steven Weinberg (1979) and developed by Jürg Gasser and Heinrich Leutwyler, is called **chiral perturbation theory**.

Each loop brings a factor $1/(4\pi F)^2$. The expansion parameter is of order $(p/4\pi F)^2$ with $4\pi F = 1157\unit{MeV}$, or $p^2/m_\rho^2$, where $m_\rho = 775\unit{MeV}$ is the mass of the $\rho$, a prominent resonance that the theory leaves out.

![Left: masses of the Goldstone bosons, solid lines, compared with the rho meson and the nucleons, dashed, and with the loop scale 4 pi F, dotted. Right: lowest-order S-wave amplitudes for pion-pion scattering against energy; the one with isospin 0, solid, passes the limit one half near 470 MeV, the one with isospin 2, dashed, is negative; the markers at threshold are the values obtained with higher orders](../../../figures/quantum-field-theory/symmetries-and-anomalies/chiral-expansion-scales.svg)

## Worked example 1: pion–pion scattering

**Interaction.** Any choice of coordinates on SU(2) gives the same scattering amplitudes. A convenient one is $U = \sigma + i\tau^a\pi^a/F$ with $\sigma = \sqrt{1 - \pi^2/F^2}$ and $\pi^2 = \pi^a\pi^a$. Then

$$
\mathcal L_2 = \tfrac12\partial_\mu\pi^a\partial^\mu\pi^a + \frac{(\pi^a\partial_\mu\pi^a)^2}{2(F^2 - \pi^2)} + F^2m_\pi^2\sqrt{1 - \frac{\pi^2}{F^2}} ,
$$

and the terms with four pions are

$$
\mathcal L_{4\pi} = \frac{1}{8F^2}\,\partial_\mu(\pi^2)\,\partial^\mu(\pi^2) - \frac{m_\pi^2}{8F^2}\,(\pi^2)^2 .
$$

**Amplitude.** Consider the part in which the two incoming pions have equal index and form one factor $\pi^2$. The derivatives give $s$, the square of the total energy. There are 8 ways to assign the pions, which cancel the $1/8$. For $\pi^a\pi^b \to \pi^c\pi^d$ the three pairings give

$$
\mathcal M = A(s)\,\delta^{ab}\delta^{cd} + A(t)\,\delta^{ac}\delta^{bd} + A(u)\,\delta^{ad}\delta^{bc}, \qquad A(s) = \frac{s - m_\pi^2}{F^2} ,
$$

where $t$ and $u$ are the squared momentum transfers. No free constant is left: $F$ comes from pion decay.

**Threshold.** For total isospin 0 and 2 the combinations are $3A(s) + A(t) + A(u)$ and $A(t) + A(u)$. At rest $s = 4m_\pi^2$ and $t = u = 0$, which gives $7m_\pi^2/F^2$ and $-2m_\pi^2/F^2$. The **scattering lengths** in units of $1/m_\pi$ are these numbers divided by $32\pi$. With $m_\pi = 139.57\unit{MeV}$,

$$
a_0 = \frac{7m_\pi^2}{32\pi F^2} = 0.160, \qquad a_2 = -\frac{m_\pi^2}{16\pi F^2} = -0.0457 .
$$

Including the next two orders and further experimental input, Colangelo, Gasser and Leutwyler obtained $a_0 = 0.220 \pm 0.005$ and $a_2 = -0.0444 \pm 0.0010$. The experiment NA48/2 at CERN measured the difference $a_0 - a_2 = 0.257$, with a statistical error of $0.005$, from kaon decays. The lowest order gives $0.206$ and the full calculation $0.264$. The corrections to $a_0$ are larger than $(m_\pi/4\pi F)^2 = 0.015$ suggests, because pions of isospin 0 attract each other strongly and the loops contain large logarithms.

**Limit.** The isospin-0 amplitude with zero angular momentum is $(2s - m_\pi^2)/32\pi F^2$. Conservation of probability limits its real part to $\frac12$ at energies where the pion mass is negligible, and to somewhat more near threshold. The value $\frac12$ is reached at $\sqrt s = 472\unit{MeV}$. The lowest order alone cannot be trusted near that energy.

## Worked example 2: kaons and eta

With three light quarks $U$ is an SU(3) matrix, and there are eight Goldstone bosons. If $\hat m$ is the mean of $m_u$ and $m_d$ and $m_s$ the strange mass, the same expansion gives

$$
m_\pi^2 = 2B\hat m, \qquad m_K^2 = B(\hat m + m_s), \qquad m_\eta^2 = \tfrac23B(\hat m + 2m_s) .
$$

Eliminating the unknowns leaves the **Gell-Mann–Okubo relation** $4m_K^2 = 3m_\eta^2 + m_\pi^2$. With $m_K = 495.6\unit{MeV}$ and $m_\pi = 138.0\unit{MeV}$, averages over charges, it predicts $m_\eta = 566.7\unit{MeV}$. The measured value is $547.9\unit{MeV}$, lower by $3.3\%$. The ratio of quark masses follows as $m_s/\hat m = 2m_K^2/m_\pi^2 - 1 = 24.8$. The product $Bm_q$ is all that appears, so $\mathcal L_2$ determines ratios of quark masses and not their values.

## Checks

- **Dimensions.** $U$ is a number, so $F^2(\partial U)^2$ has dimension 4, as has $F^2Bm_q$. $A(s)$ is dimensionless.
- **Soft pions.** For massless quarks $A(s) = s/F^2$ vanishes at zero momentum.
- **Another symmetry.** With one Goldstone boson all indices are equal, and for massless particles the amplitude is $(s + t + u)/F^2 = 0$. This explains why on the page *Goldstone theorem* the amplitude began with the fourth power of the energy.

## Common mistakes and limits

- **Taking the pion field in $U$ for a unique object.** Other coordinates change the vertices but not the amplitudes on the mass shell.
- **Calling it a model.** The form follows from symmetry alone. Details of QCD enter through the constants.
- **Using it for three flavours as confidently as for two.** The parameter $(m_K/4\pi F)^2 = 0.18$ is over ten times that of the pions.
- **Going above about $500\unit{MeV}$.** The $\rho$ and other resonances are not in the theory and cannot appear at any finite order.
- **Expecting it to be complete.** $\mathcal L_2$ has a symmetry $\pi \to -\pi$ that QCD lacks. It forbids $\pi^0 \to \gamma\gamma$ even when photons are included. A separate term of order $p^4$, fixed by the *chiral anomaly*, is needed.

## Connections

The page applies the method of [effective field theories](effective-field-theories.md) to [chiral symmetry](../quantum-chromodynamics/chiral-symmetry.md). *Lattice QCD* uses the formulas to extrapolate in the quark masses. With nucleons added, the same expansion organizes *three-nucleon forces* in nuclear physics. The formula for $\operatorname{Tr}(\partial U\partial U^\dagger)$ also describes the Goldstone fields that become the longitudinal $W$ and $Z$ in the *Higgs mechanism*.
