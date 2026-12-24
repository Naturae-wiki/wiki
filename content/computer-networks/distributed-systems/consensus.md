---
id: computer-networks/distributed-systems/consensus
title: Consensus
summary: Making machines that may fail agree on one value, the majority idea, Raft and Paxos, and what is impossible.
prerequisites: [computer-networks/distributed-systems/logical-clocks]
tags: [distributed-systems, fault-tolerance, replication]
aliases: [consenso distribuito, algoritmo Raft, algoritmo Paxos]
references:
  - title: "Consensus (computer science)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Consensus_(computer_science)
    license: CC-BY-SA-4.0
    note: Checked the three properties, the Fischer-Lynch-Paterson theorem and its assumptions, the bound for Byzantine failures and the role of Paxos and Raft.
  - title: "Raft (algorithm)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Raft_(algorithm)
    license: CC-BY-SA-4.0
    note: Checked one vote per term, election by majority, the comparison of logs in voting, log matching, commitment and random time-outs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A bank keeps an account on one machine, and the machine breaks. So it keeps five copies, and now a different problem appears: if deposits and withdrawals reach the copies in different orders, or reach only some of them, the copies disagree. What the five machines need is a way to agree on *the* next operation, once and for all, even while some of them are down and messages are late. That is the consensus problem.

[Logical clocks](logical-clocks.md) can already put events in a total order that everyone computes alike, but a machine must hear from *all* the others before it can be sure that nothing earlier is still on its way. One crashed machine blocks everybody. Consensus is agreement that does not wait for everybody.

## The problem, stated precisely

There are $n$ processes connected by messages. Each may propose a value, and each may *decide* on a value, once and irrevocably. At most $f$ of them **crash**, which means that they stop; until then they follow the algorithm. Messages can be delayed or lost but not forged. An algorithm solves consensus if it has these properties:

- **Agreement**: no two processes decide differently.
- **Validity**: a decided value was proposed by some process. This rules out the useless algorithm that always decides 0.
- **Termination**: every process that does not crash eventually decides.

Agreement and validity are *safety* properties: they say that nothing wrong happens. Termination is a *liveness* property: something happens at last.

## Majorities overlap

Call a set of more than $n/2$ processes a **majority**. Any two majorities share at least one member: if they were disjoint, together they would have more than $n$ members. If a value counts as chosen only once a majority has stored it, then anyone who later consults a majority meets at least one process that knows about it.

A majority must also be reachable when $f$ processes are down, so $n - f > n/2$, that is $n \ge 2f+1$. Three machines tolerate one crash, five tolerate two. Four are no better than three: a majority of 4 is 3, so again only one may fail.

When message delays have no known bound, no cleverer rule does better. Suppose $n = 2f$ and split the processes into halves $A$ and $B$ of size $f$, where everyone in $A$ proposes 0 and everyone in $B$ proposes 1. If $B$ is silent, $A$ must decide alone, since $B$ may have crashed. In the same way $B$ must decide alone if $A$ is silent. Now let nobody crash but let all messages between the halves be slow. $A$ cannot distinguish this from the crash of $B$, nor $B$ from the crash of $A$. Each half decides on its own. Having heard of no other proposal, $A$ can only decide 0 and $B$ only 1, and agreement is broken.

## Raft: a leader and a log

Raft agrees on a sequence of values, the **log**, whose entries are operations that every server applies in order. One server, the leader, receives the operations and copies them to the others. Time is divided into **terms** numbered 1, 2, 3, and so on. A term is a kind of logical clock: every message carries one, and a server that sees a larger term adopts it and gives up any leadership it had.

**Election.** A server that hears nothing from a leader for a while starts a new term and asks for votes. Each server gives at most one vote per term, and a candidate with votes from a majority of all servers becomes leader. As two majorities overlap and the common member votes once, a term has at most one leader. If votes split, each server waits a random time before trying again, so that usually one starts ahead of the rest.

**Replication.** The leader appends an operation to its log, marked with its term, and sends it to the others. A server accepts an entry only if its log agrees with the leader's on the entry just before, and overwrites its own entries where they conflict. As a result, if two logs hold an entry with the same position and term, they are identical up to that position.

**Commitment.** An entry of the leader's current term is **committed** once a majority stores it, and all entries before it are committed with it. Only committed entries are applied and reported as done.

**Voting restriction.** A server refuses its vote to a candidate whose log is less up to date than its own. The log whose last entry has the larger term is more up to date; if the last terms are equal, the longer log is.

## A crash, worked out

Five servers. S1 led term 2 and has crashed. The figure shows the logs, with each entry represented by its term.

![Logs of five servers after the crash of S1. The first four positions are stored by the majority S1, S2 and S3 and are therefore committed. Counting the votes each survivor can obtain shows that only S2 and S3, which hold all committed entries, can win.](../../../figures/computer-networks/distributed-systems/raft-logs.svg)

Position 4 is stored on S1, S2 and S3, three of five, so it is committed: a client may have been told that its operation succeeded. Position 5 exists on S1 alone and is not committed.

Who can lead term 3? S4 ends with term 2 like S2 and S3, but its log is shorter, so they refuse. It gets its own vote and that of S5: two, not enough. S5 ends with term 1 and gets only its own vote. S2 and S3 can each collect four votes. Whoever wins has all committed entries, copies them to S4 and S5, and goes on. If S1 returns, it finds a larger term, becomes a follower, and its fifth entry is overwritten once the new leader puts a different one in that position. If two more servers failed now, the remaining two could elect nobody, and the system would stop rather than risk a wrong answer.

## Why committed entries survive

Suppose entry $e$ was committed in term $T$ by its leader, and let $U > T$ be the first later term whose leader lacks $e$. A majority stored $e$ and a majority voted for the leader of $U$, so some server $s$ did both. It stored $e$ before voting, since after voting in term $U$ it would have rejected messages of term $T$; and it still had $e$ when voting, because the leaders in between all held $e$ and overwrite only what conflicts with their logs.

The log of the new leader was at least as up to date as that of $s$. If their last terms are equal, both logs are initial parts of the log of the single leader of that term, and the new leader's is at least as long, so it contains $e$. If the leader's last term is larger, that last entry was created by a leader of some term strictly between $T$ and $U$, who had $e$; logs that share an entry share everything before it, so again $e$ is there. Both cases contradict the choice of $U$.

The proof uses the fact that $e$ was committed in the term that created it. An entry of an *older* term found on a majority is not yet safe, which is why the commitment rule mentions the current term.

## Paxos, in the same terms

Paxos, by Leslie Lamport, is the older algorithm and in its basic form agrees on a single value. A proposer picks a number that no other proposer uses, larger than those it has seen, and asks a majority to promise to ignore smaller ones. The replies report any value already accepted, and the proposer must adopt the one with the highest number; if there is none, it may choose freely. Then it asks a majority to accept the value. By the overlap, every later proposer meets a chosen value.

## What is impossible

Fischer, Lynch and Paterson proved a sharp limit in 1985. If message delays and process speeds have no bound, **no deterministic algorithm guarantees all three properties when even one process may crash**, even if every message is eventually delivered. The reason is that a crashed process cannot be told from a slow one, and an unlucky schedule can postpone the decision for ever.

Raft and Paxos keep agreement and validity under all delays and give up guaranteed termination: in an unlucky run, candidates might keep interrupting each other. Once messages arrive within the time-outs for long enough, a leader is elected and work proceeds.

If faulty processes may *lie* instead of just stopping (**Byzantine** failures), majorities are too small. Without signatures, $n \ge 3f + 1$ processes are needed.

## Common mistakes

- **Counting a majority of the machines that are up.** It must be a majority of all $n$. Otherwise two separated groups could each decide.
- **Assuming that a time-out proves a crash.** It is a guess. The algorithm stays correct when the guess is wrong, because once a majority has moved to a newer term, the old leader can commit nothing more in its own.

The CAP theorem, on a later page, looks at the same trade-off from the side of a replicated store when the network splits.
