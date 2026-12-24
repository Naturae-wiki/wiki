---
id: machine-learning/decisions-and-learning/policy-gradient-methods
title: Policy gradient methods
summary: Improving a randomised strategy directly by gradient ascent on the reward.
prerequisites: [machine-learning/decisions-and-learning/reinforcement-learning, machine-learning/neural-networks/backpropagation]
tags: [machine-learning, reinforcement-learning, optimisation]
aliases: [metodi del gradiente della politica, REINFORCE]
references:
  - title: "Dive into Deep Learning: Markov Decision Process"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_reinforcement-learning/mdp.md
    license: CC-BY-SA-4.0
    note: Checked only the definitions of trajectory, return and discount factor; the gradient formulas are derived on the page.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Q-learning estimates how good each action is and then acts on the estimates. Policy gradient methods skip the detour. The behaviour itself is a function with adjustable parameters that assigns a probability to each action. The agent tries it out, and then makes the actions that led to high reward a little more probable and the others a little less. The surprising part is that this rule can be made into gradient ascent on the expected reward, with estimates of the gradient that are right on average, without knowing how the world works and without differentiating through it.

## The objective

A **policy** $\pi_\theta(a\mid s)$ gives the probability of action $a$ in state $s$, depending on parameters $\theta$. For finitely many actions it is usually a softmax over scores computed by a neural network. An episode produces a **trajectory** $\tau = (s_0,a_0,r_0,s_1,a_1,r_1,\dots,s_{T-1},a_{T-1},r_{T-1})$ of $T$ steps with **return** $G(\tau) = \sum_{t=0}^{T-1}\gamma^t r_t$, where $0<\gamma\le 1$ is the discount factor. We want to maximise

$$
J(\theta) = \mathbb E_{\tau\sim p_\theta}[G(\tau)] = \sum_\tau p_\theta(\tau)\,G(\tau) .
$$

To keep the algebra plain, take episodes of fixed length $T$, finitely many trajectories, and rewards $r_t$ that are determined by $s_t$ and $a_t$.

## The gradient without a model

The parameters appear in the probabilities, not in the returns. Wherever $p_\theta(\tau) > 0$, the chain rule gives $\nabla p_\theta = p_\theta\,\nabla\ln p_\theta$. Hence

$$
\nabla J = \sum_\tau \nabla p_\theta(\tau)\,G(\tau) = \mathbb E\big[\,G(\tau)\,\nabla\ln p_\theta(\tau)\,\big] .
$$

The gradient has become an expectation, which can be estimated by playing episodes. The probability of a trajectory is a product of the choices of the world and those of the agent:

$$
p_\theta(\tau) = P(s_0)\prod_{t=0}^{T-1}\pi_\theta(a_t\mid s_t)\,P(s_{t+1}\mid s_t,a_t) ,
$$

with the last transition left out if the state after the final action is not recorded. The logarithm turns the product into a sum. The terms with $P$ do not depend on $\theta$ and vanish when differentiated:

$$
\nabla J = \mathbb E\Big[\,G(\tau)\sum_{t=0}^{T-1}\nabla\ln\pi_\theta(a_t\mid s_t)\Big] .
$$

This is one form of the **policy gradient theorem**, and the reason why no model is needed. The unknown world affects only which trajectories turn up, and playing takes care of that. Neither the rewards nor the transitions have to be differentiable.

For a softmax with scores $z_a$, the derivative of $\ln\pi(a)$ with respect to $z_b$ is $1-\pi(b)$ if $b=a$ and $-\pi(b)$ otherwise. An action already certain has derivative zero.

## Two reductions of the noise

**Rewards from the past carry no blame.** An action at time $t$ cannot influence a reward received at an earlier time $k<t$. Given everything up to $s_t$, the reward $r_k$ is fixed and the average of the gradient over the choice of $a_t$ is

$$
\sum_a \pi_\theta(a\mid s_t)\,\nabla\ln\pi_\theta(a\mid s_t) = \sum_a\nabla\pi_\theta(a\mid s_t) = \nabla 1 = 0 .
$$

These products therefore average to zero and can be dropped. What is left at time $t$ is $\gamma^t G_t$, with the reward to go $G_t = \sum_{k\ge t}\gamma^{k-t}r_k$.

**A baseline may be subtracted.** The same identity shows that any number $b(s_t)$ that does not depend on $a_t$ can be subtracted from $G_t$ without changing the expectation:

$$
\nabla J = \mathbb E\Big[\sum_{t=0}^{T-1}\gamma^t\,\big(G_t - b(s_t)\big)\,\nabla\ln\pi_\theta(a_t\mid s_t)\Big] .
$$

Gradient ascent with sampled episodes and this formula is called **REINFORCE**. Many implementations omit the factor $\gamma^t$, which gives later steps more weight and is then no longer exactly the gradient of $J$ when $\gamma<1$.

## Worked example: two actions

There is one state and one step. Action $a$ pays $10$ and action $b$ pays $8$. Let the policy choose $a$ with probability $p = 1/(1+e^{-\theta})$, so that $\dd p/\dd\theta = p(1-p)$. The derivatives of the log-probabilities are $1-p$ for $a$ and $-p$ for $b$. Start at $\theta = 0$, so $p = 0.5$.

The exact objective is $J = 10p + 8(1-p) = 8+2p$, with derivative $2p(1-p) = 0.5$.

| sampled action | probability | estimate, no baseline | estimate, baseline $9$ |
|---|---|---|---|
| $a$ | $0.5$ | $10\cdot 0.5 = 5$ | $1\cdot0.5 = 0.5$ |
| $b$ | $0.5$ | $8\cdot(-0.5) = -4$ | $(-1)\cdot(-0.5) = 0.5$ |
| mean | | $0.5$ | $0.5$ |
| variance | | $4.5^2 = 20.25$ | $0$ |

Both columns have the right mean. Without the baseline, however, whichever action was sampled becomes more probable, since both rewards are positive. The truth appears only on average over many samples. With the average reward as baseline, the poorer action is pushed down and each single sample is already exact. A variance of exactly zero is special to this small case, with two equally likely actions and fixed rewards.

```python
import math, random

def final_p(baseline, seed, steps=200, lr=0.1):
    rng, theta = random.Random(seed), 0.0
    for _ in range(steps):
        p = 1 / (1 + math.exp(-theta))
        if rng.random() < p:
            theta += lr * (10 - baseline) * (1 - p)
        else:
            theta += lr * (8 - baseline) * (-p)
    return 1 / (1 + math.exp(-theta))

for baseline in (0, 9):
    ends = [final_p(baseline, seed) for seed in range(1000)]
    print(baseline, "ended preferring the worse action:", sum(p < 0.5 for p in ends))
```

```output
0 ended preferring the worse action: 159
9 ended preferring the worse action: 0
```

![Probability of the better action during 200 updates, eight runs on each side with the same step size. Without a baseline the paths jump, and the dashed ones end preferring the worse action. With a baseline of 9 all eight rise smoothly.](../../../figures/machine-learning/decisions-and-learning/policy-gradient-baseline.svg)

The failing runs show a real danger. Once $p$ is near $0$, action $a$ is hardly ever sampled, so the data that would correct the mistake no longer arrive.

## Actor and critic

A good baseline is the expected return from the state, $V(s)$. It is unknown, but a second function $V_w(s)$ can be trained to predict it from the observed returns. The policy is then the *actor* and $V_w$ the *critic*. The difference $G_t - V_w(s_t)$ estimates the **advantage** of the action: how much better things went than usual from this state.

One can go further and replace $G_t$ by $r_t + \gamma V_w(s_{t+1})$, the target used in temporal-difference learning. This needs no complete episode and has less noise, since only one step is random. The price is bias: while $V_w$ is wrong, the gradient estimate is in general wrong on average too.

In a program one builds the function $\sum_t A_t\ln\pi_\theta(a_t\mid s_t)$ with the advantages $A_t$ treated as constants, and lets [backpropagation](../neural-networks/backpropagation.md) differentiate it. Its value is not the expected return; only its gradient has a meaning.

## Step size and stale data

The data come from the current policy. After an update the policy has changed, and old episodes no longer have the right distribution. Policy gradient methods are therefore *on-policy* in their basic form and use many episodes. A step that is too long is worse than in [supervised learning](../learning-foundations/supervised-learning.md), because a bad policy collects bad data next. Widely used variants limit how far the action probabilities may move in one round of updates, and correct for the mismatch with the ratio $\pi_\text{new}(a\mid s)/\pi_\text{old}(a\mid s)$.

## Common mistakes

- **Letting the baseline depend on the action.** The proof uses that $b$ can be taken out of the sum over actions. Otherwise the estimate is in general biased.
- **Differentiating the advantage.** If the gradient flows through $V_w$ in the actor's objective, the result is no longer the policy gradient.
- **Expecting the global optimum.** $J$ is in general not concave in $\theta$, and gradient ascent may stop at a local maximum or crawl along a plateau.
- **Forgetting the sign.** Most library optimisers minimise by default; the objective has to be negated.

## Connections

Compared with [Q-learning](reinforcement-learning.md), this approach handles continuous actions naturally, for example by letting the network output the mean of a Gaussian, and it can represent policies that are random on purpose, which matters when the agent cannot tell two situations apart. Q-learning can reuse old data more easily. Actor-critic methods stand between the two.
