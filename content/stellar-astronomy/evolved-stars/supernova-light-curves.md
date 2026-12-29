---
id: stellar-astronomy/evolved-stars/supernova-light-curves
title: Supernova light curves and radioactive decay
summary: How the decay of nickel-56 to cobalt-56 and then to iron-56 keeps supernovae shining for months, why the late tail fades at a fixed rate, and where the plateau and linear shapes of type II light curves come from.
prerequisites: [stellar-astronomy/evolved-stars/type-ia-supernovae, stellar-astronomy/evolved-stars/core-collapse-supernovae]
tags: [stellar-astronomy, supernovae, light-curves, radioactivity]
aliases: [curva di luce delle supernovae, decadimento del nichel-56]
references:
  - title: "Supernova Observations (Astronomy 2e, The Death of Stars)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59934/index.cnxml
    license: CC-BY-4.0
    note: Checked the half-lives of nickel-56 (about 6 days) and cobalt-56 (about 77 days), the SN 1987A light curve powered by decay after day 40 and the detected decay gamma rays.
  - title: "Radioactive Decay (Chemistry 2e)"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68854/index.cnxml
    license: CC-BY-4.0
    note: Checked the first-order decay law and the relation between half-life and decay constant.
  - title: "Type II supernovae from the Carnegie Supernova Project-I. III. Understanding SN II diversity through correlations between physical and observed properties"
    author: Martinez, Anderson, Bersten, Hamuy, González-Gaitán, Orellana et al.
    url: https://arxiv.org/abs/2202.11220
    license: CC-BY-4.0
    note: Checked the link between hydrogen envelope mass and plateau duration, the radioactive tail, and that faster declining II-L events also depend on explosion energy and nickel distribution.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A supernova explosion is over in seconds, yet the object stays bright for months. The heat deposited by the shock should leak away as the ejecta expand and cool, and if nothing else happened most supernovae would fade within weeks. What keeps them shining is a slow nuclear battery built during the explosion itself: radioactive nickel-56, which decays to cobalt-56, which in turn decays to stable iron-56. The gamma rays from these decays are absorbed in the expanding gas and come out again as visible and infrared light. The *light curve*, brightness plotted against time, is therefore partly a record of radioactive decay, and its shape tells us how much nickel was made and how the ejecta are built.

## The decay chain and its timescales

Nickel-56 has equal numbers of protons and neutrons, 28 of each. It is the natural end point of burning in nuclear statistical equilibrium when matter starts with equal numbers of protons and neutrons, as carbon, oxygen and silicon do. It is made in the hottest, innermost ejecta of both [type Ia supernovae](type-ia-supernovae.md) and [core-collapse supernovae](core-collapse-supernovae.md). It is unstable, and the chain is

$$
{}^{56}\mathrm{Ni} \;\xrightarrow{\;t_{1/2}\,\approx\,6\,\mathrm{d}\;}\; {}^{56}\mathrm{Co} \;\xrightarrow{\;t_{1/2}\,\approx\,77\,\mathrm{d}\;}\; {}^{56}\mathrm{Fe}.
$$

Both steps turn a proton into a neutron, by electron capture or positron emission, and leave the daughter nucleus excited; it settles by emitting gamma rays of roughly MeV energy. The very different half-lives are the key to everything that follows. Nickel decays within a few weeks, so it dominates the energy input near peak light; cobalt lives more than ten times longer, so it powers the long tail.

## The Bateman solution

Each step obeys the first-order decay law: the number of nuclei that decay per unit time is proportional to the number present, $\dd N/\dd t = -\lambda N$, with decay constant $\lambda = \ln 2 / t_{1/2}$. Write $\lambda_1$ for nickel and $\lambda_2$ for cobalt, and start at $t=0$ with $N_0$ nickel nuclei and no cobalt. Nickel simply decays,

$$
N_\text{Ni}(t) = N_0\,e^{-\lambda_1 t}.
$$

Cobalt is fed by nickel decays and drained by its own decays:

$$
\frac{\dd N_\text{Co}}{\dd t} = \lambda_1 N_\text{Ni} - \lambda_2 N_\text{Co}.
$$

Multiply both sides by $e^{\lambda_2 t}$. The left side plus the drain term becomes $\dd(N_\text{Co}e^{\lambda_2 t})/\dd t$, and the right side becomes $\lambda_1 N_0 e^{(\lambda_2-\lambda_1)t}$. Integrating from 0 to $t$ with $N_\text{Co}(0)=0$ gives

$$
N_\text{Co}(t) = \frac{\lambda_1 N_0}{\lambda_1-\lambda_2}\left(e^{-\lambda_2 t} - e^{-\lambda_1 t}\right).
$$

The heating rate is the sum of the two decay rates, each multiplied by the energy that the decay deposits in the gas:

$$
L_\text{decay}(t) = \varepsilon_\text{Ni}\,\lambda_1 N_\text{Ni}(t) + \varepsilon_\text{Co}\,\lambda_2 N_\text{Co}(t)\,f_\gamma(t),
$$

where $\varepsilon$ is the energy per decay in joules and $f_\gamma$ is the fraction of gamma-ray energy trapped in the ejecta. Dimensionally each term is energy times number per second, so $L$ is in watts, as it should be. Since $N_0$ is the nickel mass divided by the mass of one nickel atom, the luminosity is proportional to the nickel mass: double the nickel, double the radioactive light.

Long after $t \gg 1/\lambda_1$, the nickel is gone and $N_\text{Co} \approx N_0\,\tfrac{\lambda_1}{\lambda_1-\lambda_2}\,e^{-\lambda_2 t}$. The luminosity then falls exponentially with the cobalt decay constant alone. Because a magnitude is $-2.5\log_{10}$ of a flux, an exponential decay is a straight line in magnitudes, with slope

$$
\frac{\dd m}{\dd t} = 2.5\,\log_{10}(e)\,\lambda_2 = \frac{2.5\,\ln 2}{\ln 10\; t_{1/2,\text{Co}}}.
$$

![Number of nickel-56 and cobalt-56 decays per day for each nickel nucleus made in the explosion, on a logarithmic scale. The dashed nickel curve falls steeply with its 6-day half-life; the solid cobalt curve rises for the first weeks and then declines along a straight line set by its 77-day half-life, overtaking the nickel decays after 24 days.](../../../figures/stellar-astronomy/evolved-stars/ni-co-decay-rates.svg)

## A worked example: the radioactive tail

The script below follows one initial nickel nucleus and finds when cobalt decays start to outnumber nickel decays, the slope of the tail and how much nickel is left at day 40.

```python
import numpy as np
t1, t2 = 6.0, 77.0                      # half-lives in days
l1, l2 = np.log(2)/t1, np.log(2)/t2     # decay constants per day
t = np.arange(0, 400.0, 0.01)
r_ni = l1*np.exp(-l1*t)
r_co = l2*l1/(l1-l2)*(np.exp(-l2*t)-np.exp(-l1*t))
print(f"Co decays outnumber Ni decays after {t[np.argmax(r_co > r_ni)]:.1f} days")
print(f"tail decline: {2.5*np.log10(np.e)*l2*100:.2f} mag per 100 days")
print(f"Ni left after 40 days: {np.exp(-l1*40)*100:.1f} per cent")
```

```output
Co decays outnumber Ni decays after 24.0 days
tail decline: 0.98 mag per 100 days
Ni left after 40 days: 1.0 per cent
```

The second number can be checked by hand. With $t_{1/2} = 77\unit{d}$, $\lambda_2 = 0.693/77 = 9.0\times10^{-3}$ per day. Multiplying by $2.5\log_{10}e = 1.086$ gives $9.8\times10^{-3}$ magnitudes per day, or very nearly one magnitude every hundred days. Equivalently, the light halves every 77 days: from day 150 to day 300 the luminosity drops by $2^{-150/77} = 0.26$, which is $1.47$ magnitudes. An observer who sees a tail fading at this rate, with no change in colour, has strong evidence that cobalt decay is what powers it.

SN 1987A in the Large Magellanic Cloud is the textbook case. Up to about day 40 its light was the stored heat of the explosion; afterwards it faded much more slowly than expected for cooling ejecta, because radioactive heating had taken over. By then only about one per cent of the original nickel survives, as the third line shows, so the energy came from cobalt. Satellites also detected gamma-ray lines at the energies expected from cobalt-56 decay, direct proof that the nickel was synthesised in the explosion.

## Peak, plateau and linear decline

Near maximum the ejecta are still opaque, so the radioactive energy cannot leave at once. Photons random-walk outwards, and the time they need falls as the ejecta expand and thin. Peak light comes when this diffusion time becomes comparable with the time since the explosion. For a type Ia this takes a few weeks, and at that moment the emitted luminosity is close to the instantaneous decay power, which is why the peak brightness measures the nickel mass (Arnett's rule, discussed on the type Ia page).

Type II supernovae add a hydrogen envelope, and its mass, together with the explosion energy, shapes the light curve. In a type II-P the envelope is several solar masses. The shock ionises it; as it expands and cools, a recombination front moves inward through the gas, in mass coordinates. Outside the front, neutral hydrogen is nearly transparent; inside, ionised gas is opaque. The photosphere sits at the front, at a nearly fixed temperature of a few thousand kelvin, and because the photospheric radius stays roughly constant for a while, the luminosity stays nearly flat: the *plateau*, which typically lasts a few months. When the front has crossed the whole envelope, the light drops sharply onto the cobalt tail. A type II-L declines roughly linearly in magnitudes from the start; it is usually attributed to a less massive envelope, in which recombination cannot hold the photosphere in place for long, though large samples show that the explosion energy and the distribution of nickel also matter. Stripped-envelope types Ib and Ic have no hydrogen envelope and look more like type Ia curves, with a peak set by diffusion and a radioactive tail.

## Checks and limiting cases

If cobalt were stable ($\lambda_2 \to 0$), the Bateman solution gives $N_\text{Co} \to N_0(1-e^{-\lambda_1 t})$: every nickel nucleus becomes a cobalt nucleus and stays there, as it must. If the two half-lives were equal, the formula looks singular, but the limit $\lambda_2 \to \lambda_1$ is finite: $N_\text{Co} \to N_0\lambda_1 t\,e^{-\lambda_1 t}$, the same form as the second step in any equal-rate chain.

The late tail also tests its own assumptions. A pure cobalt slope requires full trapping, $f_\gamma = 1$. As the ejecta expand, their column density falls as $1/t^2$, gamma rays begin to escape, and the light fades faster than one magnitude per hundred days. Type Ia ejecta, being less massive, leak gamma rays earlier than type II-P ejecta with their heavy envelopes. Positrons from cobalt decay deposit their kinetic energy locally for longer, so at very late times they take over part of the heating.

## Common misconceptions

The light of a supernova is not mostly the explosion energy radiated away. For a type Ia, the kinetic energy of the ejecta is far larger than what is emitted as light, and nearly all of the light after the first days comes from radioactivity. The reverse confusion also appears: a plateau is not radioactive. It is powered by heat stored in the envelope by the shock, released at the recombination front; radioactivity only takes over at the end of it.

Another mistake is to read the half-life as the time for the supernova to fade by half. That is true only on the tail and only with full gamma-ray trapping. Near peak, diffusion delays the light, and in the first weeks nickel, not cobalt, sets the pace. Finally, iron-56, the end product, is stable and adds no energy; the iron in the ejecta is the ash, not the fuel.

## Where this leads

This page builds on how the explosions happen, in the pages on type Ia and core-collapse supernovae, and on the [supernova classification](supernova-classification.md) that sorts them by spectrum. The same decay physics, scaled down to much smaller nickel masses, appears in *kilonovae*, powered by the decay of r-process nuclei. When the ejecta finally thin out and run into the surrounding gas, the light curve gives way to the long life of a *supernova remnant*, treated on its own page.
