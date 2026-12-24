---
id: machine-learning/neural-networks/perceptron
title: Perceptron
summary: A single artificial neuron, its learning rule and convergence theorem, and why it cannot learn exclusive or.
prerequisites: [machine-learning/learning-foundations/supervised-learning, algebra/linear-algebra/inner-product]
tags: [machine-learning, neural-networks, classification]
aliases: [percettrone, percettrone di Rosenblatt]
references:
  - title: "Perceptron"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Perceptron
    license: CC-BY-SA-4.0
    note: Checked the definition, the learning rule, the hypotheses of the convergence theorem, the non-separable case and the history.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A perceptron makes a yes-or-no decision by weighing evidence. Each input is multiplied by a weight, the products are added, and the answer is "yes" if the total exceeds a threshold. The interesting part is that the weights need not be set by hand. The perceptron looks at examples one at a time, does nothing when its answer is right, and shifts its weights a little towards the right answer when it is wrong. Frank Rosenblatt simulated it on a computer in 1957, and the network models of today are still built from units that begin with the same weighted sum.

## The model

The perceptron is a classifier in the sense of [supervised learning](../learning-foundations/supervised-learning.md): it maps an input $\vec x \in \mathbb{R}^d$ to one of two classes, which we call $+1$ and $-1$. With a weight vector $\vec w$ and a number $b$, the **bias**, it computes the score $\vec w \cdot \vec x + b$ and answers

$$
\hat y = \begin{cases} +1 & \text{if } \vec w\cdot\vec x + b > 0,\\ -1 & \text{otherwise.}\end{cases}
$$

The points with score zero form a hyperplane, a straight line when $d = 2$, perpendicular to $\vec w$. The perceptron answers $+1$ on the side towards which $\vec w$ points. The bias shifts the hyperplane away from the origin; the threshold mentioned above is $-b$.

It is convenient to treat the bias as one more weight. Put a constant $1$ in front of every input, $\vec x = (1, x_1, \dots, x_d)$, and let $\vec w = (b, w_1, \dots, w_d)$. The score is then the single [inner product](../../algebra/linear-algebra/inner-product.md) $\vec w\cdot\vec x$. This convention is used from here on.

An example $(\vec x, y)$ is classified correctly with a nonzero score exactly when $y\,(\vec w\cdot\vec x) > 0$, since then the score and the label have the same sign.

## The learning rule

Start from $\vec w = \vec 0$ and go through the examples in turn, again and again. For each one:

- if $y\,(\vec w\cdot\vec x) > 0$, leave $\vec w$ alone;
- otherwise count a mistake and replace $\vec w$ by $\vec w + y\,\vec x$.

Stop after a complete pass without mistakes. A score of exactly zero is treated as a mistake for both classes, otherwise the zero vector could pass for a solution.

The correction points the right way, because after it the quantity we want positive has become

$$
y\,(\vec w + y\vec x)\cdot\vec x = y\,(\vec w\cdot\vec x) + |\vec x|^2 ,
$$

where $y^2 = 1$ was used. It has grown by $|\vec x|^2$. One correction may not be enough to fix the example, and it can spoil others that were right before, so it is not obvious that the process ends.

Many books add a learning rate $\eta > 0$ and use $\vec w + \eta y\vec x$. Starting from zero this multiplies every weight vector by $\eta$ and changes no decision, so here we take $\eta = 1$.

## Worked example: learning OR

The inputs are pairs of bits, and the class is $+1$ when at least one bit is $1$. We visit $(0,0)$, $(0,1)$, $(1,0)$, $(1,1)$ in this order and write $\vec w = (b, w_1, w_2)$. The table lists the mistakes only.

| Pass | Input | Class | Score before | New $\vec w$ |
|---|---|---|---|---|
| 1 | $(0,0)$ | $-1$ | $0$ | $(-1, 0, 0)$ |
| 1 | $(0,1)$ | $+1$ | $-1$ | $(0, 0, 1)$ |
| 1 | $(1,0)$ | $+1$ | $0$ | $(1, 1, 1)$ |
| 2 | $(0,0)$ | $-1$ | $1$ | $(0, 1, 1)$ |
| 3 | $(0,0)$ | $-1$ | $0$ | $(-1, 1, 1)$ |
| 3 | $(0,1)$ | $+1$ | $0$ | $(0, 1, 2)$ |
| 4 | $(0,0)$ | $-1$ | $0$ | $(-1, 1, 2)$ |
| 4 | $(1,0)$ | $+1$ | $0$ | $(0, 2, 2)$ |
| 5 | $(0,0)$ | $-1$ | $0$ | $(-1, 2, 2)$ |

Pass 6 has no mistakes. The final weights $(-1, 2, 2)$ give the scores $-1, 1, 1, 3$, with the right signs. The boundary is the line $2x_1 + 2x_2 = 1$. Many other lines would do; which one is found depends on the order of the examples.

![Left: the line 2x₁ + 2x₂ = 1 learned for OR, with the weight vector pointing to the positive side. Right: for exclusive or, the segment joining the positive points and the segment joining the negative points meet at (½, ½), so no line can have the two classes on opposite sides.](../../../figures/machine-learning/neural-networks/perceptron-or-xor.svg)

## The convergence theorem

A set of examples is **linearly separable** if some $\vec w$ satisfies $y_i(\vec w\cdot\vec x_i) > 0$ for all of them. Dividing by $|\vec w|$, we get a unit vector $\vec u$, and for a finite set there is a number $\gamma > 0$, the margin of $\vec u$, with $y_i(\vec u\cdot\vec x_i) \ge \gamma$ for every $i$. Let $R$ be the largest $|\vec x_i|$.

**Theorem.** If the examples satisfy these conditions, the perceptron started from $\vec w = \vec 0$ makes at most $(R/\gamma)^2$ mistakes, in whatever order the examples are presented.

*Proof.* Let $\vec w_m$ be the weights after $m$ mistakes. We follow two quantities.

First, the component along $\vec u$ grows steadily. At each mistake it increases by $y(\vec u\cdot\vec x) \ge \gamma$, so $\vec u\cdot\vec w_m \ge m\gamma$.

Second, the length grows slowly. At each mistake

$$
|\vec w + y\vec x|^2 = |\vec w|^2 + 2y(\vec w\cdot\vec x) + |\vec x|^2 \le |\vec w|^2 + R^2 ,
$$

because the middle term is zero or negative: that is what a mistake means. Hence $|\vec w_m|^2 \le mR^2$.

By the Cauchy-Schwarz inequality and $|\vec u| = 1$, we have $\vec u\cdot\vec w_m \le |\vec w_m|$. Putting the three facts together, $m\gamma \le \sqrt m\,R$, that is $m \le (R/\gamma)^2$. $\blacksquare$

If the perceptron keeps cycling through the examples, it can only stop making mistakes after a pass without any, so on separable data it ends with a separating hyperplane.

**Check on OR.** The longest extended input is $(1,1,1)$, so $R^2 = 3$. The vector $(-1, 2, 2)$ has length $3$ and its smallest value of $y(\vec w\cdot\vec x)$ is $1$, so its normalised version has margin $\gamma = 1/3$. The theorem allows at most $3 \times 9 = 27$ mistakes. We made $9$.

## Why exclusive or is out of reach

Exclusive or (XOR) gives class $+1$ when exactly one of the two bits is $1$. Suppose a perceptron computed it. The scores would have to satisfy

$$
b \le 0, \qquad b + w_1 > 0, \qquad b + w_2 > 0, \qquad b + w_1 + w_2 \le 0 .
$$

Adding the two middle conditions gives $2b + w_1 + w_2 > 0$. Adding the first and the last gives $2b + w_1 + w_2 \le 0$. This is a contradiction, so no weights exist, however they are found. The figure shows the same fact geometrically.

The learning rule does not notice. On XOR, in the order used above, it makes a mistake on every example, and the weights go through $(-1,0,0)$, $(0,0,1)$, $(1,1,1)$ and back to $(0,0,0)$, so each pass repeats the previous one for ever. The code confirms both results.

```python
inputs = [(1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)]      # the leading 1 is for the bias

def train(classes, passes):
    w, mistakes = [0, 0, 0], 0
    for p in range(1, passes + 1):
        before = mistakes
        for x, y in zip(inputs, classes):
            if y * sum(a * b for a, b in zip(w, x)) <= 0:
                w = [a + y * b for a, b in zip(w, x)]
                mistakes += 1
        if mistakes == before:
            return f"clean pass {p}, w = {w}, {mistakes} mistakes"
    return f"no clean pass in {passes}, w = {w}, {mistakes} mistakes"

print("OR: ", train([-1, 1, 1, 1], 100))
print("XOR:", train([-1, 1, 1, -1], 100))
```

```output
OR:  clean pass 6, w = [-1, 2, 2], 9 mistakes
XOR: no clean pass in 100, w = [0, 0, 0], 400 mistakes
```

## Common mistakes

- **Reading the theorem as a promise for all data.** It assumes separability. With one mislabelled point among many good ones the rule may never settle, and its last weights can be poor. A simple remedy is to remember the best weights seen so far.
- **Using the bound to decide when to give up.** The margin $\gamma$ is not known in advance, so a long run without success does not prove that the data are inseparable.
- **Expecting the best line.** The rule stops at any separating hyperplane, perhaps one that almost touches a point. Support vector machines look for the widest margin instead.
- **Forgetting the bias.** Without it the boundary must pass through the origin, and the input $(0,0)$ has score $0$ whatever the weights. On OR the learning rule would then count a mistake there in every pass and never stop.

## Connections

The limits of a single unit, including XOR, were set out by Minsky and Papert in their book *Perceptrons* of 1969. The way out is to feed the outputs of several units into another one, which is the subject of [multilayer neural networks](multilayer-neural-networks.md). Replacing the hard threshold by a smooth sigmoid gives [logistic regression](../classical-models/logistic-regression.md), which outputs a probability and can be trained by [gradient descent](../learning-foundations/gradient-descent.md).
