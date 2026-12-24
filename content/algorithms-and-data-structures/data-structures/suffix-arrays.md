---
id: algorithms-and-data-structures/data-structures/suffix-arrays
title: Suffix arrays
summary: All suffixes of a text in sorted order, an index that finds any substring by binary search.
prerequisites: [algorithms-and-data-structures/design-techniques/string-matching, algorithms-and-data-structures/searching-and-sorting/binary-search, algorithms-and-data-structures/searching-and-sorting/counting-sort-and-radix-sort]
tags: [data-structures, strings, algorithms]
aliases: [array dei suffissi, vettore dei suffissi]
references:
  - title: "Suffix Array"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/suffix-array.md
    license: CC-BY-SA-4.0
    note: Checked the definition, the construction by doubling in O(n log n), pattern search and the count of distinct substrings.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The algorithms for [string matching](../design-techniques/string-matching.md) such as Knuth-Morris-Pratt prepare the pattern and then read the whole text. When the text stays fixed and many patterns arrive, as with a genome or a large document, it pays to prepare the text instead. A suffix array does this with one list of integers. The observation behind it is that every occurrence of a pattern is the beginning of some suffix of the text. If the suffixes are in dictionary order, those that begin with the pattern stand next to each other, and [binary search](../searching-and-sorting/binary-search.md) finds the block they form. It is the principle of a printed dictionary, where all the words beginning with "sub" share a few consecutive pages.

## Definition

Let $s$ be a text of $n$ characters, $s[0], \dots, s[n-1]$, over an ordered alphabet. The suffix with index $i$ is $s_i = s[i] s[i+1] \cdots s[n-1]$. Suffixes are compared lexicographically: the first position where two strings differ decides, and if one string is a prefix of the other, the shorter one comes first. Two different suffixes have different lengths, so they are never equal and the order has no ties.

The **suffix array** $A$ is the permutation of $0, \dots, n-1$ for which

$$
s_{A[0]} < s_{A[1]} < \cdots < s_{A[n-1]}.
$$

Only the starting indices are stored. The suffixes themselves have total length $n(n+1)/2$, which for a million characters would be about $5\times10^{11}$, but each can be read from the text when it is needed. The array takes $n$ integers in addition to the text.

For $s = \texttt{banana}$ the six suffixes in order are `a` (index 5), `ana` (3), `anana` (1), `banana` (0), `na` (4) and `nana` (2), so $A = [5, 3, 1, 0, 4, 2]$.

![The suffix array of banana, one row per suffix in sorted order. The two suffixes that begin with the pattern ana, starting at 3 and 1, occupy the adjacent rows 1 and 2; the last column gives the length of the prefix that each suffix shares with the one above it.](../../../figures/algorithms-and-data-structures/data-structures/suffix-array-banana.svg)

## Finding a pattern

Let $p$ be a non-empty pattern of $m$ characters. Cut every suffix to its first $m$ characters, keeping it whole if it is shorter. Cutting preserves the order in the weak sense: if $x < y$, then the cut $x$ is less than or equal to the cut $y$, because either the first difference lies within the first $m$ characters and still decides, or the cut has removed it, or one was a prefix of the other and remains so. The cut suffixes are therefore a sorted list with possible repetitions, and those equal to $p$ form one contiguous block.

Two binary searches find its ends: the first row whose cut is at least $p$, and the first row whose cut is greater than $p$. Their difference is the number of occurrences, and the entries of $A$ between them are the positions, though not necessarily in increasing order.

Each step compares at most $m$ characters, and there are $O(\log n)$ steps, so locating the block costs $O(m \log n)$ in the worst case. Listing $k$ occurrences adds $O(k)$. For `ana` in `banana` the first search returns row 1 and the second row 3: two occurrences, at $A[1] = 3$ and $A[2] = 1$. They overlap in the text, which causes no difficulty here.

## Building the array by doubling

Sorting the suffixes with a comparison sort is correct but can be slow. It makes $O(n \log n)$ comparisons, and one comparison may read up to $n$ characters, as in a text made of a single repeated letter, so the bound is $O(n^2 \log n)$.

Prefix doubling avoids the long comparisons by reusing earlier results. Suppose that every index $i$ has a rank $r[i]$ that orders the suffixes by their first $k$ characters, with equal ranks for equal beginnings. The first $2k$ characters of $s_i$ consist of the first $k$ characters of $s_i$ followed by the first $k$ of $s_{i+k}$. Comparing two suffixes by $2k$ characters is therefore the same as comparing the pairs

$$
(r[i],\; r[i+k]),
$$

where the second entry is $-1$ if $i + k \ge n$, since a suffix that has ended comes before one that continues. Sort by these pairs, assign new ranks, and double $k$. Once $k \ge n$, or earlier if all ranks are different, the order is final. There are at most $\lceil \log_2 n \rceil$ rounds.

```python
def suffix_array(s):                      # s must not be empty
    n, k = len(s), 1
    sa, rank = list(range(n)), [ord(c) for c in s]
    while True:
        def key(i):
            return rank[i], rank[i + k] if i + k < n else -1
        sa.sort(key=key)
        new = [0] * n
        for a, b in zip(sa, sa[1:]):
            new[b] = new[a] + (key(a) != key(b))
        rank = new
        print("first", 2 * k, "characters:", sa, "ranks", rank)
        if rank[sa[-1]] == n - 1:         # all ranks differ
            return sa
        k *= 2

def find(s, sa, p):
    def first(after):                     # first row with cut >= p, or > p
        lo, hi = 0, len(sa)
        while lo < hi:
            mid = (lo + hi) // 2
            cut = s[sa[mid]:sa[mid] + len(p)]
            if cut < p or (after and cut == p):
                lo = mid + 1
            else:
                hi = mid
        return lo
    return sa[first(False):first(True)]

sa = suffix_array("banana")
print(find("banana", sa, "ana"), find("banana", sa, "nab"))
```

```output
first 2 characters: [5, 1, 3, 0, 2, 4] ranks [2, 1, 3, 1, 3, 0]
first 4 characters: [5, 3, 1, 0, 4, 2] ranks [3, 2, 5, 1, 4, 0]
[3, 1] []
```

Follow the second round by hand. After the first, indices 1 and 3 both have rank 1, because both suffixes begin with `an`. With $k = 2$ their pairs are $(r[1], r[3]) = (1, 1)$ and $(r[3], r[5]) = (1, 0)$, so 3 now precedes 1. Likewise index 4 has the pair $(3, -1)$ and index 2 the pair $(3, 3)$, so 4 precedes 2. All ranks are now different and the work stops after two rounds, although the longest suffix has six characters.

The code above uses a comparison sort in each round, for $O(n \log^2 n)$ in total. The ranks are integers smaller than $n$ after the first round, so the pairs can be sorted by [radix sort](../searching-and-sorting/counting-sort-and-radix-sort.md) with two stable counting passes in $O(n)$, once the original characters have been replaced by small ranks. This gives $O(n \log n)$. More intricate algorithms build the array in linear time for integer alphabets.

## Common prefixes of neighbours

Many applications also need $L[j]$, the length of the longest common prefix of the suffixes in rows $j-1$ and $j$. For `banana`, $L[1], \dots, L[5]$ are $1, 3, 0, 0, 2$. The largest value, 3, belongs to `ana`, the longest substring that occurs twice. This is general: two suffixes that share a prefix of length $\ell$ enclose a block of rows that all share it, so some adjacent pair shares at least $\ell$ characters.

The array also counts distinct substrings. Every substring is a prefix of a suffix. Going down the rows, suffix $A[j]$ has $n - A[j]$ prefixes, and exactly the $L[j]$ shortest have appeared before: a prefix that appeared in any earlier row also appears in the row just above, because rows sharing a prefix are contiguous. The number of distinct non-empty substrings is

$$
\frac{n(n+1)}{2} - \sum_{j=1}^{n-1} L[j] = 21 - 6 = 15
$$

for `banana`. As a check, a text of $n$ equal letters has $L[j] = j$, and the formula gives $n(n+1)/2 - n(n-1)/2 = n$, one substring for each length.

## Common mistakes

The first is to treat the array as if it were its inverse. $A[j]$ is the position of the suffix in row $j$; the row of the suffix at position $i$ is its rank. In the example $A[1] = 3$, while the suffix at position 1 is in row 2.

The second is to forget the end of the text. A suffix that is too short must receive a second rank below every real one. Using 0 when real ranks also start from 0 confuses a missing half with the smallest existing half.

The third is to expect cheap updates. Inserting one character near the end can change the order of many suffixes, so a suffix array suits a text that changes rarely. It is also a poor choice for a single search, where a linear scan costs less than building the index.

## Connections

A [trie](tries.md) holding all the suffixes answers the same queries by walking from the root, but its number of nodes can grow quadratically with the text. Merging its unbranched paths, and storing each merged label as two positions in the text, gives the suffix tree, which is linear in size but usually takes several times the memory of the array. If the text ends with a unique end marker, so that every suffix has its own leaf, the suffix array lists the leaves of that tree from left to right, and $L$ records how deep neighbouring leaves separate. The same sorted order appears in the Burrows-Wheeler transform used in compression.
