---
id: analytical-chemistry/separation-methods/principles-of-chromatography
title: "Principles of chromatography"
summary: "Separation by different distribution between a moving and a stationary phase, retention factor, theoretical plates and resolution."
prerequisites: [analytical-chemistry/separation-methods/liquid-liquid-extraction]
tags: [chromatography, separation-methods, retention-factor, theoretical-plates, resolution]
aliases: ["Cromatografia", "Fattore di ritenzione", "Piatti teorici"]
references:
  - title: "Evaluation of 5 µm Superficially Porous Particles for Capillary and Microfluidic LC Columns"
    author: "James P. Grinias, Robert T. Kennedy"
    url: "https://doi.org/10.3390/chromatography2030502"
    license: "CC-BY-4.0"
    note: "Dead time from an unretained marker, plate count from peak variance, about 110 000 plates per metre for 5 µm particles in capillary columns."
  - title: "Comparison of chiral separation performance of cyclodextrin bonded superficially porous and fully porous particle stationary phases"
    author: "Guang-Yong Yang, Hai-Jiang Wu, Huang-Tao Zhang, Hong-Li Wang, Qiu-Yan Liang"
    url: "https://doi.org/10.3724/SP.J.1123.2025.12017"
    license: "CC-BY-4.0"
    note: "Resolution, selectivity, plate number and retention time used to describe a separation; resolution of at least 1.5 taken as sufficient."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In an extraction a substance shares itself between two liquids, and a second contact with fresh solvent improves the result. Chromatography carries this idea to its end. One phase stays still, the other flows past it, and every molecule of the sample passes back and forth between them thousands of times on its way.

The picture to keep in mind is a group of people on a moving walkway who may step off, stand still for a while, and step on again. All move at the same speed while they are on it. Those who like to stand still arrive later. The separation comes from the *time spent standing*, not from different walking speeds. In the same way, a molecule moves along the column only while it is in the **mobile phase** (a gas or a liquid), and rests while it is in or on the **stationary phase** (a solid, or a liquid held on a solid).

## From distribution to retention

For a solute at equilibrium between the two phases define, as for the [distribution ratio of an extraction](liquid-liquid-extraction.md),

$$
K = \frac{c_\text{s}}{c_\text{m}}
$$

with $c_\text{s}$ and $c_\text{m}$ the total concentrations in the stationary and mobile phase, both in $\mathrm{mol/L}$. What decides the speed is the ratio of *amounts*, called the **retention factor**:

$$
k = \frac{n_\text{s}}{n_\text{m}} = K\,\frac{V_\text{s}}{V_\text{m}}
$$

where $V_\text{s}$ and $V_\text{m}$ are the volumes of the two phases in the column. Both $K$ and $k$ are pure numbers.

At any moment the fraction of the solute in the mobile phase is $n_\text{m}/(n_\text{m}+n_\text{s}) = 1/(1+k)$. If exchange is fast, each molecule spends this same fraction of its time moving. So if the mobile phase flows with mean velocity $u$, the solute band travels with the velocity

$$
u_\text{band} = \frac{u}{1+k}
$$

A column of length $L$ is crossed by the mobile phase in the **dead time** $t_\text{M} = L/u$, which can be measured with a substance that is not retained. The solute needs the **retention time** $t_\text{R} = L/u_\text{band}$, and therefore

$$
t_\text{R} = t_\text{M}(1+k)
\qquad\Longleftrightarrow\qquad
k = \frac{t_\text{R}-t_\text{M}}{t_\text{M}}
$$

An unretained solute has $k = 0$ and leaves at $t_\text{M}$; one with $k = 3$ spends three quarters of its time at rest. Unlike $t_\text{R}$, the retention factor does not depend on column length or flow rate, as long as temperature and phases stay the same. This makes it a better number for comparing experiments.

For two neighbouring solutes, the later one written with index 2, the **selectivity factor** is

$$
\alpha = \frac{k_2}{k_1} = \frac{K_2}{K_1} \geq 1
$$

If $\alpha = 1$ the two bands move together, and no length of column will separate them.

## Peak width and theoretical plates

A detector at the outlet records a **chromatogram**: signal against time. Each solute gives a peak, whose position helps to identify the substance and whose area grows with its amount. The peak has a width because the molecules do not all have the same history.

A simple model describes this. Imagine the column as a row of $N$ equal cells, the **theoretical plates**. In each cell the two phases are at equilibrium, and the mobile phase flows steadily from one cell to the next. The time that a molecule spends in one cell is then random, with an exponential distribution, whose standard deviation equals its mean $\bar t$. The times in successive cells are independent, so means add and variances add:

$$
t_\text{R} = N\bar t
\qquad
\sigma^2 = N\bar t^{\,2}
\quad\Rightarrow\quad
N = \left(\frac{t_\text{R}}{\sigma}\right)^2
$$

where $\sigma$ is the standard deviation of the peak, in the same unit as $t_\text{R}$. For large $N$ the peak is close to a Gaussian curve. Its width at the base, between the tangents drawn at the steepest points, is $w = 4\sigma$, and its width at half height is $w_{1/2} = 2\sqrt{2\ln 2}\,\sigma = 2.355\,\sigma$. Hence

$$
N = 16\left(\frac{t_\text{R}}{w}\right)^2 = 5.55\left(\frac{t_\text{R}}{w_{1/2}}\right)^2
$$

The **plate height** $H = L/N$ is the length of column that does the work of one plate, and a small $H$ means an efficient column. A real column contains no plates. $N$ is a way of stating how narrow a peak is in relation to its retention time, and it can differ from one solute to another. The model does not say what $H$ depends on; that is the subject of the *van Deemter equation*.

## Resolution

Two peaks are separated if the distance between them is large compared with their widths. The **resolution** is

$$
R_\text{s} = \frac{2\,(t_{\text{R},2}-t_{\text{R},1})}{w_1+w_2}
$$

For equal Gaussian peaks of the same height, $R_\text{s} = 1$ places the maxima $4\sigma$ apart, and a cut half-way leaves $2.3\,\%$ of each peak on the wrong side. At $R_\text{s} = 1.5$ the distance is $6\sigma$ and the figure falls to $0.13\,\%$. This is the usual meaning of "baseline resolution".

To see what controls $R_\text{s}$, take neighbouring peaks, for which $w_1 \approx w_2 = 4t_{\text{R},2}/\sqrt N$. Then

$$
R_\text{s} \approx \frac{\sqrt N}{4}\,\frac{t_{\text{R},2}-t_{\text{R},1}}{t_{\text{R},2}}
= \frac{\sqrt N}{4}\,\frac{k_2-k_1}{1+k_2}
$$

and, since $k_1 = k_2/\alpha$,

$$
R_\text{s} \approx \frac{\sqrt N}{4}\cdot\frac{\alpha-1}{\alpha}\cdot\frac{k_2}{1+k_2}
$$

The three factors stand for efficiency, selectivity and retention. The first grows only as a square root: doubling the resolution by length alone takes a column four times as long, and at the same flow velocity four times the time. The last factor is $0.5$ at $k_2 = 1$, $0.83$ at $5$ and $0.95$ at $20$, so strong retention costs time and brings little. Selectivity is often the most rewarding. Going from $\alpha = 1.05$ to $1.10$ nearly doubles the middle factor.

![Top: computed chromatogram of the worked example. The dead time is read at the peak of an unretained marker, the two retention times at the maxima of the retained peaks. Bottom: sums (solid) of two equal Gaussian peaks (dashed) at resolution 0.6, 1.0 and 1.5. At 0.6 the sum shows only a shallow dip, at 1.0 the peaks still overlap at the base, at 1.5 the signal returns almost to the baseline.](../../../figures/analytical-chemistry/separation-methods/chromatogram-and-resolution.svg)

## A worked example

A column $150\unit{mm}$ long gives $t_\text{M} = 1.50\unit{min}$ and two peaks at $6.00$ and $6.60\unit{min}$, with base widths $0.240$ and $0.264\unit{min}$.

- Retention factors: $k_1 = 4.50/1.50 = 3.00$ and $k_2 = 5.10/1.50 = 3.40$, so $\alpha = 1.13$.
- Plates: $N = 16\,(6.00/0.240)^2 = 10\,000$, and the second peak gives the same. The plate height is $H = 150\unit{mm}/10\,000 = 15\unit{\mu m}$.
- Resolution from the definition: $R_\text{s} = 2(0.60)/(0.504) = 2.38$.

The approximate formula gives $25 \times 0.1176 \times 0.773 = 2.27$. It is slightly lower because it uses the wider second peak for both widths. With the same formula, $R_\text{s} = 1.5$ needs $N = (6/(0.1176 \times 0.773))^2 \approx 4360$ plates, so a column less than half as long would do. As a comparison with practice, capillary columns packed with $5\unit{\mu m}$ particles have been measured at about $110\,000$ plates per metre, a plate height near $9\unit{\mu m}$.

## Common mistakes and limits

- **Taking a retention time as proof of identity.** Two substances can share it. Agreement with a standard is evidence; a spectrum of the peak is stronger evidence.
- **Confusing efficiency with separation.** Many plates give narrow peaks, but with $\alpha = 1$ they coincide.
- **Using $t_\text{R}$ in place of $t_\text{R} - t_\text{M}$ for $\alpha$.** In the example $6.60/6.00 = 1.10$, not $1.13$.
- **Injecting too much.** The theory assumes that $K$ is independent of concentration. An overloaded column gives distorted peaks and shifted retention times.
- **Applying the plate formulas when conditions change during the run**, as with a temperature programme or a changing solvent mixture. They hold for constant conditions and symmetrical peaks.

## Connections

The distribution ratio of [liquid-liquid extraction](liquid-liquid-extraction.md) reappears here as $K$, and the repeated portions of solvent as plates. The next step is to ask why peaks widen and which flow rate keeps $H$ small, in the page on band broadening. *Gas chromatography* and *liquid chromatography* then use the same quantities $k$, $\alpha$, $N$ and $R_\text{s}$ with different phases.
