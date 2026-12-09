---
id: thermodynamics/second-law/equivalence-of-the-statements-of-the-second-law
title: "Equivalence of the Kelvin-Planck and Clausius statements"
summary: "Proof that violating either statement allows violating the other."
prerequisites: [thermodynamics/second-law/kelvin-planck-statement, thermodynamics/second-law/clausius-statement]
tags: [thermodynamics, second-law, proofs]
aliases: [equivalenza degli enunciati di Kelvin-Planck e Clausius, equivalenza degli enunciati del secondo principio]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The [Kelvin–Planck](kelvin-planck-statement.md) and [Clausius](clausius-statement.md) statements of the second law look different, one about engines and one about heat flow, but each implies the other. They are two faces of the same law.

## If Clausius fails, Kelvin–Planck fails

Suppose a device C violates the Clausius statement: in each cycle it moves heat $Q_c$ from a cold reservoir to a hot one with no work. Run an ordinary engine E between the same reservoirs, adjusted so that it rejects exactly $Q_c$ to the cold reservoir per cycle, while absorbing $Q_h$ from the hot one and doing work $W = Q_h - Q_c$.

The combination C + E: the cold reservoir receives $Q_c$ and gives $Q_c$, so it is unchanged. The net effect is that heat $Q_h - Q_c$ is taken from the hot reservoir and converted entirely into work $W$. This violates the Kelvin–Planck statement.

![Left: a Clausius-violating device combined with an engine acts as a perfect engine. Right: a perfect engine driving a refrigerator acts as a perfect heat pump.](../../../figures/thermodynamics/second-law/equivalence-proof.svg)

## If Kelvin–Planck fails, Clausius fails

Suppose a perfect engine K violates Kelvin–Planck: it takes heat $Q$ from the hot reservoir and converts all of it into work $W = Q$. Use this work to drive an ordinary refrigerator R, which takes heat $Q_c$ from the cold reservoir and delivers $Q_c + W$ to the hot one.

The combination K + R: no work is exchanged with the outside. The hot reservoir loses $Q$ and gains $Q_c + Q$: a net gain of $Q_c$. The cold reservoir loses $Q_c$. The only effect is a transfer of heat $Q_c$ from cold to hot, which violates the Clausius statement.

## Conclusion

Since each violation implies the other, the two statements are logically equivalent. Either can be taken as the second law. From them follow [Carnot's theorem](carnot-theorem.md), the [thermodynamic temperature scale](thermodynamic-temperature-scale.md), the [Clausius inequality](clausius-inequality.md) and [entropy](entropy.md).
