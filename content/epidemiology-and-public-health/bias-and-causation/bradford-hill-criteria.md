---
id: epidemiology-and-public-health/bias-and-causation/bradford-hill-criteria
title: "Bradford Hill criteria"
summary: "Considerations such as strength, consistency, temporality and dose-response used to judge whether an observed association is causal."
prerequisites: [epidemiology-and-public-health/bias-and-causation/confounding]
tags: [epidemiology, causation, bradford-hill, causal-inference, dose-response, temporality, sensitivity-analysis]
aliases: [criteri di Bradford Hill, criteri di causalità di Hill, criteri di causalità]
references:
  - title: "Applying the Bradford Hill criteria in the 21st century: how data integration has changed causal inference in molecular epidemiology"
    author: "K. M. Fedak, A. Bernal, Z. A. Capshaw, S. Gross"
    url: "https://doi.org/10.1186/s12982-015-0037-4"
    license: "CC-BY-4.0"
    note: "Emerg Themes Epidemiol 2015: the 1965 address, meaning and present-day weight of each of the nine aspects, only temporality agreed as essential, not a checklist."
  - title: "Role of Beta-Carotene in Lung Cancer Primary Chemoprevention: A Systematic Review with Meta-Analysis and Meta-Regression"
    author: "J. Kordiak, F. Bielec, S. Jabłoński, D. Pastuszak-Lewandoska"
    url: "https://doi.org/10.3390/nu14071361"
    license: "CC-BY-4.0"
    note: "Nutrients 2022: antioxidant rationale; pooled risk ratio 1.21 (1.08 to 1.35) for lung cancer in trials of smokers and asbestos workers."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A study finds that people exposed to something fall ill more often. The *confidence interval* is narrow and the known confounders have been adjusted for. Is the exposure a cause? No calculation gives the answer, because the data of one study cannot exclude a confounder nobody thought of. What remains is judgement, and judgement can be done well or badly. The picture to keep in mind is a court weighing circumstantial evidence: no single item convicts, but some items are hard to explain in any other way.

## Where they come from

In 1965 the English statistician Austin Bradford Hill addressed the occupational medicine section of the Royal Society of Medicine. He asked under what circumstances one may pass from an observed association to a verdict of causation, and proposed nine aspects of the association to look at first. He called them *viewpoints*, not criteria. He denied that hard-and-fast rules of evidence could be laid down, and held that none of the nine could settle the matter by itself. The name "criteria", and the habit of ticking them off, came later.

They are applied *after* the ordinary questions have been asked. Could the association be chance, *selection bias*, *information bias* or [confounding](confounding.md)?

## The nine viewpoints

| viewpoint | question | why it helps | where it fails |
|---|---|---|---|
| **strength** | how large is the ratio? | a strong association needs a strong confounder to imitate it | many real effects are small |
| **consistency** | is it found by others, elsewhere, with other methods? | different studies have different errors | the same error can be repeated |
| **specificity** | one exposure, one disease? | a general bias would touch many outcomes | many agents cause several diseases |
| **temporality** | did the exposure come first? | an effect cannot precede its cause | it is hard to date slow diseases |
| **biological gradient** | does more exposure mean more disease? | the confounder would have to rise in step | thresholds, plateaus; confounders can have gradients too |
| **plausibility** | is there a known mechanism? | it links the finding to other knowledge | it depends on what is known at the time |
| **coherence** | does it fit the other facts about the disease? | a wrong explanation tends to clash somewhere | absence of laboratory evidence proves nothing |
| **experiment** | does the disease become rarer when the exposure is removed? | changing the exposure tests the cause directly | damage may be irreversible |
| **analogy** | does something similar have a similar effect? | it lowers the surprise | an analogy can nearly always be found |

**Temporality** is the one that a causal claim cannot do without, and the only one on whose necessity epidemiologists broadly agree. Specificity and analogy are now given little weight.

## Strength made precise

Why does strength count? The page on confounding gave the distortion produced by a factor that multiplies the risk by $\gamma$ and is present in a proportion $p_1$ of the exposed and $p_0$ of the unexposed. If the exposure has no effect at all, the observed risk ratio is the distortion itself:

$$
\text{RR}_\text{crude} = \frac{1 + p_1(\gamma - 1)}{1 + p_0(\gamma - 1)} .
$$

Let the factor be $k = p_1/p_0$ times as common among the exposed, with $k > 1$ and $\gamma > 1$. Put $g = \gamma - 1$ and $p_0 = p_1/k$. How large can the ratio become? Its derivative with respect to $p_1$ is

$$
\frac{\dd}{\dd p_1}\,\frac{1 + p_1 g}{1 + p_1 g/k}
= \frac{g\,(1 + p_1 g/k) - (g/k)(1 + p_1 g)}{(1 + p_1 g/k)^2}
= \frac{g\,(1 - 1/k)}{(1 + p_1 g/k)^2} > 0 ,
$$

so it is largest when every exposed person has the factor, $p_1 = 1$. The greatest possible distortion is

$$
B = \frac{1 + g}{1 + g/k} = \frac{\gamma k}{\gamma + k - 1} .
$$

**Checks.** With $k = 1$ or $\gamma = 1$ there is no distortion, $B = 1$. As $k \to \infty$, $B \to \gamma$, and as $\gamma \to \infty$, $B \to k$: the confounder must be stronger than the association in both respects.

How strong must it be if the two are equal? Setting $\gamma = k$ and $B = \text{RR}$ gives $\gamma^2 - 2\,\text{RR}\,\gamma + \text{RR} = 0$, whose solution greater than 1 is

$$
\gamma = \text{RR} + \sqrt{\text{RR}\,(\text{RR} - 1)} .
$$

This number is known as the **E-value**. For an observed ratio of 1.3 it is 1.9, for 3 it is 5.4, and for 14.6 it is 29.

![Graph on logarithmic axes from 1 to 200: across, the risk ratio of a confounder for the disease; up, how many times commoner it is among the exposed. Three curves show the pairs just sufficient to produce an observed ratio with no causal effect. For an observed ratio of 1.3 the curve passes through 1.9 on both axes, for 3 through 5.4, and for 14.6 through 28.7. Confounders above and to the right of a curve could explain the association; those below or to the left are too weak.](../../../figures/epidemiology-and-public-health/bias-and-causation/confounder-strength-needed.svg)

The ratio 14.6 is that of lung cancer deaths in British doctors who smoked and who did not, used on the page about *attributable risk*. A hidden factor that explained it away would have to raise the risk of lung cancer about 29-fold *and* be about 29 times as common in smokers, or be even stronger in one respect if weaker in the other. A ratio of 1.3 can fall to a factor that merely doubles the risk and is twice as common, though in this limiting case every exposed person must have it; if fewer do, it must be stronger. The bound assumes one yes-or-no confounder whose effect multiplies the risk. It says nothing of biased selection or measurement.

## Worked case: smoking and lung cancer

This was Hill's own field. A systematic review of 287 studies, by P. N. Lee and colleagues (*BMC Cancer*, 2012, sponsored by a tobacco company), provides numbers.

- **Strength.** Current smokers had 8.4 times the risk of never smokers (95 % interval 7.6 to 9.3).
- **Consistency.** Raised risks were found in both sexes, in every region compared and in both cohort and case-control studies. The *size* varied a great deal, being highest in North America and lowest in Asia. Consistency concerns the direction more than the number.
- **Gradient.** The ratio was about 3.5 for some 5 cigarettes a day, 7.3 for about 20 and 13.7 for about 45.
- **Temporality.** Cohorts record smoking years before the disease. A trap appears among those who stop: about 3 years after quitting their risk was still 0.95 of that of continuing smokers. One reason is that some people stop *because* they are already ill, which reverses the arrow.
- **Experiment.** Nobody is randomised to smoke, but stopping is a natural experiment. After about 7 years the risk was 0.57 of that of continuing smokers, and after about 12 years 0.28. People who stop may differ in other ways from those who go on, so this is weaker than a trial.
- **Coherence.** Hill pointed to changes seen under the microscope in the bronchi of smokers and to the effects of smoke in animals.
- **Specificity** fails. Smoking also causes heart disease and much else. Nobody takes that as an acquittal.

Suppose someone proposes instead a gene that makes people both smoke and fall ill. It would need the strength calculated above, follow the number of cigarettes, and lose its effect when a person stops. That is why the case convinces: each viewpoint closes a different way out.

## When a viewpoint misleads

Beta-carotene, a pigment in vegetables, neutralises free radicals, and free radicals damage DNA. It was plausible that supplements would protect against lung cancer. When randomised trials in smokers and asbestos workers were pooled, those given supplements containing beta-carotene had *more* lung cancer than the others, with a risk ratio of 1.21 (1.08 to 1.35). A mechanism that can be told convincingly is weak evidence next to an experiment. The reverse error is to reject a well-supported finding because no mechanism is known yet.

## Misconceptions and limits

**"Seven out of nine, therefore causal."** There is no pass mark. The viewpoints are not equally important, they overlap, and Hill gave no way of adding them up.

**"A small ratio cannot be causal."** It is easier to explain away, which is different. Large randomised trials establish small effects, because randomisation deals with confounding by design.

**"Statistically significant means strong."** Significance depends on the size of the study as well as on the effect. Hill warned that tests of significance distract from systematic error, which they do not measure.

**"No gradient, no cause."** If a small exposure already has the full effect, the curve is flat above it.

**Judgement is not removed.** Two competent people can weigh the same evidence differently. The list makes them say where they disagree. *Causal diagrams* attack the same problem from the other side, by stating the assumptions under which an adjusted estimate *is* the effect.

**Cause and action are separate questions.** Hill ended by noting that how much evidence we ask for before acting should depend on what is at stake if we are wrong.

## Place in the wiki

This page asks what to conclude after [confounding](confounding.md) has been dealt with as well as possible. The ratios it weighs come from the [risk ratio and rate ratio](../measures-of-association/risk-ratio-and-rate-ratio.md). *Randomised controlled trials* supply the strongest form of the experimental viewpoint, and *systematic reviews and meta-analysis* the proper way of examining consistency.
