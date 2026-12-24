---
id: theory-of-computation/computational-complexity/interactive-proofs
title: Interactive proofs
summary: A weak verifier that questions a powerful prover, and the surprising strength this gives.
prerequisites: [theory-of-computation/computational-complexity/polynomial-space, theory-of-computation/computational-complexity/randomised-and-quantum-complexity-classes]
tags: [complexity, randomness, proofs]
aliases: [dimostrazioni interattive, sistemi di prova interattivi, sum-check protocol]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'A Survey of Interactive Verifiable Computing: Utilizing Low-degree Polynomials'
    author: Angold Wang
    url: https://arxiv.org/abs/2501.05500
    license: CC-BY-4.0
    note: 'Section 3.2: completeness, soundness, hidden coin flips for non-residues; Sections 5.1-5.7: sum-check rounds, final check, soundness, coNP in IP.'
---

A written proof is a one-way message: the author writes it, the reader checks it. An oral examination is different. The examiner asks a question, hears the answer, and chooses the next question at random, so that a candidate who is bluffing will sooner or later contradict the facts. An interactive proof is a mathematical version of the examination. A verifier with limited time talks to a prover with unlimited computing power who may be lying. The verifier's only protection is that its questions cannot be predicted. This turns out to be enough to check statements for which no short written proof is known, including who wins certain games of astronomical size.

## Definition

An **interactive proof** for a language $L$ is a conversation between two parties who both see the input $x$, of length $n$. The **verifier** $V$ is a randomised algorithm that runs in polynomial time, and at the end accepts or rejects. The **prover** $P$ has no limit on its computing power, but does not see the verifier's coins unless they are sent. We require:

- **Completeness**: if $x \in L$, some prover makes $V$ accept with probability at least $2/3$.
- **Soundness**: if $x \notin L$, then *every* prover, however clever and dishonest, makes $V$ accept with probability at most $1/3$.

The probabilities are over the verifier's coins. The class of languages with such proofs is **IP**. As for [BPP](randomised-and-quantum-complexity-classes.md), the constants do not matter: repeat the conversation independently and take the majority.

Both ingredients are needed. Without the prover we have BPP. Without randomness we are back at NP: a prover can predict all the questions of a deterministic verifier, so it might as well write down the whole conversation in advance as a certificate. NP is contained in IP, as the prover can just send the certificate.

## A first example: graphs that are not isomorphic

Two graphs are isomorphic if one becomes the other by renaming its vertices. A renaming is a short proof that two graphs *are* isomorphic. What could convince us that they are *not*? No short certificate is known for all cases. There is an easy interactive proof.

1. The verifier secretly picks $i \in \{0, 1\}$ at random, renames the vertices of $G_i$ by a random permutation, and sends the result $H$.
2. The prover answers with a bit $j$.
3. The verifier accepts if $j = i$.

If $G_0$ and $G_1$ are not isomorphic, then $H$ is isomorphic to exactly one of them, and an unlimited prover can find which: it is always right. If they are isomorphic, a random renaming of $G_0$ has the same distribution as one of $G_1$. Then $H$ carries no information about $i$, and any answer is right with probability exactly $1/2$. After $k$ independent rounds a false claim survives with probability $2^{-k}$, below one in a million for $k = 20$.

For instance, a hexagon and a pair of triangles both have six vertices of degree 2. Given a shuffled copy, the prover looks at whether it is connected. The secrecy of $i$ matters here, though a deep result, not proved here, shows that hidden coins can be avoided at the price of a more complicated protocol.

## Checking a sum

The main technique is a protocol for claims of the form

$$
\sum_{x_1 \in \{0,1\}} \cdots \sum_{x_n \in \{0,1\}} g(x_1, \dots, x_n) = K ,
$$

where $g$ is a polynomial over the integers modulo a prime $p$, of degree at most $d$ in each variable, which the verifier can evaluate at one point. The sum has $2^n$ terms, too many for the verifier. The **sum-check protocol** removes one variable per round.

In round $i$ the numbers $r_1, \dots, r_{i-1}$ have been fixed, and the current claim is that the sum over the remaining variables equals $K_{i-1}$, with $K_0 = K$. The prover sends the polynomial in one variable

$$
s_i(X) = \sum_{x_{i+1}, \dots, x_n \in \{0,1\}} g(r_1, \dots, r_{i-1}, X, x_{i+1}, \dots, x_n)
$$

by its at most $d + 1$ coefficients. The verifier checks that $s_i(0) + s_i(1) = K_{i-1}$, picks $r_i$ at random modulo $p$, sends it, and sets $K_i = s_i(r_i)$. After the last round it checks $g(r_1, \dots, r_n) = K_n$ by itself.

An honest prover always passes. For soundness, suppose the claim entering a round is false. If the prover sends the true $s_i$, the check of the sum fails at once. So it must send another polynomial $t \ne s_i$ of degree at most $d$. The difference $t - s_i$ is a non-zero polynomial of degree at most $d$ over a field, so it has at most $d$ roots. Unless $r_i$ is one of them, the new claim $K_i = t(r_i)$ is false again. A lie thus passes from round to round, and is exposed by the last check, unless the prover was lucky in some round. Over $n$ rounds

$$
\Pr[\text{a false claim is accepted}] \le \frac{nd}{p} .
$$

## Worked example: counting satisfying assignments

How many assignments satisfy $\varphi = (x_1 \text{ or } x_2) \text{ and } (\text{not } x_2 \text{ or } x_3)$? With $x_2 = 0$ we need $x_1 = 1$ and $x_3$ is free, which gives 2. With $x_2 = 1$ we need $x_3 = 1$ and $x_1$ is free, 2 more. The total is 4.

To use the protocol, turn logic into arithmetic: "not $a$" becomes $1 - a$, "$a$ and $b$" becomes $ab$, "$a$ or $b$" becomes $a + b - ab$. On zeros and ones nothing changes, but the result can be evaluated at any numbers:

$$
g(x_1, x_2, x_3) = (x_1 + x_2 - x_1 x_2)(1 - x_2 + x_2 x_3) .
$$

Work modulo $p = 13$. The prover claims $K = 4$.

- **Round 1.** The terms with $x_2 = 0$ give $2X$, those with $x_2 = 1$ give $0 + 1$. So $s_1(X) = 2X + 1$. Check: $1 + 3 = 4$. The verifier picks $r_1 = 5$, and $K_1 = 11$.
- **Round 2.** $s_2(X) = (5 - 4X)(2 - X) = 10 - 13X + 4X^2 = 4X^2 + 10$. Check: $10 + 14 = 24 = 11$. It picks $r_2 = 3$, and $K_2 = 46 = 7$.
- **Round 3.** $s_3(X) = (5 - 12)(1 - 3 + 3X) = 14 - 21X = 5X + 1$. Check: $1 + 6 = 7$. It picks $r_3 = 6$, and $K_3 = 31 = 5$.
- **Final check.** $g(5, 3, 6) = (-7) \cdot 16 = -112 = 5$. The verifier accepts.

![The conversation of the worked example modulo 13. In each round the prover sends a polynomial in one variable, the verifier checks that its values at 0 and 1 add up to the current claim, and replies with a random number that fixes one more variable.](../../../figures/theory-of-computation/computational-complexity/sum-check-messages.svg)

Now let a prover claim 5 instead. It must send some $t$ with $t(0) + t(1) = 5$, for example $t(X) = 3X + 1$. This differs from $s_1$ by $X$, so the two agree only at $X = 0$. With probability $12/13$ the verifier's choice leaves the prover defending a false claim in round 2.

The prime 13 is for hand calculation: the bound $nd/p = 6/13$ is weak. The prime must also exceed $2^n$, so that different counts stay different modulo $p$. With $p$ of a few more than $n$ bits the numbers are still short and the error is tiny. So the verifier can check the *number* of solutions of a formula in polynomial time, which is thought to be far harder than finding one. In particular, $K = 0$ proves that a formula has no solution at all, a statement for which NP certificates are not known.

## IP equals PSPACE

**Theorem (Shamir).** $\mathrm{IP} = \mathrm{PSPACE}$.

*IP is inside PSPACE.* View the conversation as a tree. At the prover's turns take the maximum over all possible messages of the probability of acceptance; at the verifier's turns take the average over its next message, given what has been said. The value at the root is the best that any prover can do. The tree has polynomial depth, and it can be evaluated depth first, keeping one path in memory, just like a [quantified formula](polynomial-space.md). Comparing the value with $2/3$ and $1/3$ decides the language in polynomial space.

*PSPACE is inside IP.* It is enough to treat TQBF, the true quantified formulas, since every problem in PSPACE reduces to it. Turn the formula into a polynomial as above. A quantifier "for all $x$" becomes the product of the values at $x = 0$ and $x = 1$, and "there is $x$" becomes $a + b - ab$ of the two values. The formula is true exactly when the resulting number is 1. A protocol like sum-check removes one quantifier per round. One difficulty is new: each product can double the degree, which would make the messages exponentially long. The cure is to add rounds that replace the polynomial by one of degree 1 in each variable that agrees with it on zeros and ones, which is allowed because only those values matter. The degrees stay small, and the error is again bounded by the number of roots.

So a polynomial-time verifier can be convinced of the winner in generalised games that are in PSPACE, such as those with a polynomial number of moves, although it could not follow the strategy itself.

## Common mistakes

- Thinking that soundness assumes a limited prover. It holds against unlimited ones. Systems that are secure only against efficient cheaters are called *arguments*.
- Letting the prover know the random numbers early. If it knew $r_1$ before sending $s_1$, it could choose a false polynomial that is right at that point.
- Reading $\mathrm{IP} = \mathrm{PSPACE}$ as a fast algorithm. The honest prover in the protocol may need exponential time.

## Where this leads

Several questions grew from here. A **zero-knowledge** proof convinces the verifier and reveals nothing except that the statement is true, an idea used in cryptographic identification. With several provers who cannot talk to each other, the verifier can check every problem in NEXP (nondeterministic exponential time), a class that contains PSPACE and is believed to be larger. And the sum-check protocol is now part of practical systems in which a weak device checks a computation done by a powerful, untrusted server.
