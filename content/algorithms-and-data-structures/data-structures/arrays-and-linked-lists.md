---
id: algorithms-and-data-structures/data-structures/arrays-and-linked-lists
title: Arrays and linked lists
summary: The two basic ways to store a sequence, contiguous or chained, and what each makes cheap or expensive.
prerequisites: [algorithms-and-data-structures/foundations/analysis-of-algorithms]
tags: [data-structures, arrays, linked-lists]
aliases: [array e liste concatenate, vettori e liste collegate, liste concatenate]
references:
  - title: "Linked list"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linked_list
    license: CC-BY-SA-4.0
    note: Checked the costs of indexing, insertion and deletion, doubly linked lists, sentinels and locality compared with arrays.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Books can be kept in order in two ways. They can stand side by side on a shelf, where the hundredth book is found by measuring from the left, but a new book in the middle pushes all the later ones along. Or they can lie anywhere in the house, each with a slip saying where the next one is. Then a new book needs only two slips written, its own and that of the book before it, but reaching the hundredth means following ninety-nine slips. These are the array and the linked list, and most other data structures are built from one, the other, or both.

## Arrays: position by arithmetic

Memory is a long row of numbered cells, usually one byte each. The number of a cell is its **address**. An **array** stores $n$ elements of equal size $s$ (in bytes) one after the other, starting at a base address $b$. With indices from 0, element $i$ begins at

$$
\text{address}(i) = b + i\,s, \qquad 0 \le i < n .
$$

An array of 4-byte integers at address 1000 has element 0 at 1000 and element 5 at $1000 + 5\cdot 4 = 1020$. Finding the address takes one multiplication and one addition, whatever $i$ and $n$ are, so reading or writing the element at a given index takes $\Theta(1)$ time. This is called **random access**. It depends on two conditions: the elements are contiguous, and they all have the same size. When a language offers arrays of objects of different sizes, the array typically stores their addresses, which do have equal size.

Contiguity is paid for when the sequence changes in the middle. To insert at index $i$ in an array holding $n$ elements, with a free cell after the last one, the elements $i, i+1, \dots, n-1$ must each move one place to the right: $n - i$ moves. This is 0 at the end and $n$ at the front. If the $n+1$ possible positions are equally likely, the mean is

$$
\frac{0 + 1 + \dots + n}{n+1} = \frac{n(n+1)/2}{n+1} = \frac n2 ,
$$

so insertion is $\Theta(n)$ both in the worst case and on average. Deletion at index $i$ moves $n - 1 - i$ elements to the left, again $\Theta(n)$. If there is no free cell, a plain array cannot grow at all, because the memory after it may belong to something else. [Dynamic arrays](dynamic-arrays.md) solve this by moving to a larger block.

## Linked lists: position by following links

A **singly linked list** stores each element in a separate **node** with two fields: the value, and a link `next` holding the address of the following node. The last node holds a special value, written null or `None`. The list as a whole is known by the address of its first node, the **head**.

Nodes may lie anywhere in memory, so no formula gives the address of node $i$. It is reached by starting at the head and following $i$ links, which costs $\Theta(i)$, hence $\Theta(n)$ in the worst case.

In exchange, changing the sequence next to a node that we already hold is a matter of a few assignments:

```python
class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next

def insert_after(node, value):
    node.next = Node(value, node.next)

def delete_after(node):
    node.next = node.next.next

def values(head):
    out = []
    while head is not None:
        out.append(head.value)
        head = head.next
    return out

head = Node(12, Node(25, Node(40, Node(57))))
insert_after(head.next, 31)
print(values(head))
delete_after(head)
print(values(head))
```

```output
[12, 25, 31, 40, 57]
[12, 31, 40, 57]
```

Neither operation contains a loop, so both take $\Theta(1)$ time whatever the length of the list. Inserting before the first node is also $\Theta(1)$: create a node whose link is the old head, and make it the new head. (`delete_after` assumes that there is a node to delete.)

## Worked example: inserting 31

Take the sorted sequence 12, 25, 40, 57 and insert 31 between 25 and 40.

In the array version, stored from address 1000, the new element belongs at index 2. First 57 is copied from address 1012 to 1016, then 40 from 1008 to 1012, and finally 31 is written at 1008. That is $n - i = 4 - 2 = 2$ moves and one write. The order of the moves matters. Starting with 40 would overwrite 57 before it had been copied.

In the list version a new node is created in any free place, here at address 2080. Its link is set to 2112, the address of the node holding 40, and the link of the node holding 25 is changed from 2112 to 2080. That is two link assignments, and no element moves. If the list had a million elements after 40, there would still be two assignments, while the array would have to move them all.

![Inserting 31 in both structures. Top: in the array the values 40 and 57 move one cell to the right, shaded, to free address 1008. Bottom: in the linked list a node is created at address 2080 and only the link stored at the node of 25 changes, from 2112 to 2080. The numbers under the cells and nodes are memory addresses.](../../../figures/algorithms-and-data-structures/data-structures/array-and-list-insertion.svg)

The comparison is not complete until we ask how the position was found. In the list, reaching the node holding 25 meant walking from the head. If only the value 31 is given, the whole operation costs $\Theta(n)$ in the worst case for both structures. The list wins when the program is already at the right place, for example while it scans the sequence and edits it on the way.

## Variants of the linked list

**Tail pointer.** Keeping the address of the last node as well makes appending $\Theta(1)$, since the new node is attached without a walk. Removing the last node still costs $\Theta(n)$ in a singly linked list, because its predecessor must become the new last node and can be found only from the head.

**Doubly linked list.** Each node also stores the address of the previous one. A node can then be removed given only its own address, by joining its two neighbours, and the list can be traversed in both directions. The price is one more link per node, and more assignments per update.

**Sentinel.** A dummy node placed before the first element ensures that every real node has a predecessor. Insertion and deletion at the front then need no special code.

## Costs side by side

The table gives worst-case times for a sequence of $n$ elements, assuming that the array has a free cell for insertions.

| Operation | Array | Singly linked list |
|---|---|---|
| read element $i$ | $\Theta(1)$ | $\Theta(n)$ |
| insert or delete at the front | $\Theta(n)$ | $\Theta(1)$ |
| insert at the end | $\Theta(1)$ | $\Theta(1)$ with a tail pointer, otherwise $\Theta(n)$ |
| delete at the end | $\Theta(1)$ | $\Theta(n)$ |
| insert or delete after a known position | $\Theta(n)$ | $\Theta(1)$ |
| find a value, unsorted | $\Theta(n)$ | $\Theta(n)$ |

Constant factors also matter here. With 4-byte integers and 8-byte addresses, a node needs 12 bytes, usually padded to 16, against 4 bytes per element in the array. Moreover, processors fetch memory in blocks, commonly of 64 bytes. One block holds 16 consecutive integers of the array, so a scan causes about $n/16$ fetches, whereas nodes scattered in memory can cause up to one fetch each. Both scans are $\Theta(n)$, but the array is often several times faster. Shifting a short array can for the same reason be quicker than walking a list.

## Common mistakes

**Quoting "insertion in a list is $O(1)$" without its condition.** It holds at a known node. Finding the $i$-th node or a given value is a separate cost.

**Losing the rest of the list.** When inserting by hand, set the new node's link before changing the old one. In the other order, the address of the remaining nodes is overwritten and they become unreachable.

**Off-by-one indices.** An array of $n$ elements has indices 0 to $n-1$. The formula happily computes an address for $i = n$, but that cell is not part of the array. Some languages check for this; C does not.

**Expecting fast search in a sorted linked list.** Halving the range, as binary search does, needs the middle element in constant time. Arrays provide it and linked lists do not.

**Trusting names.** Python's `list` is an array of addresses that can grow, not a linked list. Inserting at its front takes time proportional to its length.

## Where this leads

[Stacks and queues](stacks-and-queues.md) restrict access to the ends of a sequence, and both structures can implement them efficiently. Hash tables combine an array with short chains, and trees generalise the linked node by giving it several links. In each case the choice is the one made here, between computing a position and following a link.
