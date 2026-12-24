---
id: nuclear-physics/decays/decay-chains
title: Decay chains
summary: Sequences of radioactive decays with parent and daughter activities, including secular and transient equilibrium.
prerequisites: [nuclear-physics/decays/radioactive-decay-law]
tags: [nuclear-physics, radioactivity, decay-chain, secular-equilibrium, bateman-equations]
aliases: [catene di decadimento, famiglie radioattive, equilibrio secolare]
references:
  - title: Decay chain
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Decay_chain
    license: CC-BY-SA-4.0
    note: Checked every step and half-life of the uranium-238 series, the count of 8 alpha and 6 beta decays, and the parents and end products of the four series.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The product of a radioactive decay is often radioactive too. It decays into a third nuclide, which may decay in turn, until a stable one is reached. Such a sequence is a decay chain. Uranium-238 needs fourteen decays to become lead-206, and this is why short-lived nuclides such as radon-222, with a half-life under four days, still exist on an Earth billions of years old: they are constantly being made. The mathematics of chains also explains how a hospital can draw a fresh supply of a six-hour nuclide from the same container every day.

## The idea in words

Think of a row of leaking buckets, each dripping into the next. The leak from a bucket is proportional to the water in it, as the [radioactive decay law](radioactive-decay-law.md) requires. If the first bucket is huge and leaks slowly, it feeds the second at a nearly constant rate. The level in the second bucket rises until its own leak matches the inflow, and then stays put. The flow is now the same through every bucket, although the amounts of water are very different: a bucket with a large hole holds little.

In the language of nuclei, the flow is the **activity**, the number of decays per second. A steady state in which all activities are equal is called *secular equilibrium*.

## Precise statement

Consider a parent 1 that decays into a daughter 2, which decays into 3. Let $N_i(t)$ be the numbers of nuclei and $\lambda_i=\ln2/t_{1/2,i}$ the decay constants, in $\mathrm{s^{-1}}$, with $t_{1/2,i}$ the half-lives. Then

$$
\frac{\dd N_1}{\dd t}=-\lambda_1N_1,\qquad \frac{\dd N_2}{\dd t}=\lambda_1N_1-\lambda_2N_2 .
$$

The activities are $A_i=\lambda_iN_i$. For a sample that at $t=0$ contains $N_1(0)$ parents and no daughters,

$$
N_2(t)=N_1(0)\,\frac{\lambda_1}{\lambda_2-\lambda_1}\left(e^{-\lambda_1t}-e^{-\lambda_2t}\right),
$$

$$
A_2(t)=A_1(t)\,\frac{\lambda_2}{\lambda_2-\lambda_1}\left[1-e^{-(\lambda_2-\lambda_1)t}\right].
$$

If only a fraction $b$ of the parent decays leads to the daughter (the *branching ratio*), both right-hand sides are multiplied by $b$. Note that $A_2$ is not $-\dd N_2/\dd t$: it counts the decays of the daughter, not the net change of its number.

## Derivation

Insert $N_1=N_1(0)e^{-\lambda_1t}$ in the second equation and move the loss term to the left:

$$
\frac{\dd N_2}{\dd t}+\lambda_2N_2=\lambda_1N_1(0)\,e^{-\lambda_1t}.
$$

This is a linear [first-order ODE](../../differential-equations/ordinary-differential-equations/first-order-odes.md). Multiply by the integrating factor $e^{\lambda_2t}$. The left side becomes $\frac{\dd}{\dd t}(N_2e^{\lambda_2t})$ and the right side $\lambda_1N_1(0)e^{(\lambda_2-\lambda_1)t}$. Integrating from $0$ to $t$ with $N_2(0)=0$ gives

$$
N_2\,e^{\lambda_2t}=N_1(0)\,\frac{\lambda_1}{\lambda_2-\lambda_1}\left[e^{(\lambda_2-\lambda_1)t}-1\right],
$$

and multiplying by $e^{-\lambda_2t}$ yields the solution. Multiplying by $\lambda_2$ and dividing by $A_1=\lambda_1N_1(0)e^{-\lambda_1t}$ yields the ratio of activities.

**When the daughter is most active.** Setting $\dd N_2/\dd t=0$ gives $\lambda_1e^{-\lambda_1t}=\lambda_2e^{-\lambda_2t}$, so

$$
t_\text{max}=\frac{\ln(\lambda_2/\lambda_1)}{\lambda_2-\lambda_1}.
$$

At that moment gain equals loss, which means $A_2=A_1$ exactly (or $bA_1$ with branching). The two activity curves cross at the maximum of the daughter.

**Longer chains.** For $N_n$ the same steps can be repeated. The [Laplace transform](../../analysis/fourier-analysis-and-transforms/laplace-transform.md) does it at once: with only parents at the start, $\tilde N_1=N_1(0)/(s+\lambda_1)$ and $\tilde N_n=\lambda_{n-1}\tilde N_{n-1}/(s+\lambda_n)$, where $s$ is the transform variable. The product of simple fractions is split into partial fractions, one for each $\lambda_i$, giving the *Bateman equations*

$$
N_n(t)=N_1(0)\left(\prod_{i=1}^{n-1}\lambda_i\right)\sum_{i=1}^n\frac{e^{-\lambda_it}}{\prod_{j\ne i}(\lambda_j-\lambda_i)} ,
$$

valid when all the decay constants are different. For $n=2$ this is the formula above.

## The three regimes

**Secular equilibrium: the parent lives very much longer, $\lambda_1\ll\lambda_2$.** Over times short compared with the parent's half-life, $A_1$ is constant and

$$
A_2\approx A_1\left(1-e^{-\lambda_2t}\right)\to A_1,\qquad \frac{N_2}{N_1}\to\frac{\lambda_1}{\lambda_2}=\frac{t_{1/2,2}}{t_{1/2,1}} .
$$

The daughter grows in with *its own* half-life. In a long chain with a very long-lived first member, the argument applies to each step in turn, and all activities become equal.

**Transient equilibrium: the parent lives longer, but its decay is noticeable, $\lambda_1<\lambda_2$.** Once $e^{-(\lambda_2-\lambda_1)t}$ has died out,

$$
\frac{A_2}{A_1}\to\frac{\lambda_2}{\lambda_2-\lambda_1}>1 .
$$

Both activities then fall with the half-life of the *parent*, and the daughter's is the larger (before any branching factor), because it reflects the parent's higher activity a little earlier.

**No equilibrium: the parent is shorter-lived, $\lambda_1>\lambda_2$.** The parent disappears, and the accumulated daughter is left to decay with its own half-life. The ratio $A_2/A_1$ grows without limit.

![Activities of parent (solid) and daughter (dashed) in units of the parent's initial activity. Left: radon grows to the constant activity of radium. Centre: technetium-99m peaks at 23 hours, marked by a dot, and then follows molybdenum-99. Right: polonium-218 is gone within half an hour and lead-214 is left to decay alone](../../../figures/nuclear-physics/decays/parent-daughter-activities.svg)

## The natural series

Alpha decay lowers the mass number $A$ by four, while beta and gamma decay leave it alone. The remainder of $A$ divided by four is therefore the same along a whole chain, and there are exactly four series of heavy nuclides:

| $A$ | Long-lived parent | Half-life (years) | Stable end |
|---|---|---|---|
| $4n$ | thorium-232 | $1.41\times10^{10}$ | lead-208 |
| $4n+1$ | neptunium-237 | $2.14\times10^{6}$ | thallium-205 |
| $4n+2$ | uranium-238 | $4.46\times10^{9}$ | lead-206 |
| $4n+3$ | uranium-235 | $7.04\times10^{8}$ | lead-207 |

The neptunium parent is far too short-lived to have survived since the Earth formed. Only the slow last step of that series, the decay of bismuth-209, is left from the original supply.

![The uranium-238 series on a chart of mass number against atomic number. Each alpha decay moves two places left and four units down, each beta decay one place right. Half-lives run from 4.46 billion years for uranium-238 to 164 microseconds for polonium-214. Rare side branches are left out](../../../figures/nuclear-physics/decays/uranium-238-series.svg)

The end points fix the number of decays. From uranium-238 to lead-206, $A$ falls by $32$, so there are $8$ alpha decays. They alone would lower $Z$ by $16$, from $92$ to $76$. Lead has $82$, so $6$ beta-minus decays are needed.

## Worked examples

**Radium and radon.** One gram of radium-226 ($t_{1/2}=1600$ years) contains $2.66\times10^{21}$ atoms and has an activity of $3.66\times10^{10}\unit{Bq}$. Seal it in a tube. Radon-222 ($3.82$ days) grows in and reaches $99\%$ of this activity after $\log_2100=6.64$ of its half-lives, or $25$ days. The number of radon atoms is smaller than that of radium by the ratio of half-lives, $1.53\times10^5$. The mass of radon is only $6.4\unit{\mu g}$, yet it is as active as the gram of radium.

**Radium in uranium ore.** In old, undisturbed ore radium-226 is in equilibrium with uranium-238, so $N_\text{Ra}/N_\text{U}=1600/(4.463\times10^9)=3.6\times10^{-7}$. Multiplying by the ratio of masses $226/238$, a tonne of uranium is accompanied by $0.34\unit{g}$ of radium.

**A technetium generator.** Molybdenum-99 ($65.9$ hours) decays to the isomer technetium-99m ($6.01$ hours) in about $88\%$ of cases. The decay constants are $0.01051$ and $0.1152\unit{h^{-1}}$. If all technetium is washed out at $t=0$, its activity peaks at

$$
t_\text{max}=\frac{\ln(0.1152/0.01051)}{0.1152-0.01051}\unit{h}\approx22.9\unit{h},
$$

where it is $0.69$ of the initial molybdenum activity. Extraction once a day therefore comes very close to the optimum. If left alone, the ratio of activities tends to $1.100\times0.877=0.97$: the branching brings it slightly below one.

## Checks

- **Dimensions.** $\lambda_1/(\lambda_2-\lambda_1)$ is a pure number, and $t_\text{max}$ is the logarithm of a pure number divided by a rate, a time.
- **Early times.** Expanding the exponentials, $N_2\approx N_1(0)\lambda_1t$: at first every decayed parent is still present as a daughter.
- **Equal constants.** For $\lambda_2\to\lambda_1=\lambda$ the formula seems to be $0/0$, but its limit is finite, $N_2=N_1(0)\,\lambda t\,e^{-\lambda t}$, with the maximum at $t=1/\lambda$.
- **Stable daughter.** For $\lambda_2\to0$, $N_2\to N_1(0)(1-e^{-\lambda_1t})$, so parents and daughters add up to $N_1(0)$.

## Common mistakes

- **Equating numbers instead of activities.** In secular equilibrium $\lambda_iN_i$ is common to all members, not $N_i$.
- **Thinking that equilibrium takes a few half-lives of the parent.** For $\lambda_1\ll\lambda_2$ it takes a few half-lives of the *daughter*.
- **Adding or removing half-lives.** The half-life of a chain is not the sum of the half-lives of its members.
- **Assuming equilibrium in any sample.** Freshly purified uranium has lost its daughters, and in rock the gas radon can escape. The equations need a closed system and the correct initial amounts.
- **Forgetting the total activity.** Old ore, with uranium-238 and all its daughters in equilibrium, is $14$ times as active as its uranium-238 alone, before counting the uranium-235 series.

## Connections

The single-step case is the [radioactive decay law](radioactive-decay-law.md). The pages *alpha decay* and *beta decay* explain the individual steps and why their half-lives differ so much; *gamma decay* explains isomers such as technetium-99m. The equations are an example of a triangular [linear system of ODEs](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md). Radon and its daughters matter in [radiation protection](../../medical-physics/medical-physics/radiation-protection.md), and similar chains of beta decays follow *nuclear fission* and the *r- and s-processes*.
