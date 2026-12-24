---
id: astrophysics/high-energy-astrophysics/gamma-ray-bursts
title: Gamma-ray bursts
summary: Brief, extremely energetic flashes of gamma rays from stellar collapse or compact object mergers.
prerequisites: []
tags: [astrophysics, gamma-rays, relativistic-jets, black-holes, neutron-star-mergers, afterglow]
aliases: [lampi gamma, lampi di raggi gamma]
references:
  - title: Gamma-ray burst
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gamma-ray_burst
    license: CC-BY-SA-4.0
    note: Checked the history (1967, 1973, BATSE, 970228, 970508 at z = 0.835, 980425), the two classes and their durations, jet angles of 2 to 20 degrees, typical energy of 3e44 J and rates.
  - title: GW170817
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/GW170817
    license: CC-BY-SA-4.0
    note: Checked the delay of 1.74 s, the distance of about 130 million light-years, the off-axis angle (given as about 30 degrees), the bounds on the speed of gravity, the X-ray and radio afterglow times.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

About once a day, somewhere in the sky, a point that showed nothing before outshines every other source of gamma rays. A fraction of a second or a few minutes later it is gone. These **gamma-ray bursts** (GRBs) come from galaxies billions of light-years away, and in seconds each releases about as much energy as the Sun will emit in its whole life. The picture that explains them has three parts: a stellar-mass black hole or neutron star being born, a narrow jet leaving it at almost the speed of light, and light made far out in the jet, compressed in time and boosted in energy by relativity.

## How we know what they are

The Vela satellites, built to watch for nuclear tests, recorded the first bursts in 1967; the discovery was published in 1973. For two decades nobody knew their distance. From 1991 the BATSE instrument showed that they arrive evenly from all directions, with no preference for the plane of the Milky Way, which pointed to sources far outside it. The proof came in 1997. A fading X-ray and visible glow was found after GRB 970228, and a few months later the light of GRB 970508 gave a redshift of $0.835$, a distance of billions of light-years. (The names are dates: year, month, day.)

The durations fall into two groups, divided at about 2 seconds:

- **Long bursts**, about 70 percent of those detected, last typically 30 seconds. They occur in star-forming regions, and some are accompanied by a supernova: GRB 980425 coincided with SN 1998bw. They mark the collapse of the core of a massive, rapidly rotating star (the *collapsar* model).
- **Short bursts** last typically $0.3$ seconds. On 17 August 2017, GRB 170817A arrived $1.7$ seconds after the gravitational waves of two merging neutron stars, confirming the origin that had been proposed for this class.

The times fit the sources. In a star, matter keeps falling onto the black hole for as long as free fall takes, $\sqrt{3\pi/32G\rho}$; layers of mean density $\rho = 10^7\unit{kg/m^3}$ need $21\unit s$. The debris of a merger is already close to the black hole and is swallowed much faster.

## Why the source must move at almost the speed of light

Many bursts flicker within $\delta t\sim10\unit{ms}$. A source at rest cannot change its brightness faster than light crosses it, so its size would be at most $R\sim c\,\delta t = 3\times10^6\unit m$. This leads to a contradiction, the **compactness problem**.

Two photons with enough energy can turn into an electron and a positron. Suppose that a pulse carries $E = 10^{45}\unit J$ (as if emitted equally in all directions) in photons of energy about $m_ec^2 = 8.2\times10^{-14}\unit J$, or $511\unit{keV}$. There are $N = E/m_ec^2 = 1.2\times10^{58}$ of them. Photons near this energy collide with a cross-section of the order of the Thomson value, $\sigma_T = 6.65\times10^{-29}\unit{m^2}$, so a photon leaving the region meets an optical depth

$$
\tau\sim\frac{\sigma_TN}{4\pi R^2}\approx 7\times10^{15}.
$$

No gamma ray would get out. The radiation would turn into a hot soup of pairs and emerge as a thermal spectrum with few photons above $511\unit{keV}$. Real bursts show the opposite: broad spectra that extend far above that energy.

Now let the source move towards us with speed $\beta c$ and [Lorentz factor](../../relativity/special-relativity/postulates-of-special-relativity.md) $\Gamma = (1-\beta^2)^{-1/2}\gg1$. Two things change.

1. **The size limit relaxes.** A shell that shines out to a radius $R$ runs just behind its own light. Light from the start and from radius $R$ arrives separated by $R/\beta c-R/c\approx R/2\Gamma^2c$, because $1-\beta\approx1/2\Gamma^2$. So $R\sim2\Gamma^2c\,\delta t$, and $1/R^2$ falls by $\Gamma^4$.
2. **The photons are softer than they look.** In the frame of the jet each has less energy by a factor of about $\Gamma$. To make a pair with a photon of observed energy $\epsilon$, the partner now needs an observed energy above $\Gamma^2(m_ec^2)^2/\epsilon$, larger than before by $\Gamma^2$. If the number of photons above energy $E$ falls as $E^{-(b-1)}$, the number of partners falls by $\Gamma^{2(b-1)}$.

Together, $\tau\propto\Gamma^{-4-2(b-1)} = \Gamma^{-(2b+2)}$. With the typical slope $b\approx2.2$, transparency requires

$$
\Gamma\gtrsim(7\times10^{15})^{1/6.4}\approx300 .
$$

Numerical factors have been dropped, but the high power makes the answer robust: for $b$ between 2 and 2.5 it stays between 440 and 180. GRB jets have Lorentz factors of a few hundred, a speed within a few parts in a million of that of light.

## From jet to gamma rays to afterglow

![Left: a jet leaving a newborn black hole, with distances on a logarithmic scale. Gamma rays come from a little below 10¹² m, where parts of the jet collide; the afterglow starts a little below 10¹⁵ m, where the jet has swept up enough gas to slow down. Right: Lorentz factor of the blast wave against the observer's time. It coasts, then falls as the −3/8 power of time. When it drops to 1/θ, here for a jet of half-angle 10 degrees, the light curve steepens](../../../figures/astrophysics/high-energy-astrophysics/gamma-ray-burst-jet-and-slowing.svg)

**Prompt emission.** With $\Gamma = 300$ and $\delta t = 10\unit{ms}$, $R\sim2\Gamma^2c\,\delta t = 5\times10^{11}\unit m$, a few times the distance from the Earth to the Sun. A leading explanation is that the engine is unsteady, so faster parts of the jet catch slower ones and collide (*internal shocks*); how the gamma rays are actually made is still debated.

**Afterglow.** Further out the jet sweeps up surrounding gas, with $n$ protons (mass $m_p$) per unit volume. In the frame of the shock each proton arrives with energy $\Gamma m_pc^2$, and seen from outside the heated gas has energy larger by a further $\Gamma$. Energy conservation reads

$$
E_\text{iso}\approx\frac{4\pi}{3}R^3\,n\,m_pc^2\,\Gamma^2 ,
$$

where $E_\text{iso}$ is the energy the burst would have if it were the same in every direction. The jet starts to slow when this equation is first satisfied with its initial $\Gamma$. For $E_\text{iso} = 10^{46}\unit J$, $n = 10^6\unit{m^{-3}}$ and $\Gamma = 300$, $R = 5.6\times10^{14}\unit m$. The swept mass is then only $1/\Gamma$ of the jet's mass.

Beyond that radius $\Gamma\propto R^{-3/2}$. The observer's time obeys $\dd t = \dd R/2\Gamma^2c$; since $1/\Gamma^2\propto R^3$, integration gives $t = R/8\Gamma^2c$. Substituting $R = 8\Gamma^2ct$ into the energy equation,

$$
\Gamma(t) = \left(\frac{3E_\text{iso}}{2048\,\pi\,n\,m_pc^5\,t^3}\right)^{1/8} .
$$

With the numbers above, $\Gamma = 76$ after $100\unit s$, $20$ after an hour and $6$ after a day. As the shock slows, the *synchrotron* light of its electrons shifts from X-rays to visible light to radio, which is why the afterglow is seen for days in one band and for months in another.

**Dimensional check.** $E/(n\,m_pc^5t^3)$ has units $\mathrm{J/(m^{-3}\cdot J\cdot m^3\,s^{-3}\cdot s^3)}$, since $m_pc^2$ is an energy and $c^3t^3$ a volume: a pure number, as $\Gamma$ must be.

## Worked example: the true energy

Light from matter moving with Lorentz factor $\Gamma$ is concentrated in a cone of half-angle about $1/\Gamma$. Early on we see only a small patch of the jet and cannot tell that it has edges. When $1/\Gamma$ grows to the half-angle $\theta$ of the jet, the missing light beyond the edge is noticed, and the afterglow fades faster: the **jet break**.

If the break comes at $t = 1.0\times10^5\unit s$ ($1.15$ days), the formula gives $\Gamma = 5.7$, so $\theta\approx1/5.7 = 0.175\unit{rad} = 10^\circ$. Two opposite jets of half-angle $\theta$ cover a fraction $1-\cos\theta = 0.015$ of the sky, so the true energy is

$$
E = (1-\cos\theta)\,E_\text{iso} = 0.015\times10^{46}\unit J = 1.5\times10^{44}\unit J .
$$

Over $10^{10}$ years the Sun emits $1.2\times10^{44}\unit J$. A tenth of a solar mass falling into a black hole, with one percent of its rest energy going into the jets, supplies $1.8\times10^{44}\unit J$. The energy is extreme but not impossible. The same factor says that for every burst we see, about $1/0.015\approx66$ others point elsewhere.

**A test of gravity.** Light and gravitational waves from the 2017 merger travelled 130 million years, $4.1\times10^{15}\unit s$, and arrived $1.7\unit s$ apart. If they left together, their speeds differ by only $4\times10^{-16}$ of $c$. Allowing for an unknown delay at the source, the published bounds are $-3\times10^{-15}$ and $+7\times10^{-16}$.

## Common mistakes and limits

- **Taking $E_\text{iso}$ as the energy released.** It ignores beaming and can be a hundred times too large.
- **Reading $c\,\delta t$ as the size of the emitting region.** That holds only for a source at rest; here it is wrong by $2\Gamma^2\sim10^5$.
- **Thinking the light comes from the black hole.** It is made in the jet, tens of millions of black-hole radii away.
- **Treating 2 seconds as a law.** The two groups overlap, and duration alone does not prove the origin of a given burst.
- **Expecting precision from the model.** It assumes uniform gas, a sharp-edged jet and no energy lost by radiation. GRB 170817A, seen some 20 to 30 degrees off its axis, was faint, and its X-ray and radio afterglow appeared only after 9 and 16 days, as the slowing jet widened its beam.

## Connections

The page relies on time and light travel in [special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md). The afterglow is explained by *synchrotron emission in astrophysics*, and pair creation by photons is a relative of the processes in [radiative transfer](../radiative-processes/radiative-transfer.md) that make a source thick or thin. The engines belong to *stellar black holes*, *neutron stars* and *supernovae*. Relativistic jets on a far larger scale appear in *active galactic nuclei*, and the merger signal in *gravitational waves*. *Astrophysical neutrinos* are expected from such jets if they accelerate protons.
