---
id: information-theory/source-coding/dictionary-compression
title: Dictionary compression
summary: Replacing repeated strings with references to earlier ones, the Lempel-Ziv family behind common file formats.
prerequisites: [information-theory/source-coding/source-coding-theorem, algorithms-and-data-structures/data-structures/tries]
tags: [data-compression, source-coding, algorithms]
aliases: [compressione a dizionario, algoritmi di Lempel-Ziv, LZ77 and LZ78]
references:
  - title: "Computer Networks: A Systems Approach, Multimedia Data"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/data/multimedia.rst
    license: CC-BY-4.0
    note: Checked static against adaptive dictionaries and the use of Lempel-Ziv variants in compress, gzip and GIF.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A long report about photosynthesis writes the word "photosynthesis" many times. After the first time, a short note saying "the 14 characters that stood 312 places ago" carries the same information. Dictionary compression applies this to any repeated string, whether or not it is a word. Nobody has to supply a list of common strings beforehand: the text already read serves as the dictionary, and since the receiver has rebuilt that text by the time a reference arrives, the dictionary need not be sent either.

This differs in kind from a code built on symbol probabilities. The compressor makes no estimate of probabilities, and yet for a wide class of sources its output approaches the limit set by the [source coding theorem](source-coding-theorem.md).

## LZ77: pointing back into the text

The first of the two classic methods, published by Abraham Lempel and Jacob Ziv in 1977, keeps a **window** of recent text. In the form used here, the output is a list of tokens of two kinds:

- a **literal**, one character written as it is;
- a **reference** $(d, \ell)$, meaning: go back $d$ characters and copy $\ell$ characters from there.

At each position the compressor looks in the window for the longest string that matches the text to come. If the match is long enough to be worth a reference, say at least 3 characters, it writes the reference and moves on by $\ell$; otherwise it writes a literal and moves on by one. This rule is called **greedy parsing**.

Take the text `banana bandana`, with positions counted from 0. Nothing precedes `b`, `a`, `n`, so they are literals. At position 3 the rest is `ana bandana`. Two places back stands `ana`, at positions 1 to 3, so the token is $(2, 3)$. The space is a literal. At position 7 the string `ban` occurred 7 places earlier: $(7,3)$. Then `d` is a literal, and the final `ana` matches the one at position 3, which gives $(8, 3)$. (The copy at position 1 would do as well; the nearest one is chosen, because small distances can be given shorter codes.) The result is 8 tokens for 14 characters:

$$
\texttt{b}\;\;\texttt{a}\;\;\texttt{n}\;\;(2,3)\;\;\texttt{space}\;\;(7,3)\;\;\texttt{d}\;\;(8,3)
$$

![Panel (a) shows the string banana bandana cut into tokens, with an arrow from each reference back to the start of the earlier copy; the first reference overlaps its own source. Panel (b) shows the tree of phrases that LZ78 builds from the same string, where an underscore stands for the space and the table lists the pairs it writes.](../../../figures/information-theory/source-coding/lempel-ziv-parsing.svg)

The reference $(2, 3)$ asks for three characters starting only two places back, so its source includes a character that the reference itself produces. This is legal. The decoder copies one character at a time from left to right: `a`, then `n`, then the `a` it has just written. Overlap turns repetition into a very cheap case. A thousand copies of `x` become the literal `x` and the single reference $(1, 999)$, if the format allows such a length.

```python
def compress(s, shortest=3):
    tokens, i = [], 0
    while i < len(s):
        length = distance = 0
        for d in range(1, i + 1):
            n = 0
            while i + n < len(s) and s[i + n] == s[i + n - d]:
                n += 1
            if n > length:
                length, distance = n, d
        if length >= shortest:
            tokens.append((distance, length))
            i += length
        else:
            tokens.append(s[i])
            i += 1
    return tokens

def expand(tokens):
    out = []
    for t in tokens:
        if isinstance(t, str):
            out.append(t)
        else:
            for _ in range(t[1]):
                out.append(out[-t[0]])
    return "".join(out)

tokens = compress("banana bandana")
print(tokens)
print(expand(tokens) == "banana bandana", compress("x" * 1000))
```

```output
['b', 'a', 'n', (2, 3), ' ', (7, 3), 'd', (8, 3)]
True ['x', (1, 999)]
```

The two halves are unequal in work. The expander copies characters and takes time proportional to its output. This compressor tries every distance and can take time quadratic in the length or worse. Practical compressors keep a [hash table](../../algorithms-and-data-structures/data-structures/hash-tables.md) from each group of three or so characters to its recent positions, and stop after a limited number of candidates.

## LZ78: a dictionary that grows as a trie

The second method, of 1978, stores an explicit, numbered set of **phrases**. It starts with the empty phrase, number 0. At each step it reads the longest phrase $w$ already in the set that matches the text to come, then one more character $c$. It writes the pair (number of $w$, $c$) and adds $wc$ to the set.

Every new phrase is an old one extended by one character, so the set of phrases is closed under taking prefixes. That is precisely the structure of a [trie](../../algorithms-and-data-structures/data-structures/tries.md) in which each node is a phrase. Finding $w$ means walking down until an edge is missing, and adding $wc$ means attaching one node there. For `banana bandana` the phrases are `b`, `a`, `n`, `an`, `a` with the space, `ba`, `nd`, `ana`. Eight pairs come out, listed in panel (b) of the figure. The expander performs the same additions after each pair, and its numbering stays in step with the compressor's.

A widespread variant, **LZW**, starts with all single characters in the dictionary and sends only phrase numbers. It is the method behind the Unix `compress` command and the GIF image format.

## Why repetition measures entropy

A reference costs roughly $\log_2 d$ bits for its distance, plus a smaller amount for its length. How far back must one look for the next $\ell$ characters? If a particular block has probability $P$ of starting at any given place, and the source is stationary and ergodic (its statistics do not drift, and long-run frequencies equal probabilities), a theorem of Mark Kac says that the average distance between successive occurrences is $1/P$. A block that occurs once in a thousand places was last seen about a thousand places ago. The distance therefore costs about

$$
\log_2 d \approx \log_2 \frac{1}{P} \text{ bits},
$$

which is the surprise of the block, the very length that an ideal code built from known probabilities would assign. Probable blocks are cheap because they were seen recently. The cost of writing $\ell$ becomes negligible per character as matches grow longer. This is a sketch, not a proof, but it shows the mechanism. The precise theorem says that for a stationary ergodic source, with a window or dictionary allowed to grow without limit, the number of bits per character tends to the entropy rate.

The approach is slow. The next program parses tosses of a coin with probability $0.1$ of heads, whose entropy is $0.469$ bits per toss. The $i$-th pair costs $\lceil\log_2 i\rceil$ bits, enough to name one of the $i$ phrases known at that moment, plus one bit for the new toss.

```python
import math, random

def lz78_bits(s):
    index, w, bits = {"": 0}, "", 0
    for c in s:
        if w + c in index:
            w += c
        else:
            bits += math.ceil(math.log2(len(index))) + 1
            index[w + c] = len(index)
            w = ""
    return bits             # an unfinished last phrase is ignored

random.seed(1)
tosses = "".join(random.choices("01", [0.9, 0.1], k=1_000_000))
for n in (100, 1000, 10_000, 100_000, 1_000_000):
    print(n, round(lz78_bits(tosses[:n]) / n, 3))
```

```output
100 0.83
1000 0.721
10000 0.646
100000 0.593
1000000 0.56
```

Even after a million tosses the rate is well above the limit. A Huffman code designed for this coin already averages $0.493$ bits per toss on blocks of four. The dictionary method pays for not knowing the coin.

## When nothing repeats

No lossless method shortens every file, and here the reason is visible. In random bytes, matches of three or more are rare and distant, so nearly everything is sent as literals, each with a small overhead to mark it as such. Real formats limit the damage by storing incompressible blocks unchanged, behind a short header.

A finite window has another effect. DEFLATE, the format inside `gzip`, ZIP files and PNG images, allows distances up to $32\,768$ and lengths from 3 to 258. Its literals, lengths and distances are then compressed again with Huffman codes, since they are not equally frequent. Compress a block of random bytes followed by an exact copy of itself. If the block has 20,000 bytes, the second half lies within reach of the first and costs almost nothing. If it has 40,000 bytes, the first copy has left the window and the repetition goes unnoticed:

```python
import zlib

for size in (20_000, 40_000):
    block = random.randbytes(size)
    twice = block + block
    print(size, round(len(zlib.compress(twice, 9)) / len(twice), 2))
```

```output
20000 0.51
40000 1.0
```

## Common mistakes

**Sending the dictionary.** With an adaptive method the expander reconstructs it from the data. A fixed dictionary agreed in advance is a separate technique, useful for many short messages of one kind, which would end before an adaptive dictionary had filled.

**Forbidding overlap.** An expander that copies the whole source block at once, as if it were already complete, fails on $(2, 3)$. The copy must proceed character by character, or in an equivalent way.

**Counting tokens instead of bits.** Eight tokens for 14 characters is not a saving of 43%. A reference needs more bits than a literal, and on strings this short the output may well be longer than the input.

**Taking greedy parsing for optimal.** The longest match now may prevent a longer one starting at the next character. Many compressors check for this by looking one character ahead before they commit.

**Compressing twice.** The output of a good compressor has little repetition left, so a second pass usually gains nothing.

## Connections

The [source coding theorem](source-coding-theorem.md) supplies the target, and [prefix codes](prefix-codes.md) turn the tokens into bits: DEFLATE uses [Huffman coding](huffman-coding.md) for the purpose, while other formats combine references with [arithmetic coding](arithmetic-coding.md) or a relative of it. All these methods give back the original exactly. For photographs and sound, where small errors are acceptable, [lossy compression](lossy-compression.md) goes much further.
