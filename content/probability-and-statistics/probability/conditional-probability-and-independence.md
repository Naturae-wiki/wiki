---
id: probability-and-statistics/probability/conditional-probability-and-independence
title: Conditional probability and independence
summary: Updating probabilities when something is known, the product rule and events that do not influence each other.
prerequisites: [probability-and-statistics/probability/probability-axioms]
tags: [probability, conditioning, independence]
aliases: [probabilità condizionata, indipendenza stocastica, regola del prodotto]
references:
  - title: "OpenIntro Statistics, chapter Probability"
    author: Diez, Cetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_probability/TeX/ch_probability.tex
    license: CC-BY-SA-3.0
    note: Checked the product rule, the independence criterion and sampling with and without replacement.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A probability depends on what is known. Before a card is turned over, the chance that it is an ace is 4 in 52; once someone says that it is a face card, king, queen or jack, the chance drops to zero. Conditioning is the rule for this kind of update: throw away every outcome that contradicts the information, then rescale what is left so that it adds up to 1. Two events are independent when the update changes nothing.

The [probability axioms](probability-axioms.md) page introduces the formula in a few lines. Here we look at why it has that form, how to chain it, and what independence does and does not say.

## Definition

Let $A$ and $B$ be events with $P(B) > 0$. The conditional probability of $A$ given $B$ is

$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
$$

The numerator keeps the part of $A$ that is still possible. The denominator is the rescaling. To see that this scaling is forced, ask for a new assignment $Q$ that gives probability zero to outcomes outside $B$ and keeps the proportions between events inside $B$. Then $Q(C) = c\,P(C)$ for every event $C \subseteq B$, with one constant $c$, and $Q(B) = 1$ requires $c = 1/P(B)$. An arbitrary event $A$ splits into $A \cap B$ and a part outside $B$ that contributes nothing, so $Q(A) = P(A \cap B)/P(B)$.

With $B$ held fixed, $P(\cdot \mid B)$ obeys the axioms. It is non-negative, it gives $P(\Omega \mid B) = P(B)/P(B) = 1$, and for disjoint events $A_i$ the sets $A_i \cap B$ are disjoint too, so their probabilities add. Every rule derived from the axioms therefore holds after conditioning, for example $P(\bar A \mid B) = 1 - P(A \mid B)$. No such rule links different conditions: $P(A \mid B)$ and $P(A \mid \bar B)$ need not add up to 1.

## The product rule

Multiplying the definition by $P(B)$ gives the product rule

$$
P(A \cap B) = P(B)\,P(A \mid B)
$$

Applied repeatedly, it factorises the probability of several events into steps, each conditioned on all the earlier ones:

$$
P(A_1 \cap A_2 \cap \dots \cap A_n) = P(A_1)\,P(A_2 \mid A_1)\,P(A_3 \mid A_1 \cap A_2)\cdots P(A_n \mid A_1 \cap \dots \cap A_{n-1})
$$

provided that $P(A_1 \cap \dots \cap A_{n-1}) > 0$. The proof is a cancellation: written as fractions, each numerator is the next denominator, and the last numerator, $P(A_1 \cap \dots \cap A_n)$, is all that survives. This chain rule suits processes that unfold in time, where the conditional probabilities are easy to read off and the joint ones are not.

If the events $B_1, \dots, B_n$ are disjoint, cover $\Omega$ and have positive probability, then $A$ is the disjoint union of the pieces $A \cap B_i$. Adding the pieces with the product rule gives the law of total probability, $P(A) = \sum_i P(B_i)\,P(A \mid B_i)$, which is an average of conditional probabilities weighted by how likely each case is.

## Worked example: two draws from a bag

A bag holds 3 red and 2 blue balls. Two are drawn at random, one after the other, without putting the first back. Let $R_1$ and $R_2$ be the events that the first and the second ball are red.

After a red first draw, 2 of the 4 remaining balls are red; after a blue one, 3 of 4 are. So

$$
P(R_1 \cap R_2) = \frac35 \cdot \frac24 = \frac{3}{10}, \qquad P(\bar R_1 \cap R_2) = \frac25 \cdot \frac34 = \frac{3}{10}
$$

and the total is $P(R_2) = 3/10 + 3/10 = 3/5$. This equals $P(R_1)$, as symmetry demands: before anything is seen, the second ball is as likely to be any one of the five as the first is. Seeing the first ball does matter, though, because $P(R_2 \mid R_1) = 1/2$ while $P(R_2) = 3/5$. The draws are dependent.

The information also runs backwards in time. If only the second ball is shown and it is red, then $P(R_1 \mid R_2) = (3/10)/(3/5) = 1/2$. The second draw cannot have influenced the first, yet it tells us something about it.

If instead the first ball is returned and the bag shaken, both conditional probabilities are $3/5$ and $P(R_1 \cap R_2) = 9/25$.

![Two draws from a bag with 3 red and 2 blue balls, drawn as unit squares in which area is probability. Column widths are the probabilities of the first draw and the heights inside a column are conditional probabilities of the second. Without replacement the dividing lines sit at different heights, so the draws are dependent; with replacement they line up, so the draws are independent.](../../../figures/probability-and-statistics/probability/conditional-mosaic.svg)

## Independence

Events $A$ and $B$ are independent when

$$
P(A \cap B) = P(A)\,P(B)
$$

If $P(B) > 0$ this is equivalent to $P(A \mid B) = P(A)$: divide both sides by $P(B)$. The product form is preferred as the definition because it is symmetric in $A$ and $B$ and makes sense when one of them has probability zero.

Independence passes to complements. If $A$ and $B$ are independent, then

$$
P(A \cap \bar B) = P(A) - P(A \cap B) = P(A)\,[1 - P(B)] = P(A)\,P(\bar B)
$$

This gives a standard shortcut. In $n$ independent trials, each with success probability $p$, the chance of at least one success is $1 - (1-p)^n$, since all $n$ failures must happen for the event to miss. For four throws of a fair die the chance of at least one six is $1 - (5/6)^4 = 671/1296 \approx 0.518$.

## Pairs are not enough

For three or more events, independence requires the product rule for every subcollection, not just for pairs. Toss two fair coins and define $A$ = "the first is heads", $B$ = "the second is heads", $C$ = "the two coins agree". Each has probability $1/2$. Each pair of events holds together only when both coins show heads, with probability $1/4 = \tfrac12 \cdot \tfrac12$, so the pairs are independent. But all three also hold together with probability $1/4$, not $1/8$. Knowing $A$ and $B$ settles $C$ completely.

Conditioning can also create or destroy independence. Here $A$ and $B$ are independent, but given $C$ they are locked together: $P(A \mid C) = 1/2$ while $P(A \mid B \cap C) = 1$. Events are called conditionally independent given $C$ when $P(A \cap B \mid C) = P(A \mid C)\,P(B \mid C)$; neither property implies the other.

## Checks and common mistakes

Two limiting cases test the formula. If $B \subseteq A$, then $P(A \mid B) = 1$, because $B$ guarantees $A$. If $B = \Omega$, the condition carries no information and $P(A \mid \Omega) = P(A)$.

The most frequent error is to confuse independent with mutually exclusive. If $A$ and $B$ are disjoint and both have positive probability, then $P(A \cap B) = 0 \ne P(A)\,P(B)$, so they are certainly dependent: one happening rules out the other.

A second error is to swap $P(A \mid B)$ with $P(B \mid A)$. They share a numerator but have different denominators, so they agree only when $P(A) = P(B)$ or the intersection has probability zero. A third is the gambler's fallacy: after five heads from a fair coin with independent tosses, the next toss is still heads with probability $1/2$. Finally, multiplying plain probabilities is legitimate only under independence, which has to be argued from the situation and not assumed for convenience.

## Where this leads

Turning $P(B \mid A)$ into $P(A \mid B)$ is the subject of [Bayes' theorem](bayes-theorem.md). Independence of [random variables](random-variables.md) is the same idea applied to all the events they define, and it is what lets variances add in [expectation and variance](expectation-and-variance.md). Processes where the next step depends on the present state alone are [Markov chains](../stochastic-processes/markov-chains.md).
