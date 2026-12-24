---
id: programming-languages/language-concepts/garbage-collection
title: Garbage collection
summary: Reclaiming memory that a program can no longer reach, by counting references or by tracing from the roots, and what each method costs.
prerequisites: [operating-systems/memory-and-storage/memory-allocation, algorithms-and-data-structures/graph-algorithms/depth-first-search]
tags: [programming-languages, memory-management, garbage-collection]
aliases: [gestione automatica della memoria, raccolta dei rifiuti, garbage collector]
references:
  - title: "Structure and Interpretation of Computer Programs, section 5.3, Storage Allocation and Garbage Collection"
    author: Harold Abelson, Gerald Jay Sussman and Julie Sussman
    url: https://github.com/sarabander/sicp/blob/master/html/5_002e3.xhtml
    license: CC-BY-SA-4.0
    note: Checked reachability from the roots, copying between two halves with forwarding addresses, and the comparison with mark and sweep.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program that asks for memory on the heap must at some point give it back. In C the programmer decides when, and there are two ways to be wrong. Memory released too late, or never, is a leak. Memory released too early is worse: some pointer still refers to it, the [allocator](../../operating-systems/memory-and-storage/memory-allocation.md) hands it to someone else, and two parts of the program overwrite each other's data.

A garbage collector takes the decision away from the programmer. It finds the objects that the program can no longer use and frees them. It cannot know the future, so it uses a safe substitute for "no longer used": an object to which no chain of pointers leads from the variables of the program cannot be used again, whatever the program does next.

## Reachability

Regard the heap as a directed [graph](../../discrete-mathematics/graph-theory/graphs.md). Objects are vertices, and there is an edge from $x$ to $y$ if $x$ contains a pointer to $y$. The **roots** are the pointers the program holds outside the heap: global variables, the local variables of all active function calls, and processor registers. An object is **live**, in the sense of the collector, if some path of pointers leads to it from a root. The others are **garbage**.

In a language where programs cannot invent addresses, garbage stays garbage. To use an object the program must first obtain a pointer to it, and it can only copy pointers from places it can already reach. So freeing unreachable objects is safe.

The converse fails. An object may be reachable and never used again, for instance an entry forgotten in a global table. Deciding in general whether a program will still use an object is impossible, for the same reason as in the [halting problem](../../theory-of-computation/computability/halting-problem.md): the use may come after a computation of which we cannot tell whether it ends. Collectors keep such objects, and a program with a garbage collector can still leak memory.

## Reference counting

The first method stores in each object the number of pointers to it. When a pointer to $y$ is copied, the count of $y$ goes up by one; when a pointer is overwritten or disappears, it goes down. When a count reaches zero, nobody refers to the object. It is freed at once, and the counts of the objects it pointed to are lowered in turn, which may free them too.

Memory is recovered promptly and the work is spread through the execution. Against this, each copy of a pointer costs an update, and with several threads the update must be atomic, which is slower. Dropping the last pointer to a large structure can also set off a long chain of frees.

The serious defect is cycles. If $E$ points to $F$ and $F$ to $E$, each keeps the count of the other at one or more, even when nothing else in the program leads to them.

## Tracing: mark and sweep

The second method ignores garbage until memory runs short, then computes the live objects directly. In the **mark** phase it starts from the roots and follows pointers, as in [depth-first search](../../algorithms-and-data-structures/graph-algorithms/depth-first-search.md), setting a mark on each object it meets and not entering marked objects again. In the **sweep** phase it walks through the whole heap, frees every object without a mark, and clears the marks of the others.

The search visits exactly the vertices reachable from its starting points, so what is freed is garbage, all of it, cycles included. In its simple form, the program is stopped during the collection.

## Both methods on one heap

A heap has eight objects. Variables `p`, `q` and `s` point to A, E and H. The pointers inside the heap are A → B, A → C, B → D, C → D, E → F, F → E, F → G and H → G. The program then clears `q` and `s`.

![The heap after q and s are cleared, with the reference count of each object. Tracing from p marks A, B, C and D. Counting frees only H, since E and F support each other and F still points to G.](../../../figures/programming-languages/language-concepts/heap-reachability.svg)

```python
heap = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": [],
        "E": ["F"], "F": ["E", "G"], "G": [], "H": ["G"]}
roots = {"p": "A", "q": "E", "s": "H"}

count = {x: 0 for x in heap}
for y in [y for pointers in heap.values() for y in pointers] + list(roots.values()):
    count[y] += 1

freed = []
def drop(x):                                # one pointer to x disappears
    count[x] -= 1
    if count[x] == 0:
        freed.append(x)
        for y in heap[x]:
            drop(y)

def mark(roots):
    marked, stack = set(), list(roots.values())
    while stack:
        x = stack.pop()
        if x not in marked:
            marked.add(x)
            stack.extend(heap[x])
    return marked

print("counts ", count)
for name in ("q", "s"):
    drop(roots.pop(name))
print("counting frees", freed, "and leaves", {x: count[x] for x in "EFG"})
print("tracing frees ", sorted(set(heap) - mark(roots)))
```

```output
counts  {'A': 1, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 1, 'G': 2, 'H': 1}
counting frees ['H'] and leaves {'E': 1, 'F': 1, 'G': 1}
tracing frees  ['E', 'F', 'G', 'H']
```

By hand: clearing `q` lowers E from 2 to 1, and the pointer from F keeps it alive. Clearing `s` brings H to zero; freeing H lowers G from 2 to 1. Three objects are lost for good. Tracing reaches A, B, C and D from `p` and frees the other four. Python's standard implementation, CPython, combines the two ideas: it counts references and runs from time to time a search for unreachable cycles.

## Copying collectors

Mark and sweep leaves the live objects where they are, with holes between them, so allocation needs free lists and suffers fragmentation. A **copying** collector divides the heap into two halves and uses one at a time. When it is full, the live objects are copied next to one another into the other half, and the roles are exchanged. At the old place of each copied object it leaves the new address, so that pointers met later are redirected instead of causing a second copy; this also handles shared objects and cycles.

After a collection the free memory is one contiguous block, and allocating means advancing a pointer. Garbage is never touched. The price is that half of the memory stands empty, and that objects move, so the collector must know precisely which words are pointers in order to correct them.

## What a collection costs

Let $H$ be the size of the heap and $L$ that of the live objects. Tracing takes time proportional to $L$ and sweeping to $H$. A mark and sweep collection costs about $aL + bH$ and makes $H - L$ bytes available. A copying collection costs $cL$ and yields $H/2 - L$. Dividing cost by gain gives the collector's work for each byte the program allocates:

$$
\frac{aL + bH}{H - L} \qquad\text{and}\qquad \frac{cL}{H/2 - L} .
$$

As an illustration take $a = c = 1$, $b = 0.1$ and $L = 100$ MB. With $H = 400$ MB the values are $140/300 = 0.47$ and $100/100 = 1$. With $H = 1200$ MB they are $220/1100 = 0.2$ and $100/500 = 0.2$. With $H = 2000$ MB they are $300/1900 = 0.16$ and $100/900 = 0.11$. Copying wins when memory is plentiful. In both formulas a larger heap means less work per byte, although mark and sweep never falls below $b$. As $L$ approaches $H$, or $H/2$, the cost grows without bound: a program near its memory limit can spend most of its time collecting.

## Generations

In many programs most objects die young: temporary strings, intermediate results. A **generational** collector exploits this. New objects go to a small area, the nursery, which is collected often by copying. Since few objects there are alive, $L$ is small and the collection cheap. Objects that survive a few times are moved to an old area that is collected rarely.

To collect the nursery alone, the collector must also find pointers from old objects to new ones, without searching the old area. The compiler therefore adds to each assignment of a pointer into the heap a few instructions, the **write barrier**, that record when an old object receives a pointer to a new one. The recorded places serve as extra roots.

## Collecting while the program runs

Stopping a program while gigabytes are traced is unacceptable in a game or a server. **Incremental** and **concurrent** collectors trace in small steps, or in parallel with the program. The danger is that the graph changes meanwhile. Call an object *black* if it is marked and its pointers have been followed, *grey* if it is marked but not yet followed, and *white* if it has not been reached. Suppose the program stores in a black object the last pointer to a white one. The black object is not examined again, and the white one is freed while in use. A write barrier prevents this, for instance by turning the white object grey at each such assignment. Pauses become shorter, and the total work larger.

## Common mistakes

**Thinking that leaks are impossible.** Caches, lists of listeners and global tables keep objects reachable. The cure is to remove the entry, or to use a **weak reference**, which does not keep its target alive.

**Leaving other resources to the collector.** With tracing, an object may be reclaimed long after its last use, or never if the program ends first. Files, locks and connections should be closed explicitly.

**Judging it slow or fast without the heap size.** The formulas above show that the same collector can be cheap or ruinous, depending on $H/L$.

**Assuming that manual management costs nothing.** Allocation from free lists and each call to free take time too.

Some languages choose a third way. In Rust, rules of ownership in the [type system](type-systems.md) let the compiler determine where most objects can be freed, with no collector at run time.
