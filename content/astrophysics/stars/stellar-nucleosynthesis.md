---
id: astrophysics/stars/stellar-nucleosynthesis
title: Stellar nucleosynthesis
summary: Nuclear fusion chains in stars, from hydrogen burning to heavier elements, that power stars and build the elements.
prerequisites: [astrophysics/stars/stellar-equilibrium-equations]
tags: [stars, nuclear-fusion, proton-proton-chain, cno-cycle, triple-alpha, origin-of-elements]
aliases: [nucleosintesi stellare, catena protone-protone, ciclo CNO]
references:
  - title: Stellar nucleosynthesis
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stellar_nucleosynthesis
    license: CC-BY-SA-4.0
    note: Checked the history, 26.2 and 25.0 MeV per helium nucleus, temperature exponents of pp and CNO, their crossover near 17 million K and the 1 percent CNO share in the Sun.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Sun has shone for 4.6 billion years, and no chemical fuel could have lasted even a hundred-thousandth of that time. Its source is nuclear: light nuclei join into heavier ones that weigh slightly less than their parts, and the missing mass leaves as energy. The same reactions have a second product. The young universe contained almost nothing but hydrogen and helium, so the carbon in our bodies and the iron in our blood were put together later, mostly inside stars. **Stellar nucleosynthesis** is the study of both sides at once: how stars are powered, and how the elements are made.

## Energy from mass

If a reaction turns nuclei of total mass $M_\text{i}$ into nuclei of total mass $M_\text{f}$, the energy released is

$$
Q = (M_\text{i}-M_\text{f})\,c^2 .
$$

Turning hydrogen into helium needs four hydrogen atoms, each of $1.007825\unit u$, for one helium-4 atom of $4.002603\unit u$, where $u$ is the atomic mass unit, equivalent to $931.494\unit{MeV}$. So

$$
Q = (4\times1.007825-4.002603)\times931.494\unit{MeV} = 26.73\unit{MeV},
$$

which is $0.71$ percent of the initial mass. Using atomic masses counts the electrons correctly, including the annihilation of the positrons produced.

How far can this continue? What matters is the **binding energy per nucleon**, the energy needed to take a nucleus completely apart divided by the number of its protons and neutrons. It is $7.07\unit{MeV}$ in helium-4, $7.68$ in carbon-12, $8.45$ in silicon-28 and $8.79$ in iron-56. Beyond a broad maximum near iron and nickel it falls again, to $7.57$ in uranium-238. Fusion releases energy on the way up to iron and costs energy beyond. Notice how the gains shrink: hydrogen to helium yields $7\unit{MeV}$ per nucleon, and all the later stages together less than $2$.

## Why stars burn slowly: tunnelling

Nuclei repel each other. Two protons must come within about $2\unit{fm}$ to feel the nuclear force, where their electric potential energy is about $700\unit{keV}$. At the centre of the Sun, $k_BT = 1.35\unit{keV}$ ($k_B$ is Boltzmann's constant). Classically, practically no pair would ever fuse. George Gamow showed in 1928 that quantum mechanics lets particles *tunnel* through such a barrier.

Take nuclei of charges $Z_1e$, $Z_2e$ and reduced mass $m$, colliding with energy $E$. Classically they stop at the separation $r_\text c = Z_1Z_2e^2/(4\pi\varepsilon_0E)$. The probability of crossing the forbidden region, down to a negligibly small nuclear radius, is about

$$
\exp\left[-\frac2\hbar\int_0^{r_\text c}\!\sqrt{2m\left(\frac{Er_\text c}{r}-E\right)}\,\dd r\right]
= \exp\left[-\frac{2\sqrt{2mE}}{\hbar}\cdot\frac{\pi r_\text c}{2}\right] = e^{-b/\sqrt E},
$$

where $\int_0^{r_\text c}\sqrt{r_\text c/r-1}\,\dd r = \pi r_\text c/2$ was used, and

$$
b = \pi\alpha Z_1Z_2\sqrt{2mc^2},\qquad \alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137}.
$$

Fast pairs tunnel more easily, but in a thermal gas they are rare, their number falling as $e^{-E/k_BT}$. The rate follows the product $e^{-E/k_BT-b/\sqrt E}$, which is appreciable only in a window, the **Gamow peak**. Setting the derivative of the exponent to zero, $-1/k_BT+\tfrac12bE^{-3/2} = 0$, gives

$$
E_0 = \left(\frac{b\,k_BT}{2}\right)^{2/3}.
$$

At the peak $b/\sqrt{E_0} = 2E_0/k_BT$, so the exponent is $-\tau$ with $\tau = 3E_0/k_BT\propto T^{-1/3}$.

![Left: for two protons at 15 million K, the number of fast pairs falls with energy (dashed) while tunnelling becomes easier (dotted). Their product (solid) has a peak at 5.9 keV, far above the thermal energy of 1.3 keV. Right: computed power, per unit mass and density, of the pp chain (solid) and the CNO cycle (dashed) for a gas with 70 percent hydrogen and 1 percent of catalysts. They cross at 19 million K](../../../figures/astrophysics/stars/gamow-peak-and-hydrogen-burning.svg)

**How steep is the rate?** If the nuclear part of the cross-section varies slowly with energy, integrating over the peak gives a rate per pair $\propto T^{-2/3}e^{-\tau}$. Write it locally as $T^\nu$:

$$
\nu = \frac{\dd\ln(\text{rate})}{\dd\ln T} = -\frac23-\frac{\dd\tau}{\dd\ln T} = \frac{\tau-2}{3}.
$$

At $1.5\times10^7\unit K$, two protons have $E_0 = 5.9\unit{keV}$ and $\tau = 13.7$, so $\nu\approx3.9$. A proton and a nitrogen nucleus ($Z_1Z_2 = 7$) have $E_0 = 26.6\unit{keV}$ and $\tau = 61.7$, so $\nu\approx20$. More charge means a far more sensitive reaction, and so each heavier fuel waits for a hotter core.

## Hydrogen burning

**The proton–proton chain** begins with

$$
p+p\to{}^2\mathrm H+e^++\nu_e,\qquad {}^2\mathrm H+p\to{}^3\mathrm{He}+\gamma .
$$

In its most common ending, two helium-3 nuclei meet:

$$
{}^3\mathrm{He}+{}^3\mathrm{He}\to{}^4\mathrm{He}+2p .
$$

With electrons included, the first two steps release $1.44$ and $5.49\unit{MeV}$ and happen twice; the last releases $12.86$. Total: $2(1.44+5.49)+12.86 = 26.7\unit{MeV}$, as it must be. Neutrinos carry off some $2$ percent, leaving $26.2\unit{MeV}$ for the gas. The first step is extremely slow, because a proton must turn into a neutron during the brief encounter, which only the *weak interaction* can do. At the centre of the Sun a given proton waits several billion years on average.

**The CNO cycle** reaches the same result with carbon, nitrogen and oxygen as catalysts:

$$
{}^{12}\mathrm C\xrightarrow{+p}{}^{13}\mathrm N\xrightarrow{\beta^+}{}^{13}\mathrm C\xrightarrow{+p}{}^{14}\mathrm N\xrightarrow{+p}{}^{15}\mathrm O\xrightarrow{\beta^+}{}^{15}\mathrm N\xrightarrow{+p}{}^{12}\mathrm C+{}^4\mathrm{He}.
$$

Proton capture by nitrogen-14 is the slowest step, so the cycle converts most of its carbon and oxygen into nitrogen. This is the main origin of that element. About $25.0\unit{MeV}$ per helium nucleus stays in the gas.

With $\nu\approx4$ against $\nu\approx20$, the chain wins in cool cores and the cycle in hot ones. The changeover is near $17$ to $19$ million kelvins, depending on the composition and on the approximations made. It is reached in main-sequence stars a little heavier than the Sun, from about $1.3\,M_\odot$. In the Sun the cycle supplies about 1 percent of the energy.

**Example: the Sun's budget.** With $L = 3.83\times10^{26}\unit W$ and $26.2\unit{MeV} = 4.20\times10^{-12}\unit J$ per helium nucleus, $9.1\times10^{37}$ nuclei form each second. They use $4\times9.1\times10^{37}\times1.67\times10^{-27}\unit{kg} = 6.1\times10^{11}\unit{kg}$ of hydrogen per second, of which $L/c^2 = 4.3\times10^9\unit{kg}$ becomes radiated energy. If a tenth of the Sun's mass is available as fuel, it lasts $2.0\times10^{29}\unit{kg}/6.1\times10^{11}\unit{kg/s} = 3.3\times10^{17}\unit s$, ten billion years. Each helium nucleus comes with two neutrinos. Spread over a sphere of radius $1.496\times10^{11}\unit m$ they give $6.5\times10^{14}$ neutrinos per square metre per second at the Earth.

## Helium burning and the triple-alpha process

No stable nucleus has mass number 5 or 8, so helium cannot grow by simple steps. Two helium-4 nuclei form beryllium-8, which is $92\unit{keV}$ heavier than the pair and falls apart in about $10^{-16}\unit s$. Near $10^8\unit K$ and at high density a tiny equilibrium amount exists, and now and then a third nucleus strikes one in time:

$$
{}^4\mathrm{He}+{}^4\mathrm{He}\rightleftharpoons{}^8\mathrm{Be},\qquad {}^8\mathrm{Be}+{}^4\mathrm{He}\to{}^{12}\mathrm C+\gamma,\qquad Q = 7.27\unit{MeV}.
$$

Even this would be too slow if carbon-12 did not have an excited level at $7.65\unit{MeV}$, only $E_\text r = 0.38\unit{MeV}$ above three separate helium nuclei. Fred Hoyle inferred that it must exist from the abundance of carbon, before it was confirmed in the laboratory. The rate through this level goes as $T^{-3}e^{-E_\text r/k_BT}$, so its exponent is $\nu = E_\text r/k_BT-3\approx41$ at $10^8\unit K$, twice that of the CNO cycle. Some of the carbon captures another helium nucleus and becomes oxygen-16, releasing $7.16\unit{MeV}$. The ashes of helium burning are therefore carbon and oxygen. Per kilogram this stage yields only about a tenth as much as hydrogen burning.

## From carbon to iron, and beyond

Stars up to roughly 8 solar masses stop here and leave a carbon–oxygen core. In heavier ones each exhausted fuel leads to contraction, heating and ignition of the next:

| Fuel | Main products | Temperature |
|---|---|---|
| carbon | neon, sodium, magnesium | about $0.8\times10^9\unit K$ |
| neon | oxygen, magnesium | about $1.6\times10^9\unit K$ |
| oxygen | silicon, sulfur | about $2\times10^9\unit K$ |
| silicon | nickel-56 and neighbours | above $3\times10^9\unit K$ |

The stages become ever shorter, from hundreds of years or more for carbon to about a day for silicon in models of very massive stars. The fuel gives less, and at these temperatures most of the energy escapes as neutrinos. Silicon does not fuse with silicon directly. Energetic photons break some nuclei, and the freed helium nuclei are captured by others, up to nickel-56, which later decays through cobalt to iron-56. The star ends with shells like an onion around a core that can release no more energy by fusion.

**Heavier elements** form by capturing *neutrons*, which feel no electric barrier. In the **s-process** (slow), captures are rarer than beta decays; it works in evolved giants and makes, for example, much of the barium and lead. In the **r-process** (rapid), many neutrons arrive before a decay can happen. It needs explosive conditions, such as the merger of two *neutron stars*, and makes most gold and all natural uranium. The scheme of processes was set out in 1957 by Margaret and Geoffrey Burbidge, William Fowler and Hoyle.

## Checks and common mistakes

- **Dimensions.** $b$ is the square root of an energy, so $(bk_BT)^{2/3}$ is an energy.
- **Neutral limit.** For $Z_1Z_2\to0$, $b\to0$ and the barrier disappears, as for neutrons.
- **A hotter core is not a runaway bomb.** In an ordinary star, extra heat makes the gas expand and cool, and the rate drops. The safety valve fails in degenerate matter, whose pressure hardly depends on temperature.
- **The Sun is not a dense furnace.** Averaged over its mass it releases $L/M = 2\times10^{-4}\unit{W/kg}$, less than a human body. It is bright because it is big.
- **Iron is not strictly the most bound nucleus.** Nickel-62 has $8.795\unit{MeV}$ per nucleon and iron-56 $8.790$. Stars favour nickel-56, and then iron-56, because of the path the reactions take.
- **Fusion does not set the luminosity.** Opacity and mass do, and the core adjusts its temperature to match.
- **Limits.** The estimate of $\nu$ ignores *resonances*, which dominate some reactions, and the electrons that partly screen the nuclear charges.

## Connections

These rates are the function $\varepsilon$ in the [stellar equilibrium equations](stellar-equilibrium-equations.md). The sequence of fuels drives *stellar evolution*. Neutrinos from the chain are studied in *astrophysical neutrinos*, while helium, deuterium and lithium left from the first minutes belong to *primordial nucleosynthesis*.
