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
  - title: "Carnot's theorem (thermodynamics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carnot%27s_theorem_(thermodynamics)"
    license: "CC-BY-SA-4.0"
    note: "Statement of the theorem, proof by contradiction, and why fuel cells are not limited by it."
  - title: "Endoreversible thermodynamics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Endoreversible_thermodynamics"
    license: "CC-BY-SA-4.0"
    note: "Assumptions and history of the maximum-power efficiency; temperatures and efficiencies of the three power plants."
aliases: [teorema di Carnot]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The [Carnot cycle](carnot-cycle.md) with an ideal gas has efficiency $1 - T_c/T_h$. Could a cleverer engine do better, with steam, with a rubber band, with some fluid not yet discovered? **Carnot's theorem** says no, and it says so without examining a single one of them. The argument is a trap. If some engine beat a reversible one, we could use it to drive the reversible one backwards, putting all the heat back where it came from, and still have work left over. That would be work from nothing but a single body's heat, which the second law forbids. The best engine is therefore not a particular design but a property: reversibility.

## The theorem

Consider engines working in cycles between the same two reservoirs, at absolute temperatures $T_h > T_c$ (in kelvins). Per cycle an engine absorbs heat $Q_h$ from the hot reservoir, does work $W$ and rejects $Q_c = Q_h - W$ to the cold one, all in joules; its efficiency is $\eta = W/Q_h$, a pure number.

1. **No engine is more efficient than a reversible engine** between the same two reservoirs.
2. **All reversible engines** between the same two reservoirs have the same efficiency.

An engine is **reversible** if its cycle can be run backwards with every exchange exactly reversed: it then takes $Q_c$ from the cold reservoir, consumes $W$ and delivers $Q_h$ to the hot one. This requires no friction and no heat flow across a finite temperature difference.

## Proof

**Part 1.** Let R be a reversible engine with efficiency $\eta_R$ and let X be any engine, with efficiency $\eta_X$. Suppose that $\eta_X > \eta_R$.

1. Scale R so that it exchanges with the hot reservoir the same heat $Q_h$ per cycle as X. This can be done by changing its size, or by letting the two engines run different numbers of cycles.
2. Run R backwards. It delivers $Q_h$ to the hot reservoir and needs work $W_R = \eta_RQ_h$.
3. X takes $Q_h$ from the hot reservoir and produces $W_X = \eta_XQ_h$. Since $\eta_X > \eta_R$, this is more than R needs. Let X drive R.
4. Add up. The hot reservoir loses $Q_h$ and gains $Q_h$: no change. The net work left over is

$$
W_X - W_R = (\eta_X - \eta_R)\,Q_h > 0 .
$$

5. The cold reservoir gains $(1 - \eta_X)Q_h$ from X and loses $(1 - \eta_R)Q_h$ to R, a net loss of $(\eta_X - \eta_R)Q_h$. This is just the work produced.

The pair runs in a cycle, takes heat from one reservoir only and turns all of it into work. The [Kelvin–Planck statement](kelvin-planck-statement.md) says that this is impossible, so the supposition was wrong and $\eta_X \le \eta_R$.

**Part 2.** Let R₁ and R₂ both be reversible. Using part 1 with R₁ as X gives $\eta_{R_1} \le \eta_{R_2}$. Exchanging the roles gives $\eta_{R_2} \le \eta_{R_1}$. Hence they are equal.

**When does equality hold?** If $\eta_X = \eta_R$, the pair above leaves no work and no heat behind: everything is back where it started. So R has completely undone what X did, which means that X was itself reversible. An irreversible engine is therefore *strictly* less efficient.

![Left: a supposed engine X with efficiency 0.60 between 600 K and 300 K drives a reversible engine R, of efficiency 0.50, backwards. Right: the net effect is 100 J of work obtained from the cold reservoir alone, which the second law forbids.](../../../figures/thermodynamics/second-law/carnot-theorem-proof.svg)

## The numbers behind the proof

The figure uses $T_h = 600\unit{K}$ and $T_c = 300\unit{K}$, for which a reversible engine has $\eta_R = 1 - 300/600 = 0.50$. An inventor claims $\eta_X = 0.60$. With $Q_h = 1000\unit{J}$:

- X absorbs $1000\unit{J}$, does $600\unit{J}$ of work and rejects $400\unit{J}$;
- R in reverse needs $500\unit{J}$ of work, takes $500\unit{J}$ from the cold reservoir and returns $1000\unit{J}$ to the hot one;
- together: hot reservoir $0$, work $600 - 500 = 100\unit{J}$, cold reservoir $400 - 500 = -100\unit{J}$.

Energy is conserved at every step, so no mistake shows up in the energy accounts. The claim fails only because the $100\unit{J}$ come from a single reservoir. If the inventor claimed $0.45$ instead, X would supply $450\unit{J}$, R would lack $50\unit{J}$ to run, and there would be no contradiction.

## The value of the limit

Part 2 says that the efficiency of a reversible engine depends on the two reservoirs and on nothing else. So we may compute it for whichever reversible engine is easiest, the ideal-gas Carnot cycle, and the answer is valid for all:

$$
\eta \le \eta_\text{C} = 1 - \frac{T_c}{T_h}, \qquad \left(\frac{Q_c}{Q_h}\right)_\text{rev} = \frac{T_c}{T_h} .
$$

Since the ratio $Q_c/Q_h$ is the same for every substance, it can even be used to *define* temperature; this is the [thermodynamic temperature scale](thermodynamic-temperature-scale.md). For any engine, $1 - Q_c/Q_h \le 1 - T_c/T_h$ can be rearranged as

$$
\frac{Q_h}{T_h} - \frac{Q_c}{T_c} \le 0,
$$

the two-reservoir form of the [Clausius inequality](clausius-inequality.md).

**More than two temperatures.** Real cycles absorb heat over a range of temperatures. The general Clausius inequality still gives a bound. If all the heat is taken in at temperatures no higher than $T_h$ and rejected at temperatures no lower than $T_c$, then the sum of $\delta Q/T$ is at least $Q_h/T_h$ over the heat taken in and at most $Q_c/T_c$ over the heat rejected. The first sum cannot exceed the second, so again $Q_h/T_h \le Q_c/T_c$ and $\eta \le 1 - T_c/T_h$. The Carnot value between the *extreme* temperatures is a ceiling for every cycle.

## Real engines

Real engines fall short because of friction, heat flowing across finite temperature differences, and heat taken in below the peak temperature. A reversible engine would also be infinitely slow. A simple model asks instead for the efficiency at **maximum power**, assuming that the only irreversibility is the heat flow into and out of the engine, proportional to the temperature difference. The result, usually named after Curzon and Ahlborn (1975) although others found it earlier, is

$$
\eta_\text{mp} = 1 - \sqrt{\frac{T_c}{T_h}} .
$$

| Plant | $T_h$ / K | $T_c$ / K | Carnot | Maximum power | Observed |
|---|---|---|---|---|---|
| West Thurrock, coal | $838$ | $298$ | $0.64$ | $0.40$ | $0.36$ |
| CANDU, nuclear | $573$ | $298$ | $0.48$ | $0.28$ | $0.30$ |
| Larderello, geothermal | $523$ | $353$ | $0.33$ | $0.18$ | $0.16$ |

The middle formula is a useful estimate, not a law: the nuclear plant exceeds it. None of them exceeds the Carnot value.

## Common mistakes

- **Applying the limit to every energy converter.** It concerns engines that take in *heat*. An electric motor, a water turbine or a fuel cell, which converts chemical energy directly, is not bound by $1 - T_c/T_h$, though the second law still applies to it.
- **"Reversible engines are all equally efficient, always."** Only between the same two reservoirs.
- **Thinking that the working fluid matters.** It affects power, size, cost and how close one gets to the limit, not the limit itself.
- **Checking a claim only by energy conservation.** As the example shows, an impossible engine can balance its books perfectly.
- **Using Celsius temperatures** in the ratio $T_c/T_h$.

**Limiting cases.** For $T_c \to T_h$ the bound goes to zero, and for $T_c \to 0$ it goes to one. Both agree with the Kelvin–Planck statement, since a cold side at exactly $T = 0$ cannot be reached.

## Connections

This page builds on the [Carnot cycle](carnot-cycle.md) and on the [equivalence of the two statements](equivalence-of-the-statements-of-the-second-law.md) of the second law. It leads to the [thermodynamic temperature scale](thermodynamic-temperature-scale.md) and the [Clausius inequality](clausius-inequality.md), and through the latter to [entropy](entropy.md).
