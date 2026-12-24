---
id: information-theory/information-and-entropy/mutual-information
title: Joint entropy and mutual information
summary: How much one variable tells about another, from conditional and joint entropies.
prerequisites: [information-theory/information-and-entropy/shannon-entropy]
tags: [information-theory, entropy, probability]
aliases: [informazione mutua, mutua informazione, entropia congiunta]
references:
  - title: "Dive into Deep Learning: Information Theory"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/information-theory.md
    license: CC-BY-SA-4.0
    note: Checked the definitions of joint and conditional entropy, the equivalent forms of mutual information and its properties.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A warning lamp is useful if seeing it changes what you believe about the machine. Before looking, you have some uncertainty about whether there is a fault; after looking, less on average. Mutual information is the average size of that reduction, measured in the bits of [Shannon entropy](shannon-entropy.md). It turns out to be symmetric: the lamp tells about the fault exactly as much as the fault tells about the lamp.

The definitions below are for discrete random variables, $X$ and $Y$, with joint probabilities $p(x,y)$ and marginals $p(x) = \sum_y p(x,y)$ and $p(y) = \sum_x p(x,y)$. All entropies are assumed finite, and sums run over values of positive probability.

## Joint and conditional entropy

The pair $(X,Y)$ is itself a random variable, whose values are pairs. Its entropy is the **joint entropy**

$$
H(X,Y) = -\sum_{x,y} p(x,y)\log_2 p(x,y)
$$

If $X = x$ is known, $Y$ has the distribution $p(y \mid x) = p(x,y)/p(x)$, with an entropy $H(Y \mid X = x)$ of its own. The **conditional entropy** is the average of these over $x$:

$$
H(Y\mid X) = \sum_x p(x)\,H(Y\mid X = x) = -\sum_{x,y} p(x,y)\log_2 p(y\mid x)
$$

It is the uncertainty about $Y$ that remains, on average, once $X$ is known. It is zero exactly when $Y$ is a function of $X$, since every term of the average must then vanish. The two are tied by the **chain rule**. Since $p(x,y) = p(x)\,p(y\mid x)$, taking $-\log_2$ and averaging over $p(x,y)$ gives

$$
H(X,Y) = H(X) + H(Y\mid X)
$$

To learn both values, learn $X$ first and then whatever is still uncertain about $Y$. The order can be exchanged, so also $H(X,Y) = H(Y) + H(X\mid Y)$.

## Mutual information

The **mutual information** is the drop in uncertainty about $X$ caused by learning $Y$:

$$
I(X;Y) = H(X) - H(X\mid Y)
$$

Replacing $H(X\mid Y)$ by $H(X,Y) - H(Y)$ shows the symmetry:

$$
I(X;Y) = H(X) + H(Y) - H(X,Y) = \sum_{x,y} p(x,y)\log_2\frac{p(x,y)}{p(x)\,p(y)}
$$

The last form compares the true joint probability with the one the pair would have if the variables were independent. In the language of [relative entropy](relative-entropy.md), it is the divergence of the joint distribution from the product of the marginals.

## Worked example: a fault and a lamp

Let $X = 1$ mean that a machine has a fault and $Y = 1$ that its warning lamp is on. The lamp always lights when there is a fault, but it also gives false alarms:

| $p(x,y)$ | lamp off, $Y=0$ | lamp on, $Y=1$ | total |
|---|---|---|---|
| no fault, $X=0$ | 1/2 | 1/4 | 3/4 |
| fault, $X=1$ | 0 | 1/4 | 1/4 |
| total | 1/2 | 1/2 | 1 |

The entropies follow from the table:

- $H(X) = \tfrac34\log_2\tfrac43 + \tfrac14\log_2 4 = 0.811$ bits, and $H(Y) = 1$ bit.
- $H(X,Y) = \tfrac12\cdot1 + \tfrac14\cdot2 + \tfrac14\cdot2 = 1.5$ bits.
- $I(X;Y) = 0.811 + 1 - 1.5 = 0.311$ bits.

Check it through the definition. If the lamp is off there is certainly no fault: entropy $0$. If it is on, fault and no fault are equally likely: entropy $1$ bit. So $H(X\mid Y) = \tfrac12\cdot0 + \tfrac12\cdot1 = 0.5$ bits, and $0.811 - 0.5 = 0.311$ again.

![The entropies of the example drawn to scale. The bars for X and Y overlap by the mutual information, 0.311 bits, and together they cover the joint entropy of 1.5 bits; what sticks out on each side is a conditional entropy.](../../../figures/information-theory/information-and-entropy/information-bars.svg)

Notice that seeing the lamp on makes you *more* uncertain than before, $1$ bit against $0.811$. A single observation can raise uncertainty. What cannot rise is the average over all observations, as the next section proves.

## Information is never negative

**Theorem.** $I(X;Y) \ge 0$, with equality exactly when $X$ and $Y$ are independent.

*Proof.* Use $\ln t \le t - 1$, with equality only at $t = 1$. Over the pairs with $p(x,y) > 0$,

$$
-I(X;Y) = \sum_{x,y} p(x,y)\log_2\frac{p(x)p(y)}{p(x,y)} \le \log_2 e\,\Big(\sum_{x,y} p(x)p(y) - \sum_{x,y}p(x,y)\Big) \le 0
$$

because the second sum is $1$ and the first, taken over some of the pairs, is at most $1$. Equality needs $p(x,y) = p(x)p(y)$ on all pairs with $p(x,y) > 0$, and needs those pairs to carry all the mass of $p(x)p(y)$, so that the product is zero on the others too. That is independence. $\blacksquare$

Three consequences are used constantly. Conditioning does not increase entropy on average: $H(X\mid Y) \le H(X)$. Joint entropy is at most additive: $H(X,Y) \le H(X) + H(Y)$. And since conditional entropies are not negative, $I(X;Y) \le \min(H(X), H(Y))$. The upper limit is reached when one variable is a function of the other; in particular $I(X;X) = H(X)$.

## It sees more than correlation

Let $X$ be $-1$, $0$ or $1$ with equal probability, and $Y = X^2$. The covariance is $\mathbb{E}[X^3] - \mathbb{E}[X]\,\mathbb{E}[X^2] = 0 - 0 = 0$, so the correlation vanishes. Yet $Y$ is determined by $X$: $H(Y\mid X) = 0$ and $I(X;Y) = H(Y) = \tfrac13\log_2 3 + \tfrac23\log_2\tfrac32 = 0.918$ bits. Zero mutual information guarantees independence, which zero correlation does not.

Three variables bring a further surprise. Toss two fair coins $X$ and $Y$ and let $Z$ be $1$ if they differ and $0$ if they agree. Any two of the three are independent, so $I(X;Z) = I(Y;Z) = 0$. Together, however, the two coins determine $Z$: $I(X,Y;Z) = 1$ bit. Information about a target cannot be computed by adding up what each source says separately.

## Processing cannot create information

The **conditional mutual information** $I(X;Y\mid Z)$ is $H(X\mid Z) - H(X\mid Y,Z)$. For each fixed value of $Z$ it is an ordinary mutual information, so its average is not negative. Suppose $Z$ is computed from $Y$ alone, possibly with extra randomness independent of the pair $(X,Y)$. Then once $Y$ is known, $Z$ adds nothing about $X$: $I(X;Z\mid Y) = 0$. Now expand what the pair $(Y,Z)$ says about $X$ in two orders:

$$
I(X;Y) + I(X;Z\mid Y) = I(X;Y,Z) = I(X;Z) + I(X;Y\mid Z)
$$

Both equalities are telescoping sums; the left one is $[H(X) - H(X\mid Y)] + [H(X\mid Y) - H(X\mid Y,Z)]$. The second term on the left is zero and the last term on the right is at least zero, so

$$
I(X;Z) \le I(X;Y)
$$

This is the **data processing inequality**. Filtering, compressing or denoising a signal may make information easier to use, but cannot add information about the source.

## Common mistakes

- **Saying that every observation reduces uncertainty.** Only the average does, as the lamp shows.
- **Reading mutual information as causation.** It is symmetric, so it cannot tell cause from effect.
- **Confusing $H(X\mid Y)$ with $H(Y\mid X)$.** They are $0.5$ and $0.689$ bits in the example. The first is what the lamp leaves unknown about the fault, the second what the fault leaves unknown about the lamp. It is $I$ that is symmetric.
- **Trusting estimates from few samples.** Computing $I$ from observed frequencies tends to give positive values even for independent variables, because random fluctuations look like dependence.

## Connections

This page rests on [Shannon entropy](shannon-entropy.md) alone. Its main use comes next: if $X$ is what is sent into a noisy channel and $Y$ is what comes out, the largest possible $I(X;Y)$ is the [channel capacity](../channel-coding/channel-capacity.md), the highest rate for reliable communication. In machine learning, decision trees can choose the question to ask at each node by the mutual information between the answer and the label, under the name of information gain.
