---
id: information-theory/information-and-entropy/entropy-rate
title: Entropy rate
summary: The information per symbol of a source with memory, computed for Markov chains and estimated for text.
prerequisites: [information-theory/information-and-entropy/mutual-information, probability-and-statistics/stochastic-processes/markov-chains]
tags: [information-theory, entropy, markov-chains]
aliases: [tasso di entropia, entropia di sorgente, source information rate]
references:
  - title: The entropy rate of Linear Additive Markov Processes
    author: Bridget Smart, Matthew Roughan, Lewis Mitchell
    url: https://arxiv.org/abs/2211.05350
    license: CC-BY-4.0
    note: 'Section ''Entropy and Entropy Rate'': both limit definitions, their equality for stationary processes, Markov chain formula, lossless compression bound.'
  - title: "Information Theory (Dive into Deep Learning, appendix)"
    author: Zhang et al.
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/information-theory.md
    license: CC-BY-SA-4.0
    note: Checked conditional entropy and its relation to joint entropy. The theorem on the rate and the Markov formula are proved here.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In English text a `q` is nearly always followed by a `u`. Seeing that `u` tells the reader almost nothing, even though `u` on its own is not a very common letter. The entropy of single letters ignores this, and so overstates how much information a text carries. The entropy rate corrects it: it is the average information brought by one more symbol to someone who has already seen all the previous ones. It is also the limit below which no lossless compressor can go, on average, for a source whose statistics do not change with time.

## Two definitions

Let $X_1,X_2,\dots$ be a random sequence of symbols from a finite alphabet. Two quantities deserve the name of information per symbol. One divides the entropy of a long block by its length:

$$
\bar H = \lim_{n\to\infty}\frac1n H(X_1,\dots,X_n)
$$

The other looks at one new symbol when the past is known:

$$
\bar H' = \lim_{n\to\infty} H(X_n\mid X_1,\dots,X_{n-1})
$$

A sequence is **stationary** if the joint distribution of any group of its symbols is unchanged when all their positions are shifted by the same amount.

**Theorem.** For a stationary sequence both limits exist and are equal. The common value is the **entropy rate**.

*Proof.* Let $b_n=H(X_n\mid X_1,\dots,X_{n-1})$, with $b_1=H(X_1)$. Conditioning on more variables cannot raise entropy, so

$$
b_{n+1} = H(X_{n+1}\mid X_1,\dots,X_n) \le H(X_{n+1}\mid X_2,\dots,X_n) = b_n
$$

where the last step is stationarity. The numbers $b_n$ never increase and are never negative, so they have a limit $\bar H'$. By the chain rule, the entropy of a block is the sum of these terms, $H(X_1,\dots,X_n)=b_1+\dots+b_n$. Hence $\frac1nH(X_1,\dots,X_n)$ is the average of the first $n$ terms of a sequence that converges to $\bar H'$. Such an average has the same limit: given $\varepsilon>0$, all terms after some index $m$ are within $\varepsilon$ of $\bar H'$, and the first $m$ terms contribute a fixed sum divided by $n$, which tends to $0$. $\blacksquare$

The proof gives a useful order as well. Since the $b_n$ do not increase, the average of the first $n$ is at least the last one, so

$$
\bar H \le b_n \le \tfrac1nH(X_1,\dots,X_n) \le H(X_1)
$$

Both finite quantities approach the rate from above, and the conditional one is at least as close.

**Independent symbols.** If the symbols are independent with the same distribution, then $b_n=H(X_1)$ for every $n$ and the rate is the ordinary entropy. Memory can only lower it.

## Markov chains

For a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) with transition matrix $P$, started from a stationary distribution $\vec\pi$, the next state depends on the past only through the present state. So $b_n=H(X_n\mid X_{n-1})$ for all $n\ge2$: the limit is reached at the second symbol. Averaging the entropy of each row of $P$ over the state where the chain is,

$$
\bar H = -\sum_i\pi_i\sum_jP_{ij}\log_2P_{ij}
$$

If the chain is irreducible the same rate is reached from any starting state, because the fraction of time spent in state $i$ tends to $\pi_i$ whatever the start.

**Example.** Take the two-state chain

$$
P=\begin{pmatrix}0.9&0.1\\0.5&0.5\end{pmatrix},\qquad \vec\pi=\left(\tfrac56,\tfrac16\right)
$$

The first row has entropy $0.9\log_2\frac1{0.9}+0.1\log_2 10=0.4690$ bits and the second exactly $1$ bit. Then

$$
\bar H=\tfrac56(0.4690)+\tfrac16(1)=0.5575\ \text{bits per symbol}
$$

Ignoring the memory, one would compute the entropy of a symbol that takes its two values with probabilities $\frac56$ and $\frac16$, which is $0.6500$ bits. The difference, $0.0925$ bits, is the mutual information $I(X_1;X_2)$ between neighbouring symbols. The block entropy is $H(X_1,\dots,X_n)=0.6500+(n-1)\,0.5575$, so for $n=10$ the entropy per symbol is $0.5667$, and the excess over the rate, $0.0925/n$, disappears slowly.

**Limiting cases.** If both rows of $P$ equal $\vec\pi$, the chain has no memory and the formula gives $H(\vec\pi)$. If the chain alternates $0,1,0,1,\dots$ with certainty and the first state is a fair coin toss, each symbol alone has an entropy of $1$ bit, but every row has entropy $0$ and so has the rate: after the first symbol there is nothing left to learn.

## The limit of compression

Encode blocks of $n$ symbols with a prefix code. The mean length of the best code lies between $H(X_1,\dots,X_n)$ and $H(X_1,\dots,X_n)+1$, so per symbol it lies between $\frac1nH(X_1,\dots,X_n)$ and that value plus $\frac1n$. As $n$ grows both ends tend to the entropy rate. No choice of block length beats it, since the lower end is never below $\bar H$.

In the example, $1000$ symbols need at least $0.6500+999\times0.5575\approx557.6$ bits on average. A code that treats the symbols as independent needs about $650$. A code that uses the previous symbol, with one set of probabilities for each state, can come close to the lower figure.

## Estimating the rate from data

For real text the probabilities are unknown. The natural estimate counts how often each block of $k+1$ symbols appears and computes the entropy of the last symbol given the $k$ before it. In principle a larger $k$ is better, since $b_{k+1}$ approaches the rate from above. In practice there is a trap. With $a$ letters there are $a^{k+1}$ possible blocks, and once these outnumber the data, many contexts have been seen only once. The symbol that followed such a context then looks certain, and the estimated entropy falls towards zero.

The figure shows this on a simulated run of the chain above, for which we know the truth.

![Estimated entropy of the next symbol given the k previous ones, for the two-state chain. The first step, from k equal to 0 to 1, captures all the memory. With 200 symbols the estimate then sinks far below the exact 0.557 bits, an effect of sparse counts; with 100,000 symbols it stays near the exact value for much longer before it too begins to fall.](../../../figures/information-theory/information-and-entropy/block-entropy-estimates.svg)

With $200$ symbols and $k=12$ the estimate is $0.229$ bits, less than half the true rate. The sample contains only $188$ blocks of $13$ symbols, while $2^{13}=8192$ are possible.

Trustworthy estimates for text come from a predictor tested on data it was not trained on. If a model gives probability $q(x_i\mid x_1,\dots,x_{i-1})$ to each symbol, then its expected value of $-\log_2q$ is the true conditional entropy plus a relative entropy, which is not negative. The average over a long test text is thus an estimate of an upper bound for the rate, and a better model gives a tighter one. The compressed size of a long file, divided by its number of symbols, plays the same role. Such numbers depend on the alphabet and on the kind of text, so an entropy "of English" always needs these to be stated.

## Common mistakes

- **Averaging the rows of $P$ with equal weights.** In the example this gives $0.734$ bits. The weights are the stationary probabilities.
- **Using the entropy of $\vec\pi$.** That is the entropy of a single symbol, and equals the rate only without memory.
- **Assuming the Markov formula for functions of a chain.** If several states are merged into one visible symbol, the visible sequence is in general not a Markov chain, and its rate may have no simple formula.
- **Taking a low estimate as a discovery.** With long contexts, first check that each context has been seen many times.
- **Assuming the limit exists.** For a source whose statistics keep changing, $\frac1nH(X_1,\dots,X_n)$ may oscillate for ever.

## Connections

The entropy rate extends [Shannon entropy](shannon-entropy.md) from one symbol to a process, using the chain rule and the effect of conditioning from [mutual information](mutual-information.md). It takes the place of $H$ in the [source coding theorem](../source-coding/source-coding-theorem.md) when symbols depend on each other. [Dictionary compression](../source-coding/dictionary-compression.md) exploits the same dependence without being told the probabilities.
