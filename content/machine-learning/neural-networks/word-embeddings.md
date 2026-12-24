---
id: machine-learning/neural-networks/word-embeddings
title: Word embeddings
summary: Representing words as vectors learned from their contexts, so that similar words lie close.
prerequisites: [machine-learning/classical-models/logistic-regression, algebra/linear-algebra/inner-product]
tags: [machine-learning, natural-language-processing, representation-learning]
aliases: [rappresentazioni vettoriali delle parole, word embedding, word2vec]
references:
  - title: "Dive into Deep Learning: Word Embedding (word2vec)"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_natural-language-processing-pretraining/word2vec.md
    license: CC-BY-SA-4.0
    note: Checked one-hot vectors, cosine similarity, the skip-gram probability and its gradient, and the continuous bag of words.
  - title: "Dive into Deep Learning: Approximate Training"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_natural-language-processing-pretraining/approx-training.md
    license: CC-BY-SA-4.0
    note: Checked the loss of negative sampling and its cost per step.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A computer that stores words as numbers in a list knows that "cat" is word 5 and "dog" is word 9, and nothing else about them. Yet anyone who reads "the cat drinks" and "the dog drinks" sees that the two words behave alike. Word embeddings turn this observation into geometry. Each word gets a vector with some tens or hundreds of components, and the vectors are adjusted until words that occur in similar contexts point in similar directions. No one labels the words. The text itself supplies the training signal.

## From indices to vectors

Let the vocabulary have $N$ words. The simplest vector for word $i$ is the **one-hot vector**, of length $N$, with a $1$ in position $i$ and $0$ elsewhere. The [inner product](../../algebra/linear-algebra/inner-product.md) of two different one-hot vectors is $0$, so every word is equally unrelated to every other.

An **embedding** assigns to each word $w$ a dense vector $\vec v_w \in \mathbb{R}^d$ with $d$ much smaller than $N$. Stacked as rows they form an $N \times d$ matrix, and multiplying a one-hot vector by it just picks out a row. Similarity is usually measured by the cosine of the angle,

$$
\cos(\vec v, \vec v') = \frac{\vec v\cdot\vec v'}{|\vec v|\,|\vec v'|} ,
$$

which lies between $-1$ and $1$ and ignores the lengths.

## Contexts as evidence

The assumption behind all these methods is that words used in similar contexts tend to have similar meanings. The **context** of a word occurrence is the set of words at most $m$ positions away in the same text; $m$ is the window size.

Counting contexts already gives vectors. Suppose the text is made of the four sentences "cat eats fish", "cat drinks milk", "dog eats meat", "dog drinks milk", with a window that covers the whole sentence. "Cat" has the context counts eats 1, fish 1, drinks 1, milk 1. "Dog" has eats 1, meat 1, drinks 1, milk 1. Both vectors have length $\sqrt4 = 2$, they share three contexts, and their cosine is $3/(2\cdot2) = 0.75$, although the two words never occur together. Count vectors have one component per vocabulary word, however. We want short vectors that keep the same information as well as possible.

## The skip-gram model

Skip-gram is one of the two models of the word2vec tool. It learns vectors by trying to predict the context from the word in the centre. Each word gets two vectors, $\vec v_w$ for its role as centre and $\vec u_w$ for its role as context. The probability that a context position next to the centre word $c$ holds the word $o$ is modelled as

$$
P(o \mid c) = \frac{\exp(\vec u_o\cdot\vec v_c)}{\sum_{w}\exp(\vec u_w\cdot\vec v_c)} ,
$$

where the sum runs over the vocabulary. The parameters are chosen to minimise $-\sum \ln P(o\mid c)$ over all pairs of a centre and a context word found in the text. Differentiating $\ln P(o\mid c) = \vec u_o\cdot\vec v_c - \ln\sum_w \exp(\vec u_w\cdot\vec v_c)$ gives

$$
\frac{\partial \ln P(o\mid c)}{\partial \vec v_c} = \vec u_o - \sum_w P(w\mid c)\,\vec u_w .
$$

The centre vector moves towards the context word that was seen and away from the average of the context vectors that the model expected. At a minimum, for each centre word, observed and expected context vectors balance.

This explains why similar words end up close. If "cat" and "dog" had exactly the same distribution of contexts, the parts of the loss that involve $\vec v_\text{cat}$ and $\vec v_\text{dog}$ would be the same function up to a constant factor, so a vector that is best for one is best for the other. With nearly equal contexts the two problems are nearly the same, and their solutions tend to be close.

The second model, the **continuous bag of words**, works the other way round. It averages the vectors of the context words and predicts the word in the centre.

## Negative sampling

The sum in the denominator runs over the whole vocabulary, often hundreds of thousands of words, for every training pair. Negative sampling replaces the question "which word is it?" by many cheap yes-or-no questions. For a pair $(c, o)$ found in the text, draw $K$ noise words $n_1, \dots, n_K$ from a fixed distribution over the vocabulary, and train a [logistic regression](../classical-models/logistic-regression.md) to tell the true pair from the false ones:

$$
\ell = -\ln\sigma(\vec u_o\cdot\vec v_c) - \sum_{k=1}^{K}\ln\sigma(-\vec u_{n_k}\cdot\vec v_c), \qquad \sigma(s) = \frac{1}{1+e^{-s}} .
$$

The cost of a step now depends on $K$ and not on $N$. The noise words are essential. With true pairs alone, the loss could be driven towards zero by making all the vectors long and parallel, which would teach nothing.

**One step by hand.** Take $d = 2$, $K = 1$, $\vec v_c = (1, 0)$, $\vec u_o = (0, 1)$ and $\vec u_n = (1, 1)$. The scores are $0$ for the true pair and $1$ for the noise pair, so $\ell = \ln 2 + \ln(1+e) = 0.6931 + 1.3133 = 2.0064$. As in logistic regression, the derivative with respect to a score is the predicted probability minus the label: $\sigma(0) - 1 = -0.5$ and $\sigma(1) - 0 = 0.7311$. Therefore

$$
\frac{\partial \ell}{\partial \vec v_c} = -0.5\,\vec u_o + 0.7311\,\vec u_n = (0.7311,\ 0.2311), \quad
\frac{\partial \ell}{\partial \vec u_o} = -0.5\,\vec v_c, \quad
\frac{\partial \ell}{\partial \vec u_n} = 0.7311\,\vec v_c .
$$

A step with learning rate $0.5$ gives $\vec v_c = (0.6345, -0.1155)$, $\vec u_o = (0.25, 1)$ and $\vec u_n = (0.6345, 1)$. The true score rises from $0$ to $0.043$, the noise score falls from $1$ to $0.287$, and the loss falls to $1.519$.

## A model small enough to look at

The program trains skip-gram with the full denominator on twelve sentences of three words, with $d = 2$ and the whole sentence as window. It uses gradient descent on all the pairs at once.

```python
import numpy as np

text = """cat eats fish. cat eats meat. cat drinks milk. dog eats meat. dog drinks milk. dog drinks water.
king rules land. king rules city. king wears crown. queen rules city. queen wears crown. queen wears robe"""
sentences = [s.split() for s in text.split(".")]
vocab = sorted({w for s in sentences for w in s})
C = np.zeros((len(vocab), len(vocab)))              # C[c, o]: how often o is in the context of c
for s in sentences:
    for a in s:
        for b in s:
            if a != b:
                C[vocab.index(a), vocab.index(b)] += 1

rng = np.random.default_rng(1)
V = rng.normal(0, 0.1, (len(vocab), 2))             # centre vectors
U = rng.normal(0, 0.1, (len(vocab), 2))             # context vectors
for _ in range(300):
    P = np.exp(V @ U.T)
    P /= P.sum(axis=1, keepdims=True)               # P[c, o]
    G = C - C.sum(axis=1, keepdims=True) * P        # observed minus expected counts
    V, U = V + 0.02 * G @ U, U + 0.02 * G.T @ V

def cosine(M, a, b):
    x, y = M[vocab.index(a)], M[vocab.index(b)]
    return x @ y / np.sqrt((x @ x) * (y @ y))

for a, b in [("cat", "dog"), ("king", "queen"), ("cat", "king"), ("fish", "crown")]:
    print(f"{a}-{b}: counts {cosine(C, a, b):.2f}, embedding {cosine(V, a, b):.2f}")
```

```output
cat-dog: counts 0.75, embedding 0.98
king-queen: counts 0.75, embedding 0.98
cat-king: counts 0.00, embedding -0.62
fish-crown: counts 0.00, embedding -0.96
```

The vectors have shrunk from 16 components to 2, and the two topics have separated. "Cat" and "dog" never share a sentence, yet they are almost parallel.

![The centre vectors learned by the program. Circles are the words of the animal sentences, squares those of the royal sentences. Cat lies next to dog and king next to queen, and the two groups fall on opposite sides of a line through the origin.](../../../figures/machine-learning/neural-networks/toy-word-vectors.svg)

The picture should not be read too closely. With other random starts the groups lie elsewhere in the plane, and over twelve starts (seeds 0 to 11) the cosine of "cat" and "dog" ranged from 0.69 to 1.00. In one of them "cat" and "king" even came out with a positive cosine. Useful embeddings need a very large text and many more dimensions.

## What the scores mean

Negative sampling has an instructive limit. Let $\#(c,o)$ be the number of times the pair occurs, $\#(c)$ the number of pairs with centre $c$, and $q(o)$ the noise distribution. If the score $s = \vec u_o\cdot\vec v_c$ could be chosen freely for each pair, the expected loss would contain it only in

$$
-\#(c,o)\ln\sigma(s) - K\,\#(c)\,q(o)\ln\sigma(-s) .
$$

Setting the derivative to zero gives $\#(c,o)\,(1 - \sigma(s)) = K\,\#(c)\,q(o)\,\sigma(s)$. Since $\sigma(s)/(1-\sigma(s)) = e^s$, for a pair that does occur

$$
s = \ln\frac{\#(c,o)}{\#(c)\,q(o)} - \ln K .
$$

If the noise words are drawn with their frequencies in the text, the score compares how often $o$ appears near $c$ with how often it would appear by chance, up to the constant $\ln K$. With few dimensions the scores cannot all be chosen freely, and the vectors give the best compromise. In this sense skip-gram compresses the table of counts.

## Common mistakes

- **Taking closeness for synonymy.** Opposites such as "hot" and "cold" occur in similar contexts and tend to be close too.
- **Expecting one vector per meaning.** "Bank" gets a single vector for the river and the money, a mixture of its uses.
- **Reading single coordinates.** Rotating all centre and context vectors together changes no inner product, so the axes have no meaning of their own.
- **Trusting analogies too far.** In vectors trained on large texts, $\vec v_\text{king} - \vec v_\text{man} + \vec v_\text{woman}$ is often near $\vec v_\text{queen}$. This is a tendency, usually tested after excluding the three given words, and not a law.
- **Forgetting where the vectors come from.** They reproduce the associations of the text, including its prejudices.

## Connections

An embedding matrix is the usual first layer of a network that reads text, either taken ready-made or learned with the rest. Networks with attention go further and give a word a different vector in each sentence, which resolves cases like "bank". Those networks and the language models built on them have their own pages.
