---
id: structural-engineering/structural-analysis/structural-loads-and-safety
title: "Structural loads and safety"
summary: "Permanent, variable and accidental loads, characteristic values, partial safety factors and limit states."
prerequisites: [structural-engineering/strength-of-materials/axial-loading, probability-and-statistics/probability/gaussian-distribution]
tags: [structural-safety, loads, limit-states, reliability]
aliases: [azioni sulle costruzioni, stati limite, coefficienti parziali di sicurezza]
references:
  - title: "Limit state design"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Limit_state_design"
    license: "CC-BY-SA-4.0"
    note: "Definition of a limit state, serviceability, factors chosen from statistics and a pre-selected probability of failure, and typical load factors 1.4 (dead) and 1.6 (highly variable)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Nobody knows exactly how heavy the furniture in a flat will be in thirty years, how strong next winter's storm will be, or how strong the particular steel bar delivered to the site is. Yet the designer must decide today how thick the bar should be. Structural safety is the art of making that decision under uncertainty. The idea is simple: use a pessimistic estimate of the load, a pessimistic estimate of the strength, and require that even then the strength is enough. The rest is deciding how pessimistic to be, and against which kinds of failure.

## Kinds of load

Codes speak of **actions**, because not everything that stresses a structure is a force. They are sorted by how they vary in time, since this decides how uncertain they are and how likely they are to act together.

- **Permanent actions** $G$: the weight of the structure and of fixed parts such as floors and walls. They are nearly constant and can be computed from drawings and densities.
- **Variable actions** $Q$: people, furniture, traffic, snow, wind, temperature changes. They come and go, and their largest value during the life of the building is uncertain.
- **Accidental actions** $A$: explosions, vehicle impact, fire. They are unlikely, short and severe. Local damage is accepted, but it must not spread into a disproportionate collapse.
- **Earthquakes** are usually treated as a class of their own, because the forces depend on the mass and stiffness of the structure itself: see [earthquake response](earthquake-response-of-structures.md).

A load can also be spread over an area (in $\mathrm{kN/m^2}$), along a line ($\mathrm{kN/m}$) or concentrated ($\mathrm{kN}$). The analysis turns loads into **load effects** $E$: an axial force, a bending moment, a deflection.

## Characteristic values

A **characteristic value** is a representative value with a stated small probability of being exceeded on the unfavourable side.

For a material strength it is commonly the $5\%$ fractile: 5 specimens in 100 are weaker. If the strength $f$ follows a [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) with mean $\mu_f$ and coefficient of variation $V_f = \sigma_f/\mu_f$, then

$$
f_k = \mu_f - 1.645\,\sigma_f = \mu_f\,(1 - 1.645\,V_f) ,
$$

because $\Phi(-1.645) = 0.05$. Here the subscript $k$ stands for characteristic.

For a climatic load it is often the value exceeded in a given year with probability $p = 0.02$. Its mean **return period** is $1/p = 50$ years. This does not mean "once every 50 years, regularly". If the years are independent, the probability of at least one exceedance in $n$ years is

$$
1 - (1 - p)^n , \qquad 1 - 0.98^{50} = 0.64 .
$$

During 50 years it is more likely than not that the characteristic value is exceeded. More margin is needed, and it comes from the partial factors.

## Limit states and partial factors

A **limit state** is a condition beyond which the structure no longer meets a design requirement. There are two families.

- **Ultimate limit states** concern safety: rupture, buckling, overturning, fatigue.
- **Serviceability limit states** concern use: excessive deflection, visible cracks, unpleasant vibration.

For ultimate states the characteristic loads are multiplied by factors $\gamma_G$ and $\gamma_Q$, and the characteristic strength is divided by $\gamma_M$. These numbers without units are the **partial safety factors**. For a persistent situation, a common form of the check is

$$
E_d = \gamma_G G_k + \gamma_Q Q_{k,1} + \sum_{i>1}\gamma_Q\,\psi_{0,i}\,Q_{k,i} \;\le\; R_d = \frac{R_k}{\gamma_M} ,
$$

where $G_k$ and $Q_k$ are read as the effects of those loads and $d$ stands for design. The leading variable load $Q_{k,1}$ enters in full. The others are reduced by combination factors $\psi_0 < 1$, since it is unlikely that the strongest wind and the heaviest snow arrive together. Each variable load is tried in turn as the leading one.

Values differ between countries and editions. As an example, the European standard EN 1990 recommends $\gamma_G = 1.35$ and $\gamma_Q = 1.5$ in the usual strength check. The variable load gets the larger factor because it is the less certain. A single overall safety factor could not make this distinction.

When a permanent load *helps*, the pessimistic choice is reversed. Let a weight of $120\unit{kN}$ resist an uplift by wind of $100\unit{kN}$. Unfactored, the net force is $20\unit{kN}$ downward, which looks safe. With factors of $0.9$ on the favourable weight and $1.5$ on the wind, it is $0.9\times120 - 1.5\times100 = -42\unit{kN}$: an anchor is needed.

## Worked example: a steel hanger

A round steel hanger $3.0\unit{m}$ long carries a floor. The characteristic axial forces are $G_k = 80\unit{kN}$ and $Q_k = 60\unit{kN}$. The steel has $f_{yk} = 275\unit{MPa}$ and $E = 210\unit{GPa}$. Take $\gamma_M = 1.0$, a value often used for yielding of a steel section.

**Ultimate state.**

$$
E_d = 1.35\times80 + 1.5\times60 = 108 + 90 = 198\unit{kN}, \qquad
A \ge \frac{198\,000}{275} = 720\unit{mm^2} .
$$

This requires a diameter of $30.3\unit{mm}$. Choose $32\unit{mm}$, with $A = 804\unit{mm^2}$ and $R_d = 804\times275 = 221\unit{kN}$. The utilisation is $198/221 = 0.90$. A threaded end would need its own check with the smaller net area.

**Serviceability.** Here the loads are not magnified: $E_k = 80 + 60 = 140\unit{kN}$. The stress is $174\unit{MPa}$ and, by the formula for [axial loading](../strength-of-materials/axial-loading.md), the hanger stretches by

$$
\delta = \frac{NL}{EA} = \frac{140\,000\times3000}{210\,000\times804} = 2.5\unit{mm} .
$$

## How safe is it?

Let the resistance $R$ and the load effect $S$ be independent Gaussian variables. Failure means $Z = R - S < 0$. A difference of independent Gaussians is Gaussian, with mean $\mu_R - \mu_S$ and variance $\sigma_R^2 + \sigma_S^2$. Therefore

$$
P_f = P(Z < 0) = \Phi(-\beta), \qquad \beta = \frac{\mu_R - \mu_S}{\sqrt{\sigma_R^2 + \sigma_S^2}} .
$$

The **reliability index** $\beta$ counts how many standard deviations separate the mean of $Z$ from failure.

For the hanger we must assume statistics, and these are illustrative. If $V_f = 0.07$, the mean yield stress is $275/(1 - 0.115) = 311\unit{MPa}$, so $\mu_R = 250\unit{kN}$. Uncertainty in the dimensions and in the model raises the spread to, say, $\sigma_R = 25\unit{kN}$. Let the permanent force be $80\pm8\unit{kN}$ and the largest variable force in 50 years $65\pm13\unit{kN}$. Then $\mu_S = 145\unit{kN}$ and $\sigma_S = \sqrt{8^2 + 13^2} = 15.3\unit{kN}$, and

$$
\beta = \frac{250 - 145}{\sqrt{25^2 + 15.3^2}} = 3.58, \qquad P_f = 1.7\times10^{-4} .
$$

![Probability densities of the load effect and of the resistance of the hanger. The vertical lines mark the characteristic load effect, the design load effect and the design resistance, in kN. Failure needs an unusually large load together with an unusually low resistance, in the region where the two curves overlap.](../../../figures/structural-engineering/structural-analysis/load-and-resistance-distributions.svg)

The mean resistance is $1.72$ times the mean load, but this ratio alone does not measure safety: with wider distributions the same ratio would give a larger $P_f$. The result also depends on the assumed shape of the tails. With lognormal variables of the same means and spreads, $\beta = 3.76$ and $P_f = 8.4\times10^{-5}$, half as much. Such numbers are good for comparing designs and for choosing partial factors, and should not be read as observed frequencies of collapse. They leave out gross human error.

**Limiting case.** If all scatter vanished, $\beta \to \infty$ whenever $\mu_R > \mu_S$, and any margin would do. Safety factors exist because of uncertainty.

## Common mistakes and limits

- **Magnifying loads twice.** Compare design values with design values. Do not use a factored load with an allowable stress that already contains a safety factor.
- **Using ultimate loads for deflections.** Serviceability checks use unfactored or reduced combinations.
- **Assuming that more load is always worse.** Loading one span of a [continuous beam](statically-indeterminate-structures.md) can be more severe than loading both, so several arrangements must be tried.
- **Checking members alone.** A structure should also be robust: ductile, tied together, and able to carry its load by another path if one part is lost.
- **Taking factors from memory.** Those above are examples. A real design follows the code in force and is the responsibility of a qualified engineer.

The same reasoning supports [wind](wind-effects-on-structures.md) and [reinforced concrete](reinforced-concrete-beams.md) design, and in machines it becomes [reliability engineering](../../mechanical-engineering/manufacturing-and-reliability/reliability-engineering.md).
