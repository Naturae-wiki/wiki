---
id: particle-physics/neutrinos/neutrinoless-double-beta-decay
title: Neutrinoless double beta decay
summary: Hypothetical nuclear decay with lepton number violation, signaling Majorana neutrinos.
prerequisites: [particle-physics/neutrinos/dirac-and-majorana-masses, particle-physics/weak-interactions/fermi-theory]
tags: [particle-physics, neutrinos, double-beta-decay, lepton-number, majorana-fermions]
aliases: [doppio decadimento beta senza neutrini, decadimento doppio beta senza emissione di neutrini]
references:
  - title: "The Quest for Neutrinoless Double Beta Decay: Progress and Prospects"
    author: Andrea Giuliani
    url: https://arxiv.org/abs/2604.13696
    license: CC-BY-4.0
    note: "Checked the history, the mass mechanism, the Q values and two-neutrino half-lives, the electron spectrum, the role of energy resolution and the limits (2026)."
  - title: "NuFit 7.0: global analysis of three-flavor neutrino oscillations"
    author: Ivan Esteban, M. C. Gonzalez-Garcia, Michele Maltoni, Ivan Martinez-Soler, João Paulo Pinheiro, Thomas Schwetz
    url: https://arxiv.org/abs/2612.27390
    license: CC-BY-4.0
    note: "Source of the oscillation parameters behind the allowed ranges, and of the KamLAND-Zen limit with its mass range (December 2026)."
  - title: "Global Ab initio Neutrino Mass Limits from Neutrinoless Double-Beta Decay"
    author: T. Shickele, L. Jokiniemi, A. Belley, J. D. Holt
    url: https://arxiv.org/abs/2606.09288
    license: CC-BY-4.0
    note: "Checked the half-life formula; source of the nuclear matrix elements for xenon-136 and of the combined limits (June 2026)."
  - title: "First results from LEGEND-200 on the search for neutrinoless double beta decay"
    author: Giovanna Saleh, for the LEGEND Collaboration
    url: https://arxiv.org/abs/2509.21166
    license: CC-BY-4.0
    note: "Source of the combined germanium-76 half-life limit (September 2025)."
  - title: "Constraints on Lepton Number Violation with the 2 tonne yr CUORE Dataset"
    author: CUORE Collaboration
    url: https://arxiv.org/abs/2404.04453
    license: CC-BY-4.0
    note: "Source of the tellurium-130 half-life limit."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some nuclei change two neutrons into two protons in a single step. In the known version of this process two electrons and two antineutrinos come out. In the hypothetical version only the electrons do. **Neutrinoless double beta decay**, written $0\nu\beta\beta$, would create two leptons and no antileptons. It is forbidden if lepton number is conserved. Its observation would show that neutrinos are Majorana particles. No experiment has seen it so far, and the best limits exceed $10^{26}$ years, about $10^{16}$ times the age of the universe.

## The idea in words

Pairing makes nuclei with even numbers of protons and neutrons more tightly bound than their odd-odd neighbours. Molybdenum-100 is an example. It cannot decay to technetium-100, which is heavier, but ruthenium-100, two steps away, is lighter. The nucleus has to jump over the barrier by making both steps at once. Maria Goeppert-Mayer considered such a double decay in 1935, with two antineutrinos emitted ($2\nu\beta\beta$). It was observed directly in 1987.

In 1939 Wendell Furry considered another possibility, based on Majorana's theory. The first neutron emits an electron and an antineutrino. If neutrino and antineutrino are the same particle, the second neutron can absorb it and emit another electron. The neutrino is exchanged inside the nucleus and never comes out.

There is an obstacle. The particle emitted with an electron is right-handed, while a neutron can absorb only a left-handed one. [Dirac and Majorana masses](dirac-and-majorana-masses.md) showed that a massive particle has a small component of the opposite helicity. The process therefore needs two things: a Majorana neutrino, and a mass.

## Precise statement

For a nucleus with mass number $A$ and atomic number $Z$ the two processes are

$$
2\nu\beta\beta:\ (A,Z)\to(A,Z+2)+2e^-+2\bar\nu_e,\qquad
0\nu\beta\beta:\ (A,Z)\to(A,Z+2)+2e^- .
$$

The lepton number of the final state is $2-2=0$ in the first and $2$ in the second. If the exchange of the three light neutrinos dominates, the half-life of the second is given by

$$
\frac1{T_{1/2}}=G\,g_A^4\,|M|^2\,\frac{m_{\beta\beta}^2}{m_e^2},\qquad
m_{\beta\beta}=\left|\sum_iU_{ei}^2\,m_i\right| .
$$

- $G$, in $\mathrm{yr^{-1}}$, is the phase-space factor of the two electrons, including their attraction by the nucleus. It is calculated reliably.
- $g_A\approx1.27$ is the axial coupling of the nucleon.
- $M$ is the dimensionless **nuclear matrix element**. It contains the structure of the two nuclei and is the main uncertainty.
- $m_{\beta\beta}$ is the **effective Majorana mass**, an energy. $U_{ei}$ is the first row of the [PMNS matrix](pmns-matrix.md), $m_i$ are the neutrino masses and $m_e$ is the electron mass.

## Why the amplitude is proportional to the mass

Each neutron decays through the interaction of [Fermi theory](../weak-interactions/fermi-theory.md) with left-chiral currents. The lepton part of the amplitude contains two factors $\bar e\,\gamma^\mu P_L\nu_e$. For a Majorana field the second can be rewritten with charge-conjugate fields, apart from a sign, as $\bar\nu_e\,\gamma^\nu P_R\,e^c$. Between the two stands the propagator of a virtual neutrino with four-momentum $q$. For each mass state,

$$
U_{ei}^2\;\gamma^\mu P_L\,\frac{q_\rho\gamma^\rho+m_i}{q^2-m_i^2}\,\gamma^\nu P_R
=U_{ei}^2\;\gamma^\mu P_L\,\frac{q_\rho\gamma^\rho+m_i}{q^2-m_i^2}\,P_L\gamma^\nu .
$$

We moved $P_R$ through $\gamma^\nu$, which turns it into $P_L$. Now $P_Lq_\rho\gamma^\rho P_L=q_\rho\gamma^\rho P_RP_L=0$, but $P_Lm_iP_L=m_iP_L$. Only the mass term survives.

The exchange takes place between two nucleons in the same nucleus, so $|q|$ is of order $100\unit{MeV}$, vastly larger than $m_i$. We can drop $m_i^2$ in the denominator. The amplitude is then proportional to $\sum_iU_{ei}^2m_i/q^2$, and the rate to $m_{\beta\beta}^2$.

Two features deserve attention. The sum contains $U_{ei}^2$ and not $|U_{ei}|^2$, because both vertices emit an electron. The terms are complex numbers and can cancel. The rate also contains $G_F^4$, included in $G$, since two weak decays are needed.

## What oscillations predict

With the parametrization of the PMNS page, and up to a common phase,

$$
m_{\beta\beta}=\left|c_{13}^2c_{12}^2m_1e^{2\mathrm i\alpha_1}+c_{13}^2s_{12}^2m_2e^{2\mathrm i\alpha_2}+s_{13}^2m_3e^{-2\mathrm i\delta}\right| .
$$

The angles and mass differences are known (NuFIT 7.0, December 2026). The phases and the lightest mass are not. Take the lightest mass to be zero.

**Normal ordering.** Then $m_1=0$, $m_2=8.63\unit{meV}$ and $m_3=50.1\unit{meV}$. The two terms are $0.297\times8.63=2.56$ and $0.0224\times50.1=1.12\unit{meV}$. According to the phases, $m_{\beta\beta}$ lies between $1.4$ and $3.7\unit{meV}$.

**Inverted ordering.** Then $m_3=0$, $m_1=49.5$ and $m_2=50.3\unit{meV}$. The terms are $33.7$ and $14.9\unit{meV}$, so $m_{\beta\beta}$ lies between $19$ and $49\unit{meV}$. It cannot vanish, since $\theta_{12}$ is well below $45°$.

If the lightest mass is between about $2$ and $6\unit{meV}$ in normal ordering, the three terms can cancel completely.

![Left: allowed effective Majorana mass against the lightest neutrino mass at the best-fit oscillation parameters; the inverted band ends below at 19 meV, the normal band can reach zero, and the xenon-136 limit lies between 28 and 122 meV. Right: summed electron energy for xenon-136, a broad curve with two neutrinos and a line at 2.458 MeV without neutrinos, height arbitrary](../../../figures/particle-physics/neutrinos/majorana-mass-and-energy-spectrum.svg)

## The signature and the limits

Without neutrinos, the two electrons carry all the available energy $Q$. Their summed energy is a sharp line, at $2.458\unit{MeV}$ for xenon-136. With two neutrinos it is a continuous curve that peaks near $0.86\unit{MeV}$ and falls as $(Q-E)^5$ at its end. The search is for a small peak at a known energy. Good energy resolution keeps the tail of the curve out of the peak.

| nucleus | experiment | limit on $T_{1/2}$ at 90 % | published on arXiv |
|---|---|---|---|
| $^{136}\mathrm{Xe}$ | KamLAND-Zen | $>3.8\times10^{26}\unit{yr}$ | 2024 |
| $^{76}\mathrm{Ge}$ | GERDA, MAJORANA, LEGEND-200 combined | $>1.9\times10^{26}\unit{yr}$ | 2025 |
| $^{130}\mathrm{Te}$ | CUORE | $>3.5\times10^{25}\unit{yr}$ | 2024, later revised |

## Worked example 1: from a half-life to a mass

For xenon-136, $G=14.6\times10^{-15}\unit{yr^{-1}}$. Solve the formula for the mass, with $T_{1/2}=3.8\times10^{26}\unit{yr}$:

$$
m_{\beta\beta}<\frac{m_e}{g_A^2|M|\sqrt{G\,T_{1/2}}}=\frac{0.511\times10^6\unit{eV}}{1.613\times2.355\times10^6\,|M|}=\frac{0.135\unit{eV}}{|M|}.
$$

The limit quoted by the experiment is a range, $28$ to $122\unit{meV}$. It corresponds to $|M|$ from $4.8$ down to $1.1$, the spread of the nuclear models used. A set of calculations that start from the forces between nucleons gives values near the lower end, $1.08$ to $1.90$, hence weaker limits, $71$ to $125\unit{meV}$. A combination of several experiments published in June 2026 finds $30$ to $76\unit{meV}$ with the older models and $77$ to $132\unit{meV}$ with the new ones. Whether the inverted band has been touched depends on nuclear theory.

## Worked example 2: counting decays

One tonne of xenon-136 contains $N=10^6/135.9\times6.022\times10^{23}=4.43\times10^{27}$ nuclei. By the [radioactive decay law](../../nuclear-physics/decays/radioactive-decay-law.md), the number of decays per year is $N\ln2/T_{1/2}$. A half-life just at the limit, $3.8\times10^{26}\unit{yr}$, gives $8$ decays per year. For $10^{28}\unit{yr}$ it is $0.3$ per year. The two-neutrino decay, with a half-life of $2.0\times10^{21}\unit{yr}$, gives $1.5$ million per year in the same tonne. The experiments need large masses, long times and extremely low radioactive background.

## Checks

- **Dimensions.** $G$ is an inverse time and the other factors are pure numbers.
- **Massless neutrinos.** If all $m_i=0$ the rate from this mechanism vanishes, even for Majorana neutrinos.
- **Dirac limit.** A Dirac neutrino is a pair of Majorana fields of equal mass whose contributions to $U_e^2m$ have opposite signs. They cancel, and lepton number is conserved.

## Common mistakes

- **"No signal means that neutrinos are Dirac."** In normal ordering $m_{\beta\beta}$ can be too small to observe, or zero.
- **"The decay measures the neutrino mass."** It measures a combination with unknown phases, multiplied by an uncertain matrix element. Other new particles that violate lepton number could also cause the decay.
- **"Then a signal would prove nothing about neutrinos."** Joseph Schechter and José Valle argued in 1982 that any mechanism for $0\nu\beta\beta$ also generates a Majorana mass for neutrinos. That mass may be much smaller than the ones seen in oscillations.
- **Confusing $m_{\beta\beta}$ with the mass from tritium decay.** The latter is $\left(\sum|U_{ei}|^2m_i^2\right)^{1/2}$, without phases and without cancellations.
- **Comparing half-lives of different nuclei directly.** $G$ for germanium-76 is about six times smaller than for xenon-136, so equal half-lives mean different masses.

## Connections

The weak vertices are those of [Fermi theory](../weak-interactions/fermi-theory.md) and [V-A structure](../weak-interactions/v-minus-a-structure.md). The masses and mixings come from [neutrino oscillations](neutrino-oscillations.md) and the [PMNS matrix](pmns-matrix.md). The pairing that makes double beta emitters possible is explained by the *semi-empirical mass formula*, and ordinary *beta decay* has its own page. Violation of lepton number is also an ingredient of theories that explain why the universe contains more matter than antimatter.
