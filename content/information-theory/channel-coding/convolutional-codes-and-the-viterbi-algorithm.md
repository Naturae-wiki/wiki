---
id: information-theory/channel-coding/convolutional-codes-and-the-viterbi-algorithm
title: Convolutional codes and the Viterbi algorithm
summary: Codes with memory and the dynamic programming that finds the most likely message.
prerequisites: [information-theory/channel-coding/linear-codes-and-hamming-codes, algorithms-and-data-structures/design-techniques/dynamic-programming, computer-architecture/digital-logic/finite-state-machines]
tags: [channel-coding, error-correction, dynamic-programming]
aliases: [codici convoluzionali, algoritmo di Viterbi, Viterbi decoder]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Quantum Approximation Optimization Algorithm for the Trellis based Viterbi Decoding of Classical Error Correcting Codes
    author: Mainak Bhattacharyya, Ankur Raina
    url: https://arxiv.org/abs/2304.02292
    license: CC-BY-4.0
    note: 'Background on Viterbi decoding: trellis of encoder states, paths as codewords, Hamming path metric, shortest path as most likely codeword, errors corrected from distance.'
---

A block code cuts the message into pieces and protects each piece on its own. A convolutional code has no pieces: the message flows through a small machine with a memory of a few bits, and every output depends on the current bit and on the ones just before it. The protection of neighbouring bits overlaps. The encoder is very simple. The decoder looks harder, since a message of $n$ bits has $2^n$ possible versions to compare with what was received. The Viterbi algorithm finds the best one in time proportional to $n$, because the machine can only be in a few states and only the best way of reaching each state matters.

## The encoder

The standard small example keeps the two previous message bits, $s_1$ (the latest) and $s_2$. For each new bit $u$ it sends two bits:

$$
v_1 = u\oplus s_1\oplus s_2,\qquad v_2 = u\oplus s_2
$$

Then $s_1$ moves to $s_2$ and $u$ takes the place of $s_1$. The coefficients of $(u,s_1,s_2)$ are $111$ and $101$, which read as octal digits are $7$ and $5$, so this is called the $(7,5)$ code. Its **constraint length** is $K=3$, the number of message bits that influence an output (some authors use the word for the memory, here $2$). The **rate** is $\tfrac12$: one message bit for two transmitted bits.

The encoder is a [finite state machine](../../computer-architecture/digital-logic/finite-state-machines.md) with $2^{K-1}=4$ states, written $s_1s_2$. It starts in $00$. After the message, two extra zeros, the **tail**, bring it back to $00$, so the receiver knows both ends of the path.

Encode the message $1011$ with its tail:

| input $u$ | state before | output | state after |
|---|---|---|---|
| 1 | 00 | 11 | 10 |
| 0 | 10 | 10 | 01 |
| 1 | 01 | 00 | 10 |
| 1 | 10 | 01 | 11 |
| 0 | 11 | 01 | 01 |
| 0 | 01 | 11 | 00 |

The transmitted word is $11\,10\,00\,01\,01\,11$. With the tail, $4$ message bits cost $12$ transmitted bits, so the true rate is $\tfrac13$. For a message of $1000$ bits it is $1000/2004$, and the tail hardly matters.

## How many errors it corrects

All operations are sums modulo 2, so the code is [linear](linear-codes-and-hamming-codes.md): the sum of two codewords is a codeword, and the smallest distance between codewords equals the smallest weight, or number of ones, of a non-zero codeword. For a convolutional code this is called the **free distance**.

For the $(7,5)$ code it is $5$. A non-zero codeword leaves state $00$ at some point, which outputs $11$, of weight $2$. It must return to $00$ at the end, and the only way back is from $01$ with input $0$, which outputs $11$ again. Between the two, the path is in state $10$, and both exits from there have weight $1$: output $10$ towards $01$, and output $01$ towards $11$. The total is at least $2+1+2=5$. The message $100$ reaches this value with the codeword $11\,10\,11$.

Distance $5$ means that a decoder that picks the nearest codeword corrects any two errors in the word. In a long message it can usually correct many more, if they are spread out, because what matters is how errors are concentrated along competing paths.

## The Viterbi algorithm

Suppose the channel flips each bit independently with probability $p<\tfrac12$. A codeword at distance $d$ from a received word of $m$ bits produces it with probability $p^d(1-p)^{m-d}$. This decreases as $d$ grows, so the most likely codeword is the nearest one in Hamming distance.

Draw the states in a column for each time, with an arrow for each possible transition, labelled by its output. This picture is the **trellis**, and codewords are its paths from the first $00$ to the last. Give each arrow a cost, the number of positions where its output differs from the two received bits. We want the cheapest path.

Let $D_t(s)$ be the cost of the cheapest path that is in state $s$ at time $t$. The last arrow of such a path comes from some state $r$ with a transition to $s$, so

$$
D_t(s)=\min_{r\to s}\big[D_{t-1}(r)+\text{cost}_t(r\to s)\big]
$$

with $D_0(00)=0$ and other starting states excluded. This is correct because the cost of the future depends on the past only through the state. If a cheapest path to $s$ passed through $r$ without using a cheapest path to $r$, exchanging its first part for the cheaper one would improve it, a contradiction. It is therefore safe to keep one **survivor** per state and forget the other paths. At the end, following the stored choices backwards from $00$ gives the message.

This is [dynamic programming](../../algorithms-and-data-structures/design-techniques/dynamic-programming.md) on a graph with layers. Each step examines two arrows into each of $2^{K-1}$ states, so the work is proportional to $n\,2^K$ instead of $2^n$: linear in the message length and exponential in the constraint length.

## Worked example with two errors

Let the third and the eighth bit of the word above be flipped. The receiver sees $11\,00\,00\,00\,01\,11$.

![Viterbi decoding of the received word. The number in each circle is the smallest distance from the received bits to any path reaching that state. Solid arrows are survivors, dashed arrows were discarded, and the thick path is the decoded one, with its outputs and input bits written below.](../../../figures/information-theory/channel-coding/viterbi-trellis.svg)

After the first pair, state $10$ has cost $0$ and state $00$ has cost $2$. At time $3$, state $10$ can be entered from $00$ at cost $2+2=4$ or from $01$ at cost $1+0=1$; the second survives. After four steps the costs of $00$, $10$, $01$ and $11$ are all $2$: the decoder cannot yet tell them apart. The tail decides. The final cost is $2$, the number of errors, and the path spells $1011\,00$. The rival arriving at the last state from $00$ had cost $5$.

The program runs the same algorithm. It carries each survivor's message along, which is simpler than storing backward pointers.

```python
from itertools import combinations, product

def encode(message):
    s1 = s2 = 0
    out = []
    for u in message + [0, 0]:
        out += [u ^ s1 ^ s2, u ^ s2]
        s1, s2 = u, s1
    return out

def viterbi(received):
    best = {(0, 0): (0, [])}                    # state: (cost, message)
    for t in range(0, len(received), 2):
        new = {}
        for (s1, s2), (cost, bits) in best.items():
            for u in (0, 1):
                c = cost + ((u ^ s1 ^ s2) != received[t]) + ((u ^ s2) != received[t + 1])
                if (u, s1) not in new or c < new[u, s1][0]:
                    new[u, s1] = (c, bits + [u])
        best = new
    cost, bits = best[0, 0]
    return cost, bits[:-2]

print(viterbi([1,1, 0,0, 0,0, 0,0, 0,1, 1,1]))
wrong = tests = 0
for m in product([0, 1], repeat=4):
    word = encode(list(m))
    for i, j in combinations(range(12), 2):
        r = word[:]
        r[i] ^= 1; r[j] ^= 1
        tests += 1
        wrong += viterbi(r)[1] != list(m)
print(tests, "double errors,", wrong, "decoded wrongly")
```

```output
(2, [1, 0, 1, 1])
1056 double errors, 0 decoded wrongly
```

Three errors can defeat the decoder. If $100$ is sent and three of the five ones of $11\,10\,11$ are flipped, the received word is at distance $2$ from the codeword of zeros, which is then chosen.

## Soft decisions

A receiver measures a voltage, and a value just above the threshold is less trustworthy than one far above it. Converting to bits first discards this. The algorithm does not require it: with Gaussian noise the most likely codeword is the one with the smallest sum of squared differences between received and expected voltages, which is again a sum of costs over the arrows. Replacing the cost function is the only change. By the data processing inequality the hard bits can never tell more about the message than the voltages do.

## Common mistakes

- **Choosing the cheapest arrow at each step.** That is a greedy method. In the example three states share the lowest cost at time $4$ with the right one, and a local choice may take the wrong path.
- **Expecting the decoder to signal failure.** It always returns some codeword. A separate check, such as a [cyclic redundancy check](cyclic-redundancy-check.md), is needed to detect a wrong result.
- **Forgetting bursts.** Several errors close together overwhelm the short memory. Systems often shuffle the order of transmitted bits, so that a burst is spread out after the order is restored.
- **Choosing coefficients at random.** With outputs $u\oplus s_1$ and $u\oplus s_2$, an endless message of ones produces only three ones, all near the start. Three channel errors could then turn it into the word for zeros and cause unlimited message errors. Such a code is called **catastrophic**.

## Connections

The same recursion finds the most likely sequence of hidden states in a hidden Markov model, with logarithms of probabilities as costs. Increasing $K$, with well-chosen coefficients, gives greater free distance and doubles the work for each extra bit, so other constructions are used to approach [channel capacity](channel-capacity.md), such as turbo codes, which combine simple convolutional codes and pass soft information between their decoders.
