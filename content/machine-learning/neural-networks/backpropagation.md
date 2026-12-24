---
id: machine-learning/neural-networks/backpropagation
title: Backpropagation
summary: Computing all the derivatives of a network's loss in one backward pass with the chain rule.
prerequisites: [machine-learning/neural-networks/multilayer-neural-networks, machine-learning/learning-foundations/gradient-descent]
tags: [machine-learning, neural-networks, automatic-differentiation]
aliases: [retropropagazione dell'errore, backpropagation, retropropagazione]
references:
  - title: "Dive into Deep Learning: Forward Propagation, Backward Propagation, and Computational Graphs"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_multilayer-perceptrons/backprop.md
    license: CC-BY-SA-4.0
    note: Checked the gradients of a network with one hidden layer, the order of the two passes and the need to store intermediate values.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To train a network by [gradient descent](../learning-foundations/gradient-descent.md) we must know how the loss reacts to a small change of each weight, and there may be millions of weights. The direct way is to nudge one weight, run the network again, see how the loss moved, and repeat for the next weight. That takes at least one run per weight. Backpropagation obtains all the derivatives together, in one sweep from the output back to the input, for about the price of a few runs. The idea is bookkeeping: a weight influences the loss only through the unit it feeds, so once we know how sensitive the loss is to each unit, the derivatives of the weights follow with one multiplication each.

## Setting

We use the notation of [multilayer neural networks](multilayer-neural-networks.md). For $l = 1, \dots, L$,

$$
z^{(l)}_i = \sum_j W^{(l)}_{ij}\, a^{(l-1)}_j + b^{(l)}_i, \qquad a^{(l)}_i = \varphi(z^{(l)}_i), \qquad \vec a^{(0)} = \vec x ,
$$

and a loss $\mathcal{L}$ compares the output with the label $y$ of a single example. The derivative of an average loss over many examples is the average of the derivatives, so one example is enough. The key quantity is the sensitivity of the loss to the input of each unit,

$$
\delta^{(l)}_i = \frac{\partial \mathcal{L}}{\partial z^{(l)}_i} ,
$$

often called the error of the unit. The derivative is taken with all weights fixed, letting the later layers respond.

## The four equations

**From errors to gradients.** The weight $W^{(l)}_{ij}$ enters only in $z^{(l)}_i$, where it multiplies $a^{(l-1)}_j$. The bias $b^{(l)}_i$ enters only there too, with coefficient $1$. By the chain rule

$$
\frac{\partial \mathcal{L}}{\partial W^{(l)}_{ij}} = \delta^{(l)}_i\, a^{(l-1)}_j, \qquad \frac{\partial \mathcal{L}}{\partial b^{(l)}_i} = \delta^{(l)}_i .
$$

**From one layer to the previous one.** The value $z^{(l)}_j$ affects the loss only through $a^{(l)}_j = \varphi(z^{(l)}_j)$, and this enters every unit of layer $l+1$. The chain rule for several intermediate variables adds the contributions of all these paths:

$$
\delta^{(l)}_j = \sum_i \frac{\partial \mathcal{L}}{\partial z^{(l+1)}_i}\,\frac{\partial z^{(l+1)}_i}{\partial a^{(l)}_j}\,\frac{\dd a^{(l)}_j}{\dd z^{(l)}_j} = \varphi'(z^{(l)}_j)\sum_i W^{(l+1)}_{ij}\,\delta^{(l+1)}_i .
$$

In the forward direction the sum runs over the second index of $W$; here it runs over the first, so the errors travel through the transposed matrix.

**At the output.** The recursion needs a start. For one output unit with a sigmoid, $p = \sigma(z)$, and the logistic loss $\mathcal{L} = -y\ln p - (1-y)\ln(1-p)$ with $y \in \{0,1\}$, we have $\sigma'(z) = p(1-p)$ and

$$
\delta^{(L)} = \left(-\frac{y}{p} + \frac{1-y}{1-p}\right)p(1-p) = -y(1-p) + (1-y)p = p - y .
$$

This is the same expression that appears in [logistic regression](../classical-models/logistic-regression.md), which is a network without hidden layers. The squared loss $\tfrac12(a - y)^2$ with an output that has no activation also gives $\delta^{(L)} = a - y$.

In matrix form, with $\odot$ for the product component by component,

$$
\vec\delta^{(l)} = \varphi'(\vec z^{(l)}) \odot \big(W^{(l+1)}\big)^T\vec\delta^{(l+1)}, \qquad \frac{\partial \mathcal{L}}{\partial W^{(l)}} = \vec\delta^{(l)}\,\big(\vec a^{(l-1)}\big)^T .
$$

A check on the shapes catches many errors: $\vec\delta^{(l)}$ has $n_l$ components and $\vec a^{(l-1)}$ has $n_{l-1}$, so their product is an $n_l \times n_{l-1}$ matrix, the same shape as $W^{(l)}$.

## The algorithm and its cost

1. **Forward pass.** Compute and keep $\vec z^{(l)}$ and $\vec a^{(l)}$ for $l = 1, \dots, L$.
2. **Output error.** Compute $\vec\delta^{(L)}$.
3. **Backward pass.** For $l = L-1, \dots, 1$ compute $\vec\delta^{(l)}$ from $\vec\delta^{(l+1)}$.
4. **Gradients.** Form $\vec\delta^{(l)}(\vec a^{(l-1)})^T$ and $\vec\delta^{(l)}$ for every layer.

In a fully connected network each weight takes part in one multiplication in the forward pass, at most one in the backward pass and one in the gradient. The whole computation therefore needs at most about three times the multiplications of a plain evaluation, plus the work for the activations. Nudging the weights one at a time in a network with $101\,770$ parameters would take $101\,771$ evaluations.

The saving comes from sharing. The number of paths from an early weight to the loss grows exponentially with the depth, but all paths through a given unit share the factor $\delta$ of that unit, and it is computed once. The price is memory, because the activations of the forward pass must be kept until the backward pass has used them. This is one reason why training a network takes much more memory than using it.

## Worked example

Take two inputs, two sigmoid hidden units and one sigmoid output, with all biases zero and

$$
\vec x = \begin{pmatrix}1\\2\end{pmatrix}, \quad y = 1, \quad W^{(1)} = \begin{pmatrix}2 & -1\\ 1 & 0\end{pmatrix}, \quad W^{(2)} = \begin{pmatrix}2 & -1\end{pmatrix}.
$$

*Forward.* The hidden inputs are $z_1 = 2\cdot1 - 1\cdot2 = 0$ and $z_2 = 1$, so $h_1 = \sigma(0) = 0.5$ and $h_2 = \sigma(1) = 0.7311$. The output has $o = 2(0.5) - 0.7311 = 0.2689$ and $p = \sigma(0.2689) = 0.5668$. The loss is $-\ln p = 0.5677$.

*Backward.* The output error is $p - y = -0.4332$. With $\sigma' = h(1-h)$, equal to $0.25$ for the first hidden unit and $0.7311 \times 0.2689 = 0.1966$ for the second,

$$
\delta_1 = 0.25 \times 2 \times (-0.4332) = -0.2166, \qquad \delta_2 = 0.1966 \times (-1) \times (-0.4332) = 0.0852 .
$$

*Gradients.* Each error is multiplied by the activation at the start of the connection:

$$
\frac{\partial\mathcal L}{\partial W^{(2)}} = -0.4332\,(0.5,\ 0.7311) = (-0.2166,\ -0.3167), \qquad
\frac{\partial\mathcal L}{\partial W^{(1)}} = \begin{pmatrix}-0.2166 & -0.4332\\ 0.0852 & 0.1703\end{pmatrix}.
$$

The signs make sense. The output is too low, so the weight $2$ from $h_1$ should grow, and its derivative is indeed negative. The second hidden unit pushes the output down through its weight $-1$, so its input should fall, and $\delta_2$ is positive.

![The network of the worked example. Circles hold the values found in the forward pass, from left to right; grey connections carry their weights. The red numbers are the derivatives of the loss with respect to the input of each unit, found from right to left.](../../../figures/machine-learning/neural-networks/backpropagation-pass.svg)

## Code and a gradient check

The program below works for any number of sigmoid layers. It repeats the example and then compares one derivative with the symmetric difference quotient $[\mathcal L(w+\varepsilon) - \mathcal L(w-\varepsilon)]/2\varepsilon$, whose error is of order $\varepsilon^2$. This **gradient check** is far too slow for training but is a standard way to test an implementation.

```python
import numpy as np

sigmoid = lambda z: 1 / (1 + np.exp(-z))

def forward(W, b, x):
    a = [x]                                     # a[l] is the output of layer l
    for Wl, bl in zip(W, b):
        a.append(sigmoid(Wl @ a[-1] + bl))
    return a

def loss(W, b, x, y):
    p = forward(W, b, x)[-1][0]
    return -y * np.log(p) - (1 - y) * np.log(1 - p)

def backprop(W, b, x, y):
    a = forward(W, b, x)
    delta, grads = a[-1] - y, []
    for l in reversed(range(len(W))):           # W[l] maps a[l] to a[l + 1]
        grads.insert(0, (np.outer(delta, a[l]), delta))
        delta = a[l] * (1 - a[l]) * (W[l].T @ delta)   # used only if l > 0
    return grads

W = [np.array([[2.0, -1], [1, 0]]), np.array([[2.0, -1]])]
b = [np.zeros(2), np.zeros(1)]
x, y = np.array([1.0, 2]), 1
grads = backprop(W, b, x, y)
print(grads[0][0].round(4), grads[1][0].round(4))

eps, L = 1e-5, []
for s in (eps, -eps):
    W[0][1, 1] += s
    L.append(loss(W, b, x, y))
    W[0][1, 1] -= s
print(round((L[0] - L[1]) / (2 * eps), 4))

W = [w - 1.0 * g[0] for w, g in zip(W, grads)]  # one step of gradient descent
b = [c - 1.0 * g[1] for c, g in zip(b, grads)]
print(round(loss(W, b, x, y), 4))
```

```output
[[-0.2166 -0.4332]
 [ 0.0852  0.1703]] [[-0.2166 -0.3167]]
0.1703
0.16
```

The difference quotient for the weight in the second row and second column agrees with the entry $0.1703$ of the matrix. That weight is zero, which does not make its derivative zero. The last line shows that one step with learning rate $1$ lowers the loss from $0.5677$ to about $0.16$.

## Common mistakes

- **Confusing backpropagation with training.** It computes derivatives and nothing more. Gradient descent, or another optimiser, decides what to do with them.
- **Updating weights during the backward pass.** The error of layer $l$ needs the old weights of layer $l+1$. All gradients should be found before any weight changes.
- **Dropping a path.** When a value feeds several units, its derivative is the sum over all of them.
- **Forgetting $\varphi'$.** With the sigmoid $\varphi' \le \tfrac14$, so the factors met on the way back tend to shrink the errors of early layers. With ReLU a unit whose input is negative has $\varphi' = 0$, and no error passes through it for that example. At exactly $0$ ReLU has no derivative, and programs use a fixed convention, usually $0$.

## Connections

Nothing in the argument is special to layers. Any program made of differentiable steps can be handled in the same way: record the steps, then walk back through them multiplying by local derivatives and adding where paths meet. This is reverse-mode automatic differentiation, and libraries for machine learning provide it, so users write only the forward computation. The shrinking factors noted above, and the remedies for them, are the starting point of the page on training deep networks.
