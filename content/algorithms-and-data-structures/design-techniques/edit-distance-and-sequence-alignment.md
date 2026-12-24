---
id: algorithms-and-data-structures/design-techniques/edit-distance-and-sequence-alignment
title: Edit distance and sequence alignment
summary: The fewest edits that turn one string into another, found with a dynamic programming table.
prerequisites: [algorithms-and-data-structures/design-techniques/dynamic-programming]
tags: [algorithms, strings, dynamic-programming]
aliases: [distanza di edit, distanza di Levenshtein, allineamento di sequenze]
references:
  - title: "Edit distance"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Edit_distance
    license: CC-BY-SA-4.0
    note: Checked the definition, the metric properties, the time and space bounds, the banded method and the comparison with Hamming and LCS distance.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spelling checker that meets "tabel" suggests "table"; a biologist who has two genes asks how closely they correspond. Both need a measure of how different two strings are that tolerates missing and extra letters. Comparing position by position does not work, since one letter dropped at the beginning shifts all the others. The better question is how many small repairs turn one string into the other. The answer is a number, the edit distance, and a picture, the two strings written one above the other with gaps so that equal letters line up.

## Edits and alignments

An **edit** inserts one character, deletes one character, or substitutes one character by another. The **edit distance** $d(a,b)$, also called Levenshtein distance, is the smallest number of edits that transform the string $a$ into the string $b$.

An **alignment** writes $a$ above $b$ in columns, with a gap sign `-` in some places and never two gaps in one column. For *cart* and *tract*:

```text
c - a r t
t r a c t
```

A column with equal letters costs 0; a column with different letters (a substitution) or with a gap (a deletion if the gap is below, an insertion if it is above) costs 1. This alignment costs 3.

The edit distance equals the smallest cost of an alignment. One direction is direct: reading an alignment from left to right and carrying out the columns of cost 1 gives that many edits. For the other direction, follow the characters of $a$ through a sequence of $k$ edits. Each is deleted at some moment or survives to a position in $b$, possibly after substitutions, and the survivors keep their order. Put each survivor in a column with its final character, and give every other character a column of its own. A column that costs 1 needed at least one edit, and no edit touches two columns. So the alignment costs at most $k$. Working with alignments removes the question of the order in which edits are made.

## The recurrence

Write $m$ and $n$ for the lengths of $a$ and $b$, and let $D(i,j)$ be the distance between the first $i$ characters of $a$ and the first $j$ characters of $b$. If one prefix is empty, all the other characters must be inserted or deleted, so $D(i,0) = i$ and $D(0,j) = j$. Otherwise look at the last column of an optimal alignment. There are three possibilities:

$$
D(i,j) = \min \begin{cases} D(i-1,j) + 1 & a_i \text{ above a gap (deletion)}\\ D(i,j-1) + 1 & b_j \text{ below a gap (insertion)}\\ D(i-1,j-1) + [a_i \ne b_j] & a_i \text{ above } b_j \end{cases}
$$

Here $[a_i \ne b_j]$ is 1 if the characters differ and 0 if they are equal. The columns before the last one form an alignment of the shorter prefixes, and it must be a cheapest one, otherwise replacing it by a cheaper one would improve the whole. Conversely, an alignment of the shorter prefixes can be extended by the last column. So the minimum over the three cases is exact. This is the pattern of [dynamic programming](dynamic-programming.md), with pairs of prefixes as subproblems.

```python
def distances(a, b):
    D = [[max(i, j) if i == 0 or j == 0 else 0 for j in range(len(b) + 1)]
         for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            D[i][j] = min(D[i-1][j] + 1, D[i][j-1] + 1,
                          D[i-1][j-1] + (a[i-1] != b[j-1]))
    return D

for row in distances("cart", "tract"):
    print(*row)
```

```output
0 1 2 3 4 5
1 1 2 3 3 4
2 2 2 2 3 4
3 3 2 3 3 4
4 3 3 3 4 3
```

## Reading the table

Rows stand for the prefixes of *cart*, from the empty one down, and columns for those of *tract*. Consider the cell for "ca" and "tra", in row 2 and column 3. Its neighbours are 3 above, 2 on the left and 2 diagonally, and the letters are both "a", so $D(2,3) = \min\{3+1,\ 2+1,\ 2+0\} = 2$. The last cell, for the two complete words, is $\min\{4+1,\ 4+1,\ 3+0\} = 3$, since both end in "t". The distance is 3.

An optimal alignment is found by walking back from the last cell to the first, each time to a neighbour that accounts for the value. A diagonal step is a column with two letters, a vertical step deletes a letter of *cart*, and a horizontal step inserts a letter of *tract*. Here the walk is forced as far back as the cell for "c" and "tr", where two routes are equally good. So there are two optimal alignments, the one above and this one:

```text
- c a r t
t r a c t
```

![The table for cart and tract. Shaded cells lie on an optimal route from the upper left corner to the lower right one. Solid arrows are edits and dashed arrows are matches, and the two routes near the start correspond to the two optimal alignments.](../../../figures/algorithms-and-data-structures/design-techniques/edit-distance-table.svg)

Can one confirm 3 without the table? The lengths differ by one, so some letter must be inserted, and $d \ge |m - n| = 1$ in general. That is a lower bound only. It is often useful to reject candidates cheaply, before any table is filled.

## Properties of the distance

Edit distance is a metric on strings. It is zero only for equal strings. It is symmetric, because each edit can be undone by one edit: a deletion by an insertion and a substitution by the opposite one. And $d(a,c) \le d(a,b) + d(b,c)$, because edits from $a$ to $b$ followed by edits from $b$ to $c$ lead from $a$ to $c$.

It satisfies $|m-n| \le d(a,b) \le \max(m,n)$. For the upper bound, substitute along the shorter length and insert or delete the rest. For strings of equal length, the number of positions where they differ, the **Hamming distance**, is also an upper bound, and may be far from the truth: `abcdef` and `bcdefa` differ in all six positions, but one deletion at the front and one insertion at the end suffice.

If substitutions are forbidden, the cheapest way is to keep a **longest common subsequence**, the longest string obtained from both by deleting characters. With its length $\ell$, the number of insertions and deletions is $m + n - 2\ell$. For *cart* and *tract*, "art" does not occur in order in *tract*, but "rt" does, and so do "at" and "ct"; no common subsequence is longer, so $\ell = 2$ and this distance is $4 + 5 - 4 = 5$.

## Time and memory

The table has $(m+1)(n+1)$ cells with constant work in each, so the time is $\Theta(mn)$. For two strings of 1000 characters that is a million cells; for two of a million characters it is $10^{12}$, too many for everyday use.

Each row depends only on the one above, so two rows are enough for the number alone, and by swapping the strings the memory is $O(\min(m,n))$. The walk back then has nothing to walk on. Hirschberg's algorithm, which splits one string in half and finds by two such passes where the other should be split, recovers an alignment in linear memory at the cost of a constant factor in time.

When the strings are similar, most cells are unnecessary. A cell $(i,j)$ satisfies $D(i,j) \ge |i-j|$, so to decide whether the distance is at most $k$ it is enough to fill the band $|i-j| \le k$ around the diagonal. This takes $O(k \min(m,n))$ time for $k \ge 1$. Any route that leaves the band already costs more than $k$.

## From distance to alignment scores

In biology, one usually maximises a **score** instead of minimising a cost: a positive amount for a match, and negative amounts for a mismatch and for a gap. The recurrence is the same with $\max$ in place of $\min$, and it is known as the Needleman-Wunsch algorithm. With match $0$, mismatch $-1$ and gap $-1$, the best score is exactly $-d(a,b)$.

Scores allow two refinements. For proteins, the value of a pair can depend on the two letters, since some replacements are more common in evolution than others. And one may look for the best-matching *parts* of two long sequences: replace negative cell values by 0, which means starting afresh there, and take the largest cell of the table. This local version is the Smith-Waterman algorithm. It would be useless with costs, because the empty alignment always costs 0.

## Common mistakes

**Shifted indices.** Row $i$ of the table concerns the first $i$ characters, so in Python the character is `a[i-1]`. The row and the column for the empty prefix are necessary; filling them with zeros solves another problem, in which gaps at the start are free.

**Swapped letters.** Exchanging two neighbours, as in "tabel" and "table", costs 2 here. Variants that count it as one edit need an additional case in the recurrence.

**Greedy matching.** Matching each letter with its first occurrence in the other string can destroy better matches further on, which is why the table compares all three cases.

**Comparing raw numbers.** A distance of 3 means much for words of 4 letters and little for sentences. Divide by a length before comparing pairs of different sizes, bearing in mind that the result need not satisfy the triangle inequality.
