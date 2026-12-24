---
id: information-theory/source-coding/huffman-coding
title: Huffman coding
summary: Building the optimal prefix code by merging the two least probable symbols.
prerequisites: [information-theory/source-coding/prefix-codes, algorithms-and-data-structures/design-techniques/greedy-algorithms, algorithms-and-data-structures/data-structures/heaps-and-priority-queues]
tags: [information-theory, source-coding, compression]
aliases: [codifica di Huffman, albero di Huffman, codice di Huffman]
references:
  - title: "Computer Networks: A Systems Approach, Multimedia Data"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/data/multimedia.rst
    license: CC-BY-4.0
    note: Checked the principle of Huffman codes, codeword lengths fitted to symbol probabilities to minimise the total bits, and their use in JPEG.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A prefix code should give short words to frequent symbols and long words to rare ones, but how short and how long? Rounding $\log_2(1/p)$ up gives a valid code, though often a wasteful one. David Huffman found the exact answer in 1952 by starting from the wrong end, or so it seems: not from the most frequent symbol, but from the two rarest. These two should have the longest words, and they may as well differ in the last bit alone. Glue them together into one symbol, and a smaller problem of the same kind is left. Repeating this until a single symbol remains builds the best code there is, among those that encode one symbol at a time.

## The problem and the algorithm

Given $n \ge 2$ symbols with positive weights $w_1, \dots, w_n$ (probabilities, or counts in a file), find a binary [prefix code](prefix-codes.md) with word lengths $\ell_1, \dots, \ell_n$ that minimises the cost

$$
C = \sum_{i=1}^{n} w_i\, \ell_i .
$$

If the weights are counts, $C$ is the number of bits of the encoded file. If they are probabilities, it is the mean number of bits per symbol. A prefix code is a binary tree with the symbols at its leaves, and $\ell_i$ is the depth of leaf $i$. The algorithm builds this tree from the leaves up:

1. Start with $n$ separate trees, each a single leaf with its weight.
2. Remove the two trees of smallest weight. Make them the children of a new node, whose weight is the sum of theirs, and put this tree back.
3. Repeat step 2 until one tree is left.

Each round lowers the number of trees by one, so there are $n - 1$ merges. Then label the two edges below each inner node with 0 and 1 and read the codewords from the root.

## Worked example

The word `abracadabra` has 11 letters: a five times, b and r twice, c and d once. The merges are

$$
c + d = 2, \qquad b + r = 4, \qquad (cd) + (br) = 6, \qquad a + 6 = 11 .
$$

The letter a ends at depth 1 and the other four at depth 3. The cost is $5 \cdot 1 + 6 \cdot 3 = 23$ bits. A code with words of equal length needs 3 bits for five letters, 33 bits in total.

There is a shortcut for the cost. A leaf at depth $\ell_i$ has $\ell_i$ ancestors, and its weight is counted once in each of them. So $C$ is the sum of the weights of all inner nodes: $2 + 4 + 6 + 11 = 23$.

In the second round there were three trees of weight 2, namely b, r and cd, and we were free to choose. Merging b with cd gives 4, then r with that gives 6, then 11. The cost is again $2 + 4 + 6 + 11 = 23$, but the depths are now 1 for a, 2 for r, 3 for b and 4 for c and d. Both codes are optimal.

![Two Huffman trees for the letters of abracadabra, obtained by breaking a tie in two ways. Each inner node shows its weight, and the small number beside it tells when it was made. The inner weights add up to 23 in both, so the encoded word has 23 bits either way.](../../../figures/information-theory/source-coding/huffman-trees.svg)

For comparison, the [entropy](../information-and-entropy/shannon-entropy.md) of the letter frequencies is $2.040$ bits per letter, or $22.4$ bits for 11 letters. No uniquely decodable code that assigns a fixed word to each letter can go below that, and as lengths are whole numbers, 23 is the least possible here.

## Why the greedy choice is right

The algorithm is [greedy](../../algorithms-and-data-structures/design-techniques/greedy-algorithms.md): it merges two symbols and never reconsiders. It needs a proof.

**Step 1: some optimal tree has the two lightest symbols as siblings at the greatest depth.** Take an optimal tree. Every inner node has two children: if one had a single child, moving that child up would shorten words and lower the cost. So a deepest leaf has a sibling, which is also a deepest leaf. Let $x$ and $y$ be two symbols of smallest weight, and let $a$ and $b$ be the symbols at these two sibling leaves. Exchange $x$ with $a$. The cost changes by

$$
(w_x \ell_a + w_a \ell_x) - (w_x \ell_x + w_a \ell_a) = (w_x - w_a)(\ell_a - \ell_x) \le 0,
$$

since $w_x \le w_a$ and $\ell_a \ge \ell_x$. In the same way exchange $y$ with $b$. (If $x$ or $y$ is already at one of the two places, leave it there and move the other one to the free place.) The cost has not grown, so the new tree is optimal too, and $x$ and $y$ are siblings.

**Step 2: induction.** For $n = 2$ the algorithm gives both symbols one bit, which is optimal. For $n > 2$, consider any tree $A$ in which $x$ and $y$ are siblings. Remove both and let their parent be a leaf for a new symbol of weight $w_x + w_y$. The result is a tree $A'$ for $n - 1$ symbols, and since $x$ and $y$ were one level deeper than their parent,

$$
C(A) = C(A') + w_x + w_y .
$$

The last two terms do not depend on the tree. So $A$ is the best among the trees with $x$ and $y$ as siblings exactly when $A'$ is optimal for the reduced problem. By induction the algorithm solves the reduced problem optimally, and by step 1 the best tree with $x$ and $y$ as siblings is the best of all. $\square$

McMillan's theorem extends the result: every uniquely decodable code has lengths that some prefix code has too, so none of them beats Huffman's.

## In code

A heap delivers the two smallest weights. The number in the middle of each entry breaks ties, so that Python never has to compare trees.

```python
import heapq
from collections import Counter

def code_lengths(weights):
    heap = [(w, i, s) for i, (s, w) in enumerate(sorted(weights.items()))]
    heapq.heapify(heap)
    lengths, tick = {}, len(heap)
    while len(heap) > 1:
        w1, _, left = heapq.heappop(heap)
        w2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (w1 + w2, tick, (left, right)))
        tick += 1

    def walk(tree, depth):
        if isinstance(tree, tuple):
            walk(tree[0], depth + 1)
            walk(tree[1], depth + 1)
        else:
            lengths[tree] = depth
    walk(heap[0][2], 0)
    return lengths

def canonical(lengths):
    code, value, previous = {}, 0, 0
    for length, symbol in sorted((l, s) for s, l in lengths.items()):
        value <<= length - previous
        code[symbol] = format(value, f"0{length}b")
        value, previous = value + 1, length
    return code

text = "abracadabra"
code = canonical(code_lengths(Counter(text)))
bits = "".join(code[c] for c in text)
print(code)
print(bits, len(bits))
```

```output
{'a': '0', 'b': '100', 'c': '101', 'd': '110', 'r': '111'}
01001110101011001001110 23
```

With $n$ symbols there are $n - 1$ rounds of three [heap operations](../../algorithms-and-data-structures/data-structures/heaps-and-priority-queues.md), so the time is $O(n \log n)$. If the weights are already sorted, two ordinary queues are enough, one for the leaves and one for the merged trees. Merged weights are produced in non-decreasing order, so the smallest tree is always at the front of one of the queues, and the time is linear.

The function `canonical` keeps the lengths and forgets the tree. It hands out the words in order of length, as in the interval construction for the Kraft inequality. The decoder can do the same, so the file needs to carry the lengths alone. The words differ from those in the figure, and the lengths are the same as in its left tree.

## How far from the entropy

The optimal code cannot be worse than the one with lengths $\lceil \log_2(1/p_i)\rceil$, so its mean length satisfies $H \le C < H + 1$. It reaches $H$ exactly when every probability is a power of $\tfrac12$. The gap is most visible when one symbol dominates. With two symbols of probability $0.9$ and $0.1$, Huffman's code spends a whole bit on each, and the entropy is $0.469$.

The remedy is to encode blocks. For pairs the probabilities are $0.81, 0.09, 0.09, 0.01$. The merges give $0.10$, $0.19$ and $1$, so the cost is $1.29$ bits per pair, or $0.645$ per symbol. Triples give $1.598$ bits, or $0.533$ per symbol. The price is a table that grows exponentially with the length of the block.

Word lengths can also become very unequal. For weights $1, 1, 2, 3, 5, 8, 13, \dots$, the Fibonacci numbers, every merge can add one leaf to the same growing tree, and $n$ symbols need words of up to $n - 1$ bits. File formats often limit the length, which calls for a modified algorithm.

## Common mistakes

- **Merging neighbours in a sorted list once and for all.** After each merge the new weight must take its place among the others. In the example 2 goes in with the other 2s, ahead of the 5.
- **Expecting a unique answer.** Ties and the choice of 0 and 1 change the words, and ties can change the lengths. Only the total is fixed.
- **Calling the code optimal without qualification.** It is optimal among codes that assign a fixed word to each symbol, when the weights are right. A method that exploits the dependence between neighbouring letters, or encodes the message as a whole, can do better.
- **Forgetting the table.** For a short text, the description of the code may cost more than it saves.
- **Ignoring the case of one symbol.** The algorithm gives it length 0, an empty word, so the decoder must be told the number of repetitions. Many programs assign one bit instead.

## Where this leads

Huffman's code is commonly the last stage of a compressor, after a transformation that makes some symbols much more frequent than others; JPEG images use it in this way. The loss of up to one bit per symbol is removed by [arithmetic coding](arithmetic-coding.md), which gives up the idea of a word for each symbol.
