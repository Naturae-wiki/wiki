---
id: information-theory/source-coding/source-coding-theorem
title: Source coding theorem
summary: Entropy is the limit to lossless compression, proved with typical sequences.
prerequisites: [information-theory/source-coding/prefix-codes]
tags: [information-theory, source-coding, data-compression]
aliases: [teorema della codifica di sorgente, primo teorema di Shannon, noiseless coding theorem]
references:
  - title: "Shannon's source coding theorem"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Shannon%27s_source_coding_theorem
    license: CC-BY-SA-4.0
    note: Checked the statement and converse for independent, identically distributed sources, the role of the typical set, the name noiseless coding theorem and the 1948 paper.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Toss a coin that lands heads one time in ten, a thousand times, and write down the result as a string of zeros and ones, with 1 for heads. There are $2^{1000}$ possible strings, but nearly all of them are irrelevant: you will see about 100 ones, and strings with 500 ones are so improbable that you can plan as if they did not exist. A compressor needs short names only for the strings that are likely to occur. The source coding theorem, published by Claude Shannon in 1948, counts those strings. There are about $2^{nH}$ of them among sequences of length $n$, where $H$ is the [entropy](../information-and-entropy/shannon-entropy.md) of one symbol, so naming one takes about $nH$ bits, and no method can do with appreciably fewer.

## Statement

Let $X_1, X_2, \dots$ be independent random variables with the same distribution $p$ on a finite alphabet of $K$ symbols, and let $H = \sum_x p(x)\log_2 \frac{1}{p(x)}$ in bits. A **fixed-length code of rate $R$** gives names of $nR$ bits (rounded down to a whole number) to some of the sequences of length $n$; the others are lost, and the probability of drawing one of them is the error probability.

- **Achievability.** If $R > H$, there are codes of rate $R$ whose error probability tends to $0$ as $n \to \infty$.
- **Converse.** If $R < H$, the error probability of every sequence of codes of rate $R$ tends to $1$.

If no loss at all is allowed, the length of the codeword must vary. Then the least possible average length per symbol, among uniquely decodable binary codes for blocks of $n$ symbols, lies between $H$ and $H + 1/n$, and so tends to $H$.

## Typical sequences

By independence, a sequence $x^n = (x_1, \dots, x_n)$ has probability $p(x^n) = p(x_1)\cdots p(x_n)$. Its surprise per symbol is therefore an average of $n$ independent terms:

$$
\frac1n \log_2\frac{1}{p(x^n)} = \frac1n\sum_{i=1}^n \log_2\frac{1}{p(x_i)}
$$

Each term has expected value $H$. Let $\sigma^2$ be its variance, which is finite because the alphabet is finite. The average has mean $H$ and variance $\sigma^2/n$, so Chebyshev's inequality bounds the probability that it is further than $\varepsilon$ from $H$ by $\sigma^2/(n\varepsilon^2)$. Call a sequence **typical** if it is within $\varepsilon$:

$$
A_\varepsilon = \left\{ x^n : 2^{-n(H+\varepsilon)} \le p(x^n) \le 2^{-n(H-\varepsilon)} \right\}
$$

Two facts follow for each fixed $\varepsilon > 0$.

1. $P(A_\varepsilon) \ge 1 - \sigma^2/(n\varepsilon^2)$, which tends to $1$.
2. $A_\varepsilon$ has at most $2^{n(H+\varepsilon)}$ elements, because each has probability at least $2^{-n(H+\varepsilon)}$ and the probabilities add up to at most $1$.

So almost all the probability sits on a set of roughly $2^{nH}$ sequences, each with probability roughly $2^{-nH}$. If $p$ is not uniform, $H < \log_2 K$, and for $\varepsilon < \log_2 K - H$ that set is a vanishing fraction of all $K^n = 2^{n\log_2 K}$ sequences.

## Proof of the theorem

**Achievability.** Given $R > H$, choose $\varepsilon = (R-H)/2$. The typical set has at most $2^{n(H + \varepsilon)} = 2^{n(R - \varepsilon)}$ elements. Once $n\varepsilon \ge 1$ this is at most $2^{nR-1}$, which is no more than the number of names of $nR$ bits even after rounding down. Give a name to each typical sequence. The error probability is at most $P(\text{not typical}) \le \sigma^2/(n\varepsilon^2) \to 0$.

**Converse.** Given $R < H$, a code names at most $2^{nR}$ sequences; let $B$ be their set. Choose $\varepsilon = (H-R)/2$ and split $B$ into its untypical and typical parts. The first has probability at most $P(\text{not typical})$. The second has at most $2^{nR}$ elements, each of probability at most $2^{-n(H-\varepsilon)}$. Hence

$$
P(B) \le \frac{\sigma^2}{n\varepsilon^2} + 2^{nR}\, 2^{-n(H-\varepsilon)} = \frac{\sigma^2}{n\varepsilon^2} + 2^{-n\varepsilon} \to 0
$$

The probability of being able to recover the sequence vanishes, whatever $B$ was chosen.

**No loss.** Treat the block $x^n$ as one symbol of a large alphabet. Its entropy is $nH$, since entropies of independent variables add. Leave out blocks of probability zero, which never occur. Codeword lengths $\ell(x^n) = \lceil \log_2 1/p(x^n) \rceil$ satisfy the Kraft inequality, because $\sum 2^{-\ell(x^n)} \le \sum p(x^n) = 1$, so a [prefix code](prefix-codes.md) with these lengths exists. Rounding up adds less than one bit, and the average length is below $nH + 1$, that is, below $H + 1/n$ per symbol.

In the other direction, let $\ell$ be the lengths of any uniquely decodable code for a variable $Y$ with distribution $q$. With $\log_2 t \le (t-1)\log_2 e$ and the Kraft inequality,

$$
H(Y) - \sum_y q(y)\,\ell(y) = \sum_y q(y) \log_2 \frac{2^{-\ell(y)}}{q(y)} \le \log_2 e\left(\sum_y 2^{-\ell(y)} - 1\right) \le 0
$$

For $Y = x^n$ this says that the average length is at least $nH$.

## Example: ten tosses of a biased coin

Let 1 have probability $0.1$, so that $H = 0.469$ bits. A particular sequence of 10 tosses with $k$ ones has probability $0.1^k\, 0.9^{10-k}$. Its surprise per toss is $\left(3.322\,k + 0.152\,(10-k)\right)/10$, using $\log_2 10 = 3.322$ and $\log_2 (1/0.9) = 0.152$.

| Ones $k$ | Sequences | Surprise per toss | Probability of the class |
|---|---|---|---|
| 0 | 1 | 0.152 | 0.349 |
| 1 | 10 | 0.469 | 0.387 |
| 2 | 45 | 0.786 | 0.194 |
| 3 | 120 | 1.103 | 0.057 |

With $\varepsilon = 0.32$ the typical sequences are those with at most two ones. There are $1 + 10 + 45 = 56$, below the bound $2^{10 \times 0.789} \approx 237$, and together they have probability $0.930$. They are about 5% of the 1024 sequences. Six bits suffice to number them, since $2^6 = 64$, so a code of $0.6$ bits per toss fails 7% of the time.

The same set gives a code without loss. Send a flag bit, then either the 6-bit number of a typical sequence or the 10 tosses as they are. The average is $0.930 \times 7 + 0.070 \times 11 \approx 7.28$ bits, already less than 10, though well above $nH = 4.69$.

Longer blocks close the gap. The program finds the smallest number of bits with which at least 99% of the probability can be given names. It takes sequences from the most probable downwards, which is the best possible choice, and uses whole numbers throughout: a sequence with $k$ ones has probability $9^{n-k}/10^n$.

```python
from math import comb

def bits_needed(n):
    goal = 99 * 10**n                  # 99% of the total weight, times 100
    weight = named = 0
    for k in range(n + 1):             # fewer ones means more probable
        one = 9**(n - k)               # weight of a single sequence
        missing = goal - 100 * weight
        take = min(comb(n, k), -(-missing // (100 * one)))
        weight += take * one
        named += take
        if 100 * weight >= goal:
            return (named - 1).bit_length()

for n in (10, 100, 1000, 10000):
    b = bits_needed(n)
    print(n, b, b / n)
```

```output
10 8 0.8
100 63 0.63
1000 532 0.532
10000 4902 0.4902
```

The rate falls towards $0.469$, slowly: by Chebyshev's bound, the deviation $\varepsilon$ that must be allowed shrinks like $1/\sqrt n$. The figure shows the whole trade-off. As $n$ grows, the curve turns into a step at $R = H$, which is what the two halves of the theorem say.

![Error probability of the best fixed-length code for a coin with probability 0.1 of heads, against the rate in bits per toss, for blocks of 10, 100 and 1000 tosses. To the right of the entropy the error falls to 0 as the block grows, and to the left it rises to 1.](../../../figures/information-theory/source-coding/source-coding-threshold.svg)

## A limiting case

If all $K$ symbols are equally likely, $H = \log_2 K$ and every sequence is typical. The theorem then allows no compression below the plain numbering of all the sequences. For a fair coin, that means one bit per toss. At the other end, if one symbol has probability $1$, then $H = 0$ and the only possible sequence needs no name.

## Common mistakes

- **Taking the bound to hold for every file.** The theorem concerns averages and probabilities for a stated source. A particular string can be compressed below $nH$: all zeros is the most probable outcome of the biased coin and deserves a very short name. Conversely, no lossless compressor shortens every string, since there are $2^n$ strings of $n$ bits and only $2^n - 1$ shorter ones, counting the empty string.
- **Believing that the typical set holds the most probable sequences.** With $\varepsilon = 0.2$ in the example, the typical sequences are the ten with exactly one 1, and the string of ten zeros, nine times as probable as each of them, is left out. Typical sequences dominate by number, not by individual probability.
- **Expecting the bound symbol by symbol.** Coding one toss at a time costs at least a whole bit, more than twice $H$. The gain comes from blocks.
- **Forgetting the independence.** In English text letters depend on their neighbours, and the entropy of single-letter frequencies is not the limit. For many sources with memory, including stationary ergodic ones, the entropy rate $\lim H(X_1,\dots,X_n)/n$ takes the place of $H$.

## Connections

The theorem says what is possible and leaves the engineering open: a list of $2^{nH}$ names is hopeless for $n = 1000$. Huffman coding finds the best prefix code for a given alphabet, arithmetic coding handles long blocks without listing them, and dictionary methods work without knowing $p$. The same typical sets, applied to pairs of sequences, lead to the theorem for noisy channels, where [channel capacity](../channel-coding/channel-capacity.md) plays the part that entropy plays here.
