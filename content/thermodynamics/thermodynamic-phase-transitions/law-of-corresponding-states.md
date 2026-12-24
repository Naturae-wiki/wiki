---
id: thermodynamics/thermodynamic-phase-transitions/law-of-corresponding-states
title: "Law of corresponding states"
summary: "Reduced variables and the near-universal behaviour of real gases."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation]
tags: [thermodynamics, real-gases, critical-point]
references:
  - title: "Theorem of corresponding states"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Theorem_of_corresponding_states"
    license: "CC-BY-SA-4.0"
    note: "Table of critical constants and critical compressibility factors; role of Guggenheim."
  - title: "Acentric factor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acentric_factor"
    license: "CC-BY-SA-4.0"
    note: "Pitzer, 1955; acentric factors of nitrogen, carbon dioxide and ethanol."
aliases: [legge degli stati corrispondenti, principio degli stati corrispondenti]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Argon boils at $87\unit{K}$ and xenon at $165\unit{K}$. Their critical temperatures are $151$ and $290\unit{K}$. The numbers look unrelated, until each boiling point is divided by the critical temperature of the same substance: $0.579$ and $0.570$. Differences between fluids shrink dramatically once each is measured with its own ruler. The **law of corresponding states** says that fluids at the same *fraction* of their critical temperature and pressure behave nearly alike. The picture to keep in mind is that of maps of different countries drawn at different scales: rescaled properly, they turn out to be nearly the same map.

## Statement

Let $p_c$, $T_c$ and $v_c$ be the pressure, absolute temperature and molar volume at the critical point. Define the **reduced variables**

$$
p_r = \frac{p}{p_c}, \qquad T_r = \frac{T}{T_c}, \qquad v_r = \frac{v}{v_c} ,
$$

which are pure numbers. The law states that there is one relation between them, valid approximately for a whole family of fluids. Two substances with the same $T_r$ and $p_r$ are in *corresponding states*, and have nearly the same $v_r$ and the same compressibility factor $Z = pv/(RT)$, where $R$ is the gas constant.

## The van der Waals case

For the [van der Waals equation](van-der-waals-equation.md) the law is exact. Its constants $a$ and $b$ fix the critical point,

$$
v_c = 3b, \qquad T_c = \frac{8a}{27Rb}, \qquad p_c = \frac{a}{27b^2} .
$$

Write $p = p_rp_c$, $v = v_rv_c$, $T = T_rT_c$ and substitute in $(p + a/v^2)(v - b) = RT$:

$$
\left(\frac{a\,p_r}{27b^2} + \frac{a}{9b^2v_r^2}\right)(3b\,v_r - b) = \frac{8a}{27b}\,T_r .
$$

Take $a/(27b^2)$ out of the first bracket and $b$ out of the second. The left side becomes $\frac{a}{27b}\left(p_r + 3/v_r^2\right)(3v_r - 1)$. Dividing both sides by $a/(27b)$,

$$
\left(p_r + \frac{3}{v_r^2}\right)(3v_r - 1) = 8T_r .
$$

The constants have gone: in reduced variables every van der Waals gas obeys the same equation.

**Check.** At the critical point $p_r = v_r = T_r = 1$, and the equation reads $4\times2 = 8$.

It would be wrong to conclude that the law depends on this equation. Any equation of state with just two constants besides $R$ can generally be reduced in the same way, and simple real fluids obey the law far better than they obey van der Waals.

## Why real fluids obey it

The deeper reason lies in the forces. Suppose that the potential energy of two molecules at distance $r$ has the same *shape* for a family of substances,

$$
u(r) = \varepsilon\,\phi(r/\sigma) ,
$$

with an energy $\varepsilon$ and a length $\sigma$ that differ from one to another. The Lennard-Jones potential of [real gases](real-gases.md) is an example. In classical statistical mechanics, the part of the partition function of $N$ molecules that depends on the volume $V$ is

$$
Q = \int_V \exp\left[-\frac{1}{k_\text{B}T}\sum_{i<j}u(r_{ij})\right]\dd^3r_1\cdots\dd^3r_N ,
$$

where $k_\text{B}$ is the Boltzmann constant. Measure all distances in units of $\sigma$, setting $\vec r_i = \sigma\vec x_i$. Then

$$
Q = \sigma^{3N}\int_{V/\sigma^3}\exp\left[-\frac{\varepsilon}{k_\text{B}T}\sum_{i<j}\phi(x_{ij})\right]\dd^3x_1\cdots\dd^3x_N .
$$

The integral depends only on $N$, on $k_\text{B}T/\varepsilon$ and on $V/\sigma^3$. The pressure is $p = k_\text{B}T\,\partial\ln Q/\partial V$, and the factor $\sigma^{3N}$ does not contribute to it. For a large system, therefore,

$$
\frac{p\,\sigma^3}{\varepsilon} = \Pi\!\left(\frac{k_\text{B}T}{\varepsilon},\ \frac{V}{N\sigma^3}\right)
$$

with the same function $\Pi$ for the whole family. Its critical point sits at fixed values of the three dimensionless combinations. So $T_c \propto \varepsilon/k_\text{B}$, $v_c \propto \sigma^3$ and $p_c \propto \varepsilon/\sigma^3$, and dividing by the critical constants is the same as dividing by the molecular scales.

The derivation shows what is assumed: classical motion, forces between pairs, and one shape of potential.

## Tests against measurement

**The critical ratio.** If the law held exactly, $Z_c = p_cv_c/(RT_c)$ would be the same for all fluids. Measured values are $0.29$ for argon, xenon, nitrogen and oxygen, $0.286$ for methane, $0.276$ for propane, $0.275$ for carbon dioxide and $0.23$ for water. The first group agrees very well, though not with the van der Waals value $0.375$.

**The boiling curve.** Reduced vapour pressures should fall on one curve, $p_r(T_r)$.

![Left: vapour pressure against temperature for five simple fluids and water, in ordinary units: six separate curves. Markers are measured triple, boiling and critical points, plus points along the curve for water. Right: the same points in reduced units. Nitrogen, argon, methane, krypton and xenon fall close to one straight line, fixed here by argon alone (the solid curves on the left are the same law); water (crosses, dashed) falls well below it.](../../../figures/thermodynamics/thermodynamic-phase-transitions/reduced-vapour-pressure.svg)

By the [Clausius–Clapeyron equation](clausius-clapeyron-equation.md) the logarithm of a vapour pressure is nearly linear in $1/T$. A line through the critical point has the form

$$
\ln p_r = A\left(1 - \frac1{T_r}\right) .
$$

**Worked example: predicting boiling points from argon.** Argon has $T_c = 150.7\unit{K}$, $p_c = 4.863\unit{MPa}$ and boils at $87.3\unit{K}$ under $0.1013\unit{MPa}$. There $\ln p_r = -3.871$ and $1/T_r = 1.726$, so $A = 3.871/0.726 = 5.33$. Now use the *same* $A$ for krypton, with $T_c = 209.5\unit{K}$ and $p_c = 5.525\unit{MPa}$. At one atmosphere $\ln p_r = -3.999$, hence $1/T_r = 1 + 3.999/5.33 = 1.750$ and

$$
T = \frac{209.5}{1.750} = 119.7\unit{K} .
$$

| Fluid | Predicted (K) | Measured (K) |
|---|---|---|
| krypton | $119.7$ | $119.7$ |
| xenon | $164.6$ | $165.1$ |
| methane | $111.1$ | $111.7$ |
| nitrogen | $76.1$ | $77.4$ |
| ammonia | $215$ | $240$ |
| water | $322$ | $373$ |

No data on the boiling of these fluids went in, only their critical points. The noble gases and methane come out within $1\%$ and nitrogen within $2\%$; ammonia and water miss by $10\%$ and $14\%$.

E. A. Guggenheim made such comparisons in 1945, and showed that the densities of coexisting liquid and vapour of eight simple fluids also fall on a common curve.

## Deviations and a third parameter

- **Shape and polarity.** Water and ammonia form hydrogen bonds, and long molecules do not attract like spheres, so $\phi$ is a different function. Kenneth Pitzer introduced in 1955 the **acentric factor** $\omega = -1 - \log_{10}p_r$, with $p_r$ the reduced vapour pressure at $T_r = 0.7$. For simple fluids this $p_r$ is close to $0.1$, so $\omega \approx 0$: the argon line above gives $-0.01$. It is $0.04$ for nitrogen, $0.23$ for carbon dioxide and $0.64$ for ethanol. Charts of $Z$ that use $T_r$, $p_r$ *and* $\omega$ serve for a much wider range of substances.
- **Quantum effects.** Light molecules are not classical. The measure is $\Lambda = h/(\sigma\sqrt{m\varepsilon})$, with $h$ the Planck constant and $m$ the molecular mass: a wavelength compared with the molecular size. It is about $0.19$ for argon but $2.7$ for helium, which deviates strongly, as hydrogen does.
- **Close to the critical point** a different and stronger regularity appears. Critical exponents are shared even by fluids with quite different forces, for reasons explained by the *renormalization group*.

## Common mistakes

- **Comparing at the same $T$ and $p$.** The likeness appears at the same $T_r$ and $p_r$.
- **Using Celsius temperatures in $T_r$.** Ratios need absolute temperatures.
- **Reading the law as "$Z$ is the same number everywhere".** $Z$ varies strongly with the state; it is the *function* $Z(T_r, p_r)$ that is shared.
- **Trusting it for water.** For $T_r = 0.577$, where water boils at one atmosphere, the argon line gives a pressure over four times too high.

## Connections

The page builds on the [van der Waals equation](van-der-waals-equation.md). In engineering the law gives estimates of $Z$ for [real gases](real-gases.md) where measurements are missing. In the [virial equation](virial-equation-of-state.md) it means that the ratio $B/v_c$ is nearly one function of $T_r$.
