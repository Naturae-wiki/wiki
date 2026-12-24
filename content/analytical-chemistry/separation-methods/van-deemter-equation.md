---
id: analytical-chemistry/separation-methods/van-deemter-equation
title: "Band broadening and the van Deemter equation"
summary: "Why chromatographic peaks widen, through path differences, diffusion and slow mass transfer, and the flow rate that gives the best efficiency."
prerequisites: [analytical-chemistry/separation-methods/principles-of-chromatography]
tags: [chromatography, band-broadening, plate-height, diffusion, mass-transfer]
aliases: ["Equazione di van Deemter", "Allargamento di banda", "Altezza equivalente al piatto teorico"]
references:
  - title: "Evaluation of 5 µm Superficially Porous Particles for Capillary and Microfluidic LC Columns"
    author: "James P. Grinias, Robert T. Kennedy"
    url: "https://doi.org/10.3390/chromatography2030502"
    license: "CC-BY-4.0"
    note: "Minimum reduced plate height 1.8 and about 110 000 plates per metre for 4.97 µm porous particles in capillaries; causes of broadening; pressure against particle size."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A sample enters a chromatographic column as a thin slice and leaves it as a broader band. The longer it travels, the wider it becomes, and wide bands overlap. The question of this page is where the width comes from, and what the analyst can do about it.

The picture to keep in mind is a crowd that starts a walk together. Some take longer paths, some wander back and forth, and some stop to rest for longer than others. Each habit spreads the crowd in its own way, and each responds differently to the walking speed. Wandering matters most when the walk is slow; unequal rests matter most when it is fast. Between the two there is a best speed.

## Plate height as spreading per unit length

[Principles of chromatography](principles-of-chromatography.md) defined the plate number $N = (t_\text{R}/\sigma_t)^2$ and the plate height $H = L/N$, where $\sigma_t$ is the standard deviation of the peak in time and $L$ the column length. When the band reaches the outlet its standard deviation in length is $\sigma = L\,\sigma_t/t_\text{R}$, because it moves through $L$ in the time $t_\text{R}$. Therefore

$$
H = \frac{L\,\sigma_t^2}{t_\text{R}^2} = \frac{\sigma^2}{L}
$$

The plate height is the *variance gained per unit length of column*. This reading is more useful than the picture of plates. Independent causes of spreading add their variances, so they also add their contributions to $H$:

$$
H = A + \frac{B}{u} + C\,u
$$

This is the **van Deemter equation**. Here $u$ is the mean velocity of the mobile phase, $u = L/t_\text{M}$ (in $\mathrm{m/s}$), with $t_\text{M}$ the dead time. $A$ is a length (m), $B$ has the unit $\mathrm{m^2/s}$ and $C$ is a time (s), so that every term is a length.

## The A term: unequal paths

In a packed column the liquid or gas winds between particles. Some routes are more direct than others, and molecules that take them arrive earlier. Treat the motion as a random walk: over each step of length about $d_\text{p}$, the particle diameter, a molecule gains or loses a distance that is also of the order of $d_\text{p}$. After $L/d_\text{p}$ independent steps the variance is about $(L/d_\text{p})\,d_\text{p}^2 = L\,d_\text{p}$. Dividing by $L$ gives

$$
A = 2\lambda d_\text{p}
$$

where $\lambda$ is a number of order one that depends on how evenly the column is packed. In this simple model the term does not depend on the velocity. An open tube without packing has no such term: $A = 0$.

## The B term: diffusion along the column

Molecules also diffuse, along the column as in every other direction. A band that spends the time $t$ in the mobile phase gains the variance $2\gamma D_\text{m}t$, where $D_\text{m}$ is the diffusion coefficient in the mobile phase ($\mathrm{m^2/s}$) and $\gamma$, somewhat below 1 in a packed column, accounts for the particles in the way. Every solute, retained or not, spends the same time $t_\text{M} = L/u$ in the mobile phase, so

$$
\sigma^2 = \frac{2\gamma D_\text{m}L}{u}
\quad\Rightarrow\quad
B = 2\gamma D_\text{m}
$$

Slow flow gives diffusion more time. This derivation neglects diffusion inside the stationary phase.

## The C term: exchange that takes time

Equilibrium between the phases is not reached at once. While some molecules rest in the stationary phase, the others are carried ahead. The spread follows from counting the rests.

Suppose that a molecule leaves the stationary phase with the rate constant $k_\text{d}$ (in $\mathrm{s^{-1}}$). Each rest then lasts an exponentially distributed time $\tau$, with mean $1/k_\text{d}$ and mean square $2/k_\text{d}^2$. Let the rests begin at random during the time $t_\text{M}$ spent moving, and let their mean number be $n$. The mean total resting time is $n/k_\text{d}$. It must equal $k\,t_\text{M}$, where $k$ is the retention factor, so $n = k\,k_\text{d}\,t_\text{M}$. For a random (Poisson) number of independent rests the variance of the total is $n$ times the mean square of one rest:

$$
\sigma_t^2 = n\,\frac{2}{k_\text{d}^2} = \frac{2k\,t_\text{M}}{k_\text{d}}
$$

Insert this in $H = L\,\sigma_t^2/t_\text{R}^2$, with $t_\text{R} = t_\text{M}(1+k)$ and $L/t_\text{M} = u$:

$$
H_\text{s} = \frac{2k}{(1+k)^2}\,\frac{u}{k_\text{d}}
$$

The contribution is proportional to $u$ and to the mean duration $1/k_\text{d}$ of one rest. It vanishes for $k = 0$, as it should, since an unretained solute never rests.

If the slow step is diffusion through a layer of thickness $d_\text{f}$, the time of a rest is of the order of $d_\text{f}^2/D_\text{s}$, with $D_\text{s}$ the diffusion coefficient there. Diffusion of the solute *through the mobile phase* to the surface adds a similar term, of the order of $d_\text{p}^2/D_\text{m}$. Together they make up $C$. Thin layers and small particles keep it small, because diffusion times grow with the square of the distance.

## The best velocity

Set the derivative of $H$ with respect to $u$ equal to zero:

$$
\frac{\dd H}{\dd u} = -\frac{B}{u^2} + C = 0
\quad\Rightarrow\quad
u_\text{opt} = \sqrt{\frac{B}{C}}
\qquad
H_\text{min} = A + 2\sqrt{BC}
$$

The second derivative $2B/u^3$ is positive, so this is a minimum. There the $B$ and $C$ terms are equal, each being $\sqrt{BC}$. The units agree: $\sqrt{(\mathrm{m^2/s})/\mathrm{s}} = \mathrm{m/s}$ and $\sqrt{(\mathrm{m^2/s})\,\mathrm{s}} = \mathrm{m}$. As $u \to 0$ the $B$ term takes over and $H$ grows without limit; at high $u$ the curve approaches the straight line $A + Cu$.

![Left: plate height against flow velocity for the worked example. The constant A term (dotted), the falling B/u term (dashed) and the rising Cu term (dash-dotted) add up to the solid curve; its minimum lies where the last two cross. Right: the same model for particles of 10, 5 and 3 micrometres. Smaller particles lower the minimum, move it to faster flow and flatten the curve beyond it.](../../../figures/analytical-chemistry/separation-methods/van-deemter-curves.svg)

## A worked example

Take a liquid mobile phase with $D_\text{m} = 1.0\times10^{-9}\unit{m^2/s}$, particles with $d_\text{p} = 5.0\unit{\mu m}$, and plausible packing constants: $\lambda = 0.5$, $\gamma = 0.7$ and $C = 0.10\,d_\text{p}^2/D_\text{m}$. Then

- $A = 2(0.5)(5.0\unit{\mu m}) = 5.0\unit{\mu m}$
- $B = 2(0.7)(1.0\times10^{-9}) = 1.4\times10^{-9}\unit{m^2/s}$
- $C = 0.10\,(5.0\times10^{-6})^2/(1.0\times10^{-9}) = 2.5\times10^{-3}\unit{s}$

The best velocity is $u_\text{opt} = \sqrt{1.4\times10^{-9}/2.5\times10^{-3}} = 7.5\times10^{-4}\unit{m/s}$, or $0.75\unit{mm/s}$, and $H_\text{min} = 5.0 + 2(1.87) = 8.7\unit{\mu m}$. A column of $150\unit{mm}$ then has about $17\,000$ plates and a dead time of $200\unit{s}$.

At twice that velocity, $1.5\unit{mm/s}$, the plate height is $9.7\unit{\mu m}$: the analysis takes half the time and the column loses about a tenth of its plates. At $0.20\unit{mm/s}$ it is $12.5\unit{\mu m}$, so running slowly is worse in both respects. This is why analysts usually work somewhat above $u_\text{opt}$.

The result can be compared with experiment. Capillary columns packed with porous particles of about $5\unit{\mu m}$ have been measured at $110\,000$ plates per metre at best, that is $H = 9.1\unit{\mu m}$. The ratio $h = H/d_\text{p}$, called the *reduced plate height*, was 1.8; the example gives $8.7/5.0 = 1.7$. The constants were chosen to be typical, so this shows that the size is reasonable; it does not test the model.

## Particle size and its price

With $A \propto d_\text{p}$, $B \propto D_\text{m}$ and $C \propto d_\text{p}^2/D_\text{m}$, the formulas give $H_\text{min} \propto d_\text{p}$ and $u_\text{opt} \propto D_\text{m}/d_\text{p}$. Particles of $3\unit{\mu m}$ in the example reach $5.2\unit{\mu m}$ at $1.25\unit{mm/s}$. The price is pressure. The pressure drop for a given length and velocity grows as $1/d_\text{p}^2$, and since the best velocity itself grows as $1/d_\text{p}$, the pressure at the optimum grows as $1/d_\text{p}^3$.

The same scaling explains the difference between gases and liquids. Diffusion coefficients are typically some ten thousand times larger in gases, so the $B$ term is large and the best velocity much higher.

## Common mistakes and limits

- **"Slower is better."** This holds only above $u_\text{opt}$. Below it, slower flow widens the peaks.
- **Mixing velocity and volume flow rate.** The equation uses $u$ in the column. The same volume per minute gives a different $u$ in a tube of another diameter.
- **Treating $A$, $B$ and $C$ as constants of the column.** They change with the solute, its retention, the temperature and the mobile phase.
- **Forgetting the rest of the instrument.** Connecting tubes, injector and detector also widen the peak, and no choice of $u$ in the column removes that.
- **Trusting the form too far.** In reality the $A$ term depends weakly on velocity, since sideways diffusion moves molecules between fast and slow paths. More detailed equations include this coupling, and fit better over wide ranges.

## Connections

The plate model of [chromatography](principles-of-chromatography.md) says what $N$ does for resolution; this page says what controls $N$. *Gas chromatography* often uses open tubes, where the $A$ term is absent, and *liquid chromatography* uses very small particles at high pressure to shrink $A$ and $C$. In *electrophoresis* in a capillary there is ideally neither packing nor a stationary phase, and diffusion along the tube is the main cause of broadening that remains.
