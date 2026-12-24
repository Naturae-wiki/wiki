---
id: astrophysics/stars/hertzsprung-russell-diagram
title: Hertzsprung-Russell diagram
summary: The plot of stellar luminosity against temperature that organizes stars into main sequence, giants and white dwarfs.
prerequisites: [astrophysics/stars/stellar-atmospheres]
tags: [stars, main-sequence, luminosity, effective-temperature, star-clusters, giants]
aliases: [diagramma di Hertzsprung-Russell, diagramma HR, diagramma colore-magnitudine]
references:
  - title: Hertzsprung–Russell diagram
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hertzsprung%E2%80%93Russell_diagram
    license: CC-BY-SA-4.0
    note: Checked the history (Rosenberg 1910, Hertzsprung 1911, Russell 1913), the axis conventions and versions, the stellar groups, the Hertzsprung gap and main-sequence fitting.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose you measured the height and the weight of everyone in a town and plotted one against the other. The points would not fill the page: most would lie along a band, with small groups of unusual cases elsewhere. Stars behave in the same way. Plot how much power each one emits against how hot its surface is, and about nine tenths of them fall on a single narrow diagonal band. The rest gather in a few separate regions. This plot, the **Hertzsprung–Russell diagram**, is the map on which nearly all of stellar astrophysics is drawn. Two easily measured surface properties are enough to tell what is happening in a star's core.

## The axes

The theoretical form of the diagram plots

- vertically, the **luminosity** $L$, the total power radiated, usually as $L/L_\odot$ with $L_\odot = 3.828\times10^{26}\unit W$, on a logarithmic scale;
- horizontally, the **effective temperature** $T_\text{eff}$ in kelvins, also logarithmic, *increasing to the left*.

The effective temperature is the one defined for [stellar atmospheres](stellar-atmospheres.md): the temperature of a blackbody that radiates the same flux as the star's surface.

The reversed axis is a historical accident. Ejnar Hertzsprung in 1911 and Henry Norris Russell in 1913, independently, plotted magnitude against colour or spectral type, not temperature. (Hertzsprung used star clusters, whose members are all at nearly the same distance, so that apparent magnitudes were enough.) The spectral types O, B, A, F, G, K, M run from the hottest stars to the coolest. Observers still use such a version, the **colour–magnitude diagram**: absolute magnitude, brighter upwards, against a colour index such as $B-V$, bluer to the left. The conversion between the two versions uses model atmospheres.

## Lines of constant radius

A star of radius $R$ has surface area $4\pi R^2$, and each square metre emits $\sigma T_\text{eff}^4$, where $\sigma = 5.670\times10^{-8}\unit{W\,m^{-2}K^{-4}}$. So

$$
L = 4\pi R^2\sigma T_\text{eff}^4 .
$$

Divide by the same equation for the Sun, with $T_\odot = 5772\unit K$, and take logarithms:

$$
\log_{10}\frac{L}{L_\odot} = 4\log_{10}\frac{T_\text{eff}}{T_\odot}+2\log_{10}\frac{R}{R_\odot} .
$$

For a fixed radius this is a straight line of slope 4 in $\log T_\text{eff}$, which descends to the right on the reversed axis. Multiplying the radius by 10 moves the line up by a factor 100 in luminosity. A position on the diagram is therefore also a size, which explains the names of the groups. At the same temperature a brighter star can only be a larger one.

![Hertzsprung-Russell diagram of some well-known stars (rounded values). Dashed lines join points of equal radius, from 0.01 to 1000 solar radii. The shaded band is the main sequence, with typical masses in solar units marked along it: circles are main-sequence stars, diamonds giants and supergiants, squares white dwarfs](../../../figures/astrophysics/stars/hr-diagram-with-radii.svg)

## What lives where

**Main sequence.** The diagonal band from hot and bright to cool and faint. These stars fuse hydrogen to helium in their cores. Along the whole band the radius changes only by a factor of about 100, from red dwarfs of $0.1\,R_\odot$ to stars of about $10\,R_\odot$, while the luminosity changes by a factor of about $10^9$.

**Giants and supergiants.** Above and to the right: large, luminous, mostly cool. Their hydrogen core is used up and they burn hydrogen in a shell around it, or heavier fuels further in.

**White dwarfs.** Bottom left: hot but faint, so they must be tiny, about the size of the Earth. They have no fusion and simply cool, sliding down along a line of nearly constant radius.

**Examples.** For Betelgeuse take $T_\text{eff}\approx3600\unit K$ and $L\approx10^5\,L_\odot$. Then

$$
\frac{R}{R_\odot} = \sqrt{\frac{L}{L_\odot}}\left(\frac{T_\odot}{T_\text{eff}}\right)^2 = \sqrt{10^5}\left(\frac{5772}{3600}\right)^2 \approx 810 .
$$

In the Sun's place it would swallow the Earth's orbit, at $215\,R_\odot$, and that of Mars. For Sirius B, with $25\,000\unit K$ and $0.023\,L_\odot$, the same formula gives $0.0081\,R_\odot$, or $5600\unit{km}$.

## Why the main sequence is a line: mass

A star burning hydrogen in equilibrium has its structure fixed, to a good approximation, by its mass and composition alone. Stars near us have similar compositions, so one number, the mass $M$, decides where they sit, and a one-parameter family of points is a curve. The main sequence is a sequence of **mass**, not of age: a star does not travel along it.

Measurements of binary stars give, roughly, for masses from about half to twenty times the Sun's,

$$
\frac{L}{L_\odot}\approx\left(\frac{M}{M_\odot}\right)^{3.5},\qquad
\frac{R}{R_\odot}\approx\left(\frac{M}{M_\odot}\right)^{0.8} .
$$

These are empirical fits, and the exponents change somewhat with the range. Insert them in the law for $L$, in solar units: $T_\text{eff}^4 = L/R^2 = M^{3.5-1.6} = M^{1.9}$, so $M = T_\text{eff}^{4/1.9}$ and

$$
L \propto T_\text{eff}^{\,4\times3.5/1.9} \approx T_\text{eff}^{\,7.4}.
$$

The main sequence is steeper than the constant-radius lines, slope 4, because hotter stars on it are also larger. The typical values used in the figure give a slope of $6.3$ between the Sun and a star of $31\,400\unit K$. Agreement at this level is what such rough fits can offer.

The band has a real width. Stars brighten slowly as their cores fill with helium, compositions differ, and unresolved pairs of equal stars look twice as bright, $0.75$ magnitudes above the line.

## Lifetimes and the ages of clusters

Why are most stars on the main sequence? Because that is where they spend most of their lives. A plot of a population is a snapshot, and a stage is crowded in proportion to how long it lasts.

Fusing hydrogen to helium turns $0.7$ percent of the mass into energy. Assume that about a tenth of the star's mass is burned before it leaves the band. The main-sequence lifetime is then

$$
t_\text{MS} \approx \frac{0.1\times0.007\,Mc^2}{L}
\approx 10^{10}\unit{yr}\times\frac{M/M_\odot}{L/L_\odot}
\approx 10^{10}\unit{yr}\left(\frac{M}{M_\odot}\right)^{-2.5}.
$$

Massive stars have more fuel but burn it far faster. With the same rough law, $20\,M_\odot$ gives about 6 million years.

The stars of a **cluster** were born nearly together from the same cloud, so they share age and composition and differ only in mass. After a time $t$ all those with $t_\text{MS}<t$ have left, starting from the top. The main sequence of a cluster is cut off at a **turn-off point**, and the mass there tells the age.

**Example.** The main sequence of a cluster ends at stars of $L\approx11\,L_\odot$. Then $M\approx11^{1/3.5} = 2.0\,M_\odot$ and $t\approx10^{10}\times2.0^{-2.5} = 1.8\times10^9\unit{yr}$. Professional ages compare the whole diagram with computed curves of equal age, *isochrones*, but the principle is this.

Between the main sequence and the red giants there is a sparsely populated strip, the **Hertzsprung gap**. The gap is not forbidden to stars. More massive stars cross it quickly, contracting their cores in a time much shorter than $t_\text{MS}$, so few are caught in it.

## Distances from the diagram

All stars of a cluster are at practically the same distance, so plotting *apparent* magnitude against colour gives the main sequence shifted vertically by the [distance modulus](../observational-foundations/magnitudes.md) $m-M$. Sliding it onto a main sequence of known absolute magnitudes gives the distance (**main-sequence fitting**).

Example: at a given colour the cluster stars have $m_V = 9.4$, and nearby stars of the same colour with measured parallaxes have $M_V = 1.4$. The shift is $8.0$ and $d = 10^{1+8.0/5}\unit{pc} = 400\unit{pc}$. If dust dims the cluster by $0.3$ magnitudes, the true modulus is $7.7$ and $d = 350\unit{pc}$. The steepness of the sequence makes the method delicate: with $L\propto T_\text{eff}^7$, a temperature error of $0.01$ in $\log_{10}T_\text{eff}$, about 2 percent, shifts the magnitude by $2.5\times7\times0.01\approx0.18$.

## Checks and common mistakes

- **Solar values.** $4\pi(6.957\times10^8\unit m)^2\,\sigma\,(5772\unit K)^4 = 3.83\times10^{26}\unit W$, the Sun's luminosity.
- **Stars do not move along the main sequence.** They arrive at the point set by their mass, stay close to it, and leave it upwards and to the right.
- **"Hot means bright".** Only on the main sequence. White dwarfs are hot and faint because luminosity also depends on area.
- **Who is on the plot matters.** Among the stars *nearest* to us most are faint red dwarfs; among those that look *brightest* many are rare giants. A star of luminosity $L$ is seen above a given flux out to a distance $\propto\sqrt L$, hence in a volume $\propto L^{3/2}$. Rigel, $7.5\times10^7$ times as luminous as Proxima Centauri, is detectable in a volume $6.5\times10^{11}$ times larger (ignoring dust and colour).
- **Temperature is not colour, exactly.** Composition, gravity and dust also change colours. Reddening moves a star right and down, and can imitate a cooler, fainter one.
- **The diagram shows surfaces.** Two stars at the same point can have different interiors, for example a giant on its first ascent and one burning helium.

## Connections

The horizontal axis comes from [stellar atmospheres](stellar-atmospheres.md), and the balance that makes mass decide everything from [stellar structure](stellar-structure.md). *Stellar evolution* follows the path of a star of given mass over the diagram, powered by the reactions of *stellar nucleosynthesis*. The bottom left corner is explained by [white dwarfs](../compact-objects/white-dwarfs.md).
