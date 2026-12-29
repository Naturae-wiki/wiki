---
id: evolutionary-biology/mechanisms-of-evolution/evolutionary-game-theory
title: "Evolutionary game theory"
summary: "Strategies whose success depends on what others do: the hawk–dove game, evolutionarily stable strategies and replicator dynamics."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/modes-of-selection, differential-equations/ordinary-differential-equations/stability-of-ode-solutions]
tags: [game-theory, frequency-dependence, evolutionarily-stable-strategy, animal-conflict]
aliases: ["teoria dei giochi evolutiva", "strategia evolutivamente stabile", "gioco falco-colomba"]
references:
  - title: "Evolutionarily stable strategy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Evolutionarily_stable_strategy"
    license: "CC-BY-SA-4.0"
    note: "Checked: Maynard Smith and Price 1973, the two conditions, relation to Nash equilibrium, mixed ESS of the game of chicken, strategy versus population state, finite populations."
  - title: "Biology 2e, Adaptive Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66718/index.cnxml"
    license: "CC-BY-4.0"
    note: "Checked: the three male forms of the side-blotched lizard, which beats which, and the cycling of their frequencies."
  - title: "Modelling the dynamics of traits involved in fighting-predators-prey system"
    author: "B. W. Kooi"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4633451/"
    license: "CC-BY-4.0"
    note: "Checked: hawk-dove payoff matrix, replicator equation for the hawk frequency and its equilibria 0, 1 and gain/cost."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Is it better to fight or to give way? The question has no answer until we know what the others do. Among individuals that always give way, a fighter takes everything without a scratch. Among fighters, it is often injured, and giving way may be the better choice. Evolutionary game theory studies traits of this kind, whose fitness depends on their own frequency. The picture to keep in mind is a population in which each type changes the conditions that all types face.

The word *game* is borrowed from economics, but nobody here has to reason. A **strategy** is an inherited way of behaving, and the **payoff** is the change in fitness that results from an encounter. Selection takes the place of calculation: strategies with higher payoffs leave more copies.

## The hawk–dove game

Two animals of the same species meet over a resource that adds $V$ to the fitness of its owner. Each plays one of two strategies:

- **Hawk**: escalate, and go on until injured or until the opponent retreats;
- **Dove**: display, and retreat at once if the opponent escalates.

An injury costs $C$. The names describe behaviours, not species. Suppose that two hawks are equally likely to win, so each gets $V$ half of the time and $-C$ half of the time, and that two doves end up with $V/2$ each on average, with no cost for displaying. Write $E(X,Y)$ for the payoff to $X$ when it meets $Y$:

| Payoff to ↓ against → | Hawk | Dove |
|---|---|---|
| **Hawk** | $\frac{V-C}{2}$ | $V$ |
| **Dove** | $0$ | $\frac V2$ |

Let $p$ be the frequency of hawks, and let encounters be random in a large population. The mean payoffs are

$$
W_H = p\,\frac{V-C}{2} + (1-p)V, \qquad W_D = (1-p)\frac V2 ,
$$

and their difference is

$$
W_H - W_D = \frac{pV - pC + V - pV}{2} = \frac{V - pC}{2} .
$$

When hawks are rare ($p \approx 0$) they have the advantage, $V/2$. The advantage shrinks as they spread. If $C > V$ it vanishes at

$$
p^* = \frac VC ,
$$

and beyond that point doves do better. This is the negative [frequency dependence](modes-of-selection.md) that keeps two types in a population. If $V > C$, hawks do better at every frequency.

## Evolutionarily stable strategies

A strategy $S$ is **evolutionarily stable** (an ESS) if a population playing it cannot be invaded by a rare alternative. John Maynard Smith and George Price, who published the idea in 1973, stated it as two conditions. For every $T \neq S$, either

1. $E(S,S) > E(T,S)$, or
2. $E(S,S) = E(T,S)$ and $E(S,T) > E(T,T)$.

They follow from counting encounters. If the invader $T$ has a small frequency $\varepsilon$, nearly all opponents play $S$, so the first condition decides. If it gives a tie, the rare encounters with $T$ decide, which is the second condition.

*Dove* is never an ESS, because $E(H,D) = V$ is greater than $E(D,D) = V/2$. *Hawk* is an ESS if $(V-C)/2 > 0$, that is $V > C$. When $C > V$ neither pure strategy is stable, but a mixed one is: "escalate with probability $p^*$". To prove it, let an individual that escalates with probability $x$ meet one that escalates with probability $y$. The average over the table gives

$$
E(x,y) = xy\,\frac{V-C}{2} + x(1-y)V + (1-x)(1-y)\frac V2 .
$$

This is a straight line in $x$, with slope $(V - yC)/2$ by the same algebra as above. Against $y = p^*$ the slope is zero, so every mutant ties with the residents and condition 1 fails. For condition 2, take a mutant that escalates with probability $q$:

$$
E(p^*,q) - E(q,q) = (p^* - q)\,\frac{V - qC}{2} = \frac C2\,(p^* - q)^2 > 0 ,
$$

where $V = p^*C$ was used. The difference is positive for every $q \neq p^*$, so the mixed strategy is an ESS.

The same proportion can therefore arise in two ways: every animal escalates in a fraction $p^*$ of its encounters, or a fraction $p^*$ of the animals always escalates. The first is a stable *strategy*, the second a stable *state of the population*. In games with more than two strategies the two notions need not coincide.

## Replicator dynamics

The ESS says where a population can rest, not how it gets there. Suppose that each type breeds true and grows at a rate $r + W_i$, where $r$ is a background rate common to all. With $n_H$ hawks, $n_D$ doves and $n = n_H + n_D$, we have $\dot n_H = (r + W_H)n_H$ and $\dot n = (r + \bar W)n$, where $\bar W = pW_H + (1-p)W_D$. Differentiating $p = n_H/n$,

$$
\dot p = \frac{\dot n_H}{n} - p\,\frac{\dot n}{n} = p\,(W_H - \bar W) = p(1-p)(W_H - W_D) .
$$

This is the **replicator equation** for two types. The background rate has cancelled: only differences in payoff matter. For hawks and doves,

$$
\dot p = \tfrac12\, p(1-p)(V - pC) .
$$

There are fixed points at $0$ and $1$, and at $p^*$ if $C > V$. Their [stability](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md) follows from the derivative of the right-hand side. At $p = 0$ it is $V/2 > 0$, unstable; at $p = 1$ it is $(C-V)/2$, unstable if $C > V$; and at $p^*$ it is

$$
-\tfrac12\, p^*(1-p^*)\,C = -\frac{V(C-V)}{2C} < 0 ,
$$

which is stable. A small deviation decays in a time of about $2C/\big(V(C-V)\big)$.

## Worked example: a contest over food

Take invented payoffs, in contributions to the growth rate per season: $V = 0.4$ and $C = 1.0$. A meeting of two hawks yields $-0.3$ each on average, and one of two doves $0.2$ each. Then $p^* = 0.4$.

At $p = 0.1$, $W_H = 0.1 \times (-0.3) + 0.9 \times 0.4 = 0.33$ and $W_D = 0.9 \times 0.2 = 0.18$: hawks increase. At $p = 0.4$ both earn $0.12$. Integrating the equation numerically from $p = 0.05$ gives $p = 0.18$ after 10 seasons, $0.32$ after 20 and $0.39$ after 40. From $p = 0.95$ the frequency falls to $0.48$ after 20 seasons and $0.41$ after 40. The predicted time of return is $1/0.12 = 8.3$ seasons.

At equilibrium each animal earns $0.12$, less than the $0.20$ it would earn in a population of doves alone. That population would be better off on average, but it is open to invasion.

![Left: mean payoff of hawks (solid) and doves (dashed) against the frequency of hawks, for V = 0.4 and C = 1.0. The lines cross at 0.4, where both earn 0.12; hawks do better to the left and worse to the right. Right: frequency of hawks computed from the replicator equation. With C = 1.0 (solid) runs from 0.05 and 0.95 converge to 0.4; with C = 0.3, less than V (dashed), hawks approach fixation.](../../../figures/evolutionary-biology/mechanisms-of-evolution/hawk-dove-payoffs-and-dynamics.svg)

## Checks: limiting cases and a real cycle

**Very costly injuries.** As $C \to \infty$, $p^* \to 0$. Dangerous weapons should go with restraint, and serious fights should be common where the prize is large compared with the cost. This is a statement about frequencies: a rare escalation is still expected.

**Cheap injuries.** For $V > C$ hawks take over, although two hawks earn $(V-C)/2$ and two doves would earn $V/2$. The game has become a *prisoner's dilemma*: mutual restraint pays more, but it is not stable in a single random encounter. Repeated meetings between the same individuals change this result, and so does relatedness.

**Ownership.** Add a third strategy, *bourgeois*: hawk when owner, dove when intruder, with each role occurring half of the time. Two bourgeois animals never fight, so each earns $V/2$. Against them, a hawk earns $\frac12 V + \frac12\cdot\frac{V-C}{2}$, which is $(C-V)/4$ less, and a dove earns $V/4$. If $C > V$, bourgeois is an ESS. A convention can settle contests even if owners are no stronger than intruders.

**Three strategies in a circle.** Male side-blotched lizards (*Uta stansburiana*) have orange, blue or yellow throats. Orange males displace blue ones, blue males guard their mates against yellow ones, and yellow males sneak matings from orange ones. No form is best against all others, and the frequencies cycle. In a symmetric rock–paper–scissors game, with $+1$ for a win and $-1$ for a loss, the replicator equation does the same: the product of the three frequencies stays constant, and the population circles around the state with one third of each without approaching it.

## Common mistakes and limits

- **"The ESS is the best outcome for the species."** It is the one that rare alternatives cannot beat. In the example it yields $0.12$ instead of $0.20$.
- **"At equilibrium hawks and doves win equally often."** They have equal *fitness*. Hawks win more contests and pay for it in injuries.
- **"An ESS is the same as a Nash equilibrium."** Every ESS corresponds to a Nash equilibrium, but the reverse fails, because a tie may allow an invader to drift in or spread.
- **"A strategy requires thought."** A plant that grows taller when it is shaded is playing one.
- **"The population always reaches the ESS."** Dynamics may cycle, or lead to different equilibria from different starting points.
- The model assumes a large, well-mixed population, equal contestants and types that breed true. In small populations chance matters; in real contests size, hunger and information differ. $V$ and $C$ are also hard to measure in units of fitness, so tests usually concern the direction of a change more than the value of $p^*$.

## Connections

This page builds on [frequency-dependent selection](modes-of-selection.md) and on the [stability of fixed points](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md). Payoffs are components of [fitness](fitness-and-adaptation.md). When contestants are relatives, payoffs must include effects on kin, the subject of *kin selection*. The same reasoning explains alternative mating tactics in *sexual selection*, the decision to care or desert in *mating systems and parental care*, and why signals can remain reliable in *animal communication*.
