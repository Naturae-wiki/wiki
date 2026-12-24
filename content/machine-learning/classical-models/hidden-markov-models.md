---
id: machine-learning/classical-models/hidden-markov-models
title: Hidden Markov models
summary: Sequences driven by unseen states, with the forward algorithm for likelihoods and the Viterbi algorithm for the most probable path.
prerequisites: [probability-and-statistics/stochastic-processes/markov-chains, algorithms-and-data-structures/design-techniques/dynamic-programming, probability-and-statistics/probability/bayes-theorem]
tags: [machine-learning, sequences, probabilistic-models]
aliases: [modelli di Markov nascosti, modello di Markov nascosto, HMM]
references:
  - title: "Hidden Markov model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hidden_Markov_model
    license: CC-BY-SA-4.0
    note: Checked the independence assumptions, what the forward, Viterbi and Baum-Welch algorithms compute, and the applications.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Often the thing we want to know about a sequence is not the thing we can record. A microphone records sound, and we want the words; a sequencer records bases, and we want to know which stretch belongs to a gene. A hidden Markov model describes such data with two layers. Underneath, a state moves from step to step as a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md), and nobody sees it. At each step the state emits a visible symbol at random, with probabilities that depend on the state. Given the symbols, we reason backwards to the states.

## The model

Let $S_1, \dots, S_T$ be the hidden states, each one of $K$ values, and $O_1, \dots, O_T$ the observations. The model has three sets of parameters:

- the initial distribution $\pi_i = P(S_1 = i)$;
- the transition probabilities $a_{ij} = P(S_{t+1} = j \mid S_t = i)$;
- the emission probabilities $b_i(o) = P(O_t = o \mid S_t = i)$.

Two assumptions join them. The next state depends on the past only through the present state, and each observation depends only on the state at its own step, once that state is known. The joint probability of a path $s$ and a sequence $o$ is therefore a product:

$$
P(s, o) = \pi_{s_1} b_{s_1}(o_1) \prod_{t=2}^{T} a_{s_{t-1} s_t}\, b_{s_t}(o_t)
$$

The observations on their own are in general not a Markov chain. An early symbol can carry information about the present state that the latest symbol does not carry, so it still helps to predict the next one.

**Example.** The numbers are invented for illustration. Someone tosses either a fair coin F or a biased coin B, and we see the results without seeing the coin. The first coin is chosen with probability $0.5$ each. Between tosses the coin is kept with probability $0.8$ and swapped with probability $0.2$. The fair coin gives heads with probability $0.5$, the biased one with probability $0.9$. We observe H, H, T.

## The forward algorithm

How probable is the observed sequence? Summing $P(s, o)$ over all paths is correct but there are $K^T$ of them. The forward algorithm is a [dynamic programme](../../algorithms-and-data-structures/design-techniques/dynamic-programming.md) that shares the work. Define

$$
\alpha_t(j) = P(o_1, \dots, o_t,\ S_t = j)
$$

At the first step $\alpha_1(j) = \pi_j b_j(o_1)$. For a later step, split the event according to the previous state $i$. By the first assumption the move to $j$ has probability $a_{ij}$ whatever came before, and by the second the symbol $o_t$ has probability $b_j(o_t)$ whatever came before. Adding over the disjoint cases gives

$$
\alpha_t(j) = b_j(o_t) \sum_{i} \alpha_{t-1}(i)\, a_{ij}
$$

The likelihood is $P(o) = \sum_j \alpha_T(j)$. Each of the $T$ columns has $K$ entries and each entry sums $K$ terms, so the cost is $O(K^2 T)$ instead of a number of paths that grows exponentially with $T$.

For the coins, the first column is $\alpha_1(F) = 0.5 \times 0.5 = 0.25$ and $\alpha_1(B) = 0.5 \times 0.9 = 0.45$. Then

$$
\alpha_2(F) = 0.5\,(0.25 \times 0.8 + 0.45 \times 0.2) = 0.145, \qquad
\alpha_2(B) = 0.9\,(0.25 \times 0.2 + 0.45 \times 0.8) = 0.369
$$

and the third column, for tails, is $\alpha_3(F) = 0.0949$ and $\alpha_3(B) = 0.03242$. The likelihood of H, H, T is $0.12732$.

Dividing a column by its sum gives the probability of the current state given the symbols so far, which is called filtering. After two heads the biased coin has probability $0.369/0.514 \approx 0.72$; after the tail it falls to $0.03242/0.12732 \approx 0.25$. This is [Bayes' theorem](../../probability-and-statistics/probability/bayes-theorem.md) applied step after step: the transition gives the prior, the symbol gives the likelihood.

## The Viterbi algorithm

A different question asks for the single path $s$ with the largest $P(s \mid o)$. Since $P(o)$ does not depend on $s$, it is enough to maximise $P(s, o)$. Let $\delta_t(j)$ be the largest joint probability of any path that ends in state $j$ at step $t$. Cutting off the last step of a best path must leave a best path to the previous state: if there were a better one, swapping it in would improve the whole product, because the remaining factors do not depend on how the previous state was reached. So the recursion is the forward one with a maximum in place of the sum:

$$
\delta_t(j) = b_j(o_t) \max_i\, \delta_{t-1}(i)\, a_{ij}
$$

Store the maximising $i$ for each entry. At the end take the best final state and follow the stored choices backwards.

For the coins, $\delta_1 = (0.25, 0.45)$ for (F, B). At the second toss, state F is best reached from F ($0.25 \times 0.8 = 0.2$ beats $0.45 \times 0.2 = 0.09$), so $\delta_2(F) = 0.1$; state B is best reached from B, so $\delta_2(B) = 0.9 \times 0.36 = 0.324$. At the third, $\delta_3(F) = 0.5 \times \max(0.08, 0.0648) = 0.04$ and $\delta_3(B) = 0.1 \times 0.2592 = 0.02592$. The winner is F, and the choices lead back to F and F.

![Trellis for the tosses H, H, T: each circle holds the largest joint probability of a path ending there, thick arrows mark the stored best predecessor, and the double ring marks the best path F, F, F, whose probability is 0.04.](../../../figures/machine-learning/classical-models/coin-trellis.svg)

```python
def viterbi(obs, start, move, emit):
    best = {s: start[s] * emit[s][obs[0]] for s in start}
    back = []
    for o in obs[1:]:
        prev = {j: max(best, key=lambda i: best[i] * move[i][j]) for j in start}
        best = {j: best[prev[j]] * move[prev[j]][j] * emit[j][o] for j in start}
        back.append(prev)
    path = [max(best, key=best.get)]
    for prev in reversed(back):
        path.append(prev[path[-1]])
    return "".join(reversed(path)), round(max(best.values()), 5)

start = {"F": 0.5, "B": 0.5}
move = {"F": {"F": 0.8, "B": 0.2}, "B": {"F": 0.2, "B": 0.8}}
emit = {"F": {"H": 0.5, "T": 0.5}, "B": {"H": 0.9, "T": 0.1}}
print(viterbi("HHT", start, move, emit))
print(viterbi("HHTHH", start, move, emit))
```

```output
('FFF', 0.04)
('BBBBB', 0.01344)
```

The second line shows why whole sequences matter. With two more heads the same first three tosses are explained by B throughout: a single tail is cheaper than two swaps.

## The best path is not the list of best states

The path F, F, F has posterior probability $0.04 / 0.12732 \approx 0.31$. It is the most probable of the eight paths, and still less likely than not. Now ask about each toss separately. Adding the four paths that start with B gives $0.018 + 0.0009 + 0.0324 + 0.02592 = 0.07722$, so the first coin was biased with probability $0.07722/0.12732 \approx 0.61$. The most probable first state is B, although the most probable path starts with F. There is no contradiction, because the probability of B is spread over several paths. If a wrong label costs the same at every step, choose the best state at each step; if the sequence must make sense as a whole, use Viterbi. Choosing states one at a time can even produce a path containing a transition of probability zero.

The probabilities of single states given the whole sequence are computed by the forward-backward algorithm, which combines $\alpha_t$ with a similar recursion run from the end.

## Checks, learning and common mistakes

If the two rows of transition probabilities are equal, the present state says nothing about the next one, and the model reduces to independent draws from a mixture, with weights $\pi$ for the first draw and the common row for the others. If each state emits its own distinct symbol, nothing is hidden and we are back to an ordinary Markov chain.

When the parameters are unknown and only observations are available, the Baum-Welch algorithm alternates between estimating the state probabilities with the current parameters and re-estimating the parameters from them. It never lowers the likelihood, and usually settles at a local maximum, not necessarily the global one, so several starting points are advisable. States learnt this way have no names, and permuting them gives an equally good model.

A practical trap is underflow: the products shrink roughly geometrically with $T$. Viterbi is run on sums of logarithms, and forward columns are rescaled at each step. Another is to forget the first emission, or to multiply by an initial probability at every step. A third is a zero emission probability estimated from few data, which rules out every path that visits that state at a step where the symbol appears.

Hidden Markov models have been used for speech recognition, part-of-speech tagging and gene finding. [Bayesian networks](bayesian-networks.md) generalise their factorisation to other graphs, and [recurrent neural networks](../neural-networks/recurrent-neural-networks.md) replace the finite hidden state by a vector.
