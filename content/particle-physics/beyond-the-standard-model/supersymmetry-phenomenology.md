---
id: particle-physics/beyond-the-standard-model/supersymmetry-phenomenology
title: Supersymmetry phenomenology
summary: Symmetry relating bosons and fermions, doubling the particle spectrum and stabilizing the Higgs mass.
prerequisites: [particle-physics/standard-model/standard-model-gauge-group]
tags: [particle-physics, supersymmetry, higgs-mass, collider-searches, mssm]
aliases: [fenomenologia della supersimmetria, supersimmetria, SUSY]
references:
  - title: The quest to discover supersymmetry at the ATLAS experiment
    author: ATLAS Collaboration
    url: https://arxiv.org/abs/2403.02455
    license: CC-BY-4.0
    note: Checked the particle content, 105 parameters, R-parity, simplified models, the 1 fb gluino cross section, and limits on gluinos, squarks, charginos and staus.
  - title: Search for direct pair production of top squarks in pp collisions at 13 TeV and 13.6 TeV in events with two oppositely charged leptons
    author: ATLAS Collaboration
    url: https://arxiv.org/abs/2603.16191
    license: CC-BY-4.0
    note: Source of the March 2026 limit of 1060 GeV on the top squark for a massless neutralino.
  - title: "Supersymmetry searches in CMS Run 2: A complete review"
    author: Sezen Sekmen
    url: https://arxiv.org/abs/2510.17971
    license: CC-BY-4.0
    note: Source of the CMS gluino limit of 2.35 TeV and the statement that no significant deviation was seen.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Matter is made of fermions and forces are carried by bosons. **Supersymmetry** is a proposed symmetry that turns one kind into the other. If nature had it, every known particle would have a partner with spin different by one half. The proposal is attractive for a concrete reason: it removes the extreme sensitivity of the Higgs mass to physics at very high energy. It is also testable, since the partners should then not be much heavier than about $1\unit{TeV}$. The Large Hadron Collider (LHC) has looked for them for more than fifteen years. As of the papers cited here, the latest from March 2026, none has been found. Everything said below about superpartners is hypothesis; the limits are measurements.

## The idea in words

In quantum theory the mass of a particle receives contributions from everything it couples to. For the Higgs field, the only known elementary field of spin 0, these contributions are very large if the theory is valid up to very high energy. Contributions from bosons and from fermions have opposite signs. In the [Standard Model](../standard-model/standard-model-gauge-group.md) there is no reason for them to balance.

Supersymmetry provides the reason. If each fermion has a bosonic partner with the same mass and related couplings, the large terms cancel exactly, pair by pair. The partners evidently do not have the same masses as the known particles, or a boson with the mass and charge of the electron would have been found long ago. The symmetry must therefore be broken. The cancellation then leaves a remainder that grows with the mass difference. This is why light partners were expected, and why each unsuccessful search makes the original motivation weaker.

## Precise statement

A supersymmetry generator $\mathcal Q_\alpha$ is an operator with spin $\frac12$ ($\alpha=1,2$) that turns a boson state into a fermion state and the reverse. It commutes with the four-momentum $P_\mu$ and satisfies

$$
\{\mathcal Q_\alpha,\mathcal Q^\dagger_\beta\}=2\,\sigma^\mu_{\alpha\beta}P_\mu ,
$$

where $\{A,B\}=AB+BA$, $\sigma^0=\mathbb 1$ and $\sigma^{1,2,3}$ are the Pauli matrices. We use $\hbar=c=1$. Two consequences follow.

**Equal masses.** Since $\mathcal Q$ commutes with $P_\mu P^\mu$, whose value is the squared mass, all states joined by $\mathcal Q$ have the same mass. $\mathcal Q$ also commutes with the gauge generators, so partners have the same color, weak isospin and charge.

**Equal numbers.** Let $(-1)^F$ be $+1$ on bosons and $-1$ on fermions. It anticommutes with $\mathcal Q$. In a finite multiplet of fixed momentum the trace of a product is cyclic, so

$$
\mathrm{Tr}\left[(-1)^F\{\mathcal Q,\mathcal Q^\dagger\}\right]=\mathrm{Tr}\left[(-1)^F\mathcal Q\mathcal Q^\dagger\right]+\mathrm{Tr}\left[\mathcal Q(-1)^F\mathcal Q^\dagger\right]=0 .
$$

The left side is a combination of momentum components times $\mathrm{Tr}(-1)^F$. For nonzero energy, therefore, $\mathrm{Tr}(-1)^F=0$: the number of boson states equals the number of fermion states.

An electron has two chiral components with two states each, so it needs *two* complex scalar partners. The minimal supersymmetric Standard Model (MSSM) contains:

| known particle | spin | partner | spin |
|---|---|---|---|
| quarks, leptons | $\frac12$ | squarks, sleptons (stop, stau, ...) | $0$ |
| gluon | $1$ | gluino | $\frac12$ |
| $W$, $B$ fields | $1$ | wino, bino | $\frac12$ |
| two Higgs doublets | $0$ | higgsinos | $\frac12$ |

Two Higgs doublets are needed, because a single higgsino doublet would produce an anomaly and because supersymmetry does not allow one doublet to give mass to both up-type and down-type quarks. Winos, bino and higgsinos with equal electric charge mix. The results are called **charginos** (charged) and **neutralinos** (neutral).

The unknown breaking of the symmetry is described by general mass terms and couplings that do not bring back the large corrections. In the MSSM this introduces 105 new parameters. That, and not the symmetry itself, is why the theory does not predict definite masses.

## Deriving the cancellation

Write the Higgs mass term as $m_\phi^2|\phi|^2$. In the Standard Model $|m_\phi^2|=m_h^2/2=(88.5\unit{GeV})^2$ for $m_h=125.2\unit{GeV}$. Its largest correction comes from the top quark, whose coupling is $y_t=\sqrt2\,m_t/v=0.99$, with $m_t=172.5\unit{GeV}$ and $v=246\unit{GeV}$. Let the integral over the Euclidean loop momentum $k$ stop at a cutoff $\Lambda$, the energy at which new physics enters. The basic integral is

$$
\int\frac{\dd^4k}{(2\pi)^4}\frac1{k^2+m^2}=\frac1{16\pi^2}\left[\Lambda^2-m^2\ln\frac{\Lambda^2}{m^2}+\dots\right],
$$

where the dots do not grow with $\Lambda$.

*Top quark.* The loop has $N_c=3$ colors, two vertices $y_t$, a minus sign because it is a fermion loop, and a trace over the two chiral propagators equal to $2k^2/k^4=2/k^2$. In the unbroken phase the top is massless, so

$$
\delta m_\phi^2\Big|_\text{top}=-2N_cy_t^2\,\frac{\Lambda^2}{16\pi^2}.
$$

*Top squarks.* Supersymmetry fixes an interaction $y_t^2|\phi|^2|\tilde t|^2$ for each of the two stops, with the same $y_t$. Each closes a loop with a plus sign. If both have mass $m_{\tilde t}$,

$$
\delta m_\phi^2\Big|_\text{stops}=+2N_cy_t^2\,\frac1{16\pi^2}\left[\Lambda^2-m_{\tilde t}^2\ln\frac{\Lambda^2}{m_{\tilde t}^2}\right].
$$

The $\Lambda^2$ terms cancel. With $N_c=3$ the sum is

$$
\delta m_\phi^2=-\frac{3y_t^2}{4\pi^2}\,m_{\tilde t}^2\,\ln\frac\Lambda{m_{\tilde t}} .
$$

The sensitivity to $\Lambda$ is only logarithmic, and it disappears when the partner is as light as the top quark, here taken as massless.

## Worked example: how much tuning is left?

Without supersymmetry and with $\Lambda=10^{16}\unit{GeV}$, the top term alone is $(1.9\times10^{15}\unit{GeV})^2$. This is about $5\times10^{26}$ times the required value, so other terms would have to cancel it to 26 digits.

With stops at $1.06\unit{TeV}$ and the same $\Lambda$,

$$
|\delta m_\phi^2|=\frac{3\times0.983}{4\pi^2}\,(1.06\unit{TeV})^2\times\ln\frac{10^{16}}{1060}=2.5\unit{TeV^2}=(1.6\unit{TeV})^2 .
$$

This exceeds $m_h^2/2$ by a factor of 320. The remaining cancellation is one part in a few hundred. If the breaking is transmitted at only $\Lambda=10^5\unit{GeV}$, the factor is 49. The estimate keeps only the leading logarithm with a constant $y_t$. Whether a factor of 50 or 300 is acceptable is a matter of judgement, not of experiment.

![Left: the leftover correction to the Higgs mass parameter divided by its required size, against top-squark mass, for cutoffs of 10¹⁶ GeV (solid) and 10⁵ GeV (dashed); at 1.06 TeV, the edge of the shaded excluded region, the ratios are 320 and 49. Right: masses excluded by ATLAS up to a limit in simplified models, 2.2 TeV for the gluino, 1.85 for eight light squarks, 1.06 for the top squark, 1.0 for a chargino decaying via sleptons and 0.475 for the stau](../../../figures/particle-physics/beyond-the-standard-model/stop-tuning-and-limits.svg)

**A second constraint.** In the MSSM the Higgs mass is calculable. At lowest order the lightest Higgs boson cannot be heavier than the $Z$, $91.2\unit{GeV}$. Loops of tops and stops raise $m_h^2$, in the simplest approximation by at most $\frac{3m_t^4}{2\pi^2v^2}\ln\frac{m_{\tilde t}^2}{m_t^2}$. To reach $125.2\unit{GeV}$ this formula needs $m_{\tilde t}\approx0.9\unit{TeV}$ with $m_t=172.5\unit{GeV}$, and $1.3\unit{TeV}$ if the top mass is lowered to $163\unit{GeV}$ to imitate higher-order effects. The measured Higgs mass by itself thus points to heavy stops, unless the two stops mix strongly.

## R-parity and the signature

The most general supersymmetric theory would let squarks mediate fast proton decay. The usual remedy is to assume conservation of

$$
R=(-1)^{3(B-L)+2s},
$$

with $B$ baryon number, $L$ lepton number and $s$ spin. A quark has $3\cdot\frac13+2\cdot\frac12=2$, so $R=+1$; a squark has $1+0$, so $R=-1$. All known particles are even and all partners odd. If $R$ is conserved, then:

- partners are produced in pairs;
- each decays, possibly in several steps, to the lightest partner, which is stable;
- if that is a neutralino, it leaves the detector unseen, and the event shows *missing transverse momentum* together with jets or leptons.

A stable neutralino would also be a candidate for *dark matter*. $R$-parity is an assumption. If it is violated slightly, the lightest partner decays and searches must look for other signals.

**Expected numbers.** Gluinos carry color, so their production rate depends mainly on their mass. For $2\unit{TeV}$ at $13\unit{TeV}$ collision energy the cross section is about $1\unit{fb}$. The LHC data of 2015 to 2018 amount to $140\unit{fb^{-1}}$, which gives about $140$ pairs. Such events are spectacular, and few ordinary processes imitate them. That is why the limits reach this mass.

## What experiments say

No superpartner has been found in the searches cited here. The ATLAS review mentions one excess, of $3.3$ standard deviations, in a search for long-lived charged particles; a later analysis with an additional measurement agreed with the background. The table gives examples of how far the excluded masses reach, at $95\,\%$ confidence, for partners that decay promptly.

| particle | excluded up to | source and condition |
|---|---|---|
| gluino | $2.2\unit{TeV}$ | ATLAS review, 2024; massless neutralino |
| gluino | $2.35\unit{TeV}$ | CMS review, 2025; in some of its models |
| eight equal light squarks | $1.8$ to $1.9\unit{TeV}$ | ATLAS review, 2024 |
| top squark | $1.06\unit{TeV}$ | ATLAS, March 2026; massless neutralino |
| chargino | $1.0\unit{TeV}$ | ATLAS review, 2024; decay via sleptons |
| stau | $0.475\unit{TeV}$ | ATLAS review, 2024; two equal staus |

The conditions matter. These are **simplified models**, with one production process and one decay taken to happen every time. If the gluino and neutralino masses are close, the visible energy is small, and ATLAS had no sensitivity above about $1.3\unit{TeV}$. Limits for long-lived partners or for violated $R$-parity are different, in some cases higher. If only one squark state is light instead of eight, the limit of one search drops from about $1.85$ to $1.2\unit{TeV}$.

## Checks

- **Dimensions.** $y_t$ and the logarithm are pure numbers, so $\delta m_\phi^2$ is a squared mass.
- **Unbroken limit.** For $m_{\tilde t}\to0$ the correction vanishes, as exact supersymmetry requires with a massless top.
- **Counting.** A massless gluon has two spin states for each color, and so does the gluino.

## Common mistakes

- **"The LHC has disproved supersymmetry."** It has excluded ranges of masses under stated conditions. Heavier partners remain possible, but they explain the Higgs mass less well.
- **"A partner of the electron is the positron."** The positron has the same spin as the electron. The partner is the selectron, of spin 0.
- **Reading 2.2 TeV as a universal limit on gluinos.** It depends on the neutralino mass and the decay.
- **"Supersymmetry predicts superpartners at 1 TeV."** The symmetry does not fix the scale of its breaking. The expectation comes from the tuning argument.
- **"Missing momentum means supersymmetry."** Neutrinos also produce it, and other hypothetical particles would.

## Connections

The page extends the multiplets of the [Standard Model gauge group](../standard-model/standard-model-gauge-group.md). The *hierarchy problem* treats the sensitivity of the Higgs mass in general, and *supersymmetry* in quantum field theory develops the algebra. In *grand unification* the partners make the three gauge couplings meet more accurately. *Dark matter* discusses stable neutral particles, and *jets* describes the objects seen in most of these searches.
