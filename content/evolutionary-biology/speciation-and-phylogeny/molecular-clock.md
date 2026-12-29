---
id: evolutionary-biology/speciation-and-phylogeny/molecular-clock
title: "Molecular clock"
summary: "Dating splits between lineages from the number of sequence differences, the calibration with fossils, and why the clock runs unevenly."
prerequisites: [evolutionary-biology/population-genetics/neutral-theory, evolutionary-biology/speciation-and-phylogeny/phylogenetic-trees]
tags: [molecular-clock, divergence-time, fossil-calibration, relative-rate-test, substitution-rate]
aliases: ["Orologio molecolare", "Ipotesi dell'orologio molecolare"]
references:
  - title: "Molecular clock"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Molecular_clock"
    license: "CC-BY-SA-4.0"
    note: "Zuckerkandl and Pauling, carp cytochrome c, Sarich and Wilson, rates of weakly constrained DNA, ribosomal RNA genes and turtles, node and tip calibration, relaxed clocks, saturation."
  - title: "Biology 2e, Proteins"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66442/index.cnxml"
    license: "CC-BY-4.0"
    note: "Human cytochrome c has 104 amino acids; no difference from the chimpanzee, one from the rhesus monkey."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two lineages that have separated accumulate differences in their DNA. If the differences accumulate at a roughly steady rate, their number tells how long ago the separation happened. This is the molecular clock. It ticks at random moments, like a radioactive source, and not at regular intervals like a pendulum. It also carries no dial: sequences alone say that one split is twice as old as another, and something else, usually a fossil, must turn the ratio into years.

The idea goes back to 1962, when Émile Zuckerkandl and Linus Pauling noticed that differences between the haemoglobins of various animals grew roughly in proportion to the times of separation estimated from fossils.

## Why there should be a clock

The [neutral theory](../population-genetics/neutral-theory.md) gives a reason. Neutral substitutions occur at a rate $k = f_0\mu$ per generation, where $\mu$ is the mutation rate and $f_0$ the neutral fraction of mutations. Population size does not appear. If $\mu$, $f_0$ and the generation time $g$ stay constant, the rate per year does too:

$$
r = \frac{f_0\,\mu}{g} .
$$

Let $r$ be measured in substitutions per site per year along *one* lineage. Two sequences that split a time $T$ ago are joined by a path that goes down one branch and up the other, of total length $2T$. The expected number of substitutions per site between them is

$$
d = 2rT \quad\Longrightarrow\quad T = \frac{d}{2r} .
$$

In dimensions, $d$ is a pure number per site and $r$ is per site per time, so $T$ is a time. Forgetting the factor 2 doubles every date.

## Setting the clock with a fossil

If a fossil shows that lineages $A$ and $B$ separated at time $T_\text{cal}$, their distance gives $r = d_{AB}/2T_\text{cal}$. For another pair, $C$ and $D$, evolving at the same rate,

$$
T_{CD} = T_\text{cal}\,\frac{d_{CD}}{d_{AB}} .
$$

A fossil rarely dates a split directly. The oldest known fossil with the derived characters of a group shows that the group *already existed*, so it gives a **minimum** age for its separation from its sister group. The true split is older, by an unknown amount. Maximum ages need indirect arguments, such as the absence of the group from older rocks where its fossils would be expected. Modern analyses therefore enter each calibration as a range or a probability distribution, and use several at once.

In **node calibration** the fossil constrains a node of the tree. In **tip calibration** the dated fossils are themselves tips, placed by their morphology.

## Worked example with uncertainty

Take an invented gene of $L = 2000$ sites. Species $A$ and $B$ are separated by 120 substitutions, and a fossil places their split at $30\unit{Myr}$ before present. Species $C$ and $D$ are separated by 50. Suppose that these counts have already been corrected for repeated changes at the same site. Then

$$
r = \frac{120/2000}{2\times 30\unit{Myr}} = 0.001 \text{ per site per Myr}, \qquad
T_{CD} = \frac{50/2000}{2\times0.001} = 12.5\unit{Myr} .
$$

How precise is this? If substitutions are independent events at a constant rate, their number follows a [Poisson process](../../probability-and-statistics/stochastic-processes/poisson-process.md), with variance equal to the mean. The relative errors of the two counts are $1/\sqrt{50} = 14\%$ and $1/\sqrt{120} = 9\%$. For a ratio of independent quantities the squares add:

$$
\frac{\sigma_T}{T} \approx \sqrt{\frac{1}{50}+\frac{1}{120}} = 0.17, \qquad \sigma_T \approx 2.1\unit{Myr} .
$$

A hundred times more sites would cut this to about $0.2\unit{Myr}$. The error of the fossil date would not shrink at all. If $A$ and $B$ really split $36\unit{Myr}$ ago, the estimate becomes $12.5\times36/30 = 15\unit{Myr}$, however long the sequences are.

![Left: number of substitutions against time since the split, a straight line through the origin fixed by a fossil calibration of 120 substitutions at 30 Myr; the shaded band is one Poisson standard deviation, and 50 substitutions correspond to 12.5 Myr. Right: observed proportion of differing sites against time. The dashed lines are what would be seen without repeated changes; the solid curves bend towards 0.75. The slow gene stays usable for 200 Myr, the fast one flattens out.](../../../figures/evolutionary-biology/speciation-and-phylogeny/clock-calibration-and-saturation.svg)

## Choosing a gene: too few or too many changes

The clock is read from observed differences, and these underestimate the substitutions. A site that changes twice counts once at most, and not at all if it returns to its first state. In the simplest model, with four equally likely bases and equal rates between them, the proportion of differing sites is

$$
p = \tfrac34\left(1-e^{-4d/3}\right) .
$$

For small $d$ this is $p\approx d$. For large $d$ it tends to $\tfrac34$, the value for unrelated random sequences. The formula is derived in *phylogenetic inference*.

The right-hand graph uses it for two genes. With $r = 0.001$ per site per Myr, a split at $100\unit{Myr}$ gives $p = 0.18$ against $d = 0.20$, a small correction. With $r = 0.01$ the same split gives $p = 0.70$ against $d = 2$. The curve is then so flat that a small error in $p$ becomes a huge error in $T$: the gene is **saturated**.

A slow sequence fails at the other end. The cytochrome *c* proteins of human and rhesus monkey, about 104 amino acids long, differ at one position, and those of human and chimpanzee at none. A Poisson count of 1 is compatible (95% interval) with a mean anywhere from about $0.03$ to $5.6$. Such a protein can't date recent splits, though it is useful for very old ones.

## Checking the clock without fossils

If the rate is constant, all living species of a group are equally distant from any outgroup, because they have all had the same time since the common ancestor. Emanuel Margoliash drew attention to this near-equality in 1963, comparing cytochrome *c* sequences. In an often quoted example, the cytochrome *c* of the carp differs from those of frog, turtle, chicken, rabbit and horse by nearly the same amount, 13 to 14%.

The **relative rate test** makes the comparison formal. Let $A$ and $B$ be sisters and $C$ an outgroup. If $a$ and $b$ are the numbers of substitutions on the branches from the common ancestor of $A$ and $B$, and $c$ the number on the rest of the path to $C$, then

$$
d_{AC} - d_{BC} = (a+c)-(b+c) = a-b .
$$

The unknown $c$ and the unknown date drop out. A strict clock predicts $a-b=0$ on average, with variance $a+b=d_{AB}$ for Poisson counts. Suppose that $d_{AB}=80$, $d_{AC}=150$ and $d_{BC}=130$, in substitutions. Then $a-b=20$ and $a+b=80$, so $a=50$ and $b=30$. The deviation is $20/\sqrt{80}=2.2$ standard deviations ($p\approx0.025$): evidence that lineage $A$ has changed faster.

The test cannot detect a rate that changed equally in both lineages, and the outgroup must really lie outside.

Vincent Sarich and Allan Wilson used this reasoning in 1967 on albumins, compared through immune reactions. Human and chimpanzee were about equally distant from New World monkeys, and a calibrated clock put their split at about 4 to 6 million years ago. Many later estimates are similar or somewhat older.

## Why the clock runs unevenly

Each symbol in $r = f_0\mu/g$ may vary.

- **Generation time.** With a similar $\mu$ per generation, a shorter $g$ gives more substitutions per year. The effect is only partial, since lineages with long generations often have more mutations per generation.
- **Mutation rate.** Copying accuracy, repair and DNA damage differ between lineages.
- **Constraint.** If a protein changes function or loses it, $f_0$ changes. Genes also differ greatly among themselves: each has its own clock. DNA under weak constraint has been estimated to diverge by 0.7 to 0.8% per Myr in several groups, ribosomal RNA genes of bacteria by about 1% in *50* Myr.
- **Population size.** For slightly harmful mutations the substitution rate rises in small populations.
- **Positive selection** adds bursts of substitutions.

The differences can be large. One study put the mitochondrial DNA of turtles at about one-eighth of the rate then usually assumed for animals. Counts are also often more scattered than Poisson statistics allow.

**Relaxed clocks** let each branch have its own rate, drawn from a common distribution or similar to that of the branch before it. Rates, dates and calibrations are then estimated together, usually with Bayesian methods. A sequence distance contains only the product of rate and time, so the separation of the two rests on the calibrations and on the assumed model.

## Common mistakes and limits

- **"Gene split equals species split."** Two gene copies had already separated in the ancestral population, on average $2N_e$ generations before the species did. With $N_e = 10^4$ and generations of 25 years this adds $0.5\unit{Myr}$: negligible for a split at 100 Ma, not for one at 1 Ma.
- **Using an old calibration for recent events.** Over short times, differences include polymorphisms and slightly harmful variants not yet removed, so the apparent rate is higher and recent dates come out too old.
- **Treating the fossil age as the age of the split.** It is a minimum.
- **Quoting a date without its interval,** or reading a narrow interval as proof that the calibrations are right.

## Connections

The clock combines the constant rate of the [neutral theory](../population-genetics/neutral-theory.md) with the branches of a [phylogenetic tree](phylogenetic-trees.md): it turns a tree scaled in substitutions into one scaled in time. *Phylogenetic inference* supplies the corrected distances. The *geological time scale* and the study of *fossils and taphonomy* supply the calibrations and explain their gaps. Molecular dates are an important part of the discussion about the *Cambrian explosion*, *human evolution* and the *origin of eukaryotes*.
