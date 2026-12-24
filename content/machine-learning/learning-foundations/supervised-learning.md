---
id: machine-learning/learning-foundations/supervised-learning
title: Supervised learning
summary: Learning a rule from labelled examples by minimising a loss, for regression and classification.
prerequisites: [probability-and-statistics/probability/random-variables]
tags: [machine-learning, regression, classification]
aliases: [apprendimento supervisionato, empirical risk minimisation]
references:
  - title: "Dive into Deep Learning, Introduction"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_introduction/index.md
    license: CC-BY-SA-4.0
    note: Checked the definition of supervised learning, regression against classification, and decisions with unequal costs.
  - title: "Dive into Deep Learning, Generalization"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-regression/generalization.md
    license: CC-BY-SA-4.0
    note: Checked the IID assumption and the definitions of training error and generalisation error.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some rules are easy to use and hard to write down. A person can tell a spam message from a real one, but would struggle to list the exact conditions. Supervised learning replaces writing the rule by showing examples: a collection of inputs, each with the right answer attached. A procedure then searches a family of candidate rules for one that agrees well with the examples, in the hope that it will also answer well on inputs nobody has labelled. "Supervised" refers to the answers, which act as a teacher.

## The ingredients

An example is a pair $(x, y)$. The input $x$ collects the features, one or more measured quantities; $y$ is the label, the answer we want. If $y$ is a number for which distance makes sense, such as a price, the task is **regression**. If $y$ is one of a finite set of categories, such as spam or not spam, it is **classification**.

Four things define a learning problem.

1. **Training data** $(x_1, y_1), \dots, (x_n, y_n)$.
2. **A source.** The pairs are assumed to be independent draws of a pair of [random variables](../../probability-and-statistics/probability/random-variables.md) $(X, Y)$ with an unknown joint distribution, and future inputs are assumed to come from the same distribution. The label may be random even when $x$ is known: two houses with the same features can sell at different prices.
3. **A family of rules** $\mathcal H$, functions $h$ that turn an input into a prediction $h(x)$. For example, all lines $h(x) = wx$, one for each value of the parameter $w$.
4. **A loss** $\ell(h(x), y) \ge 0$ that says how bad the prediction $h(x)$ is when the truth is $y$. Usual choices are the squared loss $(h(x) - y)^2$ for regression, and for classification the 0-1 loss, which is 1 for a wrong class and 0 for the right one.

## Risk and empirical risk

What we want small is the expected loss on a new example, called the risk:

$$
R(h) = \mathbb{E}\big[\ell(h(X), Y)\big]
$$

It cannot be computed, because the distribution is unknown. What can be computed is the average loss on the training data, the empirical risk:

$$
\hat R(h) = \frac1n \sum_{i=1}^n \ell(h(x_i), y_i)
$$

Empirical risk minimisation chooses the $\hat h$ in $\mathcal H$ that makes $\hat R$ smallest. The reason is that for a rule $h$ fixed before seeing the data, linearity of expectation gives $\mathbb{E}[\hat R(h)] = R(h)$, and the variance of the average is $\operatorname{Var}(\ell)/n$ when it exists, so with many examples $\hat R(h)$ is probably close to $R(h)$.

There is a catch. The chosen $\hat h$ was not fixed in advance; it was picked because it does well on these very examples. For any fixed $h$ we have $\hat R(\hat h) \le \hat R(h)$. Take expectations over the training data, and then choose the $h$ of smallest risk, supposing one exists:

$$
\mathbb{E}\big[\hat R(\hat h)\big] \;\le\; \min_{h \in \mathcal H} R(h) \;\le\; \mathbb{E}\big[R(\hat h)\big]
$$

The second inequality holds because no member of $\mathcal H$ has less risk than the minimum. So the training error of the learned rule is, on average, an optimistic estimate of its true risk.

## Regression by hand

Take four examples, $(1,2)$, $(2,3)$, $(3,5)$, $(4,8)$, the family $h(x) = wx$ and the squared loss. The empirical risk is a parabola in $w$:

$$
\hat R(w) = \frac14\sum_i (y_i - w x_i)^2
$$

Its derivative vanishes when $\sum_i x_i (y_i - w x_i) = 0$, that is

$$
w = \frac{\sum x_i y_i}{\sum x_i^2} = \frac{2 + 6 + 15 + 32}{1 + 4 + 9 + 16} = \frac{55}{30} \approx 1.833
$$

The errors $y_i - w x_i$ are $0.17$, $-0.67$, $-0.50$ and $0.67$, and the smallest empirical risk is $0.292$. For comparison, the family of constant rules $h(x) = c$ does best with the mean label $c = 4.5$ and has empirical risk $21/4 = 5.25$. The input is clearly informative.

## Classification by hand

Now let $x$ take the values 1 to 8 with labels $0, 1, 0, 0, 1, 1, 0, 1$. The family consists of thresholds: predict 1 when $x > t$, and 0 otherwise. The rule changes only when $t$ passes a data point, so it is enough to try one $t$ in each gap and one beyond each end.

```python
labels = {1: 0, 2: 1, 3: 0, 4: 0, 5: 1, 6: 1, 7: 0, 8: 1}

def total_loss(t, miss=1, false_alarm=1):
    loss = 0
    for x, y in labels.items():
        if y == 1 and x <= t:
            loss += miss
        if y == 0 and x > t:
            loss += false_alarm
    return loss

thresholds = [k + 0.5 for k in range(9)]
print([total_loss(t) for t in thresholds])
print([total_loss(t, miss=4) for t in thresholds])
```

```output
[4, 3, 4, 3, 2, 3, 4, 3, 4]
[4, 3, 7, 6, 5, 9, 13, 12, 16]
```

With the 0-1 loss the best threshold lies between 4 and 5 and makes 2 errors out of 8, at $x = 2$ and $x = 7$. No threshold reaches 0. If missing a 1 costs four times as much as a false alarm, the second line shows that the best threshold moves down, between 1 and 2, where nothing is missed at the price of three false alarms. The data are the same; the loss decides what "best" means.

![(a) The best line through the origin for four points, with slope 1.833; the dashed segments are the errors whose squares are averaged. (b) The labels of eight points and the number of training errors as the threshold moves: a step function with its minimum of 2 between 4 and 5.](../../../figures/machine-learning/learning-foundations/empirical-risk-minimisation.svg)

The figure also shows why the 0-1 loss is awkward to minimise. It is flat between data points, so its derivative is zero wherever it exists and says nothing about which way to move. With one parameter one can try all the gaps, but with many this becomes unworkable. In practice one often minimises a smoother substitute, such as the logarithmic loss $-\ln p$, where $p$ is the probability the model gave to the correct class.

## The best possible rule

Suppose the distribution were known and any function allowed. What would the best prediction be? Fix the input $x$ and let $m = \mathbb{E}[Y \mid X = x]$ be the mean label among examples with that input. For a prediction $a$,

$$
\mathbb{E}\big[(a - Y)^2 \mid X = x\big] = (a - m)^2 + \operatorname{Var}(Y \mid X = x)
$$

This follows by writing $a - Y = (a - m) + (m - Y)$ and noting that the cross term $2(a-m)\,\mathbb{E}[m - Y \mid X = x]$ is zero. The first term vanishes for $a = m$, and the second cannot be influenced. With the squared loss the ideal rule is thus the conditional mean, and its remaining risk is the noise in the labels.

With the 0-1 loss, predicting class $a$ costs $1 - P(Y = a \mid X = x)$, so the ideal rule names the most probable class. With unequal costs, let $p = P(Y = 1 \mid X = x)$: predicting 0 costs $p\,c_\text{miss}$ on average and predicting 1 costs $(1-p)\,c_\text{false}$. Predicting 1 is better when

$$
p > \frac{c_\text{false}}{c_\text{false} + c_\text{miss}}
$$

For equal costs this is $1/2$. For $c_\text{miss} = 4\,c_\text{false}$ it drops to $1/5$, in line with the shift seen in the example.

As a check, let the label be fully determined by the input, $Y = g(X)$. Then the variance is zero and the ideal rule has risk zero. If instead $Y$ is independent of $X$, the conditional mean is the same constant for every $x$, and no rule can do better than ignoring the input.

## Common mistakes

**Judging a rule by its training loss.** A table that stores every example and returns its label has zero training loss if no input appears with two different labels, and has learned nothing about other inputs. New data are needed for an honest judgement.

**Forgetting the assumption about the source.** Everything above assumes that future inputs come from the same distribution as the training data. A rule trained on one hospital's images may fail at another, however many examples it saw.

**Treating class numbers as quantities.** Coding cat, dog and horse as 1, 2, 3 and using the squared loss tells the learner that a dog lies between a cat and a horse.

**Reading cause into prediction.** A rule can predict well from a feature that merely accompanies the label. Changing that feature need not change the outcome.

## Where it leads

[Linear regression](../classical-models/linear-regression.md) extends the worked example to several features, and [gradient descent](gradient-descent.md) finds the minimum when no formula exists. The gap between training loss and risk is the subject of [overfitting and regularisation](overfitting-and-regularisation.md), and [model evaluation](model-evaluation-and-cross-validation.md) explains how to measure it.
