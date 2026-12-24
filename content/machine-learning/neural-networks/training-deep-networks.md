---
id: machine-learning/neural-networks/training-deep-networks
title: Training deep networks
summary: Why gradients vanish or explode with depth, and the remedies in common use, from initialisation and normalisation to adaptive optimisers and dropout.
prerequisites: [machine-learning/neural-networks/backpropagation, machine-learning/learning-foundations/overfitting-and-regularisation]
tags: [machine-learning, neural-networks, optimisation]
aliases: [addestramento delle reti profonde, scomparsa del gradiente, vanishing gradient problem]
references:
  - title: "Dive into Deep Learning: Numerical Stability and Initialization"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_multilayer-perceptrons/numerical-stability-and-init.md
    license: CC-BY-SA-4.0
    note: Checked vanishing and exploding gradients, symmetry breaking and the derivation of Xavier initialisation.
  - title: "Dive into Deep Learning: Batch Normalization"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_convolutional-modern/batch-norm.md
    license: CC-BY-SA-4.0
    note: Checked batch and layer normalisation, the learned scale and shift, and the difference between training and prediction.
  - title: "Dive into Deep Learning: Adam"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_optimization/adam.md
    license: CC-BY-SA-4.0
    note: Checked the two moving averages, the bias correction, the usual constants and that Adam can diverge in some cases.
  - title: "Dive into Deep Learning: Dropout"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_multilayer-perceptrons/dropout.md
    license: CC-BY-SA-4.0
    note: Checked the rescaling by 1/(1 - p), the unchanged expectation and switching dropout off at test time.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Backpropagation](backpropagation.md) gives the exact gradient of a network of any depth, so it might seem that training a deep network needs only patience. In practice, a careless choice of the starting weights can leave the first layers of a twenty-layer network with gradients hundreds of times too small or too large, or worse. The reason is that signals pass through the layers one after another, and each layer multiplies them by some factor. Twenty factors a little below one make almost nothing, and twenty a little above one make something huge. Much of the craft of deep learning consists of keeping these factors close to one. The rest concerns the size of the steps and the old problem of overfitting.

## Vanishing and exploding gradients

With the notation of the previous page, $\vec z^{(l)} = W^{(l)}\vec a^{(l-1)} + \vec b^{(l)}$ and $\vec a^{(l)} = \varphi(\vec z^{(l)})$, the errors travel backwards by

$$
\delta^{(l)}_j = \varphi'(z^{(l)}_j)\sum_i W^{(l+1)}_{ij}\,\delta^{(l+1)}_i .
$$

Going from the last layer to the first applies this $L - 1$ times. In the simplest case, one unit per layer, the result is a plain product of factors $\varphi'(z)\,w$.

For the sigmoid $\varphi' = \sigma(1-\sigma) \le \tfrac14$. With weights of size $1$, ten such steps shrink the error to at most $4^{-10} \approx 9.5\times10^{-7}$ of its value. The first layers then hardly move, while the last ones learn from features that are still random. This is the **vanishing gradient** problem. If the factors exceed $1$ instead, the gradient **explodes**, and a single step can destroy what was learned. In either case no single learning rate suits all layers.

The ReLU, $\varphi(z) = \max(z, 0)$, has slope $1$ for positive inputs and so removes the factor $\tfrac14$. The weights remain to be dealt with.

## Initialisation

The weights cannot all start equal. Two hidden units with the same incoming and outgoing weights and the same bias compute the same value and receive the same gradient, so gradient descent keeps them equal for ever. Random values break this symmetry. The remaining question is their size.

Let the weights of a layer be independent, with mean $0$ and variance $s^2$, and independent of the layer's inputs; biases are $0$. Consider one unit $z = \sum_{j=1}^{n} w_j a_j$ with $n$ inputs. In $\mathbb{E}[z^2]$ the cross terms contain $\mathbb{E}[w_j w_k] = 0$, so

$$
\mathbb{E}[z^2] = \sum_{j=1}^{n} \mathbb{E}[w_j^2]\,\mathbb{E}[a_j^2] = n\,s^2\,\mathbb{E}[a^2],
$$

where $\mathbb{E}[a^2]$ is the mean square of the inputs. If the weights have a symmetric distribution, so has $z$, and the ReLU discards on average half of the mean square: $\mathbb{E}[\varphi(z)^2] = \tfrac12\,\mathbb{E}[z^2]$. Each layer therefore multiplies the mean square of the signal by $\tfrac12 n s^2$. It stays constant if

$$
s^2 = \frac{2}{n} .
$$

This is **He initialisation**. For the backward direction the same calculation holds with the number of *outputs* of the layer in place of $n$, under the approximation that the errors are independent of the weights they meet. For activations close to the identity near zero, such as the hyperbolic tangent, the factor $\tfrac12$ is absent. **Xavier initialisation** then compromises between the two directions with $s^2 = 2/(n_\text{in} + n_\text{out})$.

**Example.** Twenty ReLU layers of equal width $n$ with $s^2 = 1/n$ multiply the mean square by $\tfrac12$ each, $2^{-20}$ in all, so typical values shrink by $2^{-10} \approx 1/1000$. With $s^2 = 4/n$ they grow by $2^{10} = 1024$. An experiment agrees:

```python
import numpy as np

def signals(gain, n=200, depth=20, seed=0):
    """Weight variance gain / n. Returns root mean squares after the last layer and of the first errors."""
    rng = np.random.default_rng(seed)
    a, W, slope = rng.standard_normal((n, 50)), [], []          # 50 random inputs
    for _ in range(depth):
        W.append(rng.standard_normal((n, n)) * np.sqrt(gain / n))
        z = W[-1] @ a
        a = np.maximum(z, 0)
        slope.append(z > 0)
    delta = rng.standard_normal((n, 50)) * slope[-1]            # an arbitrary error at the top
    for l in reversed(range(depth - 1)):
        delta = slope[l] * (W[l + 1].T @ delta)
    return [float(np.sqrt(np.mean(v**2))) for v in (a, delta)]

for gain in (1, 2, 4):
    print(gain, " ".join(f"{v:.2g}" for v in signals(gain)))
```

```output
1 0.00094 0.00085
2 0.97 0.62
4 9.9e+02 4.5e+02
```

The columns are the constant $c$ in $s^2 = c/n$, the size of the output and the size of the error that reaches the first layer. The inputs have size about $1$, so $0.00094$ and $990$ are close to the predicted $1/1024$ and $1024$.

![The size of the backpropagated error in each of 20 layers of width 200, relative to layer 20, on a logarithmic scale, for random networks before any training. Read from right to left, the ReLU network with weight variance 2/n keeps its errors at a steady size, variances 1/n and 4/n lose or gain a factor of roughly 700 over the 19 steps, and the sigmoid network loses far more.](../../../figures/machine-learning/neural-networks/gradient-size-by-layer.svg)

## Normalisation and shortcuts

A good start does not stop the scales from drifting as the weights change. **Batch normalisation** corrects them during training. For each unit it takes the values $z_1, \dots, z_m$ over the current minibatch, computes their mean $\mu$ and variance $v$, and outputs

$$
\tilde z_i = \gamma\,\frac{z_i - \mu}{\sqrt{v + \epsilon}} + \beta ,
$$

where $\epsilon$ is a tiny constant that avoids division by zero, and $\gamma$, $\beta$ are learned, so that the layer can still choose its own scale and offset. For the values $2, 4, 6, 8$ we have $\mu = 5$ and $v = 5$, and with $\gamma = 1$, $\beta = 0$ the outputs are about $-1.34, -0.45, 0.45, 1.34$. If all weights into the unit, and its bias, were ten times larger, $\mu$ and $\sqrt v$ would grow tenfold too, and the result would be the same apart from $\epsilon$. A badly scaled layer no longer spoils the next.

At prediction time an example should not depend on its companions, so averages collected over the training data replace $\mu$ and $v$. **Layer normalisation** avoids the issue by taking the mean and variance over the units of a layer for a single example. It behaves identically in training and use, and suits batches of any size.

A different remedy changes the architecture. A **residual connection** lets a block compute $\vec a + g(\vec a)$ instead of $g(\vec a)$. Its derivative is the identity plus that of $g$, so the error has a direct path backwards even where $g$ contributes little. For exploding gradients there is also **clipping**: if the length of the gradient exceeds a limit, rescale it to that limit and keep its direction.

## Adaptive optimisers

Plain [gradient descent](../learning-foundations/gradient-descent.md) uses one learning rate $\eta$ for all parameters, although their gradients may differ in size by orders of magnitude. **Adam** keeps, for each parameter, a moving average of its gradient $g_t$ and one of its square, both starting from $0$:

$$
m_t = \beta_1 m_{t-1} + (1-\beta_1)\,g_t, \qquad v_t = \beta_2 v_{t-1} + (1-\beta_2)\,g_t^2 .
$$

Common choices are $\beta_1 = 0.9$ and $\beta_2 = 0.999$. Starting from zero makes the first averages too small. If the gradient were constant, $m_t$ would be $(1-\beta_1^t)\,g$, which explains the corrections $\hat m_t = m_t/(1-\beta_1^t)$ and $\hat v_t = v_t/(1-\beta_2^t)$. The update is

$$
w \leftarrow w - \eta\,\frac{\hat m_t}{\sqrt{\hat v_t} + \epsilon} .
$$

**Example.** Two parameters have first gradients $100$ and $0.01$, and $\eta = 0.001$. Gradient descent moves them by $0.1$ and $0.00001$. In Adam's first step $\hat m_1 = g$ and $\hat v_1 = g^2$, so the ratio is $\pm1$ and both move by about $0.001$. The ratio has no units: $\eta$ sets directly how far a parameter moves. Now suppose a gradient is $1$ and then $-1$. After two steps $m_2 = 0.9(0.1) - 0.1 = -0.01$, so $\hat m_2 = -0.01/0.19 = -0.053$, while $\hat v_2 = 1$. The second step is only $0.053\,\eta$ long. Adam moves steadily where gradients agree and cautiously where they alternate.

Adam often works well with little tuning, but it carries no guarantee, and there are problems on which it diverges. Gradient descent with momentum, which keeps only the first average, remains a serious competitor.

## Dropout

The remedies so far help to lower the training loss. A large network may then overfit, and **dropout** acts against this. At each training step every hidden activation $h$ in the chosen layers is replaced by $0$ with probability $p$ and by $h/(1-p)$ otherwise. The mean is unchanged:

$$
\mathbb{E}[h'] = p\cdot 0 + (1-p)\,\frac{h}{1-p} = h .
$$

The next layer receives the right input on average, but cannot rely on any particular unit being there. Its variance, $h^2 p/(1-p)$, is the noise injected: with $p = 0.5$ and $h = 3$ the unit gives $0$ or $6$. At test time dropout is normally switched off, and because of the factor $1/(1-p)$ nothing else needs to change. In the limit $p \to 0$ the ordinary network returns.

## Common mistakes

**Blaming overfitting for a high training loss.** A deep network that cannot fit its *training* data has an optimisation problem, and dropout would make it worse. A useful test is to train on a handful of examples: failing to fit even those often reveals a bug, a bad learning rate or bad scaling.

**Forgetting the two modes.** Batch normalisation and dropout behave differently in training and in prediction. Leaving a network in training mode makes its predictions noisy or dependent on the batch.

**Copying a learning rate between optimisers.** In Adam $\eta$ is roughly the length of a step. In gradient descent it multiplies the gradient. The same number means different things.

**Treating ReLU as a complete cure.** Its slope is $0$ for negative inputs, and a unit whose input is negative for all training examples receives no gradient.

## Connections

The later page on recurrent networks meets the product of factors in its harshest form, because the same matrix is applied at every time step, and gated units are the answer. Transformers combine residual connections, layer normalisation, dropout and adaptive optimisers in one design. Weight decay and early stopping, described under [regularisation](../learning-foundations/overfitting-and-regularisation.md), are used alongside the methods of this page.
