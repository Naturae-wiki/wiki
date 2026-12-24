---
id: probability-and-statistics/probability/probability-axioms
title: Probability axioms
summary: The Kolmogorov axioms and basic rules for probabilities of events, including conditioning and Bayes' theorem.
prerequisites: []
tags: [probability, statistics, bayes]
aliases: [assiomi della probabilità, assiomi di Kolmogorov]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Probability assigns a number between 0 and 1 to each event that an experiment may produce. Whether one thinks of that number as a long-run frequency or as a degree of belief, the same small set of rules governs it, and all of statistical physics, quantum measurement theory and data analysis are built on them.

## The axioms

Let $\Omega$ be the sample space, the set of all possible elementary outcomes. An event $A$ is a subset of $\Omega$, and $P(A)$ is its probability. The Kolmogorov axioms state:

1. $P(A) \ge 0$ for every event $A$.
2. $P(\Omega) = 1$: something must happen.
3. For events $A_1, A_2, \dots$ that are mutually exclusive (pairwise disjoint), $P\!\left(\bigcup_i A_i\right) = \sum_i P(A_i)$.

## Consequences

Writing $\bar A$ for the complement of $A$, the axioms give $P(\bar A) = 1 - P(A)$, and in particular $P(\emptyset) = 0$ and $P(A) \le 1$. For events that may overlap, the addition rule is

$$
P(A \cup B) = P(A) + P(B) - P(A \cap B)
$$

where $A \cap B$ means both events occur. The subtraction removes the overlap that the two terms count twice. If $A \subseteq B$ then $P(A) \le P(B)$.

**Example.** Throw two fair dice, so $\Omega$ has $36$ equally likely outcomes. The event "sum equals 7" contains $(1,6),(2,5),\dots,(6,1)$, six outcomes, so its probability is $6/36 = 1/6$.

## Conditional probability and independence

The probability of $A$ given that $B$ has occurred, with $P(B) > 0$, is

$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
$$

Rearranged, $P(A \cap B) = P(A \mid B)\,P(B)$. Events $A$ and $B$ are independent when knowing $B$ does not change the probability of $A$, that is $P(A \mid B) = P(A)$, equivalently $P(A \cap B) = P(A)\,P(B)$.

**Limiting case.** If $B \subseteq A$ then $A \cap B = B$ and $P(A \mid B) = 1$. If $A$ and $B$ are mutually exclusive then $P(A \mid B) = 0$.

## Total probability and Bayes' theorem

Suppose $B_1, \dots, B_n$ are mutually exclusive and together cover $\Omega$. Then for any event $A$ the law of total probability holds:

$$
P(A) = \sum_{i=1}^{n} P(A \mid B_i)\,P(B_i)
$$

Combining this with the definition of conditioning gives Bayes' theorem:

$$
P(B_j \mid A) = \frac{P(A \mid B_j)\,P(B_j)}{\sum_{i} P(A \mid B_i)\,P(B_i)}
$$

It converts the probability of the data given a hypothesis into the probability of the hypothesis given the data.

**Example.** A detector flags a sample as containing a rare isotope ($S$) with probability $P(+ \mid S) = 0.95$. It gives a false alarm on clean samples with $P(+ \mid \bar S) = 0.02$. Suppose $P(S) = 0.01$. Then

$$
P(S \mid +) = \frac{0.95 \cdot 0.01}{0.95 \cdot 0.01 + 0.02 \cdot 0.99} = \frac{0.0095}{0.0293} \approx 0.324
$$

Despite the accurate detector, a positive reading means only about a one-in-three chance of a real signal, because genuine samples are rare. The probabilities are dimensionless numbers, so no dimensional check is needed beyond confirming that the posteriors over all hypotheses sum to 1.

Both examples are drawn below. In panel (a) the 36 outcomes of two dice are cells of a grid, so every probability is a count of cells divided by 36. With $B$ = "first die shows 5 or 6", the addition rule gives $P(A\cup B)=6/36+12/36-2/36=16/36$, and $P(A\mid B)=2/12=1/6=P(A)$, so $A$ and $B$ are independent. Panel (b) turns the detector example into expected counts in $10\,000$ samples: of the $95+198=293$ positives, only $95$ are genuine.

![(a) The 36 outcomes of two fair dice: the event A, sum equal to 7, is marked with dots, the event B, first die 5 or 6, is shaded, and the two outcomes in both are ringed. (b) The detector example as expected counts in 10,000 samples: 100 contain the isotope and 95 of them are flagged, 9,900 are clean and 198 of them are flagged, so P(S | +) = 95/293 ≈ 0.324](../../../figures/probability-and-statistics/probability/dice-events-and-bayes-tree.svg)
