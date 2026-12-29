---
id: solar-physics/solar-activity-and-heliosphere/solar-energetic-particles
title: Solar energetic particles
summary: Protons and ions accelerated by flares and CME-driven shocks, impulsive and gradual events, and their arrival at Earth.
prerequisites: [solar-physics/solar-activity-and-heliosphere/coronal-mass-ejections]
tags: [solar-physics, energetic-particles, shock-acceleration, space-weather, heliosphere]
aliases: [particelle energetiche solari, eventi protonici solari]
references:
  - title: "Large gradual solar energetic particle events"
    author: M. Desai, J. Giacalone
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7175685/
    license: CC-BY-4.0
    note: Checked the two classes and their table, longitude effects, seed particles, energy budget, streaming limit, storm particles, ground level events and release times.
  - title: "Solar Energetic Particle Events and Radio Bursts"
    author: N. Gopalswamy
    url: https://arxiv.org/abs/2410.08690
    license: CC-BY-4.0
    note: Checked the 1942 discovery, the 10 pfu threshold and S scale, solar panel damage, the link with type II bursts and the association rates by hemisphere.
  - title: "Element Abundances and the Physics of Solar Energetic Particles"
    author: D. V. Reames
    url: https://arxiv.org/abs/2401.04208
    license: CC-BY-4.0
    note: Checked helium-3 enrichment by waves resonant at its gyrofrequency, set by its isolated charge-to-mass ratio, and the separate enhancement of heavy ions.
  - title: "Helium-3 Enrichment in Gradual Solar Energetic Particle Events: Evidence for Jet-Supplied Seed Population"
    author: R. Bucik, S. T. Hart, M. A. Dayeh, M. I. Desai et al.
    url: https://arxiv.org/abs/2510.17134
    license: CC-BY-4.0
    note: Checked that helium-3 in large events can come from remnant flare particles or from jets in the same eruption.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some minutes to hours after a large eruption, detectors in space begin to count fast protons. The fastest come first and slower ones follow, and the flux may stay high for days. These **solar energetic particles** (SEPs) are a tiny part of the matter thrown out by the Sun, but each carries from tens of keV to, rarely, several GeV or more, against about $1\unit{keV}$ for a proton of the solar wind. Two questions organise the subject: what accelerates them, and how do they find their way to us? The short answers are *flares and shocks*, and *along the magnetic field*.

## Two kinds of events

Ground instruments built for cosmic rays first recorded such particles in 1942. Since flares were the visible sign of activity, flares were long held to be the source of all of them. By the 1990s composition, duration and radio data had separated two classes.

| Property | Impulsive | Gradual |
|---|---|---|
| Accelerator | reconnection in flares and jets | shock driven by a fast CME |
| Duration | hours | days |
| Range of solar longitude reached | below about $30^\circ$ | $100^\circ$ to $200^\circ$ |
| $\mathrm{^3He/^4He}$ | about 1 | about $4\times10^{-4}$ |
| Fe/O | about 1 | about 0.1 |
| Typical charge of iron ions | $+20$ | $+14$ |
| Radio bursts | type III | type II |
| Events per year | about 1000 | about 10 |

The table shows typical values from the classic scheme, not strict limits. The most striking line is helium-3, a rare isotope that impulsive events enrich by factors of thousands. Its charge-to-mass ratio differs from that of other abundant ions, so waves of a suitable frequency can resonate with it and leave the rest nearly alone, which is the usual explanation. The enrichment in heavy ions such as iron seems to need a second process. Highly charged iron points to a source hot or dense enough to strip electrons, low in the corona.

The gradual events are the dangerous ones. They follow fast, wide [coronal mass ejections](coronal-mass-ejections.md), which spend on average some 5 to 10 percent of their kinetic energy on particles. Real events are often mixed: many large ones contain some helium-3, probably because the shock re-accelerates *seed particles* left over from earlier flares or supplied by jets in the same eruption. How much a flare adds directly to a large event is still debated.

## How a shock accelerates protons

Work in the frame of the shock. Plasma flows in at speed $u_1$ and out, compressed, at $u_2 = u_1/r$, where $r$ is the compression ratio. Magnetic irregularities on both sides scatter fast ions without changing their energy in the local plasma frame. An ion of speed $w\gg u_1$ thus crosses the shock many times.

Each side sees the other approaching at $\Delta u = u_1-u_2$. An ion crossing at angle $\theta$ to the shock normal has, in the new plasma frame, a momentum larger by the fraction $(\Delta u/w)\cos\theta$. The number crossing at each angle is itself proportional to $\cos\theta$, so the average of $\cos\theta$ over crossings is $\int_0^1\mu^2\dd\mu\big/\int_0^1\mu\,\dd\mu = \tfrac23$. A round trip has two crossings, hence

$$
\frac{\Delta p}{p} = \frac43\,\frac{\Delta u}{w}.
$$

Downstream the flow carries ions away. For an isotropic population of density $n$ the rate of crossing is $nw/4$ per unit area and the rate of loss is $nu_2$, so the chance of escape per round trip is $4u_2/w$. The number $N$ of ions reaching at least $p$ then obeys

$$
\frac{\dd\ln N}{\dd\ln p} = -\frac{4u_2/w}{4\Delta u/3w} = -\frac{3}{r-1}.
$$

The result is a power law fixed by $r$ alone, the same as in the theory of [galactic cosmic rays](../../astrophysics/high-energy-astrophysics/cosmic-rays.md). For non-relativistic ions the measured intensity per unit energy is $j\propto|\dd N/\dd p|$, because $\dd E = w\,\dd p$ and intensity is density times speed. With $E\propto p^2$ this gives $j\propto E^{-\gamma}$ with $\gamma = (r+2)/[2(r-1)]$: $\gamma = 1$ for the strongest shock in a monatomic gas, $r = 4$, and $1.25$ for $r = 3$. As $r\to1$, $\gamma\to\infty$: no shock, no acceleration.

**How many crossings?** Take $u_1 = 1500\unit{km/s}$ and $r = 3$, so $\Delta u = 1000\unit{km/s}$. Since $\Delta p/p = \Delta w/w$, each round trip adds a fixed speed $\tfrac43\Delta u = 1330\unit{km/s}$. A proton of $50\unit{keV}$ has $w = 3090\unit{km/s}$ and one of $10\unit{MeV}$ has $43\,400\unit{km/s}$. The journey takes $(43\,400-3090)/1330\approx30$ round trips, a rough count, since $w\gg u_1$ hardly holds at the start. The time depends on how quickly the ion is scattered back. The streaming protons help here: they excite Alfvén waves ahead of the shock, which trap those that follow.

Real spectra steepen at high energy, because the shock has limited size and time and the fastest ions escape. At shocks passing Earth the measured slopes often disagree with the simple formula, and about 40 percent of the shocks in one large survey showed no increase in particles above $50\unit{keV}$.

## The magnetic road to Earth

A $10\unit{MeV}$ proton in a field of $5\unit{nT}$ has a gyration radius of $9\times10^{7}\unit m$, only $0.0006\unit{au}$. It therefore follows the [Parker spiral](parker-spiral-and-heliospheric-current-sheet.md). In a wind of $400\unit{km/s}$ the line through Earth is $1.17\unit{au}$ long and starts about $60^\circ$ west of the centre of the solar disc. An impulsive event, a narrow source, is normally seen at Earth only if it occurs in that well-connected western region.

![Computed geometry and arrival times. (a) The field line that reaches Earth in a 400 km/s wind crosses the shock of an ejection launched 40 degrees west of the centre of the disc. (b) First protons to arrive if all are released together and travel 1.17 au without scattering: the delay is proportional to the inverse of the speed.](../../../figures/solar-physics/solar-activity-and-heliosphere/sep-connection-and-dispersion.svg)

A CME shock is broad and moves, so the point where it meets our field line shifts, and with it the time profile. For an eruption in the west, Earth is connected early to the strong nose of the shock: the intensity rises steeply and then decays. For an eruption near the centre, the maximum often comes when the shock itself passes, two to four days after the launch. Particles accelerated locally at that moment are called **energetic storm particles**. For an eastern eruption the rise is slow, and the peak comes after the shock.

## Worked example: when were the particles released?

If particles of all energies start at time $t_0$ and move along a path $L$ without scattering, those of speed $\beta c$ arrive at

$$
t = t_0+\frac{L}{c}\,\frac1\beta .
$$

A plot of onset time against $1/\beta$ is a straight line, whose slope gives $L$ and whose intercept gives $t_0$. Suppose (invented data) that protons of $100\unit{MeV}$ first appear at 10:43 and those of $10\unit{MeV}$ at 11:28. From $\gamma_\text{L} = 1+E/(938.3\unit{MeV})$ and $\beta = \sqrt{1-1/\gamma_\text{L}^2}$, the values of $\beta$ are $0.428$ and $0.145$, and those of $1/\beta$ are $2.335$ and $6.904$. Hence

$$
\frac Lc = \frac{45\unit{min}}{6.904-2.335} = 9.85\unit{min}.
$$

Light needs $8.32\unit{min}$ for one astronomical unit, so $L = 1.18\unit{au}$, close to the spiral length. The release was $2.335\times9.85 = 23.0\unit{min}$ before 10:43, at 10:20.

To compare this with a flare, remember that its light takes $8.3$ minutes too. A type II radio burst *recorded* at 10:20 was emitted at 10:12, so in this example the shock existed eight minutes before the protons left. Delays of this sign are found in large events that reach GeV energies, one of the arguments for shock acceleration there.

The method assumes the first particles were not scattered. Scattering, or a high background that hides the first arrivals, delays the apparent onset, more at some energies than at others, and shifts both results.

## Size, hazard and warning

Events are ranked by the flux of protons above $10\unit{MeV}$ in *particle flux units*, $1\unit{pfu} = 1$ proton per $\mathrm{cm^2\,s\,sr}$. A large event exceeds $10\unit{pfu}$, and the NOAA scale runs in steps of ten from S1 at $10$ to S5 at $10^5\unit{pfu}$. CMEs of similar speed can yield peak fluxes that differ by three to four orders of magnitude, which makes prediction hard. There is also a ceiling of sorts: waves excited by the escaping protons hold back those that follow, so early in an event the intensity at a few MeV tends towards a *streaming limit*. It can be exceeded when the shock itself arrives.

A few events contain enough protons of GeV energy to start showers in the atmosphere that are detected by neutron monitors on the ground. These **ground level enhancements** give almost no warning: a $1\unit{GeV}$ proton ($\beta = 0.875$) needs $11\unit{min}$ for the spiral path, less than $3\unit{min}$ more than light. At $10\unit{MeV}$ the margin is about an hour. SEPs degrade solar panels, disturb electronics and short-wave radio near the poles, and are a radiation risk for astronauts outside Earth's magnetosphere.

## Common mistakes

- **"The particles are the CME arriving."** The cloud takes days, while the first fast protons can be here within an hour of their release. They are accelerated ions guided by the field, not the bulk plasma.
- **"A strong flare means a strong particle event."** Flares without an ejection can be intense and send few particles into space.
- **"Eastern eruptions are harmless."** They are less well connected, but a broad, fast shock can still reach our field line.
- **Joining the Sun and Earth with a straight line.** The road is curved, and its foot lies in the west.

## Connections

The page combines the shocks of coronal mass ejections with the geometry of the interplanetary field. The same acceleration, at the larger and longer-lived shocks of supernova remnants, is the leading explanation of galactic cosmic rays. The practical consequences and forecasts belong to [space weather](space-weather.md).
