---
id: algorithms-and-data-structures/data-structures/stacks-and-queues
title: Stacks and queues
summary: Sequences with restricted access, last in first out or first in first out, and their implementations.
prerequisites: [algorithms-and-data-structures/data-structures/arrays-and-linked-lists]
tags: [data-structures, algorithms]
aliases: [pile e code, pila, coda]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction, Appendix A, Stacks"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/stacks.tex
    license: CC-BY-SA-3.0
    note: Checked the definition of push and pop, popping an empty stack as an error, and the stack of activation records with its stack pointer.
  - title: "Minimum stack / Minimum queue"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/stack_queue_modification.md
    license: CC-BY-SA-4.0
    note: Checked the queue made of two stacks and the count of three stack operations per element.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An array lets you reach any element at any time. Many algorithms need much less: they only ever want the element that arrived most recently, or the one that has been waiting longest. A stack is like a pile of plates, where you add and take plates at the top. A queue is like a line at a counter, where newcomers join at the back and service happens at the front. Giving up access to the other elements brings two benefits. Every operation can be made to run in constant time, and the restriction itself guarantees the order in which things come out, which is often exactly the property an algorithm depends on.

## The two disciplines

A **stack** is a sequence with two operations that change it. `push(x)` adds $x$; `pop()` removes and returns the element that was pushed most recently among those still present. That element is the **top**. The rule is called *last in, first out*, or LIFO.

A **queue** also has two. `enqueue(x)` adds $x$ at the back; `dequeue()` removes and returns the element at the front, which is the one that has been present longest. The rule is *first in, first out*, or FIFO.

Both usually come with a test for emptiness and a way to look at the next element without removing it. Taking from an empty stack or queue is an error (*underflow*), and adding to one whose storage is fixed and full is an *overflow*.

The two can be told apart by what they do to a sequence. Insert $1, 2, 3$ and then remove three times: the stack returns $3, 2, 1$ and the queue returns $1, 2, 3$. If all the insertions come before all the removals, a stack reverses the order and a queue preserves it. When insertions and removals are interleaved, the queue still returns elements in order of arrival, but a stack need not give the full reversal: push 1, pop, push 2, pop returns $1, 2$.

These definitions say what the operations do, not how. A description of this kind is called an *abstract data type*, and each may have several implementations.

## A stack at work: matching brackets

Is `([]{})` correctly bracketed? Each closing bracket must match the latest opening bracket that is still open. "Latest still open" is the LIFO rule, so a stack is the natural tool. Push every opening bracket. At a closing bracket, pop and check that the two are of the same kind. At the end the stack must be empty.

```python
def balanced(text):
    partner = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in partner:
            if not stack or stack.pop() != partner[ch]:
                return False
    return not stack

for t in ["([]{})", "([)]", "(()", "())"]:
    print(t, balanced(t))
```

```output
([]{}) True
([)] False
(() False
()) False
```

The three failures exercise the three checks. In `([)]` the bracket popped is of the wrong kind, in `(()` something is left at the end, and in `())` the stack is empty when a partner is needed. Leaving out the emptiness test before the pop is the usual bug. Panel (a) of the figure follows the first string.

![Panel (a): the stack after each character of the string of brackets; every closing bracket removes the top element. Panel (b): a ring buffer of five slots; the front moves right as elements leave, and new elements wrap round to the slots freed at the left.](../../../figures/algorithms-and-data-structures/data-structures/stack-and-ring-buffer.svg)

The same mechanism runs function calls. When a function is called, the machine pushes a record with its local variables and the place to return to; when it returns, that record is popped. The function called last finishes first, so the records obey LIFO. This is the *call stack* that makes [recursion](../foundations/recursion.md) possible.

## Implementing a stack

With an array, keep the elements in slots $0$ to $n-1$ and the top at slot $n-1$. A push writes slot $n$ and increments $n$; a pop decrements $n$. No other element moves, so both take constant time. With a fixed array the stack can overflow. With a [dynamic array](dynamic-arrays.md) it cannot until memory runs out, and a push costs constant time amortised over a sequence. In Python an ordinary list with `append` and `pop` is a stack.

With a singly linked list, put the top at the *head*. Pushing links a new node in front, popping unlinks the first node, and both are constant in the worst case, at the price of one pointer per element. Placing the top at the tail would be a mistake: removing the last node requires its predecessor, and finding that means walking the whole list.

## Implementing a queue with a ring buffer

A queue is less convenient in an array, because it works at both ends. If the front always stays in slot 0, each dequeue must shift all remaining elements by one place, which costs $\Theta(n)$. If instead the front is allowed to move right, nothing is shifted, but the occupied region drifts towards the end of the array and leaves unused slots behind it.

The solution is to treat the array as a circle, so that slot $0$ follows slot $c-1$, where $c$ is the capacity. Store the index $h$ of the front (the *head*) and the number $n$ of elements. The element $k$ places behind the front is in slot $(h + k) \bmod c$, for $0 \le k < n$. Then:

- `enqueue(x)`, allowed if $n < c$: write $x$ in slot $(h + n) \bmod c$ and increase $n$ by one.
- `dequeue()`, allowed if $n > 0$: read slot $h$, replace $h$ by $(h + 1) \bmod c$ and decrease $n$ by one.

Each does a fixed number of steps, so both are constant in the worst case.

Work through panel (b), with $c = 5$. After A, B, C and D are enqueued, $h = 0$ and $n = 4$. Three dequeues return A, B and C, leaving $h = 3$ and $n = 1$. Now E goes to slot $(3+1) \bmod 5 = 4$ and F to slot $(3+2) \bmod 5 = 0$: the queue has wrapped round. G and H fill slots 1 and 2, giving $n = 5$. The next two dequeues return D from slot 3 and E from slot 4, and the head becomes $(4+1) \bmod 5 = 0$. The elements came out in order of arrival although the array holds them out of order.

A common variant stores the head and the index of the next free slot instead of the count. The two indices are equal both when the queue is empty and when it is full, so that version must keep an extra flag or leave one slot always unused. If a growing queue is wanted, a full buffer is copied to a larger one as in a dynamic array, but starting from the head, not from slot 0.

With a linked list, enqueue at the tail and dequeue at the head, keeping pointers to both. The opposite choice would again require the predecessor of the last node.

## A queue made of two stacks

Two reversals restore the original order, which suggests building a queue from stacks. Enqueue by pushing on a stack *In*. To dequeue, pop from a stack *Out*; if *Out* is empty, first move all the elements of *In* to it one by one, which reverses them, so the oldest ends on top. Moving only when *Out* is empty is essential, since otherwise newer elements would land on top of older ones.

A single dequeue may move many elements. Yet each element is pushed on *In* once, moved once (one pop and one push) and finally popped from *Out*, so $n$ operations starting from an empty queue cause at most $4n$ pushes and pops. The amortised cost is constant.

## Common mistakes

In Python, `list.pop(0)` returns the right element for a queue but shifts all the others, so emptying a queue of $n$ elements this way takes $\Theta(n^2)$ time. The standard `collections.deque` adds and removes at either end in constant time, and so serves as a stack or a queue.

Another confusion is between a queue and a *priority queue*, in which the element that leaves is the one with the smallest (or, by another convention, the largest) key, whatever its time of arrival. That needs a different structure, the heap.

## Where they are used

The choice of discipline can decide the behaviour of an algorithm. If a graph search keeps the vertices still to be explored in a queue, it proceeds in layers of increasing distance and becomes breadth-first search; with a stack it follows one path as deep as it can, in the manner of depth-first search. In the theory of computation, adding an unbounded stack to a [finite automaton](../../theory-of-computation/automata-and-languages/finite-automata.md) gives the pushdown automaton, which can recognise nested brackets where the finite automaton cannot. Queues appear wherever a producer and a consumer work at varying speeds: packets waiting in a router, or characters passing through a pipe between two programs.
