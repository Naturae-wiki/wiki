---
id: machine-learning/neural-networks/recurrent-neural-networks
title: Recurrent neural networks
summary: Networks that carry a state along a sequence, their training through time and gated units.
prerequisites: [machine-learning/neural-networks/training-deep-networks]
tags: [machine-learning, neural-networks, sequences]
aliases: [reti neurali ricorrenti, RNN, LSTM]
references:
  - title: "Dive into Deep Learning: Backpropagation Through Time"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_recurrent-neural-networks/bptt.md
    license: CC-BY-SA-4.0
    note: Checked the gradient recursion through time, the powers of the recurrent matrix and truncation.
  - title: "Dive into Deep Learning: Long Short-Term Memory (LSTM)"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_recurrent-modern/lstm.md
    license: CC-BY-SA-4.0
    note: Checked the equations of the three gates, the memory cell and the hidden state.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Sentences, melodies and sensor readings come one element at a time and have no fixed length. A network with a fixed number of inputs does not fit them well. A recurrent network reads the sequence in order and keeps a **state**, a vector of numbers that acts as its running notes. At each step it combines the notes with the new element and writes new notes, using the same rule and the same weights every time. The rule can therefore be applied to a sequence of any length. The hard part is learning: if something seen at the start matters a hundred steps later, the training signal must travel back through a hundred applications of the rule, and it tends to fade or to blow up on the way.

## The recurrence

Let $\vec x_1, \dots, \vec x_T$ be the inputs, vectors with $n$ components, and let the state $\vec h_t$ have $m$ components, with $\vec h_0 = \vec 0$. The simple recurrent network computes

$$
\vec h_t = \tanh\!\big(W \vec h_{t-1} + U \vec x_t + \vec b\big), \qquad \vec o_t = V \vec h_t + \vec c ,
$$

where $\tanh$ acts on each component and $\tanh' = 1 - \tanh^2$. The matrix $W$ is $m\times m$, $U$ is $m \times n$, and $V$ produces the outputs. There are $m(m+n+1)$ parameters in the recurrence, however long the sequence. The outputs may be used at every step, for instance to predict the next element, or only at the end, to classify the whole sequence.

If we write out all the steps side by side, the loop disappears. What remains is a feedforward network with $T$ layers, one per time step, with two peculiarities: every layer has the same weights, and every layer receives a fresh input. This is the **unrolled** network.

## Backpropagation through time

Training applies [backpropagation](backpropagation.md) to the unrolled network. Let $\vec z_t = W\vec h_{t-1} + U\vec x_t + \vec b$, and let $\vec\delta_t = \partial\mathcal L/\partial \vec z_t$. The state $\vec h_t$ influences the loss through the output at time $t$ and through the next state, so the two contributions add:

$$
\vec\delta_t = \big(1 - \vec h_t^{\,2}\big) \odot \left( W^T \vec\delta_{t+1} + V^T \frac{\partial \mathcal L}{\partial \vec o_t} \right), \qquad \vec\delta_{T+1} = \vec 0 .
$$

Squares and $\odot$ are taken component by component. If the loss does not look at the output of step $t$, the second term is zero. Since the weights are shared, their derivatives are sums over the steps:

$$
\frac{\partial\mathcal L}{\partial W} = \sum_{t=1}^{T} \vec\delta_t\, \vec h_{t-1}^{\,T}, \qquad \frac{\partial\mathcal L}{\partial U} = \sum_{t=1}^{T}\vec\delta_t\,\vec x_t^{\,T}.
$$

The superscript $T$ on a vector or matrix is the transpose. All states must be stored until the backward pass, so memory grows with the length. For long sequences one usually cuts the backward pass after a fixed number of steps while the state itself is carried on. This **truncated** version is cheaper, and it ignores any effect older than the cut.

## Worked example: remembering one input

Take a single unit, $h_t = \tanh(w h_{t-1} + u x_t)$ with $w = 0.5$ and $u = 1$, and the inputs $1, 0, 0$. The task is to still hold the value $1$ at the end, so $\mathcal L = \tfrac12 (h_3 - 1)^2$.

*Forward.* $h_1 = \tanh 1 = 0.7616$, $h_2 = \tanh 0.3808 = 0.3634$, $h_3 = \tanh 0.1817 = 0.1797$. The memory fades.

*Backward.* The error starts at $\delta_3 = (0.1797 - 1)(1 - 0.1797^2) = -0.7938$ and then goes back by the factor $w(1 - h_t^2)$:

$$
\delta_2 = 0.5\,(1 - 0.3634^2)(-0.7938) = -0.3445, \qquad \delta_1 = 0.5\,(1 - 0.7616^2)(-0.3445) = -0.0723 .
$$

*Gradient.* $\partial\mathcal L/\partial w = \delta_1 h_0 + \delta_2 h_1 + \delta_3 h_2 = 0 - 0.26235 - 0.28846 = -0.5508$, and $\partial\mathcal L/\partial u = \delta_1 = -0.0723$, because only the first input differs from zero. Both are negative, so gradient descent increases both weights, which is the right direction for keeping more. The signal about the first input is eleven times weaker than the error at the end, after two steps only.

![Top: the unit of the worked example unrolled over three steps, with states computed from left to right and errors computed from right to left, each smaller in size than the one after it. Bottom: products of equal factors on a logarithmic scale; 0.5 and 0.9 vanish, 1.1 explodes, and a forget gate of 0.9933 stays near 1 for tens of steps.](../../../figures/machine-learning/neural-networks/recurrent-network-unrolled.svg)

## Why gradients vanish or explode

Follow the influence of an early state on a late one. Each step multiplies by the matrix $J_t = \operatorname{diag}(1 - \vec h_t^{\,2})\,W$, so

$$
\frac{\partial \vec h_T}{\partial \vec h_t} = J_T\, J_{T-1} \cdots J_{t+1} .
$$

Let $\|W\|$ be the largest factor by which $W$ stretches a vector. The diagonal factors lie between $0$ and $1$, so each $J$ stretches by at most $\|W\|$ and

$$
\left\| \frac{\partial \vec h_T}{\partial \vec h_t} \right\| \le \|W\|^{\,T-t} .
$$

If $\|W\| < 1$, the influence decays at least exponentially with the distance: the gradient **vanishes**. For $\|W\| = 0.9$ and $50$ steps the bound is $0.9^{50} = 0.0052$. If $\|W\| > 1$, the product can grow, but it need not, since the factors $1 - h^2$ may be small. A factor of $1.1$ per step gives $1.1^{50} = 117$, and the gradient **explodes**.

These are the problems of [training deep networks](training-deep-networks.md), made worse by repetition: here the same matrix returns at every layer, so its tendencies do not average out. Explosion is easy to notice and has a simple remedy, **clipping**: if the length of the gradient exceeds a threshold, rescale it to that threshold. Vanishing is harder to cure. The total gradient is not zero, because recent steps still contribute, but it contains almost no information about distant causes.

## Gated units

The cure is a state that is changed by addition instead of being rewritten. The **long short-term memory** (LSTM) carries a second vector $\vec c_t$, the cell, controlled by three **gates**. Each gate is a vector of sigmoids with its own weights, acting on the current input and the previous state:

$$
\vec f_t,\ \vec i_t,\ \vec g_t = \sigma\big(W_\bullet \vec h_{t-1} + U_\bullet \vec x_t + \vec b_\bullet\big), \qquad \tilde c_t = \tanh\big(W_c\vec h_{t-1} + U_c\vec x_t + \vec b_c\big),
$$

$$
\vec c_t = \vec f_t \odot \vec c_{t-1} + \vec i_t \odot \tilde c_t, \qquad \vec h_t = \vec g_t \odot \tanh(\vec c_t),
$$

where $\bullet$ stands for $f$, $i$ or $g$. The forget gate $\vec f$ decides how much of the cell to keep, the input gate $\vec i$ how much of the proposal $\tilde c$ to write, and the output gate $\vec g$ how much to show.

Along the cell, the direct derivative of $\vec c_t$ with respect to $\vec c_{t-1}$ is simply $\vec f_t$, component by component. No matrix and no $\tanh'$ appear on this path. A forget gate with input $5$ has the value $\sigma(5) = 0.9933$, and over $50$ steps the product is $0.9933^{50} = 0.715$. The network can also learn to close the gate and drop what is no longer needed. There are further paths through $\vec h_{t-1}$ and the gates, on which gradients can still shrink or grow, so clipping remains useful.

In the worked example, a cell with a first step of $f = 0$, $i = 1$ and then $f \approx 1$, $i \approx 0$ would hold what it wrote at the first step almost unchanged. The gates can produce this pattern because they see the input: $x = 1$ opens the input gate and $x = 0$ leaves it shut.

The **gated recurrent unit** (GRU) follows the same idea without a separate cell. It uses one gate to blend the old state and the proposal, with weights that add to $1$, and a second gate that limits how much of the old state enters the proposal.

An LSTM has four sets of weights of the simple kind, so $4m(m+n+1)$ parameters. With $m = 128$ and $n = 64$ that is $98\,816$, against $24\,704$ for the simple network.

## A gradient check

The program repeats the worked example and compares the derivative for $w$ with a difference quotient.

```python
from math import tanh

def states(w, u, xs):
    h = [0.0]
    for x in xs:
        h.append(tanh(w * h[-1] + u * x))
    return h

def gradient(w, u, xs, y):
    h, dw, du = states(w, u, xs), 0.0, 0.0
    back = h[-1] - y                      # derivative of the loss by h[t]
    for t in range(len(xs), 0, -1):
        delta = back * (1 - h[t] ** 2)
        dw += delta * h[t - 1]            # the same w at every step: add
        du += delta * xs[t - 1]
        back = w * delta
    return dw, du

xs, y, e = [1, 0, 0], 1, 1e-5
loss = lambda w: 0.5 * (states(w, 1.0, xs)[-1] - y) ** 2
print([round(g, 4) for g in gradient(0.5, 1.0, xs, y)])
print(round((loss(0.5 + e) - loss(0.5 - e)) / (2 * e), 4))
```

```output
[-0.5508, -0.0723]
-0.5508
```

## Common mistakes

- **Using only the last step for the gradient of $W$.** Every use of the shared matrix contributes a term.
- **Taking $\|W\| > 1$ as proof of explosion.** It is necessary for the bound above to allow growth, not sufficient for growth to happen.
- **Believing that an LSTM remembers for ever.** With a gate of $0.9933$ the factor falls to $0.0012$ after $1000$ steps.
- **Carrying the state from one unrelated sequence into the next.** The state should be reset at the start of each new sequence.

## Connections

A recurrent network must be evaluated in order, since $\vec h_t$ needs $\vec h_{t-1}$, and everything it knows about the past has to fit into a vector of fixed size. [Attention](attention-and-transformers.md) removes both limits by letting each position consult all the others directly, at a cost that grows with the square of the length. [Convolutional networks](convolutional-neural-networks.md) share weights over positions too, but each output sees a window of fixed size.
