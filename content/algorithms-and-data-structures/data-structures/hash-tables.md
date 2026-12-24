---
id: algorithms-and-data-structures/data-structures/hash-tables
title: Hash tables
summary: Finding a key in expected constant time by computing its position, with chaining and open addressing for collisions.
prerequisites: [algorithms-and-data-structures/data-structures/dynamic-arrays, probability-and-statistics/probability/random-variables]
tags: [data-structures, algorithms]
aliases: [tabelle hash, tavole hash, hash maps]
references:
  - title: "Hash table"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hash_table
    license: CC-BY-SA-4.0
    note: Checked the load factor, resizing at a threshold, the usual load factors for both methods and the runs formed by linear probing.
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/persistence.tex
    license: CC-BY-SA-3.0
    note: Checked the lookup procedure, the search after a collision and the lack of order-based access.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An array finds the element at index 5 at once, because the address is computed rather than searched for. A hash table extends this to keys that are not small integers, such as names, words or product codes. A function turns the key into an index, and the key is stored at, or near, that index. To look the key up later, compute the same function and go to the same place. Two different keys may be sent to the same index, so the table also needs a rule for sharing or finding another place. Most of the theory is about how much this costs.

## Hash function, collisions and load factor

A hash table has an array of $m$ slots and a **hash function** $h$ that maps every possible key to an index in $\{0, 1, \dots, m-1\}$. It must be deterministic: the same key has to give the same index each time it is used with the same table. For integer keys a simple choice is $h(k) = k \bmod m$. For strings, the characters are first combined into one large integer, which is then reduced modulo $m$.

There are usually far more possible keys than slots, so by the pigeonhole principle some distinct keys $x \ne y$ have $h(x) = h(y)$. This is a **collision**. Because of collisions, a slot must store the key itself and not only the associated value; a lookup compares the stored key with the wanted one before accepting it.

If the table holds $n$ keys, its **load factor** is

$$
\alpha = \frac{n}{m} .
$$

It is the average number of keys per slot, and the running times below are functions of $\alpha$, not of $n$ alone.

## Two ways to resolve collisions

In **chaining**, each slot holds a list of all the keys sent there. A search scans one list. The load factor may exceed 1.

In **open addressing**, the keys live in the array itself, at most one per slot, so $n \le m$. If the slot $h(k)$ is taken by another key, a fixed rule names the next slot to try. The simplest rule is **linear probing**: try $h(k), h(k)+1, h(k)+2, \dots$ modulo $m$. A search follows the same sequence and stops when it meets the key (found) or an empty slot (absent, since an insertion would have used that slot). In a completely full table it must also stop after $m$ slots.

Take $m = 7$, $h(k) = k \bmod 7$, and insert 15, 22, 40, 8, 33 in this order. The hash values are $1, 1, 5, 1, 5$. With chaining, slot 1 holds the list 15, 22, 8 and slot 5 holds 40, 33. With linear probing, 15 goes to slot 1; 22 finds slot 1 full and takes 2; 40 goes to 5; 8 tries 1 and 2 and takes 3; 33 tries 5 and takes 6.

![The same five keys stored in seven slots by the two methods. In (a) each slot starts a list of the keys that hash to it. In (b) each key sits in the array, and the keys marked as displaced were moved on from a full slot; the numbers on the right are the slots examined when the key was inserted.](../../../figures/algorithms-and-data-structures/data-structures/hash-table-collisions.svg)

To search for 29 in table (b), note that $29 \bmod 7 = 1$ and examine slots 1, 2, 3 and 4. Slot 4 is empty, so 29 is absent. In table (a) the same search compares 29 with the three keys of one list.

## Expected cost of chaining

In the worst case every key lands in the same slot, and a search costs $\Theta(n)$. The useful statement is about the average, and it needs an assumption. Suppose that any two distinct keys collide with probability $1/m$. This holds, for instance, if each key is sent to a uniformly random slot, independently of the others. Assume too that computing $h$ and comparing two keys take constant time.

**Unsuccessful search.** Let $x$ be a key not in the table. For each stored key $y$ let $X_y$ be 1 if $h(y) = h(x)$ and 0 otherwise, so that $\mathbb{E}[X_y] = 1/m$. The number of keys compared with $x$ is the sum of the $X_y$, and by linearity of [expectation](../../probability-and-statistics/probability/random-variables.md) its mean is $n \cdot \frac1m = \alpha$.

**Successful search.** Let new keys be appended to the end of their list. Finding the $i$-th inserted key costs one comparison for the key itself and one for each earlier key in the same list, which is $1 + (i-1)/m$ on average. If each of the $n \ge 1$ stored keys is equally likely to be sought, the mean is

$$
\frac1n \sum_{i=1}^{n}\left(1 + \frac{i-1}{m}\right) = 1 + \frac{n-1}{2m} < 1 + \frac{\alpha}{2} .
$$

Adding the constant cost of computing $h$, both searches take $\Theta(1+\alpha)$ expected time. If $m$ is kept at least proportional to $n$, then $\alpha$ is bounded and the expected time is constant.

In the example $\alpha = 5/7$, and the formula predicts $1 + 4/14 \approx 1.29$ comparisons per successful search. The actual lists need $1, 2, 3$ and $1, 2$ comparisons, a mean of $9/5 = 1.8$. Nothing is wrong: the prediction averages over random hash values, and these five keys were chosen to collide.

## Expected cost of open addressing

Imagine an ideal rule in which each key tries the slots in a uniformly random order. An unsuccessful search in a table with $n < m$ keys makes more than $i$ probes when the first $i$ slots are all full. That has probability

$$
\frac nm \cdot \frac{n-1}{m-1} \cdots \frac{n-i+1}{m-i+1} \le \alpha^i ,
$$

because for $n \le m$ each fraction is at most $n/m$. The expected number of probes is the sum of these probabilities over $i \ge 0$, so it is at most $1 + \alpha + \alpha^2 + \dots = 1/(1-\alpha)$.

Linear probing does worse, because full slots merge into runs, and a long run is more likely to be hit and to grow. A classical result of Knuth, quoted here without proof, gives about $\frac12\left(1 + 1/(1-\alpha)^2\right)$ probes for an unsuccessful search in a large table with random hash values.

| $\alpha$ | chaining, keys compared | random order, bound on probes | linear probing, probes |
|---|---|---|---|
| 0.5 | 0.5 | 2 | 2.5 |
| 0.75 | 0.75 | 4 | 8.5 |
| 0.9 | 0.9 | 10 | 50.5 |

Open addressing therefore needs a load factor well below 1. Its advantage is that no lists are stored and that neighbouring slots are often in the same block of memory, so probes in a short run are cheap.

## Growing and deleting

When $\alpha$ passes a chosen limit, the table moves to a larger array, usually twice as long, as in [dynamic arrays](dynamic-arrays.md). The keys cannot simply be copied to the same indices, because $h$ depends on $m$: with 14 slots, 22 belongs in slot 8 instead of 1. Every key is inserted again. The expected cost of this is $\Theta(n)$, and by the doubling argument it adds only a constant expected amortised cost per insertion.

```python
class ChainedTable:
    def __init__(self, m=7, limit=1.0):
        self.slots, self.n, self.limit = [[] for _ in range(m)], 0, limit

    def _chain(self, key):
        return self.slots[hash(key) % len(self.slots)]

    def get(self, key, default=None):
        for k, v in self._chain(key):
            if k == key:
                return v
        return default

    def put(self, key, value):
        chain = self._chain(key)
        for i, (k, _) in enumerate(chain):
            if k == key:
                chain[i] = (key, value)
                return
        chain.append((key, value))
        self.n += 1
        if self.n > self.limit * len(self.slots):
            pairs = [p for c in self.slots for p in c]
            self.slots, self.n = [[] for _ in range(2 * len(self.slots))], 0
            for k, v in pairs:
                self.put(k, v)

t = ChainedTable()
for k in [15, 22, 40, 8, 33, 3, 4, 12]:
    t.put(k, k * k)
print(len(t.slots), t.n, t.get(22), t.get(29))
```

```output
14 8 484 None
```

Deletion with chaining removes a node from a list. With linear probing, just emptying the slot is wrong. If 22 is erased from slot 2 of table (b), a search for 8 looks at slot 1, then at the empty slot 2, and reports that 8 is absent although it sits in slot 3. One remedy is to leave a marker, called a tombstone, which searches pass over. An insertion may reuse it, but only after the search has gone on to an empty slot and shown that the key is not stored further along. Markers lengthen searches as full slots do, so they count towards the load until the table is rebuilt.

## Common mistakes

**Dropping the word "expected".** Constant time is an average under an assumption on the hash values. The worst case is linear. An attacker who knows $h$ can supply colliding keys on purpose. A defence is to draw $h$ at random from a family in which any two fixed distinct keys collide with probability at most $1/m$ (**universal hashing**); the averages computed above for chaining then hold as upper bounds for every set of keys, provided the keys are chosen without knowledge of the draw.

**Choosing $m$ without looking at the keys.** With $h(k) = k \bmod m$ and $m = 100$, keys that are all multiples of 20 use only the slots 0, 20, 40, 60 and 80. A prime $m$ avoids most patterns of this kind.

**Changing a key after insertion.** If the key's contents change, so in general does its hash value, and the entry is then looked for in the wrong slot. This is why Python refuses lists as dictionary keys.

**Expecting order.** A hash table answers "is this key present?" but gives no help with "which is the next larger key?". Without any other structure, such a question needs a scan of the whole table.

## Where this leads

Search trees keep keys in order and answer range questions, at logarithmic instead of expected constant cost. Bloom filters use several hash functions to store a set approximately in little memory. Consistent hashing deals with a table spread over many servers, where moving almost every key at each change of $m$ would be too expensive.
