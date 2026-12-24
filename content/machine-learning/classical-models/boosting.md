---
id: machine-learning/classical-models/boosting
title: Boosting
summary: Adding weak models one after another, each correcting the errors of those before.
prerequisites: [machine-learning/classical-models/decision-trees-and-random-forests, machine-learning/learning-foundations/gradient-descent]
tags: [machine-learning, classification, ensembles]
aliases: [potenziamento, AdaBoost, gradient boosting]
references:
  - title: "AdaBoost"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/AdaBoost
    license: CC-BY-SA-4.0
    note: Checked the authors and year, the vote as half the log-odds of the weighted error, the exponential loss and its sensitivity to outliers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A very simple rule, such as a single yes-or-no question about one feature, usually predicts badly but better than a coin. Boosting turns many such **weak learners** into one accurate model by training them in sequence. Each new learner is made to concentrate on what its predecessors got wrong, and the final prediction is a weighted sum of all of them. This differs from a [random forest](decision-trees-and-random-forests.md), whose trees are grown independently and averaged to reduce variance. Boosting starts from models that are too simple and mainly reduces their bias.

## AdaBoost

Let the training set be $(x_1,y_1),\dots,(x_n,y_n)$ with $y_i\in\{-1,+1\}$. AdaBoost, formulated by Yoav Freund and Robert Schapire in 1995, keeps a weight $w_i$ on each example, initially $1/n$. In round $t$ it does the following.

1. Choose a weak classifier $h_t$, with values $\pm1$, that has a small weighted error $\varepsilon_t=\sum_{i:\,h_t(x_i)\ne y_i} w_i$.
2. Give it the vote $\alpha_t = \tfrac12\ln\dfrac{1-\varepsilon_t}{\varepsilon_t}$.
3. Multiply each weight by $e^{-\alpha_t y_i h_t(x_i)}$, then divide all of them by their sum $Z_t$.

The product $y_ih_t(x_i)$ is $+1$ for a correct answer and $-1$ for a mistake, so mistakes gain weight and correct answers lose it. The result is the sign of $F(x)=\sum_t \alpha_t h_t(x)$. We assume $0<\varepsilon_t<\tfrac12$: at $\varepsilon_t=\tfrac12$ the vote is zero, and at $\varepsilon_t=0$ one weak classifier already fits the training set.

## Three rounds by hand

Eight points at $x=1,\dots,8$ have labels $+,+,-,-,+,+,-,-$. The weak learners are decision stumps, which cut the line once and answer one sign on each side. A single cut makes at least two mistakes here.

**Round 1.** Weights are $1/8$. The stump "$+$ below $2.5$, $-$ above" is wrong at points 5 and 6, so $\varepsilon_1=1/4$ and $\alpha_1=\tfrac12\ln 3=0.549$. The six correct weights are multiplied by $1/\sqrt3$ and the two wrong ones by $\sqrt3$. After normalisation they are $1/12$ and $1/4$.

**Round 2.** The stump "$+$ below $6.5$, $-$ above" is now best. It is wrong at points 3 and 4, so $\varepsilon_2=2/12=1/6$ and $\alpha_2=\tfrac12\ln5=0.805$. The new weights are $1/4$ at points 3 and 4, $3/20$ at 5 and 6, and $1/20$ at the other four.

**Round 3.** The stump "$-$ below $4.5$, $+$ above" is wrong at points 1, 2, 7 and 8, which have total weight $4/20$. Hence $\varepsilon_3=1/5$ and $\alpha_3=\tfrac12\ln4=0.693$.

Adding the votes gives $0.549+0.805-0.693=+0.66$ at points 1 and 2, $-0.549+0.805-0.693=-0.44$ at 3 and 4, $-0.549+0.805+0.693=+0.95$ at 5 and 6, and $-0.549-0.805+0.693=-0.66$ at 7 and 8. All eight signs are right, although each stump erred at least twice.

![Weights and cuts in three rounds of AdaBoost on eight points. Points missed in one round carry a taller bar in the next, and the sum of the three weighted votes has the correct sign at every point.](../../../figures/machine-learning/classical-models/adaboost-weights.svg)

After every update the points just missed carry total weight exactly one half: in round 2, points 5 and 6 have $1/4+1/4$. The previous stump would therefore have weighted error $\tfrac12$, so the next learner must find something new.

The program repeats the calculation and searches all the stumps.

```python
from math import exp, log

y = [1, 1, -1, -1, 1, 1, -1, -1]
n = len(y)
w, F = [1 / n] * n, [0] * n
for t in range(3):
    best = None
    for cut in range(n + 1):
        for sign in (1, -1):
            h = [sign if i < cut else -sign for i in range(n)]
            err = sum(wi for wi, a, b in zip(w, h, y) if a != b)
            if best is None or err < best[0] - 1e-12:
                best = err, cut, h
    err, cut, h = best
    alpha = 0.5 * log((1 - err) / err)
    F = [f + alpha * a for f, a in zip(F, h)]
    w = [wi * exp(-alpha * a * b) for wi, a, b in zip(w, h, y)]
    Z = sum(w)
    w = [wi / Z for wi in w]
    wrong = sum(f * b <= 0 for f, b in zip(F, y))
    print(f"cut {cut + 0.5} error {err:.3f} vote {alpha:.3f} Z {Z:.3f} wrong {wrong}")
```

```output
cut 2.5 error 0.250 vote 0.549 Z 0.866 wrong 2
cut 6.5 error 0.167 vote 0.805 Z 0.745 wrong 2
cut 4.5 error 0.200 vote 0.693 Z 0.800 wrong 0
```

## Why the training error falls

Unrolling the weight updates over $T$ rounds gives the final weight $w_i = \dfrac{e^{-y_iF(x_i)}}{n\,Z_1Z_2\cdots Z_T}$. The final weights sum to $1$, hence

$$
\frac1n\sum_{i=1}^n e^{-y_iF(x_i)} = \prod_{t=1}^T Z_t .
$$

A misclassified example has $y_iF(x_i)\le0$ and contributes at least $1$ to the sum, so the fraction of training mistakes is at most $\prod Z_t$. In each round the correct examples have weight $1-\varepsilon_t$ and the others $\varepsilon_t$, so

$$
Z_t = (1-\varepsilon_t)e^{-\alpha_t}+\varepsilon_t e^{\alpha_t}.
$$

The derivative with respect to $\alpha_t$ vanishes when $e^{2\alpha_t}=(1-\varepsilon_t)/\varepsilon_t$, which is the vote used above, and then $Z_t=2\sqrt{\varepsilon_t(1-\varepsilon_t)}$. Writing $\varepsilon_t=\tfrac12-\gamma_t$, this is $\sqrt{1-4\gamma_t^2}\le e^{-2\gamma_t^2}$. If every weak learner beats chance by at least a fixed $\gamma>0$ on the weights it is given, the training error is at most $e^{-2\gamma^2T}$.

For the example, the bound after three rounds is $0.866\cdot0.745\cdot0.8=0.516$, and the actual error is $0$. The bound is valid but loose. It also concerns the training set only.

## Gradient boosting

The derivation shows that AdaBoost lowers an exponential loss by adding one function at a time. The same plan works with other losses. **Gradient boosting** treats the vector of predictions $(F(x_1),\dots,F(x_n))$ as the variable in [gradient descent](../learning-foundations/gradient-descent.md). For the loss $\tfrac12\sum(y_i-F(x_i))^2$, the negative gradient with respect to $F(x_i)$ is the residual $y_i-F(x_i)$. Moving the predictions directly along it would say nothing about new inputs, so one fits a small regression tree $h$ to the residuals and updates $F\leftarrow F+\nu h$, with a **learning rate** $0<\nu\le1$.

Take $x=1,\dots,6$ with targets $2,2,5,5,11,11$, stumps, and $\nu=1$. Start with the mean, $6$. The residuals are $-4,-4,-1,-1,5,5$ and their sum of squares is $84$. The best cut is at $4.5$, with means $-2.5$ and $5$, and leaves residuals $-1.5,-1.5,1.5,1.5,0,0$, with sum of squares $9$. The next best cut is at $2.5$, with means $-1.5$ and $0.75$, and leaves $2.25$. With $\nu=\tfrac12$, the first step would reach $27.75$ and not $9$. Smaller steps need more trees, but in practice they often generalise better.

The size of the trees sets which effects the sum can represent. Stumps use one feature each, so a sum of stumps is a sum of functions of single features and cannot express an interaction, such as a drug that helps only above a certain age. A tree with two levels of splits can combine two features along a path, and deeper trees can combine more. This is a reason to tune the depth and not to use stumps by default.

## Common mistakes

- **Adding rounds without watching a validation set.** A random forest does not usually get worse with more trees, but a boosted model can overfit as its complexity grows. The number of rounds is a hyperparameter, chosen together with $\nu$ and the depth of the trees by [cross-validation](../learning-foundations/model-evaluation-and-cross-validation.md).
- **Ignoring wrong labels.** The exponential loss grows quickly for an example that is persistently misclassified, so AdaBoost can put great weight on a mislabelled one. Losses that grow more slowly are less affected.
- **Expecting the rounds to run in parallel.** Each depends on the one before. The search for a split within one tree can still be parallelised.
- **Boosting strong learners.** A deep tree may fit the training set in one round, leaving nothing to correct. Shallow trees are the normal choice.

## Connections

[Decision trees](decision-trees-and-random-forests.md) supply the usual weak learners, and [logistic regression](logistic-regression.md) supplies another loss for gradient boosting in classification. The sum $\sum_t\alpha_th_t$ is also a linear classifier whose features are the weak learners, chosen one at a time. The gap between training error and error on new data is the subject of [statistical learning theory](../learning-foundations/statistical-learning-theory.md).
