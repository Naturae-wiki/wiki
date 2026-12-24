---
id: computer-networks/distributed-systems/blockchains
title: Blockchains
summary: A shared ledger whose order is fixed by computation or by stake instead of a trusted party, with the reasons why old entries are hard to rewrite.
prerequisites: [computer-networks/distributed-systems/byzantine-fault-tolerance, cryptography/public-key-cryptography/digital-signatures]
tags: [distributed-systems, cryptography, consensus]
aliases: [catena di blocchi, registro distribuito]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'Drawing the boundaries between Blockchain and Blockchain-like systems: A Comprehensive Survey on Distributed Ledger Technologies'
    author: Badr Bellaj, Aafaf Ouaddah, Emmanuel Bertin, Noel Crespi, Abdellatif Mezrioui
    url: https://arxiv.org/abs/2409.18799
    license: CC-BY-4.0
    note: 'Data layer (Merkle root, previous-block hash), finality, and the Nakamoto consensus part: proof of work, target, Sybil attacks, chain with most work.'
---

A digital payment is a signed message such as "Ada gives 5 units to Bruno". The signature shows that Ada wrote it, but it cannot show that she did not also sign a second message giving the same 5 units to Carla. This is the **double-spending** problem, and it is a question of order: whichever payment comes first is valid, and the other must be refused. A bank solves it by keeping the one official list. A blockchain lets many machines that do not trust each other keep that list together.

Two ideas are combined. The list is stored in blocks chained by hashes, so that any change to the past is visible. A rule based on a scarce resource, computing work or deposited money, decides who may append the next block and which version counts when several exist.

## A chain of hashes

The ledger is a sequence of **transactions**, grouped into **blocks**. The header of each block contains the [cryptographic hash](../../cryptography/symmetric-cryptography/cryptographic-hash-functions.md) of the previous header, a hash that summarises the transactions of the block, and some data used by the agreement rule. The first block has no predecessor and is fixed in the software.

Suppose someone changes a transaction in block 5. Its hash changes, unless a collision has been found, so the reference in block 6 no longer matches. Repairing it changes block 6, which breaks block 7, and so on to the end. Whoever knows the hash of the latest block can therefore detect any change in the entire history.

The transactions are summarised by a **Merkle tree**: each transaction is hashed, the hashes are paired and hashed again, and so on up to a single root. To show that one of 8 transactions is included, one needs the 3 hashes met beside the path to the root, not the other 7 transactions. For $n$ transactions, a power of two, the proof has $\log_2 n$ hashes.

The hashes give evidence of tampering, not agreement. Anyone can recompute a complete alternative chain in moments and claim that it is the real one. Something must make chains expensive or accountable.

## Why ordinary voting is not enough

[Byzantine fault tolerance](byzantine-fault-tolerance.md) already lets machines agree when fewer than a third of them lie. It counts votes, and so it needs a known list of voters. In an open network where anybody may join, one person can create a million identities. This is called a **Sybil attack**. An open blockchain must count something that cannot be created for free.

Where the participants are known, as in a consortium of companies, a Byzantine agreement protocol can order the blocks directly. Such *permissioned* chains need no mining.

## Proof of work

In **proof of work**, a block is valid only if its hash, read as a number, is below a target. The header has a free field, the **nonce**, and the creators of blocks, called **miners**, try one nonce after another. For a hash function that behaves like a random one no strategy is known to be better than trial. If a fraction $p$ of the hashes is below the target, the number of attempts is geometric, with mean $1/p$. Checking the result takes a single hash.

The program below asks for a hash beginning with three hexadecimal zeros. Then $p = 16^{-3}$, and $1/p = 4096$ attempts are expected on average.

```python
from hashlib import sha256

def mine(previous, content, zeros=3):
    nonce = 0
    while True:
        h = sha256(f"{previous}|{content}|{nonce}".encode()).hexdigest()
        if h.startswith("0" * zeros):
            return nonce, h
        nonce += 1

previous = "0" * 64
for content in ["Ada pays Bruno 5", "Bruno pays Carla 2", "Carla pays Ada 1"]:
    nonce, previous = mine(previous, content)
    print(f"{content:20} attempts {nonce + 1:5}  hash {previous[:10]}...")
```
```output
Ada pays Bruno 5     attempts  3700  hash 0007e21f6d...
Bruno pays Carla 2   attempts  2192  hash 0007aee06d...
Carla pays Ada 1     attempts  3628  hash 0007662c14...
```

All three searches happened to end before the mean of 4096. That is not odd: a geometric variable with a large mean falls below it with probability about $1 - 1/e \approx 0.63$. Real networks adjust the target regularly, so that blocks appear at a steady rate even when machines join or leave. A miner is paid by new units and transaction fees recorded in its own block, which gives it a reason to work on a chain that others will accept.

## Forks and the heaviest chain

Two miners may find a block at about the same time, and the network then sees a **fork**: two valid blocks with the same predecessor. Each node follows the valid chain that contains the most total work. With equal difficulty that is the longest one. Miners extend the chain they follow, and sooner or later one branch gets ahead. The nodes on the other branch switch, and transactions found only in the abandoned block return to the waiting pool.

![A fork in a small chain. Each box shows the start of the block's own hash and of the hash of its predecessor, computed with the mining function on this page. The upper branch has more blocks, so nodes follow it, and block 3b is abandoned.](../../../figures/computer-networks/distributed-systems/blockchain-fork.svg)

A transaction in the newest block is therefore not settled. Each block added on top, called a **confirmation**, makes a reversal less likely. We can compute how much.

## The race against an attacker

Let an attacker hold a fraction $q$ of the computing power and the honest miners $p = 1 - q$, with $p > q$. The attacker is $z$ blocks behind and secretly extends another branch. The next block belongs to the attacker with probability $q$, independently of the past. Let $P_z$ be the probability of ever catching up. Conditioning on the next block gives

$$
P_z = q\,P_{z-1} + p\,P_{z+1}, \qquad P_0 = 1 .
$$

Try $P_z = r^z$. Then $p r^2 - r + q = 0$, whose roots are $r = 1$ and $r = q/p$. The general solution is $P_z = a + b\,(q/p)^z$. Since $p > q$, the lead of the honest miners drifts to infinity, so $P_z \to 0$ as $z$ grows, which forces $a = 0$. The condition $P_0 = 1$ gives $b = 1$, and

$$
P_z = \left(\frac{q}{p}\right)^{z} .
$$

With $q = 0.1$ and $z = 6$ this is $(1/9)^6 = 1/531\,441$, about $1.9 \times 10^{-6}$. With $q = 0.3$ it is $(3/7)^6$, about $0.0062$. The limiting case is $q \to p$, where the probability tends to 1: an attacker with half the power or more catches up with probability 1. This is the **majority attack**. Even then the attacker cannot forge other people's [signatures](../../cryptography/public-key-cryptography/digital-signatures.md). They can reverse their own payments and exclude transactions of others.

The formula starts with the attacker exactly $z$ blocks behind. A seller who waits for $z$ confirmations faces a somewhat larger risk, because the attacker has been mining during the wait too.

## Proof of stake

In **proof of stake**, participants called validators lock up a deposit of the currency. The right to propose a block is assigned at random in proportion to the deposit, and votes are weighted in the same way. Creating a million identities gains nothing, since the deposit is merely divided among them. Little computation is needed, so the energy use is far lower.

Voting for two competing blocks costs no work here, so the rules must punish it. Many designs require votes of at least two thirds of the stake to make a block **final**. If two conflicting blocks were both final, the two groups of voters would together have at least $4/3$ of the stake, so they would overlap in at least $4/3 - 1 = 1/3$ of it. Those validators signed both, their signatures prove it, and the protocol can destroy their deposits, in part or entirely. Reversing a final block is possible in principle, but at a cost that can be stated in advance.

## Common mistakes

A blockchain is not immutable. Its past is costly to change under stated assumptions about who holds the resource, and small networks, where the resource is cheap to rent, are weaker.

Being on the chain does not make a statement true. The network can check signatures and balances, but not whether a parcel was delivered.

The contents are not encrypted by default. On most public chains anybody can read them, and pseudonyms can often be linked to people.

Adding machines does not add capacity. In the basic design every full node checks every transaction, so more nodes mean more copies, not more speed. Where one organisation is trusted by everyone involved, an ordinary database with [consensus](consensus.md) among its replicas is simpler and faster.

## Where it fits

Classical consensus with a fixed membership gives definite decisions, but it stops when too many members are unreachable. Proof of work with the heaviest chain keeps going with whoever is present, and its decisions are only probable. Many proof of stake systems combine the two: a chain that keeps growing, with votes that make its older part final.
