---
id: cosmology/thermal-history/neutrino-decoupling
title: Neutrino decoupling
summary: The epoch when neutrinos stopped interacting with the plasma, leaving a cosmic neutrino background.
prerequisites: [cosmology/thermal-history/early-universe-thermodynamics]
tags: [cosmology, thermal-history, neutrinos, weak-interaction, relic-background, freeze-out]
aliases: [disaccoppiamento dei neutrini, fondo cosmico di neutrini]
references:
  - title: Neutrino decoupling
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Neutrino_decoupling
    license: CC-BY-SA-4.0
    note: Checked the rate argument (density times Fermi-constant cross-section against H), decoupling near 1 MeV and 1 s, the link to the neutron-proton ratio, and that the evidence is indirect.
  - title: Cosmic neutrino background
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cosmic_neutrino_background
    license: CC-BY-SA-4.0
    note: Checked the 1.95 K temperature, the predicted effective number 3.046, the Planck 2015 value 3.15 +/- 0.23, the 2015 phase-shift result and tritium capture as a detection method.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Neutrinos pass through the Earth almost as if it were not there. Yet in the first second of the universe the plasma was so dense and so hot that even neutrinos collided many times before space had time to expand. They shared energy with electrons, positrons and photons, and had the same temperature. As the universe cooled, their collisions became rare very quickly, and at about one second, when the thermal energy was around $1\unit{MeV}$, they stopped. Since then the neutrinos have flown freely. They are still here, a few hundred in every cubic centimetre, forming the *cosmic neutrino background*.

## A race between collisions and expansion

A species stays in thermal equilibrium only if each of its particles collides often compared with the time the universe takes to change. The collision rate per particle is $\Gamma$ and the expansion rate is $H$, both in $\mathrm{s^{-1}}$. While $\Gamma \gg H$, any disturbance of the balance is repaired at once. When $\Gamma \ll H$, a typical particle will never collide again, because the medium thins out faster than it can find a partner. **Decoupling** is the changeover, estimated by

$$
\Gamma(T_\text{dec}) = H(T_\text{dec}).
$$

For neutrinos the reactions that count are the weak ones with the abundant light particles of the plasma,

$$
\nu + e^\pm \leftrightarrow \nu + e^\pm,\qquad \nu + \bar\nu \leftrightarrow e^- + e^+ .
$$

What makes the changeover quick is that $\Gamma$ falls with temperature far more steeply than $H$ does. A hot plasma has more targets, and each target is also a larger one, because weak cross-sections grow with energy.

## Estimating the decoupling temperature

**The weak rate.** The rate is $\Gamma = n\,\sigma v$: number density of targets, times cross-section, times relative speed. Each factor scales simply when all particles are relativistic.

- The number density of a relativistic gas is of order $n \sim (k_BT/\hbar c)^3$.
- The strength of the weak force at energies well below $100\unit{GeV}$ is set by the Fermi constant, $G_F/(\hbar c)^3 = 1.166\times10^{-5}\unit{GeV^{-2}}$. A probability involves the square of an amplitude, so $\sigma \propto G_F^2$. Write $\tilde G_F = G_F/(\hbar c)^3$. To turn $\tilde G_F^2$, in $\mathrm{energy^{-4}}$, into an area we need $(\hbar c)^2$ times two powers of energy, and the only energy available is $k_BT$. So $\sigma \sim \tilde G_F^2\,(k_BT)^2(\hbar c)^2$.
- The relative speed is $v \approx c$.

Multiplying,

$$
\Gamma \sim \left(\frac{k_BT}{\hbar c}\right)^3 \tilde G_F^2\,(k_BT)^2(\hbar c)^2\,c = \frac{\tilde G_F^2\,(k_BT)^5}{\hbar}.
$$

**The expansion rate.** From [early universe thermodynamics](early-universe-thermodynamics.md), a radiation gas with $g_*$ effective degrees of freedom has $u = g_*\frac{\pi^2}{30}(k_BT)^4/(\hbar c)^3$ and

$$
H = \sqrt{\frac{8\pi G u}{3c^2}} = \sqrt{\frac{8\pi^3 g_*}{90}}\,\sqrt{\frac{G}{\hbar c}}\;\frac{(k_BT)^2}{\hbar c^2}.
$$

**The ratio.** Define the Planck energy $E_P = \sqrt{\hbar c^5/G} = 1.22\times10^{19}\unit{GeV}$. Then $H = \sqrt{8\pi^3g_*/90}\,(k_BT)^2/(\hbar E_P)$, and

$$
\frac{\Gamma}{H} \sim \frac{\tilde G_F^2\,E_P\,(k_BT)^3}{\sqrt{8\pi^3g_*/90}} = \left(\frac{T}{T_\text{dec}}\right)^3,\qquad
k_BT_\text{dec} \sim \left(\frac{\sqrt{8\pi^3 g_*/90}}{\tilde G_F^2\,E_P}\right)^{1/3}.
$$

The ratio falls as the cube of temperature: cooling by a factor of two lowers it eightfold.

![Left: the estimated weak rate, falling as the fifth power of temperature, and the expansion rate (dashed), falling as the square; they cross near 1.5 MeV, and later the expansion wins. Right: photon temperature divided by neutrino temperature. Once the photons cool below the electron rest energy, annihilating pairs heat the photons but not the decoupled neutrinos, and the ratio climbs from 1 to 1.401](../../../figures/cosmology/thermal-history/neutrino-decoupling-rates.svg)

## Worked example: when it happened

At this epoch photons, electrons, positrons and three neutrino species are relativistic, so $g_* = 10.75$ and $\sqrt{8\pi^3g_*/90} = 5.44$. Then

$$
k_BT_\text{dec} \sim \left(\frac{5.44}{(1.166\times10^{-5})^2\times1.22\times10^{19}}\right)^{1/3}\unit{GeV} = 1.5\times10^{-3}\unit{GeV} = 1.5\unit{MeV},
$$

or $T_\text{dec}\approx1.7\times10^{10}\unit{K}$. The prerequisite page found an age of $0.74\unit{s}$ at $1\unit{MeV}$; since $t \propto T^{-2}$, the age at $1.5\unit{MeV}$ is about $0.3\unit{s}$. Given the crude rate, only the order of magnitude is meaningful, and the usual summary is "about $1\unit{MeV}$, about one second".

Compare the rates on either side. At $3\unit{MeV}$, $\Gamma \approx 50\unit{s^{-1}}$ against $H \approx 6.1\unit{s^{-1}}$, so a neutrino still collides several times per expansion time. At $0.5\unit{MeV}$, $\Gamma \approx 0.0065\unit{s^{-1}}$ against $H \approx 0.17\unit{s^{-1}}$: collisions are over.

## What the neutrinos do afterwards

**The spectrum keeps its thermal shape.** After decoupling each neutrino moves freely, and expansion stretches its wavelength, so its momentum falls as $p \propto 1/a$, with $a$ the scale factor. At decoupling, with $pc \gg m_\nu c^2$, the mean number of neutrinos per quantum state was

$$
f = \frac{1}{e^{pc/k_BT_\text{dec}} + 1}.
$$

This occupation is carried along unchanged, since free motion preserves phase-space density. A neutrino seen later with momentum $p$ had momentum $p\,a/a_\text{dec}$ at decoupling. Substituting,

$$
f(p) = \frac{1}{e^{pc/k_BT_\nu} + 1},\qquad T_\nu = T_\text{dec}\,\frac{a_\text{dec}}{a}.
$$

It is still the same thermal formula, with a temperature that falls exactly as $1/a$, although nothing is keeping it thermal.

**The photons get reheated.** Soon after, $k_BT$ drops below the electron rest energy, $0.511\unit{MeV}$. Pairs annihilate, $e^+ + e^- \to 2\gamma$, and are no longer replaced. Their [entropy](../../thermodynamics/second-law/entropy.md) goes to the photons; the neutrinos have already left and receive essentially none. The entropy of the photon-electron gas in a comoving volume is proportional to $g_{*s}(aT_\gamma)^3$. Before annihilation $g_{*s} = 2 + \frac78\times4 = \frac{11}{2}$ and $T_\gamma = T_\nu$; afterwards only the photons are left, with $g_{*s} = 2$. Setting the two equal, with $aT_\nu$ constant throughout,

$$
\frac{11}{2}(aT_\nu)^3 = 2\,(aT_\gamma)^3 \quad\Rightarrow\quad \frac{T_\nu}{T_\gamma} = \left(\frac{4}{11}\right)^{1/3} = 0.714.
$$

The right panel of the figure follows this handover with the pair entropy computed at each temperature. It is gradual: the ratio has reached only 1.02 at $0.5\unit{MeV}$, 1.31 at $0.1\unit{MeV}$, and is complete by about $0.03\unit{MeV}$.

## Worked example: the background today

With $T_\gamma = 2.7255\unit{K}$, the neutrino temperature is $T_\nu = 1.945\unit{K}$, or $k_BT_\nu = 1.68\times10^{-4}\unit{eV}$.

**Number.** Integrating $f$ over momenta gives, for one flavour counting neutrinos and antineutrinos,

$$
n_\nu = \frac34\times\frac{2\zeta(3)}{\pi^2}\left(\frac{k_BT_\nu}{\hbar c}\right)^3 = 1.12\times10^{8}\unit{m^{-3}} = 112\unit{cm^{-3}},
$$

where $\zeta(3) = 1.202$ and $\frac34$ is the ratio of the fermion to the boson integral. Three flavours give $336\unit{cm^{-3}}$, not far below the $411\unit{cm^{-3}}$ of the photons.

**Energy.** The mean energy of a massless neutrino in this distribution would be $3.15\,k_BT_\nu = 5.3\times10^{-4}\unit{eV}$. A neutrino with rest energy $0.05\unit{eV}$ has far more energy in its mass than in its motion, so it is non-relativistic today. It became so at a redshift of about $0.05/(5.3\times10^{-4}) \approx 95$.

## The effective number of neutrinos

While the neutrinos are relativistic, their energy density adds to that of the photons. It is written

$$
u_\text{rad} = u_\gamma\left[1 + \frac78\left(\frac{4}{11}\right)^{4/3}N_\text{eff}\right],
$$

where $\frac78$ is the fermion factor and $(4/11)^{4/3}$ comes from $u \propto T^4$. Each species adds $22.7\%$ of the photon energy density. In the idealised calculation above $N_\text{eff} = 3$ exactly. The predicted value is slightly larger, about $3.046$, mainly because decoupling is not instantaneous: the more energetic neutrinos are still interacting a little when annihilation begins and pick up a small share of the heat.

A larger $N_\text{eff}$ makes the universe expand faster, which alters both the light-element abundances and the pattern of the cosmic microwave background. The Planck 2015 analysis found $3.15\pm0.23$. A subtle shift in the phase of the microwave background's fluctuations, reported in 2015, also matches free-streaming neutrinos at the expected temperature. The evidence is therefore strong but indirect. No detector has yet caught a relic neutrino, since both their energies and their interaction probabilities are tiny; capture on tritium is the leading proposal.

## Checks

- **Dimensions.** $\tilde G_F^2(k_BT)^5$ has units $\mathrm{energy^{-4}\times energy^5}$, an energy, and dividing by $\hbar$ gives $\mathrm{s^{-1}}$.
- **Stronger weak force.** If $G_F$ were larger, $T_\text{dec} \propto G_F^{-2/3}$ would be lower. Had $k_BT_\text{dec}$ fallen well below the electron rest energy, neutrinos would have shared the annihilation heat and today $T_\nu = T_\gamma$.
- **No pairs.** Without $e^\pm$, the factor $\frac{11}{2}$ would be 2 and the temperatures would stay equal.

## Common mistakes

- **Thinking the neutrinos cooled abruptly at decoupling.** Nothing happened to their temperature then: photons and neutrinos both kept falling as $1/a$. The gap opened later, and by heating the photons.
- **Saying the photons warmed up.** Annihilation only slowed their cooling; $aT_\gamma$ rose, while $T_\gamma$ itself never did.
- **Treating $T_\nu$ as evidence of equilibrium.** It labels a stretched spectrum. For massive neutrinos today it describes momenta, not mean energies.
- **Taking 1.5 MeV as precise.** Factors of order one were dropped. Electron neutrinos also interact more strongly with electrons than the other flavours do, and so decouple slightly later.

## Connections

The page applies the rate criterion and entropy bookkeeping of [early universe thermodynamics](early-universe-thermodynamics.md). The same weak interaction converts neutrons and protons into each other, through reactions such as $n + \nu_e \leftrightarrow p + e^-$. Its freeze-out at nearly the same time largely fixes how many neutrons survive, which is where *Big Bang nucleosynthesis* begins. The photons decouple in their turn hundreds of thousands of years later, at *recombination*, leaving the *cosmic microwave background*.
