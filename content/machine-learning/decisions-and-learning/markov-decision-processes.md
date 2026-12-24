---
id: machine-learning/decisions-and-learning/markov-decision-processes
title: Markov decision processes
summary: Choosing actions with uncertain results to maximise long-term reward, with the Bellman equation.
prerequisites: [probability-and-statistics/stochastic-processes/markov-chains, algorithms-and-data-structures/design-techniques/dynamic-programming]
tags: [reinforcement-learning, dynamic-programming, markov-chains]
aliases: [processi decisionali di Markov, MDP, equazione di Bellman]
references:
  - title: "Dive into Deep Learning: Markov Decision Process (MDP)"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_reinforcement-learning/mdp.md
    license: CC-BY-SA-4.0
    note: Checked the definition by states, actions, transition probabilities and rewards, the discounted return and the role of the state.
  - title: "Dive into Deep Learning: Value Iteration"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_reinforcement-learning/value-iter.md
    license: CC-BY-SA-4.0
    note: Checked the value function, the action values, the optimality equation and the value iteration update.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A machine in a workshop is wearing out. We can keep running it for a small profit or stop and pay for a repair, which costs money today and brings larger profits later. Chance plays a part too, because we do not know when the next breakdown of quality will come. Problems of this kind, with repeated choices, uncertain results and consequences that arrive late, are described by Markov decision processes. The idea that solves them is to give every situation a number, its value, which sums up all the future that can be expected from it. Once the values are known, looking one step ahead is enough to act optimally.

## The model

A finite **Markov decision process** consists of

- a finite set of states $s$, and for each state a finite, non-empty set of actions $a$;
- transition probabilities $P(s'\mid s, a)$, the chance of being in $s'$ next if we take $a$ in $s$, with $\sum_{s'}P(s'\mid s,a) = 1$;
- rewards $r(s,a)$, the expected gain from taking $a$ in $s$;
- a discount factor $\gamma$ with $0 \le \gamma < 1$.

As in a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md), the next state depends on the past only through the present state, and here also on the present action. A **policy** $\pi$ is a rule that names an action $\pi(s)$ for each state. Once a policy is fixed, no choices are left and the process becomes a Markov chain with transition matrix $P_\pi(s, s') = P(s'\mid s, \pi(s))$ and a reward attached to each state.

The quantity to maximise is the expected **discounted return**

$$
V^\pi(s) = E\big[\, r_0 + \gamma r_1 + \gamma^2 r_2 + \cdots \mid s_0 = s \,\big],
$$

the **value** of $s$ under $\pi$. Discounting expresses that a reward now is worth more than the same reward later, and it keeps the sum finite: if $|r| \le R$, then $|V^\pi| \le R/(1-\gamma)$. One can also read $1 - \gamma$ as the probability that the process ends after each step.

## The Bellman equations

Split the return into the first reward and the rest, $r_0 + \gamma\,(r_1 + \gamma r_2 + \cdots)$. The bracket is the return starting from the next state. Its expected value, given that this state is $s'$, is $V^\pi(s')$ by the Markov property. Therefore

$$
V^\pi(s) = r(s,\pi(s)) + \gamma\sum_{s'} P(s'\mid s,\pi(s))\,V^\pi(s') .
$$

This is one linear equation per state, so evaluating a policy means solving a linear system.

For the best possible value $V^*(s) = \max_\pi V^\pi(s)$, the first action is to be chosen as well, and the rest of the plan should be the best one for wherever we land:

$$
V^*(s) = \max_a \Big[\, r(s,a) + \gamma \sum_{s'}P(s'\mid s,a)\,V^*(s') \Big].
$$

This is the **Bellman optimality equation**. The bracket is called $Q^*(s,a)$, the value of taking $a$ now and acting optimally afterwards. The equation is [dynamic programming](../../algorithms-and-data-structures/design-techniques/dynamic-programming.md) with one difference: states can be revisited, so there is no order in which each value depends only on values already computed. The unknowns appear on both sides, and the maximum makes the equation nonlinear.

## Worked example: run or repair

A machine is *good* or *worn*. A good machine runs for a reward of $10$ and becomes worn with probability $0.25$. A worn machine can be run for a reward of $4$ and stays worn, or be repaired at a cost of $2$ (reward $-2$) and be good at the next step. Take $\gamma = 0.8$; the numbers are invented. The only choice is in the worn state.

*Policy "never repair".* The worn state earns $4$ for ever, so $V(\text{worn}) = 4/(1 - 0.8) = 20$. For the good state $V = 10 + 0.8\,(0.75\,V + 0.25\cdot 20) = 14 + 0.6\,V$, hence $V(\text{good}) = 35$.

*Policy "repair".* Now $V(\text{worn}) = -2 + 0.8\,V(\text{good})$. Inserting this,

$$
V(\text{good}) = 10 + 0.6\,V(\text{good}) + 0.2\,\big(-2 + 0.8\,V(\text{good})\big) = 9.6 + 0.76\,V(\text{good}),
$$

so $V(\text{good}) = 9.6/0.24 = 40$ and $V(\text{worn}) = 30$. Repair is better from both states. The optimality equation confirms it: in the worn state running gives $4 + 0.8 \cdot 30 = 28$ and repairing gives $-2 + 0.8\cdot 40 = 30$, so the maximum is $30$, as required.

![Left: the two states of the machine with the actions, probabilities and rewards; bold marks the optimal actions. Right: value iteration started from zero approaches the optimal values 40 and 30, shown as dashed lines.](../../../figures/machine-learning/decisions-and-learning/machine-repair-values.svg)

*How far ahead we look matters.* With $\gamma = 0$ only the next reward counts, and running wins with $4$ against $-2$. For general $\gamma$, never repairing gives $V(\text{worn}) = 4/(1-\gamma)$, and this policy is optimal as long as repairing once does no better, $-2 + \gamma V(\text{good}) \le V(\text{worn})$, with both values taken under the policy itself. Setting the two sides equal leads to $7\gamma^2 - 11\gamma + 4 = 0$, with roots $\gamma = 4/7$ and $\gamma = 1$. Below $4/7 \approx 0.57$ the repair does not pay; between $4/7$ and $1$ it does.

## Why value iteration works

Let $T$ be the operation that takes any table of values $V$ to the right-hand side of the optimality equation:

$$
(TV)(s) = \max_a\Big[\, r(s,a) + \gamma\sum_{s'}P(s'\mid s,a)V(s')\Big].
$$

**Value iteration** starts from any table and applies $T$ repeatedly. Measure the distance of two tables by $\|U - V\| = \max_s|U(s) - V(s)|$.

**Theorem.** $\|TU - TV\| \le \gamma\,\|U - V\|$. Consequently $T$ has exactly one fixed point, value iteration converges to it from every start, and the fixed point is $V^*$.

*Proof.* For a fixed action the two brackets differ by $\gamma\sum_{s'}P(s'\mid s,a)\,(U(s')-V(s'))$. This is $\gamma$ times an average of numbers of size at most $\|U-V\|$. If all brackets change by at most $c$, their maximum changes by at most $c$. This proves the inequality. It follows that successive iterates satisfy $\|V_{k+1}-V_k\| \le \gamma^k\|V_1 - V_0\|$. The steps are bounded by a geometric series, so the iterates converge, and the limit $V$ satisfies $TV = V$. Two fixed points would have distance at most $\gamma$ times itself, which must be zero.

It remains to show that the fixed point $V$ is the best value. For every policy and state, $V(s) \ge r(s,\pi(s)) + \gamma\sum_{s'} P_\pi(s,s')V(s')$, since the maximum is at least the bracket of $\pi(s)$. Applying this inequality to $V(s')$ on the right, $n$ times in all, shows that $V(s)$ is at least the expected reward of the first $n$ steps under $\pi$ plus $\gamma^n$ times an average of $V$. As $n \to \infty$ the last part vanishes and $V \ge V^\pi$. The same argument covers policies that change with time or choose at random, since a maximum is also at least any average of the brackets. If $\pi$ picks a maximising action in every state, each inequality is an equality and $V = V^\pi$. $\blacksquare$

The proof gives more than convergence. A single rule that depends on the present state only, without randomness and without a clock, is optimal from all states at once. It is found by acting **greedily**: choose the action with the largest bracket. The error after $k$ steps is at most $\gamma^k\|V_1 - V_0\|/(1-\gamma)$.

```python
g = 0.8
model = {"good": {"run": (10, {"good": 0.75, "worn": 0.25})},
         "worn": {"run": (4, {"worn": 1.0}), "repair": (-2, {"good": 1.0})}}

def q(V, s, a):
    r, P = model[s][a]
    return r + g * sum(p * V[t] for t, p in P.items())

V = {s: 0.0 for s in model}
for k in range(1, 41):
    V = {s: max(q(V, s, a) for a in model[s]) for s in model}
    if k in (1, 2, 3, 10, 40):
        best = max(model["worn"], key=lambda a: q(V, "worn", a))
        print(k, round(V["good"], 3), round(V["worn"], 3), best)
```

```output
1 10.0 4.0 run
2 16.8 7.2 repair
3 21.52 11.44 repair
10 36.121 26.121 repair
40 39.995 29.995 repair
```

The second line can be checked by hand: $10 + 0.8\,(0.75\cdot10 + 0.25\cdot4) = 16.8$, and in the worn state running gives $4 + 0.8\cdot4 = 7.2$ against $-2 + 0.8\cdot10 = 6$ for repairing. The last column names the greedy action for the values of that line. It is right from the second iteration on, long before the values have settled. The bound on the error after $40$ steps is $0.8^{40}\cdot 10/0.2 = 0.0066$, and the actual error is $0.005$.

## Policy iteration

A second method alternates two steps: solve the linear system for the current policy, then make the policy greedy with respect to its values. In the example start with "never repair", whose values are $35$ and $20$. In the worn state running gives $20$ and repairing $-2 + 0.8\cdot35 = 26$, so the policy changes to "repair". Its values are $40$ and $30$, and no action improves on them, so the method stops. Each change of policy raises some value and lowers none. A finite problem has finitely many policies, so the process ends, at a policy that satisfies the optimality equation.

## Common mistakes

- **Leaving information out of the state.** The method assumes that the state contains everything relevant to the future. If the chance of failure depends on the age of the machine, the age belongs in the state.
- **Choosing the largest immediate reward.** Being greedy with respect to $r$ is not the same as being greedy with respect to $r + \gamma \sum P V^*$. Here the first rule never repairs.
- **Averaging after the maximum.** The action is chosen before the outcome is known, so the maximum stands outside the sum over $s'$.
- **Taking $\gamma = 1$ without care.** The sum may diverge and the contraction is lost. Problems that end with certainty after a bounded number of steps are safe.

## Connections

If every action has a certain result, the task is to find a path through a graph with the largest discounted reward, a relative of the shortest path problem. One sweep of value iteration costs time proportional to the number of possible transitions, which is small here and hopeless when the state is a chess position or an image. Reinforcement learning, treated in a later page, starts from the same equation when $P$ and $r$ are unknown and must be learned by acting.
