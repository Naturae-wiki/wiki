---
id: machine-learning/neural-networks/graph-neural-networks
title: Graph neural networks
summary: Learning on graphs by letting each node combine messages from its neighbours, with one set of weights for every node.
prerequisites: [machine-learning/neural-networks/training-deep-networks, discrete-mathematics/graph-theory/graphs]
tags: [machine-learning, neural-networks, graphs]
aliases: [reti neurali su grafi, GNN, message passing]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Mathematical Foundations of Geometric Deep Learning
    author: Haitz Sáez de Ocáriz Borde, Michael Bronstein
    url: https://arxiv.org/abs/2508.02723
    license: CC-BY-4.0
    note: 'Sections 7.2-7.3: permutation-invariant aggregation, message, aggregate and update steps on local neighbourhoods, Weisfeiler-Lehman test.'
---

A molecule is atoms joined by bonds, a road map is junctions joined by roads, a citation index is papers joined by references. In each case what a thing is connected to tells us something about it. An ordinary network expects a vector of fixed length with positions that keep their meaning, and a [graph](../../discrete-mathematics/graph-theory/graphs.md) offers neither: graphs differ in size, and the numbering of their vertices is arbitrary. A graph neural network avoids the problem by working locally. Every vertex holds a vector, looks at the vectors of its neighbours, and updates its own. All vertices use the same rule with the same learnt weights, so the rule applies to a graph of any size.

## One layer of message passing

Take an undirected graph with a feature vector $h_v$ at each vertex $v$, for instance the type of an atom encoded as numbers. Let $N(v)$ be the set of neighbours of $v$. A layer computes new vectors in two steps. First it combines the neighbours' vectors into one message, for example by their mean:

$$
m_v = \frac{1}{|N(v)|} \sum_{u \in N(v)} h_u
$$

with $m_v = 0$ for a vertex without neighbours. Then it updates every vertex:

$$
h'_v = \sigma\left(W_\text{self}\, h_v + W_\text{nbr}\, m_v + b\right)
$$

The matrices $W_\text{self}$, $W_\text{nbr}$ and the vector $b$ are learnt and shared by all vertices of the layer, and $\sigma$ is a nonlinear function such as ReLU. The mean may be replaced by a sum, a componentwise maximum, or a weighted average whose weights are computed from the vectors themselves. The last choice is called graph attention.

If the numbers of input and output components are $d$ and $d'$, the layer has $2dd' + d'$ parameters, whether the graph has ten vertices or ten million. The work grows with the size of the graph: each edge carries one message in each direction.

## Why the numbering does not matter

Renumber the vertices, moving each feature vector with its vertex. The neighbours of a vertex are the same vertices as before, listed in another order. A mean, a sum and a maximum do not depend on the order, so $m_v$ is unchanged, and $h'_v$ is a function of $h_v$ and $m_v$ alone. Every vertex thus receives the vector it had before. The output is permuted exactly as the input was, a property called permutation equivariance.

This is why the combining step must be symmetric. Joining the neighbours' vectors end to end would depend on their order, and its length would vary with the degree.

## A worked example

Use one number per vertex and fixed weights, so that the flow of information can be followed: $W_\text{self} = W_\text{nbr} = \tfrac12$, $b = 0$, and ReLU, which changes nothing here because all values stay non-negative. The graph has edges 1-2, 1-3, 2-3 and 3-4: a triangle with a tail. Vertex 1 starts with the value 12, the others with 0.

In the first round, vertex 1 gets $\tfrac12 \cdot 12 + \tfrac12 \cdot 0 = 6$. Vertex 2 has neighbours 1 and 3 with mean 6, so it gets $3$. Vertex 3 has neighbours 1, 2 and 4 with mean 4, so it gets $2$. Vertex 4 sees only vertex 3 and stays at 0.

In the second round, using the values $(6, 3, 2, 0)$:

$$
\begin{aligned}
h_1 &= 3 + \tfrac12 \cdot 2.5 = 4.25, & h_2 &= 1.5 + \tfrac12 \cdot 4 = 3.5, \\
h_3 &= 1 + \tfrac12 \cdot 3 = 2.5, & h_4 &= 0 + \tfrac12 \cdot 2 = 1
\end{aligned}
$$

Vertex 4 now carries a trace of vertex 1, which is two edges away. In general, after $L$ layers the vector of $v$ can depend only on vertices at distance at most $L$: one layer reaches distance 1, and each further layer extends the reach of the neighbours' vectors by one edge.

![The four-vertex graph at the start and after rounds 1, 2 and 10, with the value held by each vertex: the 12 placed on vertex 1 reaches vertex 4 only in round 2, and by round 10 all four values are close to 3.](../../../figures/machine-learning/neural-networks/message-passing-rounds.svg)

## From vertices to predictions

After the last layer, the vectors serve different tasks. To classify vertices, feed each $h_v$ to a common output layer. To predict whether an edge should exist, score the pair $h_u, h_v$, for instance by their dot product. To classify a whole graph, first pool all the vertex vectors with a sum or a mean, which again ignores the numbering, and then apply an ordinary network.

Training is by backpropagation and gradient descent as for [other deep networks](training-deep-networks.md). In vertex classification the loss may be computed on the few labelled vertices alone, while messages still flow through the unlabelled ones, so these contribute their features and connections.

## Two limits

**Oversmoothing.** Continue the example. After ten rounds the values are $3.02, 3.02, 2.99, 2.96$, and the four vertices can hardly be told apart. The cause is repeated averaging. This rule preserves the degree-weighted total $\sum_v d_v h_v$: the edge between $u$ and $v$ passes $\tfrac12 h_u$ one way and $\tfrac12 h_v$ the other, and each vertex keeps half of its own share. The total starts at $2 \times 12 = 24$ and the degrees add to $2 + 2 + 3 + 1 = 8$, so if all values become equal they must equal $24/8 = 3$. Learnt weights and nonlinearities change the details, but deep stacks of averaging layers tend to suffer from the same loss of contrast. Many models use only a few layers, or add skip connections that carry earlier vectors forward.

**Indistinguishable graphs.** Compare a ring of six vertices with two separate triangles, every vertex starting with the same vector. In both graphs each vertex has two neighbours with that same vector, so all vertices compute the same new vector, and by induction this holds after every layer. Sums and means over the six vertices agree as well. No choice of weights lets this kind of network tell the two graphs apart, though one is connected and the other is not. The same limitation affects colour refinement, also known as the one-dimensional Weisfeiler-Leman test, which gives vertices colours and repeatedly recolours them according to the colours of their neighbours. By the same induction, message passing that starts from the same information cannot separate vertices that this test leaves with equal colours. Extra input features, such as the number of triangles through a vertex, remove some of these failures.

## The mean, the sum and the maximum

The choice of combining function decides what a vertex can notice. Suppose one vertex has neighbours with values $1, 1$, another $1, 1, 1$. The mean and the maximum are 1 in both cases; the sum gives 2 and 3 and so sees the degree. With neighbours $1, 3$ and $2, 2$, the mean and the sum both agree while the maximum differs. A sum preserves more when the counts matter, but its size grows with the degree, and a few vertices with thousands of neighbours can make training unstable. A common compromise divides each message by $\sqrt{d_u d_v}$, usually after adding an edge from each vertex to itself, which leads to the graph convolutional network.

## Common mistakes

Do not feed the vertex number as a feature. It has no meaning, and a network that uses it loses equivariance. Do not split the vertices of one graph into training and test sets without thinking about the edges between them: information may pass from one set to the other, which is acceptable if the whole graph is known when predictions are made, and misleading if test vertices will be new.

Adding layers is not a free way to see further, as the example shows. In addition, the number of vertices within distance $L$ may grow exponentially with $L$, and all their information must be squeezed into one vector of fixed length.

## Connections

An image is a graph in which each pixel is joined to those around it. A [convolution](convolutional-neural-networks.md) also shares weights and works locally, but it can give a separate weight to the pixel on the left and the one above, because a grid has directions and a general graph does not. A [transformer](attention-and-transformers.md) without positional information behaves like graph attention on a graph in which every token is joined to every other. The averaging rule of the worked example gives each vertex the expected value found after one step of a lazy random walk, a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) on the vertices that stays put with probability one half.
