---
id: machine-learning/learning-foundations/gradient-descent
title: Gradient descent
summary: Minimising a function by small steps downhill, the choice of the step, and the stochastic version used for large data.
prerequisites: [machine-learning/learning-foundations/supervised-learning, geometry/vector-and-tensor-calculus/gradient]
tags: [machine-learning, optimisation, algorithms]
aliases: [discesa del gradiente, discesa stocastica del gradiente, stochastic gradient descent]
references:
  - title: "Dive into Deep Learning: Gradient Descent"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_optimization/gd.md
    license: CC-BY-SA-4.0
    note: Checked the update rule, the effect of too small and too large a learning rate, and the remarks on local minima and scaling.
  - title: "Dive into Deep Learning: Stochastic Gradient Descent"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_optimization/sgd.md
    license: CC-BY-SA-4.0
    note: Checked the unbiased stochastic gradient, its cost per step and the need for a decreasing rate.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Training a model in [supervised learning](supervised-learning.md) means finding the parameters that make a loss small. For most models no formula gives the answer, but we can ask a local question: standing at the present parameters, in which direction does the loss fall fastest? Gradient descent takes a small step that way and asks again. A walker in fog who can feel only the slope underfoot would go down a hill in the same manner, with the same two worries: how long a step to take, and whether the hollow reached at the end is the lowest one.

## The update rule

Let $f(\vec w)$ be a differentiable function of $d$ parameters. The [gradient](../../geometry/vector-and-tensor-calculus/gradient.md) $\nabla f$ points in the direction of steepest increase, so we step against it. From a starting point $\vec w_0$,

$$
\vec w_{t+1} = \vec w_t - \eta\,\nabla f(\vec w_t), \qquad t = 0, 1, 2, \dots
$$

The number $\eta > 0$ is the step size, called the learning rate in machine learning. The length of the step is $\eta\,\|\nabla f\|$, so with a fixed $\eta$ the steps shorten as the ground flattens. One stops when the gradient is small, when the loss has ceased to improve, or after a fixed number of steps.

## Why a small enough step goes downhill

Suppose the gradient cannot change too abruptly: there is a constant $\beta$ with $\|\nabla f(\vec u) - \nabla f(\vec v)\| \le \beta\,\|\vec u - \vec v\|$ for all $\vec u, \vec v$. Integrating the slope along a step $\vec s$ gives

$$
f(\vec w + \vec s) - f(\vec w) = \int_0^1 \nabla f(\vec w + \tau\vec s)\cdot\vec s\,\dd\tau \le \nabla f(\vec w)\cdot\vec s + \frac{\beta}{2}\|\vec s\|^2 ,
$$

because the gradient at $\vec w + \tau\vec s$ differs from the one at $\vec w$ by at most $\beta\tau\|\vec s\|$, and $\int_0^1 \beta\tau\,\dd\tau = \beta/2$. Now put $\vec s = -\eta\nabla f(\vec w)$:

$$
f(\vec w_{t+1}) \le f(\vec w_t) - \eta\left(1 - \frac{\beta\eta}{2}\right)\|\nabla f(\vec w_t)\|^2 .
$$

For $0 < \eta < 2/\beta$ the bracket is positive, and each step lowers $f$ unless the gradient is already zero. Adding these inequalities over all steps shows more: if $f$ is bounded below, the sum of all the $\|\nabla f(\vec w_t)\|^2$ is finite, so the gradients tend to zero.

That is a guarantee about the slope, not about the value. If $f$ is convex, a point of zero gradient is a global minimum. Otherwise the walk may approach a local minimum or a saddle point, depending on the start, or even run off to infinity while the slope fades.

## A worked example with one parameter

Fit $\hat y = wx$ to the two examples $(1, 1)$ and $(2, 3)$, with half the squared error as loss, averaged over the data (the factor one half cancels the 2 of the derivative and does not move the minimum):

$$
L(w) = \frac12\left[\frac{(w-1)^2}{2} + \frac{(2w-3)^2}{2}\right], \qquad L'(w) = \frac{(w-1) + 2(2w-3)}{2} = \frac{5w - 7}{2} .
$$

The minimum is at $w^* = 7/5 = 1.4$. Subtracting $w^*$ from both sides of the update shows what happens to the error:

$$
w_{t+1} - 1.4 = (1 - 2.5\,\eta)(w_t - 1.4) .
$$

Each step multiplies the error by the same factor $1 - 2.5\eta$. Starting at $w_0 = 0$ with $\eta = 0.2$ the factor is $0.5$, and the iterates are $0.7$, $1.05$, $1.225$, $1.3125$. With $\eta = 0.4$ the factor is zero and one step lands on the minimum. With $\eta = 0.6$ it is $-0.5$: the iterates jump from side to side but still converge. At $\eta = 0.8$ the factor is $-1$ and they bounce for ever between $0$ and $2.8$. With $\eta = 0.9$ it is $-1.25$, and the error grows: $3.15$, then $-0.7875$. The threshold agrees with the general bound, since here $\beta = L'' = 2.5$ and $2/\beta = 0.8$.

![Panel (a) shows the loss of the example with steps from w = 0: at rate 0.2 the round points slide towards the minimum at 1.4, at rate 0.9 the square points jump across it and climb. Panel (b) shows level curves of an elongated bowl, on which the path from (10, 3) zigzags across the narrow direction while it advances slowly along the wide one.](../../../figures/machine-learning/learning-foundations/gradient-descent-steps.svg)

## Several parameters and narrow valleys

With more than one parameter the directions compete. Take $f(a, b) = \tfrac12(a^2 + 10b^2)$, whose gradient is $(a, 10b)$. One step multiplies $a$ by $1 - \eta$ and $b$ by $1 - 10\eta$. Stability in $b$ demands $\eta < 0.2$, and that limit also holds back $a$, which could have used a rate near $1$. In panel (b), with $\eta = 0.18$, the factors are $0.82$ and $-0.8$.

The best fixed rate makes the two factors equal in size, $1 - \eta = 10\eta - 1$, so $\eta = 2/11$ and both have magnitude $9/11 \approx 0.818$. Reducing the error a thousandfold then takes $\ln 1000/\ln(11/9) \approx 34.4$, that is 35 steps. For a quadratic with largest and smallest curvatures in the ratio $\kappa$, the same calculation gives the factor $(\kappa - 1)/(\kappa + 1)$. When $\kappa = 1$ the bowl is round and one step suffices; when $\kappa$ is large the factor is close to $1$ and progress is slow.

This is why features are usually brought to comparable scales before training. A feature measured in millimetres and another in kilometres produce just such a valley, and rescaling them removes much of it without touching the algorithm.

## The stochastic version

In learning, the function to minimise is an average over $n$ examples, $L(\vec w) = \frac1n\sum_i \ell_i(\vec w)$, and one exact gradient requires a pass over all of them. Stochastic gradient descent picks an example $i$ uniformly at random and uses its gradient alone:

$$
\vec w_{t+1} = \vec w_t - \eta_t\,\nabla \ell_i(\vec w_t), \qquad \mathbb{E}_i[\nabla\ell_i(\vec w)] = \frac1n\sum_{i=1}^n\nabla\ell_i(\vec w) = \nabla L(\vec w) .
$$

The step is right on average, and its cost does not grow with $n$. The price is noise. In the example, at the minimum $w = 1.4$ the two separate gradients are $w - 1 = 0.4$ and $4w - 6 = -0.4$. Their mean is zero but neither is, so the iterate keeps moving.

How far does it wander? Write $e = w - 1.4$. The two possible updates are $e \to (1-\eta)e - 0.4\eta$ and $e \to (1 - 4\eta)e + 0.4\eta$. Once the process has settled, the mean of $e$ is zero and its variance $V$ no longer changes, which gives $V = \tfrac12\left[(1-\eta)^2 + (1-4\eta)^2\right]V + 0.16\eta^2$, hence

$$
V = \frac{0.16\,\eta}{5 - 8.5\,\eta} .
$$

The typical error is $\sqrt V \approx 0.062$ for $\eta = 0.1$ and $0.018$ for $\eta = 0.01$. A simulation agrees:

```python
import random

data = [(1, 1), (2, 3)]

def sgd_spread(rate, steps=200_000, seed=1):
    rng, w, total, count = random.Random(seed), 0.0, 0.0, 0
    for t in range(steps):
        x, y = rng.choice(data)
        w -= rate * x * (w * x - y)
        if t >= 5000:                 # skip the approach to the minimum
            total += (w - 1.4) ** 2
            count += 1
    return (total / count) ** 0.5

for rate in (0.1, 0.01):
    print(rate, round(sgd_spread(rate), 3))
```

```output
0.1 0.062
0.01 0.018
```

A smaller rate wanders less but approaches more slowly, so rates are commonly lowered during training. For suitable convex problems, schedules with $\sum\eta_t = \infty$ and $\sum\eta_t^2 < \infty$, such as $\eta_t \propto 1/t$, give convergence: the first condition lets the iterate travel any distance, the second damps the noise. In practice one averages the gradients of a minibatch of $m$ examples. With independent draws this divides the variance of the gradient by $m$, and it uses parallel hardware well.

## Common mistakes

A loss that rises or oscillates wildly is often a sign that the rate is too large, not that the program needs more steps. The converse error is to take a flat loss curve as proof of a minimum: a tiny rate, a plateau or a saddle looks the same. The noise in stochastic descent does not vanish at a constant rate, except in special cases such as a model that fits every example exactly, where all the separate gradients are zero together. Finally, gradient descent minimises the training loss. Whether the result predicts well on new data is a separate question.

## Where it is used

[Linear regression](../classical-models/linear-regression.md) has a closed solution, and descent is an alternative when the number of features is large. [Logistic regression](../classical-models/logistic-regression.md) has none in general, but its loss is convex, so descent cannot settle at a point that is not a global minimum. Neural networks are trained with stochastic variants on non-convex losses, and backpropagation is the method that supplies their gradients.
