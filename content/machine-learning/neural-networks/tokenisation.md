---
id: machine-learning/neural-networks/tokenisation
title: Tokenisation
summary: Cutting text into the units a language model reads, with byte pair encoding.
prerequisites: [machine-learning/neural-networks/language-models, computer-architecture/digital-logic/character-encoding]
tags: [machine-learning, natural-language-processing, language-models]
aliases: [tokenizzazione, byte pair encoding, tokenization]
references:
  - title: "Dive into Deep Learning: Subword Embedding"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_natural-language-processing-pretraining/subword-embedding.md
    license: CC-BY-SA-4.0
    note: Checked the byte pair encoding procedure, the end-of-word symbol, the rule that merges do not cross words, and the use in GPT-2.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A language model computes with numbers, so a text must first be cut into pieces, and each piece replaced by its position in a fixed list. The pieces are tokens and the list is the vocabulary. Whole words seem the natural choice, but there are too many of them, and a new name or a typing error is not on the list. Single characters are few and cover everything, but they make every text long. The usual compromise lets the data decide: frequent strings become single tokens, and rare ones are spelled out from smaller pieces.

## The trade-off

A tokeniser consists of a **vocabulary** $V$ of strings, an **encoder** that turns a text into a sequence of elements of $V$, and a **decoder** that turns the sequence back into text. We normally want decoding after encoding to return the original exactly. The reverse need not hold, since several token sequences may spell the same text.

Two costs pull in opposite directions. In a [language model](language-models.md) every element of $V$ has its own embedding vector and its own output score, so the size of these tables grows in proportion to $|V|$. The number $T$ of tokens in the text shrinks as $V$ grows. In a transformer with full [attention](attention-and-transformers.md), the number of token pairs compared is proportional to $T^2$, so halving the number of tokens divides that part of the work by about four. Rare tokens cause a further problem: a vector that occurs a handful of times in training is hardly trained at all.

## Learning the merges

**Byte pair encoding** (BPE) builds the vocabulary from a corpus and starts with single characters.

1. Split each word of the corpus into characters and add an end-of-word mark, here `_`.
2. Count all pairs of adjacent symbols, each word weighted by its frequency.
3. Take the most frequent pair, add the joined string to the vocabulary, and replace the pair by the new symbol wherever it occurs.
4. Repeat from step 2 until the vocabulary has the wanted size.

Pairs are not counted across word boundaries. Each merge adds one symbol, so (unless two different merges happen to spell the same string) after $k$ merges a base alphabet of $n$ symbols has become a vocabulary of $n + k$. The designer chooses the vocabulary size directly, and the number of merges follows. The result is an *ordered* list of merges, and the order will be needed again.

The procedure is greedy. Each step takes the pair that is most frequent at that moment, but nothing guarantees that the final vocabulary is the best of its size.

## Worked example

Take an invented corpus with five words: *test* 5 times, *tests* 3, *rest* 4, *resting* 2 and *sing* 3. The pair `s t` occurs once in each of the first four words, hence $5+3+4+2 = 14$ times. The pair `e s` also occurs $14$ times. The rule must say how to break ties; ours takes the alphabetically last pair, so `st` is created first. Next, `e st` occurs $14$ times and gives `est`. Then `est _` occurs in *test* and *rest*, $5+4 = 9$ times, against $5+3 = 8$ for `t est`.

![The state of the five words after each merge. Shaded boxes are symbols made of several characters. The word test becomes a single token after four merges, while the rarer word tests is still spelled with four symbols.](../../../figures/machine-learning/neural-networks/byte-pair-merges.svg)

At the start the corpus has $5\cdot5 + 6\cdot3 + 5\cdot4 + 8\cdot2 + 5\cdot3 = 94$ symbols. A merge replaces two symbols by one at each occurrence, so it removes as many symbols as its count. (For a pair of equal symbols the count can be too high: `aaa` contains the pair `a a` twice, but only one of the two can be merged. No such pair is merged here.) The five merges remove $14+14+9+5+5 = 47$, leaving $47$, exactly half. A direct count of the last row agrees: $1\cdot5 + 4\cdot3 + 2\cdot4 + 5\cdot2 + 4\cdot3 = 47$. The vocabulary has grown from $8$ symbols to $13$.

## Encoding new text

To encode a word, split it into characters and apply the learned merges **in the order in which they were learned**. The program does both parts.

```python
from collections import Counter

def merge(symbols, pair):
    out, i = [], 0
    while i < len(symbols):
        if tuple(symbols[i:i + 2]) == pair:
            out.append(symbols[i] + symbols[i + 1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return out

def learn(words, k):
    split = {w: list(w) + ["_"] for w in words}
    merges = []
    for _ in range(k):
        pairs = Counter()
        for w, s in split.items():
            for p in zip(s, s[1:]):
                pairs[p] += words[w]
        best = max(pairs, key=lambda p: (pairs[p], p))
        merges.append(best)
        split = {w: merge(s, best) for w, s in split.items()}
    return merges

def encode(word, merges):
    s = list(word) + ["_"]
    for p in merges:
        s = merge(s, p)
    return s

merges = learn({"test": 5, "tests": 3, "rest": 4, "resting": 2, "sing": 3}, 5)
print(merges)
print(encode("nesting", merges), encode("best", merges))
```

```output
[('s', 't'), ('e', 'st'), ('est', '_'), ('t', 'est_'), ('n', 'g')]
['n', 'est', 'i', 'ng', '_'] ['b', 'est_']
```

The word *nesting* does not occur in the corpus, yet it needs only five symbols, because the pieces `est` and `ng` were learned from other words. In *best* the letter `b` was never seen. The program passes it through, but it has no number in the vocabulary. A real tokeniser must either replace it by a special *unknown* token, which loses information, or make sure that every possible symbol is in the base alphabet.

Order matters. Suppose the merges are first `b c`, then `a b`. The string `abc` is encoded as `a`, `bc`: after the first merge there is no pair `a b` left. A tokeniser that always takes the longest vocabulary entry from the left would give `ab`, `c` with the same vocabulary. A model trained on one of these splittings must be used with that same one.

## Working on bytes

There is a neat way never to meet an unknown character. First write the text in [UTF-8](../../computer-architecture/digital-logic/character-encoding.md) and let the base alphabet be the $256$ byte values. Any text can then be encoded, since in the worst case it is spelled byte by byte. The Italian word *città* has five characters and six bytes, because `à` takes two. If the training corpus contains much Italian, these two bytes are soon merged; if not, they remain separate tokens.

This has an uneven effect on languages. Characters of many non-Latin scripts take two or three bytes in UTF-8, and a corpus dominated by English spends most merges on English strings. The same sentence may then need several times as many tokens in another language, which makes it slower to process and leaves less room in a context of fixed length. A single token may also end in the middle of a character, so a program that shows text while it is generated has to wait until the bytes form a complete character.

## What the model does and does not see

After tokenisation the model receives only numbers. If *test* with its end mark is token $11$, nothing in that number says that the word has four letters or contains an `s`. The model can learn such facts from other texts, but it cannot read them off. This is one reason why questions about spelling, rhyme or counting letters are harder for language models than they look. Numbers suffer similarly: depending on the merges, two numerals of equal length can be cut at different places, so digits of equal weight do not line up.

## Common mistakes

- **Taking tokens for words.** Frequent words are often one token, but rare words, names and code split into several. Limits stated in tokens cannot be converted into words by a fixed factor.
- **Expecting pieces to be morphemes.** `est` in the example is no meaningful unit of *test*. Frequency alone decides.
- **Comparing perplexity per token between different tokenisers.** The number of tokens differs, so the averages are taken over different units. Convert to bits per character or per byte of the same text first.
- **Changing the tokeniser after training.** The embedding of token number $11$ belongs to one particular string. With another vocabulary the learned vectors are attached to the wrong pieces.
- **Forgetting spaces.** Real tokenisers encode spaces and capitals too, so a word at the start of a line and the same word after a space may be different tokens.

## Connections

Tokenisation is the first step before [word embeddings](word-embeddings.md), which should here be called token embeddings, and the last step after sampling, when numbers become text again. The merging idea comes from data compression: replacing a frequent pair by a new symbol shortens the text at the price of a longer dictionary.
