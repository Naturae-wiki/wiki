---
id: information-theory/source-coding/arithmetic-coding
title: Arithmetic coding
summary: Encoding a whole message as an interval of numbers, so that its length approaches the entropy.
prerequisites: [information-theory/source-coding/source-coding-theorem]
tags: [information-theory, source-coding, compression]
aliases: [codifica aritmetica, codificatore aritmetico, range coding]
references:
  - title: "Dive into Deep Learning: Information Theory"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/information-theory.md
    license: CC-BY-SA-4.0
    note: Checked only the entropy, and that the cross-entropy of a wrong model is the entropy plus the relative entropy. The coder itself is proved on the page.
  - title: "Computer Networks: A Systems Approach, Multimedia Data"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/data/multimedia.rst
    license: CC-BY-4.0
    note: Checked that the JPEG standard allows arithmetic coding in place of a Huffman code.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A code that gives each symbol its own word must spend a whole number of bits on it. A symbol of probability $0.9$ deserves $0.152$ bits and receives at least 1. Arithmetic coding gives up the idea of a word per symbol. It turns the whole message into one interval of numbers between 0 and 1, narrowing it with every symbol: a little for a probable symbol, a lot for an improbable one. In the end it transmits a number inside the interval. The narrower the interval, the more digits are needed to point into it, and the count comes out within two bits of the ideal length for the *whole message*.

## Narrowing an interval

Order the symbols of the alphabet and give each a slice of $[0, 1)$ as wide as its probability. Symbol $s$ gets $[c_s, c_s + p_s)$, where $c_s$ is the sum of the probabilities of the symbols before it. The encoder keeps an interval with lower end $\text{low}$ and width $w$, at first $[0, 1)$. For each symbol $s$ of the message it keeps the slice of the current interval that corresponds to $s$:

$$
\text{low} \leftarrow \text{low} + w\, c_s, \qquad w \leftarrow w\, p_s .
$$

After the message $x_1 \dots x_n$ the width is $p(x_1)\, p(x_2) \cdots p(x_n)$, the probability of the message when the symbols are independent. Different messages of the same length get disjoint intervals: at the first position where they differ they enter different slices, and from there on they stay inside them. The intervals of all messages of length $n$ together fill $[0, 1)$ exactly.

## Worked example

Let a, b, c have probabilities $0.6$, $0.3$, $0.1$, so the slices are $[0, 0.6)$, $[0.6, 0.9)$ and $[0.9, 1)$. Encode the message `abac`.

| Symbol | low | width | interval |
|---|---|---|---|
| a | $0$ | $0.6$ | $[0,\ 0.6)$ |
| b | $0 + 0.6 \cdot 0.6 = 0.36$ | $0.6 \cdot 0.3 = 0.18$ | $[0.36,\ 0.54)$ |
| a | $0.36$ | $0.18 \cdot 0.6 = 0.108$ | $[0.36,\ 0.468)$ |
| c | $0.36 + 0.108 \cdot 0.9 = 0.4572$ | $0.108 \cdot 0.1 = 0.0108$ | $[0.4572,\ 0.468)$ |

![The four steps of encoding abac. Each bar is the current interval drawn at full width and divided in the proportions 0.6, 0.3 and 0.1; the shaded slice is chosen by the next symbol and becomes the whole of the bar below. The numbers under a bar are its true ends.](../../../figures/information-theory/source-coding/arithmetic-intervals.svg)

Now choose a binary number to send. With 8 bits after the point, $118/256 = 0.4609$ lies in the interval, and so does everything up to $119/256 = 0.4648$. So the word `01110110`, which is 118 in binary, identifies the message even if other bits follow, because every number that begins with these digits lies between those two values.

To decode, read the number $0.4609$. It lies in $[0, 0.6)$, so the first symbol is a. Undo the step, by subtracting the start of the slice and dividing by its width: $0.4609 / 0.6 = 0.7682$. This lies in $[0.6, 0.9)$, so the next symbol is b, and $(0.7682 - 0.6)/0.3 = 0.5608$ gives a. Then $0.5608/0.6 = 0.9346$ gives c. The number itself does not say where to stop, since $0.4609$ also lies in the intervals of a, ab and aba, and in that of some message of every greater length. Either the length is sent separately, or the alphabet contains a special end symbol with a small probability of its own.

## How many bits are needed

**Theorem.** An interval $[\text{low}, \text{low} + w)$ with $0 < w \le 1$, inside $[0, 1)$, contains all numbers that begin with some word of $\ell = \lceil \log_2 (1/w) \rceil + 1$ bits.

*Proof.* The choice of $\ell$ gives $2^{-\ell} \le w/2$. Let $k$ be the smallest integer with $k\, 2^{-\ell} \ge \text{low}$, so that $k\, 2^{-\ell} < \text{low} + 2^{-\ell}$. The numbers that begin with the $\ell$ digits of $k$ fill $[k\, 2^{-\ell}, (k+1)\, 2^{-\ell})$. The lower end is at least $\text{low}$, and the upper end is less than $\text{low} + 2 \cdot 2^{-\ell} \le \text{low} + w$. $\square$

In the example $\log_2(1/0.0108) = 6.53$, so $\ell = 8$, as found.

For messages of a fixed length $n$ the words form a [prefix code](prefix-codes.md): if one word began another, the numbers starting with the second would lie in both intervals, which are disjoint. As $\lceil t \rceil < t + 1$, the length is less than $\log_2 (1/w) + 2$. Taking the mean over independent symbols with entropy $H$, where the mean of $\log_2(1/w)$ is $nH$,

$$
nH \le \text{mean length} < nH + 2 .
$$

The lower bound is the [source coding theorem](source-coding-theorem.md). The excess is less than $2/n$ bits per symbol, and no list of the possible messages was ever made. Block codes reach the same limit, but with a table that grows exponentially with the block. Here the work is a few operations per symbol.

**A limiting case.** Take a biased coin with probabilities $0.9$ and $0.1$, and a sequence of 1000 tosses with 100 of the rarer side. A code with one word per toss needs 1000 bits. The ideal length is $900 \cdot 0.152 + 100 \cdot 3.322$, which is $468.996$ with unrounded factors, so $\ell = 469 + 1 = 470$. If instead all symbols have probability $\tfrac12$, then $w = 2^{-n}$ and nothing is saved, as it must be.

## Sending bits before the end

As described, the method needs numbers with more and more digits. In the last example the interval has a width of about $10^{-141}$, far below the relative precision of ordinary floating-point numbers near its lower end. The way out is that the leading digits settle early. If the interval lies in $[0, \tfrac12)$, the next bit is certainly 0: send it, and double the interval. If it lies in $[\tfrac12, 1)$, send 1, subtract $\tfrac12$ and double.

One awkward case remains: a small interval around $\tfrac12$, which lies in neither half. If it lies within $[\tfrac14, \tfrac34)$, the next two bits are either 01 or 10, and it is not yet known which. Expand the middle by $x \mapsto 2x - \tfrac12$ and count one *pending* bit. When the next bit is finally known, send it, followed by as many opposite bits as are pending. After these expansions the interval always contains one of the two middle quarters, $[\tfrac14, \tfrac12)$ or $[\tfrac12, \tfrac34)$, so its width stays above $\tfrac14$, and two more bits at the end are enough.

```python
from fractions import Fraction as F

slices = {"a": (F(0), F(6, 10)), "b": (F(6, 10), F(3, 10)), "c": (F(9, 10), F(1, 10))}

def encode(message):
    low, high, pending, out = F(0), F(1), 0, ""

    def emit(bit):
        nonlocal out, pending
        out += str(bit) + str(1 - bit) * pending
        pending = 0

    for s in message:
        start, p = slices[s]
        w = high - low
        low, high = low + w * start, low + w * (start + p)
        while True:
            if high <= F(1, 2):
                emit(0); shift = F(0)
            elif low >= F(1, 2):
                emit(1); shift = F(1, 2)
            elif low >= F(1, 4) and high <= F(3, 4):
                pending += 1; shift = F(1, 4)
            else:
                break
            low, high = 2 * (low - shift), 2 * (high - shift)
        print(s, out or "-", pending, float(low), float(high))
    pending += 1
    emit(0 if low <= F(1, 4) else 1)
    return out

print(encode("abac"))
```

```output
a - 0 0.0 0.6
b - 1 0.22 0.58
a 01 0 0.44 0.872
c 011101 0 0.2608 0.952
01110110
```

Each line shows the symbol, the bits sent so far, the number of pending bits and the expanded interval. After b the interval $[0.36, 0.54)$ is in the middle, and one bit is pending. The second a settles it, and both bits leave together. The result is the word found by hand.

Practical coders replace the fractions by integers of fixed size, for example 32 bits, and round the slice boundaries. Encoder and decoder must round in the same way, and every symbol that may occur must keep a slice of at least one unit. The rounding changes the probabilities slightly, and so costs a small fraction of a bit per symbol when the integers are large compared with the number of units used for the probabilities.

## Separating the model from the coder

The coder accepts any probabilities, and they may change from one symbol to the next. What is required is that the decoder can compute the same ones from the symbols already decoded. The interval then has the width $p(x_1)\, p(x_2 \mid x_1) \cdots$, the probability of the message under the model. So any program that predicts the next symbol becomes a compressor, and better predictions mean shorter files.

If the model believes in probabilities $q$ and the symbols follow $p$, each one costs $\sum p \log_2 (1/q)$ bits on average. This exceeds the entropy by the [relative entropy](../information-and-entropy/relative-entropy.md) of $p$ from $q$.

An **adaptive** model learns while it encodes. For the coin, use as probability of each side (occurrences so far + 1)/(tosses so far + 2). Multiplying these fractions along a sequence of $n$ tosses with $k$ of one side gives $k!\,(n-k)!/(n+1)!$, that is, $1/\bigl((n+1)\binom nk\bigr)$, in whatever order they came. For $n = 1000$ and $k = 100$ the ideal length is $474.4$ bits. Not knowing the bias costs about 5 bits in all.

## Common mistakes

- **Giving probability zero to a symbol that then occurs.** The interval becomes empty and the message cannot be encoded.
- **Sending any number in the interval, however written.** The number must be a short one, and its trailing bits must be settled, or what follows in the file may push it out of the interval.
- **Forgetting the end.** Without a length or an end symbol, the decoder goes on for ever.
- **Expecting resistance to errors.** One wrong bit usually corrupts everything decoded after it, while a Huffman decoder often falls back into step.
- **Believing that it beats the entropy.** It approaches the bound set by the model. A lower figure comes from a better model.

## Where this leads

Compared with [Huffman coding](huffman-coding.md), the arithmetic coder saves most when some symbol is very probable or when probabilities change continually, and it needs more computation per symbol. The JPEG standard allows either. Dictionary methods take another route: they learn repeated strings without any explicit probabilities.
