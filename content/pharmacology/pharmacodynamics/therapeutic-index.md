---
id: pharmacology/pharmacodynamics/therapeutic-index
title: "Therapeutic index and therapeutic window"
summary: "The ratio between the doses that cause toxicity and those that give the desired effect in a population, and the range of concentrations between ineffective and toxic levels."
prerequisites: [pharmacology/pharmacodynamics/dose-response-relationship]
tags: [pharmacology, pharmacodynamics, toxicity, drug-safety, therapeutic-window]
aliases: [indice terapeutico, finestra terapeutica, intervallo terapeutico]
references:
  - title: "Therapeutic index"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Therapeutic_index"
    license: "CC-BY-SA-4.0"
    note: "Definitions of the index from LD50 or TD50, protective index, certain safety factor and therapeutic window; limits."
  - title: "Narrow therapeutic index drugs: a clinical pharmacological consideration to flecainide"
    author: "J. Tamargo, J.-Y. Le Heuzey, P. Mabo"
    url: "https://doi.org/10.1007/s00228-015-1832-0"
    license: "CC-BY-4.0"
    note: "Definitions, two-fold criterion of the US regulator, flecainide plasma concentrations and probabilities, outcome in the CAST trial."
  - title: "Bioequivalence, Drugs with Narrow Therapeutic Index and the Phenomenon of Biocreep: A Critical Analysis of the System for Generic Substitution"
    author: "L. Gozzo, F. Caraci, F. Drago"
    url: "https://doi.org/10.3390/healthcare10081392"
    license: "CC-BY-4.0"
    note: "Acceptance limits for bioequivalence, standard and for narrow-index drugs; examples of drugs considered narrow."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A narrow mountain path and a wide road can both lead to the village. On the road a careless step costs nothing. On the path it may cost a great deal, although the walk is no harder as long as one stays in the middle.

Drugs differ in the same way. For some, the amount that harms is far above the amount that helps. For others the two lie close together, and small differences between people, or a second drug taken at the same time, are enough to step off the path. The **therapeutic index** puts a number on this distance. The **therapeutic window** is the path itself: the range of concentrations high enough to work and low enough to be tolerated.

## Counting people instead of measuring effects

The [dose-response curve](dose-response-relationship.md) of a single tissue is *graded*. For safety another question matters: at a given dose, what share of a group of people shows a stated effect, yes or no? The curve that answers it is called **quantal**.

Behind it lies a simple idea. Each person has a **threshold**, the smallest dose at which the effect appears in that person. Thresholds differ between people. The quantal curve at dose $D$ is the share of people whose threshold is $D$ or less. It is a cumulative distribution, and its steepness says how much people differ, not how a receptor works.

Three doses are read from such curves:

- $ED_{50}$, the *median effective dose*: half of the group shows the wanted effect;
- $TD_{50}$, the *median toxic dose*: half shows a stated harmful effect;
- $LD_{50}$, the *median lethal dose*, determined in laboratory animals.

## The index and its weakness

The therapeutic index compares the midpoints of two curves:

$$
\mathrm{TI} = \frac{TD_{50}}{ED_{50}} \quad\text{(in people)}, \qquad
\mathrm{TI} = \frac{LD_{50}}{ED_{50}} \quad\text{(in animals)} .
$$

It is a pure number, a ratio of two doses. A larger value means a wider gap between benefit and harm, but no single limit separates safe drugs from unsafe ones.

Midpoints, however, hide the ends of the curves. What matters is the harm at a dose at which *nearly everyone* benefits. A stricter measure compares the dose that harms 1 % with the dose that helps 99 %. It is called the **certain safety factor**:

$$
\mathrm{CSF} = \frac{TD_1}{ED_{99}} .
$$

A value above 1 means that a dose exists at which at least 99 % benefit and at most 1 % are harmed.

## How the two are linked

Thresholds of this kind are often roughly normal on a logarithmic scale. Assume that $\ln$ of the threshold has mean $\ln ED_{50}$ and standard deviation $\sigma_e$ for the wanted effect, and mean $\ln TD_{50}$ and standard deviation $\sigma_t$ for the harmful one.

**Step 1.** In a normal distribution, 99 % of the values lie below the mean plus 2.326 standard deviations, so

$$
\ln ED_{99} = \ln ED_{50} + 2.326\,\sigma_e .
$$

**Step 2.** By symmetry, 1 % lie below the mean minus 2.326 standard deviations:

$$
\ln TD_{1} = \ln TD_{50} - 2.326\,\sigma_t .
$$

**Step 3.** Subtract the first from the second and take the exponential:

$$
\mathrm{CSF} = \mathrm{TI}\;e^{-2.326\,(\sigma_e+\sigma_t)} .
$$

The index counts, but the spread between people counts exponentially.

**Limiting case.** If everybody had the same threshold, both $\sigma$ would be zero and $\mathrm{CSF} = \mathrm{TI}$. The wider the spread, the more the plain index flatters the drug.

## Worked example: two drugs with the same index

![Two panels with the share of people responding against dose on a logarithmic axis. In both, the median effective dose is 10 and the median toxic dose 100 units, a ratio of 10. Left, people differ little: the curves are steep, and the dose that helps 99 percent lies below the dose that harms 1 percent, with a ratio of 2.48. Right, people differ much: the curves are shallow and overlap, and the ratio is 0.39.](../../../figures/pharmacology/pharmacodynamics/therapeutic-index-slopes.svg)

Two invented drugs both have $ED_{50} = 10$ and $TD_{50} = 100$ in arbitrary units, so $\mathrm{TI}=10$. In drug 1 both spreads are 0.3, in drug 2 both are 0.7.

| | drug 1 | drug 2 |
|---|---|---|
| $ED_{99} = 10\,e^{2.326\sigma}$ | 20.1 | 51.0 |
| $TD_1 = 100\,e^{-2.326\sigma}$ | 49.8 | 19.6 |
| CSF | 2.48 | 0.39 |
| harmed at the $ED_{99}$ | fewer than 1 in a million | 17 % |

**Check.** The formula gives $10\,e^{-2.326\times0.6} = 2.48$ and $10\,e^{-2.326\times1.4} = 0.39$, in agreement with the ratios of the rows above. With equal spreads, the factor falls to exactly 1 at $\sigma = \ln 10/(2\times2.326) = 0.49$.

The first drug has doses that suit nearly everyone. For the second there is no such dose, and it would have to be adjusted person by person, although the index is the same.

## The window of concentrations

Two people who take the same dose can reach different concentrations, because they absorb and eliminate the drug differently. For many drugs effect and harm follow the plasma concentration more closely than the dose. The window is therefore stated as a concentration range.

**Flecainide**, used against disturbances of heart rhythm, shows how a window is found. In one study of people with ventricular arrhythmias, the chance of suppressing 90 % of the extra beats reached 50 % at 381 ng/mL in plasma. The chance of a harmful effect on the heart was still below 10 % at 710 ng/mL, began to rise at about 750 ng/mL and reached 50 % at 1500 ng/mL. The authors read the window as 381 to 710 ng/mL, a factor of 1.9. The ratio of the two 50 % points is $1500/381 = 3.9$. Such values vary with the study, the assay and the people examined.

A window also sets a clock. If the concentration falls exponentially with half-life $t_{1/2}$, it crosses a window whose limits have the ratio $w$ in the time $t_{1/2}\log_2 w$. For $w=2$ this is one half-life; for $w = 8$ it is three.

## When the index is narrow

There is no single definition of a **narrow therapeutic index**. One criterion used by the regulator in the United States is a less than twofold difference between the minimum toxic and the minimum effective concentration, or between $LD_{50}$ and $ED_{50}$, for a drug whose safe use needs careful adjustment and monitoring. Warfarin, digoxin, lithium, phenytoin and ciclosporin are among the drugs commonly listed.

For such drugs a change that is trivial elsewhere becomes important. If another drug halves the clearance, the steady concentration under constant supply doubles, and a window of factor 1.9 is left whatever the starting point. Regulators also ask for closer agreement between a generic medicine and the original. The confidence interval for the ratio of exposures must usually lie within 80.00 to 125.00 %. For narrow-index drugs the European, US and Japanese agencies use tighter limits, 90.00 to 111.11 % in the usual case.

## Misconceptions and limits

- *"The index is a fixed property of a drug."* It depends on which benefit and which harm are counted, in whom, and after what length of treatment. One drug can have several indices.
- *"A high index means a safe drug."* It covers harm that grows with dose and that was looked for. In the CAST trial, in people with structural heart disease, the rate of death and non-fatal cardiac arrest was more than twice as high after ten months with flecainide, at doses not considered toxic. Allergic reactions, too, may escape a dose-based index.
- *"Inside the window everyone benefits without harm."* The limits are statements about groups. A person may respond below the range or be harmed within it.
- *"The $LD_{50}$ of an animal tells the lethal dose for people."* Species differ in how they handle and respond to drugs.
- **Limits.** The two quantal curves say nothing about whether the *same* people benefit and are harmed. That needs data on both outcomes in each person.

## Place in the wiki

This page turns the [dose-response curve](dose-response-relationship.md) from one tissue to a population. The reasons why the same dose gives different concentrations belong to pharmacokinetics, for instance *drug absorption and distribution*. A shift of the curve for benefit without an equal shift of the curve for harm, discussed in *tolerance and receptor desensitisation*, narrows the window with time.
