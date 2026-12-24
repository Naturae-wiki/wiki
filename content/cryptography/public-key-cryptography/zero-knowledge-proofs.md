---
id: cryptography/public-key-cryptography/zero-knowledge-proofs
title: Zero-knowledge proofs
summary: Convincing someone that a statement is true without revealing why.
prerequisites: [theory-of-computation/computational-complexity/p-and-np, cryptography/symmetric-cryptography/cryptographic-hash-functions, discrete-mathematics/graph-theory/graph-colouring]
tags: [cryptography, protocols, complexity-theory]
aliases: [dimostrazioni a conoscenza zero, prove a conoscenza zero, ZKP]
references:
  - title: "Zero-knowledge proof"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Zero-knowledge_proof
    license: CC-BY-SA-4.0
    note: Checked the three properties, the simulator, the result of Goldreich, Micali and Wigderson for NP, the Fiat-Shamir method and the uses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The usual way to prove that a puzzle has a solution is to show the solution. The listener is convinced, and can now also convince others or sell the solution. Zero-knowledge proofs separate the two effects. After such a proof the listener is sure that the statement is true and has gained nothing else: whatever they saw, they could have produced by themselves. This sounds contradictory, and it becomes possible because the proof is a conversation in which the listener asks unpredictable questions. One answer reveals nothing useful, yet somebody without a solution could not be ready for all the questions.

## What is required

There are two parties. The **prover** wants to establish a statement $x$, such as "this graph can be coloured with three colours", and holds a certificate for it. The **verifier** runs in polynomial time, uses random choices, and accepts or rejects at the end. Three properties are asked for.

- **Completeness.** If $x$ is true and both follow the protocol, the verifier accepts.
- **Soundness.** If $x$ is false, a verifier who follows the protocol rejects with high probability, whatever the prover does.
- **Zero knowledge.** If $x$ is true, then for every efficient verifier, including one that departs from the protocol, there is an efficient program, the **simulator**, that knows only $x$ and produces conversations that no efficient test can tell from real ones.

The third property is the precise form of "learns nothing". Anything the verifier could work out from a real conversation could also be worked out from a simulated one, which was made without the certificate.

Sending the certificate, the natural proof for a problem in [NP](../../theory-of-computation/computational-complexity/p-and-np.md), satisfies the first two and in general fails the third.

## Sealed envelopes: commitments

The protocol needs a way to fix a value without showing it. A **commitment** to a value $c$ is made with a [cryptographic hash function](../symmetric-cryptography/cryptographic-hash-functions.md): choose a fresh random string $r$ of 256 bits and publish $h = H(r \,\|\, c)$. To open the commitment, reveal $r$ and $c$, and anyone can recompute the hash.

It is *binding*, because opening it to a second value would require a collision of $H$. This holds for provers with realistic computing power; one with unlimited power could find collisions, so with these commitments soundness is guaranteed only against the former, and strict authors then speak of an *argument* rather than a proof. It is *hiding*, because $r$ makes the input impossible to guess; here we assume that $H$ behaves like a random function. The random string is essential. With only three possible colours, a bare $H(c)$ could be recognised by hashing all three.

## The protocol for three colours

Let $G$ be a [graph](../../discrete-mathematics/graph-theory/graph-colouring.md) with $m$ edges. The prover knows a proper colouring with the colours R, G, B. One round goes like this.

1. The prover picks one of the $3! = 6$ permutations of the colours at random, applies it to the colouring, and sends a separate commitment to the new colour of each vertex.
2. The verifier picks an edge $\{u, v\}$ at random.
3. The prover opens the commitments of $u$ and $v$ and no others.
4. The verifier checks that the openings fit and that the two colours are different members of $\{R, G, B\}$.

Rounds are repeated with a new permutation and new random strings each time. The verifier accepts if every round succeeds.

**Example.** Take four vertices with the edges $12, 13, 23, 24, 34$ and the secret colouring $1 = R$, $2 = G$, $3 = B$, $4 = R$. Suppose the permutation sends R to B, G to R and B to G. The committed colours are then $B, R, G, B$. If the verifier asks for the edge $24$, they see R and B. In another round the same edge could show any of the six ordered pairs of different colours, each with probability $1/6$. The verifier learns that the two ends differ, which is part of the claim, and not which colours they have in the secret colouring. (This graph is a toy: anyone can see that vertices 1 and 4 must have equal colours, since both are joined to 2 and 3, which are joined to each other. In a large graph such facts are hard to find, and the protocol does not give them away.)

![One round on the four-vertex graph. The prover permutes the colours, seals the colour of each vertex, and opens only the two ends of the edge chosen by the verifier. The letters in the third drawing differ from those in the first because of the permutation.](../../../figures/cryptography/public-key-cryptography/colouring-proof-round.svg)

## Why a cheat is caught

Suppose $G$ has no proper colouring with three colours. The commitments are sent before the question, and since the prover cannot break the binding property, each fixes at most one colour for its vertex. If all $m$ edges could be opened successfully, these colours would form a proper colouring, which does not exist. So at least one edge fails, and the verifier picks a failing one with probability at least $1/m$. A cheat survives one round with probability at most $1 - 1/m$ and $k$ independent rounds with probability at most

$$
\left(1 - \frac1m\right)^k \le e^{-k/m} .
$$

For the complete graph on four vertices, $m = 6$. Any assignment of three colours repeats one, and the best assignments have exactly one bad edge, so the bound $5/6$ per round is reached. To push the probability of successful cheating below $2^{-40}$, about one in $10^{12}$, one needs $k \ge 40\ln 2/\ln(6/5) = 152.07$, that is $153$ rounds. With $m = 1000$ edges about $27\,700$ rounds are needed. The number grows in proportion to $m$, so the protocol stays polynomial.

The program plays the protocol with real commitments.

```python
import hashlib, random, secrets

def commit(colour):
    r = secrets.token_bytes(32)
    return hashlib.sha256(r + colour.encode()).digest(), (r, colour)

def one_round(edges, colouring, rng):
    names = rng.sample("RGB", 3)
    new = {v: names["RGB".index(c)] for v, c in colouring.items()}
    sealed, keys = {}, {}
    for v, c in new.items():                          # prover commits
        sealed[v], keys[v] = commit(c)
    u, v = rng.choice(edges)                          # verifier asks
    seen = []
    for w in (u, v):                                  # prover opens, verifier checks
        r, c = keys[w]
        if hashlib.sha256(r + c.encode()).digest() != sealed[w]:
            return False
        seen.append(c)
    return seen[0] != seen[1]

rng = random.Random(4)
G = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4)]
K4 = G + [(1, 4)]
colouring = {1: "R", 2: "G", 3: "B", 4: "R"}
for name, edges in (("honest", G), ("cheat", K4)):
    wins = sum(one_round(edges, colouring, rng) for _ in range(6000))
    print(name, wins, "of 6000 rounds passed")
```

```output
honest 6000 of 6000 rounds passed
cheat 5056 of 6000 rounds passed
```

The cheat uses the colouring of $G$ on the complete graph, where the edge $14$ is bad. The expected number of rounds passed is $5000$.

## Why nothing is learned

We describe the simulator for one round. It does not know a colouring.

1. Guess an edge $\{u', v'\}$ at random. Give its ends two different random colours and every other vertex the colour R. Commit to all of them.
2. Show the commitments to the verifier and receive the question $\{u, v\}$.
3. If it is the guessed edge, open its ends and output the conversation. Otherwise discard everything and start again.

Because the commitments hide their contents, the question can hardly depend on the guess, even if the verifier chooses it cunningly. The guess is right with probability very close to $1/m$, and about $m$ attempts are enough on average. In the conversation that comes out, the two opened colours are a random pair of different colours, just as in a real round. The only difference lies inside the unopened commitments, where a real prover has a proper colouring and the simulator has nonsense. To notice it one would have to break the hiding property. For $k$ rounds one after the other, the simulator completes each round before going on to the next.

It may seem odd that a conversation can be faked and still convince. The simulator succeeds because it may throw away failed attempts. A prover facing a live verifier cannot take back a commitment. For the same reason a recording of the conversation convinces nobody else.

## All of NP, and proofs without conversation

Three-colourability is NP-complete: every problem in NP can be translated in polynomial time into a graph that has a proper three-colouring exactly when the answer is yes, and the standard translations also convert the certificate. So every statement in NP has a zero-knowledge proof, provided that secure commitments exist (for soundness against every prover, of a kind that not even unlimited power can open in two ways). This is a result of Goldreich, Micali and Wigderson, quoted here without proof. In practice the detour through graphs is far too costly, and special protocols are used.

The verifier's part consists only of random questions. The **Fiat-Shamir** method replaces them by a hash: the prover prepares the commitments of all rounds, computes $H(x, \text{all commitments})$ and reads the questions from the digest. The result is a text that anyone can check at any time. The prover can now try again in private until the questions turn out well, so the cheating probability has to be far smaller. For the graph with $5$ edges, $2^{-128}$ takes $398$ rounds. The security argument treats $H$ as a random function.

## Common mistakes

- **Using the same permutation twice.** Two openings under one permutation compare colours across edges. After enough of them the whole colouring is known.
- **Letting the prover foresee the questions.** A cheat who knows the edge in advance passes each time, exactly like the simulator.
- **Taking one round for a proof.** With $m = 1000$ a cheat passes one round with probability up to $0.999$.
- **Reading more into it than it says.** The proof shows that a statement is true. Whether the statement says what we care about, for instance that a committed number is really someone's age, is a separate question.

## Connections

The definition refines the certificates of NP by adding interaction, chance and a limit on what is revealed. Uses include logging in without sending a secret, showing that an encrypted payment is valid without disclosing the amount, and proving that a long computation was carried out correctly. Many signature schemes are Fiat-Shamir versions of a proof that one knows a private key.
