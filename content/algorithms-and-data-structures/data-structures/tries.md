---
id: algorithms-and-data-structures/data-structures/tries
title: Tries
summary: Trees that store strings by their shared prefixes, with search time set by the length of the key.
prerequisites: [discrete-mathematics/graph-theory/trees, algorithms-and-data-structures/data-structures/hash-tables]
tags: [data-structures, algorithms, strings]
aliases: [trie, alberi di prefissi, prefix trees]
references:
  - title: "Aho-Corasick algorithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/aho_corasick.md
    license: CC-BY-SA-4.0
    note: Checked the definition of a trie, insertion in time linear in the word and the memory of arrays against maps in the nodes.
  - title: "Computer Networks: A Systems Approach"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/internetworking/basic-ip.rst
    license: CC-BY-4.0
    note: Checked the longest-match rule for forwarding packets with address prefixes of different lengths.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look up a word in a printed dictionary and you do not compare it with whole entries at first. You go to the section for its first letter, then within it to the second letter, and so on. A trie turns this into a data structure. It is a tree in which each step down consumes one character, so that words with a common beginning share the first part of their path and separate only where they differ. The key is not stored in any one node: it is spelled by the path. The time to find a word depends on how long the word is, not on how many words are stored.

## Definition

Fix an alphabet of $\sigma$ characters, for instance the 26 lower-case letters. A **trie** for a set $S$ of strings is a rooted [tree](../../discrete-mathematics/graph-theory/trees.md) in which

- every edge carries one character, and the edges leaving a node towards its children carry different characters;
- every node stands for the string read along the path from the root, the root standing for the empty string;
- the nodes that stand for strings of $S$ are marked as ends of keys, and every leaf is marked (unless $S$ is empty and the root is alone).

The nodes are therefore exactly the different prefixes of the strings in $S$, with the empty prefix as the root. Two nodes cannot stand for the same prefix, because at every node each character leads to at most one child.

Take the six words car, card, care, cat, do, dog. Their prefixes are the empty one, then c, ca, car, card, care, cat, d, do, dog: ten nodes for words with $3+4+4+3+2+3 = 19$ letters in total. The nine letters actually stored, one for each edge, are fewer than 19 because of the sharing.

The mark is necessary. The word "do" ends at a node that has a child, since "dog" goes on. The node "ca" has children too, but "ca" is not in the set, and without marks the two could not be told apart.

![Two trees for the words car, card, care, cat, do and dog. Nodes with a double ring are ends of words, and each edge is labelled with the characters it consumes. In (b) nodes that have one child and end no word, such as c and d, have been merged into longer edge labels.](../../../figures/algorithms-and-data-structures/data-structures/trie-and-compressed-trie.svg)

## Search, insertion and prefix queries

To **search** for a string of length $L$, start at the root and follow the edge of each character in turn. If an edge is missing, the string is absent. If all characters are consumed, the string is present exactly when the node reached is marked.

To **insert** a string, walk down in the same way, creating each missing node, and mark the last one.

To list all keys that start with a given **prefix**, walk down the prefix and collect every marked node in the subtree below. If children are visited in alphabetical order, and a node before its children, the keys come out in dictionary order: a node's own string is a prefix of all those below it and precedes them, and the strings under different children are ordered by the first character in which they differ.

```python
class Node:
    def __init__(self):
        self.children, self.end = {}, False

def insert(root, word):
    node = root
    for c in word:
        node = node.children.setdefault(c, Node())
    node.end = True

def walk(root, s):
    node = root
    for c in s:
        node = node.children.get(c)
        if node is None:
            return None
    return node

def contains(root, word):
    node = walk(root, word)
    return node is not None and node.end

def with_prefix(root, prefix):
    out = []
    def visit(node, s):
        if node.end:
            out.append(s)
        for c in sorted(node.children):
            visit(node.children[c], s + c)
    start = walk(root, prefix)
    if start is not None:
        visit(start, prefix)
    return out

root = Node()
for w in ["dog", "car", "care", "do", "cat", "card"]:
    insert(root, w)
print(contains(root, "do"), contains(root, "ca"), contains(root, "cow"))
print(with_prefix(root, "car"))
```

```output
True False False
['car', 'card', 'care']
```

The search for "cow" is worth following in the figure. The root has an edge c, but the node reached has only the edge a. The search ends at the second letter, without reading the third.

To **delete** a key, remove its mark. Then, going back up, remove nodes as long as they have no children, are not marked and are not the root. Deleting "dog" removes one node, because "do" is marked. Deleting "do" removes only a mark, because its node has a child.

## Cost in time

Search and insertion do one step per character, so they take $O(L)$ steps, provided that finding the child for a given character takes constant time. A successful search makes exactly $L$ steps. The number $n$ of stored keys does not appear.

It is tempting to conclude that a trie beats a [hash table](hash-tables.md), whose search takes expected constant time. The comparison must use the same units. Hashing a string normally reads all of its $L$ characters, and confirming the match compares up to $L$ more, so a hash table also needs time proportional to $L$. In a balanced search tree of strings, each of the $O(\log n)$ comparisons may read up to $L$ characters, for $O(L \log n)$ in the worst case.

A trie does have an advantage when the key is absent, because the search stops at the first character that leaves the tree. How early is that? Suppose the $n$ keys and the string sought are all random, with each character uniform and independent. A given key agrees with the string in the first $j$ characters with probability $\sigma^{-j}$, so the expected number of keys that do is $n/\sigma^j$. This falls below 1 once $j > \log_\sigma n$. For $n = 10^6$ and $\sigma = 26$, $\log_\sigma n \approx 4.2$, and most such searches end at the fourth or fifth letter, however long the strings are. Real words are far from random and share longer prefixes.

In practice each step follows a link to a node that may be anywhere in memory, so for plain lookups a hash table is often faster. A trie earns its place through the questions a hash table cannot answer efficiently: all keys with a given prefix, keys in order, or the longest stored key that is a prefix of a given string.

## Cost in memory

A trie with total key length $T$ has at most $T + 1$ nodes. What matters is how a node stores its children.

An **array of $\sigma$ links** finds a child in constant time but reserves room for all characters. With 26 links of 8 bytes, the ten nodes of the example take $10 \cdot 26 \cdot 8 = 2080$ bytes for 19 letters of data, and only 9 of the 260 links are used. A **hash table in each node**, as in the code, takes space proportional to the number of children and keeps expected constant time per step, with a larger constant. A **sorted array of children** is more compact, and searching it by halving costs $O(\log \sigma)$ per step.

A different saving is to remove the nodes that decide nothing. In a **compressed trie** (also called a radix tree), every node other than the root that has exactly one child and is not marked is merged with that child, and edges carry strings instead of single characters. In the example c and d disappear, leaving 8 nodes.

**A compressed trie for $K \ge 1$ non-empty keys has at most $2K$ nodes, however long the keys are.** Let $B$ be the number of nodes that are neither the root nor marked. Each has at least two children, since it is not a leaf and those with one child were merged. The total number of nodes is $N = 1 + K + B$. Count the children: every node except the root is a child of one node, so there are $N - 1 = K + B$ of them. The root has at least one child and the $B$ nodes have at least two each, so

$$
K + B \ge 1 + 2B \quad\Longrightarrow\quad B \le K - 1 \quad\Longrightarrow\quad N \le 2K .
$$

In the example $K = 6$, $B = 1$ (the node "ca") and $N = 8 \le 12$.

## An application: longest matching prefix

An Internet router stores a table of address prefixes, each with a direction in which to forward packets. For each packet it must use the longest prefix that matches the destination address. Store the prefixes in a trie over the alphabet $\{0, 1\}$, follow the bits of the address, and remember the last marked node passed. With the invented table 10, 101 and 1100, the address 10110001 passes the marked node 10, then the marked node 101, and then finds no edge for the next bit. The answer is 101, after four bits were examined. A single hash table would have to be asked about each possible prefix length separately.

## Common mistakes

**Forgetting the end mark**, or marking only leaves. Every key that is a prefix of another key is then lost.

**Saying that search takes constant time.** It takes $O(L)$, and for long keys such as whole file paths this is not negligible.

**Assuming that sharing always saves memory.** If the keys have few common prefixes, a plain trie has nearly one node per character, each far larger than the character itself.

**Expecting help with other substrings.** A trie of words answers questions about beginnings. To find the words that end in "ar" without visiting the whole trie, one keeps a second trie of the reversed words.

## Where this leads

Prefix codes, in which no code word is a prefix of another, are exactly the binary tries whose keys are all leaves, and Huffman coding builds the best such tree for given frequencies. Adding links between the nodes of a trie gives a way of searching a text for many words at once, and a compressed trie of all the suffixes of one text is a suffix tree.
