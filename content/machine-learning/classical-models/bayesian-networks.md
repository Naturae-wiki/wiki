---
id: machine-learning/classical-models/bayesian-networks
title: Bayesian networks
summary: Directed acyclic graphs that factor a joint distribution into small tables, reveal independences and answer probabilistic queries.
prerequisites: [probability-and-statistics/probability/bayes-theorem, algorithms-and-data-structures/graph-algorithms/topological-sorting]
tags: [machine-learning, probabilistic-models, graphs]
aliases: [reti bayesiane, rete di Bayes, belief network]
references:
  - title: Neural Bayesian Networks for Modular and Scalable Decision-Making Under Uncertainty
    author: Giovanni Briglia, Marco Lippi, Stefano Mariani, Franco Zambonelli
    url: https://arxiv.org/abs/2610.16902
    license: CC-BY-4.0
    note: 'Section 2: directed acyclic graph, conditionals given the parents, joint as their product, cost of variable elimination, sampling. d-separation and explaining away not covered.'
  - title: "Dive into Deep Learning, Naive Bayes"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/naive-bayes.md
    license: CC-BY-SA-4.0
    note: Checked only that the naive Bayes classifier is a special case of a Bayesian network, a graph encoding dependences.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A joint distribution over many variables answers any probabilistic question about them, but its table is far too large to write down: thirty yes/no variables have $2^{30}$, over a thousand million, combinations. Most variables, however, influence each other directly only in small groups. A Bayesian network records those direct dependences as arrows of a graph and stores one small table per variable. The graph then does two jobs. It tells us how to multiply the tables to recover the joint distribution, and it shows which variables become irrelevant once others are known.

## Definition and factorisation

A Bayesian network consists of a directed acyclic graph whose vertices are random variables $X_1, \dots, X_n$, and for each vertex a conditional distribution of that variable given its parents, the vertices with an arrow into it. The network defines the joint distribution

$$
P(x_1, \dots, x_n) = \prod_{i=1}^{n} P\bigl(x_i \mid \mathrm{parents}(x_i)\bigr)
$$

To see what this assumes, number the variables in a [topological order](../../algorithms-and-data-structures/graph-algorithms/topological-sorting.md), so that parents come before children. The chain rule of probability, valid for any distribution with the conditionals defined, reads $P(x_1, \dots, x_n) = \prod_i P(x_i \mid x_1, \dots, x_{i-1})$. The factorisation follows if each variable is independent of its other predecessors given its parents. That is the modelling assumption, and it is made by leaving arrows out: a graph with an arrow between every pair assumes nothing.

The product does sum to 1. Sum first over the last variable in the order: it occurs in no other factor, since it has no children, and its own factor sums to 1. Remove it and repeat. Acyclicity is what guarantees that a last variable exists.

The saving can be counted. A yes/no variable with $k$ yes/no parents needs $2^k$ numbers. Thirty such variables with at most three parents each need at most $30 \times 8 = 240$ numbers instead of $2^{30} - 1$.

## A worked example

The numbers are invented. A lawn is wet in the morning ($W$) if it rained ($R$) or if a sprinkler ran ($S$), and a wet lawn makes the path slippery ($L$). Rain and sprinkler are taken to be independent, with $P(R) = 0.2$ and $P(S) = 0.3$. The remaining tables are:

| $R$ | $S$ | $P(W \mid R, S)$ |
|---|---|---|
| no | no | 0 |
| no | yes | 0.90 |
| yes | no | 0.80 |
| yes | yes | 0.98 |

together with $P(L \mid W) = 0.7$ and $P(L \mid \text{not } W) = 0.1$. That is $1 + 1 + 4 + 2 = 8$ numbers, where a full table needs $2^4 - 1 = 15$.

![The lawn network: arrows run from rain and sprinkler to wet lawn and from wet lawn to slippery path, and each vertex carries only the table of its own probability given its parents; the bars show how the probability of rain rises when the lawn is wet and falls back when the sprinkler is known to have run.](../../../figures/machine-learning/classical-models/lawn-network.svg)

Suppose the lawn is wet. How likely is rain? Multiply the tables for each of the four cases of $(R, S)$ with $W$ true:

$$
\begin{aligned}
\text{neither} &: 0.8 \times 0.7 \times 0 = 0 \\
\text{sprinkler alone} &: 0.8 \times 0.3 \times 0.90 = 0.216 \\
\text{rain alone} &: 0.2 \times 0.7 \times 0.80 = 0.112 \\
\text{both} &: 0.2 \times 0.3 \times 0.98 = 0.0588
\end{aligned}
$$

They add to $P(W) = 0.3868$. By [Bayes' theorem](../../probability-and-statistics/probability/bayes-theorem.md), $P(R \mid W) = (0.112 + 0.0588)/0.3868 \approx 0.44$, up from $0.2$. The variable $L$ was left out because its factor sums to 1.

Now we also learn that the sprinkler ran. Keep only the cases with $S$ true: $P(R \mid W, S) = 0.0588/(0.0588 + 0.216) \approx 0.21$. The wet lawn has been accounted for, and rain drops almost back to its prior. This effect is called explaining away. Rain and sprinkler are independent at first, and here become dependent once their common effect is observed.

## Reading independence from the graph

The example shows that independence in a network depends on what is known. Consider how three vertices can meet along an undirected path.

In a **chain** $A \to B \to C$, or a **fork** $A \leftarrow B \to C$, information passes through $B$ while $B$ is unknown, and is blocked when $B$ is known. For the chain, $P(a, c \mid b) = P(a) P(b \mid a) P(c \mid b) / P(b) = P(a \mid b) P(c \mid b)$, which is the definition of conditional independence. For the fork, $P(a, c \mid b) = P(b)P(a \mid b)P(c \mid b)/P(b)$ gives the same result.

In a **collider** $A \to B \leftarrow C$ the rule is reversed. With $B$ unknown, summing it out leaves $P(a)P(c)$, so the path is blocked. Observing $B$, or any descendant of $B$, opens it. Seeing a slippery path is indirect evidence of a wet lawn, so it too makes rain and sprinkler dependent.

Two sets of variables are **d-separated** by a set $Z$ if every path between them is blocked: the path contains a chain or fork whose middle vertex is in $Z$, or a collider with neither itself nor any descendant in $Z$. If $X$ and $Y$ are d-separated by $Z$, they are conditionally independent given $Z$ in every distribution that factorises over the graph. This theorem is stated here without proof; the three cases above are its building blocks. Conversely, if they are not d-separated, some choice of tables makes them dependent, but particular tables may still cancel an influence that the arrows permit.

A useful special case is that a variable is independent of all the others given its parents, its children and the other parents of its children. This set is its Markov blanket. The blanket of $R$ here is $\{W, S\}$: once these are known, $L$ adds nothing.

## Answering queries

A query asks for the distribution of some variables given evidence on others, with the rest summed out. Enumerating all combinations is exponential in the number of variables. Variable elimination pushes each sum inwards past the factors that do not contain its variable. For the probability of a slippery path,

$$
P(L) = \sum_{w} P(L \mid w) \sum_{r, s} P(r) P(s) P(w \mid r, s) = 0.7 \times 0.3868 + 0.1 \times 0.6132 = 0.33208
$$

where the inner sum was computed once and reused. The cost is governed by the largest intermediate table, which depends on the order of elimination. On networks shaped like trees with few parents the method is fast. In general exact inference is NP-hard (a known result, not proved here), so large, densely connected networks are handled by approximation, for example by sampling variables in topological order and weighting each sample by the probability of the evidence.

## Common mistakes

An arrow is not proof of a cause. The graphs $A \to B$ and $B \to A$ can represent exactly the same joint distributions, so data on the two variables alone do not decide between them. A causal reading, which predicts what happens when we intervene, is an extra assumption.

Conditioning on more variables does not always remove dependence: on a collider it creates it. This is a real source of error in data analysis, where selecting cases by a common effect produces a correlation between unrelated causes.

A cycle is not allowed. Feedback between two quantities is modelled by unrolling time, with one copy of each variable per step.

## Special cases and connections

With no arrows, all variables are independent. With one class vertex pointing to every feature, the network is the [naive Bayes classifier](naive-bayes-classifier.md). A chain of states, each pointing to its own observation, is a [hidden Markov model](hidden-markov-models.md), and there the forward algorithm is variable elimination in time order. The tables can be estimated by counting when every variable is observed; hidden variables require iterative methods such as expectation-maximisation.
