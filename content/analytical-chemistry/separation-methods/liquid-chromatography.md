---
id: analytical-chemistry/separation-methods/liquid-chromatography
title: "Liquid chromatography"
summary: "High-performance liquid chromatography, normal and reversed phase, gradient elution, and ion-exchange and size-exclusion columns."
prerequisites: [analytical-chemistry/separation-methods/van-deemter-equation]
tags: [analytical-chemistry, separation-methods, liquid-chromatography, hplc, gradient-elution]
aliases: [cromatografia liquida, cromatografia liquida ad alta prestazione, HPLC]
references:
  - title: "Artificial Neural Network Prediction of Retention of Amino Acids in Reversed-Phase HPLC under Application of Linear Organic Modifier Gradients and/or pH Gradients"
    author: "Angelo Antonio D'Archivio"
    url: "https://doi.org/10.3390/molecules24030632"
    license: "CC-BY-4.0"
    note: "Limits of isocratic elution, effect of organic modifier and pH gradients on retention, integral equation of gradient elution, a typical C18 column with 5 µm particles."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Many substances cannot be turned into vapour without being destroyed: salts, sugars, proteins, many medicines. Liquid chromatography separates them in solution. A liquid, the mobile phase, is pushed through a tube packed with fine particles, and each compound is delayed according to how much it prefers the surface of the particles to the liquid.

In gas chromatography the moving gas is almost a spectator. Here the liquid competes. Its molecules surround the solute and also occupy the surface, so changing the liquid changes the retention, often by orders of magnitude. The method has many forms because both partners, surface and liquid, can be chosen.

## Why high pressure

Diffusion in a liquid is roughly ten thousand times slower than in a gas. The slow step is therefore the journey of the solute through the liquid in and around the particles. The [van Deemter equation](van-deemter-equation.md) shows the remedy: with particles of diameter $d_p$, the path-difference term is proportional to $d_p$ and the mass-transfer term to $d_p^2$. Smaller particles give narrower peaks and allow a faster flow.

The price is pressure. For a packed bed of spheres, laminar flow obeys the Kozeny-Carman relation

$$
\Delta p = \frac{180\,\eta\,L\,v_s}{d_p^2}\,\frac{(1-\epsilon)^2}{\epsilon^3}
$$

where $\Delta p$ is the pressure drop, $\eta$ the viscosity, $L$ the column length, $\epsilon$ the fraction of volume between the particles, and $v_s$ the flow rate divided by the whole cross-section of the tube. Take $L = 0.10\unit{m}$, $\eta = 1.0\times10^{-3}\unit{Pa\,s}$, $\epsilon = 0.40$ and $v_s = 0.60\unit{mm/s}$. Particles of $5\unit{\mu m}$ need $24\unit{bar}$; particles of $1.7\unit{\mu m}$ need $210\unit{bar}$, before any increase in flow. **High-performance liquid chromatography** (HPLC) uses particles of a few micrometres and pumps that reach hundreds of bar. With particles below about $2\unit{\mu m}$ one speaks of ultra-high-performance chromatography.

The particles are usually porous silica. Most of their surface lies inside the pores, and this gives the column its capacity. After the column a detector follows the liquid, most often by its absorption of ultraviolet light, by fluorescence, or with a mass spectrometer.

## Normal and reversed phase

In **normal-phase** chromatography the surface is polar, for example bare silica with its $\mathrm{SiOH}$ groups, and the liquid is less polar, for example a hydrocarbon with a little alcohol. Polar solutes are held more strongly. A more polar liquid takes the sites on the surface and speeds everything up. The name records only that this arrangement came first.

In **reversed-phase** chromatography, the most used form today, the polarities are exchanged. Hydrocarbon chains, often with 18 carbon atoms (C18), are bonded to the silica, and the liquid is water mixed with methanol or acetonitrile, called the organic modifier. Nonpolar solutes are now held more strongly. An important part of the drive comes from the water: making room for a nonpolar group in water is costly, and moving the group into the hydrocarbon layer avoids that cost. Two rules follow:

- among similar molecules, retention grows with the size of the nonpolar part;
- adding organic modifier makes the liquid more hospitable and shortens retention.

Acids and bases have a further control. An ion is much better solvated by water than the neutral molecule, so a weak acid is held strongly at a pH well below its $\mathrm{p}K_a$ and weakly above it. The pH is fixed with a buffer, preferably not close to the $\mathrm{p}K_a$, where a small change would shift the peak.

## Composition and retention

Let $\varphi$ be the volume fraction of organic modifier. The retention factor $k$, the ratio of the amounts of solute in the stationary and mobile phases, varies over a limited range of $\varphi$ approximately as

$$
\log_{10} k = \log_{10} k_w - S\varphi
$$

Here $k_w$ is the value extrapolated to pure water, and $S$ a dimensionless number, larger for larger molecules. The law is empirical. A solute with $\log_{10}k_w = 2.90$ and $S = 4.0$ has $k = 10^{1.30} = 20$ at $\varphi = 0.40$ and $k = 10^{0.90} = 7.9$ at $\varphi=0.50$. Ten more parts of modifier in a hundred have shortened its retention by a factor $2.5$.

At constant composition (**isocratic** elution) the retention time is $t_R = t_0(1+k)$, with $t_0$ the hold-up time. If a mixture spans a wide range of $k_w$, no single $\varphi$ suits it. Early peaks are crowded near $t_0$ and late ones are broad and slow.

## Gradient elution

The cure is to raise $\varphi$ during the run. Let it grow linearly at the column inlet, $\varphi = \varphi_0 + st$, with $s$ the rate of change. Any given composition travels with the liquid, at the speed of an unretained molecule. Follow the solute, and let $\tau$ be the time it has spent held on the stationary phase. While it is moving with the liquid, it stays with the same composition; only while it is held does a new composition reach it. The composition it sees is thus $\varphi_0+s\tau$.

To cross the whole column it must spend the time $t_0$ in the liquid. In each interval, time in the liquid is time on the surface divided by $k$, so

$$
\int_0^{t_R-t_0}\frac{\dd\tau}{k(\tau)} = t_0,\qquad k(\tau) = k_0\,10^{-Ss\tau}
$$

where $k_0$ is the retention factor at the starting composition. The integral is elementary:

$$
\frac{10^{Ss(t_R-t_0)}-1}{k_0\,Ss\ln10} = t_0
$$

Solving for the retention time, with the dimensionless gradient steepness $b = Sst_0$,

$$
t_R = t_0 + \frac{t_0}{b}\,\log_{10}\!\left(1+b\,k_0\ln 10\right)
$$

**Check.** When $b\to0$, $\log_{10}(1+x)\approx x/\ln10$ and $t_R\to t_0(1+k_0)$, the isocratic result.

**Worked example.** Use the solute above, with $t_0 = 1.00\unit{min}$, a start at $\varphi_0 = 0.20$ and $s = 0.075\unit{min^{-1}}$.

1. $k_0 = 10^{2.90-0.80} = 126$. At constant composition it would need $127\unit{min}$.
2. $b = 4.0\times0.075\times1.00 = 0.30$.
3. $t_R = 1.00+(1/0.30)\log_{10}(1+0.30\times126\times2.303) = 1.00+6.48 = 7.48\unit{min}$.
4. When it leaves, it has seen $\varphi = 0.20+0.075\times6.48 = 0.69$, and its $k$ is down to $1.4$.

The peak leaves the column at a small $k$, so it is narrow. The figure shows that this holds for solutes whose $k_w$ differ by a factor of more than 600.

![Left: the logarithm of the retention factor falls linearly as the organic fraction rises, for five model solutes A to E. Right, top: at a constant organic fraction of 0.55, A and B are crowded near the start, D is broad and low, and E leaves only after 59 minutes. Right, bottom: with a rising organic fraction all five peaks are narrow, well spaced and complete within 11 minutes.](../../../figures/analytical-chemistry/separation-methods/reversed-phase-isocratic-and-gradient.svg)

After a gradient the column has to be returned to the starting liquid before the next run.

## Ion exchange

An ion-exchange column carries fixed charges, for example sulfonate groups, $\mathrm{R{-}SO_3^-}$, neutralised by mobile counter-ions such as $\mathrm{Na^+}$. A cation $\mathrm{M}^{z+}$ in the sample competes for them:

$$
\mathrm{M}^{z+} + z\,\mathrm{RNa} \rightleftharpoons \mathrm{R}_z\mathrm{M} + z\,\mathrm{Na^+},\qquad
K = \frac{[\mathrm{R}_z\mathrm{M}]\,[\mathrm{Na^+}]^z}{[\mathrm{M}^{z+}]\,[\mathrm{RNa}]^z}
$$

With little sample, $[\mathrm{RNa}]$ stays constant, and $k$, proportional to $[\mathrm{R}_z\mathrm{M}]/[\mathrm{M}^{z+}]$, varies as $[\mathrm{Na^+}]^{-z}$. Doubling the salt halves $k$ for an ion with $z=1$ and divides it by four for $z=2$. Highly charged ions are normally held longer, and a salt gradient releases them in turn. Anions are separated in the same way on fixed positive groups. For proteins both salt and pH are used, since pH sets their charge.

## Size exclusion

Here attraction to the surface is avoided, and only the pores matter. Molecules too large to enter flow around the particles and leave first; small ones explore all the pores and leave last. If $V_0$ is the liquid volume between the particles and $V_i$ that inside the pores, the elution volume is

$$
V_e = V_0 + K_\text{SEC}V_i,\qquad 0\le K_\text{SEC}\le1
$$

with $K_\text{SEC}$ the fraction of the pore volume open to the molecule. Between the two limits $V_e$ falls roughly linearly with the logarithm of molar mass, for molecules of similar shape. Standards of known mass turn it into a measure of the molar mass of polymers and proteins. Since all peaks must fit between $V_0$ and $V_0+V_i$, few can be resolved in one run.

## Common mistakes and limits

- **Assuming that polar always means late.** It does in normal phase; in reversed phase polar solutes generally leave early.
- **Expecting small molecules first in size exclusion.** They leave last, unlike in a gel under an electric field.
- **Extending the straight line for $\log k$.** Over a wide range of $\varphi$ it curves, so $k_w$ is a fitting parameter and not a reliable value for pure water.
- **Forgetting the delay.** In a real instrument the gradient takes some time to reach the column, and this adds to $t_R$. It differs between instruments.
- **Comparing areas of different compounds.** Absorption coefficients differ, so each compound must be calibrated.

## Connections

The page applies the theory of band broadening to a mobile phase in which diffusion is slow, and extends the idea of distribution between phases to surfaces, charges and pores. The gradient of composition does what the temperature programme does in *gas chromatography*. *Electrophoresis* offers another way to separate ions and proteins. Quantities are obtained through *calibration and standards*, identities most often through *mass spectrometry*.
