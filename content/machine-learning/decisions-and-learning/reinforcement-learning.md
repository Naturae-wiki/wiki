---
id: machine-learning/decisions-and-learning/reinforcement-learning
title: Reinforcement learning
summary: Learning to act from rewards alone, balancing exploration and exploitation, with Q-learning.
prerequisites: [machine-learning/decisions-and-learning/markov-decision-processes]
tags: [machine-learning, reinforcement-learning, stochastic-approximation]
aliases: [apprendimento per rinforzo, Q-learning]
references:
  - title: "Dive into Deep Learning: Q-Learning"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_reinforcement-learning/qlearning.md
    license: CC-BY-SA-4.0
    note: Checked the Q-learning update, the treatment of terminal states, epsilon-greedy and softmax exploration and the need to cover all state-action pairs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A child learning to ride a bicycle is given no equations and no list of correct movements. There are only attempts and their results. Reinforcement learning studies this situation: an agent acts, observes what happens, receives a number called the reward, and has to find out by itself which behaviour brings the most reward in the long run. Two difficulties set it apart from learning with labelled examples. The reward may come long after the action that caused it, and the agent sees only the results of what it tries, so it must sometimes do something that looks second best in order to learn.

## The setting

The world is a [Markov decision process](markov-decision-processes.md) with states $s$, actions $a$, transition probabilities $P(s'\mid s,a)$, expected rewards $r(s,a)$ and discount factor $\gamma < 1$. If $P$ and $r$ were known, value iteration would find the best policy. Here they are unknown. The agent can only take an action $a$ in its current state $s$ and observe one **transition** $(s, a, r, s')$: the reward and the next state, drawn by the world.

One could estimate $P$ and $r$ by counting and then solve the estimated process. Such methods are called *model-based*. This page follows the other route, which learns the values of actions directly and never writes down a model.

## The Q-learning update

Let $Q^*(s,a)$ be the expected discounted return if we take $a$ in $s$ and act optimally afterwards. It satisfies the Bellman equation

$$
Q^*(s,a) = r(s,a) + \gamma\sum_{s'}P(s'\mid s,a)\,\max_{a'}Q^*(s',a') .
$$

The right-hand side is an average over the next state. An average can be estimated from samples without knowing the probabilities. After observing $(s,a,r,s')$, form the **target**

$$
y = r + \gamma\max_{a'}Q(s',a')
$$

from the current table $Q$, and move the entry for $(s,a)$ a fraction $\alpha$ of the way towards it:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\,\big[\,y - Q(s,a)\,\big], \qquad 0 < \alpha \le 1 .
$$

All other entries stay as they are. If $s'$ is a terminal state, where the episode ends, the target is just $r$. The bracket is the **temporal-difference error**, the gap between a prediction and a slightly better informed one.

**Why it aims at the right value.** Hold the table $Q$ fixed and average $y$ over the random reward and next state. The result is $r(s,a) + \gamma\sum_{s'}P(s'\mid s,a)\max_{a'}Q(s',a')$, exactly one step of value iteration for this entry. So each update is a noisy, partial step of value iteration, and the average change is zero for every pair precisely when $Q = Q^*$.

**When it converges.** For finitely many states and actions and bounded rewards, $Q$ tends to $Q^*$ with probability one if every pair $(s,a)$ is updated infinitely often and the step sizes used for each pair satisfy $\sum\alpha = \infty$ and $\sum\alpha^2 < \infty$. We quote this theorem. Its conditions are understandable: the steps must add up to enough to forget a bad start, and shrink enough for the noise to average out. The choice $\alpha = 1/n^{0.7}$ at the $n$-th update of a pair satisfies both, while a constant $\alpha$ keeps following the noise.

## Worked example: five updates by hand

A machine is *good* or *worn*. The good machine is run for a reward of $10$ and becomes worn with probability $0.25$. The worn machine can be run for a reward of $4$, staying worn, or repaired at a cost of $2$, becoming good. With $\gamma = 0.8$ the true values are $Q^*(\text{good},\text{run}) = 40$, $Q^*(\text{worn},\text{run}) = 28$ and $Q^*(\text{worn},\text{repair}) = 30$. The agent knows none of these numbers. It starts from a table of zeros and uses $\alpha = 0.5$.

| transition | target $y$ | new entry |
|---|---|---|
| good, run, $10$, good | $10 + 0.8\cdot 0 = 10$ | $Q(\text{good},\text{run}) = 5$ |
| good, run, $10$, worn | $10 + 0.8\cdot 0 = 10$ | $Q(\text{good},\text{run}) = 7.5$ |
| worn, run, $4$, worn | $4 + 0.8\cdot0 = 4$ | $Q(\text{worn},\text{run}) = 2$ |
| worn, run, $4$, worn | $4 + 0.8\cdot 2 = 5.6$ | $Q(\text{worn},\text{run}) = 3.8$ |
| worn, repair, $-2$, good | $-2 + 0.8\cdot7.5 = 4$ | $Q(\text{worn},\text{repair}) = 2$ |

The last line shows how delayed reward travels. Repairing brought an immediate loss, and yet its value rose, because it led to a state already known to be valuable. Information moves backwards one transition at a time.

## Exploration and exploitation

Always taking the action with the largest current estimate is called *exploiting*. In the example it fails. When the machine is first worn, both entries are zero. If the agent happens to run it, $Q(\text{worn},\text{run})$ becomes positive while $Q(\text{worn},\text{repair})$ stays at $0$. From then on running looks better for ever, repair is never tried, and the estimate settles at $4/(1-0.8) = 20$, the true value of never repairing.

The simplest remedy is the **$\varepsilon$-greedy** rule: with probability $\varepsilon$ choose an action uniformly at random, otherwise choose the best estimate. Every action in a visited state then keeps being tried. Another rule draws actions with probabilities proportional to $e^{Q(s,a)/T}$, so that nearly equal actions are tried nearly equally often. A third starts from estimates that are too high, so that an untried action looks attractive until experience corrects it.

```python
import random

actions = {"good": ["run"], "worn": ["run", "repair"]}

def step(s, a, rng):                       # the world; the learner never looks inside
    if s == "good":
        return 10, "worn" if rng.random() < 0.25 else "good"
    return (4, "worn") if a == "run" else (-2, "good")

def learn(eps, steps=20000, seed=0):
    rng = random.Random(seed)
    Q = {(s, a): 0.0 for s in actions for a in actions[s]}
    count, s = dict.fromkeys(Q, 0), "good"
    for _ in range(steps):
        if rng.random() < eps:
            a = rng.choice(actions[s])
        else:
            a = max(actions[s], key=lambda x: Q[s, x])
        r, t = step(s, a, rng)
        count[s, a] += 1
        target = r + 0.8 * max(Q[t, b] for b in actions[t])
        Q[s, a] += (target - Q[s, a]) / count[s, a] ** 0.7
        s = t
    return Q, count

for eps in (0.0, 0.1):
    Q, count = learn(eps)
    print(eps, {" ".join(k): (round(v, 1), count[k]) for k, v in Q.items()})
```

```output
0.0 {'good run': (26.7, 13), 'worn run': (20.0, 19987), 'worn repair': (0.0, 0)}
0.1 {'good run': (40.2, 15866), 'worn run': (28.0, 215), 'worn repair': (30.1, 3919)}
```

Each entry shows the estimate and the number of tries. Without exploration the agent ran a worn machine $19\,987$ times. The value $26.7$ for the good state is not even right for that policy, whose true value is $35$, because the state was visited only $13$ times. With $\varepsilon = 0.1$ the estimates come close to $40$, $28$ and $30$.

![Estimates for the two actions in the worn state, from the same program. Without exploration the agent never tries repairing and stays at 20. With one random action in ten both estimates approach their true values, and repairing comes out ahead.](../../../figures/machine-learning/decisions-and-learning/q-learning-exploration.svg)

Exploration has a price. In the worn state the rule with $\varepsilon = 0.1$ runs the machine with probability $0.05$ even after everything has been learned. Solving the linear equations for that policy gives values of $39.91$ and $29.83$ instead of $40$ and $30$. It is therefore common to reduce $\varepsilon$ over time, slowly enough that no action is given up too early, or to switch exploration off once learning is finished.

## Learning about one policy while following another

The target contains $\max_{a'}Q(s',a')$, the value of the best next action, whether or not the agent takes it. Q-learning thus learns about the greedy policy while behaving differently. Such methods are called *off-policy*, and they can also learn from transitions recorded earlier or by someone else, as long as these cover the relevant actions.

The related method SARSA puts the action $a'$ actually chosen next into the target, $y = r + \gamma Q(s',a')$. It learns the value of the behaviour including its random actions. Near a cliff, SARSA prefers a path at some distance, since an exploring agent sometimes stumbles, while Q-learning rates the path along the edge as best.

## Large state spaces

A table needs an entry for every pair, which is impossible for images or board positions. One replaces it by a function $Q_w(s,a)$ with parameters $w$, for example a neural network, and changes $w$ to reduce $(y - Q_w(s,a))^2$, treating $y$ as fixed. States never seen then get values by similarity to others. The convergence theorem no longer applies: a change of $w$ for one state alters the targets of others, and the estimates can oscillate or grow without bound. Practical systems keep a store of old transitions to draw from at random and compute targets with a copy of the network that is updated only now and then. A different family of methods, *policy gradients*, adjusts the probabilities of the actions directly in the direction that increases the expected return.

## Common mistakes

- **Confusing reward and value.** Repairing has the lower reward and the higher value.
- **Rewarding the wrong thing.** The agent maximises the number it is given. A cleaning robot paid for each piece of dirt it picks up may learn to drop dirt and collect it again.
- **Judging by the learning curve alone.** The rewards collected while exploring understate the learned policy; test it with exploration switched off.
- **Trusting the maximum of noisy estimates.** The largest of several noisy numbers tends to be too high, so early Q-values are often overestimated, above all when there are many actions.
- **Leaving out the terminal case.** Adding $\gamma\max Q$ after the end of an episode invents a future that does not exist.

## Connections

Value iteration sweeps over all states with a known model; Q-learning does the same work with samples, where the agent happens to be. For games with known rules one can also look ahead from the current position, as described in [game tree search](game-tree-search.md), and strong programs combine that with learned values.
