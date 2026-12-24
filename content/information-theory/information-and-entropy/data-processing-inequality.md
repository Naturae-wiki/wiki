---
id: information-theory/information-and-entropy/data-processing-inequality
title: Data processing inequality
summary: No processing of data can increase what they tell about their source.
prerequisites: [information-theory/information-and-entropy/mutual-information, probability-and-statistics/probability/conditional-probability-and-independence]
tags: [information-theory, mutual-information, statistics]
aliases: [disuguaglianza di elaborazione dei dati, disuguaglianza del trattamento dei dati]
references:
  - title: Divergences, the Data Processing Inequality and its Gap
    author: Raphael Sayer, Robert C. Williamson
    url: https://arxiv.org/abs/2612.07726
    license: CC-BY-4.0
    note: 'Checked Theorem 7 (inequality for f-divergences under a Markov kernel) and the text after it: processing cannot add information, sufficient statistics give equality.'
  - title: "Information Theory (Dive into Deep Learning, appendix)"
    author: Zhang et al.
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/information-theory.md
    license: CC-BY-SA-4.0
    note: Checked that mutual information is symmetric and non-negative. The inequality itself is proved here.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A blurred photograph can be sharpened until the number plate looks readable. Has the sharpening recovered something that the blurred file did not contain? If the program worked from that file alone, it has not. Whatever the processed picture says about the plate was already in the blurred one, perhaps in a form that the eye could not use. The data processing inequality states this in terms of mutual information. It is a short theorem with wide use: it limits what a statistic, a decoder or a neural network can extract, and it says exactly when a summary of the data loses nothing.

## Statement

Let $X$ be the source, $Y$ the data and $Z$ the result of processing the data. The assumption is that $Z$ is produced from $Y$ alone, possibly with random choices that are independent of everything else. In terms of [conditional probability](../../probability-and-statistics/probability/conditional-probability-and-independence.md),

$$
p(z\mid x,y)=p(z\mid y)
$$

for all $x,y$ with $p(x,y)>0$. We then say that $X\to Y\to Z$ is a **Markov chain**. Equivalently, $X$ and $Z$ are independent once $Y$ is given: $p(x,z\mid y)=p(x\mid y)\,p(z\mid y)$. This second form is symmetric in $X$ and $Z$, so $Z\to Y\to X$ is a Markov chain too. The arrows describe a pattern of independence, not a direction in time.

**Theorem (data processing inequality).** If $X\to Y\to Z$ is a Markov chain, then

$$
I(X;Z)\le I(X;Y)\qquad\text{and}\qquad I(X;Z)\le I(Y;Z)
$$

## Proof and the case of equality

The [mutual information](mutual-information.md) of $X$ with the pair $(Y,Z)$ can be expanded in two orders by the chain rule:

$$
I(X;Y)+I(X;Z\mid Y) = I(X;Y,Z) = I(X;Z)+I(X;Y\mid Z)
$$

The Markov assumption says that $X$ and $Z$ are independent given $Y$, so $I(X;Z\mid Y)=0$. Therefore

$$
I(X;Y)-I(X;Z)=I(X;Y\mid Z)\ge0
$$

because a conditional mutual information is an average of ordinary ones, none of them negative. Reading the chain backwards gives the second inequality. $\blacksquare$

The identity is more informative than the inequality. The loss is exactly $I(X;Y\mid Z)$: what the original data still say about the source to someone who has already seen the processed version. Nothing is lost if and only if this is zero, that is, when $X\to Z\to Y$ is a Markov chain as well.

## Worked example: copies of copies

Let $X$ be a fair bit. A noisy copy $Y$ differs from $X$ with probability $0.1$. Then $Y$ is copied again by a worse machine, which flips it with probability $0.2$, independently of the first error, giving $Z$.

$Z$ differs from $X$ when exactly one of the two flips happens, with probability $0.1\cdot0.8+0.9\cdot0.2=0.26$. For a fair bit and a copy with error probability $e$ the mutual information is $1-H(e)$, where $H(e)=-e\log_2e-(1-e)\log_2(1-e)$. So

- $I(X;Y)=1-H(0.1)=0.531$ bits,
- $I(Y;Z)=1-H(0.2)=0.278$ bits,
- $I(X;Z)=1-H(0.26)=0.173$ bits.

The last is smaller than both the others. The chain is worse than its worst link.

Repeating the first machine shows how the loss accumulates. If the error after $k$ copies is $e_k$, then $1-2e_{k+1}=(1-2e_k)(1-2\cdot0.1)$, as multiplying out confirms, so $e_k=\tfrac12(1-0.8^k)$. The error approaches $\tfrac12$ and the information approaches zero.

![Information about a fair source bit after repeated copying, when each copy flips the bit with probability 0.1. Every stage lowers it, from 1 bit in the original to 0.050 bits in the sixth copy, while the error probability in the bottom row climbs towards one half.](../../../figures/information-theory/information-and-entropy/noise-stages.svg)

No device placed after the sixth copy can bring the information back. What an engineer can do is act earlier, by putting redundancy into $X$ before the noise. This is the purpose of error-correcting codes.

## Summaries that lose nothing

Now copy the bit $X$ three times from the original, independently, each copy flipped with probability $0.1$. The data are $Y=(Y_1,Y_2,Y_3)$. Consider two ways of summarising them.

**The count of ones**, $K=Y_1+Y_2+Y_3$. For either value of $X$, all strings with the same count have the same probability: $001$, $010$ and $100$ each have probability $0.081$ if $X=0$ and $0.009$ if $X=1$. So once $K$ is known, the string is uniform among those with that count, whatever $X$ is. In other words $X\to K\to Y$ is a Markov chain, there is equality, and $I(X;K)=I(X;Y)$. Its value follows from the count probabilities, $0.729,\,0.243,\,0.027,\,0.001$ for $X=0$ and the reverse for $X=1$: it is $0.862$ bits.

**The majority**, $M=1$ if $K\ge2$. It is wrong when two or three copies are flipped, with probability $0.027+0.001=0.028$, so $I(X;M)=1-H(0.028)=0.816$ bits. The missing $0.047$ bits are the difference between a unanimous vote and a narrow one, which the majority hides. The majority is still the best guess of $X$ from these data; a best guess and a lossless summary are different things.

A summary $T(Y)$ with $I(X;T)=I(X;Y)$, whatever distribution the source has, is called a **sufficient statistic** for $X$. Any one-to-one transformation of the data is sufficient, since it can be undone. The useful sufficient statistics are much shorter than the data, like the count of ones in a long sequence of tosses of a coin with unknown bias.

## A limit on every guess

The inequality turns a computation about channels into a bound on all algorithms. Suppose a fair bit $X$ must be guessed from data $Y$ by any method, giving $\hat X$. Then $X\to Y\to\hat X$, so $I(X;\hat X)\le I(X;Y)$. Let $e$ be the probability of a wrong guess and $E$ the indicator of a mistake. Since $X$ is determined by $\hat X$ and $E$, we have $H(X\mid\hat X)\le H(E)=H(e)$. Hence

$$
H(e)\ge H(X\mid\hat X)=1-I(X;\hat X)\ge 1-I(X;Y)
$$

This is Fano's inequality for one bit. For data with $I(X;Y)=0.173$ it gives $H(e)\ge0.827$, so $e\ge0.26$. The simple guess "$X$ is whatever $Z$ shows" in the example reaches this value. No cleverer analysis of $Z$ can do better.

## When the inequality seems to fail

Let $X$ be a fair bit, $Y$ its copy with error probability $0.1$, and let $N$ be $1$ when the flip occurred. If a program outputs $Z=Y\oplus N$, the exclusive or, then $Z=X$ and $I(X;Z)=1>0.531$. There is no contradiction. The program used $N$, which is not a function of $Y$ and not independent of the pair $(X,Y)$, so $X\to Y\to Z$ is not a Markov chain. Whenever processing appears to create information, look for the second input. A program that sharpens photographs may have learned from other images what number plates look like. This prior knowledge can help it use the blurred data and choose a plausible answer, but it cannot tell which plate was in front of this camera beyond what the blurred file supports.

## Common mistakes

- **Concluding that processing is useless.** The theorem ignores computing effort. Decrypting a message with a known key adds no information, but it makes the message readable.
- **Applying it to a single outcome.** It concerns averages. A particular $z$ may leave less uncertainty about $X$ than a particular $y$ does.
- **Applying it to entropy without care.** For a deterministic function $H(g(Y))\le H(Y)$ for discrete variables, but adding random noise can raise the entropy of the output. It is the information about $X$ that cannot grow.
- **Forgetting the assumption.** Check that everything the processor used is included in $Y$.

## Connections

The proof rests on the chain rule and on the non-negativity of mutual information. The inequality is the step that extends the converse half of the coding theorem for [channel capacity](../channel-coding/channel-capacity.md) from channel inputs to messages: encoder and decoder are processing stages, and they cannot raise the information passed by the channel between them.
