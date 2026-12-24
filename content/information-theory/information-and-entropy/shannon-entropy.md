---
id: information-theory/information-and-entropy/shannon-entropy
title: Shannon entropy
summary: The average uncertainty of a random variable in bits, and why it takes the form it does.
prerequisites: [probability-and-statistics/probability/random-variables]
tags: [information-theory, entropy, probability]
aliases: [entropia di Shannon, entropia dell'informazione, information entropy]
references:
  - title: "Dive into Deep Learning: Information Theory"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/information-theory.md
    license: CC-BY-SA-4.0
    note: Checked the definitions of self-information and entropy, the bound log k and the additivity for independent variables.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Someone draws a value of a [random variable](../../probability-and-statistics/probability/random-variables.md) and keeps it hidden. How much do you not know? One way to measure it is to count the yes/no questions you need, on average, to find the value out. A fair coin needs one. A coin that lands heads 99 times in 100 leaves you almost certain before you ask, so on average it should count for much less. Shannon entropy, introduced by Claude Shannon in 1948, is the number that makes this idea exact. It depends on the probabilities alone, not on what the values mean.

## Surprise of one outcome

Start with a single outcome of probability $p$, and ask how much information its occurrence gives. Call this $I(p)$ and require two things:

1. A less probable outcome is more informative: $I$ is strictly decreasing for $0 < p \le 1$.
2. Independent outcomes add: if two independent events have probabilities $p$ and $q$, both happen with probability $pq$, so $I(pq) = I(p) + I(q)$.

These two conditions leave one possibility up to the unit. Condition 2 with $p = q = 1$ gives $I(1) = 2I(1)$, so $I(1) = 0$: a certain event tells nothing. By monotonicity $I(\tfrac12) > 0$, and we choose the unit so that $I(\tfrac12) = 1$. Repeating condition 2 gives $I(p^m) = m\,I(p)$ for every positive integer $m$. Applied to $p = 2^{-k/m}$, whose $m$-th power is $2^{-k}$, it says $m\,I(2^{-k/m}) = I(2^{-k}) = k$. So $I(2^{-x}) = x$ for every rational $x \ge 0$, and a decreasing function that satisfies this at all rational $x$ must satisfy it at the real $x$ squeezed between them. Writing $p = 2^{-x}$:

$$
I(p) = \log_2 \frac{1}{p} = -\log_2 p
$$

This is the **surprise** or self-information of the outcome, in **bits**. A probability of $1/8$ is worth $3$ bits, like three fair coins all showing what you predicted. With natural logarithms the unit is the nat, and $1$ nat is $\log_2 e \approx 1.443$ bits.

## Definition of entropy

Let $X$ be a discrete random variable that takes the value $x$ with probability $p(x)$. Its **entropy** is the expected surprise:

$$
H(X) = \sum_x p(x) \log_2 \frac{1}{p(x)} = -\sum_x p(x)\log_2 p(x)
$$

Values with $p(x) = 0$ contribute nothing, consistent with the limit $p \log_2 p \to 0$ as $p \to 0^+$. No term is negative, since $0 < p(x) \le 1$ makes the logarithm of $1/p(x)$ at least zero. So $H(X) \ge 0$, and it is zero exactly when one value has probability $1$.

## Worked example: four symbols

Let $X$ take the values A, B, C, D with probabilities $\tfrac12, \tfrac14, \tfrac18, \tfrac18$. The surprises are $1, 2, 3, 3$ bits, and

$$
H(X) = \tfrac12\cdot 1 + \tfrac14\cdot 2 + \tfrac18\cdot 3 + \tfrac18\cdot 3 = 1.75 \text{ bits}
$$

Now play the guessing game. Ask "is it A?", then if necessary "is it B?", then "is it C?". The value A takes one question, B two, C and D three each. The average number is the same sum, $1.75$. The strategy succeeds because each question splits the remaining probability in half, so every answer is worth exactly one bit. The alternative of asking first "is it A or B?" always takes two questions, which is worse on average.

![Left: the question strategy for probabilities 1/2, 1/4, 1/8 and 1/8, with the number of questions (q.) each value needs; the average is 1.75, equal to the entropy. Right: the entropy of a coin as a function of its probability of heads, largest for a fair coin and zero when the result is certain.](../../../figures/information-theory/information-and-entropy/entropy-questions.svg)

The match is exact here because all the probabilities are powers of $\tfrac12$. For other distributions, a single value may need more questions on average than the entropy, never fewer. A coin with $P(\text{heads}) = 0.1$ has entropy $0.469$ bits, yet finding out one toss takes one question. The gap closes when many tosses are asked about together; that is the content of the source coding theorem.

## The entropy of a coin

For a variable with two values of probabilities $p$ and $1-p$ the entropy is the **binary entropy function**

$$
H(p) = -p\log_2 p - (1-p)\log_2(1-p)
$$

It is symmetric around $p = \tfrac12$, where it reaches its maximum of $1$ bit, and falls to $0$ at both ends. The curve is steep near the ends: a coin with $p = 0.1$ seems nearly predictable but still carries almost half a bit, and $p = 0.25$ gives $0.811$ bits.

## The uniform distribution is the most uncertain

If $X$ has $n$ possible values, then $H(X) \le \log_2 n$, with equality exactly when all are equally likely. The proof uses one inequality: $\ln t \le t - 1$ for $t > 0$, with equality only at $t = 1$, because the line $t-1$ is tangent to the concave function $\ln t$ there. Summing over the values with $p(x) > 0$,

$$
H(X) - \log_2 n = \sum_x p(x)\log_2\frac{1}{n\,p(x)} \le \log_2 e \sum_x p(x)\left(\frac{1}{n\,p(x)} - 1\right) \le \log_2 e\,(1 - 1) = 0
$$

The last step holds because the sum of $1/n$ over at most $n$ values is at most $1$. Equality requires $n\,p(x) = 1$ for every $x$.

In the example $n = 4$ and $1.75 < \log_2 4 = 2$. For a fair die, $H = \log_2 6 \approx 2.585$ bits. In the uniform case the entropy simply measures the logarithm of the number of possibilities.

## Entropy adds up along a chain of choices

A choice can be made in stages. To draw from the four symbols, first decide between "A" and "not A", with probability $\tfrac12$ each; then, half of the time, choose among B, C and D with probabilities $\tfrac12, \tfrac14, \tfrac14$. The first stage has $1$ bit. The second has $\tfrac12\cdot1 + \tfrac14\cdot2 + \tfrac14\cdot2 = 1.5$ bits and is needed half of the time. The total is $1 + \tfrac12\cdot 1.5 = 1.75$, the entropy of the direct choice.

This grouping rule holds in general, because a final probability is a product of the probabilities of the stages, and the logarithm turns the product into a sum. Shannon showed the converse too: continuity in the probabilities, growth with $n$ for uniform distributions and the grouping rule together force the formula $-\sum p\log p$, up to the choice of the base.

If $X$ and $Y$ are independent, the second stage has the same entropy whatever the first gave, and $H(X, Y) = H(X) + H(Y)$. Ten fair coins have $10$ bits.

## Common mistakes

- **Speaking of the entropy of a particular string.** Entropy belongs to a probability distribution. The string `0000` has a surprise of 4 bits if it comes from a fair coin and far less if it comes from a source that prefers zeros.
- **Confusing entropy with spread.** Relabelling the values, or multiplying them by 1000, changes the variance and leaves the entropy as it was.
- **Confusing entropy with meaning.** A page of random letters has more entropy than a page of prose, and nothing to say.
- **Carrying the formula over to continuous variables.** The integral $-\int f\log f$ exists as differential entropy, but it can be negative and changes with the unit of measurement of $X$.
- **Dropping the unit.** The value depends on the base of the logarithm.

## Connections

The same expression appears in physics: the statistical entropy $-k_\text{B}\sum p\ln p$ equals $k_\text{B}\ln 2$ times the Shannon entropy in bits. In this section, [joint entropy and mutual information](mutual-information.md) extends the definition to several variables, and [relative entropy](relative-entropy.md) measures what it costs to assume the wrong probabilities. Prefix codes and the source coding theorem then show that $H$ is the limit for lossless compression.
