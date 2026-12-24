---
id: machine-learning/neural-networks/multilayer-neural-networks
title: Multilayer neural networks
summary: Layers of units with nonlinear activations, and what such networks can represent.
prerequisites: [machine-learning/neural-networks/perceptron, machine-learning/classical-models/logistic-regression]
tags: [machine-learning, neural-networks, approximation]
aliases: [reti neurali multistrato, percettrone multistrato, multilayer perceptron]
references:
  - title: "Dive into Deep Learning: Multilayer Perceptrons"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_multilayer-perceptrons/mlp.md
    license: CC-BY-SA-4.0
    note: Checked the layer equations, the collapse of stacked affine layers, the activation functions and the remarks on universal approximation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A single [perceptron](perceptron.md) separates two classes with one hyperplane, and [logistic regression](../classical-models/logistic-regression.md) softens that boundary without bending it. Both fail on data as simple as exclusive or. One cure is to invent new features by hand, functions of the inputs in which the problem becomes linear. A multilayer network learns such features instead. Its first layers turn the input into a new description, and its last layer is an ordinary linear model that works on that description. What makes this more than a longer way of writing a linear model is a small nonlinear function applied between the layers.

## The model

A network with $L$ layers takes an input vector $\vec a^{(0)} = \vec x$ and computes, for $l = 1, \dots, L$,

$$
\vec z^{(l)} = W^{(l)}\vec a^{(l-1)} + \vec b^{(l)}, \qquad \vec a^{(l)} = \varphi^{(l)}(\vec z^{(l)}) .
$$

If layer $l$ has $n_l$ units, the **weights** $W^{(l)}$ form an $n_l \times n_{l-1}$ matrix, whose row $i$ holds the weights of unit $i$, and the **biases** $\vec b^{(l)}$ form a vector of length $n_l$. The function $\varphi^{(l)}$, the **activation function**, is applied to each component separately. Layers $1$ to $L-1$ are called hidden, because the data prescribe no values for them; layer $L$ gives the output. Such a network is called fully connected or, by tradition, a multilayer perceptron.

The number of parameters of layer $l$ is $(n_{l-1}+1)\,n_l$. A network with $784$ inputs, $128$ hidden units and $10$ outputs has $785\times128 + 129\times10 = 101\,770$ of them.

Common activations are the sigmoid $\sigma(z) = 1/(1+e^{-z})$, with values between $0$ and $1$; the hyperbolic tangent, with values between $-1$ and $1$; and the rectified linear unit $\operatorname{ReLU}(z) = \max(z, 0)$, which is cheap and has slope $1$ for every positive input. The output layer is chosen by the task: no activation for regression, a sigmoid for the probability of a class.

## Why the nonlinearity is needed

Suppose the hidden layer had no activation. Then

$$
W^{(2)}(W^{(1)}\vec x + \vec b^{(1)}) + \vec b^{(2)} = (W^{(2)}W^{(1)})\,\vec x + (W^{(2)}\vec b^{(1)} + \vec b^{(2)}) ,
$$

which is a single layer with weight matrix $W^{(2)}W^{(1)}$. By repeating the step, any number of layers without activations collapses into one. The network could represent nothing that a linear model cannot, and stacking would gain nothing.

## Worked example: exclusive or

Exclusive or asks for $1$ when exactly one of the bits $x_1, x_2$ is $1$. Take two hidden ReLU units and one linear output:

$$
h_1 = \max(x_1 + x_2,\, 0), \qquad h_2 = \max(x_1 + x_2 - 1,\, 0), \qquad o = h_1 - 2h_2 .
$$

| $x_1$ | $x_2$ | $h_1$ | $h_2$ | $o$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 2 | 1 | 0 |

The output is right in all four cases. The gain comes from the hidden layer: it sends $(0,1)$ and $(1,0)$ to the same point $(1,0)$ and moves $(1,1)$ to $(2,1)$. In the plane of $h_1$ and $h_2$ the two classes lie on opposite sides of the line $h_1 - 2h_2 = \tfrac12$, and a linear unit is enough.

![The four inputs of exclusive or before and after the hidden layer of the example. In the input plane no line separates the plus signs from the minus signs. In the hidden plane two inputs share a point, and the line h₁ − 2h₂ = ½ separates the classes.](../../../figures/machine-learning/neural-networks/xor-hidden-layer.svg)

## What one hidden layer can represent

Consider a network with one input $x$, one hidden layer of ReLU units and a linear output. The unit $\max(x - t, 0)$ is zero up to $t$ and then rises with slope $1$. Adding $c$ times this unit to a function therefore leaves it unchanged to the left of $t$ and increases its slope by $c$ to the right. With one unit for the initial slope and one for each breakpoint inside the interval we can build any continuous function on $[0,1]$ made of straight pieces.

Now let $f$ be continuous on $[0,1]$. Cut the interval at $t_i = i/n$, for $i = 0, \dots, n$, and join the points $(t_i, f(t_i))$ by segments. If $s_i$ is the slope of the segment that starts at $t_i$, the resulting function is

$$
g(x) = f(0) + s_0\max(x, 0) + \sum_{i=1}^{n-1}(s_i - s_{i-1})\max(x - t_i, 0) ,
$$

a network with $n$ hidden units. A continuous function on a closed bounded interval is uniformly continuous, so when $n$ is large $f$ varies by less than any prescribed $\varepsilon$ on each piece. On a piece, $g(x)$ lies between the values of $f$ at the two ends, so it also differs from $f(x)$ by less than $\varepsilon$.

For $f(x) = x^2$ and $n = 2$ the slopes are $\tfrac12$ and $\tfrac32$, so $g(x) = \tfrac12\max(x,0) + \max(x - \tfrac12, 0)$. The error is largest at the middle of each piece: at $x = \tfrac14$ we have $g = \tfrac18$ and $f = \tfrac1{16}$, an error of $\tfrac1{16}$. For general $n$ the largest error is $1/(4n^2)$, so doubling the units divides it by four.

The **universal approximation theorem** extends this to several inputs. Let $f$ be a continuous real function on a closed bounded subset of $\mathbb{R}^d$ and let the activation be the sigmoid or ReLU. Then for every $\varepsilon > 0$ there is a network with one hidden layer and a linear output that differs from $f$ by less than $\varepsilon$ everywhere on that set. The theorem says that suitable weights exist. It does not say how many units are needed, nor that training will find the weights, nor that a network fitted to a finite sample will be right between the sample points.

## What depth adds

If one hidden layer is enough in principle, why use more? Because some functions are far cheaper to build in stages. Take the tent map on $[0,1]$,

$$
T(x) = 2\max(x,0) - 4\max(x - \tfrac12, 0) ,
$$

which rises from $0$ to $1$ and falls back to $0$. It needs two units. Feeding its output into another copy gives $T(T(x))$. While $x$ goes from $0$ to $\tfrac12$, $T(x)$ covers the whole interval $[0,1]$ once, so the second copy draws a full tent; it draws another while $T(x)$ comes back. Each further copy doubles the number of straight pieces, so $k$ layers with $2k$ units in total give $2^k$ pieces.

A single hidden layer of $m$ ReLU units on one input has at most $m$ breakpoints, hence at most $m+1$ pieces. To draw the same zigzag it needs at least $2^k - 1$ units. For $k = 10$ that is $1023$ units against $20$.

![Left: x² and a network with two hidden units that joins the points at 0, ½ and 1; the gap is largest, 1/16, at ¼ and ¾. Right: the tent map composed once, twice and three times has 2, 4 and 8 straight pieces, with only two units added at each step.](../../../figures/machine-learning/neural-networks/relu-approximation-depth.svg)

This is a statement about particular functions. It shows that depth can save an exponential number of units, not that a deeper network is better on every problem.

```python
def layer(W, b, a, relu=True):
    z = [sum(w * x for w, x in zip(row, a)) + c for row, c in zip(W, b)]
    return [max(v, 0) for v in z] if relu else z

for x in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    h = layer([[1, 1], [1, 1]], [0, -1], x)
    print(x, h, layer([[1, -2]], [0], h, relu=False))

def pieces(k, n=4096):                      # count slope changes of the k-fold tent map
    ys = [i / n for i in range(n + 1)]
    for _ in range(k):
        ys = [2 * max(y, 0) - 4 * max(y - 0.5, 0) for y in ys]
    slopes = [b - a for a, b in zip(ys, ys[1:])]
    return 1 + sum(s != t for s, t in zip(slopes, slopes[1:]))

print([pieces(k) for k in (1, 2, 3, 10)])
```

```output
(0, 0) [0, 0] [0]
(0, 1) [1, 0] [1]
(1, 0) [1, 0] [1]
(1, 1) [2, 1] [0]
[2, 4, 8, 1024]
```

## Common mistakes

- **Starting with equal weights.** If two units of a hidden layer have the same bias and the same incoming and outgoing weights, gradient descent changes them in the same way and they stay copies of each other. Random initial weights break the tie.
- **Expecting a unique solution.** Swapping two hidden units, together with their weights, gives the same function. A layer of $m$ units has $m!$ such orderings. Unlike the loss of logistic regression, the loss of a multilayer network is in general not convex, and training may end at different weights from different starts.
- **Counting layers in two ways.** Some authors count the input as a layer. Here only layers with weights are counted, so the network for exclusive or has two.
- **Reading the approximation theorem outside its set.** The guarantee holds on a bounded set. A ReLU network with one input is eventually a straight line in each direction, so it cannot follow $x^2$ on the whole real line.

## Connections

The missing piece is how to find the weights. [Gradient descent](../learning-foundations/gradient-descent.md) needs the derivative of the loss with respect to every one of them, and [backpropagation](backpropagation.md) computes them all at a small multiple of the cost of evaluating the network. Training deep stacks brings problems of its own, and networks for images or sequences restrict and share the weights to suit the data. Those have their own pages.
