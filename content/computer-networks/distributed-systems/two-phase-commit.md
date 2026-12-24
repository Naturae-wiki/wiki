---
id: computer-networks/distributed-systems/two-phase-commit
title: Two-phase commit
summary: Making a transaction commit on every machine or on none by asking first and deciding afterwards, and why the protocol can block.
prerequisites: [databases/database-systems/transactions, computer-networks/distributed-systems/consensus]
tags: [distributed-systems, transactions, atomicity]
aliases: [commit a due fasi, protocollo di commit a due fasi, 2PC]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/Operating-Systems-and-Middleware--Supporting-Controlled-Interaction/blob/master/transactions.tex
    license: CC-BY-SA-3.0
    note: Checked the two phases, what is logged before each message, acknowledgements and recovery without a commit record.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At a wedding the registrar does not simply announce that the couple is married. First each of them is asked, and each says "I do". Only then comes the announcement. After saying "I do" neither can take it back, and until the announcement neither knows for certain that they are married.

Two-phase commit is this ceremony for databases. A [transaction](../../databases/database-systems/transactions.md) that changes data on several machines must take effect on all of them or on none. A coordinator first asks every machine whether it can commit. If all say yes, it announces the decision. The uneasy moment between the promise and the announcement is the weak point of the protocol.

## Why one message is not enough

A transfer takes 30 from an account on machine A and adds 30 to an account on machine B. Suppose the program tells both machines "commit". A does so. B finds that the account has been closed, or crashes before it has saved anything. Now 30 has vanished: A has committed and cannot undo, because other transactions may already have read the new balance.

The trouble is that each machine decides alone. An ordinary transaction may be aborted by its database at any moment until it commits, for lack of space, because of a deadlock or through a crash. Before anybody commits, every machine must give up this freedom.

## The protocol

There is a **coordinator** and there are $n$ **participants**, which hold the data. Every machine has a log on disk that survives a crash. Failures are crashes followed, sooner or later, by a restart, and messages may be lost or late.

**Phase 1, voting.** The coordinator sends *prepare* to all participants. A participant that can commit writes everything it needs for committing, including the new values, to its log together with a *prepared* record, and only then answers *yes*. From now on it may neither abort nor commit on its own. It keeps its locks. A participant that cannot commit answers *no* and aborts at once.

**Phase 2, decision.** If all votes are *yes*, the coordinator writes a *commit* record to its log. The transaction is committed at the instant when this record is safely on disk. If a vote is *no*, or is still missing after a time-out, the decision is *abort*. The coordinator sends the decision to the participants. Each carries it out, writes it to its log, releases its locks and acknowledges. When all acknowledgements of a commit have arrived, the coordinator can forget the transaction.

The order of writing and sending is essential. Each machine writes its promise or its decision *before* it tells anyone, so that it still knows after a restart what the others may have heard.

## Why nobody disagrees

Suppose one participant commits. It does so only on receiving *commit*, so the coordinator had a commit record, and so every participant had voted *yes*. A participant that voted *yes* aborts only if it is told to. The coordinator takes a single decision and, once it has written the commit record, repeats it after every restart. Hence no participant aborts this transaction, now or later. This holds however late messages are and whichever machines crash, provided that the logs survive.

What does each machine do after a restart? It reads its log.

| what the log says | action |
|---|---|
| participant: no *prepared* record | abort; it never voted *yes* |
| participant: *prepared*, no decision | ask the coordinator, and wait |
| participant: decision | carry it out again if necessary |
| coordinator: *commit* record | send *commit* again until all acknowledge |
| coordinator: no *commit* record | the decision is *abort* |

The last row is safe because without the record no *commit* message can have been sent. A participant may receive *commit* twice, so carrying it out twice must do no harm.

## The transfer, with a crash

Let a message take 10 ms and a write to the log 2 ms (invented numbers). At time 0 the coordinator C sends *prepare*. Both participants receive it at 10 ms, finish writing at 12 ms and vote *yes*. The votes arrive at 22 ms, and at 24 ms the commit record is on disk. Without a fault, the participants would receive the decision at 34 ms.

Instead C crashes at 24 ms, just after writing the record and before sending anything. A and B are prepared. They hold their locks on the two accounts and know nothing more. C restarts at 60 ms, finds the commit record and sends *commit*. It arrives at 70 ms, and at 72 ms both have written it and release their locks.

![Sequence of messages between coordinator C and participants A and B. C crashes after writing its commit record and before sending the decision, so both participants stay in doubt, holding their locks, from 12 ms until the decision reaches them at 70 ms.](../../../figures/computer-networks/distributed-systems/two-phase-commit.svg)

The participants were **in doubt** for $70 - 12 = 58$ ms, instead of $34 - 12 = 22$ ms without the crash. If C had needed an hour to restart, both accounts would have been locked for an hour. The outcome is right in every case. What suffers is the time.

If C had crashed at 23 ms, before the record was complete, it would have found no commit record and answered *abort*. A and B cannot tell this case from the other, which is exactly why they must wait.

## Why blocking cannot be avoided here

Could a prepared participant save itself by asking the others? Often it can. If A has already received the decision, B learns it from A. If A has not voted yet, or has voted *no*, the two can agree on *abort*. But suppose that only B can be reached, and compare two histories.

1. A voted *yes*, C decided *commit*, A committed. Then C and A crashed.
2. A voted *no* and aborted, so C decided *abort*. Then C and A crashed.

In both histories B voted *yes* and has heard nothing since. It sees the same in both, so whatever rule it follows, it does the same in both. If it commits, it is wrong in the second; if it aborts, it is wrong in the first. The only safe action is to wait until C or A returns. No cleverer message exchange among the survivors helps, because B is the only survivor.

## Relation to consensus

Atomic commit resembles [consensus](consensus.md), but the two differ in what they demand. Consensus may choose any proposed value, and a majority is enough. A commit needs the consent of *every* participant, since each holds data that no other has. One machine that is down can therefore force an abort, although it cannot cause an inconsistency.

The two are used together in large databases. The decision of a single coordinator is lost to the world while that machine is down. If the coordinator is instead a group of machines that agree on its log by consensus, another member takes over when one fails, and the decision remains available as long as a majority of the group works. Each participant can be replicated in the same way. Two-phase commit then runs between groups, not single machines, and blocks only if a whole group loses its majority.

## What it costs

For $n$ participants a successful commit takes $4n$ messages: *prepare*, vote, decision and acknowledgement for each. Writes that must reach the disk before the protocol continues number $2n + 1$: two per participant and one for the coordinator. The transfer with $n = 2$ thus needs 8 messages and 5 such writes, where a transaction on one machine needs no messages and typically one write.

The locks usually matter more. They are held for at least the two message delays between vote and decision, and other transactions that want the same rows queue up behind them. If the machines are 50 ms apart, a row locked for 100 ms at each update can be updated at most 10 times per second.

For this reason many systems avoid the protocol where they can. They place data that changes together on the same machine, or replace one transaction by a chain of local ones, each with a compensating action that cancels its effect if a later step fails. Such a chain, called a *saga*, holds no locks across machines, but others can see the intermediate states.

## Common mistakes

**Confusing it with two-phase locking.** That is a rule for when a transaction may acquire and release locks. It has two phases and nothing else in common with this protocol.

**Letting a prepared participant time out and abort.** A time-out is allowed before voting *yes*. Afterwards it may contradict a decision already taken.

**Sending before writing.** If the coordinator sends *commit* first and crashes before the record is on disk, it will answer *abort* after the restart, while some participant has already committed.
