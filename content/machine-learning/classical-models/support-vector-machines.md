---
id: machine-learning/classical-models/support-vector-machines
title: Support vector machines
summary: The separating line with the widest margin, and kernels that make it curved.
prerequisites: [machine-learning/classical-models/linear-regression, analysis/variational-and-asymptotic-methods/lagrange-multipliers]
tags: [machine-learning, classification, optimisation]
aliases: [macchine a vettori di supporto, SVM]
references:
  - title: "Support vector machine"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Support_vector_machine
    license: CC-BY-SA-4.0
    note: Checked the maximum margin, support vectors, soft margin and hinge loss, the kernel trick in the dual, and the listed limitations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When two classes of points can be separated by a straight line, they can usually be separated by infinitely many. A support vector machine chooses the one that stays as far as possible from both classes: the centre line of the widest empty strip that fits between them. New points near the training points then have some room before they fall on the wrong side. Two facts make this idea powerful. The strip is held in place by a few points only, and the calculation needs the data only through their inner products, so the line can be replaced by a curve with a change of one function.

## The widest strip

Label the classes $y = +1$ and $y = -1$, with at least one example of each. A linear classifier, built on the same function as [linear regression](linear-regression.md), predicts the sign of $f(\vec x) = \vec w\cdot\vec x + b$. The distance of a point $\vec x$ from the boundary $f = 0$ is $|f(\vec x)|/\|\vec w\|$: moving by a length $s$ along the unit normal $\vec w/\|\vec w\|$ changes $f$ by $s\|\vec w\|$.

Multiplying $\vec w$ and $b$ by a positive number leaves the boundary where it is. We use this freedom to give the closest examples $|f| = 1$. All the examples then satisfy $y_i f(\vec x_i) \ge 1$, the strip lies between the lines $f = 1$ and $f = -1$, and its width is $2/\|\vec w\|$. The widest strip is found by solving

$$
\text{minimise } \tfrac12\|\vec w\|^2 \quad\text{subject to}\quad y_i(\vec w\cdot\vec x_i + b) \ge 1 \text{ for all } i .
$$

This is the hard-margin problem. It has a solution whenever the classes can be separated by a hyperplane with no example on it.

## Multipliers and support vectors

The conditions are inequalities, so the method of [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md) needs a small extension: there is one multiplier $\alpha_i \ge 0$ for each example, and it may be positive only if that constraint holds with equality. An inequality that is not tight exerts no force. Form

$$
\Phi = \tfrac12\|\vec w\|^2 - \sum_i\alpha_i\big[y_i(\vec w\cdot\vec x_i + b) - 1\big] .
$$

Setting the derivatives with respect to $\vec w$ and $b$ to zero gives

$$
\vec w = \sum_i\alpha_iy_i\vec x_i, \qquad \sum_i\alpha_iy_i = 0 .
$$

The examples with $\alpha_i > 0$ are the support vectors. They lie on the edges of the strip, and $\vec w$ is built from them alone.

**These conditions are sufficient.** Suppose $\vec w$ and $b$ satisfy the constraints and we have found multipliers with the properties above. Let $\vec v$, $c$ be any other pair satisfying the constraints. Since $\sum\alpha_iy_i = 0$, a constant may be added inside the sum:

$$
\vec w\cdot\vec v = \sum_i\alpha_iy_i(\vec v\cdot\vec x_i + c) \ge \sum_i\alpha_i .
$$

For $\vec w$, $b$ themselves every term with $\alpha_i > 0$ has $y_if(\vec x_i) = 1$, so there equality holds: $\|\vec w\|^2 = \sum_i\alpha_i$. Hence $\|\vec w\|^2 \le \vec w\cdot\vec v \le \|\vec w\|\,\|\vec v\|$, and $\|\vec v\| \ge \|\vec w\|$. No other strip is wider.

## A worked example

Take the positive examples $(3,3)$, $(4,3)$, $(2,5)$ and the negative ones $(1,1)$, $(0,1)$. Guess that the closest pair, $(1,1)$ and $(3,3)$, supports the strip. The condition $\sum\alpha_iy_i = 0$ makes their multipliers equal, say $\alpha$, so $\vec w = \alpha[(3,3) - (1,1)] = (2\alpha, 2\alpha)$. The two points must lie on opposite edges:

$$
12\alpha + b = 1, \qquad 4\alpha + b = -1 .
$$

Subtracting gives $\alpha = 1/4$, so $\vec w = (\tfrac12, \tfrac12)$ and $b = -2$. The other points must respect the constraints: $f(4,3) = 1.5$, $f(2,5) = 1.5$ and $f(0,1) = -1.5$. They do, with room to spare, so their multipliers are zero and every condition of the previous section holds. The solution is optimal.

The boundary is $x_1 + x_2 = 4$. The width is $2/\|\vec w\| = 2/\sqrt{1/2} = 2\sqrt2 \approx 2.83$, which equals the distance between $(1,1)$ and $(3,3)$. As a check, $\|\vec w\|^2 = \tfrac12 = \sum\alpha_i$. Removing the three other points, or moving them about outside the strip on their own sides, changes nothing.

![Panel (a) shows the five examples, the widest strip between the classes and its centre line; the two circled points on the edges are the support vectors. Panel (b) shows three points on a line lifted onto the parabola of x squared, where the horizontal line at height 0.5 separates them, which means two boundaries at −0.71 and 0.71 on the original line.](../../../figures/machine-learning/classical-models/widest-margin.svg)

## Overlapping classes: the soft margin

Real classes often overlap, and then no strip exists. Even when one does, a single odd example can make it very narrow. The soft margin allows violations at a price:

$$
\text{minimise } \tfrac12\|\vec w\|^2 + C\sum_i\max\big(0,\ 1 - y_if(\vec x_i)\big), \qquad C > 0 .
$$

The term in the sum is the hinge loss. It is zero for an example outside the strip on its correct side, between $0$ and $1$ for one inside the strip but still correctly classified, and above $1$ for one on the wrong side. A negative example added at $(3,2)$ to the picture above, with the line unchanged, has $f = 0.5$ and a hinge loss of $1.5$.

The constant $C$ sets the exchange rate. A large $C$ punishes violations and gives a narrow strip that follows the data closely; a small $C$ accepts violations in return for a wide one. It is chosen on held-out data. The multipliers change in one respect only: they now obey $0 \le \alpha_i \le C$, so that no single example can pull with unlimited strength. Support vectors now include the examples inside the strip or on the wrong side, as well as some or all of those on its edges.

## Kernels: a curved boundary from a linear method

Substitute $\vec w = \sum_i\alpha_iy_i\vec x_i$ into $\Phi$. The terms with $b$ cancel, and what remains, to be maximised over the multipliers, is

$$
\sum_i\alpha_i - \frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\,(\vec x_i\cdot\vec x_j), \qquad \alpha_i \ge 0,\quad \sum_i\alpha_iy_i = 0 ,
$$

with $\alpha_i \le C$ as well for the soft margin. This is the dual problem. The classifier is $f(\vec x) = \sum_i\alpha_iy_i(\vec x_i\cdot\vec x) + b$. In both places the data appear only in inner products.

Suppose a straight line is not enough and we map each input to a longer vector of features $\varphi(\vec x)$, in which a hyperplane may separate the classes. Everything stays the same with $\varphi(\vec x_i)\cdot\varphi(\vec x_j)$ in place of $\vec x_i\cdot\vec x_j$. If a function $K(\vec x, \vec z) = \varphi(\vec x)\cdot\varphi(\vec z)$ can be computed directly, we never have to write the long vectors. This is the kernel trick.

**Example.** On a line, put positive examples at $-1$ and $1$ and a negative one at $0$. No single threshold separates them. Use the kernel

$$
K(x, z) = (1 + xz)^2 = 1 + 2xz + x^2z^2 = \varphi(x)\cdot\varphi(z), \qquad \varphi(x) = (1, \sqrt2\,x, x^2) .
$$

Try $\alpha = 1$ for the two positive points and $\alpha = 2$ for the negative one, so that $\sum\alpha_iy_i = 1 + 1 - 2 = 0$. Then

$$
f(x) = (1 - x)^2 + (1 + x)^2 - 2 + b = 2x^2 + b .
$$

With $b = -1$ we get $f(\pm1) = 1$ and $f(0) = -1$: all three points lie on the edges, the conditions hold, and the solution is optimal. The boundary is $x = \pm1/\sqrt2 \approx \pm0.71$. In the feature space it is flat; on the original line it consists of two points.

For $d$ inputs, all products up to degree two form $(d+1)(d+2)/2$ features, $5151$ for $d = 100$, while the kernel needs one inner product of length $100$ and a square. The Gaussian kernel $K(\vec x, \vec z) = \exp(-\gamma\|\vec x - \vec z\|^2)$ with $\gamma > 0$ corresponds to infinitely many features. Not every function of two inputs will do: the matrix of values $K(\vec x_i, \vec x_j)$ must be symmetric and have no negative eigenvalue for any set of points, which is what an inner product guarantees.

## Limits and common mistakes

The features should be scaled first, since the strip is measured in their units. With the Gaussian kernel a very large $\gamma$ makes each example influence only its immediate surroundings, and the machine memorises the training set. The value $f(\vec x)$ is a score, not a probability. The basic method treats two classes, and more are handled by combining several two-class machines. The dual involves one number for each pair of examples, so kernel machines become expensive for very large data sets, where a linear machine trained directly on the hinge loss is cheaper.

It is also a mistake to think that the points far from the boundary shape the solution, as they do in a least-squares fit. Once they are outside the strip on their own side, their exact position is irrelevant.

## Connections

[Logistic regression](logistic-regression.md) uses the same linear score with a smooth loss that never becomes exactly zero, so every example has some influence. Its penalised form and the soft-margin machine often give similar boundaries. The perceptron, treated in a later page, looks for any separating hyperplane, while the machine described here looks for the best one in the sense of the margin.
