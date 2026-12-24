---
id: machine-learning/neural-networks/attention-and-transformers
title: Attention and transformers
summary: Letting every element of a sequence look at the others with weighted averages, the architecture of modern language models.
prerequisites: [machine-learning/neural-networks/training-deep-networks]
tags: [machine-learning, neural-networks, sequences]
aliases: [meccanismo di attenzione, transformer, self-attention]
references:
  - title: "Dive into Deep Learning: Attention Scoring Functions"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_attention-mechanisms-and-transformers/attention-scoring-functions.md
    license: CC-BY-SA-4.0
    note: Checked scaled dot-product attention and masking in the softmax.
  - title: "Dive into Deep Learning: Self-Attention and Positional Encoding"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_attention-mechanisms-and-transformers/self-attention-and-positional-encoding.md
    license: CC-BY-SA-4.0
    note: Checked the sinusoidal encoding and the cost comparison with recurrent layers.
  - title: "Dive into Deep Learning: The Transformer Architecture"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_attention-mechanisms-and-transformers/transformer.md
    license: CC-BY-SA-4.0
    note: Checked the sublayers, the residual connections, the place of the normalisation and the encoder and decoder.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In the sentence "the cat that chased the mice was tired", the verb "was" depends on "cat", five words back, and hardly on the "mice" next to it. A network that reads sentences needs a way to let each word fetch information from whichever other words matter, near or far. Attention does this with a weighted average. Each element of the sequence asks a question, every element offers a label and a content, and the answer is the average of the contents, weighted by how well each label fits the question. The weights are computed from the data, so they differ from one sentence to the next. A transformer is a deep network that alternates this exchange of information with ordinary layers acting on each element.

## Scaled dot-product attention

The input is a sequence of $n$ vectors with $d$ components, one per element (or *token*), stored as the rows of an $n \times d$ matrix $X$. Three learned matrices turn each row into three new vectors:

$$
Q = X W_Q, \qquad K = X W_K, \qquad V = X W_V .
$$

Row $i$ of $Q$ is the **query** $\vec q_i$ of element $i$, what it is looking for. Row $j$ of $K$ is the **key** $\vec k_j$, by which element $j$ can be found. Row $j$ of $V$ is the **value** $\vec v_j$, what it hands over. Queries and keys have $d_k$ components, values $d_v$.

The score of the pair is $s_{ij} = \vec q_i\cdot\vec k_j/\sqrt{d_k}$. The softmax turns each row of scores into positive weights with sum one, and these weight the values:

$$
a_{ij} = \frac{e^{s_{ij}}}{\sum_{m} e^{s_{im}}}, \qquad \vec y_i = \sum_{j} a_{ij}\,\vec v_j ,
\qquad\text{or}\qquad Y = \operatorname{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right) V .
$$

Since queries, keys and values all come from the same sequence, this is called **self-attention**. The matrices $W_Q, W_K, W_V$ do not depend on $n$, so one layer handles sequences of different lengths.

## Worked example with a causal mask

A network that predicts the next element must not see it. For this purpose a **causal mask** sets $s_{ij} = -\infty$ for $j > i$ before the softmax, which makes the corresponding weights exactly zero.

Take three elements with $d_k = 4$, so that the scores are divided by $2$. These numbers are chosen for the exercise; in a network they come from learned matrices.

$$
Q = \begin{pmatrix}0&2&0&0\\2&0&0&0\\0&2&2&0\end{pmatrix},\quad
K = \begin{pmatrix}1&0&0&1\\0&1&1&0\\1&1&0&0\end{pmatrix},\quad
V = \begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}.
$$

The third query has dot products $0$, $4$ and $2$ with the keys, hence scores $0, 2, 1$. The exponentials are $1$, $7.389$ and $2.718$, with sum $11.107$, so the weights are $0.090$, $0.665$ and $0.245$. The output is

$$
\vec y_3 = 0.090\,(1,0) + 0.665\,(0,1) + 0.245\,(1,1) = (0.335,\ 0.910).
$$

The second query has scores $1, 0$ on the two visible keys and weights $e/(e+1) = 0.731$ and $0.269$. The first can only see itself and copies its own value.

![Attention for the three-element example. The scaled scores on the left pass through a softmax row by row, with later positions masked, and the resulting weights average the values into the outputs on the right. Every row of weights adds to one.](../../../figures/machine-learning/neural-networks/causal-attention-matrices.svg)

The program repeats the calculation and tests the mask. Changing the last element must leave the earlier outputs untouched.

```python
import numpy as np

def attention(Q, K, V, causal=True):
    S = Q @ K.T / np.sqrt(K.shape[1])
    if causal:
        S = np.where(np.tri(len(Q), len(K), dtype=bool), S, -np.inf)
    A = np.exp(S - S.max(axis=1, keepdims=True))   # subtracting the maximum avoids overflow
    return A / A.sum(axis=1, keepdims=True) @ V

Q = np.array([[0.0, 2, 0, 0], [2, 0, 0, 0], [0, 2, 2, 0]])
K = np.array([[1.0, 0, 0, 1], [0, 1, 1, 0], [1, 1, 0, 0]])
V = np.array([[1.0, 0], [0, 1], [1, 1]])
Y = attention(Q, K, V)
print(Y.round(3))

K[2], V[2] = [5, 5, 5, 5], [9, 9]
print(np.allclose(attention(Q, K, V)[:2], Y[:2]))
```

```output
[[1.    0.   ]
 [0.731 0.269]
 [0.335 0.91 ]]
True
```

## Why divide by the square root

Suppose the components of $\vec q$ and $\vec k$ are independent random numbers with mean $0$ and variance $1$, a fair picture of a network at the start of training. Each product $q_r k_r$ has mean $0$ and variance $E[q_r^2]\,E[k_r^2] = 1$. The $d_k$ products are independent, so the variances add and $\vec q\cdot\vec k$ has variance $d_k$, that is a typical size of $\sqrt{d_k}$. The division brings the scores back to size one for every $d_k$.

Large scores would harm learning. The derivatives of the softmax are $\partial a_i/\partial s_i = a_i(1 - a_i)$ and $\partial a_i/\partial s_j = -a_i a_j$ for $j \ne i$, and they all approach zero when one weight approaches $1$. With $d_k = 64$ typical scores are of size $8$. For two elements with scores $8$ and $0$ the first weight is $0.99966$ and the derivative $a(1-a)$ is $0.0003$. After division by $8$ the scores are $1$ and $0$, and the derivative is $0.197$.

## Attention ignores order

**Statement.** Without a mask, permuting the inputs of self-attention permutes the outputs in the same way and changes nothing else.

*Proof.* Let $P$ be a permutation matrix and $X' = PX$. Then $Q' = PQ$, $K' = PK$, $V' = PV$ and the scores become $PSP^T$. The softmax acts within rows, so reordering rows and columns before or after makes no difference, and the weights are $PAP^T$. The output is $PAP^T PV = PAV = PY$, because $P^TP$ is the identity. $\blacksquare$

"Dog bites man" and "man bites dog" would therefore give each word the same vector. The order has to be supplied with the input, by **positional encodings**. One choice adds to the vector at position $i$ the numbers

$$
p_{i,2r} = \sin\frac{i}{10000^{2r/d}}, \qquad p_{i,2r+1} = \cos\frac{i}{10000^{2r/d}} ,
$$

waves of many different lengths, which together identify the position. Others learn a vector for each position or build relative distances into the scores.

## From attention to the transformer

One average can follow only one kind of relation. **Multi-head attention** runs $h$ attentions in parallel, each with its own matrices, normally with $d_k = d_v = d/h$, places the $h$ outputs side by side and multiplies by a last matrix $W_O$ of size $d \times d$. With these sizes the parameters are $4d^2$ whatever $h$ is, bias terms aside.

A **transformer block** has two parts. Attention moves information between positions. A feedforward network with one hidden layer of width $d_\text{ff}$ then transforms each position separately, with the same weights everywhere. Each part is wrapped in a residual connection and combined with layer normalisation, tools described in [training deep networks](training-deep-networks.md):

$$
X \leftarrow X + \operatorname{MultiHead}(\operatorname{Norm}(X)), \qquad X \leftarrow X + \operatorname{FFN}(\operatorname{Norm}(X)).
$$

Here the normalisation acts on the $d$ components of each row separately. The first transformers normalised after the addition instead.

![A transformer block. Attention mixes the positions, the feedforward network treats each position alone, and dashed residual connections carry the input around both. The output has the shape of the input, so blocks can be stacked.](../../../figures/machine-learning/neural-networks/transformer-block.svg)

As an example, $d = 512$ and $d_\text{ff} = 2048$ give $4\cdot512^2 = 1\,048\,576$ weights in the attention and $2\cdot512\cdot2048 = 2\,097\,152$ in the feedforward network, twice as many. In a model with causal masks the final rows pass through a linear layer and a softmax over the vocabulary, and row $i$ predicts element $i+1$. All $n$ predictions are trained in one pass. The original design for translation had two stacks: an encoder without mask reads the source, and a masked decoder writes the target. Between the two parts of its block, the decoder has a further attention that takes queries from the decoder and keys and values from the encoder.

## Cost and limits

An attention layer computes $n^2$ scores of $d_k$ products each, so for $h$ heads the time is of order $n^2 d$, plus $nd^2$ for the matrix products with the weights. Doubling the length quadruples the first part. A [recurrent network](recurrent-neural-networks.md) needs order $nd^2$, but its steps must be done one after another, and information from the first element passes through $n - 1$ of them to reach the last. In attention any two visible positions are one step apart, and all rows can be computed at the same time.

## Common mistakes

- **Applying the softmax over the wrong axis.** Weights add to one over the keys, for each query.
- **Masking after the softmax.** Setting weights to zero afterwards leaves rows that no longer add to one, and the hidden scores have already influenced the denominator.
- **Reading weights as explanations.** A large $a_{ij}$ says that $\vec v_j$ has a large share in this average. Later layers may discard it.
- **Forgetting the feedforward part.** For fixed weights $a_{ij}$ the output is linear in the values; much of the nonlinear work is done between the attention layers.

## Connections

[Convolutional networks](convolutional-neural-networks.md) also mix neighbouring positions, but with fixed learned weights in a small window. Attention computes its weights from the content over the whole sequence. The elements need not be words: patches of an image work as well. The page on language models takes up what such a network learns when it is trained to predict text.
