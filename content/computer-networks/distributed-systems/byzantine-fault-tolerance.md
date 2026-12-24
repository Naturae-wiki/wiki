---
id: computer-networks/distributed-systems/byzantine-fault-tolerance
title: Byzantine fault tolerance
summary: Agreement when some participants may lie, and why more than two thirds must be honest when messages are unsigned or delays unknown.
prerequisites: [computer-networks/distributed-systems/consensus]
tags: [distributed-systems, fault-tolerance, consensus]
aliases: [tolleranza ai guasti bizantini, problema dei generali bizantini, Byzantine generals problem]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Beyond One Third Byzantine Failures
    author: Wang Cheng, Carole Delporte-Gallet, Hugues Fauconnier, Rachid Guerraoui, Anne-Marie Kermarrec
    url: https://arxiv.org/abs/1511.08232
    license: CC-BY-4.0
    note: 'Checked in the abstract and introduction: arbitrary faults, the agreement problem and the one-third bound, also with eventual synchrony; signed messages in a later section.'
---

Several divisions of an army surround a city, each under its own general. They can win only if all attack or all retreat, and they communicate by messenger. Some of the generals may be traitors, who tell one colleague "attack" and another "retreat". Can the loyal generals still agree?

The story stands for computers. In ordinary [consensus](consensus.md) a faulty machine stops, and silence is the worst it can do. A **Byzantine** fault is arbitrary behaviour: a machine sends wrong values because of a damaged memory or a programming error, or it has been taken over and lies on purpose, telling different things to different partners. A system that keeps its promises in spite of such machines is Byzantine fault tolerant.

## The problem

There are $n$ processes, of which at most $f$ are faulty. The others are called honest and follow the algorithm. Nobody knows in advance which are which. One process, the commander, has an order, 0 or 1, for the rest. We ask for:

- **Agreement**: all honest processes decide on the same order.
- **Validity**: if the commander is honest, they decide on the order it gave.

Nothing is required of the faulty ones, since nothing could be enforced. If the commander itself is faulty, any common decision will do.

At first assume that messages are *unsigned*: a receiver knows who sent a message directly, but when B reports "C told me 1" there is no proof. Assume also that messages arrive within a known time, so that silence can be noticed. We shall change both assumptions later.

## Three are not enough

Let the commander C have two lieutenants, L1 and L2, and let one of the three be a traitor. Suppose L1 hears "1" from C, while L2 reports that C told it 0. Either C is honest and L2 lies, in which case L1 must decide 1; or C has given different orders, and L1 must decide the same as L2, whoever is right. L1 cannot tell which. The question is whether more rounds of messages could help. They cannot.

**Theorem.** With unsigned messages, no deterministic algorithm solves the problem for $n = 3$ and $f = 1$.

Suppose there is one. Take two copies of each of the three programs and connect the six in a ring, C, L1, L2, C', L1', L2' and back to C. Every program has the neighbours that it expects: a commander has an L1 and an L2 on its sides, and so on. Give C the order 1 and C' the order 0. This ring is not an army with a traitor, only a thought experiment, but the programs run in it and decide something. Look at three pairs of neighbours.

![Ring of six programs, two copies of each. The pair C and L1 behaves as if L2 were a traitor, so L1 must decide 1. The pair L2 and C' behaves as if L1 were a traitor, so L2 must decide 0. The pair L1 and L2 behaves as if the commander were a traitor, so the two must agree, which is impossible.](../../../figures/computer-networks/distributed-systems/byzantine-ring.svg)

1. *C and L1.* A single traitor in the place of L2 could imitate the other four programs together, sending C and L1 exactly the messages they get in the ring. C is honest with order 1, so L1 decides 1.
2. *L2 and C'.* A traitor in the place of L1 could imitate the other four. The honest commander C' has order 0, so L2 decides 0.
3. *L1 and L2.* A traitor in the place of the commander could imitate the other four, showing C to L1 and C' to L2. Both lieutenants are honest, so they decide the same.

These are the same two programs in the same run, and they cannot decide 1 and 0 and also agree. The assumed algorithm does not exist.

**More processes.** If an algorithm worked for some $n \ge 3$ with $n \le 3f$, divide the $n$ processes into three non-empty groups of at most $f$ each, and let each of three generals simulate one group. One traitor then corresponds to at most $f$ faulty processes, which the algorithm tolerates, and we would have a solution for three. So $n \ge 3f+1$ is necessary: fewer than one third may be faulty.

## Four are enough for one traitor

With a commander C and three lieutenants, two rounds suffice:

1. C sends its order to each lieutenant.
2. Each lieutenant tells the other two what it received. Each then holds three values, its own and two reports, and decides on the majority. A missing message counts as 0.

**A lying lieutenant.** C orders 1 and L3 is the traitor, reporting 0 to L1 and L2.

| | from C | reports | majority |
|---|---|---|---|
| L1 | 1 | L2: 1, L3: 0 | 1 |
| L2 | 1 | L1: 1, L3: 0 | 1 |

Both honest lieutenants obey. In general, each of them holds the true order from C and from the other honest lieutenant, which is two votes out of three.

**A lying commander.** C sends 1 to L1 and L2, and 0 to L3. The lieutenants are honest and report correctly.

| | from C | reports | majority |
|---|---|---|---|
| L1 | 1 | L2: 1, L3: 0 | 1 |
| L2 | 1 | L1: 1, L3: 0 | 1 |
| L3 | 0 | L1: 1, L2: 1 | 1 |

All three hold the same three values, whatever C has sent, and so take the same decision. The cost is $3 + 3 \cdot 2 = 9$ messages. For larger $f$ the idea can be repeated, with reports about reports, but the number of messages in this simple form grows exponentially with $f$.

## What signatures change

If every order carries a digital signature that others can verify, a lieutenant can no longer invent an order of an honest commander. A commander who signs two different orders is exposed as soon as the lieutenants compare them. The proof with the ring breaks down, because a traitor cannot imitate the signature of an honest process.

With signatures *and* a known bound on delays, the problem can be solved for any number of traitors. For three generals it goes like this: each lieutenant forwards the signed order it received; whoever sees one order only obeys it, and whoever sees two different ones, or none, takes the default 0. If C is honest, a second order cannot be forged. If C lies, both lieutenants are honest and see the same orders.

## Unknown delays: one third again

On a real network silence proves nothing. A machine that does not answer may be faulty, or its message may be slow. An algorithm that must reach a decision without a known bound on delays cannot wait for more than $n - f$ answers. The limit $n \ge 3f+1$ then returns, even with signatures.

To see why, let $n = 3f$ and split the processes into groups A, B and F of size $f$. Each process now has a proposal of its own, and if all honest ones propose the same value, that value must be decided. A proposes 0, B proposes 1. F is faulty: it behaves towards A as if it were honest with proposal 0, and towards B as if it were honest with proposal 1. Messages between A and B are slow. A sees what it would see if B had crashed and all others proposed 0, so it must decide 0 without waiting for B. In the same way B decides 1. No signature was forged, because F signed only its own statements.

## Quorums that survive liars

The positive side is a count of votes. Let $n = 3f+1$, and let a decision need the votes of a **quorum** of $2f+1$ processes. That many honest processes exist, so liars cannot block a vote by staying silent. Two quorums together have $4f+2$ members among $3f+1$ processes, so they share at least

$$
(4f+2) - (3f+1) = f+1
$$

processes. At most $f$ of these are faulty, so at least one honest process is in both. An honest process votes for one value only, hence two different values cannot both get a quorum. With crashes, an overlap of one was enough, and majorities of $2f+1$ machines provided it. Here the overlap must contain more than $f$.

| faults $f$ | machines for crashes, $2f+1$ | machines for lies, $3f+1$ | quorum for lies, $2f+1$ |
|---|---|---|---|
| 1 | 3 | 4 | 3 |
| 2 | 5 | 7 | 5 |
| 3 | 7 | 10 | 7 |

Practical protocols for replicated services use this count. A leader proposes the next operation. In a first round the replicas tell each other what the leader proposed, and a quorum of equal reports shows that a lying leader cannot get another operation accepted at that position in the same term. In a second round they tell each other that they have seen such a quorum, so that the choice survives a change of leader. If every replica sends to every other, each round costs about $n^2$ messages. Like Raft, these protocols remain safe under any delay and make progress only when messages arrive in reasonable time.

## Common mistakes

**Counting copies of the same error.** The bound speaks of at most $f$ faulty machines. If all replicas run the same program with the same bug, all may fail together, and $3f+1$ does not help.

**Expecting truth.** The protocol makes honest machines agree on one operation. It does not check that a client's request is wise, or that a sensor is right.

**Forgetting who may join.** The count assumes a fixed list of members. If anybody can create a thousand identities, one liar can own most of the votes. Open systems such as cryptocurrencies therefore tie influence to something scarce, such as computing work or deposited money.

**Using it everywhere.** Inside one organisation, crash tolerance with checksums and authenticated messages is often considered sufficient, and it needs fewer machines and messages.
