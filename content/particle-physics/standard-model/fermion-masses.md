---
id: particle-physics/standard-model/fermion-masses
title: Fermion masses
summary: Masses of quarks and leptons from Yukawa couplings to the Higgs field.
prerequisites: [quantum-field-theory/electroweak-theory/higgs-mechanism, particle-physics/weak-interactions/ckm-matrix]
tags: [particle-physics, standard-model, yukawa-coupling, higgs-boson, quark-mixing]
aliases: [masse dei fermioni, accoppiamenti di Yukawa]
references:
  - title: Spontaneous Symmetry Breaking and the Higgs Mechanism
    author: G. Burdman
    url: https://arxiv.org/abs/2512.04741
    license: CC-BY-4.0
    note: "Section 5.4.5: why a bare mass is forbidden, Yukawa terms with the doublet and its conjugate, Higgs coupling m/v."
  - title: A portrait of the Higgs boson by the CMS experiment ten years after the discovery
    author: CMS Collaboration
    url: https://arxiv.org/abs/2207.00043
    license: CC-BY-4.0
    note: "Source of the measured coupling modifiers of the top and bottom quarks, the tau and the muon (figure 4, left)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In quantum electrodynamics the electron mass is a number written into the equations. In the Standard Model this is not allowed, because the weak force treats left-chiral and right-chiral electrons differently and a mass connects the two. Quarks and charged leptons therefore get their masses in another way: each interacts with the Higgs field, which has a constant value everywhere, and the energy of that interaction acts as a mass. The strength of the interaction, a **Yukawa coupling**, is a separate number for each particle. The Standard Model explains how such masses can exist. It does not explain their values, which span a factor of $3\times10^5$ from the electron to the top quark.

We use $\hbar=c=1$ and the notation of the pages on the [Higgs mechanism](../../quantum-field-theory/electroweak-theory/higgs-mechanism.md) and the [CKM matrix](../weak-interactions/ckm-matrix.md).

## The idea in words

A particle with mass can be overtaken. An observer who moves faster than a left-handed electron sees its momentum reversed and its spin unchanged, hence a right-handed electron. A mass must therefore turn left-chiral into right-chiral states and back. But the left-chiral electron belongs to a doublet with the neutrino and carries weak charges that the right-chiral electron does not have. Turning one into the other would create or destroy weak charge.

The Higgs field can carry the difference. A left-chiral electron can become right-chiral if it gives its excess of weak charge to the Higgs field. Since that field has a nonzero value in the vacuum, it can absorb and return the charge at every point, without any particle being emitted. The repeated exchange looks like a mass, and its size is proportional to the Yukawa coupling and to the value of the field.

## Precise statement

Split a Dirac field into chiral parts, $\psi_{L,R}=P_{L,R}\psi$. A mass term is

$$
-m\bar\psi\psi=-m\left(\bar\psi_L\psi_R+\bar\psi_R\psi_L\right).
$$

Let $L=(\nu_L,e_L)$ be the lepton doublet, with hypercharge $-\frac12$, and $e_R$ the singlet, with hypercharge $-1$. The product $\bar e_Le_R$ is not invariant under $\mathrm{SU}(2)$, and its hypercharge is $+\frac12-1=-\frac12$. The Higgs doublet $\phi$ has hypercharge $+\frac12$, so

$$
\mathcal L_\text{Y}=-y_e\,\bar L\,\phi\,e_R+\text{h.c.}
$$

is invariant. Here "h.c." means the Hermitian conjugate, and $y_e$ is a dimensionless number. The same form works for the down-type quarks, $-y_d\,\bar Q\,\phi\,d_R$ with $Q=(u_L,d_L)$. For up-type quarks the field value must sit in the upper component. The conjugate doublet $\tilde\phi=\mathrm i\sigma_2\phi^*$ transforms like $\phi$ under $\mathrm{SU}(2)$ and has hypercharge $-\frac12$. The term $-y_u\,\bar Q\,\tilde\phi\,u_R$ is then allowed.

**Result.** In the vacuum $\phi=(0,v/\sqrt2)$, with $v=246\unit{GeV}$, each fermion $f$ has

$$
m_f=\frac{y_fv}{\sqrt2},
$$

and it couples to the Higgs boson $h$ with strength $m_f/v$.

## Derivation for one generation

In the unitary gauge the doublet is $\phi=(0,(v+h)/\sqrt2)$. The product $\bar L\phi$ picks out the lower component, $\bar e_L(v+h)/\sqrt2$, so

$$
\mathcal L_\text{Y}=-\frac{y_e}{\sqrt2}(v+h)\left(\bar e_Le_R+\bar e_Re_L\right)=-m_e\left(1+\frac hv\right)\bar ee .
$$

The first term is a mass, the second an interaction. The phase of $y_e$ does not matter, since it can be absorbed in $e_R$. The neutrino does not appear, so it stays massless in this minimal form. For the up quark, $\tilde\phi=((v+h)/\sqrt2,0)$ gives the same result with $y_u$.

The outcome is a prediction with no freedom: *the coupling of a fermion to the Higgs boson equals its mass divided by* $v$.

## Three generations and the origin of mixing

With three generations nothing forbids terms that join different ones. Each Yukawa coupling becomes a complex $3\times3$ matrix, and so does the mass:

$$
-\bar u_LM_uu_R-\bar d_LM_dd_R-\bar e_LM_ee_R+\text{h.c.},\qquad M_f=\frac{v}{\sqrt2}Y_f .
$$

These matrices are in general neither Hermitian nor diagonal. Any complex matrix can be written as $M=U\,D\,R^\dagger$ with $U$ and $R$ unitary and $D$ diagonal with entries that are not negative. To see it, note that $MM^\dagger$ is Hermitian with eigenvalues $m_i^2\ge0$. A unitary $U$ brings it to the diagonal form $D^2$, and if no mass is zero, $R=M^\dagger UD^{-1}$ is unitary, because $R^\dagger R=D^{-1}U^\dagger MM^\dagger UD^{-1}=1$. Different $U$ and $R$ are allowed because left- and right-chiral fields can be rotated independently.

Set $u_L\to U_uu_L$, $d_L\to U_dd_L$ and rotate the right-chiral fields with $R_u$, $R_d$. The masses become diagonal, and the $W$ coupling $\bar u_L\gamma^\mu d_L$ acquires the matrix

$$
V=U_u^\dagger U_d ,
$$

which is the [CKM matrix](../weak-interactions/ckm-matrix.md). The Higgs boson multiplies the same matrices $M_f$ by $(1+h/v)$, so the rotation that makes the masses diagonal makes its couplings diagonal too. With a single doublet, the Higgs boson does not change flavor at lowest order.

**Counting.** $Y_u$ and $Y_d$ contain $2\times18=36$ real numbers. Rotating $Q$, $u_R$ and $d_R$ in generation space by unitary matrices has $3\times9=27$ parameters. One of them, a common phase of all quarks, changes nothing. This leaves $36-26=10$ physical numbers: six masses, three angles and one phase.

## The measured values

| fermion | mass | $y_f$ |
|---|---|---|
| $e$ | $0.5110\unit{MeV}$ | $2.94\times10^{-6}$ |
| $\mu$ | $105.7\unit{MeV}$ | $6.07\times10^{-4}$ |
| $\tau$ | $1777\unit{MeV}$ | $0.0102$ |
| $u$ | $2.16\unit{MeV}$ | $1.2\times10^{-5}$ |
| $c$ | $1.27\unit{GeV}$ | $0.0073$ |
| $t$ | $172.6\unit{GeV}$ | $0.991$ |
| $d$ | $4.70\unit{MeV}$ | $2.7\times10^{-5}$ |
| $s$ | $92.9\unit{MeV}$ | $5.3\times10^{-4}$ |
| $b$ | $4.19\unit{GeV}$ | $0.024$ |

Quark masses depend on the energy scale at which they are defined. The values for $u,d,s$ refer to $2\unit{GeV}$, those for $c$ and $b$ to their own mass, and the top mass is taken from its decay products. Gluons reduce the effective mass at higher scales: that of the $b$ quark falls to about $2.8\unit{GeV}$ at the scale of the Higgs mass, $125\unit{GeV}$.

![Left: Yukawa couplings of the nine charged fermions by generation on a logarithmic scale, from 3e-6 for the electron to 0.99 for the top quark; circles are up-type quarks, squares down-type quarks, triangles charged leptons. Right: coupling to the Higgs boson measured by CMS for the muon, tau, bottom and top quark against mass (for the two quarks, the mass at the scale of the Higgs mass), all compatible with the line m/v; the uncertainties, 8 to 22 percent, are hardly larger than the markers](../../../figures/particle-physics/standard-model/yukawa-couplings.svg)

## Worked example 1: decays of the Higgs boson

For $h\to f\bar f$ with light fermions the amplitude is $(m_f/v)\,\bar u(k)v(k')$, where $u(k)$ and $v(k')$ are the spinors of the fermion and the antifermion with momenta $k$ and $k'$, not to be confused with the vacuum value $v$. The sum over spins of $|\bar u(k)v(k')|^2$ is $4\,k\cdot k'=2m_h^2$. With $N_c$ colors and the rate $\Gamma=|\mathcal M|^2/(16\pi m_h)$,

$$
\Gamma(h\to f\bar f)=\frac{N_c\,m_f^2\,m_h}{8\pi v^2} .
$$

For $m_h=125.1\unit{GeV}$ this gives $0.26\unit{MeV}$ for $\tau\tau$. For $b\bar b$ the mass at the scale $m_h$ must be used; it gives $1.9\unit{MeV}$, while $4.19\unit{GeV}$ would give $4.3\unit{MeV}$. The ratio of muons to taus is $(m_\mu/m_\tau)^2=0.0035$. A force that acted equally on all generations would give 1.

**Test.** CMS expresses each coupling as $\kappa_f$ times the prediction. It finds $\kappa_t=1.01^{+0.11}_{-0.10}$, $\kappa_b=0.99^{+0.17}_{-0.16}$, $\kappa_\tau=0.92\pm0.08$ and $\kappa_\mu=1.12^{+0.21}_{-0.22}$. The couplings to the electron and to the $u$, $d$ and $s$ quarks are too small to have been measured so far.

## Worked example 2: an angle from a mass matrix

Suppose that for two generations $M_u$ is diagonal and

$$
M_d=\begin{pmatrix}0&a\\a&b\end{pmatrix}.
$$

Its determinant and trace give $m_dm_s=a^2$ and $m_s-m_d=b$, the lighter eigenvalue being negative, a sign that $d_R$ can absorb. The eigenvector of the heavy state satisfies $a\,x_2=m_sx_1$, so the mixing angle is

$$
\tan\theta=\frac{x_1}{x_2}=\frac a{m_s}=\sqrt{\frac{m_d}{m_s}}=\sqrt{\frac{4.70}{92.9}}=0.225 ,
$$

or $\theta=12.7°$. The measured Cabibbo angle is $13.0°$. The agreement is suggestive, but the zero in the matrix was assumed. The Standard Model gives no reason for it.

## Checks

- **Dimensions.** $y_f$ is a number: the operator $\bar L\phi e_R$ has dimension $\frac32+1+\frac32=4$. In $\Gamma$, $m_f^2m_h/v^2$ is a mass.
- **No vacuum value.** For $v\to0$ at fixed $y_f$ all these masses vanish.
- **Equal masses.** If $m_d=m_s$, then $D$ is proportional to the unit matrix, the choice of $U_d$ is no longer unique, and the angle between $d$ and $s$ loses its meaning.

## Common mistakes and limits

- **"The Higgs field explains all mass."** The $u$ and $d$ masses in a proton add up to $9.0\unit{MeV}$, about $1\,\%$ of $938\unit{MeV}$. Most of the rest is energy of quarks and gluons.
- **"The Higgs field is a kind of friction."** Friction slows a moving body. A constant field leaves uniform motion unchanged and only fixes the relation between energy and momentum.
- **Mixing chirality and helicity.** Chirality labels the field and enters the weak charges. Helicity, the spin along the motion, coincides with it only for negligible mass.
- **Assigning the mixing to one matrix.** Only $V=U_u^\dagger U_d$ is observable in the Standard Model. $U_u$, $U_d$, $R_u$ and $R_d$ separately are not.
- **Neutrinos.** Oscillations show that they have mass. Adding $\nu_R$ with couplings of order $10^{-13}$ would be enough, but other mechanisms are possible.

## Connections

The page applies the vacuum value found in the [Higgs mechanism](../../quantum-field-theory/electroweak-theory/higgs-mechanism.md) to matter and derives the mass matrices used without proof on the page on the [CKM matrix](../weak-interactions/ckm-matrix.md). *Dirac and Majorana masses* takes up the neutrinos, and the *PMNS matrix* their mixing. The large top coupling returns in *precision tests of the Standard Model* and in the *hierarchy problem*.
