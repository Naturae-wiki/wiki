---
id: algorithms-and-data-structures/design-techniques/string-matching
title: String matching
summary: Finding a pattern in a text in linear time, with the Knuth-Morris-Pratt and Rabin-Karp algorithms.
prerequisites: [algorithms-and-data-structures/data-structures/hash-tables, algorithms-and-data-structures/foundations/loop-invariants-and-correctness]
tags: [algorithms, strings, hashing]
aliases: [ricerca di stringhe, string matching, pattern matching su stringhe]
references:
  - title: "Prefix function. Knuth-Morris-Pratt algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/prefix-function.md
    license: CC-BY-SA-4.0
    note: Checked the definition of the prefix function, the way it is computed by falling back to shorter borders, and its linear cost.
  - title: "Rabin-Karp Algorithm for string matching"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/rabin-karp.md
    license: CC-BY-SA-4.0
    note: Checked the idea of comparing the hash of the pattern with the hash of each window of the text.
  - title: "String Hashing"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/string-hashing.md
    license: CC-BY-SA-4.0
    note: Checked the polynomial hash and the fact that equal hashes do not imply equal strings.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Searching for a word in a document looks like a job for a double loop: lay the word on the text at every position and compare letter by letter. The weakness of this method is that it forgets. When a comparison fails after several letters have matched, those letters of the text are known, yet the method slides the word along by one place and reads them again. Two different ideas remove the waste. Knuth-Morris-Pratt uses the letters already matched to decide how far the word can slide. Rabin-Karp summarises each stretch of text by a number that can be updated in constant time, and looks at the letters only when the numbers agree.

## The problem and the direct method

Given a text $T[0..n-1]$ and a pattern $P[0..m-1]$ with $1 \le m \le n$, find every **shift** $s$ with $0 \le s \le n-m$ such that $T[s+k] = P[k]$ for all $k$ from $0$ to $m-1$. Occurrences may overlap: `aa` occurs in `aaaa` at shifts 0, 1 and 2.

The direct method tries the $n-m+1$ shifts one by one and stops each trial at the first difference. In the worst case it makes $m(n-m+1)$ letter comparisons. This happens for a text of $n$ copies of `a` and the pattern `aa...ab`, because every trial reaches the last letter before failing. On ordinary prose most trials fail at the first or second letter, so the direct method is often fast enough; the point of the other algorithms is a guarantee.

## Borders and the prefix function

Suppose the first $j$ letters of the pattern have matched and the next one has not. The last $j$ letters of text read are then $P[0..j-1]$. If the pattern slides to a later shift that still overlaps them, its beginning must agree with their end. So the only useful overlaps are the strings that are both a prefix and a suffix of $P[0..j-1]$ and shorter than it. Such a string is called a **border**. The borders depend on the pattern alone, so they can be computed before the text is seen.

The **prefix function** $\pi[i]$ is the length of the longest border of $P[0..i]$, or 0 if only the empty border exists. For `ababc`:

| $i$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $P[i]$ | a | b | a | b | c |
| $\pi[i]$ | 0 | 0 | 1 | 2 | 0 |

For instance $\pi[3] = 2$ because `abab` begins and ends with `ab`, while `aba` is not a suffix of it.

One value gives access to all the shorter borders. If $B$ is the longest border of a string $u$, then any shorter border $B'$ of $u$ is a prefix of $B$, since both are prefixes of $u$, and a suffix of $B$, since both are suffixes of $u$. So $B'$ is a border of $B$. Following $j \to \pi[j-1] \to \pi[\pi[j-1]-1] \to \dots$ therefore lists the borders of $P[0..j-1]$ from the longest to the empty one, with none left out.

## The Knuth-Morris-Pratt algorithm

The algorithm reads the text once from left to right and keeps one number $j$, the length of the prefix of the pattern currently matched.

```python
def prefix_function(p):
    pi, j = [0] * len(p), 0
    for i in range(1, len(p)):
        while j > 0 and p[i] != p[j]:
            j = pi[j - 1]
        if p[i] == p[j]:
            j += 1
        pi[i] = j
    return pi

def kmp(text, p):
    pi, j, found = prefix_function(p), 0, []
    for i, c in enumerate(text):
        while j > 0 and c != p[j]:
            j = pi[j - 1]
        if c == p[j]:
            j += 1
        if j == len(p):
            found.append(i - len(p) + 1)
            j = pi[j - 1]
    return found

print(prefix_function("ababc"), kmp("ababdabababc", "ababc"), kmp("aaaa", "aa"))
```

```output
[0, 0, 1, 2, 0] [7] [0, 1, 2]
```

On the text `ababdabababc` the run goes as follows. Four letters match, then `d` meets `c`. The longest border of `abab` has length 2, so the pattern moves by $4 - 2 = 2$ places and `d` is compared with $P[2]$ = `a`. That fails too; the border of `ab` is empty, so `d` is compared with $P[0]$, fails, and is left behind. From position 5 four letters match again, and `c` meets an `a` at position 9. This time falling back to $j = 2$ works, because $P[2]$ is `a`, and the match is completed at shift 7. The run takes 15 comparisons.

![The shifts of the pattern ababc tried by Knuth-Morris-Pratt in the text ababdabababc. Dashed letters are already known to agree and are not compared again. Reading down the rows, the compared positions of the text never move back.](../../../figures/algorithms-and-data-structures/design-techniques/kmp-alignments.svg)

## Why it is correct and linear

**Correctness.** The [loop invariant](../foundations/loop-invariants-and-correctness.md) is: before $T[i]$ is read, $j$ is the largest number smaller than $m$ such that $P[0..j-1]$ is a suffix of $T[0..i-1]$. At the start $j = 0$ and nothing has been read. For the round, suppose a non-empty prefix $P[0..k]$ is a suffix of $T[0..i]$. Dropping the last letter, $P[0..k-1]$ is a suffix of $T[0..i-1]$, so $k = j$ or $P[0..k-1]$ is a border of $P[0..j-1]$. The `while` loop tries exactly these candidates in decreasing order and stops at the first one whose next letter is $T[i]$, which gives the longest. If none works, $j$ becomes 0. If the length reaches $m$, an occurrence ends at $i$, and setting $j = \pi[m-1]$ restores the largest value smaller than $m$. Every occurrence is reported, because one ending at $i$ is the longest possible candidate, with $k = m-1$.

**Cost.** Each text letter raises $j$ by at most 1, so $j$ rises at most $n$ times in total. Each failed comparison made with $j > 0$ lowers $j$ by at least 1, and $j$ never becomes negative, so there are at most $n$ of these. Each text letter causes at most one further comparison, the one that succeeds or that fails with $j = 0$. The total is at most $2n$, here $24$. (The code tests the last comparison of each round a second time, in the `if`; this adds at most $n$ and is not counted.) A single letter can cause many fallbacks, but only if earlier letters have paid for them, as in [amortised analysis](../foundations/amortised-analysis.md).

The same count applied to `prefix_function`, which is the same search run on the pattern itself, gives at most $2(m-1)$ comparisons. So the whole algorithm takes $O(n+m)$ time in the worst case, and $O(m)$ memory besides the input and the list of results.

## Rabin-Karp: comparing numbers first

Read the $m$ letters of a window as the digits of a number in some base $b$, and keep only the remainder modulo $q$:

$$
h(s) = \big(T[s]\,b^{m-1} + T[s+1]\,b^{m-2} + \dots + T[s+m-1]\big) \bmod q .
$$

Moving the window by one place removes the leading digit, shifts the others and adds a new one:

$$
h(s+1) = \big(b\,(h(s) - T[s]\,b^{m-1}) + T[s+m]\big) \bmod q .
$$

With $b^{m-1} \bmod q$ computed once, this is a constant number of operations. Equal strings have equal hashes, so a window with a hash different from the pattern's can be discarded. A window with the same hash is only a candidate, and its letters must be checked, exactly as in a [hash table](../data-structures/hash-tables.md), where colliding keys must still be compared.

**By hand.** Search for 828 in 2718281828 with $b = 10$ and $q = 11$. The pattern has hash $828 - 75 \cdot 11 = 3$.

| shift | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| window | 271 | 718 | 182 | 828 | 281 | 818 | 182 | 828 |
| hash | 7 | 3 | 6 | 3 | 6 | 4 | 6 | 3 |

From 271 to 718 the update is $10\,(7 - 2 \cdot 1) + 8 = 58$, which is 3 modulo 11, using $10^2 \bmod 11 = 1$. Shifts 1, 3 and 7 are candidates. Checking the digits rejects 718, a *spurious hit*, and confirms the other two.

**Cost.** Computing all hashes takes $O(n+m)$ operations, and each candidate costs up to $m$ comparisons. In the worst case, such as `aa...a` in `aa...a`, every window is a candidate and the total is of order $m(n-m+1)$, no better than the direct method. The modulus controls the spurious hits. Let $q$ be a prime larger than every letter code and draw $b$ at random from $0, \dots, q-1$. For a window that differs from the pattern, the difference of the two hashes is a polynomial in $b$ of degree at most $m-1$, not identically zero modulo $q$. Modulo a prime it has at most $m-1$ roots, so the probability of a spurious hit is at most $(m-1)/q$. For $m = 1000$ and $q$ near $2^{61}$ this is below $10^{-15}$. Each spurious hit costs at most $m$ comparisons, so as soon as $q \ge m^2$ the $n-m+1$ windows add fewer than $n$ comparisons on average. The expected time is then $O(n + m)$ plus the cost of checking the true occurrences.

## Choosing between them

Knuth-Morris-Pratt has a guaranteed bound, needs only letters that can be tested for equality, and never moves back in the text, so it works on a stream. Rabin-Karp extends easily to several patterns of the same length: put their hashes in a hash table and look up each window once. It also carries over to other objects with a hash that can be updated, such as rectangular blocks in an image. For a single short pattern in ordinary text, the direct method is hard to beat in practice.

## Common mistakes

- **Allowing the whole string as its own border.** Then $\pi[i]$ would always be $i+1$ and the pattern would never move. A border must be shorter than the string.
- **Resetting $j$ to 0 after a mismatch.** In the example, the text letter at position 9 would then be matched as $P[0]$, and the occurrence at shift 7, which began at position 7, would be lost.
- **Resetting $j$ to 0 after an occurrence.** Overlapping occurrences are lost: `aa` in `aaaa` would be found at 0 and 2 only.
- **Trusting equal hashes.** Without the final check Rabin-Karp can report occurrences that do not exist, as shift 1 above shows.
- **Forgetting negative remainders.** The bracket in the update can be negative. Python's `%` returns a value from 0 to $q-1$, but in C the result of `%` may be negative and $q$ must be added.

## Where this leads

The values of $j$ in Knuth-Morris-Pratt can be seen as the states of a [finite automaton](../../theory-of-computation/automata-and-languages/finite-automata.md) that recognises the texts ending with the pattern. To search for many patterns of different lengths at once, the pattern is replaced by a [trie](../data-structures/tries.md). When the strings need only be similar rather than equal, the question becomes one of [edit distance](edit-distance-and-sequence-alignment.md).
