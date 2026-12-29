---
id: solar-physics/solar-interior/solar-core-and-energy-generation
title: The solar core and hydrogen burning
summary: Conditions in the core of the Sun, how the proton-proton chain and the CNO cycle share the work there, and why the power output is steady and set by the whole star.
prerequisites: [solar-physics/solar-interior/standard-solar-model, nuclear-physics/nuclear-astrophysics/pp-chain-and-cno-cycle]
tags: [solar-physics, solar-interior, hydrogen-burning, nuclear-fusion]
aliases: [nucleo del Sole, nucleo solare]
references:
  - title: Solar structure and evolution
    author: Jørgen Christensen-Dalsgaard
    url: https://doi.org/10.1007/s41116-020-00028-3
    license: CC-BY-4.0
    note: Used Model S values, energy per helium nucleus, shares of the PP branches and CNO cycle, temperature exponents, central burning rate, hydrogen exhaustion age and Borexino results.
  - title: "Astronomy 2e, The Solar Interior: Theory"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59887/index.cnxml
    license: CC-BY-4.0
    note: Checked that energy generation is confined to about the inner quarter of the radius, and the central temperature and density.
  - title: "Solar fusion III: New data and theory for hydrogen-burning stars"
    author: B. Acharya et al.
    url: https://arxiv.org/abs/2405.06470
    license: CC-BY-4.0
    note: Checked the 84.8% and 15.2% branching of the pp chain and the 1% share of the CNO cycle.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Sun's power comes from its innermost part, a ball with about a quarter of the solar radius. There the gas is hot and dense enough for hydrogen nuclei to fuse into helium. It is tempting to imagine this **core** as a continuous explosion. It is nothing of the kind. Kilogram for kilogram, the centre of the Sun releases hundreds of times less heat than a human body. The Sun shines brightly because it is huge, and steadily because gravity acts as a thermostat on the reactions.

## Conditions in the core

There is no surface around the core. Its edge is a convention, usually placed between $0.2$ and $0.25$ of the solar radius $R$, outside which little is burned. The [standard solar model](standard-solar-model.md) called Model S gives these values, with $X$ the mass fraction of hydrogen, $\varepsilon$ the power released per kilogram, and $m$ and $L$ the mass and luminosity inside radius $r$:

| $r/R$ | $T$ ($10^6\unit{K}$) | $\rho$ ($10^3\unit{kg/m^3}$) | $X$ | $\varepsilon$ ($\mathrm{mW/kg}$) | $m/M$ | $L/L_\odot$ |
|---|---|---|---|---|---|---|
| 0 | 15.7 | 154 | 0.338 | 1.71 | 0 | 0 |
| 0.10 | 13.1 | 87 | 0.540 | 0.82 | 0.076 | 0.451 |
| 0.20 | 9.4 | 35 | 0.684 | 0.11 | 0.336 | 0.938 |
| 0.25 | 7.9 | 21 | 0.702 | 0.033 | 0.482 | 0.988 |

A sphere of radius $0.25\,R$ is only $1/64$ of the Sun's volume, yet it holds nearly half of the mass. (The figure of one third found in some textbooks fits a core of radius $0.2\,R$.) The central density is about 150 times that of water, but the material is still a gas. At this temperature hydrogen and helium are fully ionised, and bare nuclei and electrons take up almost no room.

The gas in the core is not stirred. Radiation can carry the energy with a logarithmic temperature gradient $\dd\ln T/\dd\ln P$ of about $0.33$ at the centre, below the value of $0.40$ at which convection starts. Apart from very slow settling, the helium therefore stays where it was made, which is why $X$ rises steadily outwards in the table.

## Which reactions do the work

The [pp chain and CNO cycle](../../nuclear-physics/nuclear-astrophysics/pp-chain-and-cno-cycle.md) both turn four protons into one helium-4 nucleus and release $26.73\unit{MeV}$, part of which leaves with neutrinos. The Sun uses them in very unequal amounts, and the mixture changes with depth.

Near a given temperature, the rate of a reaction between nuclei of charges $Z_1$ and $Z_2$ varies as $T^n$, with

$$
n = \frac{\eta-2}{3},\qquad \eta = 42.49\,(Z_1^2Z_2^2A)^{1/3}\,T_6^{-1/3},
$$

where $A$ is the reduced mass in atomic mass units and $T_6 = T/10^6\unit{K}$. At the centre $T_6 = 15.7$. For two protons $A = \frac12$, so $\eta = 13.5$ and $n = 3.8$. For a proton and nitrogen-14, the slowest step of the CNO cycle, $A = 14/15$, so $\eta = 60.7$ and $n = 19.6$.

This difference confines the CNO cycle to the very centre. In the model it supplies $11\%$ of the power released at $r = 0$. Now move out to $0.1\,R$, where $T$ is lower by the factor $0.835$. The ratio of CNO to pp power scales as $T^{19.6-3.8}$ and as $1/X$, because the pp rate contains two factors of $X$ and the CNO rate one:

$$
\frac{\varepsilon_\text{CNO}}{\varepsilon_{pp}} \approx \frac{0.11}{0.89}\times0.835^{15.8}\times\frac{0.338}{0.540} = 0.0045 .
$$

The share has dropped below half a percent. Integrated over the core, the cycle provides only about $1\%$ of the luminosity.

The branches of the pp chain shift in the same way. At the centre the branch through beryllium-7, called ppII, supplies $77\%$ of the pp-chain energy, and ppI, which joins two helium-3 nuclei, supplies $23\%$. Over the whole Sun the numbers happen to be reversed: $77\%$ for ppI and $23\%$ for ppII. These are the values of one model. The review *Solar fusion III* makes ppI still more dominant: about $85\%$ of the helium nuclei are made that way and $15\%$ through beryllium-7.

## Where the light is made

![Left: power released per kilogram of gas in Model S, highest at the centre and falling smoothly outwards. Right: power released per unit of radius (dashed), which peaks near 0.09 of the solar radius because shells further out contain more gas, and the luminosity reached at each radius (solid). Vertical lines mark where the luminosity has reached 50% and 99% of its final value.](../../../figures/solar-physics/solar-interior/solar-core-energy-generation.svg)

The burning rate per kilogram is greatest at the centre, but the centre itself contributes little, since a small sphere contains little gas. The power released between $r$ and $r+\dd r$ is

$$
\dd L = 4\pi r^2\rho\,\varepsilon\,\dd r .
$$

The factor $r^2$ grows while $\rho\varepsilon$ falls. The product has its maximum at $0.093\,R$, about $65\,000\unit{km}$ from the centre. A typical solar photon therefore traces its energy back to a thick shell around the centre and not to the central point.

## Worked example: the Sun's fuel bill

**Helium made per second.** The neutrinos take $0.52\unit{MeV}$ per helium nucleus in ppI and $1.06\unit{MeV}$ in ppII, leaving $26.21$ and $25.67\unit{MeV}$. Weighted with $77\%$ and $23\%$, the heat per helium nucleus is about $26.1\unit{MeV} = 4.18\times10^{-12}\unit{J}$. (With $85\%$ and $15\%$ it is the same to these three figures.) With the luminosity of Model S, $L_\odot = 3.846\times10^{26}\unit{W}$,

$$
\frac{3.846\times10^{26}}{4.18\times10^{-12}} = 9.2\times10^{37}\ \text{helium nuclei per second}.
$$

**Hydrogen used.** Each needs four hydrogen atoms of $1.674\times10^{-27}\unit{kg}$, so the Sun consumes $6.2\times10^{11}\unit{kg}$ of hydrogen every second, about 600 million tonnes. Integrating the reaction rates of Model S gives the same figure.

**Mass lost.** The light carries away $L_\odot/c^2 = 4.3\times10^9\unit{kg}$ per second, some four million tonnes. That is $0.7\%$ of the hydrogen used. The remainder is still there, as helium.

**Power density.** At the centre $\rho\varepsilon = 1.54\times10^5\times1.71\times10^{-3} = 260\unit{W/m^3}$. For comparison, a person of $70\unit{kg}$ giving off $100\unit{W}$ (round numbers chosen for illustration) releases $1.4\unit{W/kg}$, more than 800 times the central value of $\varepsilon$.

**Time left at the centre.** One kilogram of hydrogen yields $4.18\times10^{-12}/(4\times1.674\times10^{-27}) = 6.2\times10^{14}\unit{J}$. A kilogram of central gas still holds $0.338\unit{kg}$ of hydrogen, which at the present rate would last

$$
t = \frac{0.338\times6.2\times10^{14}}{1.71\times10^{-3}} = 1.2\times10^{17}\unit{s} = 3.9\ \text{billion years}.
$$

The detailed evolution gives about $4.9$ billion years, with exhaustion at the centre at an age near $9.5$ billion. The rate falls as hydrogen becomes scarce, although the rising temperature partly makes up for it.

## Why the output is steady

A rate that climbs as about $T^4$ or faster sounds explosive: more heat, faster burning, still more heat. In the Sun the loop runs the other way. For an ideal monatomic gas bound by its own gravity, the virial theorem of [stellar structure](../../astrophysics/stars/stellar-structure.md) states $2U + \Omega = 0$, where $U$ is the thermal energy and $\Omega$ the gravitational energy. The total is

$$
E = U + \Omega = -U .
$$

Suppose burning briefly exceeds the loss from the surface. Then $E$ rises, so $U$ must fall: the star expands and *cools*. For a uniform change of scale the temperature varies as $1/R$ and the density as $1/R^3$, so $\rho\propto T^3$ and the pp rate per kilogram goes as $\rho T^4\propto T^7$. The burning slows down and the balance returns. If burning is too weak, the core contracts, warms up and speeds up. An ordinary bomb, or a stellar core supported by degenerate electrons, lacks this response, because heating does not make it expand and cool in the same way.

This also answers what sets the size of the output. The luminosity is fixed by how fast radiation leaks through the star, which depends on mass, composition and opacity. The core adjusts its temperature until reactions make good the loss. If the fusion rates were doubled, the Sun would not be twice as bright. Its core would settle at a lower temperature, with nearly the same luminosity, as the computed example in [stellar equilibrium equations](../../astrophysics/stars/stellar-equilibrium-equations.md) shows.

## Checking the core with neutrinos

Each helium nucleus comes with two neutrinos, which leave the Sun in seconds. Dividing the rate found above over a sphere with the radius of the Earth's orbit, $d = 1.496\times10^{11}\unit{m}$, predicts

$$
\Phi = \frac{2\times9.2\times10^{37}}{4\pi d^2} = 6.5\times10^{14}\unit{m^{-2}\,s^{-1}} .
$$

The Borexino experiment measured $(6.6\pm0.7)\times10^{14}\unit{m^{-2}\,s^{-1}}$ for the neutrinos of the first pp step, which make up most of the total. From all branches together the nuclear power comes out as $3.89\times10^{26}\unit{W}$, with an uncertainty of about $10\%$. It agrees with the power seen as sunlight. This is a direct test of the balance, because light takes far longer than neutrinos to get out.

## Common misconceptions

- **"The core is a nuclear bomb held in by gravity."** The power density is that of a slow heater. The total is large because the core has a volume of $2\times10^{25}\unit{m^3}$.
- **"Hydrogen is running out everywhere."** Burning affects only the core. Outside it the gas keeps nearly its original composition.
- **"A hotter core would make the Sun brighter, so fusion sets the brightness."** The core temperature is a response to the energy leak, not a free setting.
- **"The CNO cycle is absent in the Sun."** It is a minor contributor, and its neutrinos have been detected. In stars somewhat heavier than the Sun it takes over.

## Connections

The page combines the structure of the [standard solar model](standard-solar-model.md) with the reactions of the [pp chain and CNO cycle](../../nuclear-physics/nuclear-astrophysics/pp-chain-and-cno-cycle.md). The energy released here next has to cross *the radiative zone*, and the neutrinos are the subject of *solar neutrinos*. The slow build-up of helium drives the later stages described in [stellar evolution](../../astrophysics/stars/stellar-evolution.md).
