---
id: epidemiology-and-public-health/diagnostic-tests-and-screening/screening-biases
title: "Lead-time, length and overdiagnosis bias"
summary: "Biases that make screening look more beneficial than it is when survival from diagnosis is used to judge it."
prerequisites: [epidemiology-and-public-health/diagnostic-tests-and-screening/screening-programmes, epidemiology-and-public-health/bias-and-causation/selection-bias]
tags: [epidemiology, screening, lead-time-bias, length-bias, overdiagnosis, survival, bias]
aliases: [bias di anticipazione diagnostica, bias da durata, sovradiagnosi]
references:
  - title: "Overdiagnosis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Overdiagnosis"
    license: "CC-BY-SA-4.0"
    note: "Definition, difference from a false positive, slow and fast tumours, persistent excess of cases after a trial as evidence; mammography and lung trials as examples."
  - title: "Income differences in screening, incidence, postoperative complications, and mortality of thyroid cancer in South Korea: a national population-based time trend study"
    author: "H. Y. Kang, I. Kim, Y. Y. Kim, J. Bahk, Y. H. Khang"
    url: "https://doi.org/10.1186/s12885-020-07597-4"
    license: "CC-BY-4.0"
    note: "BMC Cancer 2020, Tables 1 and 2: new cases, deaths, age-standardised incidence and mortality 2006 to 2015; lasting complications of surgery; limits of the interpretation."
  - title: "Increased Early Cancer Diagnosis: Unveiling Immune-Cancer Biology to Explain Clinical “Overdiagnosis”"
    author: "B. A. Wauchope, B. J. Coventry, D. M. Roder"
    url: "https://doi.org/10.3390/cancers15041139"
    license: "CC-BY-4.0"
    note: "Cancers 2023, review: overdiagnosis as detection of cancers that would not threaten life, reservoir of silent disease, occult cancers in autopsy studies."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Two hikers leave the same hut and reach the same summit at the same minute. One started a stopwatch at the hut, the other half-way up. Comparing the watches says nothing about who climbed faster. Survival after a diagnosis is such a stopwatch. It starts when the disease is *found*, and [screening](screening-programmes.md) exists to find it earlier. A test that does nothing whatever for anybody can therefore lengthen survival. It can do so in three separate ways: by starting the clock early (**lead time**), by picking the slower cases (**length**), and by adding people who were never going to be ill (**overdiagnosis**).

Two quantities must be kept apart throughout. **Survival** is the share of *people diagnosed* who are alive a stated time after diagnosis. **Mortality** is the rate of deaths from the disease in the *whole population*, diagnosed or not. The first has a denominator that screening changes. The second has not.

## Lead time: the clock starts early

The **lead time** is the interval between diagnosis by the test and the moment when symptoms would have led to the diagnosis. In panel A of the figure a person would have been diagnosed at 67 and would have died at 70, a survival of 3 years. Found by a test at 63, and dying on the same day, the same person survives 7 years. Nothing was gained except four more years of knowing.

For a group, let $T$ be the survival after diagnosis from symptoms, and suppose the test brings every diagnosis forward by $L$ without moving any death. The measured survival is $T + L$, so

$$
P(\text{alive } t \text{ years after screening diagnosis}) = P(T + L > t) = P(T > t - L) .
$$

The survival curve slides to the right by $L$. As an invented case, let deaths follow diagnosis at a constant rate $\mu = 0.2$ per year, so that $P(T>t) = e^{-\mu t}$ and mean survival is $1/\mu = 5$ years. Five-year survival is $e^{-1} = 37\,\%$. With $L = 2$ years it becomes $e^{-0.2 \times 3} = 55\,\%$, and the mean becomes 7 years. **Checks:** with $L = 0$ nothing changes, and with $L \geq t$ the survival at $t$ is 100 %, however lethal the disease.

![Three panels with invented data. A: two time lines of the same person, who dies at 70; diagnosed from symptoms at 67 the survival is 3 years, diagnosed by the test at 63 it is 7 years, and the difference is the lead time of 4 years. B: eight fast cases detectable for 1 year and eight slow ones detectable for 4 years, one of each starting every year; a dashed line for the day of the test crosses 1 fast and 4 slow cases. C: bars of 500 deaths and 500 people alive, survival 50 percent; with screening the same bars plus 400 overdiagnosed people alive, survival 64 percent.](../../../figures/epidemiology-and-public-health/diagnostic-tests-and-screening/screening-bias-mechanisms.svg)

## Length: slow cases wait to be found

The **sojourn time** $s$ is how long a case stays detectable but silent. It differs from case to case. A fast tumour may pass from detectable to symptomatic between two tests. A slow one waits for years and is there whenever the test comes.

To put this in numbers, let cases enter the detectable phase at a steady rate $I$, and let a share $w_s$ of them have sojourn time $s$. By the rule [prevalence ≈ incidence × duration](../disease-frequency/incidence-and-prevalence.md), those present on the day of the test are in proportion to $I\,w_s\,s$. The share with sojourn time $s$ among the cases that a perfect test finds is therefore

$$
w_s' = \frac{w_s\,s}{\sum_j w_j\,s_j} ,
\qquad\text{with mean}\qquad
\sum_s w_s'\,s = \frac{\sum_s w_s\,s^2}{\sum_s w_s\,s} = \frac{\mathrm{E}[s^2]}{\mathrm{E}[s]} .
$$

Since $\mathrm{E}[s^2] = \mathrm{E}[s]^2 + \mathrm{Var}(s)$, this mean is $\mathrm{E}[s] + \mathrm{Var}(s)/\mathrm{E}[s]$. It is larger than the ordinary mean $\mathrm{E}[s]$ unless all cases are equally fast.

**Worked example (invented).** Half of the cases are fast, with $s = 1$ year, and 80 % of these people die of the disease. The other half are slow, with $s = 4$ years, and 20 % die. Early treatment changes nothing.

- Among all cases, the share who die is $0.5 \times 0.8 + 0.5 \times 0.2 = 50\,\%$.
- The test finds fast and slow cases in the ratio $1:4$, so 20 % and 80 %, as panel B shows by counting.
- Among cases found by the test, the share who die is $0.2 \times 0.8 + 0.8 \times 0.2 = 32\,\%$.

The test seems to have cut the risk of dying from 50 % to 32 %. It merely met a gentler selection of cases. This is [selection bias](../bias-and-causation/selection-bias.md): the way of entering the group being studied depends on the prognosis. The mean sojourn time is 2.5 years for all cases and $(0.5 \times 1 + 0.5 \times 16)/2.5 = 3.4$ years for those found.

The two effects are linked. The day of the test falls, on average, half-way through the sojourn of a case it finds, so the mean lead time is half of the mean above, $\mathrm{E}[s^2]/(2\,\mathrm{E}[s])$, here 1.7 years. **Limiting case:** if every case has the same sojourn time $S$, length bias vanishes, but a mean lead time of $S/2$ remains.

## Overdiagnosis: cases that would never have mattered

**Overdiagnosis** is the detection of a disease that is really there but would never have caused symptoms or death in the person's lifetime. It differs from a *false positive*, in which the disease is absent. It is the extreme of length: a lesion that grows so slowly, or not at all, that something else ends the person's life first. Autopsy studies, which find small unsuspected cancers in people who died of other causes, show that such a reservoir exists.

Its effect on survival is arithmetic. Let a share $\sigma$ of ordinary cases be alive at five years, and let the test add $v$ overdiagnosed cases, all alive, for each ordinary one. Then

$$
\sigma' = \frac{\sigma + v}{1 + v} = 1 - \frac{1 - \sigma}{1 + v} .
$$

In panel C, 500 of 1000 people are alive at five years. With 400 overdiagnosed people added, $v = 0.4$ and $\sigma' = 900/1400 = 64\,\%$. There are 500 deaths either way. **Checks:** $v = 0$ gives $\sigma$, and as $v$ grows $\sigma'$ approaches 100 % with the same number of deaths.

How often would a harmless-in-practice case be found? In a simple model the time left until symptoms is exponential with mean $\bar L$, and death from other causes occurs at a constant rate $\lambda$. The two compete, and other causes come first with probability

$$
\frac{\lambda}{\lambda + 1/\bar L} = \frac{\lambda \bar L}{1 + \lambda \bar L} .
$$

With $\bar L = 5$ years and $\lambda = 0.01$ per year this is 5 %; with $\lambda = 0.05$, as in an older group, it is 20 %. The same test overdiagnoses more as people age, and more as it becomes able to find disease earlier.

No one can say *which* person was overdiagnosed, since nearly all are treated. It shows only in groups.

## What the traces look like

**After a trial ends.** Lead time only moves diagnoses forward. If screening stops, the unscreened group should catch up in number of cases. An excess that persists for years is the best evidence of overdiagnosis. In the Malmö trial of mammography, among women aged 55 to 69 at the start, the invited group still had 10 % more breast cancers than the control group 15 years after the end of the trial. Its authors read this as overdiagnosis, though the 95 % interval, from 1 % fewer to 22 % more, was wide. Estimates vary with the disease, the ages and the denominator chosen.

**In a population.** In South Korea, where in surveys between 2010 and 2014 from 13 to 19 % of adults reported thyroid screening in the previous two years, the recorded incidence of thyroid cancer rose from 46.6 to 115.0 per 100 000 between 2006 and 2012. It then fell to 63.5 by 2015. The decline began in 2013 and was steepest in 2014, the year in which Korean doctors publicly criticised the screening. Mortality stayed near 1 per 100 000 throughout. Between 2006 and 2012 new cases per year went from 15 943 to 44 174, and deaths from 322 to 358. Many of those treated paid a price: damage to the vocal cords or parathyroid glands, recorded more than a month after surgery, amounted each year to between 14 and 21 per 100 new cases. This is an observational study. A real rise in disease exactly offset by better treatment could give a similar picture, but would not explain so rapid a fall.

## The remedy

All three effects act through the group of *diagnosed* people. So do not start there. Divide people **before** anyone is tested, count deaths from the disease in **everyone** invited and everyone not invited, and start the clock on the day of allocation. The number of deaths and the number of people allocated are unaffected by when, or whether, a diagnosis is made. *Randomisation* also removes a fourth problem, that people who accept screening tend to be healthier to begin with.

## Misconceptions and limits

**"These biases prove that screening is useless."** They show that *survival* cannot tell. Some programmes do lower mortality in trials, and in those the longer survival is partly real and partly artefact.

**"Earlier stages at diagnosis show that it works."** A higher *share* of early cases can come from extra early cases alone. More telling is a fall in the *rate* of advanced cases.

**"Survival is a bad measure."** It is the natural one for a patient's outlook, and for comparing treatments among people diagnosed in the same way. It misleads when the groups were diagnosed differently, as may happen between countries or decades.

**Mortality is not perfect either.** Someone must decide the cause of each death, the effect takes years to appear, and harm to people who do not die is left out.

**The formulas are idealised.** Constant rates, a perfect test and one test day were assumed. Real sojourn times cannot be observed directly and are estimated from models.

## Place in the wiki

This page completes *does it work?* on the page about [screening programmes](screening-programmes.md). Lead time is a form of *information bias* in the starting date, length a form of [selection bias](../bias-and-causation/selection-bias.md).
