---
id: thermodynamics/second-law/carnot-theorem
title: "Carnot's theorem"
summary: "All reversible engines between two reservoirs have the same efficiency, and none is more efficient."
prerequisites: [thermodynamics/second-law/carnot-cycle, thermodynamics/second-law/equivalence-of-the-statements-of-the-second-law]
tags: [thermodynamics, second-law, efficiency]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"More about Heat Engines\"."
aliases: [teorema di Carnot]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Carnot's theorem** sets the upper limit to the efficiency of any heat engine:

1. No engine operating between two reservoirs can be more efficient than a reversible engine operating between the same reservoirs.
2. All reversible engines operating between the same two reservoirs have the same efficiency.

## Proof of part 1

Suppose an engine X between reservoirs at $T_h$ and $T_c$ had efficiency $\eta_X > \eta_R$, where R is a reversible engine. Run R backwards as a refrigerator, driven by part of the work of X, adjusted so that R delivers to the hot reservoir exactly the heat $Q_h$ that X takes from it. Since $\eta_X > \eta_R$, X produces more work, $\eta_XQ_h$, than R needs, $\eta_RQ_h$.

Net result per cycle: the hot reservoir is unchanged, the combination produces work $(\eta_X - \eta_R)Q_h > 0$, and this work comes from heat taken from the cold reservoir alone. This violates the [Kelvin–Planck statement](kelvin-planck-statement.md). Hence $\eta_X \le \eta_R$.

## Proof of part 2

If R₁ and R₂ are both reversible, applying part 1 with each in the role of X gives $\eta_{R_1} \le \eta_{R_2}$ and $\eta_{R_2} \le \eta_{R_1}$: they are equal.

## Consequence: a universal function

Since all reversible engines between two reservoirs have the same efficiency, whatever the working substance, the ratio $Q_c/Q_h$ for a reversible engine can depend only on the two temperatures. This allows a **substance-independent** definition of temperature, the [thermodynamic temperature scale](thermodynamic-temperature-scale.md), in which

$$
\left(\frac{Q_c}{Q_h}\right)_\text{rev} = \frac{T_c}{T_h}, \qquad \eta_\text{max} = 1 - \frac{T_c}{T_h}
$$

The ideal-gas [Carnot cycle](carnot-cycle.md) shows that this scale coincides with the ideal-gas scale.

## Real engines

Real engines are less efficient than the Carnot limit because of friction, heat flow across finite temperature differences, and heat exchange at varying temperatures. A useful benchmark at maximum power, rather than maximum efficiency, is the Curzon–Ahlborn efficiency $1 - \sqrt{T_c/T_h}$, which is close to the efficiencies of many real power plants.

**Example.** Between $823\unit{K}$ and $303\unit{K}$: Carnot $63\,\%$, Curzon–Ahlborn $1 - \sqrt{0.368} \approx 39\,\%$, close to a real plant's $40\,\%$.
