---
id: astrophysics/stars/stellar-atmospheres
title: Stellar atmospheres
summary: The outer layers of a star where radiation escapes, shaping its observed spectrum and absorption lines.
prerequisites:
  - astrophysics/stars/stellar-structure
tags: [stars, radiation, photosphere, limb-darkening, absorption-lines, spectra]
aliases: [atmosfere stellari, fotosfera, oscuramento al bordo]
references:
  - title: Limb darkening
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Limb_darkening
    license: CC-BY-SA-4.0
    note: Checked the mechanism and the solar values at 550 nm compared with the model, an edge intensity of 30% and a mean of 80.5% of the central one.
  - title: Grey atmosphere
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Grey_atmosphere
    license: CC-BY-SA-4.0
    note: Checked the assumptions of the grey model, the Eddington approximation and its weakness near the surface, and that the source function is linear in optical depth.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A star has no solid surface, yet the Sun shows a sharp round edge. The edge is not where the gas stops but where it stops being opaque. Deep down, light is absorbed almost as soon as it is emitted; far up, the gas is so thin that light flies away. Between the two lies a shallow layer from which most photons make their last start, and this layer, the **stellar atmosphere**, is all we ever see. Its visible part is called the **photosphere**. Although it holds a negligible part of the star's mass, it stamps the spectrum with everything we can read from afar: temperature, gravity and composition.

## How deep is the layer we see?

The **optical depth** $\tau$ counts absorption lengths downwards from outside. With opacity $\kappa$ (absorbing area per unit mass, $\mathrm{m^2/kg}$) and density $\rho$, $\dd\tau = -\kappa\rho\,\dd z$, where the height $z$ increases outwards. Light starting at $\tau$ escapes vertically with probability $e^{-\tau}$, so we see down to about $\tau\approx1$.

The layer is thin, so the gravity $g = GM/R^2$ is constant across it. The hydrostatic equation of [stellar structure](stellar-structure.md) reads $\dd P/\dd z = -\rho g$. With an ideal gas at nearly constant temperature, $\rho = \mu m_\text{u}P/k_BT$, where $\mu$ is the mean particle mass in atomic mass units $m_\text{u}$. This integrates to $P\propto e^{-z/H}$ with **scale height**

$$
H = \frac{k_BT}{\mu m_\text{u}g}.
$$

For the Sun, $g = 274\unit{m/s^2}$, $T = 5772\unit K$ and $\mu\approx1.3$ (mostly neutral hydrogen, with helium) give $H = 1.3\times10^5\unit m$, or $135\unit{km}$. That is $2\times10^{-4}$ of the radius, an angle of $0.19$ arcseconds from the Earth. The gas goes from opaque to transparent within a few scale heights, which is why the edge looks sharp.

Dividing the hydrostatic equation by $\dd\tau/\dd z = -\kappa\rho$ gives $\dd P/\dd\tau = g/\kappa$. For constant $\kappa$ the pressure at optical depth $\tau$ is $P = g\tau/\kappa$: a giant star, with low $g$, has a photosphere of much lower pressure than a dwarf of the same temperature.

## The temperature profile

Take a flat (**plane-parallel**) atmosphere whose opacity is the same at all frequencies, a **grey** atmosphere, and add up the radiation over frequency. A ray leaving at angle $\theta$ to the vertical, with $\mu=\cos\theta$ from now on, crosses optical depth $\dd\tau/\mu$, so the equation of [radiative transfer](../radiative-processes/radiative-transfer.md) becomes

$$
\mu\frac{\dd I}{\dd\tau} = I - S ,
$$

with $I$ the intensity and $S$ the source function. Define three averages over direction: $J = \frac12\int_{-1}^1I\,\dd\mu$, $\mathcal H = \frac12\int_{-1}^1\mu I\,\dd\mu$ and $K = \frac12\int_{-1}^1\mu^2I\,\dd\mu$. The first is the mean intensity; the second is the flux divided by $4\pi$.

Averaging the equation gives $\dd\mathcal H/\dd\tau = J - S$. No energy is created in the atmosphere, and we assume that radiation alone carries it (**radiative equilibrium**), so the flux is constant and $S = J$. Multiplying by $\mu$ first and then averaging gives $\dd K/\dd\tau = \mathcal H$, hence $K = \mathcal H\tau + \text{constant}$.

One relation is missing. The **Eddington approximation** takes $K = J/3$, exact when $I$ is the same in all directions, as it nearly is deep down. Then $J = 3\mathcal H\tau + J(0)$. At the surface nothing comes in from above; if the outgoing intensity $I_0$ is taken as uniform over the outward half, $J(0) = I_0/2$ and $\mathcal H = I_0/4$, so $J(0) = 2\mathcal H$. Therefore

$$
S = J = 3\mathcal H\left(\tau+\tfrac23\right).
$$

In local thermodynamic equilibrium the frequency-integrated source function is $S = \sigma T^4/\pi$, with $\sigma$ the Stefan–Boltzmann constant, and the flux defines the **effective temperature**: $4\pi\mathcal H = \sigma T_\text{eff}^4$. Substituting,

$$
T^4 = \tfrac34\,T_\text{eff}^4\left(\tau+\tfrac23\right).
$$

So the effective temperature is the true temperature at $\tau = \tfrac23$: that depth is the best single answer to "where is the surface?". In the Sun, with $T_\text{eff} = 5772\unit K$, the formula gives $4854\unit K$ at the top, $6103\unit K$ at $\tau = 1$ and $9707\unit K$ at $\tau = 10$.

## Limb darkening: a direct test

Light leaving at angle $\theta$ is the sum of the emission at each depth, weakened along the slant path:

$$
I(0,\mu) = \int_0^\infty S(t)\,e^{-t/\mu}\,\frac{\dd t}\mu .
$$

With $S = 3\mathcal H(t+\frac23)$ and $\int_0^\infty t\,e^{-t/\mu}\dd t/\mu = \mu$, this is $3\mathcal H(\mu+\frac23)$: we see the source function at $\tau = \mu$. Relative to the centre of the disc ($\mu = 1$),

$$
\frac{I(\mu)}{I(1)} = \frac{2+3\mu}{5}.
$$

At the edge, or limb, $\mu = 0$ and the brightness is $40$ percent of the central value. Near the limb we look obliquely, our view reaches one absorption length at a smaller depth, and there the gas is cooler. A disc with no temperature gradient would look uniform, so limb darkening is direct evidence that temperature rises inwards.

![Left: brightness across the disc of a grey atmosphere at 5772 K. Summed over wavelength (dashed) it falls to 0.40 of the centre at the edge; at 550 nm (solid), where the Planck function is more sensitive to temperature, it falls to 0.34. Right: computed fraction of hydrogen atoms in the level n = 2, which absorb the visible Balmer lines. It peaks near 9900 K (dotted line), and in the Sun it is only about 5 in a billion](../../../figures/astrophysics/stars/limb-darkening-and-balmer-strength.svg)

Putting the profile $T(\tau)$ into the Planck function at $550\unit{nm}$ gives an edge at 34 percent of the centre, and a disc whose average is 79 percent. The Sun shows about 30 and 80 percent. For a model with a single input, $T_\text{eff}$, the agreement is remarkable.

## Absorption lines

At the frequency of an atomic transition the opacity is much larger than in the neighbouring continuum, so $\tau = 1$ is reached higher up, where the gas is cooler and the source function smaller. The line is dark not because light is missing but because it comes from a cooler layer.

**Example.** At $500\unit{nm}$ let the line opacity be $10$ times that of the continuum at all depths. The line's optical depth is 1 where the continuum's is $0.1$, and there the profile gives $T = 5026\unit K$ instead of $6103\unit K$. The ratio of the Planck functions is $0.36$ (the full integral gives $0.37$), so the line centre keeps a little over a third of the continuum brightness. Raising the opacity ratio to $10^4$ lowers it only to $0.30$, because the temperature levels off at the top. Lines **saturate**: a hundred times more atoms do not make a hundred times more darkness.

**Why hydrogen lines peak in stars near $10\,000\unit K$.** The visible Balmer lines are absorbed by atoms already in the level $n = 2$, which lies $10.2\unit{eV}$ above the ground level. In equilibrium the ratio is $n_2/n_1 = 4e^{-10.2\unit{eV}/k_BT}$, where 4 is the ratio of the numbers of states: only $5\times10^{-9}$ at $5772\unit K$. Heating raises it, but also ionizes the gas. The Saha equation gives the ratio of ions to atoms,

$$
\frac{n_\text{ion}}{n_\text{atom}} = \frac{1}{n_e}\left(\frac{2\pi m_ek_BT}{h^2}\right)^{3/2}e^{-13.6\unit{eV}/k_BT},
$$

with $n_e$ the electron density and $m_e$ the electron mass. For an electron pressure $n_ek_BT = 20\unit{Pa}$ it is $0.006$ at $7500\unit K$, $2.3$ at $10\,000\unit K$ and $51$ at $12\,000\unit K$. The product of the two effects, in the figure, peaks near $9900\unit K$. So a star with weak hydrogen lines may be cool or very hot; it need not be poor in hydrogen. Spectral types order stars by temperature mainly because of this mechanism, at work in every element.

## Checks, mistakes and limits

- **Dimensions.** $k_BT/\mu m_\text{u}g$ is $\mathrm{J/(kg\,m\,s^{-2})} = \mathrm m$. $\tau$, $\mu$ and $I(\mu)/I(1)$ are pure numbers.
- **Deep limit.** For $\tau\gg1$, $\sigma T^4\approx\frac34\sigma T_\text{eff}^4\,\tau$. Differentiating gives $\sigma T_\text{eff}^4 = \frac43\,\dd(\sigma T^4)/\dd\tau$, the radiative diffusion law of the stellar interior.
- **Do not call $T_\text{eff}$ "the" surface temperature.** The light mixes layers that differ by over a thousand kelvins.
- **Strong line does not mean abundant element.** Excitation and ionization come first; the abundance can be deduced only once temperature and pressure are known.
- **Real gases are not grey.** Opacity varies with frequency, convection stirs the lower photosphere, and above it the Sun's chromosphere and corona are *hotter*, heated by means other than this radiation. The model says nothing about them.
- **Very extended stars** break the plane-parallel assumption: it needs $H\ll R$.

## Connections

The atmosphere supplies the outer boundary of [stellar structure](stellar-structure.md) and is the simplest full application of [radiative transfer](../radiative-processes/radiative-transfer.md). Comparing computed atmospheres with spectra gives $T_\text{eff}$, the horizontal axis of the *Hertzsprung–Russell diagram*, and the gravity, which separates giants from dwarfs. *Astronomical spectroscopy* uses the same lines to measure composition and motion.
