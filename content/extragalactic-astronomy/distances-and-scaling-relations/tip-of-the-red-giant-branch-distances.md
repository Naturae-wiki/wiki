---
id: extragalactic-astronomy/distances-and-scaling-relations/tip-of-the-red-giant-branch-distances
title: Tip of the red giant branch distances
summary: Using the sharp luminosity cutoff of the red giant branch, set by the helium flash, as a standard candle for nearby galaxies.
prerequisites: [extragalactic-astronomy/distances-and-scaling-relations/extragalactic-distance-ladder, stellar-astronomy/evolved-stars/red-giant-branch]
tags: [extragalactic-astronomy, distance-ladder, red-giants, standard-candles, hubble-constant]
aliases: [punta del ramo delle giganti rosse, metodo TRGB]
references:
  - title: "Measurements of the Hubble Constant: Tensions in Perspective"
    author: Wendy L. Freedman
    url: https://arxiv.org/abs/2106.15656
    license: CC-BY-4.0
    note: Checked the I-band zero points, the colour relation, the NGC 4258 tip magnitude and maser distance, halo fields, dust and metallicity, and the Hubble constant.
  - title: "Astronomy 2e: Further Evolution of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59928/index.cnxml
    license: CC-BY-4.0
    note: Checked the ignition temperature of helium, the mass range of the helium flash and the drop in luminosity after it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A low-mass star on the red giant branch grows steadily brighter, and then stops. Helium ignites in its core, the star rearranges itself within a very short time, and it reappears much fainter. In a galaxy with thousands of such stars nobody sees the event itself, but the consequence is visible at a glance: going up the red giant branch towards brighter stars, the crowd suddenly thins out. That edge is the **tip of the red giant branch**, often shortened to TRGB. Because ignition happens at nearly the same core mass in every old, low-mass star, the edge sits at nearly the same luminosity in every old population. Compare how bright the edge looks with how bright it is, and the distance follows.

## Why the branch ends at a fixed luminosity

On the [red giant branch](../../stellar-astronomy/evolved-stars/red-giant-branch.md) the star has an inert, electron-degenerate helium core of mass $M_c$, surrounded by a thin shell where hydrogen burns. Three facts fix the end point.

First, the core sets the temperature. The gas just outside the core is held against the core's gravity by its own thermal pressure, so its thermal energy per particle is comparable to its gravitational energy: $kT\sim GM_c m_\text{H}/R_c$, where $R_c$ is the core radius and $m_\text{H}$ the mass of a hydrogen atom. A cold degenerate body obeys $R_c\propto M_c^{-1/3}$, as in a [white dwarf](../../astrophysics/compact-objects/white-dwarfs.md). Hence

$$
T\propto\frac{M_c}{R_c}\propto M_c^{4/3}.
$$

The helium made by the shell falls onto the core, $M_c$ grows, and the shell and the core below it become hotter. The total mass of the star does not appear.

Second, helium fusion begins at about $10^8\unit{K}$, and its rate rises so steeply with temperature that ignition acts almost like a switch. A fixed temperature then means a nearly fixed core mass. Detailed models give $0.48$ to $0.50\,M_\odot$ for old stars.

Third, the shell's output depends on the same core. It is a steep function of the temperature and density at the core's edge, so $L$ is a steep function of $M_c$ and barely depends on the envelope above. A fixed core mass therefore gives a nearly fixed luminosity, roughly $2000\,L_\odot$.

In the degenerate core the pressure hardly responds to heating, so the gas does not expand and cool when fusion starts. The burning runs away, which is the **helium flash**. Its energy goes into lifting the degeneracy, not into a visible explosion. Afterwards the core is larger and less dense, the shell is weaker, and the star is *fainter* than at the tip. Stars above about $2\,M_\odot$ ignite helium before their cores become strongly degenerate, and the argument does not apply to them.

How sensitive is the result? In models at fixed composition the luminosity at the tip varies as about $M_c^6$. Going from an age of 9 to 6 billion years changes the core mass from $0.488$ to $0.485\,M_\odot$ in the models of Serenelli and colleagues (2017), that is by $0.6$ percent. The luminosity changes by at most $4$ percent, or $0.04$ magnitudes, and the inferred distance by no more than $2$ percent.

## Why astronomers observe in the I band

Composition matters more than age. With more heavy elements the star's surface is cooler and redder, while its total luminosity at the tip is somewhat higher. In visible light the added absorption by metals wins, and metal-rich giants look fainter at the tip. In the near infrared, beyond a wavelength of about $1\,\mu\mathrm{m}$, the shift of the spectrum wins and they look brighter. In between, around $0.8\,\mu\mathrm{m}$, the two effects nearly cancel. This is where the I filter lies, together with its counterpart F814W on the Hubble Space Telescope.

One published fit to globular clusters gives the absolute magnitude of the tip as

$$
M_I = -3.939-0.194\,(V-I)+0.08\,(V-I)^2 .
$$

At colours $V-I = 1.4$, $1.6$ and $1.8$ this is $-4.054$, $-4.045$ and $-4.029$. A change in colour that reflects a large change in metallicity moves the candle by $0.025$ magnitudes. For redder, more metal-rich giants the edge slopes downwards and a colour correction is needed. The bluer, metal-poor giants are preferred.

## Finding the edge in real data

Stars of an old population are first measured in two filters, to separate red giants from other stars by colour. Then one counts stars per interval of magnitude, the *luminosity function*, and looks for the step.

![Three panels sharing a vertical axis of apparent magnitude, for a simulated galaxy halo. Left: the stars, one in five drawn, with a crowded red giant branch that ends at the dashed line and a sparse sprinkling of asymptotic giants above it. Centre: star counts in bins of 0.05 magnitudes jump at the tip. Right: the Sobel filter, which compares the bins on either side, peaks there.](../../../figures/extragalactic-astronomy/distances-and-scaling-relations/trgb-edge-detection.svg)

The space above the tip is not empty. Stars that have finished core helium burning climb a second time, on the asymptotic giant branch, and pass the tip luminosity. A standard tool is the **Sobel filter**: for each bin, subtract the count on the bright side from the count on the faint side, and divide by the expected random noise. The simulation below is the one in the figure. Its numbers of stars, slope and measurement errors are invented, but realistic.

```python
import numpy as np
rng = np.random.default_rng(1)
tip, slope = 25.35, 0.3                       # true tip; log10 of counts rises 0.3 per mag
u = rng.random(6000)                          # red giants from the tip to 1.5 mag below it
rgb = tip + np.log10(1 + u * (10**(slope * 1.5) - 1)) / slope
agb = rng.uniform(tip - 1, tip + 1.5, 600)    # asymptotic giants, some above the tip
mag = np.concatenate([rgb, agb]) + rng.normal(0, 0.04, 6600)   # measurement errors
counts, edges = np.histogram(mag, bins=np.arange(24.4, 26.6, 0.05))
centres = (edges[1:] + edges[:-1]) / 2
sobel = (counts[2:] - counts[:-2]) / np.sqrt(counts[2:] + counts[:-2])
best = centres[1:-1][np.argmax(sobel)]
print(f"edge found at {best:.3f}, true tip {tip}")
```

```output
edge found at 25.375, true tip 25.35
```

The edge is recovered to within one bin. Real analyses smooth the counts or fit a model of the step, and calibrate the bias with artificial stars added to the images.

**Where to look.** The best fields lie in the outer halo of a galaxy. There the stars are old and metal-poor, there is little dust, and they are far enough apart for their images not to overlap.

## Worked example: the distance to NGC 4258

In the halo of the spiral NGC 4258 the tip has been measured at $m = 25.347\pm0.014\pm0.005$ in F814W, corrected for dust in the Milky Way. (The first error is statistical, the second systematic.) For the absolute magnitude take a value that owes nothing to this galaxy: in the Large Magellanic Cloud, whose distance is known from eclipsing binaries, the tip lies at $M = -4.045\pm0.012\pm0.034$. The [distance modulus](../../astrophysics/observational-foundations/magnitudes.md) is

$$
\mu = m-M = 25.347+4.045 = 29.392 ,
$$

and the distance

$$
d = 10^{(\mu+5)/5}\unit{pc} = 10^{6.8784}\unit{pc} = 7.56\unit{Mpc}.
$$

Adding the four errors in quadrature gives $\sigma_\mu = 0.039$. Since $\ln d = \tfrac{\ln10}5\mu+\text{const}$, the relative error is $\sigma_d/d = 0.461\,\sigma_\mu = 1.8$ percent, or $0.14\unit{Mpc}$.

**The check.** NGC 4258 also has a distance that uses no candle at all. Water masers orbit its central black hole, and their speeds, accelerations and positions on the sky give the geometry of the disc directly: $\mu = 29.397\pm0.032$, or $7.58\unit{Mpc}$. The two results differ by $0.005$ magnitudes, far less than their errors.

## Reach, precision and limits

**Reach.** To see the step one needs stars fainter than the tip, say by a full magnitude. If exposures reach $I = 28$ (a round number for illustration), the tip can be as faint as $27$, so $\mu\le31.05$ and $d\le16\unit{Mpc}$. Cepheids of long period are brighter than the tip and reach further, but they need repeated observations and live in dusty, crowded discs. The tip needs a single epoch and works in any galaxy with old stars, including ellipticals, which normally have no classical Cepheids.

**Few stars.** Suppose there were no asymptotic giants and no errors, and $N$ red giants in the first magnitude below the tip. With counts rising as $10^{0.3m}$, the density of stars at the edge is

$$
\frac{0.3\ln10}{10^{0.3}-1}\,N = 0.69\,N\ \text{per magnitude},
$$

so the brightest giant lies on average about $1/(0.69N)$ below the true tip. For $N = 100$ that is $0.014$ magnitudes; for $N = 10$, as in a faint dwarf galaxy, the exact average is $0.12$, a little less than the estimate because the counts keep rising across so wide a gap. As $N\to\infty$ it vanishes.

**Zero point.** A shared error in $M$ shifts every distance together. Combining four anchors (the Large and Small Magellanic Clouds, Milky Way globular clusters and NGC 4258), a 2021 analysis adopted $M = -4.049\pm0.015\pm0.035$ in F814W. Used to calibrate Type Ia supernovae, it gave a Hubble constant of $69.8\pm0.6\pm1.6\unit{km\,s^{-1}\,Mpc^{-1}}$.

## Common misconceptions

- **"The tip is the brightest star in the galaxy."** Asymptotic giants and young supergiants are brighter. The tip is an edge in the counts of one kind of star.
- **"The flash is what we see."** The flash is hidden in the core. We see the absence of red giants brighter than the ignition point.
- **"Any population will do."** In populations younger than about 4 billion years the core at ignition can be lighter and the tip fainter. A distance based on the standard zero point is then too large.
- **"Dust does not matter in a halo."** Dust in our own Galaxy is still in the way. An uncorrected dimming of $0.1$ magnitudes makes the distance $10^{0.02} = 1.047$ times too large.

## Connections

The method is one of the rungs of the [extragalactic distance ladder](extragalactic-distance-ladder.md). It does the work of Cepheids with old stars instead of young ones, so the two have largely different systematic errors and test each other. Its main use beyond nearby galaxies is to calibrate [Type Ia supernovae](supernovae-as-standard-candles.md), and with them the Hubble constant, whose disputed value is the subject of a later page.
