---
id: computational-physics/computational-methods/machine-learning-for-physics
title: "Machine learning for physics"
summary: "Use of neural networks and related models to represent physical states, accelerate simulations and analyze data."
prerequisites: [numerical-analysis/core-algorithms/monte-carlo-methods]
tags: [computational-physics, machine-learning, neural-networks, gradient-descent, variational-monte-carlo, surrogate-models]
aliases: [apprendimento automatico per la fisica, machine learning in fisica, reti neurali in fisica]
references:
  - title: "Universal approximation theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Universal_approximation_theorem"
    license: "CC-BY-SA-4.0"
    note: "One-hidden-layer approximation of continuous functions on compact sets, Cybenko 1989 and Hornik 1991, existence only and no guarantee outside the compact set."
  - title: "Neural network quantum states"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Neural_network_quantum_states"
    license: "CC-BY-SA-4.0"
    note: "Network-parametrised variational wave functions, Carleo and Troyer 2017 (Science), sampling from the Born density, local energy, stochastic gradient minimisation."
  - title: "Physics-informed neural networks"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Physics-informed_neural_networks"
    license: "CC-BY-SA-4.0"
    note: "PDE residual added to the loss, automatic differentiation, Raissi, Perdikaris and Karniadakis 2019, known limitations."
  - title: "Machine learning in physics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Machine_learning_in_physics"
    license: "CC-BY-SA-4.0"
    note: "Applications: quantum state tomography (Torlai et al. 2018), interatomic potentials (Behler and Parrinello 2007), phase transitions in spin systems."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Physics usually starts from laws and derives behaviour. Machine learning runs the other way: it starts from examples and builds a function that reproduces them. A **neural network** is a flexible family of functions with many adjustable parameters, and **training** adjusts them until the function fits the examples. In physics this toolbox is used for three jobs. It can **represent a physical state** that is too complex to write down, such as a many-body wave function. It can **accelerate a simulation** by replacing an expensive calculation with a fast learned approximation. And it can **analyse data**, finding phases, events or parameters in measurements too large to inspect by hand. The picture to keep in mind is curve fitting with an enormous number of knobs: powerful inside the region covered by the examples, and with no guarantee at all outside it.

## Supervised learning stated precisely

Given $n$ examples $(x_i, y_i)$, choose a model $f_\theta(x)$ with parameters $\theta$ and minimise a **loss function** measuring the misfit, most often the mean squared error

$$
L(\theta) = \frac1n\sum_{i=1}^{n}\bigl(f_\theta(x_i) - y_i\bigr)^2 .
$$

When $f_\theta$ is a straight line this is ordinary least-squares fitting. A **feed-forward network** with one hidden layer of $H$ units uses instead

$$
f_\theta(x) = \sum_{j=1}^{H} w^{(2)}_j\,\sigma\!\left(w^{(1)}_j x + b^{(1)}_j\right) + b^{(2)} ,
$$

where $\sigma$ is a fixed non-linear **activation function** such as $\tanh$, and $\theta$ collects the weights $w$ and biases $b$. The universal approximation theorem (Cybenko 1989 for sigmoid activations, Hornik 1991 more generally) states that such networks can approximate any continuous function on a bounded closed region to any accuracy, provided $H$ is large enough. It is an existence result: it says neither how large $H$ must be nor how to find the parameters, and it promises nothing outside the region.

## Training by gradient descent

The parameters are found by **gradient descent**: repeat $\theta \to \theta - \eta\,\nabla_\theta L$, with a small step size $\eta$ called the learning rate. The gradient follows from the chain rule, applied from the output back towards the input, which is why the procedure is called **backpropagation**. For the network above, write $z_j = w^{(1)}_jx + b^{(1)}_j$ and $a_j = \sigma(z_j)$, and let $e_i = f_\theta(x_i) - y_i$ be the error on example $i$. Then

$$
\frac{\partial L}{\partial w^{(2)}_j} = \frac2n\sum_i e_i\,a_j(x_i), \qquad
\frac{\partial L}{\partial w^{(1)}_j} = \frac2n\sum_i e_i\,w^{(2)}_j\,\sigma'(z_j)\,x_i ,
$$

with the bias derivatives obtained by replacing $a_j$ or $x_i$ by $1$; for $\sigma = \tanh$, $\sigma'(z) = 1 - \tanh^2 z$. Each derivative reuses quantities already computed in the forward pass, so the full gradient costs about as much as evaluating the network a few times. In practice the update is refined (the Adam rule rescales each component by running averages of the gradient and its square), and for large data sets the sum runs over a random subset of examples at each step, which makes the descent **stochastic**. Because $L$ is not convex, the result depends on the random starting parameters.

To check that the model has learned rather than memorised, part of the data is held back as a **validation set** that is never used for the updates. If the training loss keeps falling while the validation loss rises, the network is **overfitting**: it reproduces noise in the examples instead of the underlying function.

## Worked example: learning the pendulum period

The period of a [pendulum at large amplitude](../../mechanics/oscillations/large-amplitude-pendulum.md) released from rest at angle $\theta_0$ is $T/T_0 = (2/\pi)\,K(\sin(\theta_0/2))$, with $K$ the complete elliptic integral of the first kind and $T_0$ the small-amplitude period. Pretend this formula is unknown and only $21$ "measurements" exist, at amplitudes $0, 0.1, \dots, 2.0\unit{rad}$. A network with $H = 16$ tanh units has $16 \times 3 + 1 = 49$ parameters. Trained for $20\,000$ steps of the Adam update with learning rate $0.01$, it reaches a root-mean-square error of $1.6\times 10^{-3}$ on the training points.

Inside the training range the fit is good. At $\theta_0 = 1.0\unit{rad}$ the network gives $1.0659$ against the exact $1.0663$; the largest error anywhere between $0$ and $2\unit{rad}$ is $4.5\times 10^{-3}$, at the edge. Outside the range it fails badly. At $2.5\unit{rad}$ it predicts $1.520$ against the exact $1.643$, and at $3.0\unit{rad}$ it predicts $1.715$ against $2.571$. The exact period diverges as $\theta_0 \to \pi$, where the pendulum takes forever to leave the upright position, but nothing in the training data told the network so; it simply continues the trend of its last few points. The figure shows both regimes.

![Pendulum period relative to the small-amplitude value against amplitude: the exact curve, the 21 training points between 0 and 2 rad, and the network's prediction, which follows the exact curve in the training range and falls far below it beyond 2 rad](../../../figures/computational-physics/computational-methods/neural-network-pendulum.svg)

**Checks.** In the small-angle limit the exact result is $T/T_0 \approx 1 + \theta_0^2/16$, which at $\theta_0 = 0.2\unit{rad}$ gives $1.0025$; the network gives $1.0031$ and at $\theta_0 = 0$ it gives $0.9988$ instead of exactly $1$. It has learned the numbers but not the physical constraint $T(0) = T_0$, nor the symmetry $T(-\theta_0) = T(\theta_0)$. Both could be imposed by construction, for example by writing $T/T_0 = 1 + \theta_0^2\,g(\theta_0^2)$ and letting the network learn only $g$. Building known physics into the model in this way is one of the most effective habits in the field. Dimensionally, the network should act only on pure numbers: $\theta_0$ in radians and the ratio $T/T_0$, never on raw lengths or times whose numerical value depends on the units.

## Representing quantum states

A many-body wave function $\psi(s)$ assigns an amplitude to each of the exponentially many configurations $s$ of a lattice of spins, too many to store for large systems. In **neural-network quantum states** (introduced by Carleo and Troyer in 2017) a network with parameters $\theta$ computes $\psi_\theta(s)$ from $s$, so the state is stored in a polynomial number of parameters. The energy follows from [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md): writing

$$
\frac{\langle\psi|\hat H|\psi\rangle}{\langle\psi|\psi\rangle} = \sum_s \frac{|\psi_\theta(s)|^2}{\sum_{s'}|\psi_\theta(s')|^2}\,E_\text{loc}(s), \qquad E_\text{loc}(s) = \sum_{s'} H_{ss'}\,\frac{\psi_\theta(s')}{\psi_\theta(s)} ,
$$

shows that the energy is the average of the local energy over configurations drawn with probability proportional to $|\psi_\theta(s)|^2$, which the Metropolis algorithm samples without ever computing the normalisation. Because $H_{ss'}$ is sparse, $E_\text{loc}$ is cheap. By the variational principle this energy is never below the true ground-state energy, so lowering it by stochastic gradient descent on $\theta$ moves $\psi_\theta$ towards the ground state. Results are benchmarked against *Exact diagonalization* on small lattices.

## Accelerating simulations and analysing data

A learned **surrogate** replaces an expensive step. Interatomic potentials fitted to quantum-mechanical energies (an approach introduced by Behler and Parrinello in 2007) let molecular dynamics run at a fraction of the cost of computing the electrons at every step. **Physics-informed neural networks** (Raissi, Perdikaris and Karniadakis, 2019) represent the solution of a differential equation by a network and add the equation's residual, computed by automatic differentiation, to the loss, so that the network is trained by the physics as well as by data. They struggle with sharp gradients, strongly advective flows and chaotic systems. In data analysis, classifiers trained on simulated spin configurations can locate phase transitions, and generative models can reconstruct quantum states from measurements, a task called quantum state tomography.

## Common mistakes

- **Trusting extrapolation.** A network is reliable only near its training data, as the pendulum shows. Test it where it will be used.
- **Leaking the test set.** Choosing the architecture or stopping time by looking at the test data makes the reported error optimistic.
- **No uncertainty.** A single network gives a number without an error bar; ensembles of networks or a comparison with a known solution are needed.
- **Ignoring symmetries and units.** Constraints such as conservation laws, symmetry and dimensionless inputs, built in rather than learned, cut the data needed and improve extrapolation.
- **Unfair comparisons.** Speed-ups should be quoted against a good conventional method at equal accuracy, with the training cost included.

## Connections

Machine learning in physics leans on [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) for sampling and stochastic optimisation, on least-squares ideas from [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md), and on the [Markov chains](../../probability-and-statistics/stochastic-processes/markov-chains.md) behind Metropolis sampling. Its training runs on the parallel accelerators described in *High-performance computing*, and its neural quantum states compete with *Tensor network methods* as compact representations of many-body wave functions.
