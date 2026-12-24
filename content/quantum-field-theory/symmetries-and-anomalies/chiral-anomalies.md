---
id: quantum-field-theory/symmetries-and-anomalies/chiral-anomalies
title: Chiral anomalies
summary: Classical symmetries that fail at the quantum level, such as axial current conservation in the presence of gauge fields.
prerequisites: [quantum-field-theory/quantum-chromodynamics/chiral-symmetry, quantum-field-theory/functional-integral/grassmann-variables]
tags: [quantum-field-theory, chiral-anomaly, axial-current, pion-decay, fujikawa-method]
aliases: [anomalie chirali, anomalia assiale, anomalia di Adler-Bell-Jackiw]
references:
  - title: "Strong CP and the QCD Axion: Lecture Notes via Effective Field Theory"
    author: F. Sannino
    url: https://arxiv.org/abs/2601.19735
    license: CC-BY-4.0
    note: "Sections 1 and 2: singlet axial identity with quark masses, Jacobian of the measure, heavy eta-prime; reference list for the papers of 1969 and 1979."
  - title: New contribution to the anomalous π0→γγ decay in SU(2) chiral perturbation theory
    author: Z.-Y. Lu, S.-P. Wang, Q. Lu
    url: https://arxiv.org/abs/2507.18468
    license: CC-BY-SA-4.0
    note: "Lowest-order width of the neutral pion, 7.763 eV, and the PrimEx-II measurement, 7.802 with error 0.117 eV."
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 11: anomalous gauge currents and the cancellation between quarks and leptons."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A massless fermion is either right-handed or left-handed, and in the classical theory the two kinds never mix. The number of right-handed particles minus the number of left-handed ones should then be constant. In the quantum theory it is not. Parallel electric and magnetic fields turn left-handed particles into right-handed ones, at a rate that does not depend on any detail. A symmetry of the classical equations that does not survive quantization is called an **anomaly**, and this one is the **chiral anomaly**. The picture to keep in mind is a bathtub without a bottom. The vacuum is a sea of filled states that goes down without end. When a force pushes the whole sea up by one step, one more particle appears at the surface, although nobody added a particle anywhere.

The effect was identified in 1969 by Stephen Adler and by John Bell and Roman Jackiw, who were studying the decay of the neutral pion into two photons. In 1979 Kazuo Fujikawa traced it to the measure of the path integral.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used.

## Statement

Take a Dirac field of charge $q$ and mass $m$ with $\mathcal L = \bar\psi(i\gamma^\mu D_\mu - m)\psi$ and $D_\mu = \partial_\mu + iqA_\mu$. The matrix $\gamma^5 = i\gamma^0\gamma^1\gamma^2\gamma^3$ anticommutes with all $\gamma^\mu$ and has the value $+1$ on right-handed and $-1$ on left-handed fields. The **axial current** is

$$
j_5^\mu = \bar\psi\gamma^\mu\gamma^5\psi ,
$$

and for $m = 0$ its charge is $N_R - N_L$. Here $N_R$ and $N_L$ count particles minus antiparticles in the right-handed and left-handed fields. The classical field equations give $\partial_\mu j_5^\mu = 2im\,\bar\psi\gamma^5\psi$. The quantum theory gives

$$
\partial_\mu j_5^\mu = 2im\,\bar\psi\gamma^5\psi + \frac{q^2}{2\pi^2}\,\vec E\cdot\vec B .
$$

The electric and magnetic fields $\vec E$ and $\vec B$ are in Heaviside–Lorentz units, with $q^2/4\pi = \alpha$ for the elementary charge. In covariant form $\vec E\cdot\vec B$ is proportional to $\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}$, with a sign that depends on the convention for $\epsilon^{0123}$. The vector current $\bar\psi\gamma^\mu\psi$, to which the photon couples, remains conserved.

## The anomaly seen as a flow of levels

Put a massless fermion with $q > 0$ in a uniform field $\vec B$ along $z$. Its motion across the field is quantized into Landau levels, with energies $\pm\sqrt{p^2 + 2n|q|B}$, where $p$ is the momentum along $z$ and $n = 0, 1, 2, \dots$ In the lowest level, $n = 0$, the magnetic moment is parallel to the field, so for $q > 0$ the spin points along $+z$. A right-handed state has its spin along its velocity, hence $E = +p$. A left-handed one has $E = -p$. Each lowest level holds $|q|B/2\pi$ states per unit area.

In the vacuum all states with $E < 0$ are filled. Now switch on $\vec E$ along $z$. Every momentum grows as $\dd p/\dd t = qE$. On the right-handed branch the filled states move up through zero energy, and on the left-handed branch they move down, as in the figure. The number of states per unit length and momentum is $1/2\pi$, so

$$
\frac{\dd n_R}{\dd t} = \frac{qB}{2\pi}\cdot\frac{qE}{2\pi} = \frac{q^2}{4\pi^2}EB, \qquad \frac{\dd n_L}{\dd t} = -\frac{q^2}{4\pi^2}EB .
$$

The difference grows at the rate $q^2EB/2\pi^2$, as stated, and the sum is constant. The levels with $n \ge 1$ have a gap. A slow field moves their states along the branch without emptying or filling any.

![Energy against momentum along the field for massless fermions in a magnetic field. Left: before the electric pulse all states below zero are filled, circles on the right-handed branch and squares on the left-handed one. Right: after the pulse every momentum has moved by the same amount; three right-handed states above zero are filled and three left-handed states below zero are empty, open squares](../../../figures/quantum-field-theory/symmetries-and-anomalies/spectral-flow.svg)

## Derivation from the path integral

The [Grassmann variables](../functional-integral/grassmann-variables.md) page showed that a change of variables $\theta = c\,\theta'$ multiplies the measure by the inverse of the usual Jacobian. This is the point where the classical argument fails.

**1. The change of variables.** Put $\psi \to (1 + i\alpha(x)\gamma^5)\psi$ and $\bar\psi \to \bar\psi(1 + i\alpha(x)\gamma^5)$ with $\alpha$ small. The action changes by

$$
\delta S = \int\dd^4x\,\left[-(\partial_\mu\alpha)\,j_5^\mu - 2im\alpha\,\bar\psi\gamma^5\psi\right] = \int\dd^4x\;\alpha\left[\partial_\mu j_5^\mu - 2im\,\bar\psi\gamma^5\psi\right].
$$

**2. The measure.** Each of $\mathcal D\psi$ and $\mathcal D\bar\psi$ gives $\det(1 + i\alpha\gamma^5)^{-1}$. With $\det(1 + X) \approx e^{\operatorname{Tr}X}$ the product of the two is

$$
\exp\left(-2i\int\dd^4x\,\alpha(x)\,\mathcal A(x)\right), \qquad \mathcal A(x) = \operatorname{Tr}\left[\gamma^5\,\delta^4(x - x)\right].
$$

A change of integration variables cannot alter the integral, so $\partial_\mu j_5^\mu = 2im\,\bar\psi\gamma^5\psi + 2\mathcal A$.

**3. Regularization.** $\mathcal A$ is zero times infinity: the trace of $\gamma^5$ vanishes and $\delta^4(0)$ diverges. It gets a value when states of large momentum are cut off. To respect gauge invariance the cutoff must use the covariant derivative. With $\not D = \gamma^\mu D_\mu$ and $\Lambda$ a large mass,

$$
\mathcal A = \lim_{\Lambda\to\infty}\operatorname{Tr}\,\gamma^5\langle x|\,e^{(i\not D)^2/\Lambda^2}|x\rangle .
$$

**4. The square.** From $\gamma^\mu\gamma^\nu = \eta^{\mu\nu} + \frac12[\gamma^\mu, \gamma^\nu]$ and $[D_\mu, D_\nu] = iqF_{\mu\nu}$,

$$
(i\not D)^2 = -D^2 - \tfrac{iq}{4}[\gamma^\mu, \gamma^\nu]F_{\mu\nu} = -D^2 + q\,\vec\Sigma\cdot\vec B - iq\gamma^5\,\vec\Sigma\cdot\vec E ,
$$

where $\vec\Sigma$ are the $4\times4$ spin matrices, with a Pauli matrix in each diagonal block.

**5. The trace.** Expand the exponential in the fields. The terms of order zero and one vanish, because $\operatorname{Tr}\gamma^5 = \operatorname{Tr}(\gamma^5\vec\Sigma) = \operatorname{Tr}\vec\Sigma = 0$. The term of order two contains $-iq^2\gamma^5\{\vec\Sigma\cdot\vec B, \vec\Sigma\cdot\vec E\} = -2iq^2\gamma^5\,\vec E\cdot\vec B$. With the factor $\frac12$ of the exponential and $\operatorname{Tr}(\gamma^5)^2 = 4$, it gives $-4iq^2\,\vec E\cdot\vec B/\Lambda^4$.

**6. The momentum integral.** At this order $-D^2$ can be replaced by $-\partial^2$, which is $k^2$ on a plane wave. Rotating $k^0 = ik_4$,

$$
\int\frac{\dd^4k}{(2\pi)^4}\,e^{k^2/\Lambda^2} = i\left(\frac{1}{2\pi}\int_{-\infty}^\infty\dd k\,e^{-k^2/\Lambda^2}\right)^4 = \frac{i\Lambda^4}{16\pi^2} .
$$

The powers of $\Lambda$ cancel. Terms of higher order in the fields have more powers of $1/\Lambda$ and disappear. Therefore

$$
\mathcal A = \frac{i\Lambda^4}{16\pi^2}\cdot\frac{-4iq^2\,\vec E\cdot\vec B}{\Lambda^4} = \frac{q^2}{4\pi^2}\,\vec E\cdot\vec B ,
$$

and $2\mathcal A$ is the anomaly, in agreement with the count of levels.

**Several fields.** For quarks in the gluon field, $q^2\vec E\cdot\vec B$ becomes $g^2\operatorname{Tr}(T^aT^b)\vec E^a\cdot\vec B^b$. With $n_f$ massless flavours, $\partial_\mu j_5^\mu = n_f\frac{g^2}{4\pi^2}\vec E^a\cdot\vec B^a$ for the sum over flavours. This current is therefore not conserved in QCD, and three light flavours give eight light Goldstone bosons, not nine. The particle with the corresponding quantum numbers, the $\eta'$, is heavier than a nucleon.

## Worked example 1: the neutral pion

The pion belongs to the current $j^\mu = \frac12(\bar u\gamma^\mu\gamma^5u - \bar d\gamma^\mu\gamma^5d)$. Gluons cancel between $u$ and $d$, but photons do not. For charges $\frac23e$ and $-\frac13e$ and $N_c$ colours, with massless quarks,

$$
\partial_\mu j^\mu = \frac{N_c}{2}\left(\frac49 - \frac19\right)\frac{e^2}{2\pi^2}\,\vec E\cdot\vec B = \frac{N_c}{3}\,\frac\alpha\pi\,\vec E\cdot\vec B .
$$

At low energy the current is $j^\mu = -F\,\partial^\mu\pi^0$, with $F = 92.1\unit{MeV}$ the pion decay constant. For $N_c = 3$ the pion field obeys $\partial^2\pi^0 = -\frac{\alpha}{\pi F}\vec E\cdot\vec B$. This follows from a term $G\,\pi^0\,\vec E\cdot\vec B$ in the Lagrangian with $|G| = \alpha/\pi F$. Two photons of energy $m_\pi/2$ with perpendicular polarizations have amplitude $Gm_\pi^2/2$, and those with parallel polarizations have zero. Summing over the two perpendicular cases, with phase space $1/8\pi$ and a factor $\frac12$ for identical photons,

$$
\Gamma = \frac{1}{2m_\pi}\cdot2\left(\frac{Gm_\pi^2}{2}\right)^2\cdot\frac{1}{8\pi}\cdot\frac12 = \frac{G^2m_\pi^3}{64\pi} = \frac{\alpha^2m_\pi^3}{64\pi^3F^2} .
$$

With $m_\pi = 134.98\unit{MeV}$ this is $7.78\unit{eV}$. The measured width is $7.81 \pm 0.12\unit{eV}$, a lifetime of $8.4\times10^{-17}\unit{s}$. With the same quark charges and $N_c = 1$ the result would be nine times smaller, $0.86\unit{eV}$.

## Worked example 2: laboratory fields

In SI units the rate per unit volume is $e^2EB/2\pi^2\hbar^2$. For $E = 1\unit{V/m}$ parallel to $B = 1\unit{T}$ it is $1.2\times10^{29}\unit{m^{-3}\,s^{-1}}$. Electrons in *Weyl semimetals* behave like massless fermions of two handednesses and show this pumping. There, scattering between the two kinds stops the growth of the imbalance.

## Anomalies that must cancel

An axial symmetry used only as a global symmetry may be anomalous. A gauge symmetry may not, because current conservation is what removes the unphysical polarizations of the gauge field. In the Standard Model right-handed and left-handed fermions have different hypercharges $Y = Q - T_3$, with $Q$ the electric charge and $T_3$ the third component of weak isospin. The anomaly of three hypercharge fields is proportional to the sum of $Y^3$ over left-handed minus right-handed states. For one generation,

$$
\underbrace{6\left(\tfrac16\right)^3 + 2\left(-\tfrac12\right)^3}_{\text{left}} = -\tfrac29, \qquad \underbrace{3\left(\tfrac23\right)^3 + 3\left(-\tfrac13\right)^3 + (-1)^3}_{\text{right}} = -\tfrac29 .
$$

The difference is zero, but neither quarks nor leptons would achieve it alone.

## Checks

- **Dimensions.** $j_5^\mu$ has mass dimension 3 and $\vec E\cdot\vec B$ has 4, so the coefficient is a number.
- **Parity.** $\vec E\cdot\vec B$ changes sign under reflection, as does $\partial_\mu j_5^\mu$.
- **Vector rotation.** For $\psi \to e^{i\alpha}\psi$, $\bar\psi \to \bar\psi e^{-i\alpha}$ the two determinants cancel, and the charge is conserved.

## Common mistakes and limits

- **Blaming the regulator.** The anomaly is finite and independent of $\Lambda$. A different regulator can move it from the axial to the vector current, but cannot conserve both.
- **Saying that the anomaly violates charge conservation.** One right-handed particle appears for each left-handed one that is lost.
- **Expecting an imbalance from perpendicular fields.** Only the product $\vec E\cdot\vec B$ counts.
- **Forgetting the mass term.** For $m \ne 0$ the axial charge is not conserved even classically, and the anomaly adds to that effect.
- **Counting on higher orders.** The operator equation has no further corrections to its coefficient, a result of Adler and William Bardeen. The pion width does have small ones, because the quark masses are not zero.

## Connections

The page uses the axial transformations of [chiral symmetry](../quantum-chromodynamics/chiral-symmetry.md) and the measure for [Grassmann variables](../functional-integral/grassmann-variables.md). The integral of $\vec E^a\cdot\vec B^a$ over spacetime is fixed by an integer, the winding number $\nu$ of *instantons*, and an instanton changes $N_R - N_L$ by $2n_f\nu$. In *chiral Lagrangians* the anomaly appears as an additional term that describes the decay of the neutral pion.
