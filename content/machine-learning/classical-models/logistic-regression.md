---
id: machine-learning/classical-models/logistic-regression
title: Logistic regression
summary: Predicting the probability of a class with a linear model passed through a sigmoid.
prerequisites: [machine-learning/classical-models/linear-regression, machine-learning/learning-foundations/gradient-descent]
tags: [machine-learning, classification, probability]
aliases: [regressione logistica, modello logit]
references:
  - title: "Dive into Deep Learning: Softmax Regression"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-classification/softmax-regression.md
    license: CC-BY-SA-4.0
    note: Checked the likelihood argument, the cross-entropy loss, its gradient (prediction minus label) and the softmax for several classes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Will this customer cancel, is this message spam, does this scan show a fracture? The answer is yes or no, but a useful model says how sure it is. [Linear regression](linear-regression.md) computes a score that can be any real number, so it cannot serve as a probability directly. Logistic regression keeps the linear score and bends it into the interval between $0$ and $1$ with an S-shaped function. Despite the name it is a method for classification: what it regresses on the inputs is the probability of a class.

## The model

Label the classes $y = 0$ and $y = 1$. For an input $\vec x$ compute the score $z = \vec w\cdot\vec x + b$ and pass it through the logistic sigmoid:

$$
p(\vec x) = P(y = 1 \mid \vec x) = \sigma(z), \qquad \sigma(z) = \frac{1}{1 + e^{-z}} .
$$

The sigmoid increases from $0$ to $1$, equals $1/2$ at $z = 0$, and satisfies $\sigma(-z) = 1 - \sigma(z)$. Solving for $z$ shows what the score means:

$$
z = \ln\frac{p}{1 - p} .
$$

The ratio $p/(1-p)$ is the odds of class $1$, so the model assumes that the logarithm of the odds is a linear function of the features. Raising $x_j$ by one unit with the others fixed adds $w_j$ to the log-odds and multiplies the odds by $e^{w_j}$. The effect on the probability itself depends on where one starts: it is largest near $p = 1/2$ and small near the ends.

If we predict class $1$ whenever $p > 1/2$, the boundary is the set $\vec w\cdot\vec x + b = 0$, a straight line for two features and a hyperplane in general. The sigmoid does not curve the boundary; it only grades the confidence on either side. The threshold $1/2$ is a choice. If a false alarm costs $c_0$ and a missed case $c_1$, predicting $1$ is the cheaper option when $(1-p)c_0 < p\,c_1$, that is when $p > c_0/(c_0 + c_1)$.

## The loss

Which weights are best? Suppose the labels are independent given the inputs. The model gives the observed label $y_i$ the probability $p_i$ if $y_i = 1$ and $1 - p_i$ if $y_i = 0$. We choose the weights that make the whole set of observed labels most probable. A product of many small numbers is awkward, so we take minus its logarithm and divide by $n$:

$$
L(\vec w, b) = -\frac1n\sum_{i=1}^n\Big[y_i\ln p_i + (1 - y_i)\ln(1 - p_i)\Big] .
$$

This is the cross-entropy or log loss. A confident correct answer costs almost nothing, and a confident wrong one costs a lot: the loss grows without bound as the probability given to the true label tends to zero.

To minimise it we need the derivative. From the definition, $\sigma'(z) = \sigma(z)(1 - \sigma(z))$. For one example, then,

$$
\frac{\dd}{\dd z}\Big[-y\ln p - (1-y)\ln(1-p)\Big] = \left(-\frac{y}{p} + \frac{1-y}{1-p}\right)p(1-p) = -y(1-p) + (1-y)p = p - y .
$$

By the chain rule the gradients are

$$
\nabla_{\vec w}L = \frac1n\sum_i (p_i - y_i)\,\vec x_i, \qquad \frac{\partial L}{\partial b} = \frac1n\sum_i (p_i - y_i) .
$$

Each example pulls in proportion to its error, prediction minus label, just as for the squared loss in linear regression. Here $p_i$ depends on the weights through the sigmoid, so setting the gradient to zero has no closed solution in general, and we use [gradient descent](../learning-foundations/gradient-descent.md) or a similar iteration.

**Convexity.** Move along any line in parameter space, $\vec w + t\vec v$ and $b + tc$. The score of example $i$ changes at the constant rate $\vec v\cdot\vec x_i + c$, and differentiating twice gives $\frac{1}{n}\sum_i p_i(1-p_i)(\vec v\cdot\vec x_i + c)^2 \ge 0$. The loss is therefore convex, and every point where the gradient vanishes is a global minimum. No bad local minimum can trap the descent.

## A worked example

Take one feature with values $0, 1, 2, 3$ and labels $0, 1, 0, 1$. Start at $w = b = 0$, where every $p_i = 0.5$ and the loss is $\ln 2 \approx 0.693$. The errors $p_i - y_i$ are $0.5, -0.5, 0.5, -0.5$. Their mean is zero, so $\partial L/\partial b = 0$. For the weight,

$$
\frac{\partial L}{\partial w} = \frac{0(0.5) + 1(-0.5) + 2(0.5) + 3(-0.5)}{4} = -0.25 .
$$

With rate $0.3$ the first step goes to $w = 0.075$, $b = 0$. The program continues from there.

```python
from math import exp, log

def sigmoid(z):
    return 1 / (1 + exp(-z))

def fit(xs, ys, rate=0.3, steps=5000):
    w = b = 0.0
    n = len(xs)
    for _ in range(steps):
        errors = [sigmoid(w * x + b) - y for x, y in zip(xs, ys)]
        w -= rate * sum(e * x for e, x in zip(errors, xs)) / n
        b -= rate * sum(errors) / n
    return w, b

xs, ys = [0, 1, 2, 3], [0, 1, 0, 1]
w, b = fit(xs, ys)
ps = [sigmoid(w * x + b) for x in xs]
loss = -sum(log(p if y else 1 - p) for p, y in zip(ps, ys)) / 4
print(round(w, 3), round(b, 3), round(loss, 3))
print([round(p, 3) for p in ps])
```

```output
0.908 -1.362 0.587
[0.204, 0.388, 0.612, 0.796]
```

One extra unit of $x$ multiplies the odds by $e^{0.908} \approx 2.48$. The boundary is at $x = 1.362/0.908 = 1.5$, the centre of the data, as the symmetry of the labels requires. Two of the four training examples lie on the wrong side, and the model reflects this by staying cautious.

There is a check that needs no code. At the minimum $\partial L/\partial b = 0$ says that the predicted probabilities add up to the number of positive labels. Here $0.204 + 0.388 + 0.612 + 0.796 = 2$.

![Panel (a) shows the fitted sigmoid with the examples of class 0 as circles at the bottom and those of class 1 as squares at the top; the probability crosses one half at x = 1.5. Panel (b) shows the loss along the line b = −1.5w: it has a minimum for the overlapping labels and falls for ever towards zero when the classes can be separated.](../../../figures/machine-learning/classical-models/logistic-fit.svg)

## When the classes can be separated

Change the labels to $0, 0, 1, 1$. Any boundary between $1$ and $2$ now classifies everything correctly, and doubling $w$ and $b$ keeps the boundary while making every answer more confident. The loss decreases towards zero but never reaches it, as the dashed curve in the figure shows. There is no best weight, and gradient descent lets the weights grow without limit, ever more slowly.

The same happens in any dimension whenever both classes are present and some hyperplane puts all examples strictly on their correct sides, which is common when features outnumber examples. The usual remedy is to add a penalty $\lambda\|\vec w\|^2$ with $\lambda > 0$ to the loss, which makes large weights costly and restores a finite minimum. The page on overfitting and regularisation explains what else this achieves.

## Why not use the squared error

One could minimise $\tfrac12(p - y)^2$ instead. Its derivative with respect to $z$ is $(p - y)\,p(1-p)$, and the extra factor causes trouble. Suppose $y = 1$ and the model is badly wrong, with $z = -6$ and $p \approx 0.0025$. The cross-entropy derivative is about $-1$, a strong pull. The squared error gives about $-0.0025$, almost nothing: the worst mistakes are the slowest to be corrected. The squared error of a sigmoid is not convex in the weights either.

## More than two classes

With $K$ classes, give each its own score $z_k = \vec w_k\cdot\vec x + b_k$ and normalise the exponentials, $p_k = e^{z_k}/\sum_j e^{z_j}$. This function is called softmax. For $K = 2$ it reduces to the sigmoid of the difference $z_1 - z_2$, and in general the derivative of the log loss with respect to $z_k$ is again the predicted probability minus $1$ for the true class and minus $0$ for the others.

## Common mistakes

A coefficient is not a change in probability; it is a change in log-odds. Coefficients of features with different units cannot be compared until the features are scaled. The output is a trustworthy probability only if the log-odds really are close to linear in the features, and it should be checked on held-out data. When the true boundary is curved, one must supply new features such as $x^2$ or products, because the model will not invent them.

## Connections

The [naive Bayes classifier](naive-bayes-classifier.md) with yes-or-no features also has log-odds that are linear in the features, but it finds the coefficients by counting under an independence assumption. [Support vector machines](support-vector-machines.md) use the same linear score with a loss that ignores examples far on the correct side. A multilayer neural network stacks many units of the kind described here, and its last layer is often exactly a logistic or softmax regression.
