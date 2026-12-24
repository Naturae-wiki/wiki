---
id: thermodynamics/second-law/equivalence-of-the-statements-of-the-second-law
title: "Equivalence of the Kelvin-Planck and Clausius statements"
summary: "Proof that violating either statement allows violating the other."
prerequisites: [thermodynamics/second-law/kelvin-planck-statement, thermodynamics/second-law/clausius-statement]
tags: [thermodynamics, second-law, proofs]
references:
  - title: "Second law of thermodynamics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Second_law_of_thermodynamics"
    license: "CC-BY-SA-4.0"
    note: "Equivalence of the Clausius and Kelvin statements: a Kelvin-violating engine joined to a reversed engine moves heat from cold to hot."
aliases: [equivalenza degli enunciati di Kelvin-Planck e Clausius, equivalenza degli enunciati del secondo principio]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The second law comes in two famous versions that seem to talk about different things. The [Kelvin–Planck statement](kelvin-planck-statement.md) is about engines: no cyclic machine turns heat from one reservoir entirely into work. The [Clausius statement](clausius-statement.md) is about heat flow: no cyclic machine has as its only effect the transfer of heat from cold to hot. This page proves that they are the same law. The picture to keep in mind is a pair of locks opened by one key. Whoever found a way to break either statement could, with ordinary equipment, break the other the same afternoon.

## What has to be proved

Write KP for the Kelvin–Planck statement and Cl for the Clausius statement. To say that they are **equivalent** means that each implies the other. It is easier to argue about machines that exist than about machines that do not, so we use the *contrapositive*: "Cl implies KP" is logically the same as "if KP is false, then Cl is false".

| To prove | we assume | and build |
|---|---|---|
| KP implies Cl | a device C that breaks Cl | a device that breaks KP |
| Cl implies KP | a device K that breaks KP | a device that breaks Cl |

In both proofs two reservoirs are present, at absolute temperatures $T_h > T_c$. All heats and works are positive numbers, in joules, for a whole number of cycles, and the arrows in the figures give the directions. The only other tools are the [first law](../first-law/first-law-of-thermodynamics.md) and the existence of ordinary, imperfect [engines and refrigerators](refrigerators-and-heat-pumps.md).

## If Clausius fails, Kelvin–Planck fails

Suppose a device C moves heat $Q_c$ from the cold to the hot reservoir in each cycle, with no work and no other effect. Next to it, run an ordinary engine E. It absorbs $Q_h$ from the hot reservoir, does work $W$ and rejects heat to the cold one. Choose its size so that it rejects exactly $Q_c$. The first law for E gives

$$
W = Q_h - Q_c > 0 .
$$

Now treat C and E as one machine.

- **Cold reservoir:** it gives $Q_c$ to C and receives $Q_c$ from E. No net change.
- **Hot reservoir:** it receives $Q_c$ from C and gives $Q_h$ to E. Net loss $Q_h - Q_c$.
- **Work delivered:** $W = Q_h - Q_c$.

C and E have both returned to their initial states. The only effect is that heat $Q_h - Q_c$ from a single reservoir has become an equal amount of work, which breaks the Kelvin–Planck statement.

![Left: a Clausius-violating device combined with an engine acts as a perfect engine. Right: a perfect engine driving a refrigerator acts as a perfect heat pump.](../../../figures/thermodynamics/second-law/equivalence-proof.svg)

## If Kelvin–Planck fails, Clausius fails

Suppose an engine K takes heat $Q$ from the hot reservoir and turns all of it into work, $W = Q$, with no other effect. Use this work to drive an ordinary refrigerator R, which takes $Q_c$ from the cold reservoir. By the first law R delivers $Q_c + W = Q_c + Q$ to the hot reservoir. For K and R together:

- **Work:** what K produces, R consumes. None is exchanged with the outside.
- **Hot reservoir:** it gives $Q$ and receives $Q_c + Q$. Net gain $Q_c$.
- **Cold reservoir:** net loss $Q_c$.

The only effect is the transfer of $Q_c$ from cold to hot, which breaks the Clausius statement. With both halves proved, the two statements stand or fall together.

**A shorter route.** For this half the refrigerator is not even needed. Whatever reservoir K draws its heat $Q$ from, choose a hotter body as the second one, so that K works on the *cold* side of the pair. Spend the work $W = Q$ on turning a paddle or rubbing a brake in contact with the hotter body. Friction converts all the work into heat for that body. The net effect is again heat $Q$ carried from cold to hot, with nothing else changed.

## Worked example with numbers

Take reservoirs at $500$ and $300\unit{K}$, and ideal machines between them. Such an engine has efficiency $1 - 300/500 = 0.40$: from $1000\unit{J}$ it makes $400\unit{J}$ of work and rejects $600\unit{J}$. Run backwards, it is a refrigerator that uses $400\unit{J}$ to lift $600\unit{J}$ and delivers $1000\unit{J}$.

![Two sums of machines between reservoirs at 500 K and 300 K. Top: a device C carrying 600 J from cold to hot without work, plus an engine taking 1000 J, giving 400 J of work and rejecting 600 J, equals a machine turning 400 J of heat entirely into work. Bottom: a perfect engine K turning 400 J into work, plus a refrigerator using it to lift 600 J, equals a machine carrying 600 J from cold to hot without work. Dashed circles mark impossible devices.](../../../figures/thermodynamics/second-law/equivalence-energy-ledger.svg)

In the top row of the figure, the flows at the cold reservoir cancel ($600 - 600$), while at the hot one $1000 - 600 = 400\unit{J}$ are drawn and appear as work. In the bottom row the work cancels ($400 - 400$), and the hot reservoir gains $1000 - 400 = 600\unit{J}$, all from the cold one.

**Check with entropy.** A reservoir at $T$ that gains heat $Q$ gains [entropy](entropy.md) $Q/T$. For the two forbidden devices the totals per cycle are

$$
\Delta S_\text{C} = \frac{600}{500} - \frac{600}{300} = -0.80\unit{J/K}, \qquad
\Delta S_\text{K} = -\frac{400}{500} = -0.80\unit{J/K}.
$$

They agree, as they must: the ideal engine and refrigerator are reversible and add nothing, so combining cannot change the total. Both violations are the same one, a decrease of the total entropy, seen from two sides. This check uses results that are themselves derived from the second law, so it illustrates the proof but does not replace it.

## The fine print

**Matching the heats.** Can E always be made to reject exactly $Q_c$? Yes. An engine can be built larger or smaller, which scales all its heats and its work together. Alternatively, run C for $m$ cycles and E for $n$, with the whole numbers chosen so that the totals match as closely as desired.

**No need for ideal machines.** The proof never uses the efficiency of E or R. A wasteful engine does as well, provided that it gives *some* work. This matters, because the efficiency limit is [Carnot's theorem](carnot-theorem.md), which is derived afterwards; using it here would be circular.

**Cycles.** Both statements speak of devices that return to their initial state, and so do the combinations. Without that condition the argument collapses: an expanding gas turns heat entirely into work once, and breaks nothing.

**What equivalence does not show.** The proof does not show that either statement is *true*. It shows that they have the same truth value. That neither has ever been seen to fail is a fact of experience.

## Common mistakes

- **"The proof shows such devices can be built."** It shows that *if* one kind existed, so would the other.
- **Proving one half and stopping.** One half gives an implication in one direction only.
- **Cancelling heats at different reservoirs.** $Q_c$ taken from the cold body and $Q_c$ given to the hot one do not cancel. Do the accounts for each reservoir separately.
- **Reading Cl as "heat never goes from cold to hot".** R does just that, legally, because work is supplied.

**A limit.** The argument is about ordinary bodies, which have positive absolute temperatures. For special systems prepared at *negative* temperatures, such as some nuclear spins, the Kelvin–Planck statement has to be reworded and the simple equivalence no longer holds.

## Connections

This page builds on the [Kelvin–Planck](kelvin-planck-statement.md) and [Clausius](clausius-statement.md) statements. Because they are equivalent, later proofs may use whichever is handier: [Carnot's theorem](carnot-theorem.md) and the [Clausius inequality](clausius-inequality.md) appeal to one of them, and from these follow the [thermodynamic temperature scale](thermodynamic-temperature-scale.md) and [entropy](entropy.md). The trick of joining two machines and cancelling a reservoir returns in each of those proofs. Both statements are finally contained in the [principle of increase of entropy](principle-of-increase-of-entropy.md).
