---
id: information-theory/channel-coding/channel-capacity
title: Channel capacity
summary: The highest rate at which a noisy channel can carry information with vanishing error.
prerequisites: [information-theory/information-and-entropy/mutual-information]
tags: [information-theory, channel-coding, communication]
aliases: [capacità di canale, secondo teorema di Shannon, noisy-channel coding theorem]
references:
  - title: "Channel capacity"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Channel_capacity
    license: CC-BY-SA-4.0
    note: Checked the definition as maximum mutual information, the coding theorem below capacity and the Shannon-Hartley formula.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A noisy line corrupts some of the bits sent through it. Repeating each bit helps: send it three times and take a majority vote. More repetitions give fewer errors, but also fewer message bits per transmitted bit. It is natural to expect that errors can be made arbitrarily rare only by letting the rate go to zero. Shannon proved that this is wrong. Each channel has a number, its capacity, and any rate below it can be achieved with an error probability as small as you like, provided the message is encoded in long enough blocks. Above it, reliable transmission is impossible.

## Definition

A **discrete memoryless channel** takes an input symbol $x$ and delivers an output symbol $y$ with a fixed probability $p(y\mid x)$, independently at each use. Its **capacity** is

$$
C = \max_{p(x)} I(X;Y)
$$

in bits per channel use, where $I$ is the [mutual information](../information-and-entropy/mutual-information.md) between input and output. The channel fixes $p(y\mid x)$; the sender is free to choose how often to use each input, and the maximum is over that choice.

A **code** of block length $n$ and rate $R$ is a list of $2^{nR}$ codewords, each a string of $n$ inputs. (Round to an integer if necessary.) Choosing one codeword conveys $nR$ bits. The receiver sees the $n$ noisy outputs and guesses which codeword was sent; a wrong guess is a block error.

## Two channels computed

**Binary symmetric channel.** Each bit is flipped with probability $p$. Whatever the input, the uncertainty about the output is that of a coin with probability $p$, so $H(Y\mid X) = H(p) = -p\log_2p-(1-p)\log_2(1-p)$. Then $I(X;Y) = H(Y) - H(p) \le 1 - H(p)$, since a binary output has at most one bit of entropy. Equally likely inputs make the output equally likely and reach the bound:

$$
C_\text{flip} = 1 - H(p)
$$

For $p = 0.11$, $H(p) = 0.4999$, so $C \approx 0.5$: a line that flips one bit in nine can still carry, reliably, half a bit per bit sent. For $p = 0.05$, $C = 0.714$.

**Binary erasure channel.** Each bit is lost with probability $e$, and the receiver knows which ones. An erasure leaves the uncertainty $H(X)$ intact and a received bit removes it, so $H(X\mid Y) = e\,H(X)$ and $I(X;Y) = (1-e)H(X)$. The maximum, at $H(X) = 1$, is $C_\text{erasure} = 1 - e$.

**Limits.** Both formulas give $1$ for a perfect channel. For flips, $C = 0$ at $p = \tfrac12$, where the output is independent of the input, and $C = 1$ again at $p = 1$, where the receiver simply inverts every bit. A flip rate of $0.11$ costs half the capacity while an erasure rate of $0.11$ costs only $0.11$: knowing where the damage is matters.

![Left: the capacity of a channel that flips bits and of one that erases them, against the probability of the fault. Right: bounds on the block error for a flip probability of 0.05 and capacity 0.714. At rates 0.5 and 0.6 there are codes whose error lies below the falling curves; at rate 0.8 every code has an error above the dotted curve.](../../../figures/information-theory/channel-coding/channel-capacity-curves.svg)

## The coding theorem

**Theorem.** For every rate $R < C$ and every $\varepsilon > 0$ there is, for all large enough $n$, a code of rate at least $R$ whose block error probability is below $\varepsilon$ for every codeword. For $R > C$ the error probability, averaged over equally likely messages, stays above a positive constant for all large $n$.

### Below capacity: codes chosen at random

The proof for the symmetric channel with $p < \tfrac12$ shows the mechanism. Choose $2^{nR}$ codewords by tossing a fair coin for every bit. Pick a number $\lambda$ with $p < \lambda < \tfrac12$. The decoder looks for a codeword within $r = \lambda n$ bit flips of the received word and succeeds if the transmitted codeword is the only one. Two things can go wrong.

1. *The noise flips more than $\lambda n$ bits.* The expected number of flips is $pn < \lambda n$, and by the law of large numbers this probability tends to zero.
2. *Another codeword lies within distance $\lambda n$ of the received word.* A wrong codeword was drawn independently of the received word, so it is uniform among the $2^n$ strings. The number of strings within distance $\lambda n$ of a given one is at most $2^{nH(\lambda)}$, so each wrong codeword is a problem with probability at most $2^{nH(\lambda)}/2^n$. There are fewer than $2^{nR}$ of them, so the total is at most

$$
2^{nR}\cdot 2^{nH(\lambda)}\cdot 2^{-n} = 2^{-n(1 - H(\lambda) - R)}
$$

If $R < 1 - H(p)$, choose $\lambda$ so close to $p$ that $R < 1 - H(\lambda)$ still holds. Then the second probability also tends to zero. These are averages over random codes, so for each $n$ at least one code does as well as the average. Discarding the worst half of its codewords costs only $1/n$ in rate and leaves none whose error exceeds twice that average.

The count of strings used above comes from the binomial theorem. With $r = \lambda n$ and $\lambda \le \tfrac12$, the ratio $\lambda/(1-\lambda)$ is at most $1$, so for $i \le r$ we have $\lambda^i(1-\lambda)^{n-i} \ge \lambda^r(1-\lambda)^{n-r} = 2^{-nH(\lambda)}$. Hence $1 \ge \sum_{i\le r}\binom ni\lambda^i(1-\lambda)^{n-i} \ge 2^{-nH(\lambda)}\sum_{i\le r}\binom ni$.

### Above capacity: a bound for every code

Let the message $W$ be uniform among $2^{nR}$, and let $P_e$ be the probability of guessing it wrong from the output $Y^n = (Y_1, \dots, Y_n)$. What remains unknown about $W$ after seeing the output is at most the answer to "was the guess wrong?", worth at most $1$ bit, plus, when it was wrong, at most the $nR$ bits of $W$. So $H(W\mid Y^n) \le 1 + P_e\,nR$; this is Fano's inequality. Moreover $I(W;Y^n) \le nC$: by the data processing inequality it is at most $I(X^n;Y^n)$, and

$$
I(X^n;Y^n) = H(Y^n) - \sum_i H(Y_i\mid X_i) \le \sum_i \big[H(Y_i) - H(Y_i\mid X_i)\big] \le nC
$$

because the channel acts independently on each symbol and joint entropy is at most the sum of the entropies. Combining, $nR = H(W) = I(W;Y^n) + H(W\mid Y^n) \le nC + 1 + P_e nR$, and

$$
P_e \ge 1 - \frac{C}{R} - \frac{1}{nR}
$$

which for $R > C$ tends to a positive number.

## Repetition compared with coding

Take $p = 0.05$. Majority voting gives these error probabilities per message bit:

| copies | rate | error per bit |
|---|---|---|
| 1 | 1 | 0.05 |
| 3 | 1/3 | 0.00725 |
| 5 | 1/5 | 0.00116 |
| 7 | 1/7 | 0.00019 |

The row for three copies is $3p^2(1-p) + p^3 = 0.007125 + 0.000125$. Errors fall only as the rate falls. The theorem offers something different: keep the rate at $0.5$, which is below $C = 0.714$, and increase $n$. The random coding bound in the figure falls below $10^{-4}$ for a whole block at $n = 350$, that is $175$ message bits. At rate $0.6$, closer to capacity, the same block length only guarantees about $2\times10^{-2}$. The closer the rate is to capacity, the longer the blocks must be.

## Channels with Gaussian noise

Physical links have real-valued signals. For a channel of bandwidth $B$ in hertz with additive white Gaussian noise, average signal power $S$ and noise power $N$ in the band, the capacity is given by the Shannon-Hartley formula

$$
C = B\log_2\left(1 + \frac SN\right) \text{ bits per second}
$$

With $B = 3000\unit{Hz}$ and $S/N = 1000$ (30 dB), $C = 3000 \times 9.967 \approx 29\,900$ bits per second. When $S/N$ is large, doubling the power adds only about one bit per second for each hertz. At fixed $S/N$, doubling the bandwidth doubles the capacity.

## Common mistakes

- **Taking capacity as the raw speed of the line.** It counts message bits after the redundancy needed for reliability has been paid.
- **Expecting zero error.** The theorem promises errors as small as you like, not absent.
- **Reading the theorem as a construction.** It shows that good codes exist, but a random code of rate $R$ has $2^{nR}$ codewords, far too many to search. Finding codes with fast decoders is a separate problem.
- **Forgetting the assumptions.** The formula is for a memoryless channel with known, fixed statistics. Errors that arrive in bursts need a different model.

## Connections

The definition builds on mutual information. The decoder used in the proof looks for a codeword close to the received word. Decoding by closeness is the subject of [Hamming distance and error correction](hamming-distance-and-error-correction.md), where the codes are explicit and short. Linear codes and Reed-Solomon codes then supply the algebra that makes decoding practical.
