---
id: information-theory/source-coding/prefix-codes
title: Prefix codes and the Kraft inequality
summary: Codes that can be decoded without separators, and the limit on how short their words can be.
prerequisites: [information-theory/information-and-entropy/shannon-entropy, discrete-mathematics/graph-theory/trees]
tags: [information-theory, source-coding, compression]
aliases: [codici prefisso, codici istantanei, disuguaglianza di Kraft, Kraft-McMillan inequality]
references:
  - title: "Kraft–McMillan inequality"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kraft%E2%80%93McMillan_inequality
    license: CC-BY-SA-4.0
    note: Checked the statement for prefix and uniquely decodable codes, the converse, both proofs and the dates.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To save space, give frequent symbols short codes and rare symbols long ones. As soon as the lengths differ, a difficulty appears. In a stream of bits such as `0100110` nothing marks where one codeword ends and the next begins, and a separator would cost bits of its own. A prefix code avoids the problem by design: no codeword is the beginning of another, so the end of each word can be recognised the moment it arrives. This freedom has a price. Every short word uses up a share of a fixed budget, and the Kraft inequality says exactly how large the shares are.

## Codes and decoding

A binary code assigns to each symbol of a finite alphabet a nonempty string of bits, its **codeword**. A message is encoded by writing the codewords one after another. Three properties matter, each stronger than the one before.

- The code is **nonsingular** if different symbols have different codewords.
- It is **uniquely decodable** if different messages always have different encodings.
- It is a **prefix code** if no codeword is a prefix of the codeword of another symbol.

Nonsingular is not enough. With $a \mapsto 0$, $b \mapsto 01$, $c \mapsto 10$ the string `010` is both $ac$ and $ba$.

*A prefix code is uniquely decodable.* Read an encoded message from the left. Its first codeword is a prefix of the string. A second codeword that was also a prefix of it would be comparable with the first: the shorter of the two would be a prefix of the longer, which is excluded. So the first symbol is determined. Remove its codeword and repeat.

The converse is false. The code $a \mapsto 0$, $b \mapsto 01$, $c \mapsto 11$ is uniquely decodable: read backwards, no word is a prefix of another. But it is not a prefix code, and decoding forwards may require patience. After `0111...` the first symbol is $a$ if the number of ones is even and $b$ if it is odd, so the decoder must wait for the end of the run of ones. Prefix codes are also called instantaneous, because no such waiting occurs.

## A code is a tree

Draw a [binary tree](../../discrete-mathematics/graph-theory/trees.md) in which a left edge means 0 and a right edge means 1. Each string of bits is a vertex, reached from the root by following its bits, and its length is its depth. One string is a prefix of another when it is an ancestor of it. So in a prefix code no codeword lies below another: when we keep just the branches that lead to codewords, the codewords are the leaves. Decoding is a walk from the root, following the bits; at a leaf, output the symbol and return to the root.

![A prefix code with word lengths 2, 2, 3, 3, 3 and 4. Codewords are leaves of the tree. The row below shows how many of the sixteen strings of length 4 begin with each codeword; the shares do not overlap and add up to 15/16, so one string is still free.](../../../figures/information-theory/source-coding/kraft-tree.svg)

## The Kraft inequality

**Theorem.** A binary prefix code with word lengths $\ell_1, \dots, \ell_n$ exists if and only if

$$
K = \sum_{i=1}^{n} 2^{-\ell_i} \le 1 .
$$

*Necessity.* Let $L$ be the largest length. Of the $2^L$ strings of length $L$, those that begin with the codeword $i$ are $2^{L - \ell_i}$, because the remaining $L - \ell_i$ bits are free. No string can begin with two codewords, since one of them would be a prefix of the other. The groups are therefore disjoint, and

$$
\sum_{i=1}^{n} 2^{L - \ell_i} \le 2^L .
$$

Divide by $2^L$.

*Sufficiency.* Order the lengths so that $\ell_1 \le \ell_2 \le \dots \le \ell_n$ and give out disjoint intervals of $[0, 1)$ from the left, the $i$-th of width $2^{-\ell_i}$. It starts at

$$
s_i = \sum_{j < i} 2^{-\ell_j} .
$$

Since $K \le 1$, all the intervals fit. Each earlier length satisfies $\ell_j \le \ell_i$, so $s_i$ is a whole multiple of $2^{-\ell_i}$ and can be written with $\ell_i$ binary digits after the point. Take these digits as the codeword. The numbers in $[0, 1)$ whose binary expansion begins with this codeword are exactly those in the interval $[s_i, s_i + 2^{-\ell_i})$. If one codeword were a prefix of another, the interval of the second would lie inside that of the first, but the intervals are disjoint. $\square$

With an alphabet of $r$ letters instead of two, the same proof works with $r$ in place of 2.

## Worked example

Are there prefix codes with lengths 1, 2, 2, 3? The sum is $\tfrac12 + \tfrac14 + \tfrac14 + \tfrac18 = \tfrac98 > 1$, so no.

Lengths 2, 2, 3, 3, 3, 4 give $\tfrac{4 + 4 + 2 + 2 + 2 + 1}{16} = \tfrac{15}{16}$, so a code exists. The starting points are

$$
0,\quad \tfrac{4}{16},\quad \tfrac{8}{16},\quad \tfrac{10}{16},\quad \tfrac{12}{16},\quad \tfrac{14}{16},
$$

which in binary are $0.00$, $0.01$, $0.100$, $0.101$, $0.110$, $0.1110$. The codewords are `00`, `01`, `100`, `101`, `110`, `1110`, those of the figure. The interval from $\tfrac{15}{16}$ to 1 is unused: we could add the word `1111`, or shorten `1110` to `111`. When $K < 1$ and there are at least two words, some word can always be shortened: in the tree, a vertex with a single child can be removed and its child moved up.

```python
from fractions import Fraction

def build(lengths):
    start, words = Fraction(0), []
    for l in sorted(lengths):
        words.append(format(int(start * 2**l), f"0{l}b"))
        start += Fraction(1, 2**l)
    return words, start

def decode(bits, words):
    out, current = [], ""
    for b in bits:
        current += b
        if current in words:
            out.append(words.index(current))
            current = ""
    return out

words, total = build([2, 2, 3, 3, 3, 4])
print(words, total)
print(decode("1001110" + "00" + "110", words))
```

```output
['00', '01', '100', '101', '110', '1110'] 15/16
[2, 5, 0, 4]
```

## Uniquely decodable codes do no better

Prefix codes are convenient, but do we pay for the convenience with longer words? No.

**Theorem (McMillan).** The word lengths of every uniquely decodable binary code satisfy $K \le 1$.

*Proof.* Raise $K$ to a power $m$ and expand the product. Each term corresponds to a sequence of $m$ codewords and equals $2^{-t}$, where $t$ is the total length of the sequence. Group the terms by $t$, and let $N_t$ be the number of sequences of total length $t$:

$$
K^m = \sum_{t=m}^{mL} N_t\, 2^{-t} .
$$

Different sequences have different encodings, and there are $2^t$ strings of length $t$, so $N_t \le 2^t$. Every term of the sum is at most 1, and there are at most $mL$ terms. Hence $K^m \le mL$ for every $m$. If $K$ were greater than 1, the left side would grow exponentially in $m$ and exceed the right side for some $m$. $\square$

By the sufficiency part, the same lengths are then realised by some prefix code. So in the search for short codes nothing is lost by considering prefix codes alone. Kraft proved the inequality for prefix codes in 1949; McMillan published the general version in 1956.

## Entropy is a lower bound

Let the symbols be drawn with probabilities $p_1, \dots, p_n$, all positive. The mean codeword length is $\bar\ell = \sum p_i \ell_i$. Its distance from the [entropy](../information-and-entropy/shannon-entropy.md) $H = \sum p_i \log_2 (1/p_i)$ can be bounded with $\ln x \le x - 1$:

$$
H - \bar\ell = \sum_i p_i \log_2 \frac{2^{-\ell_i}}{p_i} \le \log_2 e \sum_i p_i\left(\frac{2^{-\ell_i}}{p_i} - 1\right) = (K - 1)\log_2 e \le 0 .
$$

So $\bar\ell \ge H$ for every uniquely decodable code, with equality exactly when $p_i = 2^{-\ell_i}$ for every $i$. In the other direction, choose $\ell_i = \lceil \log_2 (1/p_i) \rceil$, assuming $n \ge 2$ so that no length is zero. Then $2^{-\ell_i} \le p_i$, the Kraft sum is at most 1, and a prefix code with these lengths exists. As each length is less than $\log_2(1/p_i) + 1$, its mean is below $H + 1$.

For the probabilities $0.4, 0.3, 0.2, 0.1$ the entropy is $1.846$ bits. The rounded lengths are 2, 2, 3, 4, with mean $0.8 + 0.6 + 0.6 + 0.4 = 2.4$. The bound holds, but this code is not the best: lengths 1, 2, 3, 3 also satisfy Kraft, with $K = 1$, and have mean $0.4 + 0.6 + 0.6 + 0.3 = 1.9$.

## Common mistakes

- **Applying the inequality to a code instead of to its lengths.** $K \le 1$ says that *some* prefix code has these lengths. The ambiguous code $0, 01, 10$ above has $K = 1$.
- **Thinking that a code without the prefix property is useless.** It may still be uniquely decodable.
- **Building the words in arbitrary order.** In the interval construction the lengths must not decrease; otherwise a starting point may need more digits than the word has.
- **Taking $K = 1$ as a sign of optimality.** It says that no word can be shortened on its own. Whether the short words went to the probable symbols is another matter.

## Where this leads

The gap of up to one bit per symbol shrinks when long blocks are encoded together, which is one road to the [source coding theorem](source-coding-theorem.md). Huffman coding, treated in a later page, finds the lengths with the smallest mean for given probabilities, and compressed file formats commonly store just the lengths, since the interval construction rebuilds the words from them.
