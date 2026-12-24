---
id: databases/database-systems/full-text-search
title: Full-text search
summary: Finding documents by their words with an inverted index, answering word and phrase queries by merging lists, and ranking the results by relevance.
prerequisites: [databases/database-systems/database-indexes, algorithms-and-data-structures/data-structures/tries]
tags: [databases, information-retrieval, search]
aliases: [ricerca full-text, indice invertito, inverted index]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: SIMD Compression and the Intersection of Sorted Integers
    author: Daniel Lemire, Leonid Boytsov, Nathan Kurz
    url: https://arxiv.org/abs/1401.6399
    license: CC-BY-4.0
    note: 'Introduction and Section 6: inverted index as term to sorted document lists, conjunctive queries by intersection, O(m+n) merge. Ranking not covered.'
---

The index at the back of a book lists words in alphabetical order and gives for each the pages on which it occurs. To find the pages about two subjects one compares two short lists, and never leafs through the book. Full-text search does the same for a collection of documents. The structure is called an **inverted index**: the documents map each text to its words, and the index maps each word to its texts.

An ordinary [database index](database-indexes.md) cannot take its place. A B-tree on a text column sorts by the beginning of the text, so it finds titles that start with "cat", but not texts that contain the word somewhere. A condition like `LIKE '%cat%'` generally has to read every row, and it also matches "education".

Finding the documents is half of the task. A common word may occur in a million of them, and the reader looks at ten. The other half is putting the most relevant ones first.

## From text to terms

Before indexing, a text is turned into **terms** by a chain of steps called analysis. It is split into words, which are usually converted to lower case. Often endings are removed, so that "connected" and "connecting" become the same term; this is **stemming**. Very frequent words such as "the" may be left out, although this makes the phrase "to be or not to be" hard to find.

Each step is a trade between two measures. **Recall** is the fraction of the relevant documents that are returned, and **precision** the fraction of the returned documents that are relevant. Stemming tends to raise recall and may lower precision, since unrelated words can be reduced to the same stem.

The query has to pass through the same chain, or a compatible one. If the index contains `cat` and the query looks for `Cat`, nothing is found.

## The inverted index

The index has two parts. The **dictionary** contains every term and the place where its list starts. It may be a hash table, a sorted array or a [trie](../../algorithms-and-data-structures/data-structures/tries.md). The sorted forms and the trie also find all terms with a given prefix, which serves queries such as `auto*`.

The **postings list** of a term contains the documents in which it occurs, sorted by document number. Each entry may also hold the number of occurrences and their positions.

Consider four documents, without removing any words:

1. the cat sat on the mat
2. the dog chased the cat
3. the dog sat
4. a cat and a dog and a mouse

The postings list of "cat" is 1, 2, 4, that of "dog" is 2, 3, 4, and that of "mat" is 1.

![Part of the inverted index of the four documents. Each box holds a document number and, after the colon, the positions of the term in it. The query for cat and dog keeps the documents present in both lists, 2 and 4.](../../../figures/databases/database-systems/inverted-index.svg)

## Answering a query by merging

The query "cat AND dog" asks for the intersection of two sorted lists. Walk through both at once, as in merge sort: if the numbers are equal, output the number and advance both; otherwise advance the smaller. A skipped number is smaller than everything left in the other list, so it cannot be a match. Every step advances at least one list, so lists of lengths $m$ and $n$ need at most $m + n$ steps.

By hand, with 1, 2, 4 and 2, 3, 4: 1 is less than 2, skip it; 2 and 2 match; 4 is greater than 3, skip 3; 4 and 4 match. The result is 2, 4.

If $m$ is much smaller than $n$, it is better to look up each entry of the short list in the long one by binary search, with about $m \log_2 n$ steps. For $m = 10$ and $n = 10^6$ that is about 200 steps instead of up to a million. For the same reason, a query with several words starts with the rarest one, which keeps the intermediate results short.

"OR" is the union of the lists. "NOT" is a difference, and makes sense only combined with a positive condition, because the documents without a given word are usually nearly all of them.

A **phrase** such as "the cat" needs positions. Intersect the lists, and in each common document look for a position $i$ of "the" with $i + 1$ among the positions of "cat". In document 1, "the" is at 1 and 5 and "cat" at 2, so it matches. In document 2, "the" is at 1 and 4 and "cat" at 5, so it matches too. Document 4 has no "the".

## Ranking by relevance

Three observations lead to a usable score. A document that contains a query word more often is more likely to be about it. A rare word says more than a frequent one. A long document contains more words merely because it is long.

Let $N$ be the number of documents, $n_t$ the number that contain term $t$, $f_{t,d}$ the number of occurrences of $t$ in document $d$, $L_d$ the length of $d$ in words and $\bar L$ the mean length. The weight of rarity is the **inverse document frequency**. A widely used formula, **BM25**, exists in several variants. One of them is

$$
\text{score}(q, d) = \sum_{t \in q} \ln\!\left(1 + \frac{N - n_t + 0.5}{n_t + 0.5}\right) \cdot \frac{f_{t,d}\,(k + 1)}{f_{t,d} + k\left(1 - b + b\,L_d/\bar L\right)} .
$$

The constants $k$ and $b$ are tuned; $k = 1.2$ and $b = 0.75$ are common starting values. The logarithm is positive and falls as $n_t$ grows.

The second factor is zero if the term is absent. As $f_{t,d} \to \infty$ it tends to $k + 1$, so repeating a word a hundred times brings a limited advantage. With $b = 0$ the length has no influence, and with $b = 1$ the correction is proportional to it. In a document of mean length with one occurrence the factor is $(k+1)/(1+k) = 1$, a convenient check.

## The ranking worked out

For the query "cat mat" in the four documents, $N = 4$, the lengths are 6, 5, 3 and 8, and the mean is $22/4 = 5.5$. The word "cat" occurs in 3 documents, with weight $\ln(1 + 1.5/3.5) = 0.357$. The word "mat" occurs in 1, with weight $\ln(1 + 3.5/1.5) = 1.204$.

In document 1 both words occur once, and the denominator is $1 + 1.2\,(0.25 + 0.75 \times 6/5.5) = 2.282$. The factor is $2.2/2.282 = 0.964$, and the score $0.964 \times (0.357 + 1.204) = 1.505$. The program computes all scores.

```python
from collections import defaultdict
from math import log

docs = {1: "the cat sat on the mat", 2: "the dog chased the cat",
        3: "the dog sat", 4: "a cat and a dog and a mouse"}
index = defaultdict(dict)                       # term -> {document: positions}
for d, text in docs.items():
    for i, term in enumerate(text.lower().split(), start=1):
        index[term].setdefault(d, []).append(i)
length = {d: len(text.split()) for d, text in docs.items()}
mean = sum(length.values()) / len(docs)

def search(query, k=1.2, b=0.75):
    score = defaultdict(float)
    for term in query.lower().split():
        postings = index.get(term, {})
        n = len(postings)
        idf = log(1 + (len(docs) - n + 0.5) / (n + 0.5))
        for d, positions in postings.items():
            f = len(positions)
            score[d] += idf * f * (k + 1) / (f + k * (1 - b + b * length[d] / mean))
    return sorted(score.items(), key=lambda item: -item[1])

print(index["the"])
for d, s in search("cat mat"):
    print(d, round(s, 3))
```
```output
{1: [1, 5], 2: [1, 4], 3: [1]}
1 1.505
2 0.37
4 0.301
```

Document 1 leads because it contains the rare word. Documents 2 and 4 both contain "cat" once, and the shorter one ranks higher. Document 3 contains neither word and never appears: only the postings lists of the query words were read.

## Size and updates

Sorted document numbers compress well. Instead of the numbers one stores the gaps between them. The list 1000, 1003, 1010 becomes 1000, 3, 7. The gaps of a frequent word are small, and small numbers fit in one byte or a few bits.

Adding one document changes as many lists as it has distinct terms. Changing them in place would be slow, so many search engines collect new documents in memory, write them out as small immutable indexes and merge these later, as in [log-structured storage](log-structured-storage.md). A new document may therefore become searchable only after a short delay.

## Common mistakes

**Comparing scores between queries.** The value depends on the words of the query and on the collection. It orders the results of one query and is not a probability.

**Analysing index and query differently.** If the analysis changes, the documents must be indexed again.

**Expecting meaning.** An inverted index matches terms. A search for "car" does not find "automobile" unless synonyms are added. Comparing texts by learned vectors addresses this, and is often combined with word search.

**Treating the search index as the main copy.** It is derived data. Keep the original in the database, so that the index can be built again.

## Where it fits

Several relational databases include an inverted index as a further index type, and separate search engines divide the documents among many machines. Building the index is a classic use of [MapReduce](../../computer-networks/distributed-systems/mapreduce.md): the map step emits pairs of term and document, and the shuffle brings the postings of each term together.
