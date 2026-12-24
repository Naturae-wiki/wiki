---
id: microbiology/bacteria/bacterial-growth-curve
title: "Bacterial growth and the growth curve"
summary: "Growth by binary fission, generation time, and the lag, exponential, stationary and death phases of a batch culture."
prerequisites: [microbiology/bacteria/bacterial-cell-structure]
tags: [microbiology, bacteria, growth-curve, binary-fission, generation-time, exponential-growth]
aliases: [crescita batterica, curva di crescita batterica, tempo di generazione]
references:
  - title: "Bacterial growth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bacterial_growth"
    license: "CC-BY-SA-4.0"
    note: "Binary fission, the four phases and their usual explanations, chemostat, methods of counting, long-term survival."
  - title: "Genomewide Dam Methylation in Escherichia coli during Long-Term Stationary Phase"
    author: "L. L. Westphal, P. Sauvey, M. M. Champion, I. M. Ehrenreich, S. E. Finkel"
    url: "https://doi.org/10.1128/mSystems.00130-16"
    license: "CC-BY-4.0"
    note: "Doubling times of 18 and 23.5 min in LB at 37 °C, stationary phase by about 8 h, death from about 48 h, stable density near 10^7 CFU/ml, turnover of mutants."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Put a few bacteria into a flask of warm broth and look at it every hour. For a long time the broth stays clear. Then, within two or three hours, it turns cloudy, and after that nothing more seems to happen. It looks as if the bacteria slept, woke and stopped. In fact they were doubling steadily through most of the clear period. A thousand cells becoming two thousand is invisible, whereas a hundred million becoming two hundred million is not.

This page explains the arithmetic of doubling and then the reasons why, in a closed flask, it must begin late and end early.

## Binary fission

Most bacteria multiply by **binary fission**. The cell grows to about twice its size, copies its [chromosome](bacterial-cell-structure.md), separates the two copies, builds a wall across the middle and becomes two daughters. In microbiology "growth" normally means this increase in the *number* of cells or in their total mass, not the enlargement of one cell.

The time taken for the population to double is the **generation time** or doubling time $g$. It is a property of the strain *and* its surroundings: nutrients, temperature, acidity and oxygen. In one study *Escherichia coli* K-12 in a rich broth at $37\unit{^\circ C}$ doubled every 18 minutes. Other species, and the same species in poor conditions, take hours or days.

## The law of exponential growth

Start with $N_0$ cells. After one generation there are $2N_0$, after two $4N_0$, and after $k$ generations $2^kN_0$. In a time $t$ there are $k = t/g$ generations, so

$$
N(t) = N_0\,2^{t/g} .
$$

Taking logarithms to base 2 gives the number of generations from two counts, and hence $g$:

$$
k = \log_2\frac{N}{N_0} = \frac{\log_{10}(N/N_0)}{0.301}, \qquad g = \frac{t}{k} .
$$

**The same law from a rate.** In a large population whose cells are at all stages of the cycle, the number of divisions per hour is proportional to the number of cells present:

$$
\frac{\dd N}{\dd t} = \mu N \quad\Longrightarrow\quad N(t) = N_0\,e^{\mu t} .
$$

This is the simplest [first-order differential equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md). The constant $\mu$ is the **specific growth rate**. Setting $N = 2N_0$ at $t=g$ gives $e^{\mu g} = 2$, so

$$
\mu = \frac{\ln 2}{g} .
$$

For $g = 18\unit{min} = 0.30\unit{h}$, $\mu = 0.693/0.30 = 2.3\unit{h^{-1}}$.

**Why the plot is logarithmic.** Since $\log N = \log N_0 + (t/g)\log 2$, exponential growth is a straight line on a logarithmic scale. Its slope gives $g$, and any departure from it is easy to see.

## The phases of a batch culture

A **batch culture** is a closed vessel: nothing is added and nothing removed. Its history is usually divided into four phases.

1. **Lag phase.** The number of cells hardly changes, although the cells are active. They make the enzymes and ribosomes that the new medium requires and repair damage. The lag is long after a change of medium or if the inoculum was old, and short or absent if growing cells are moved to the same fresh medium.
2. **Exponential phase**, also called logarithmic. Cells divide at a constant rate, the highest the conditions allow. The population is at its most uniform, which is why experiments are usually done here.
3. **Stationary phase.** An essential nutrient runs out, or waste products accumulate, and the count stops rising. New cells no longer outnumber those that die. The survivors are not idle: they change their metabolism and become more resistant to stress.
4. **Death phase.** The number of cells able to multiply falls, often nearly exponentially: each hour the same *fraction* dies.

In *E. coli* a fifth stage has been described. In the study mentioned above the culture was stationary after about 8 hours, died from about 48 hours, and then settled at some $10^7$ viable cells per millilitre. In this **long-term stationary phase** cells live on the remains of the dead, and mutants that do this better replace one another in turn. A constant number hides a changing population.

![Left, on a logarithmic scale, an idealised culture. The count is constant at ten thousand cells per mL during a lag of 2 hours, rises in a straight line to a thousand million at about 10 hours, stays constant until 24 hours, and then the viable count falls in a straight line while the total count, dashed, stays level. Right, the first ten hours of the same culture on a linear scale: the curve seems flat until about 8 hours and then shoots up.](../../../figures/microbiology/bacteria/bacterial-growth-curve.svg)

The numbers in the figure are invented: a lag of 2 hours, a generation time of 30 minutes, and growth from $10^4$ to $10^9$ cells per millilitre. That is $\log_2 10^5 = 16.6$ doublings, or 8.3 hours. Real curves have rounded corners.

## Worked example: generation time and lag from counts

These counts are invented. A broth is inoculated with $2.0\times10^5$ cells per mL. Samples during exponential growth give $3.2\times10^6$ per mL at $2.5\unit{h}$ and $5.12\times10^7$ per mL at $4.5\unit{h}$.

**Generation time.** The ratio is $5.12\times10^7/3.2\times10^6 = 16 = 2^4$. Four generations in two hours give $g = 30\unit{min}$ and $\mu = 0.693/0.5 = 1.39\unit{h^{-1}}$.

**Lag.** At $2.5\unit{h}$ the culture had grown by a factor $3.2\times10^6/2.0\times10^5 = 16$, again four generations, which need 2 hours. Growth therefore began, in effect, at $2.5 - 2.0 = 0.5\unit{h}$. On the graph this is where the straight line, extended backwards, meets the level of the inoculum.

**Small differences add up.** In the study cited, a mutant without the DNA-methylating enzyme Dam doubled every 23.5 minutes instead of 18. In three hours of exponential growth the normal strain passes through $180/18 = 10$ generations and multiplies by $2^{10} = 1024$. The mutant passes through $180/23.5 = 7.66$ and multiplies by $2^{7.66} = 202$. A generation time 30 % longer leaves it five times behind.

## Why it cannot last

Let one cell of $1\unit{pg}$ double every 20 minutes without limit. After 24 hours there would be 72 generations and a mass of

$$
2^{72}\times 10^{-15}\unit{kg} \approx 4.7\times10^{6}\unit{kg},
$$

almost five thousand tonnes. After 48 hours it would be $2.2\times10^{28}\unit{kg}$, thousands of times the mass of the Earth. The assumption of unlimited growth destroys itself, and the stationary phase is not an accident but a necessity.

**Holding a culture in exponential growth.** In a **chemostat** fresh medium flows in and culture flows out at the same rate. If a fraction $D$ of the volume is replaced per hour, then

$$
\frac{\dd N}{\dd t} = \mu N - DN ,
$$

which is steady when $\mu = D$. The experimenter sets $D$, and the cells follow: if they grow more slowly than $D$ they are diluted, nutrient accumulates and they speed up. Replacing 4.3 % of the volume per hour holds the doubling time at $0.693/0.043 = 16\unit{h}$. Above the greatest $\mu$ the strain can reach, the culture is washed out.

**Checks.** At $t=0$ the growth law returns $N_0$, and at $t=g$ it returns $2N_0$. With $D=0$ the chemostat equation becomes that of the batch culture.

## What is being counted

- **Viable count.** Dilute, spread on a plate, incubate, and count the colonies. The result is in **colony-forming units** (CFU), because a clump of cells gives one colony. Dead cells do not appear.
- **Total count**, under the microscope or in a flow cytometer. Without special stains it includes dead cells.
- **Turbidity**, the cloudiness measured as optical density. It is immediate, but it follows mass more than number. It is blind to thin cultures, and it changes if the cells change size.

In exponential growth the three run in parallel. In the death phase they separate, as the dashed line in the figure shows.

## Common mistakes and limits

- **"In the lag phase nothing happens."** The number is constant. The cells are busy.
- **"In the stationary phase all cells have stopped."** A constant number may mean no division or a balance of division and death.
- **Averaging counts arithmetically.** Halfway in time between $10^4$ and $10^8$ cells lie $10^6$ cells, not $5\times10^7$. On an exponential curve the geometric mean applies.
- **Taking the flask for the patient.** In the body nutrients are supplied, cells are removed by immune defences, and many bacteria live attached to surfaces in *biofilms*. A generation time measured in broth is a poor guide to growth in tissue.

## Place in the wiki

This page adds time to [bacterial cell structure](bacterial-cell-structure.md). *Bacterial metabolism and oxygen requirements* explains what sets the growth rate, *bacterial endospores* a way of outlasting starvation, and *biofilms* a different way of living together.
