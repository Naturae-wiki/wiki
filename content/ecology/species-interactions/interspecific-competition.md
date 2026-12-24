---
id: ecology/species-interactions/interspecific-competition
title: "Interspecific competition"
summary: "The Lotka–Volterra competition model, the condition for coexistence, and competitive exclusion in experiments."
prerequisites: [ecology/species-interactions/ecological-niche, ecology/populations/logistic-population-growth, differential-equations/ordinary-differential-equations/linear-systems-of-odes]
tags: [ecology, competition, coexistence, competitive-exclusion, lotka-volterra]
aliases: [competizione interspecifica, principio di esclusione competitiva, modello di competizione di Lotka-Volterra]
references:
  - title: "Biology 2e, Community Ecology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66698/index.cnxml"
    license: "CC-BY-4.0"
    note: "Checked: competitive exclusion principle; Paramecium aurelia displaces P. caudatum in mixed culture, both grow alone; resource partitioning. The model is derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Two species compete when each lowers the growth of the other, usually because both draw on something in short supply: food, light, nesting holes, space. The individuals need not meet. A plant that takes up nitrate first harms its neighbour without touching it (*exploitation* competition); a bird that chases another from a nest hole harms it directly (*interference* competition).

Will both species persist, or will one replace the other? Being "the stronger competitor" is not a sufficient answer. What decides is a comparison between two effects: how much a species is held back by its own members and how much by the members of the other. If each species limits itself more than it limits its rival, both can stay.

## Extending the logistic equation

In [logistic growth](../populations/logistic-population-growth.md) every individual uses up a share $1/K$ of the room available to its population. Let $N_1$ and $N_2$ be the densities of two species, with intrinsic growth rates $r_1, r_2$ and carrying capacities $K_1, K_2$ when each lives alone. Suppose that one individual of species 2 weighs on species 1 as much as $\alpha_{12}$ individuals of species 1 would, and define $\alpha_{21}$ in the same way for the effect of species 1 on species 2. Then

$$\frac{\dd N_1}{\dd t} = r_1 N_1\left(1 - \frac{N_1 + \alpha_{12}N_2}{K_1}\right), \qquad \frac{\dd N_2}{\dd t} = r_2 N_2\left(1 - \frac{N_2 + \alpha_{21}N_1}{K_2}\right).$$

These are the **Lotka–Volterra competition equations**. The *competition coefficients* $\alpha$ are dimensionless exchange rates between individuals; the first index names the species that suffers. With $\alpha_{12} = 0.5$, two individuals of species 2 crowd species 1 as much as one of its own. With both coefficients at zero, two separate logistic equations return.

## Lines of zero growth

Apart from $N_1 = 0$, species 1 stands still where

$$N_1 + \alpha_{12}N_2 = K_1 ,$$

a straight line from $(K_1, 0)$ to $(0, K_1/\alpha_{12})$. Below it species 1 increases, above it decreases. Species 2 has the line $N_2 + \alpha_{21}N_1 = K_2$, from $(0, K_2)$ to $(K_2/\alpha_{21}, 0)$. The relative position of the two lines determines the outcome.

![Two phase planes of the competition equations with carrying capacities 100 and 80. Solid blue line: species 1 constant; dashed red line: species 2 constant; thin curves with arrows: computed trajectories. Left, coefficients 0.6 and 0.5: all trajectories shown reach the filled point where both species persist. Right, coefficients 1.6 and 1.4: the crossing point, drawn open, is unstable, and trajectories end on one axis or the other according to where they began.](../../../figures/ecology/species-interactions/competition-phase-planes.svg)

## The condition for coexistence

The quickest route is to ask whether each species can *invade*, that is, increase from very low numbers when the other is settled at its carrying capacity.

Put $N_2 = K_2$ and $N_1 \approx 0$ in the first equation. The growth rate per individual of species 1 is

$$\frac{1}{N_1}\frac{\dd N_1}{\dd t} \approx r_1\left(1 - \frac{\alpha_{12}K_2}{K_1}\right),$$

positive when $\alpha_{12} < K_1/K_2$. By the same argument species 2 invades when $\alpha_{21} < K_2/K_1$. If both hold, neither can be lost once it is rare, and the two coexist:

$$\alpha_{12} < \frac{K_1}{K_2} \quad\text{and}\quad \alpha_{21} < \frac{K_2}{K_1} .$$

Multiplying the inequalities gives $\alpha_{12}\alpha_{21} < 1$: competition between species must, on the whole, be weaker than competition within them. This product condition is necessary but not sufficient, because unequal carrying capacities can still exclude one species.

To confirm that the mixed equilibrium is stable, solve the two line equations:

$$N_1^* = \frac{K_1 - \alpha_{12}K_2}{1 - \alpha_{12}\alpha_{21}}, \qquad N_2^* = \frac{K_2 - \alpha_{21}K_1}{1 - \alpha_{12}\alpha_{21}} .$$

The [linearised system](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md) at this point has the matrix

$$J = -\begin{pmatrix} r_1N_1^*/K_1 & \alpha_{12}\,r_1N_1^*/K_1 \\ \alpha_{21}\,r_2N_2^*/K_2 & r_2N_2^*/K_2 \end{pmatrix}.$$

Its trace is negative, and its determinant is

$$\det J = \frac{r_1r_2N_1^*N_2^*}{K_1K_2}\,(1 - \alpha_{12}\alpha_{21}) .$$

When both densities are positive, the equilibrium is thus stable if $\alpha_{12}\alpha_{21} < 1$ and a saddle if $\alpha_{12}\alpha_{21} > 1$.

## Four outcomes

| Species 1 can invade | Species 2 can invade | Result |
|---|---|---|
| yes | yes | stable coexistence |
| yes | no | species 1 excludes species 2 |
| no | yes | species 2 excludes species 1 |
| no | no | one is excluded; which one depends on the starting densities |

In the last case each species harms the other more than itself, and an established population resists the newcomer. This is called a *priority effect*. The growth rates $r_1$ and $r_2$ do not appear in the invasion conditions: fast growth does not by itself win here, although it can shift the boundary between the two final states in the fourth case.

## A worked example

Let $K_1 = 100$ and $K_2 = 80$ individuals per hectare, and $r_1 = r_2 = 0.5\unit{year^{-1}}$ (invented values).

**Weak competition**, $\alpha_{12} = 0.6$ and $\alpha_{21} = 0.5$. The limits are $K_1/K_2 = 1.25$ and $K_2/K_1 = 0.8$; both coefficients are below them, so the species coexist, at

$$N_1^* = \frac{100 - 0.6\times 80}{1 - 0.3} = \frac{52}{0.7} = 74.3, \qquad N_2^* = \frac{80 - 0.5\times 100}{0.7} = \frac{30}{0.7} = 42.9 .$$

Each is rarer than it would be alone, but together they number 117, more than either carrying capacity: their demands overlap only in part. The eigenvalues of $J$ are $-0.139$ and $-0.5\unit{year^{-1}}$, both negative. The slower one gives a return time of $1/0.139 = 7.2$ years.

**Strong competition**, $\alpha_{12} = 1.6$ and $\alpha_{21} = 1.4$. Both exceed their limits. The mixed equilibrium lies at $(22.6, 48.4)$ with eigenvalues $+0.085$ and $-0.5\unit{year^{-1}}$: a saddle. Integrating the equations from $(12, 5)$ leads to species 1 alone, at 100; from $(5, 12)$, to species 2 alone, at 80.

**A limiting case.** If individuals of the two species are fully interchangeable, $\alpha_{12} = \alpha_{21} = 1$. The lines of zero growth are parallel and never cross, and the species with the larger $K$ excludes the other. If the two $K$ are also equal, the lines coincide and every mixture on them is an equilibrium, with nothing to restore a proportion once it has changed.

## Competitive exclusion in experiments

The limiting case leads to the **competitive exclusion principle**: two species limited by the same resources in the same way, in a constant and uniform environment, do not coexist indefinitely.

The classic demonstration uses two ciliates, *Paramecium aurelia* and *Paramecium caudatum*. Each grows well in its own culture. In a shared culture, where they compete for the same food, *P. aurelia* persists and *P. caudatum* dies out. In the language of the model, *P. aurelia* can invade and *P. caudatum* cannot.

The principle does not say that similar species cannot share a habitat, since many do. It directs attention to what differs between them. Species may take different foods, feed in different places or be active at different times. Such *resource partitioning*, described under [ecological niche](ecological-niche.md), lowers the coefficients $\alpha$ while each species goes on limiting itself. The differences may have evolved under competition, or may have existed before the species met; the pattern alone does not tell which.

## Common mistakes and limits

- **"The species with the larger $K$ wins."** This is guaranteed when the coefficients equal 1, not in general. In the weak case above both persist, and in the strong case the species with $K = 80$ can win.
- **"Coexistence means no competition."** At the stable point both densities are below their values alone. A removal experiment, in which the remaining species increases, can reveal it.
- **"Overlap in diet proves competition."** If the shared food is not limiting, overlap may cost nothing.
- **Coefficients are descriptive.** The $\alpha$ summarise the result of competition without naming the resource, and may change with density or environment. Models that follow the resource itself explain more but need more data.
- **Constant conditions.** Disturbance, predation and variable weather can delay exclusion or prevent it. They can also hasten it.

## Connections

The model joins two [logistic equations](../populations/logistic-population-growth.md) and gives a quantitative form to niche overlap. *Predator–prey dynamics* applies the same phase-plane analysis to an interaction with opposite signs, where oscillations become possible. At the scale of a whole community, the balance between exclusion and coexistence helps to set *species diversity*, and the replacement of early colonists by stronger competitors is one of the processes at work in *ecological succession*.
