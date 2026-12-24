---
id: particle-physics/neutrinos/dirac-and-majorana-masses
title: Dirac and Majorana masses
summary: Two possible mass terms for neutrinos, depending on whether neutrinos are their own antiparticles.
prerequisites: [particle-physics/neutrinos/pmns-matrix]
tags: [particle-physics, neutrinos, neutrino-mass, majorana-fermions, seesaw-mechanism]
aliases: [masse di Dirac e di Majorana, neutrini di Majorana]
references:
  - title: "Right-handed neutrinos: seesaw models and signatures"
    author: Stephen F. King
    url: https://arxiv.org/abs/2502.07877
    license: CC-BY-4.0
    note: "Checked the Dirac and Majorana mass terms, the 1937 and 1979 origins, the counting of degrees of freedom and the seesaw matrix with its eigenvalues."
  - title: "Neutrino Physics"
    author: P. Hernandez
    url: https://arxiv.org/abs/1708.01046
    license: CC-BY-4.0
    note: "Checked the Majorana mass term for a two-component field, its Lorentz invariance, gauge properties and the suppression of wrong-sign leptons."
  - title: "Direct neutrino-mass measurement based on 259 days of KATRIN data"
    author: KATRIN Collaboration
    url: https://arxiv.org/abs/2406.13516
    license: CC-BY-4.0
    note: "Source of the direct upper limit of 0.45 eV at 90 percent confidence level on the neutrino mass (2024)."
  - title: "NuFit 7.0: global analysis of three-flavor neutrino oscillations"
    author: Ivan Esteban, M. C. Gonzalez-Garcia, Michele Maltoni, Ivan Martinez-Soler, João Paulo Pinheiro, Thomas Schwetz
    url: https://arxiv.org/abs/2612.27390
    license: CC-BY-4.0
    note: "Source of the mass-squared differences used for the minimum masses (December 2026)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Oscillations prove that neutrinos have mass. They do not say what kind. For every other known fermion the question does not arise: an electron differs from a positron by its charge, and its mass must be of the type introduced by Dirac. A neutrino has no electric charge. It could be a **Dirac** particle, different from its antiparticle, or a **Majorana** particle, identical to it. The second possibility was proposed by Ettore Majorana in 1937. The choice decides whether lepton number is a true conservation law, and it may explain why neutrinos are so light.

## The idea in words

A massless left-chiral particle comes with one helicity, $-1$, and its antiparticle with the other, $+1$. That is all the weak interaction needs, and all that has been observed of neutrinos.

Now give the particle a mass. It moves slower than light, so an observer can overtake it. For this observer the direction of motion is reversed while the spin is not, and the helicity has become $+1$. What particle does the observer see? There are two answers.

- **Dirac.** It is a new state: a neutrino with helicity $+1$, which hardly interacts. With its antiparticle, there are four states in total.
- **Majorana.** It is the state that we already know as the antineutrino. There are only two states, and "neutrino" and "antineutrino" are names for the two helicities.

An electron cannot choose the second answer. Overtaking an electron does not change its charge, so the state seen cannot be a positron.

![Left: a Dirac neutrino at rest has four states, two spins with lepton number +1 and two with −1, while a Majorana neutrino has two and lepton number is not conserved. Right: the two masses of the seesaw against the Majorana mass M, in units of the Dirac mass; as the heavy one, solid, grows, the light one, dashed, falls](../../../figures/particle-physics/neutrinos/states-and-seesaw.svg)

## Precise statement

We use $\hbar=c=1$ and the chiral parts $\nu_L=P_L\nu$ and $\nu_R=P_R\nu$ of [V-A structure](../weak-interactions/v-minus-a-structure.md). The **charge conjugate** of a field $\psi$ is $\psi^c=C\bar\psi^T$, where the matrix $C=\mathrm i\gamma^2\gamma^0$ is chosen so that $\psi^c$ obeys the same free equation as $\psi$. It exchanges the roles of particle and antiparticle. The conjugate of a left-chiral field is right-chiral. The two possible mass terms in the Lagrangian density are

$$
\mathcal L_D=-m_D\left(\overline{\nu_L}\,\nu_R+\overline{\nu_R}\,\nu_L\right),\qquad
\mathcal L_M=-\tfrac12m\left(\overline{\nu_L}\,(\nu_L)^c+\overline{(\nu_L)^c}\,\nu_L\right).
$$

The masses $m_D$ and $m$ are energies. $\mathcal L_D$ joins two independent fields. $\mathcal L_M$ needs only one. The factor $\frac12$ appears because the same field stands on both sides. A field with a Majorana mass can be written as $\nu=\nu_L+(\nu_L)^c$, which satisfies $\nu^c=\nu$: this is the meaning of "its own antiparticle".

**Lepton number.** Give $\nu_L$ and $\nu_R$ the charge $L=+1$, so that a change of phase multiplies them by $e^{\mathrm i\alpha}$ and $\bar\nu$ by $e^{-\mathrm i\alpha}$. $\mathcal L_D$ does not change. In $\mathcal L_M$ the conjugate field carries the opposite phase, and the first term is multiplied by $e^{-2\mathrm i\alpha}$. A Majorana mass changes lepton number by two units. For the same reason a particle with electric charge cannot have one.

## Does one field really give a massive particle?

A chiral field has two components. For a Dirac particle the V-A page used $(E+\vec\sigma\cdot\vec p)\psi_L=m\psi_R$, where $\vec\sigma$ are the Pauli matrices. As a wave equation this is $\mathrm i(\partial_t-\vec\sigma\cdot\nabla)\psi_L=m\psi_R$. Let $\chi$ be the two components of $\nu_L$. Majorana's idea is to replace $\psi_R$ with something made from $\chi$ itself, using $\varepsilon=\mathrm i\sigma_2$:

$$
\mathrm i(\partial_t-\vec\sigma\cdot\nabla)\chi=m\,\varepsilon\chi^* .
$$

Take the complex conjugate and multiply from the left by $\varepsilon$, a real matrix with $\varepsilon^2=-1$ and $\varepsilon\vec\sigma^*=-\vec\sigma\varepsilon$. The result is

$$
\mathrm i(\partial_t+\vec\sigma\cdot\nabla)(\varepsilon\chi^*)=m\,\chi .
$$

So $\varepsilon\chi^*$ obeys the equation of a right-chiral field, as claimed. Apply $\mathrm i(\partial_t+\vec\sigma\cdot\nabla)$ to the first equation. On the left $(\partial_t+\vec\sigma\cdot\nabla)(\partial_t-\vec\sigma\cdot\nabla)=\partial_t^2-\nabla^2$. On the right we use the second equation:

$$
-(\partial_t^2-\nabla^2)\chi=m^2\chi\quad\Rightarrow\quad E^2=p^2+m^2 .
$$

Two components are enough for a particle of mass $m$.

## Which masses are allowed?

In the Standard Model a Dirac mass comes from the Higgs field, $m_D=yv/\sqrt2$, with $v=246\unit{GeV}$ and a dimensionless coupling $y$. This needs a field $\nu_R$, which the original model omits. For $m_D=0.05\unit{eV}$ we would need $y=2.9\times10^{-13}$, against $2.9\times10^{-6}$ for the electron. This is possible but unexplained.

A Majorana mass for $\nu_L$ cannot be written directly. $\nu_L$ has weak isospin $T_3=+\frac12$, and the product of two such fields does not conserve it. Two Higgs fields can compensate. Steven Weinberg pointed out in 1979 that the resulting term has a coefficient of dimension 1/energy. If $\Lambda$ is the energy scale of its origin, then $m\sim v^2/\Lambda$. A field $\nu_R$, by contrast, has no charge, no colour and no weak isospin. A Majorana mass $M$ for it is allowed, and its size is not tied to $v$.

## The seesaw

Suppose that $\nu_R$ exists with both masses, $m_D$ and $M$. In the basis $(\nu_L,(\nu_R)^c)$ the mass terms form the matrix

$$
\mathcal M=\begin{pmatrix}0&m_D\\m_D&M\end{pmatrix},\qquad
\lambda^2-M\lambda-m_D^2=0,\qquad
\lambda_\pm=\tfrac12\left(M\pm\sqrt{M^2+4m_D^2}\right).
$$

The product of the eigenvalues is $-m_D^2$. If one goes up, the other must go down, hence the name **seesaw**. The negative sign of $\lambda_-$ has no physical meaning by itself. Replacing the field by $\mathrm i$ times the field reverses it, since the mass term contains the field twice. For $M\gg m_D$, expanding the root gives

$$
m_\text{heavy}\approx M,\qquad m_\text{light}\approx\frac{m_D^2}M ,
$$

and the light state is $\nu_L$ with a small admixture, of amplitude about $m_D/M$, of the other field. Both mass eigenstates are Majorana particles.

## Worked examples

**Checking the approximation.** With $m_D=1$ and $M=10$ in any unit, the exact values are $10.099$ and $0.0990$. The approximation gives $10$ and $0.1$.

**Which $M$ gives the observed scale?** Oscillation data require at least one mass of $0.050\unit{eV}$ or more. With $y=1$, $m_D=174\unit{GeV}$ and

$$
M=\frac{m_D^2}{m_\text{light}}=\frac{(1.74\times10^{11}\unit{eV})^2}{0.05\unit{eV}}\approx6\times10^{23}\unit{eV}=6\times10^{14}\unit{GeV}.
$$

With $m_D$ equal to the electron mass, the same formula gives $M=5.2\times10^{12}\unit{eV}=5.2\unit{TeV}$. The seesaw does not predict $M$; it trades one unknown for another.

**Why the difference is so hard to see.** Neutrinos from $\pi^+$ decay produce $\mu^-$. A Majorana neutrino could also produce $\mu^+$, but only through its "wrong" helicity, of weight $(m/2E)^2$. For $m=0.05\unit{eV}$ and $E=1\unit{GeV}$ this is $6\times10^{-22}$.

## What is known about the masses

- The shape of the tritium beta spectrum near its end point is sensitive to an average mass, whether Dirac or Majorana. KATRIN found $m<0.45\unit{eV}$ at 90 % confidence level (2024).
- The mass differences of December 2026 give a sum of the three masses of at least $0.059\unit{eV}$ in normal and $0.100\unit{eV}$ in inverted ordering.
- No experiment has yet shown whether neutrinos are Dirac or Majorana particles.

## Checks

- **$M=0$.** The eigenvalues are $\pm m_D$: two Majorana fields of equal mass. Together they have four states and form one Dirac particle, and lepton number is conserved again.
- **$m_D=0$.** The masses are $0$ and $M$, without mixing.
- **Massless limit.** For $m\to0$ the difference between the two kinds disappears from the weak interaction, because the states that would tell them apart no longer take part.
- **Phases.** Because $\mathcal L_M$ is not invariant under a phase change, neutrino phases cannot be absorbed. This is why the [PMNS matrix](pmns-matrix.md) has two more phases for Majorana neutrinos.

## Common mistakes

- **"A Majorana neutrino and an antineutrino behave identically in a detector."** At high energy the two helicities interact very differently, and one makes $\mu^-$, the other $\mu^+$.
- **"Majorana means massless" or "right-handed neutrinos must exist".** The mass term needs $\nu_L$ alone. A heavy $\nu_R$ is one possible origin.
- **"Neutrality is enough."** A neutron is neutral, yet it is not its own antiparticle, because it carries baryon number, and its magnetic moment has the opposite sign in the antineutron.
- **"Oscillations conserve lepton number, so neutrinos are Dirac."** Oscillation probabilities are the same in both cases.
- **Treating the seesaw as established.** It is a simple and attractive hypothesis. The heavy states have not been observed.

## Connections

Chirality and helicity come from [V-A structure](../weak-interactions/v-minus-a-structure.md), and the evidence for mass from [neutrino oscillations](neutrino-oscillations.md). *Fermion masses* treats the Dirac masses of the charged fermions. The most sensitive known test of the Majorana hypothesis with light neutrinos is *neutrinoless double beta decay*. *Grand unification* provides a reason for very large values of $M$.
