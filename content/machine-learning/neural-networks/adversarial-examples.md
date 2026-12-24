---
id: machine-learning/neural-networks/adversarial-examples
title: Adversarial examples
summary: Tiny changes to an input that fool a network, why they exist and how to resist them.
prerequisites: [machine-learning/neural-networks/training-deep-networks]
tags: [machine-learning, neural-networks, robustness]
aliases: [esempi avversari, esempi avversariali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'Adversarial Examples on Object Recognition: A Comprehensive Survey'
    author: Alex Serban, Erik Poll, Joost Visser
    url: https://arxiv.org/abs/2008.04094
    license: CC-BY-4.0
    note: Checked the linearity hypothesis, the fast gradient sign formula and projected gradient descent (Section 6.1.1), adversarial training and certified defences.
---

A classifier can be right on almost every photograph in its test set and still change its answer when each pixel of one photograph is altered by an amount too small to see. An input altered on purpose in this way is called an adversarial example. The explanation is less mysterious than the effect. A test set measures the average behaviour on typical inputs, whereas an adversary looks for the worst input in a small neighbourhood. In a space with many dimensions the worst case can be very far from the average case, because many tiny changes can all be made to push in the same direction.

## What is being asked

Let $x \in \mathbb R^d$ be an input with correct label $y$, and let $L(x, y)$ be the loss of a trained classifier. Fix a budget $\varepsilon > 0$ and a way to measure the size of a change $\delta$. The most common choice is the largest change of any single coordinate, $\|\delta\|_\infty = \max_i |\delta_i|$. An **adversarial example** for $x$ is a point $x + \delta$ with $\|\delta\|_\infty \le \varepsilon$ that the classifier labels wrongly, although a person would still give it the label $y$.

The last condition matters. The budget is meant to be small enough that the true label cannot change, and this is a statement about the task, not about the network. The **robust accuracy** at budget $\varepsilon$ is the fraction of test inputs for which *no* allowed $\delta$ causes an error. Since $\delta = 0$ is allowed, it can never exceed the ordinary accuracy.

## The linear case, solved exactly

Take two classes and a linear score $z = w\cdot x + b$, with the positive class predicted when $z > 0$. A change $\delta$ moves the score by $w\cdot\delta = \sum_i w_i\delta_i$. Each term can be chosen separately, and with $|\delta_i| \le \varepsilon$ the smallest value of $w_i\delta_i$ is $-\varepsilon|w_i|$, reached at $\delta_i = -\varepsilon\,\mathrm{sign}(w_i)$. Hence

$$
\min_{\|\delta\|_\infty\le\varepsilon} w\cdot(x+\delta) + b = z - \varepsilon\,\|w\|_1, \qquad \|w\|_1 = \sum_i |w_i| .
$$

A point with positive score resists every change of size $\varepsilon$ exactly when $z > \varepsilon\|w\|_1$.

Compare this with random noise. If each $\delta_i$ is $+\varepsilon$ or $-\varepsilon$ with equal probability, independently, the change of score has mean zero and standard deviation $\varepsilon\sqrt{\sum_i w_i^2}$. With all $|w_i| = 1$ the typical random change is $\varepsilon\sqrt d$ and the worst one is $\varepsilon d$. For $d = 10\,000$ inputs and $\varepsilon = 0.01$ these are $1$ and $100$. The model is steady under noise and fragile under a chosen change of the same size per coordinate, and the gap widens with the dimension.

## Worked example with four inputs

Let $w = (2, -3, 1, -2)$, $b = 0$ and $x = (0.6, 0.3, 0.5, 0.2)$. The score is $1.2 - 0.9 + 0.5 - 0.4 = 0.4$, so the prediction is positive, with logistic probability $1/(1+e^{-0.4}) = 0.599$.

Here $\|w\|_1 = 8$, so the prediction survives as long as $\varepsilon < 0.4/8 = 0.05$. Choose $\varepsilon = 0.06$. The worst change subtracts $0.06$ where the weight is positive and adds it where the weight is negative, giving $x' = (0.54, 0.36, 0.44, 0.26)$. The new score is

$$
1.08 - 1.08 + 0.44 - 0.52 = -0.08 = 0.4 - 0.06\cdot 8 ,
$$

and the class flips, with probability $0.480$. There are $16$ ways to choose the four signs. At $\varepsilon = 0.06$ a pattern flips the class only if it lowers the score by more than $0.4$, that is if $\sum_i s_iw_i < -6.67$. The most negative sum is $-8$ and the next is $-6$, so exactly one pattern in $16$ succeeds.

![Score of the four-input example against the size of the change, for all 16 sign patterns, some of which coincide. The one pattern that opposes every weight reaches the decision boundary at 0.05, before any other. The fan of the remaining patterns shows how mild an arbitrary change of the same size is by comparison.](../../../figures/machine-learning/neural-networks/adversarial-sign-patterns.svg)

## Networks: the gradient takes the place of the weights

A deep network is not linear, but near a point where it is differentiable the loss is approximately

$$
L(x+\delta, y) \approx L(x,y) + \nabla_x L(x,y)\cdot\delta .
$$

The argument above, applied to this approximation and with the aim of raising the loss, gives $\delta = \varepsilon\,\mathrm{sign}(\nabla_x L)$. This is the **fast gradient sign method**. The gradient with respect to the input comes from the same backward pass that gives the gradient with respect to the weights, which is [backpropagation](backpropagation.md) carried one step further.

The approximation is good only for small $\delta$. A stronger search takes several small steps and, after each, moves every coordinate back into the interval $[x_i-\varepsilon, x_i+\varepsilon]$. This is projected gradient ascent. It has no guarantee of reaching the largest loss in the box, so failing to find an adversarial example this way does not prove that none exists.

Examples built for one network often fool another trained on similar data. Keeping the weights secret is therefore weak protection.

## Useful but fragile features

Fragility need not be a fault of training: it can follow from the data. Suppose, as an invented example, that $y = \pm1$ and that a strong feature equals $y$ with probability $0.9$ and $-y$ otherwise. There are also $100$ weak features, independent given $y$ and normally distributed with mean $0.2y$ and standard deviation $1$. The average of the weak features has mean $0.2y$ and standard deviation $0.1$, so its sign equals $y$ with probability $\Phi(2) = 0.977$, where $\Phi$ is the standard normal distribution function. A learner that wants accuracy should rely on the weak features.

Now allow changes of $\varepsilon = 0.4$ per feature. The adversary shifts all weak features against $y$, their mean becomes $-0.2y$, and the accuracy drops to $\Phi(-2) = 0.023$. The strong feature, being $\pm1$, keeps its sign, and a classifier using it alone still scores $0.9$. In this example robustness costs ordinary accuracy: $0.9$ instead of at least $0.977$.

## Defences

**Adversarial training** replaces the usual objective by

$$
\min_\theta\ \frac1n\sum_{i=1}^n\ \max_{\|\delta\|_\infty\le\varepsilon} L_\theta(x_i+\delta, y_i) .
$$

In each step of training one searches for a bad $\delta$ for the current network and then updates the weights on the altered input. With an inner search of $k$ gradient steps, a training step costs roughly $k+1$ times as much. For a linear model with logistic loss the inner maximum is known: with labels $y=\pm1$ it equals $\ln(1+e^{-(yz-\varepsilon\|w\|_1)})$. In the worked example the loss for the positive label rises from $\ln(1+e^{-0.4}) = 0.513$ to $\ln(1+e^{0.08}) = 0.734$. The term $\varepsilon\|w\|_1$ acts like a [penalty on large weights](../learning-foundations/overfitting-and-regularisation.md), but it is subtracted from the margin and stops mattering for points classified with much room to spare.

**Certified defences** prove something instead of testing it. If a change of size $\varepsilon$ can alter each class score by at most $c$, and the best score leads the second best by more than $2c$, no allowed change can alter the prediction: the leader loses at most $c$ and a rival gains at most $c$. The difficulty is that easily computed bounds $c$ for deep networks tend to be far too large.

## Common mistakes

- **Testing with a weak search.** A defence can make the gradient useless, for example by rounding the inputs, without removing the adversarial examples. Accuracy against one method is only an upper bound on robust accuracy.
- **Quoting robustness without a budget.** The claim has meaning only with a norm, a value of $\varepsilon$ and the scale of the inputs. Resistance to small changes per pixel says little about rotations or occlusions.
- **Treating random noise as a test.** The example shows that $15$ patterns out of $16$ may be harmless.
- **Reading confidence as safety.** The softmax probability is computed by the same network and can be high on an adversarial example.

## Connections

The page uses the gradients and training loop of [training deep networks](training-deep-networks.md) and applies to any differentiable model, including linear ones. Where someone gains from a wrong prediction, as in spam filtering or malware detection, the classifier should be treated as one fallible component among several.
