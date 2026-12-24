---
id: epidemiology-and-public-health/bias-and-causation/causal-diagrams
title: "Causal diagrams"
summary: "Directed acyclic graphs that encode causal assumptions and show which variables to adjust for, and which to leave alone, to estimate an effect."
prerequisites: [epidemiology-and-public-health/bias-and-causation/confounding, epidemiology-and-public-health/bias-and-causation/selection-bias]
tags: [epidemiology, causal-inference, directed-acyclic-graph, collider, back-door-path, confounding]
aliases: [diagrammi causali, grafi aciclici orientati, DAG causali]
references:
  - title: "Causal Diagrams: Pitfalls and Tips"
    author: "E. Suzuki, T. Shinozaki, E. Yamamoto"
    url: "https://doi.org/10.2188/jea.JE20190192"
    license: "CC-BY-4.0"
    note: "Meaning of arrows and of missing arrows, d-separation, back-door paths, M bias and failure of the traditional criteria, randomisation, what DAGs cannot show, choice of confounders."
  - title: "Collider bias undermines our understanding of COVID-19 disease risk and severity"
    author: "G. J. Griffith, T. T. Morris, M. J. Tudball, A. Herbert, G. Mancano, L. Pike, G. C. Sharp, J. Sterne, T. M. Palmer, G. Davey Smith, K. Tilling, L. Zuccolo, N. M. Davies, G. Hemani"
    url: "https://doi.org/10.1038/s41467-020-19478-2"
    license: "CC-BY-4.0"
    note: "Definition of a collider, distortion by conditioning on it through sampling or adjustment, M-bias, hospital and testing samples."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Modern software will adjust an analysis for fifty variables at the press of a key. It will not say whether it should. Some variables must be adjusted for, some may be, and some will ruin a result that was right before. The data alone cannot tell them apart, because the distinction depends on what causes what. A **causal diagram** puts these assumptions on paper. The picture to keep in mind is a network of pipes in which association flows. Some pipes are open, some are blocked, and adjusting for a variable turns a valve, sometimes shut and sometimes *open*.

## Definition

A causal diagram is a **directed acyclic graph**, or **DAG**:

- each *node* is a variable, such as smoking or age, not one of its values;
- an *arrow* $A \to B$ states that $A$ may have a direct effect on $B$, one that does not pass through another variable in the diagram;
- *acyclic* means that no chain of arrows leads back to its starting point. If two things influence each other over time, each time gets its own node.

The strong claims are the arrows that are **missing**. An arrow says that an effect is possible, its absence that there is none for anybody. The diagram must also contain every common cause of any two variables in it, measured or not. Otherwise its conclusions are not justified.

A **path** is any route between two nodes along the arrows, regardless of their direction. Paths from the exposure $E$ to the outcome $D$ are of two main kinds:

- **causal paths**, on which all arrows point from $E$ towards $D$. Together they make up the *total effect*;
- **back-door paths**, which begin with an arrow *into* $E$. They carry association that is not an effect of $E$.

## Three building blocks

Every path is made of three elements. Whether association passes through the middle variable depends on its type:

| structure | example | middle variable left alone | middle variable adjusted for |
|---|---|---|---|
| chain $A\to B\to C$ | salt, blood pressure, stroke | open | blocked |
| fork $A\leftarrow B\to C$ | birth order, mother's age, Down syndrome | open | blocked |
| collider $A\to B\leftarrow C$ | condition A, hospital admission, condition B | **blocked** | **open** |

"Adjusting for" includes stratifying on a variable, putting it in a regression, matching on it and restricting the study to one of its values.

The first two rows are familiar: comparing people of the same age removes what age brings in. The third is the surprise. Two independent causes of a common effect tell us nothing about each other, until we look at people in whom the effect has occurred. If somebody is in hospital and does *not* have the first condition, another reason must have brought them there, and the second becomes more likely. This is the mechanism of Berkson's bias in [selection bias](selection-bias.md). Adjusting for a *consequence* of a collider opens the path partly, in the same way.

A path is blocked if at least one of its elements is blocked. Two variables between which every path is blocked are called **d-separated**, and the diagram predicts that they are independent.

## The back-door rule

To estimate the total effect of $E$ on $D$, find a set of variables $Z$ such that

1. no member of $Z$ is a consequence of $E$;
2. $Z$ blocks every back-door path from $E$ to $D$.

Why this is enough: if both conditions hold, then within a group with the same value $z$ of $Z$, exposed and unexposed people differ in no other cause of $D$ in a systematic way. The risk observed in the exposed members, $P(D \mid E=1, z)$, is therefore the risk that *everyone* in the group would have if exposed. Averaging over the groups, weighted by their size in the population,

$$
P(D \text{ if all exposed}) = \sum_z P(D\mid E=1,z)\,P(z),
$$

and similarly for "none exposed". This is the standardisation used under [confounding](confounding.md), where equal weights for severe and mild cases gave $0.11/0.22 = 0.5$. The diagram tells *which* variables to standardise for, and the formula how. The rule also needs both exposed and unexposed people in every group.

The set is not unique. If a path $E\leftarrow A \to B \to D$ exists, either $A$ or $B$ closes it. Often a few variables are enough.

## Worked example: four answers from one data set

Consider the diagram in the figure, with invented strengths. $C$ causes both $E$ and $D$, $M$ is a step between $E$ and $D$, and $S$ is a consequence of both, for example attending a clinic. All relations are linear: an arrow labelled 0.6 means that raising the first variable by 1 raises the second by 0.6 on average. $E$ and $C$ are scaled to variance 1.

![Left: diagram with arrows C to E, 0.6; C to D, 0.5; E to M, 0.5; M to D, 0.4; E to D, 0.1; E to S and D to S, 1 each. C is a common cause, M a mediator and S a common effect, or collider. Right: slope of D on E after adjusting for nothing, 0.6, back door open; for C, 0.3, the correct total effect; for C and M, 0.1, mediator fixed; for C and S, minus 0.35, collider opened.](../../../figures/epidemiology-and-public-health/bias-and-causation/dag-and-adjustment.svg)

**The truth.** Multiply along each causal path and add the paths: $0.1 + 0.5\times0.4 = 0.3$.

**Adjusting for nothing.** The back-door path $E \leftarrow C\to D$ is open and adds $0.6 \times 0.5 = 0.3$. The slope is 0.6, twice the effect.

**Adjusting for $C$.** The only other path between $E$ and $D$ runs through $S$ and is blocked by the collider. The result is 0.3, which is correct.

**Adjusting for $C$ and $M$.** The indirect path is blocked and only the direct part, 0.1, is left. This is a wrong answer to the question about the total effect, although the number has a meaning of its own.

**Adjusting for $C$ and $S$.** Within a level of $C$, write $D = 0.3E+v$ and $S = E+D+w = 1.3E+v+w$, where $v$ and $w$ are independent of each other and of $E$ and both have variance 1. Knowing $E$ and $S$ reveals the sum $v+w = S-1.3E$. As $v$ and $w$ vary equally, half of that sum is on average due to $v$. The best prediction of $D$ is

$$
0.3E+\tfrac12(S-1.3E) = (0.3-0.65)\,E+\tfrac12 S = -0.35\,E+\tfrac12 S .
$$

The slope is $-0.35$. A harmful exposure appears protective, and the only mistake was to include one variable too many.

**Check.** If $E$ had no effect whatever, the same calculation would give $0-\tfrac12\times1 = -0.5$: an association made entirely by the adjustment. If $S$ were not influenced by $D$, it would carry no news about $v$, and the slope would remain 0.3.

## Where the older criteria fail

The traditional definition calls a variable a confounder if it is associated with the exposure, associated with the outcome among the unexposed, and not on the path between them. Consider

$$
E \leftarrow A \to L \leftarrow B \to D .
$$

$L$ is associated with $E$ through $A$ and with $D$ through $B$, and it is on no causal path. It may even have been measured before the exposure. All three criteria are met. Yet the only back-door path is already blocked at the collider $L$, and adjusting for $L$ opens it. From the shape of the drawing this is called **M-bias**. The remedy is to leave $L$ alone, or to adjust for $A$ or $B$ as well.

How serious is it? If every arrow has a strength of 0.6 between variables of variance 1 and $E$ has no effect on $D$, the correlations are $r_{EL} = r_{LD} = 0.36$ and $r_{ED}=0$. The adjusted slope is

$$
\frac{r_{ED}-r_{EL}\,r_{LD}}{1-r_{EL}^2} = \frac{-0.1296}{0.8704} = -0.15 .
$$

The error is real but moderate, even with strong arrows, because it is diluted at every step. If $L$ is also a common cause of $E$ and $D$, omitting it may do more harm than including it.

## Randomisation and selection in a diagram

If chance alone decides the exposure, nothing in the diagram has an arrow into $E$. Without such an arrow there is no back door, and nothing needs to be adjusted for. This is the graphical form of the case for *randomised controlled trials*. What happens after randomisation is not protected: restricting the analysis to those who stayed can still open a collider.

Selection is drawn as a node with a box around it, since a study includes only one of its values. If risk factor and disease both influence who is tested or admitted to hospital, a sample of tested or admitted people is conditioned on a collider before any analysis begins.

## Common mistakes and limits

- **"The diagram discovers causes."** It works out the consequences of assumptions. Several diagrams may fit the same data equally well.
- **"Adjust for everything that was measured."** The example shows a worse result with $C$ and $S$ than with nothing.
- **"Let the change in the estimate decide."** Adjusting for $M$ or $S$ changed it greatly, in the wrong direction.
- **"An arrow shows a strong or harmful effect."** It shows neither size nor sign, and a DAG does not display *effect modification*.
- **Chance is not in the picture.** The rules describe what holds on average in large populations.
- **Unmeasured variables stay on the paper.** If the only variable that closes a path was not measured, the honest conclusion is that the effect cannot be estimated in this way.

True diagrams are seldom known completely. Their value is that a disagreement about an analysis becomes a disagreement about a particular arrow, which can be discussed.

## Place in the wiki

This page unites [confounding](confounding.md), an open fork, with [selection bias](selection-bias.md), an opened collider. *Information bias* can be drawn too, with separate nodes for a variable and its recorded value. The *Bradford Hill criteria* address the step before: whether there is reason to draw the arrow at all.
