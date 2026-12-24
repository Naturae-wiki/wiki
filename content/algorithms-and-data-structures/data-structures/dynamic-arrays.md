---
id: algorithms-and-data-structures/data-structures/dynamic-arrays
title: Dynamic arrays
summary: Arrays that grow by copying into larger storage, so that appending costs constant time on average over a sequence.
prerequisites: [algorithms-and-data-structures/data-structures/arrays-and-linked-lists]
tags: [data-structures, algorithms]
aliases: [array dinamici, vettori dinamici, resizable arrays]
references:
  - title: "Dynamic array"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dynamic_array
    license: CC-BY-SA-4.0
    note: Checked the average cost for a general growth factor, the growth factors of real libraries, the shrinking threshold and the cost table.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An array is fast to index because its elements sit side by side in one block of memory, but the block has a fixed length that must be chosen before the data arrives. A dynamic array removes that restriction without giving up the block. It reserves more slots than it needs, fills the spare ones as elements are appended, and when none is left it moves everything to a larger block. A single move is slow. The point of the design is that moves can be made so rare that, spread over all the appends, each append pays only a constant share. Python's `list`, C++'s `std::vector` and Java's `ArrayList` work this way.

## Size, capacity and the append operation

A dynamic array stores three things: a reference to a block of memory, the **capacity** $c$ (how many slots the block has) and the **size** $n$ (how many of them hold elements), with $0 \le n \le c$. The elements occupy slots $0$ to $n-1$, and the remaining $c-n$ slots are spare. Reading or writing element $i$ is an ordinary array access, so it takes constant time, exactly as for the fixed arrays in [arrays and linked lists](arrays-and-linked-lists.md).

To append when $n < c$, write the new element in slot $n$ and add one to $n$. To append when $n = c$, first allocate a new block of capacity $2c$, copy the $n$ elements across, release the old block, and then write as before. The block generally cannot just be extended where it is, because the memory right after it may already belong to something else.

```python
class DynamicArray:
    def __init__(self):
        self.block, self.size, self.copies = [None], 0, 0   # capacity 1

    def _move_to(self, capacity):
        new = [None] * capacity
        for i in range(self.size):
            new[i] = self.block[i]
            self.copies += 1
        self.block = new

    def append(self, x):
        if self.size == len(self.block):
            self._move_to(2 * len(self.block))
        self.block[self.size] = x
        self.size += 1

a = DynamicArray()
for k in range(17):
    a.append(k)
print(a.size, len(a.block), a.copies)
```

```output
17 32 31
```

The Python list called `block` is used here only as a stand-in for raw memory of fixed length.

![Panel (a) shows one resize: four elements are copied to a block of eight slots before the fifth is written. Panel (b) counts the elements written by each of 17 appends: most write one, and the red bars, at appends 2, 3, 5, 9 and 17, include the copying of the whole array.](../../../figures/algorithms-and-data-structures/data-structures/dynamic-array-growth.svg)

## Why doubling gives constant cost per append

Start from capacity 1 and append $n \ge 1$ elements. Copies happen when the size has reached $1, 2, 4, 8, \dots$, and each time the number of copied elements equals the old capacity. If the last block that had to be abandoned had capacity $2^k$, then it was full and one more element was appended, so $2^k < n$. The total number of copies is

$$
1 + 2 + 4 + \dots + 2^k = 2^{k+1} - 1 < 2n .
$$

Adding the $n$ writes of the new elements themselves, a sequence of $n$ appends writes fewer than $3n$ elements. If allocating a block takes constant time, or time at most proportional to its length, the whole sequence takes $\Theta(n)$ time. Dividing by $n$ gives the **amortised** cost of one append, which is $\Theta(1)$.

Check it on the figure. For $n = 17$ the copies are $1 + 2 + 4 + 8 + 16 = 31$, as the program printed, and the writes are $31 + 17 = 48$, or about $2.82$ per append, just under the bound of 3. This is an unfavourable moment, right after a resize. At $n = 16$ the total is only $15 + 16 = 31$, about $1.94$ per append.

The word *amortised* needs care. No probability is involved and no assumption is made about the input: the bound $3n$ holds for every sequence of $n$ appends that starts from an empty array. It does not say that every append is cheap. The one that triggers a resize costs $\Theta(n)$, which matters in programs that must respond within a fixed time.

## Other growth rules

**Growing by a constant amount fails.** Suppose the capacity starts at $k$ and increases by $k$ slots each time. After $m$ resizes the copies add up to

$$
k + 2k + \dots + mk = \frac{k\,m(m+1)}{2},
$$

and since $m$ is about $n/k$, this is about $n^2/(2k)$. The cost per append is about $n/(2k)$, which grows with $n$ however large the fixed $k$ is. For example, with $k = 10$ and $n = 1000$ there are $m = 99$ resizes and $10 \cdot 99 \cdot 100 / 2 = 49\,500$ copies. Doubling from capacity 1 makes $1 + 2 + \dots + 512 = 1023$.

**Any constant factor works.** Let the capacity be multiplied by $a > 1$ (rounding aside). If the last copy moved $c < n$ elements, the previous one moved $c/a$, the one before $c/a^2$, and so on, so the copies total less than

$$
c\left(1 + \frac1a + \frac1{a^2} + \dots\right) = \frac{a}{a-1}\,c < \frac{a}{a-1}\,n .
$$

For $a = 2$ this is $2n$, in agreement with the previous section; for $a = 1.5$ it is $3n$. A smaller factor copies more but wastes less. With appends only, the block just after a resize has about $a$ times as many slots as elements, so up to a fraction $1 - 1/a$ of it is empty: a half for $a = 2$, a third for $a = 1.5$. During the copy both blocks exist at once, which raises the temporary peak to about $(1 + a)n$ slots.

Real libraries choose differently. Java's `ArrayList` uses 1.5, Rust's `Vec` and the usual GNU C++ library use 2, and Python's `list` uses about 1.125, which saves memory at the price of more frequent moves.

## Removing elements and shrinking

Removing the last element only decreases $n$. If the block never shrinks, however, an array that was once large keeps its memory for ever. The tempting rule "halve the block as soon as it is half full" is a trap. Take capacity 8 with 8 elements. An append moves 8 elements to a block of 16; a removal brings the size back to 8, which is half of 16, so 8 elements move back to a block of 8. Alternating the two operations copies 8 elements every time, and with $n$ in place of 8 each operation costs $\Theta(n)$.

The remedy is a gap between the two thresholds: double when full, but halve only when the size falls to a quarter of the capacity. Both kinds of resize then leave a new block of capacity $C$ exactly half full, not counting an element about to be appended. From size $C/2$, the next growth requires at least $C/2$ appends first and copies $C$ elements, while the next shrink requires at least $C/4$ removals and copies $C/4$. Either way the copies are at most twice the number of operations since the previous resize, so the amortised cost stays constant for any mixture of appends and removals at the end. The unused space is bounded too, since the capacity is always less than or equal to about four times the size, apart from very small arrays.

## Costs compared

| Operation | Dynamic array | Singly linked list with tail pointer |
|---|---|---|
| read or write element $i$ | $\Theta(1)$ | $\Theta(n)$ in the worst case |
| append at the end | $\Theta(1)$ amortised, $\Theta(n)$ worst case | $\Theta(1)$ |
| remove the last element | $\Theta(1)$ amortised | $\Theta(n)$ |
| insert or remove at the front | $\Theta(n)$ | $\Theta(1)$ |

Insertion at position $i$ shifts the $n - i$ elements after it one place to the right, so it is linear unless $i$ is close to the end. Spare capacity does nothing to help with that.

## Common mistakes

Appending is often described as taking constant time, full stop. The correct statement is amortised constant time, with an occasional linear step. The opposite mistake is to call it linear "because of the copy", ignoring how rarely the copy happens.

A second mistake is to keep the address of an element across an append. After a move the old block has been released, so in C or C++ a saved pointer into it is invalid. An index stays correct, because positions do not change when the block moves.

A third is to build an array by repeatedly creating a new one that is one element longer, for example with `b = b + [x]` in a Python loop. That is growth by a constant with $k = 1$, and the total work is quadratic.

If the final size is known in advance, reserving that capacity at the start avoids all the copies.

## Where this leads

Dynamic arrays are the usual storage behind [stacks](stacks-and-queues.md), and a hash table grows by the same rule when it becomes too full. The counting argument used here is the simplest case of amortised analysis, which has its own page with more flexible methods for structures where the expensive steps are harder to add up directly.
