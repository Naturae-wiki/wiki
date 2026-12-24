---
id: physical-chemistry/photochemistry/excited-state-quenching
title: "Excited-state quenching"
summary: "How collisions shorten the lifetime of excited molecules, the Stern-Volmer equation, and static against dynamic quenching."
prerequisites: [physical-chemistry/photochemistry/fluorescence-and-phosphorescence, physical-chemistry/chemical-kinetics/integrated-rate-laws]
tags: [photochemistry, quenching, stern-volmer, fluorescence, excited-states]
aliases: ["Quenching degli stati eccitati", "Equazione di Stern-Volmer", "Spegnimento della fluorescenza"]
references:
  - title: "Stern–Volmer relationship"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stern%E2%80%93Volmer_relationship"
    license: "CC-BY-SA-4.0"
    note: "Quantities in the equation (intensities, lifetime without quencher, quencher rate constant), diffusion limit, oxygen sensors; the formulas were derived here."
  - title: "Fluorescence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fluorescence"
    license: "CC-BY-SA-4.0"
    note: "Collisional quenching as a non-radiative path; oxygen as a very efficient quencher because of its triplet ground state."
  - title: "Chemistry 2e, Solubility"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68782/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solubility of oxygen in water at 20 °C and 101.3 kPa, from which the concentration under air is computed with Henry's law."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Dissolve a fluorescent dye in water, add a little potassium iodide, and the glow can become weaker, although the dye is still there and nothing seems to have reacted. An excited dye molecule that bumps into an iodide ion loses its energy without emitting light. The ion has **quenched** it.

Quenching is a race between two clocks. The excited molecule has its own lifetime, after which it would shine or relax by itself. The quencher needs a certain time to find it. If the quencher usually arrives first, the light disappears. As the lifetime can be measured, the brightness tells how fast the partners meet: quenching turns a fluorescent molecule into a stopwatch for collisions on the scale of nanoseconds. There is a second way to lose light, in which the partners are already together before the photon arrives, and much of the practical work consists in telling the two apart.

## Dynamic quenching: one more exit

Let F be the fluorescent molecule, $\mathrm{F^*}$ its excited state and Q the **quencher**. Without Q, $\mathrm{F^*}$ decays with a total first-order constant $k_0$, the sum of the constants of [fluorescence, internal conversion and intersystem crossing](fluorescence-and-phosphorescence.md). Its lifetime is $\tau_0 = 1/k_0$. With Q there is an additional bimolecular step,

$$
\mathrm{F^* + Q \rightarrow F + Q}
$$

with rate constant $k_\text{q}$ in $\mathrm{L\,mol^{-1}\,s^{-1}}$. This is **dynamic** or **collisional quenching**. Q is written unchanged on the right, though it may take over the energy for a while.

Excited molecules are always very few compared with Q, so $[\mathrm{Q}]$ stays constant, and the step behaves as first order with constant $k_\text{q}[\mathrm{Q}]$. After a short flash

$$
\frac{\dd[\mathrm{F^*}]}{\dd t} = -\left(k_0+k_\text{q}[\mathrm{Q}]\right)[\mathrm{F^*}]
$$

This is a [first-order rate law](../chemical-kinetics/integrated-rate-laws.md), so the decay is exponential with a shorter lifetime $\tau$:

$$
[\mathrm{F^*}] = [\mathrm{F^*}]_0\,e^{-t/\tau},
\qquad
\frac1\tau = \frac1{\tau_0}+k_\text{q}[\mathrm{Q}]
$$

## The Stern-Volmer equation

Multiply the last formula by $\tau_0$:

$$
\frac{\tau_0}{\tau} = 1+k_\text{q}\tau_0[\mathrm{Q}]
$$

Now consider the brightness under steady light. The quantum yields without and with Q are $\Phi_0 = k_\text{F}\tau_0$ and $\Phi = k_\text{F}\tau$, where $k_\text{F}$ is the constant of light emission, which Q does not alter. If the same light is absorbed in both experiments, the measured intensities $F_0$ and $F$ are proportional to these yields, and

$$
\frac{F_0}{F} = \frac{\Phi_0}{\Phi} = \frac{\tau_0}{\tau} = 1+K_\text{D}[\mathrm{Q}],
\qquad
K_\text{D} = k_\text{q}\tau_0
$$

This is the **Stern-Volmer equation**, named after Otto Stern and Max Volmer. A plot of $F_0/F$ against $[\mathrm{Q}]$ is a straight line through $1$. Its slope $K_\text{D}$, in $\mathrm{L/mol}$, is the *Stern-Volmer constant*.

*Units:* $\mathrm{(L\,mol^{-1}\,s^{-1})\times s = L/mol}$, so $K_\text{D}[\mathrm{Q}]$ is a pure number. *Limits:* with $[\mathrm{Q}] = 0$ the ratio is $1$. At $[\mathrm{Q}] = 1/K_\text{D}$ exactly half of the light is lost, because then $k_\text{q}[\mathrm{Q}] = k_0$ and the two clocks run equally fast.

The slope contains two factors. A strong effect may mean an efficient quencher, or simply an excited state that waits a long time. To find $k_\text{q}$, $\tau_0$ must be measured separately.

**How large can $k_\text{q}$ be?** The partners must first diffuse to each other. In water at $25\,^\circ\mathrm{C}$ this limits $k_\text{q}$ to roughly $7\times10^{9}\unit{L\,mol^{-1}\,s^{-1}}$ for molecules of similar size, and somewhat more for a small mobile partner such as $\mathrm{O_2}$. A smaller value means that only a fraction of the encounters is effective.

## Static quenching: dark before the light arrives

Suppose instead that F and Q form a complex in the ground state, $\mathrm{F + Q \rightleftharpoons FQ}$, and that FQ does not fluoresce. The equilibrium constant, here kept with its unit, is

$$
K_\text{S} = \frac{[\mathrm{FQ}]}{[\mathrm{F}][\mathrm{Q}]}
$$

The total concentration of the dye is $[\mathrm{F}]_\text{tot} = [\mathrm{F}]+[\mathrm{FQ}] = [\mathrm{F}]\left(1+K_\text{S}[\mathrm{Q}]\right)$, where $[\mathrm{Q}]$ is the free quencher. If F and FQ absorb the exciting light equally, the light emitted is proportional to the fraction of dye that is free, and

$$
\frac{F_0}{F} = \frac{[\mathrm{F}]_\text{tot}}{[\mathrm{F}]} = 1+K_\text{S}[\mathrm{Q}]
$$

The formula has exactly the same shape as before, with a different meaning. This is **static quenching**. The free molecules that are left behave as if Q did not exist, so their lifetime does not change: $\tau = \tau_0$.

If both mechanisms act together, the complex removes a fraction of the dye first and collisions act on the rest. The two factors multiply:

$$
\frac{F_0}{F} = \left(1+K_\text{D}[\mathrm{Q}]\right)\left(1+K_\text{S}[\mathrm{Q}]\right)
$$

The product contains a term in $[\mathrm{Q}]^2$, so the plot curves upwards.

![Computed Stern-Volmer plots with a dynamic constant of 50 L/mol and a static constant of 30 L/mol. Left: intensity ratio; dynamic (dashed) and static (dotted) quenching both give straight lines, and the two together (solid) curve upwards. Right: lifetime ratio; static quenching leaves it equal to 1, and only the dynamic part appears.](../../../figures/physical-chemistry/photochemistry/stern-volmer-plots.svg)

## Telling them apart

A straight line in the left panel does not reveal its origin. Three further tests do.

| Test | Dynamic | Static |
|---|---|---|
| lifetime with Q | becomes shorter | unchanged |
| higher temperature | usually stronger: faster diffusion | usually weaker: the complex dissociates |
| absorption spectrum of F | unchanged | often changed by the complex |

The lifetime is the decisive one. The temperature test assumes that binding releases heat, which is common but not general.

## Worked example

A dye has $\tau_0 = 10.0\unit{ns}$. With $[\mathrm{Q}] = 0.0100\unit{mol/L}$ the lifetime falls to $6.67\unit{ns}$, and the intensity to $F_0/F = 1.75$ (invented data). What is happening?

1. **From the lifetimes:** $\tau_0/\tau = 1.50$, so $K_\text{D} = 0.50/0.0100 = 50\unit{L/mol}$.
2. **Quenching constant:** $k_\text{q} = K_\text{D}/\tau_0 = 50/(1.00\times10^{-8}) = 5.0\times10^{9}\unit{L\,mol^{-1}\,s^{-1}}$. This is close to the diffusion limit: most encounters quench.
3. **Remaining factor:** the intensity falls more than the lifetime, by $1.75/1.50 = 1.167$. So there is a static part, with $K_\text{S} = 0.167/0.0100 = 17\unit{L/mol}$.

*Check:* $(1+0.50)(1+0.167) = 1.75$. Someone who had measured only the intensity and assumed collisions would have found $k_\text{q} = 0.75/(0.0100\times10^{-8}) = 7.5\times10^{9}\unit{L\,mol^{-1}\,s^{-1}}$, too large by half.

**Oxygen: the unwanted quencher.** At $20\,^\circ\mathrm{C}$ water under pure oxygen at $101.3\unit{kPa}$ dissolves $1.38\times10^{-3}\unit{mol/L}$. Under air, where oxygen has a partial pressure of about $20.7\unit{kPa}$, Henry's law gives $1.38\times10^{-3}\times20.7/101.3 = 2.8\times10^{-4}\unit{mol/L}$. Compare two excited states with plausible constants:

- a singlet with $\tau_0 = 5\unit{ns}$ and $k_\text{q} = 1\times10^{10}\unit{L\,mol^{-1}\,s^{-1}}$: $F_0/F = 1.014$, a loss of little more than $1\%$;
- a triplet with $\tau_0 = 1\unit{ms}$ and $k_\text{q} = 2\times10^{9}\unit{L\,mol^{-1}\,s^{-1}}$: $\tau_0/\tau\approx 565$, so its light is practically gone.

The same air is harmless to one and fatal to the other. The difference comes from the waiting time, not from the quencher, whose constant is even smaller in the second case. This is why phosphorescence in solution is usually measured after removing oxygen. The effect is also useful: the brightness or the lifetime of a long-lived dye measures the oxygen around it, the principle of optical oxygen sensors.

## What happens in the encounter

The word "quenching" describes the result. Several mechanisms lead to it.

- **Energy transfer:** F returns to its ground state and Q is excited, if Q has a state of suitable energy.
- **Electron transfer:** one electron passes between $\mathrm{F^*}$ and Q. An excited molecule is both a better oxidant and a better reductant than in its ground state. The electron often comes back quickly, restoring F and Q.
- **Enhanced intersystem crossing:** heavy atoms such as iodine, or a molecule with unpaired electrons such as $\mathrm{O_2}$, help the excited molecule change its spin and leave the emitting singlet.

## Common mistakes and limits

- **Taking a straight plot as proof of collisions.** Static quenching is linear too.
- **Forgetting that intensity can fall for other reasons.** If Q absorbs the exciting or the emitted light, F looks quenched when it is only shaded. Lifetimes do not suffer from this.
- **Comparing Stern-Volmer constants as if they were quenching efficiencies.** Divide by $\tau_0$ first.
- **Writing $\tau_0/\tau$ for a mixture.** If some molecules are accessible to Q and others are buried, for example inside a protein, the decay is no longer a single exponential and the plot bends *downwards*, towards the axis.
- **Using the equation at very high** $[\mathrm{Q}]$. Then some quenchers are already next to F when it is excited, the idea of an average waiting time fails, and the plot rises above the line even without a complex.

## Connections

This page adds a bimolecular exit to the scheme of [fluorescence and phosphorescence](fluorescence-and-phosphorescence.md) and uses the [integrated first-order law](../chemical-kinetics/integrated-rate-laws.md). The upper limit of $k_\text{q}$ is derived in *diffusion-controlled reactions*. Quenching that needs no contact, through the interaction of two transition dipoles, is *resonance energy transfer*; the rate of quenching by electron transfer is the subject of *Marcus theory of electron transfer*. Unwanted quenching is also a source of error in *fluorescence spectroscopy*.
