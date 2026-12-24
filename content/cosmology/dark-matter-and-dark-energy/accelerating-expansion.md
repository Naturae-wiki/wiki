---
id: cosmology/dark-matter-and-dark-energy/accelerating-expansion
title: "Accelerating expansion"
summary: "Observations of distant supernovae and other probes showing that cosmic expansion is speeding up."
prerequisites: []
tags: [cosmology, dark-energy, supernovae, deceleration-parameter, expansion]
aliases: [espansione accelerata dell'universo, accelerazione cosmica, parametro di decelerazione]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: "Accelerating expansion of the universe"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Accelerating_expansion_of_the_universe"
    license: "CC-BY-SA-4.0"
    note: "The two supernova teams, supernovae 10 to 15% farther than expected, condition w < -1/3, evidence from baryon acoustic oscillations, clusters and the age of the universe."
  - title: "Deceleration parameter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Deceleration_parameter"
    license: "CC-BY-SA-4.0"
    note: "Definition and sign convention of q, equation-of-state values for matter, radiation and a cosmological constant, the expectation q = 1/2 before 1998."
  - title: "Dark energy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dark_energy"
    license: "CC-BY-SA-4.0"
    note: "Publications of 1998 and 1999 (42 supernovae), Nobel Prize 2011, energy density of dark energy, DESI 2025 result, cosmological constant problem."
  - title: "Lambda-CDM model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lambda-CDM_model"
    license: "CC-BY-SA-4.0"
    note: "Planck 2018 values of the Hubble constant, the dark energy density parameter and the age of the universe."
  - title: "Type Ia supernova"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Type_Ia_supernova"
    license: "CC-BY-SA-4.0"
    note: "Peak absolute magnitude of about -19.3, origin of the uniform luminosity, light-curve correction, 7% accuracy in relative distance."
  - title: "Globular cluster"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Globular_cluster"
    license: "CC-BY-SA-4.0"
    note: "Ages of the oldest globular clusters, up to about 12.7 billion years."
---

The universe is expanding: the distances between galaxies grow with time. Gravity pulls matter together, so for most of the twentieth century it was widely expected that the expansion must be slowing down, and the main open question was how fast. In 1998 two teams measuring distant exploding stars found the opposite: the expansion is **speeding up**. Galaxies are receding from one another faster now than they were a few billion years ago. This page defines what "accelerating" means precisely, shows why ordinary matter cannot produce it, and works through the supernova measurement that revealed it and the independent observations that confirm it.

## Describing the acceleration

In a homogeneous and isotropic universe (see the [cosmological principle](../homogeneous-universe/cosmological-principle.md)) all distances between galaxies scale with one function of time, the **scale factor** $a(t)$, normalised to $a = 1$ today. The expansion rate is the Hubble parameter $H = \dot a/a$, with present value $H_0$. Light emitted when the scale factor was $a$ reaches us with its wavelength stretched by $1/a$; the **redshift** $z$ is defined by $1 + z = 1/a$, so larger $z$ means further back in time.

The expansion **accelerates** when $\ddot a > 0$. The standard dimensionless measure is the **deceleration parameter**

$$
q = -\frac{\ddot a\, a}{\dot a^2} = -\frac{\ddot a}{a H^2},
$$

with the minus sign chosen, for historical reasons, so that a slowing expansion has $q > 0$. Acceleration means $q < 0$.

Note what this does and does not say about $H$. Differentiating $H = \dot a/a$,

$$
\dot H = \frac{\ddot a}{a} - \frac{\dot a^2}{a^2} = -(1 + q)\,H^2 .
$$

So $H$ still *decreases* with time as long as $q > -1$. Acceleration refers to $\dot a$, the rate at which a given distance grows, and not to $H$.

## Why deceleration was expected

Consider a sphere of radius $r = a(t)\,x$ in a uniform universe of mass density $\rho$, with $x$ fixed. A galaxy on its surface is attracted by the mass inside, $M = \tfrac43\pi r^3\rho$, as if it were at the centre ([shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md)):

$$
\ddot r = -\frac{GM}{r^2} = -\frac{4\pi G}{3}\rho\, r \quad\Longrightarrow\quad \frac{\ddot a}{a} = -\frac{4\pi G}{3}\rho .
$$

With $\rho > 0$ the right-hand side is negative: matter always decelerates the expansion. General relativity gives the same equation with one addition: pressure $p$ also gravitates,

$$
\frac{\ddot a}{a} = -\frac{4\pi G}{3}\left(\rho + \frac{3p}{c^2}\right).
$$

Writing $p = w\rho c^2$, the bracket is $\rho(1 + 3w)$. Slow-moving matter has $w = 0$ and radiation $w = \tfrac13$; both decelerate. **Acceleration requires a component with $w < -\tfrac13$**, a strongly negative pressure. The simplest case is a **cosmological constant** $\Lambda$: an energy density $\rho_\Lambda$ that stays constant as space expands, which has $w = -1$. Whatever fills this role is called **dark energy**.

**The value of $q$.** For matter plus a cosmological constant the acceleration equation reads $\ddot a/a = -\tfrac{4\pi G}{3}(\rho_m - 2\rho_\Lambda)$. Densities are usually quoted as fractions $\Omega = \rho/\rho_c$ of the critical density $\rho_c = 3H^2/(8\pi G)$. Dividing by $H^2$,

$$
q = \frac{\Omega_m}{2} - \Omega_\Lambda .
$$

A universe with matter at the critical density and nothing else has $q = \tfrac12$, the value expected before 1998. With the Planck satellite's $\Omega_\Lambda = 0.6847 \pm 0.0073$ and, for a spatially flat universe, $\Omega_m = 1 - \Omega_\Lambda = 0.3153$,

$$
q_0 = \frac{0.3153}{2} - 0.6847 = -0.53 .
$$

**When the acceleration began.** Matter dilutes as $\rho_m \propto a^{-3} = (1+z)^3$ while $\rho_\Lambda$ stays fixed, so in the past matter dominated and $q$ was positive. The sign changes when $\rho_m = 2\rho_\Lambda$:

$$
(1 + z_t)^3 = \frac{2\,\Omega_\Lambda}{\Omega_m} = \frac{2 \times 0.6847}{0.3153} = 4.34 \quad\Longrightarrow\quad z_t = 0.63 .
$$

Integrating the expansion history numerically with $H_0 = 67.4\unit{km\,s^{-1}\,Mpc^{-1}}$ places this about $6$ billion years ago, when the universe was $7.7$ billion years old. The expansion decelerated for roughly the first half of cosmic history and has accelerated since.

## The supernova measurement

To detect acceleration one compares the expansion rate now with the rate in the past, which means measuring distances to objects whose redshift is known.

**Standard candles.** A source of known luminosity $L$ observed with flux $F$ lies at the **luminosity distance** $d_L$ defined by $F = L/(4\pi d_L^2)$. Type Ia supernovae, thermonuclear explosions of *white dwarfs* that reach a critical mass, serve as such sources: they peak at nearly the same luminosity (absolute magnitude about $-19.3$, billions of times the Sun), bright enough to be seen across billions of light-years. After a correction based on how fast each one fades, they give relative distances to about $7\%$. In the language of *magnitudes*, a difference $\Delta m$ corresponds to a distance ratio $10^{\Delta m/5}$.

**Distance and expansion history.** In a spatially flat universe

$$
d_L(z) = (1+z)\, c \int_0^z \frac{\dd z'}{H(z')} .
$$

Light from a source at redshift $z$ has travelled while the universe expanded by the factor $1+z$. If the expansion was *slower* in the past than a decelerating model would have it (smaller $H(z')$), that growth took longer, the light travelled further, and the source appears fainter. For small $z$ the effect can be written out. From $\dot H = -(1+q)H^2$ and $\dot z = -(1+z)H$ one finds $\dd H/\dd z = (1+q)H/(1+z)$, hence $H(z) \approx H_0[1 + (1+q_0)z]$ and

$$
d_L \approx (1+z)\,\frac{c}{H_0}\left[z - \frac{1+q_0}{2}z^2\right] \approx \frac{cz}{H_0}\left[1 + \frac{1 - q_0}{2}\,z\right].
$$

At first order this is Hubble's law, $d = cz/H_0$; the correction depends on $q_0$, and a more negative $q_0$ gives a larger distance at the same redshift.

![Left: how much fainter (positive) or brighter a standard candle appears than in an empty universe, for a flat model with a cosmological constant (solid), a low-density model without it (dashed) and a critical-density matter model (dotted). Right: the deceleration parameter of the model with a cosmological constant, which changes sign at $z = 0.63$.](../../../figures/cosmology/dark-matter-and-dark-energy/supernova-hubble-diagram.svg)

**Worked example.** Take a supernova at $z = 0.5$ and $H_0 = 67.4\unit{km\,s^{-1}\,Mpc^{-1}}$, so that $c/H_0 = 4448\unit{Mpc}$. Numerical integration gives:

| Model | $d_L$ in units of $c/H_0$ | $d_L$ (Mpc) |
|---|---|---|
| matter only, $\Omega_m = 1$ | $0.551$ | $2449$ |
| matter only, $\Omega_m = 0.3$ (open) | $0.599$ | $2664$ |
| $\Omega_m = 0.315$, $\Omega_\Lambda = 0.685$ | $0.658$ | $2927$ |

In the accelerating model the supernova is $2927/2664 = 1.10$ times farther than in the low-density model without $\Lambda$, and so $1.10^2 = 1.21$ times fainter, or $5\log_{10}1.10 = 0.20$ magnitudes. Against the $\Omega_m = 1$ model the factor is $1.20$ in distance and $0.39$ magnitudes. With each supernova good to about $7\%$ in distance, a few dozen are enough to tell the models apart.

**The result.** This is what was found. The High-Z Supernova Search Team (Riess and collaborators, 1998) and the Supernova Cosmology Project (Perlmutter and collaborators, 1999, with 42 distant supernovae) both measured distant supernovae that were $10$ to $15\%$ farther than expected in a low-density universe without a cosmological constant. Saul Perlmutter, Brian Schmidt and Adam Riess received the 2011 Nobel Prize in Physics for the discovery.

**Check of the approximation.** At $z = 0.1$ the formula gives $d_L H_0/c = 0.1\,[1 + (1.527/2)(0.1)] = 0.1076$ for $q_0 = -0.527$, against $0.1074$ from the integral; for $q_0 = \tfrac12$ it gives $0.1025$ against $0.1024$. At $z = 0.5$ the expansion in $z$ is no longer accurate and the integral must be used.

## Independent confirmations

Supernovae alone could be misleading if distant ones were intrinsically dimmer or hidden by dust. The conclusion rests on agreement with other methods.

- **The model's own signature.** As the left panel of the figure shows, the excess faintness peaks near $z \approx 0.5$ and then shrinks, because at higher redshift the universe was decelerating. Dust or a steady drift in supernova luminosity would instead grow with distance.
- **A standard ruler.** Sound waves in the early universe left a preferred separation between galaxies, visible as a peak in their clustering, whose physical size is known from the cosmic microwave background. Measuring its apparent size at different redshifts gives distances that match the accelerating model.
- **The energy budget.** The microwave background shows that space is close to flat, which requires the total density to equal the critical one, while galaxy clusters and other measures find matter adding up to only about $30\%$ of it. The missing $70\%$ must be something that does not clump.
- **The age of the universe.** A matter-only critical universe has age $\tfrac23 H_0^{-1}$. With $H_0^{-1} = 14.5$ billion years this is $9.7$ billion years, younger than the oldest globular clusters (about $12.7$ billion years). Acceleration means slower expansion in the past and so more elapsed time: integrating the model with $\Omega_\Lambda = 0.6847$ gives $13.8$ billion years, in agreement with the Planck value $13.787 \pm 0.020$.

## Common mistakes and limits

- **"The Hubble parameter is increasing."** No: $q_0 = -0.53 > -1$, so $H$ is still falling. With a cosmological constant it tends to the constant $H_0\sqrt{\Omega_\Lambda} \approx 56\unit{km\,s^{-1}\,Mpc^{-1}}$, and distances then grow exponentially.
- **"The expansion has always accelerated."** It decelerated until $z \approx 0.6$.
- **"Acceleration stretches galaxies, the Solar System or atoms."** Bound systems do not take part in the expansion. The density of dark energy, about $6\times10^{-27}\unit{kg/m^3}$, is negligible against the density of any such system.
- **"Dark energy is dark matter."** Dark matter clumps and decelerates the expansion like any matter ($w = 0$); see *evidence for dark matter*.
- **"We know what causes it."** Observations establish the acceleration and are consistent with a cosmological constant, $w = -1$, to about ten per cent. Its physical origin is unknown: simple estimates of the energy of empty space from quantum field theory exceed the observed value by about $120$ orders of magnitude. In 2025 the DESI galaxy survey, combined with other data, reported hints at $2.8$ to $4.2\sigma$ that dark energy may be weakening with time; this is not yet established.
- **Limit of the Newtonian derivation.** It gives the correct equation for pressureless matter, but the pressure term, which is the whole point here, comes only from general relativity.

## Connections

The scale factor and Hubble's law come from the [cosmological principle](../homogeneous-universe/cosmological-principle.md); the equations for $a(t)$ used here are derived properly from the *FLRW metric*. *Dark energy and the cosmological constant* builds on this page: it takes the observed acceleration as given and asks what kind of energy has $w \approx -1$. The other unseen component of the universe is treated in *evidence for dark matter*.
