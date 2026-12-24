---
id: ecology/populations/age-structured-populations
title: "Age-structured populations"
summary: "The Leslie matrix, whose leading eigenvalue is the growth rate and whose eigenvector is the stable age distribution."
prerequisites: [ecology/populations/survivorship-and-life-tables, algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [ecology, demography, leslie-matrix, age-structure, population-growth]
aliases: [matrice di Leslie, popolazioni strutturate per età, distribuzione stabile delle età]
references:
  - title: "Biology 2e, Population Demography"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66686/index.cnxml"
    license: "CC-BY-4.0"
    note: "Life tables by age interval, survivorship and mortality rates: the data from which the matrix is built. It does not treat the Leslie matrix."
  - title: "Biology 2e, Human Population Growth"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66696/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of age structure and the excess of young individuals in rapidly growing populations."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two populations of the same species, each of 100 females, can have very different futures. If one consists of young adults and the other of old animals near the end of life, the first will soon grow and the second will first collapse, even though every female follows the same [life table](survivorship-and-life-tables.md). The total number is not enough to predict the next year; we need the number in each age class. The **Leslie matrix** turns those numbers into next year's numbers. Its eigenvalues and eigenvectors then answer the long-term questions: how fast the population finally grows, and with what mixture of ages.

## From a life table to a matrix

Count females only, once a year, just before the breeding season. The youngest animals present are then almost one year old, so the classes are ages $1, 2, \dots, k$. Let $n_x(t)$ be the number in class $x$ in year $t$. Two things happen before the next count.

- **Survival.** A fraction $s_x = l_{x+1}/l_x$ of class $x$ lives through the year and enters class $x+1$.
- **Recruitment.** Each female of class $x$ has $m_x$ daughters, of which a fraction $s_0 = l_1$ is still alive at the next count, as class 1. Her contribution is $F_x = s_0 m_x$.

Hence

$$
n_1(t+1) = \sum_{x=1}^{k} F_x\, n_x(t), \qquad n_{x+1}(t+1) = s_x\, n_x(t) .
$$

Written with a column vector $\mathbf n$, this is $\mathbf n(t+1) = A\,\mathbf n(t)$. The first row of $A$ holds the fecundities $F_x$, the diagonal just below the main one holds the survival probabilities, and every other entry is zero. All entries are pure numbers: individuals next year per individual this year.

The small mammal of the life-table page has $s_0 = 0.30$ and $m_x = 1.5, 3, 3.75, 3, 1.5$ at ages 1 to 5. Its survivorships give $s_1 = 0.60$, $s_2 = 0.55$, $s_3 = 45/99 \approx 0.455$ and $s_4 = 0.20$, so

$$
A = \begin{pmatrix}
0.45 & 0.90 & 1.125 & 0.90 & 0.45 \\
0.60 & 0 & 0 & 0 & 0 \\
0 & 0.55 & 0 & 0 & 0 \\
0 & 0 & 0.455 & 0 & 0 \\
0 & 0 & 0 & 0.20 & 0
\end{pmatrix} .
$$

## Projecting the population

Start with 100 females aged 1. After one year there are $0.45 \times 100 = 45$ recruits and $0.60 \times 100 = 60$ survivors aged 2: a total of 105. In the second year the recruits number $0.45 \times 45 + 0.90 \times 60 = 74.25$, the survivors $27$ and $33$, and the total is 134.25. The yearly factor was $1.05$ and then $1.28$. It continues to change, to $1.26$, $1.21$, $1.22$, until it settles at $1.221$. (Fractions of animals are acceptable because the model describes expected numbers.)

Now start with 100 females aged 5. None survives the year, and 45 recruits replace them. The population falls to less than half, and then follows the same sequence as before from 45 one-year-olds. Eventually it too multiplies by $1.221$ a year.

![Left: total number of females on a logarithmic scale over ten years from two starts of 100 females; those aged 5 drop to 45 in the first year, those aged 1 do not, and later the two lines rise in parallel. Right: bars of the stable age distribution, falling from 0.553 at age 1 to 0.007 at age 5.](../../../figures/ecology/populations/leslie-matrix-convergence.svg)

## The leading eigenvalue is the growth factor

Ask whether some mixture of ages can grow without changing its proportions. It must satisfy $A\mathbf w = \lambda \mathbf w$: it is an [eigenvector](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of $A$, and the yearly factor $\lambda$ is its eigenvalue. The rows below the first give $s_x w_x = \lambda w_{x+1}$. Applying this repeatedly,

$$
w_x = \frac{s_1 s_2 \cdots s_{x-1}}{\lambda^{x-1}}\, w_1 = \frac{l_x}{l_1}\,\lambda^{-(x-1)}\, w_1 .
$$

Insert this in the first row, $\sum_x F_x w_x = \lambda w_1$, with $F_x = l_1 m_x$. The factors $l_1$ and $w_1$ cancel, and dividing by $\lambda$ leaves

$$
\sum_{x=1}^{k} \lambda^{-x}\, l_x m_x = 1 .
$$

This is the Euler–Lotka equation with $\lambda = e^r$. The matrix and the life table are two forms of the same calculation. For positive $\lambda$ the left side decreases steadily from very large values to zero, so there is exactly one positive real eigenvalue, $\lambda_1$. In the example $\lambda_1 = 1.2213$ and $r = \ln \lambda_1 = 0.200$ per year, the value found from the table.

## Why the starting ages are forgotten

The example matrix has five distinct eigenvalues, so any starting vector is a combination of eigenvectors, $\mathbf n(0) = \sum_i c_i \mathbf w_i$. Each application of $A$ multiplies the $i$-th term by $\lambda_i$:

$$
\mathbf n(t) = \sum_i c_i \lambda_i^{\,t}\, \mathbf w_i = \lambda_1^{\,t}\left[ c_1 \mathbf w_1 + \sum_{i \ge 2} c_i \left(\frac{\lambda_i}{\lambda_1}\right)^{t} \mathbf w_i \right] .
$$

If $|\lambda_i| < \lambda_1$ for all the others, the last sum vanishes. The population then grows as $\lambda_1^t$, with proportions $\mathbf w_1$: the **stable age distribution**. Here it is $0.553, 0.272, 0.122, 0.046, 0.007$. "Stable" refers to the proportions, not to the numbers, which rise by 22% a year.

The remaining eigenvalues tell how the transient dies away. The largest are a complex pair, $-0.139 \pm 0.440\,i$, of modulus $0.462$. Relative to the growing population, deviations therefore oscillate, and each year shrink to about $0.462/1.221 = 0.38$ of their size. The inverse ratio $\lambda_1/|\lambda_2| = 2.65$ is the **damping ratio**. The closer it is to 1, the longer the transient lasts.

A population can fail to converge. Suppose that all reproduction happens at age 3, with $s_1 = 1/2$, $s_2 = 1/3$ and $F_3 = 6$. Then $\lambda^3 = 1$, and the three eigenvalues have the same modulus. Each age class returns to its starting number every three years, and the initial irregularities persist for ever. Two consecutive ages with non-zero fecundity are enough to exclude this.

## Reproductive value

The stable distribution does not say how much an individual matters for the future. That information is in the *left* eigenvector, $\mathbf v^{T} A = \lambda_1 \mathbf v^{T}$. Written by columns,

$$
v_x = \frac{F_x v_1 + s_x v_{x+1}}{\lambda_1} ,
$$

so the value of a female is what she produces this year plus her own value next year if she survives, discounted by the growth of the population. This is the **reproductive value**. Scaled to $v_1 = 1$, the example gives $1, 1.29, 1.22, 0.80, 0.37$. A two-year-old is worth more than a one-year-old, because she has already passed one year's risk and is entering her most fertile years.

**Check.** Long after the start, the ratio between the two populations of the figure should equal the ratio of the reproductive values of their founders, $1/0.368 = 2.71$. The projected totals after 16 years are $2246$ and $828$, whose ratio is $2.71$.

## Which rate matters most

A manager may ask whether to protect adults or young. The **elasticity** of $\lambda_1$ to an entry $a_{ij}$ is the relative change of $\lambda_1$ divided by a small relative change of that entry:

$$
e_{ij} = \frac{a_{ij}}{\lambda_1}\,\frac{\partial \lambda_1}{\partial a_{ij}} = \frac{a_{ij}}{\lambda_1}\,\frac{v_i w_j}{\sum_x v_x w_x} .
$$

All the elasticities add up to 1. In the example the first row accounts for $0.507$, survival from age 1 to 2 for $0.320$, and survival from 4 to 5 for only $0.003$. Raising all fecundities by 10% should increase $\lambda_1$ by about 5.1%; recalculating the eigenvalue gives $1.282$, an increase of 5.0%. Since $F_x$ contains $s_0$, better survival in the first year has exactly the same effect.

## Common mistakes and limits

- **Mixing census times.** If animals are counted just after breeding, newborns are a class, and the first row becomes $s_x m_{x+1}$. Putting the plain $m_x$ in the first row of a pre-breeding matrix omits the deaths of the first year.
- **Reading $\lambda_1$ as next year's factor.** It applies once the ages have settled. In the example a population of old females halves while $\lambda_1 > 1$.
- **Taking a projection for a forecast.** Constant entries mean no crowding, no good or bad years, no migration. Entries that depend on density lead to non-linear models, and random ones to extinction risks that $\lambda_1$ alone does not show.
- **Assuming that age is always the right variable.** In many plants and fishes, size or stage predicts survival better. Matrices by stage also have entries on the diagonal, for individuals that remain in their stage.

## Connections

The matrix extends the [life table](survivorship-and-life-tables.md) to populations of any composition and explains when the constant rate of [exponential growth](exponential-population-growth.md) is justified: once the stable age distribution has been reached. The same bookkeeping applies to people. Rapidly growing human populations contain many young individuals, and *human population growth* shows how this keeps births high even after family size falls. *Life-history strategies* treats $\lambda_1$ as a measure of fitness and asks which schedules of survival and reproduction increase it.
