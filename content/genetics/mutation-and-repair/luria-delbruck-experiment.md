---
id: genetics/mutation-and-repair/luria-delbruck-experiment
title: "Luria–Delbrück experiment"
summary: "The fluctuation test that showed that mutations arise before selection acts, read from the variance between parallel cultures."
prerequisites: [genetics/mutation-and-repair/mutation-rate]
tags: [genetics, mutation, bacteria, fluctuation-test, poisson-distribution]
aliases: ["esperimento di Luria e Delbrück", "test di fluttuazione", "test delle fluttuazioni"]
references:
  - title: "Luria–Delbrück experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Luria%E2%80%93Delbr%C3%BCck_experiment"
    license: "CC-BY-SA-4.0"
    note: "1943, phage T1 on E. coli, variance above the mean, rate from cultures without mutants, Newcombe 1949, Nobel Prize 1969, later objections."
  - title: "Impact of crowding on the diversity of expanding populations"
    author: "Carl F. Schreck, Diana Fusco, Yuya Karita, Stephen Martis, Jona Kayser, Marie-Cécilia Duvernoy, Oskar Hallatschek"
    url: "https://doi.org/10.1073/pnas.2208361120"
    license: "CC-BY-4.0"
    note: "Fluctuation test on E. coli with nalidixic acid: clone sizes at least n in proportion 1/n in mixed cultures; different law for large clones in colonies."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Spread a hundred million bacteria on a plate covered with a virus that kills them, and a few colonies grow all the same. Their descendants are resistant too. Did contact with the virus make a few cells resistant, or were they resistant already, before they met it? The survivors look the same in both cases. In 1943 Salvador Luria and Max Delbrück found a way to tell: do not look at the average number of survivors, look at how much it *varies* between cultures that were grown separately.

## Two hypotheses with the same average

The bacterium was *Escherichia coli* and the virus the bacteriophage T1.

- **Induced change.** Each cell has a small probability of becoming resistant as a result of meeting the phage. Nothing relevant happens before plating.
- **Spontaneous mutation.** Resistance arises by rare mutations at any time while the culture grows, whether or not phage will ever be present. The phage only reveals the mutants by killing the rest.

The design is simple. Start many small cultures, each from a few sensitive cells. Let them grow separately to a large number of cells. Then plate each one with phage and count the resistant colonies. As a control, take many samples from *one* large culture and plate them in the same way.

If the change is induced, it does not matter whether the cells come from one culture or from many. Every plate holds a huge number of cells, each with the same tiny chance, so the counts follow a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), whose variance equals its mean.

If mutations are spontaneous, the history of each culture matters. A cell that mutates early leaves many resistant descendants; one that arises in the last division leaves only itself. Most cultures will have few mutants, and now and then one will have a very large number, a "jackpot". The variance between cultures must then be far larger than the mean. The control samples still show a Poisson spread, because they all come from one mixed population with one history.

![Left: two cultures of eight cells, each with one mutation. A mutation in the first division gives four resistant cells (filled, marked r), one in the last division gives only one. Right, logarithmic scales: probability of at least n resistant colonies when each culture has one event on average. For changes induced on the plate (dashed) it collapses beyond a few colonies; for mutations during growth (solid) it falls slowly, roughly as 1/n. Dots: the 40 simulated cultures of the worked example.](../../../figures/genetics/mutation-and-repair/fluctuation-early-and-late-mutants.svg)

## The size of a clone

Let a culture grow from $N_0$ to $N_t$ cells, and let $\mu$ be the probability of a mutation to resistance per cell division. Growth by $\dd N$ cells takes $\dd N$ divisions, so $\mu\,\dd N$ mutations are expected while the population goes from $N$ to $N + \dd N$. Suppose that mutants grow as fast as the others, and treat growth as smooth. Between that moment and the end every lineage is multiplied by $N_t/N$, so the mutation leaves a clone of size

$$x = \frac{N_t}{N}.$$

Most divisions happen near the end, when there are most cells. The number of mutations is therefore dominated by late ones with small clones. For $N_0 \ll N_t$, $N$ at the time of a mutation is spread uniformly between about 0 and $N_t$, and

$$P(\text{clone} \ge x) = P\!\left(N \le \frac{N_t}{x}\right) = \frac{1}{x}.$$

One mutation in ten leaves a clone of at least ten cells, one in a thousand a clone of at least a thousand. This slowly falling tail is the source of the jackpots.

## Mean and variance

Each interval $\dd N$ contributes a Poisson number of mutations with mean $\mu\,\dd N$, and each mutation counts $N_t/N$ cells. The mean number $r$ of resistant cells is the sum over intervals:

$$\langle r \rangle = \int_{N_0}^{N_t} \mu\,\frac{N_t}{N}\,\dd N = \mu N_t \ln\frac{N_t}{N_0}.$$

For the variance, a Poisson number with mean $\mu\,\dd N$ has variance $\mu\,\dd N$. Multiplying it by $N_t/N$ multiplies the variance by $(N_t/N)^2$, and variances of independent contributions add:

$$\mathrm{Var}(r) = \int_{N_0}^{N_t} \mu\left(\frac{N_t}{N}\right)^2 \dd N = \mu N_t^2\left(\frac{1}{N_0}-\frac{1}{N_t}\right) = \mu N_t\left(\frac{N_t}{N_0}-1\right).$$

The ratio does not depend on $\mu$:

$$\frac{\mathrm{Var}(r)}{\langle r \rangle} = \frac{N_t/N_0 - 1}{\ln(N_t/N_0)}.$$

As a check, let the culture hardly grow, $N_t/N_0 = 1+\epsilon$ with small $\epsilon$. The ratio tends to $\epsilon/\epsilon = 1$, the Poisson value, because then every clone has one cell. For growth by a factor of $2\times10^5$ it is about $1.6\times10^4$. Irregular division times, neglected here, increase the variance further.

## Measuring the rate from the cultures with none

The average is a poor guide to $\mu$, since one jackpot can dominate it. A safer quantity is the fraction $p_0$ of cultures with *no* resistant cell. It depends only on whether a mutation happened, not on when. The number of mutations in a culture is Poisson with mean $m = \mu(N_t - N_0) \approx \mu N_t$, so

$$p_0 = e^{-m}, \qquad \mu = -\frac{\ln p_0}{N_t}.$$

The method needs some cultures with mutants and some without. If $p_0$ is close to 0 or 1 it is imprecise. Later methods use the median or fit the whole distribution.

## Worked example: a simulated test

To see the numbers, forty cultures were simulated on a computer, with $N_0 = 1000$, $N_t = 2\times10^8$ and a true rate $\mu = 5\times10^{-9}$ per division, so $m = 1$. Random division times were included. The colonies per culture were:

| Colonies | 0 | 1 | 2 | 3 | 4 | 5 | 8 | 10 | 12 | 26 | 282 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cultures | 13 | 10 | 4 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 1 |

The total is 398 colonies, so the mean is $398/40 = 9.95$, and the sample variance is 1970: about 200 times the mean. A simulated control of 40 samples from one mixed culture had mean 8.8 and variance 9.3, a ratio close to 1.

Thirteen cultures have no mutants, so $p_0 = 13/40 = 0.325$ and

$$\mu = -\frac{\ln 0.325}{2\times10^8} = \frac{1.124}{2\times10^8} = 5.6\times10^{-9},$$

close to the true value. If the culture with 282 is left out, the mean falls from 9.95 to 2.97, but $p_0$ hardly changes, from 0.325 to 0.333.

The variance is far below the $2\times10^5$ given by the formula. This is no contradiction. The formula includes extremely rare mutations in the first divisions, which forty cultures will almost never show.

## What was observed, and what it shows

The real cultures gave counts that varied widely, with a variance considerably greater than the mean, as expected if resistance arises before exposure. Howard Newcombe tested the idea in another way in 1949. He let bacteria grow on plates and, before adding phage, spread the cells of some plates around again. Respreading should not matter if the phage induces resistance. If resistant clones are already there, it scatters each into many separate colonies. Respread plates had up to 50 times more colonies.

The $1/x$ law has been seen directly as well. In a recent fluctuation test, well-mixed cultures of *E. coli* plated on the antibiotic nalidixic acid agreed with it. In colonies growing on a surface, large clones follow a different law, because position in the crowd decides who keeps dividing.

The conclusion is that these mutations occur without regard to their usefulness. Selection by the phage did not produce the variation; it sorted variation that existed. Luria and Delbrück shared the 1969 Nobel Prize in Physiology or Medicine, partly for this work.

## Common mistakes and limits

- **"The survivors prove that the phage induced resistance."** Survival alone fits both hypotheses; the spread between cultures separates them.
- **"A large variance is bad technique."** The control samples, handled in the same way, vary little.
- **"Random means that all mutations are equally likely."** Here it means only that they are not directed by need. Rates differ between sites and conditions, and stress can raise them.
- **Confusing mutant frequency with mutation rate.** A jackpot culture has a high frequency and an ordinary rate.
- **Scope.** The test concerns this kind of resistance under this lethal agent. Cells that all die at once cannot adapt afterwards. Work on bacteria under nutritional stress, notably a 1988 paper by John Cairns and colleagues, reopened the question of whether some mutations appear under selection, and its interpretation was much debated.
- **Assumptions.** If mutants grow more slowly, or only part of the culture is plated, the formulas need corrections.

## Connections

The test gives a [mutation rate](mutation-rate.md) per cell division, where sequenced families give one per generation. Its statistics extend the [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) to events that multiply. Undirected mutation followed by selection is the basis of *natural selection*, and the same reasoning explains why a large bacterial or tumour population may contain resistant cells before any drug is given.
