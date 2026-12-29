---
id: evolutionary-biology/population-genetics/neutral-theory
title: "Neutral theory of molecular evolution"
summary: "Why the rate of neutral substitution equals the mutation rate whatever the population size, and how to test for selection against it."
prerequisites: [evolutionary-biology/population-genetics/genetic-drift, genetics/mutation-and-repair/mutation-rate]
tags: [neutral-theory, molecular-evolution, substitution-rate, mcdonald-kreitman-test, genetic-drift]
aliases: ["Teoria neutrale dell'evoluzione molecolare", "Teoria neutralista", "Neutralismo"]
references:
  - title: "Neutral theory of molecular evolution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Neutral_theory_of_molecular_evolution"
    license: "CC-BY-SA-4.0"
    note: "Kimura 1968, King and Jukes 1969, Ohta's nearly neutral mutations, haemoglobin surface and pocket, third codon positions, diversity against census size, criticism of the tests."
  - title: "Molecular Population Genetics"
    author: "Sònia Casillas, Antonio Barbadilla"
    url: "https://doi.org/10.1534/genetics.116.196493"
    license: "CC-BY-4.0"
    note: "K equal to the neutral mutation rate, 4Nu, d_N/d_S and its low power, McDonald-Kreitman test, formula and biases of alpha, linked selection and the small range of diversity."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When the same gene is compared in two species, the sequences differ at many sites. Did natural selection favour each of those changes? The neutral theory answers that most of them were carried to fixation by chance, because they made no appreciable difference to survival or reproduction. The picture to keep in mind is a lottery with many tickets. Every new neutral mutation is a ticket with a tiny chance of winning; a large population buys more tickets, but each is worth proportionally less. The number of winners per generation comes out the same.

Motoo Kimura proposed the theory in 1968, and Jack Lester King and Thomas Jukes argued independently for a similar view in 1969.

## What the theory claims

Distinguish two events. A **mutation** is a change in one copy of a gene. A **substitution** is the replacement, in the whole population, of the old variant by a new one: a mutation that arose once and was later fixed.

The theory sorts new mutations into three classes:

- **Harmful** ones, which may be numerous, are removed by selection and contribute little to the differences between species.
- **Neutral** ones have effects too small for selection to act on. [Genetic drift](genetic-drift.md) decides their fate.
- **Beneficial** ones exist and produce adaptation, but are assumed to be a small minority of the substitutions.

So the claim is not that most mutations are neutral, nor that organisms are not adapted. It concerns the changes that end up *fixed* or *common* in DNA and proteins: most of these are neutral.

## The rate of neutral substitution

Take a diploid population of constant size $N$, with $2N$ copies of a gene. Let $u$ be the rate of neutral mutation per gene copy per generation (see [mutation rate](../../genetics/mutation-and-repair/mutation-rate.md)). Two numbers are needed.

1. **How many neutral mutations arise?** Each of the $2N$ copies mutates with probability $u$, so on average $2Nu$ new neutral mutations appear per generation.
2. **What fraction is fixed?** Under drift alone, an allele is fixed with probability equal to its present frequency. A new mutation is one copy among $2N$, so the probability is $1/2N$.

Every substitution begins as a new mutation. In the long run the mean number of substitutions per generation, $k$, is therefore the product:

$$
k = 2Nu \times \frac{1}{2N} = u .
$$

The population size cancels. In dimensions, both sides are a number of events per lineage per generation. The cancellation also survives when the effective size $N_e$ is smaller than $N$: the supply of mutations and the chance of a random copy both depend on the number of copies actually present.

If only a fraction $f_0$ of all mutations is neutral, the rest being harmful and never fixed, and $\mu$ is the total mutation rate, then

$$
k = f_0\,\mu .
$$

Regions where most changes do damage have a small $f_0$ and evolve slowly. This is **functional constraint**.

![Left: neutral mutations that reached fixation in two simulated populations over 2500 generations; lost mutations are not drawn. With N = 25 there were 543 mutations and 12 fixations; with N = 100, 1965 mutations and 8 fixations. The expected number is 10 in both. The paths are slower in the larger population. Right: rate of substitution relative to neutral as a function of S = 4Ns, near 0 for clearly harmful mutations, 1 at S = 0 and close to S for clearly favoured ones.](../../../figures/evolutionary-biology/population-genetics/neutral-fixations-and-relative-rate.svg)

## What population size does change

Size does not alter the rate, but it alters the journey. A neutral mutation that is destined to be fixed takes about $4N$ generations on average. In the simulation shown, the mean was 108 generations for $N = 25$ and 395 for $N = 100$, against predictions of 100 and 400.

Longer journeys mean more variants present at the same time. Let $H$ be the probability that two random copies differ. Drift removes a fraction $1/2N$ of $H$ per generation. Mutation acts on pairs that are identical, a fraction $1-H$, and makes them differ when either copy mutates, with probability about $2u$, if each mutation creates a new allele. At equilibrium the two balance:

$$
\frac{H}{2N} = 2u(1-H) \quad\Longrightarrow\quad H = \frac{4Nu}{1+4Nu} .
$$

Here $N$ stands for the effective size, since drift is what removes variation. **Polymorphism** within a species is thus seen as a passing phase of the same process that produces **divergence** between species.

## Worked example: two populations

Let the neutral mutation rate of a gene be $u = 2\times10^{-5}$ per copy per generation, in two ideal populations.

| | $N = 10^4$ | $N = 10^6$ |
|---|---|---|
| new neutral mutations per generation, $2Nu$ | $0.4$ | $40$ |
| chance of fixation of each, $1/2N$ | $5\times10^{-5}$ | $5\times10^{-7}$ |
| substitutions per generation, $k$ | $2\times10^{-5}$ | $2\times10^{-5}$ |
| mean time to fixation, $4N$ (generations) | $4\times10^4$ | $4\times10^6$ |
| equilibrium $H$ | $0.44$ | $0.99$ |

Both populations fix one neutral mutation every $50\,000$ generations on average. In the second, each fixation takes eighty times longer than the interval between fixations, so many mutations are on their way at once.

## How small must an effect be?

Suppose that each copy of the mutant allele multiplies fitness by about $1+s$, with $|s|$ small. A standard result of diffusion theory, quoted here without derivation, gives the fixation probability of a single new copy in an ideal population:

$$
P = \frac{1-e^{-2s}}{1-e^{-4Ns}} .
$$

For $s\to0$ numerator and denominator tend to $2s$ and $4Ns$, so $P \to 1/2N$, as it must. Dividing by $1/2N$, with $2s$ small, gives the rate relative to neutral:

$$
\omega = 2NP \approx \frac{S}{1-e^{-S}}, \qquad S = 4Ns .
$$

For $N=50$ and $s=0.01$, so $S=2$, the formula for $P$ gives $0.0229$, more than twice the neutral $0.01$. Solving the Wright–Fisher Markov chain directly gives $0.0228$.

The curve on the right of the figure shows the result. At $S=-0.1$ the rate is $0.95$ of the neutral one; at $S=-10$ it is about $0.0005$. Selection becomes negligible when $|s|$ is well below $1/4N_e$. The same slightly harmful mutation can therefore behave as neutral in a small population and be eliminated in a large one. Tomoko Ohta developed this idea into the **nearly neutral theory**. For such mutations the substitution rate *does* depend on population size.

## Using neutrality as a test

The theory supplies a null hypothesis, a quantitative expectation in the absence of adaptive change. In a protein-coding gene, **synonymous** changes leave the amino acid the same and are often close to neutral; **nonsynonymous** changes alter it.

**Comparing rates.** Let $d_N$ and $d_S$ be the substitutions per nonsynonymous and per synonymous site. If synonymous changes are neutral, $d_N/d_S$ estimates the average $\omega$. Values well below 1 indicate that most amino-acid changes are removed; a value near 1 suggests absence of constraint; a value above 1 is evidence of repeated positive selection. The test is demanding, because a few favoured sites are averaged with many constrained ones.

**The McDonald–Kreitman test.** Under neutrality both polymorphism and divergence are fed by the same neutral mutations. The ratio of nonsynonymous to synonymous changes should then be the same within and between species. Consider these invented counts for one gene:

| | fixed between species | polymorphic within species |
|---|---|---|
| nonsynonymous | $D_N = 24$ | $P_N = 8$ |
| synonymous | $D_S = 60$ | $P_S = 50$ |

The ratios are $24/60 = 0.40$ between species and $8/50 = 0.16$ within. From the polymorphism one expects $60 \times 0.16 = 9.6$ nonsynonymous differences, but there are 24. If the excess is attributed to adaptation, its share is

$$
\alpha = 1 - \frac{D_S P_N}{D_N P_S} = 1 - \frac{9.6}{24} = 0.60 .
$$

Fisher's exact test on the table gives $p = 0.043$: some evidence against neutrality, though not strong for a single gene.

## Comparison with observations

The prediction $k = f_0\mu \le \mu$ says that less constrained sequences evolve faster. This agrees with several patterns. Third codon positions, where many changes are synonymous, usually change faster than the other two. In haemoglobin, Kimura and Ohta estimated that the surface evolves almost ten times faster than the pockets inside the molecule. If adaptation drove most changes, one might instead have expected the most important parts to change most.

Another prediction fares badly. Equilibrium diversity should rise steeply with population size, yet between species it varies far less than census numbers do. Fluctuating sizes, which lower $N_e$, and selection at linked sites are among the explanations discussed.

How large a share of substitutions is adaptive remains debated, and estimates differ between groups of organisms and methods. The use of the neutral model as a null hypothesis does not depend on the answer.

## Common mistakes and limits

- **"Large populations evolve faster at neutral sites."** They hold more variation, but fix neutral mutations at the same rate per generation.
- **"The substitution rate equals the total mutation rate."** This holds only where all mutations are neutral.
- **"Neutral means without any effect."** It means that the effect on fitness is too small, compared with $1/N_e$, to matter.
- **Reading $d_N/d_S < 1$ as proof that no adaptation occurred.** It is an average over sites and time.
- **Trusting $\alpha$ blindly.** Slightly harmful variants raise $P_N$ but are seldom fixed, which hides adaptation. If the population was smaller in the past, more of them were fixed, which imitates it. Selection on synonymous sites also disturbs the comparison.

## Connections

The theory joins two results: the fixation probability from [genetic drift](genetic-drift.md) and the supply of variants from the [mutation rate](../../genetics/mutation-and-repair/mutation-rate.md). Since $k$ does not depend on population size, neutral differences may accumulate steadily, which is the basis of the *molecular clock*. The quantity $4Nu$ returns in *coalescent theory*, where the genealogy behind the polymorphism is made explicit.
