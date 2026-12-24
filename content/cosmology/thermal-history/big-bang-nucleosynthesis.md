---
id: cosmology/thermal-history/big-bang-nucleosynthesis
title: Big Bang nucleosynthesis
summary: The formation of light nuclei in the first minutes and the predicted primordial abundances.
prerequisites: [cosmology/thermal-history/neutrino-decoupling]
tags: [cosmology, thermal-history, nucleosynthesis, helium, deuterium, freeze-out]
aliases: [nucleosintesi primordiale, nucleosintesi del Big Bang]
references:
  - title: Big Bang nucleosynthesis
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Big_Bang_nucleosynthesis
    license: CC-BY-SA-4.0
    note: Checked n/p near 1/6, burst below 0.1 MeV, the first 20 minutes, 75/25 split by mass, rough D, He-3 and Li-7 levels, lithium discrepancy of 2 to 4, 6e-10 baryons per photon, mass gaps, 1948 paper.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

About a quarter of the ordinary matter in the universe, by mass, is helium. Stars make helium, but not nearly enough. Most of it was made in the first few minutes, when the whole universe was hot enough for nuclei to fuse, and cooling so fast that fusion had little time. This is **Big Bang nucleosynthesis**. It produced helium-4, traces of deuterium, helium-3 and lithium-7, and practically nothing heavier.

The outcome depends on a race with three stages. First, weak reactions convert neutrons and protons into each other until they become too slow. Then the surviving neutrons wait, slowly decaying, because intense radiation breaks up every nucleus that tries to form. Finally the radiation cools enough, and almost every remaining neutron is locked into helium within minutes. To predict the helium abundance we only need to count the neutrons that reach the last stage.

## Neutrons and protons in equilibrium

At thermal energies above about $1\unit{MeV}$ the reactions

$$
n + \nu_e \leftrightarrow p + e^-,\qquad n + e^+ \leftrightarrow p + \bar\nu_e
$$

are fast compared with the expansion. In equilibrium the [chemical potentials](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) balance, $\mu_n + \mu_\nu = \mu_p + \mu_e$. Assume that the electron and neutrino chemical potentials are negligible, as they are if the lepton excess is as tiny as the baryon excess. Then $\mu_n = \mu_p$. A dilute gas of heavy particles has number density $n_i = 2\,(m_ik_BT/2\pi\hbar^2)^{3/2}\exp[(\mu_i - m_ic^2)/k_BT]$, where $2$ counts spin states. Dividing, and setting $(m_n/m_p)^{3/2} \approx 1$,

$$
\frac{n_n}{n_p} = e^{-Q/k_BT},\qquad Q = (m_n - m_p)c^2 = 1.293\unit{MeV}.
$$

At $10\unit{MeV}$ the ratio is $0.88$. If equilibrium lasted, it would be $0.002$ at $0.2\unit{MeV}$, and the universe would end up as almost pure hydrogen.

## Freeze-out and decay

Equilibrium does not last. The rates fall roughly as $T^5$ and the expansion rate only as $T^2$, the same competition as in [neutrino decoupling](neutrino-decoupling.md). Integrating the weak rates over the thermal energies of the leptons shows that a neutron's conversion rate drops below $H$ at $k_BT \approx 0.7\unit{MeV}$, when the universe is about $1.5\unit{s}$ old. After that the ratio detaches from the equilibrium value and levels off. This is **freeze-out**. As the left panel shows, it is gradual: $n_n/n_p$ is $0.34$ at $1\unit{MeV}$, $0.23$ at $0.5\unit{MeV}$ and $0.19$ at $0.2\unit{MeV}$. The usual summary is "about one neutron for six protons".

From then on neutrons only decay, $n \to p + e^- + \bar\nu_e$, with a mean life $\tau_n \approx 878\unit{s}$. By the [decay law](../../nuclear-physics/decays/radioactive-decay-law.md) the neutron fraction $X_n = n_n/(n_n + n_p)$ falls as $e^{-t/\tau_n}$. How much is lost depends on how long the neutrons must wait.

![(a) Neutron fraction against thermal energy, which falls with time from left to right. In equilibrium (dashed) neutrons would vanish. The real reactions (solid) become too slow below 1 MeV, and the later slope is neutron decay, until helium forms at the marked point. (b) Equilibrium number of deuterons for each free neutron. It stays negligible down to about 0.1 MeV, far below the binding energy of 2.2 MeV, and then climbs steeply past 1 (dotted line).](../../../figures/cosmology/thermal-history/neutron-fraction-and-deuterium.svg)

## The deuterium bottleneck

The density is too low for four nucleons to meet at once. Nuclei must be built by two-body collisions, and the first step is

$$
p + n \leftrightarrow D + \gamma,
$$

where $D$ is the deuteron, with binding energy $B_D = 2.22\unit{MeV}$. This reaction is fast, so deuterium keeps its equilibrium abundance. Now $\mu_D = \mu_n + \mu_p$, since photons have zero chemical potential. Use the density formula for each particle, with $3$ spin states for the deuteron. In the ratio $n_D/(n_nn_p)$ the chemical potentials cancel and the rest energies leave $B_D$:

$$
\frac{n_D}{n_nn_p} = \frac{3}{2\times2}\left(\frac{2\pi\hbar^2\,m_D}{m_nm_p\,k_BT}\right)^{3/2}e^{B_D/k_BT}.
$$

This is the nuclear version of the Saha equation. Multiply by $n_p \approx 0.87\,\eta\,n_\gamma$. Here $\eta \approx 6.1\times10^{-10}$ is the number of **baryons** (protons and neutrons, free or bound) per photon, $0.87$ is the fraction that are free protons, and $n_\gamma = 2\zeta(3)(k_BT/\hbar c)^3/\pi^2$ is the photon density, with $\zeta(3) = 1.202$. The result is the right panel.

The point is the smallness of $\eta$. At $k_BT = B_D$ the ratio is about $10^{-12}$. With more than a billion photons per nucleon, the rare energetic photons in the tail of the thermal spectrum are enough to destroy every deuteron. The exponential must first grow by many powers of ten. The ratio is still $2\times10^{-5}$ at $0.1\unit{MeV}$, reaches $0.02$ at $0.075\unit{MeV}$ and exceeds 1 below $0.066\unit{MeV}$. Helium-4 is far more tightly bound ($28.3\unit{MeV}$) and would be favoured much earlier, but it cannot form without deuterium. This delay is the **deuterium bottleneck**.

Once a few per cent of the neutrons are in deuterons, collisions such as $D + D \to {}^3\text{H} + p$, $D + D \to {}^3\text{He} + n$ and ${}^3\text{H} + D \to {}^4\text{He} + n$ carry them quickly into helium-4.

## Worked example: the helium abundance

**The clock.** Take $k_BT = 0.075\unit{MeV}$, or $8.7\times10^8\unit{K}$, as the moment helium forms. By then the electron-positron pairs are gone. Integrating the expansion rate through their annihilation gives an age of $229\unit{s}$, nearly four minutes.

**The neutrons.** At $0.2\unit{MeV}$, at $23\unit{s}$, the neutron fraction is $0.160$. Decay over the remaining $206\unit{s}$ gives $0.160\times e^{-206/878} = 0.126$. The full integration, which keeps the last weak reactions, gives $0.124$. That is $n_n/n_p = 0.141$, about $1/7$.

**The helium.** Each helium-4 nucleus takes two neutrons, so there are $n_n/2$ of them, of mass close to four nucleons. The fraction of the baryon mass in helium is

$$
Y_p = \frac{4\,(n_n/2)}{n_n + n_p} = 2X_n = \frac{2\,(n_n/n_p)}{1 + n_n/n_p} = 0.247 .
$$

The rest is hydrogen. Detailed calculations and measurements in gas little altered by stars both give about a quarter. This page's value rests on choosing one moment for the burning, so its third digit should not be trusted.

**How thin was the fuel?** At $0.07\unit{MeV}$ the baryon density is $\eta n_\gamma = 6.6\times10^{24}\unit{m^{-3}}$, or $0.011\unit{kg/m^3}$, a hundred times less than the air around us. Fusion succeeded because of the temperature and a time of minutes, not because of high density.

## Why it stopped at helium

- **There are no stable nuclei with 5 or 8 nucleons.** Helium-4 plus a nucleon, or two helium-4 nuclei, fall apart at once. Stars bridge the gap by fusing three helium nuclei, which needs density and time that the early universe did not have.
- **Electric repulsion.** As the temperature falls, charged nuclei can no longer approach each other. After about twenty minutes it is over.

A few nuclei were left stranded. For every hydrogen nucleus there are a few times $10^{-5}$ of deuterium, about $10^{-5}$ of helium-3, and of order $10^{-10}$ to $10^{-9}$ of lithium-7.

**What the abundances measure.** The helium fraction hardly depends on $\eta$: in this model, doubling $\eta$ opens the bottleneck slightly earlier and raises $Y_p$ by only $0.003$. The leftover deuterium depends on it strongly, because denser matter burns deuterium more completely. Deuterium is therefore the baryon meter. The value of $\eta$ it gives agrees with the one from the cosmic microwave background, a quite independent measurement.

Helium is instead sensitive to the expansion rate. A fourth light neutrino species would make the universe expand faster, freeze the neutrons earlier and leave less time for decay. Repeating the integration with four species raises $Y_p$ by $0.013$. This is how $N_\text{eff}$, defined for [relic neutrinos](neutrino-decoupling.md), is constrained.

**The lithium problem.** The oldest stars show two to four times less lithium-7 than predicted. Whether stars have destroyed it or something is missing in the physics is not settled.

## Checks

- **Dimensions.** $\hbar^2m_D/(m_nm_pk_BT)$ is in $\mathrm{J^2\,s^2/(kg\,J) = m^2}$, and its power $\frac32$ is a volume, as $n_D/(n_nn_p)$ requires.
- **Fast weak reactions.** If equilibrium held to the end, $n_n/n_p$ would be $e^{-1.293/0.075} \approx 3\times10^{-8}$: no helium.
- **Very fast expansion.** Frozen from the start, $n_n = n_p$ would give $Y_p = 1$ if all the neutrons were still captured: no hydrogen, and so no water.
- **Energy released.** Helium formation frees about $7\unit{MeV}$ per nucleon in helium, or $1.7\unit{MeV}$ per baryon. Shared among $1/\eta$ photons this is $10^{-9}\unit{MeV}$ each, so the temperature is not affected.

## Common mistakes

- **Taking $k_BT \approx 2.2\unit{MeV}$ as the start.** The photons outnumber the baryons too heavily.
- **Reading 25% as a number fraction.** By number, helium is about one nucleus in thirteen.
- **Crediting the Big Bang with carbon and oxygen.** Those, and everything heavier, come from stars and other later processes.
- **Thinking decay fixes the ratio.** Freeze-out does most of the work. Decay lowers the neutron fraction only from about $0.16$ to $0.12$.

## Connections

The page combines the clock and particle content of [early universe thermodynamics](early-universe-thermodynamics.md) with the weak-interaction freeze-out of [neutrino decoupling](neutrino-decoupling.md). The binding energies are discussed in [nuclear mass](../../nuclear-physics/nuclear-properties/nuclear-mass.md). Ralph Alpher and George Gamow published the first such calculation in 1948, with Hans Bethe added as an author. The same competition, a small binding energy against a huge number of photons, returns at $0.3\unit{eV}$ for hydrogen atoms in *recombination*.
