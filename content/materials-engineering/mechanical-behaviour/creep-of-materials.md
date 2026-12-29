---
id: materials-engineering/mechanical-behaviour/creep-of-materials
title: "Creep"
summary: "Slow deformation at high temperature: its three stages, stress and temperature dependence, and predicting life with the Larson-Miller parameter."
prerequisites: [materials-engineering/mechanical-behaviour/tensile-test, materials-engineering/microstructure-and-metals/solid-state-diffusion]
tags: [creep, high-temperature, larson-miller, rupture-life]
aliases: ["scorrimento viscoso", "creep dei metalli", "parametro di Larson-Miller"]
references:
  - title: "Larson-Miller relation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Larson%E2%80%93Miller_relation"
    license: "CC-BY-SA-4.0"
    note: "Checked: starts from an Arrhenius creep rate, rate inversely proportional to time, constant typically 20 to 22 for metals with time in hours, used to extrapolate rupture life."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A shelf loaded with books may sag a little more each year, although the books never change. Metals do the same when they are hot. A steam pipe at $550\,^\circ\mathrm{C}$ under steady pressure, stressed well below its yield strength, slowly swells and after many years can burst. This slow, permanent deformation under constant load is **creep**. In a [tensile test](tensile-test.md) one asks *what stress* a metal can bear. When creep matters, the question becomes *for how long*. The reason is that at high temperature atoms can move, so the obstacles that hold dislocations in place no longer hold them for ever.

As a rough guide, creep becomes important in metals above $0.3$ to $0.4$ of the absolute melting temperature $T_m$. For steel this is roughly $270$ to $450\,^\circ\mathrm{C}$, while lead, with $T_m=601\unit{K}$, is already at half its melting temperature at room temperature.

## The creep curve and its three stages

In a creep test a bar is held at constant temperature $T$ under a constant load, and its strain $\varepsilon$ is recorded against time $t$. After the strain that appears at once on loading, three stages are usually seen.

1. **Primary creep.** The strain rate $\dot\varepsilon=\dd\varepsilon/\dd t$ decreases, because the metal work-hardens.
2. **Secondary or steady-state creep.** Hardening is balanced by **recovery**, the rearrangement and removal of dislocations by diffusion. The rate stays near its minimum, $\dot\varepsilon_s$.
3. **Tertiary creep.** The rate rises until **rupture** at the time $t_r$. Cavities open at grain boundaries, the section shrinks, and the structure of the metal may coarsen.

The rate is in $\mathrm{s^{-1}}$ or, in practice, $\mathrm{h^{-1}}$. Design may be limited by strain, for example $1\%$ in the service life where clearances are small, or by rupture.

![Left: creep curve of the model steel at 600 °C and 150 MPa, with the three stages separated by dotted lines; the dashed line has the steady rate. Right: stress against rupture time from the Larson-Miller relation at three temperatures. The dots compare a test of 1000 h at 600 °C with the predicted life at 540 °C under the same stress of 150 MPa.](../../../figures/materials-engineering/mechanical-behaviour/creep-curve-and-rupture-life.svg)

## Dependence on stress and temperature

Over a limited range, the steady rate of many metals follows **Norton's law** with an Arrhenius factor:

$$
\dot\varepsilon_s = A\,\sigma^n\,e^{-Q/(RT)} .
$$

Here $\sigma$ is the stress in $\mathrm{MPa}$, $n$ the dimensionless stress exponent, $Q$ the activation energy in $\mathrm{J/mol}$, $R=8.314\unit{J/(mol\,K)}$ and $T$ the temperature in kelvin. The constant $A$ has the units of rate divided by $\mathrm{MPa}^n$. The mechanism decides the exponent.

- **Dislocation creep** has $n$ of about 3 to 8. A dislocation stopped by an obstacle climbs out of its glide plane as vacancies reach or leave it, then glides on. Climb needs [diffusion](../microstructure-and-metals/solid-state-diffusion.md), so in pure metals $Q$ is often close to the activation energy for self-diffusion.
- **Diffusion creep** has $n=1$ and dominates at low stress and small grain size. Vacancies flow between grain boundaries in tension and in compression, and each grain slowly changes shape. The path is shorter in small grains, so the rate rises as grains get finer.

This reverses a familiar rule. At room temperature fine grains strengthen a metal; in diffusion creep they weaken it. Some turbine blades are therefore made as single crystals, without grain boundaries.

Both parameters come from pairs of tests. At equal temperature the exponential cancels in the ratio of two rates, and at equal stress $A\sigma^n$ cancels:

$$
n = \frac{\ln(\dot\varepsilon_1/\dot\varepsilon_2)}{\ln(\sigma_1/\sigma_2)}, \qquad
Q = \frac{R\,\ln(\dot\varepsilon_1/\dot\varepsilon_2)}{1/T_2 - 1/T_1} .
$$

## The Larson-Miller parameter

A plant may be designed for $100\,000$ hours, more than eleven years. Nobody wants to wait that long for each test, so tests are made hotter and the result is converted.

1. At a fixed stress, write the steady rate as $\dot\varepsilon_s=B\,e^{-Q/(RT)}$.
2. Experiments show that the product of steady rate and rupture time is often nearly constant, $\dot\varepsilon_s t_r\approx M$ (the **Monkman-Grant relation**). Faster creep means proportionally earlier rupture.
3. Therefore $t_r=(M/B)\,e^{Q/(RT)}$. Take logarithms to base 10:

$$
\log_{10}t_r = \log_{10}\frac MB + \frac{Q}{2.303\,RT} .
$$

4. Call the first term $-C$ and multiply by $T$:

$$
P = T\,(C+\log_{10}t_r) = \frac{Q}{2.303\,R} .
$$

At one stress, the right side does not depend on temperature. So $P$, the **Larson-Miller parameter**, is the same for a short hot test and a long cooler one. The method assumes further that $C$ is the same at all stresses. Then all the data fall on one **master curve** of stress against $P$. With $t_r$ in hours and $T$ in kelvin, $C$ is typically $20$ to $22$ for metals, and $20$ is a common first guess.

The logarithm needs a stated time unit: $C$ changes by $\log_{10}3600=3.56$ if seconds replace hours. $P$ has the dimension of temperature.

## Worked example

The data describe an invented but realistic heat-resisting steel at $\sigma=150\unit{MPa}$.

**Activation energy.** The steady rate is $2.0\times10^{-5}\unit{h^{-1}}$ at $600\,^\circ\mathrm{C}$ ($873\unit{K}$) and $4.0\times10^{-7}\unit{h^{-1}}$ at $540\,^\circ\mathrm{C}$ ($813\unit{K}$), fifty times less for $60\unit{K}$. Then

$$
Q = \frac{8.314\,\ln 50}{1/813-1/873} = 3.85\times10^5\unit{J/mol} = 385\unit{kJ/mol} .
$$

**Rupture life.** At $600\,^\circ\mathrm{C}$ the bar breaks after $1000\unit{h}$. With $C=20$, $P=873\,(20+3)=20\,079\unit{K}$. At $540\,^\circ\mathrm{C}$,

$$
\log_{10}t_r = \frac{20\,079}{813}-20 = 4.70, \qquad t_r = 5.0\times10^4\unit{h} = 5.7\unit{years} .
$$

The ratio of lives is fifty, as the rates and the Monkman-Grant relation require.

**Allowed temperature.** For $10^5\unit{h}$ at this stress, $T=20\,079/(20+5)=803\unit{K}=530\,^\circ\mathrm{C}$.

**Sensitivity to temperature.** At $550\,^\circ\mathrm{C}$ the life is $2.5\times10^4\unit{h}$. An error of only $10$ degrees halves it.

**Sensitivity to stress.** With $n=5$, reducing the stress from $150$ to $120\unit{MPa}$ divides the rate by $(150/120)^5=3.05$, and the life at $540\,^\circ\mathrm{C}$ becomes about three times longer.

**Strain.** At the steady rate, $1\%$ of strain at $540\,^\circ\mathrm{C}$ accumulates in $0.01/(4.0\times10^{-7})=2.5\times10^4\unit{h}$, half the rupture life. Here a strain limit of $1\%$ would decide the design before rupture does, even without counting primary creep.

**Choice of $C$.** With $C=22$ the predicted life at $540\,^\circ\mathrm{C}$ is $7.0\times10^4\unit{h}$, with $C=18$ it is $3.5\times10^4\unit{h}$. The extrapolation is no better than its constant.

## Common mistakes and limits

- **Using Celsius.** Both the exponential and $P$ need absolute temperature.
- **"Below the yield strength nothing happens."** The yield strength comes from a short test. At high temperature a much smaller stress can break the part, given time.
- **Extrapolating too far.** The method assumes one mechanism. If the microstructure changes during long service, or the mechanism changes at lower stress, the real life can be much shorter than predicted. Tests should not be stretched by large factors in time.
- **Treating $Q$ and $C$ as both constant.** Norton's law keeps $Q$ fixed and puts the stress into $\sigma^n$. The Larson-Miller master curve keeps $C$ fixed, so its $Q$ varies with stress. The two agree only over a limited range.
- **Confusing creep with relaxation.** A hot bolt held at constant *length* does not get longer: its stress falls, because elastic strain turns into creep strain. This is stress relaxation, and it loosens joints.

Polymers creep too, many of them at room temperature, by sliding of chains; their description is [viscoelasticity](../../continuum-mechanics/stress-and-constitutive-laws/viscoelasticity.md). Alloys made to resist creep, with stable particles that block dislocations, are the subject of [titanium alloys and superalloys](../microstructure-and-metals/titanium-alloys-and-superalloys.md). When hot parts also see varying loads, creep damage adds to [fatigue](fatigue-of-materials.md).
