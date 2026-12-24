---
id: information-theory/information-and-entropy/relative-entropy
title: Relative entropy
summary: The cost in bits of using the wrong distribution, its positivity and its link to cross-entropy.
prerequisites: [information-theory/information-and-entropy/shannon-entropy]
tags: [information-theory, entropy, statistics]
aliases: [entropia relativa, divergenza di Kullback-Leibler, KL divergence]
references:
  - title: "Dive into Deep Learning: Information Theory"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/information-theory.md
    license: CC-BY-SA-4.0
    note: Checked the definitions of KL divergence and cross-entropy, positivity, asymmetry and the link to maximum likelihood.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Efficient descriptions rely on knowing the odds: give short names to what is common and long names to what is rare. If the odds you assumed are wrong, the names have the wrong lengths and your messages are longer than necessary. Relative entropy, also called the Kullback-Leibler divergence, is the average excess, in bits per symbol. It measures how badly a distribution $q$ serves as a stand-in for the true distribution $p$. It is always at least zero, and it is zero only when the two agree.

## Definition

Let $p$ and $q$ be two probability distributions on the same discrete set. The **relative entropy** of $p$ with respect to $q$ is

$$
D(p\,\|\,q) = \sum_x p(x)\log_2\frac{p(x)}{q(x)}
$$

Terms with $p(x) = 0$ count as zero. If some $x$ has $p(x) > 0$ but $q(x) = 0$, then $D(p\,\|\,q) = \infty$: the model declares impossible something that does happen. The average is taken with the first argument, the distribution that generates the data.

As in the page on [Shannon entropy](shannon-entropy.md), the surprise of an outcome with probability $p(x)$ is $\log_2 (1/p(x))$ bits. Someone who believes $q$ is instead surprised by $\log_2(1/q(x))$. The average of this over the real data is the **cross-entropy**

$$
H(p,q) = \sum_x p(x)\log_2\frac{1}{q(x)}
$$

When $H(p)$ is finite, subtracting $H(p) = \sum_x p(x)\log_2(1/p(x))$ gives

$$
H(p,q) = H(p) + D(p\,\|\,q)
$$

The total surprise is the part that is unavoidable, the entropy, plus a penalty for the wrong belief.

## Worked example: a code built for the wrong source

Four symbols occur with probabilities $p$, but the code was designed for $q$. If all probabilities are powers of $\tfrac12$, a binary code can give each symbol a word of exactly $\log_2(1/q)$ bits, for instance those in the table.

| symbol | $p$ | $q$ | word for $q$ | length $\log_2(1/q)$ | ideal length $\log_2(1/p)$ |
|---|---|---|---|---|---|
| A | 1/2 | 1/8 | 110 | 3 | 1 |
| B | 1/4 | 1/2 | 0 | 1 | 2 |
| C | 1/8 | 1/8 | 111 | 3 | 3 |
| D | 1/8 | 1/4 | 10 | 2 | 3 |

No word is the beginning of another, so a stream of words can be read without separators. With data from $p$ the average length is the cross-entropy,

$$
H(p,q) = \tfrac12\cdot3 + \tfrac14\cdot1 + \tfrac18\cdot3 + \tfrac18\cdot2 = 2.375 \text{ bits}
$$

A code built for $p$ would use $H(p) = 1.75$ bits. The difference is $D(p\,\|\,q) = 0.625$ bits per symbol. The definition gives the same number term by term: $\tfrac12\log_2 4 + \tfrac14\log_2\tfrac12 + \tfrac18\log_2 1 + \tfrac18\log_2\tfrac12 = 1 - 0.25 + 0 - 0.125$.

![Left: the true probabilities p and the assumed probabilities q of the four symbols. Right: the four contributions to the relative entropy and their sum, 0.625 bits. Symbols B and D have shorter words than they deserve and contribute negative terms, but the loss on the common symbol A outweighs them.](../../../figures/information-theory/information-and-entropy/relative-entropy-terms.svg)

Individual terms can be negative, since symbols that $q$ overestimates get words shorter than their ideal length. The sum cannot be.

## Why it is never negative

**Theorem (Gibbs' inequality).** $D(p\,\|\,q) \ge 0$, with equality exactly when $p = q$.

*Proof.* If $D$ is infinite there is nothing to prove. Otherwise use $\ln t \le t - 1$, which holds for $t > 0$ with equality only at $t = 1$. Summing over the $x$ with $p(x) > 0$,

$$
-D(p\,\|\,q) = \sum_x p(x)\log_2\frac{q(x)}{p(x)} \le \log_2 e\sum_x p(x)\left(\frac{q(x)}{p(x)} - 1\right) = \log_2 e\Big(\sum_x q(x) - 1\Big) \le 0
$$

The last sum covers only part of the possible values, so it is at most $1$. Equality in the first step requires $q(x) = p(x)$ wherever $p(x) > 0$; those values of $q$ then already add up to $1$, so $q$ is zero elsewhere and $p = q$. $\blacksquare$

In terms of codes, no assumed distribution gives a smaller average surprise than the true one. Choosing $q$ uniform on $n$ values, where $\log_2(1/q) = \log_2 n$, gives $D(p\,\|\,q) = \log_2 n - H(p)$, and the theorem becomes the bound $H(p) \le \log_2 n$.

## Not a distance

Swap the roles in the example. If the data come from $q$ and the code is built for $p$, the average length is $\tfrac18\cdot1 + \tfrac12\cdot2 + \tfrac18\cdot3 + \tfrac14\cdot3 = 2.25$ bits, while $H(q) = 1.75$. So $D(q\,\|\,p) = 0.5$, not $0.625$.

The asymmetry becomes extreme when probabilities vanish. Let $p = (1, 0)$ and $q = (\tfrac12,\tfrac12)$. Then $D(p\,\|\,q) = 1$ bit, but $D(q\,\|\,p) = \infty$: believing in a fair coin when it always lands heads is a finite mistake, while being certain of heads when tails occur is an infinite one. Relative entropy also violates the triangle inequality in general, which is why it is called a divergence and not a metric.

For distributions that are close to each other the asymmetry fades. Take $p = (\tfrac12,\tfrac12)$ and $q = (\tfrac12+\varepsilon, \tfrac12-\varepsilon)$ with $|\varepsilon| < \tfrac12$. Then

$$
D(p\,\|\,q) = -\tfrac12\log_2(1 - 4\varepsilon^2) \approx \frac{2\varepsilon^2}{\ln 2}
$$

At $\varepsilon = 0.1$ the exact value is $0.0294$ bits and the approximation $0.0289$. Here a small error in the probabilities costs only a multiple of its square, so a slightly wrong model is nearly free.

## Evidence for the right model

Suppose you do not know whether a sequence of independent symbols comes from $p$ or from $q$. Each symbol $x$ multiplies the ratio of the two likelihoods by $p(x)/q(x)$, and so adds $\log_2 (p(x)/q(x))$ to its logarithm. If $p$ is true, the average of that increment is by definition $D(p\,\|\,q)$. Relative entropy is therefore the average speed at which evidence for the truth builds up. In the example, after $16$ symbols from $p$ the expected log-likelihood ratio is $16\cdot0.625 = 10$ bits, which corresponds to a factor of $2^{10} = 1024$ in favour of $p$. Single runs fluctuate around this average.

## Cross-entropy as a loss function

A statistical model has adjustable parameters $\theta$ and assigns probabilities $q_\theta$. The entropy $H(p)$ of the data source does not contain $\theta$, so minimising the cross-entropy $H(p, q_\theta)$ and minimising $D(p\,\|\,q_\theta)$ select the same parameters. In practice $p$ is unknown and is replaced by the observed frequencies in a sample $x_1,\dots,x_N$. The quantity to minimise becomes

$$
-\frac1N\sum_{i=1}^{N}\log_2 q_\theta(x_i)
$$

which is the average negative log-likelihood. Minimum cross-entropy on a sample and maximum likelihood are the same rule. This is the loss used in [logistic regression](../../machine-learning/classical-models/logistic-regression.md) and in most neural network classifiers, usually with natural logarithms, which rescales it by a constant.

## Common mistakes

- **Reversing the arguments.** The true distribution, the one that averages, comes first. Fitting $q$ by minimising $D(q\,\|\,p)$ is a legitimate but different problem with a different answer.
- **Expecting the cross-entropy to reach zero.** Its minimum is $H(p)$, which is positive if the outcome is uncertain. Only $D$ goes to zero.
- **Assigning probability zero to something merely unseen.** One occurrence makes the loss infinite. Models trained this way are normally built to keep every probability positive.

## Connections

The definition extends the entropy page from one distribution to two. [Mutual information](mutual-information.md) is the special case that compares a joint distribution with the product of its marginals. Source coding makes the message-length picture precise, including probabilities that are not powers of $\tfrac12$.
