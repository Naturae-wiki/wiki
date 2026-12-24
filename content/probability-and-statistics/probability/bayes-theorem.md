---
id: probability-and-statistics/probability/bayes-theorem
title: Bayes' theorem
summary: Reversing a conditional probability, from the chance of the evidence given a cause to that of the cause given the evidence.
prerequisites: [probability-and-statistics/probability/conditional-probability-and-independence]
tags: [probability, bayes, inference]
aliases: [teorema di Bayes, formula di Bayes, probabilità delle cause]
references:
  - title: "OpenIntro Statistics, chapter Probability"
    author: Diez, Cetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_probability/TeX/ch_probability.tex
    license: CC-BY-SA-3.0
    note: Checked the statement for several exclusive causes and the reading as an update of beliefs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Models usually run from cause to effect. We know how often a given machine produces a faulty part, how often a disease gives a positive test, how often spam contains a certain word. The question we face runs the other way: here is a faulty part, which machine made it? Bayes' theorem converts one kind of [conditional probability](conditional-probability-and-independence.md) into the other. The conversion needs one more ingredient, the probability of each cause before the evidence was seen, and leaving that ingredient out is the classic way to get the answer wrong.

## Statement and proof

Let $H$ (a hypothesis or cause) and $E$ (the evidence) be events with positive probability. Then

$$
P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)}
$$

The proof is the product rule written twice. The probability that both happen is $P(E \cap H) = P(E \mid H)\,P(H)$ and also $P(E \cap H) = P(H \mid E)\,P(E)$. Set the two right-hand sides equal and divide by $P(E)$.

The denominator is seldom known directly. If $H_1, \dots, H_n$ are mutually exclusive, cover every possibility and each has positive probability, the law of total probability supplies it:

$$
P(H_j \mid E) = \frac{P(E \mid H_j)\,P(H_j)}{\sum_{i=1}^{n} P(E \mid H_i)\,P(H_i)}
$$

The parts have names. $P(H_j)$ is the prior, $P(E \mid H_j)$ is the likelihood of $H_j$, and $P(H_j \mid E)$ is the posterior. The sum in the denominator does not depend on $j$. It only makes the posteriors add up to 1, so the theorem is often written as "posterior is proportional to likelihood times prior".

## Worked example: which machine?

Three machines make the same part. The numbers are invented for illustration. Machine A makes 50% of the parts and 1% of its parts are faulty; B makes 30% with 2% faulty; C makes 20% with 5% faulty. A part picked at random turns out to be faulty. Where did it come from?

Multiply each prior by its likelihood, add, and divide by the total.

| Machine | Prior | Likelihood of a fault | Product | Posterior |
|---|---|---|---|---|
| A | 0.50 | 0.01 | 0.005 | 5/21 ≈ 0.238 |
| B | 0.30 | 0.02 | 0.006 | 6/21 ≈ 0.286 |
| C | 0.20 | 0.05 | 0.010 | 10/21 ≈ 0.476 |
| Total | 1.00 | | 0.021 | 1 |

The total, 0.021, is the overall fault rate. Among 1,000 typical parts we expect 21 faulty ones: 5 from A, 6 from B and 10 from C. Counting those 21 gives the posteriors at once, and this translation into counts is a reliable way to check any Bayes calculation.

Machine C makes the fewest parts but is now the most likely source. Even so it is slightly more likely than not that the part came from A or B, since $11/21 > 1/2$. The evidence shifted the balance without settling the matter.

## Updating again

Suppose a second part, known to come from the same machine as the first, is also faulty. Assume that faults are independent once the machine is known. Then yesterday's posterior becomes today's prior:

$$
P(C \mid E_1 \cap E_2) = \frac{\frac{10}{21}\cdot 0.05}{\frac{5}{21}\cdot 0.01 + \frac{6}{21}\cdot 0.02 + \frac{10}{21}\cdot 0.05} = \frac{0.50}{0.05 + 0.12 + 0.50} = \frac{50}{67} \approx 0.746
$$

Starting again from the original priors with the likelihood of both faults gives $0.2 \cdot 0.05^2 / (0.5 \cdot 0.01^2 + 0.3 \cdot 0.02^2 + 0.2 \cdot 0.05^2) = 0.0005/0.00067$, the same $50/67$. This agreement is general, because the likelihoods simply multiply and multiplication does not care about grouping or order. It does rest on conditional independence: if faults come in runs, the second one carries less news than the formula assumes.

![Probabilities that the faulty part came from machine A, B or C: before any evidence, after one faulty part and after two faulty parts from the same machine. The bars in each group add up to 1, and weight moves from A, the largest producer, to C, the one with the highest fault rate.](../../../figures/probability-and-statistics/probability/bayes-updates.svg)

## Odds form

For one hypothesis against its complement, divide the theorem for $H$ by the theorem for $\bar H$. The unknown $P(E)$ cancels and leaves

$$
\frac{P(H \mid E)}{P(\bar H \mid E)} = \frac{P(H)}{P(\bar H)} \cdot \frac{P(E \mid H)}{P(E \mid \bar H)}
$$

that is, posterior odds equal prior odds times the likelihood ratio (this form needs $P(E \mid \bar H) > 0$). It separates what the evidence says from what was believed before.

Take a test that detects a condition with probability 0.99 and gives a false alarm with probability 0.05, both invented figures, used on a population where 1 in 1,000 has the condition. The likelihood ratio of a positive result is $0.99/0.05 = 19.8$ and the prior odds are $1/999$. The posterior odds are $19.8/999 \approx 0.0198$, which corresponds to a probability of $0.0198/1.0198 \approx 0.019$. A positive result has multiplied the odds by almost 20, and yet the condition remains improbable, because the evidence started from so low a base.

## Checks and limiting cases

If the evidence is equally likely under every hypothesis, the likelihoods cancel and the posterior equals the prior: irrelevant evidence teaches nothing. If $P(E \mid H) = 0$ then the posterior is zero, so one impossible observation refutes a hypothesis for good. If all the priors are equal, the posterior is proportional to the likelihood alone.

A prior of exactly 0 or 1 cannot be moved by evidence of positive probability, as the odds form shows: zero times any finite ratio is zero. This is a reason to give such priors only to what is logically excluded or certain.

## Common mistakes

The most common error is base rate neglect: reading the 99% detection rate above as a 99% chance of having the condition. That confuses $P(E \mid H)$ with $P(H \mid E)$, and here the two differ by a factor of about 50. In court the same confusion is called the prosecutor's fallacy: a small probability of a match for an innocent person is not a small probability of innocence given a match.

A second error is an incomplete list of causes. The denominator must cover every way the evidence can arise. If a fourth machine is forgotten, the three posteriors still add up to 1 and look perfectly healthy, but they answer the wrong question.

A third is to treat likelihoods as if they should add up to 1 across hypotheses. In the table they add up to 0.08, and nothing is wrong: each belongs to a different condition.

## Where this leads

The theorem itself is an uncontroversial consequence of the axioms. What is debated in statistics is whether to assign priors to fixed but unknown quantities, such as a physical constant. When $H$ ranges over a continuous parameter the sum becomes an integral over a density, as described for [random variables](random-variables.md), but the pattern of likelihood times prior does not change. In machine learning the naive Bayes classifier applies the theorem with many pieces of evidence, assumed independent within each class.
