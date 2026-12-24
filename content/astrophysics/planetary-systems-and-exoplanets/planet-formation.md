---
id: astrophysics/planetary-systems-and-exoplanets/planet-formation
title: "Planet formation"
summary: "How planets build up from protoplanetary disks through dust growth, planetesimals and core accretion."
prerequisites: []
tags: [astrophysics, planetary-science, planet-formation, protoplanetary-disk, planetesimals, core-accretion]
aliases: [formazione dei pianeti, formazione planetaria, ipotesi nebulare]
references:
  - title: "Nebular hypothesis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nebular_hypothesis"
    license: "CC-BY-SA-4.0"
    note: "Kant 1755, Laplace 1796, Safronov; disk masses, grain growth, runaway and oligarchic growth, 10 Hill-radius spacing, isolation mass, giant impacts, core accretion."
  - title: "Protoplanetary disk"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Protoplanetary_disk"
    license: "CC-BY-SA-4.0"
    note: "Disk radii up to about 1000 AU, accretion lasting about 10 Myr, inner disk above 1000 K."
  - title: "Frost line (astrophysics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Frost_line_(astrophysics)"
    license: "CC-BY-SA-4.0"
    note: "Water frost line at about 150-170 K, between about 2.7 and 5 AU in the solar nebula."
  - title: "Planetesimal"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Planetesimal"
    license: "CC-BY-SA-4.0"
    note: "Planetesimals from about 1 km, embryos above 100-1000 km, streaming instability, Arrokoth as a surviving primitive planetesimal."
  - title: "Hill sphere"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hill_sphere"
    license: "CC-BY-SA-4.0"
    note: "Earth's Hill sphere about 1.5 million km (0.01 AU), used to check the worked example."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Most stars seem to be born with a flat disk of gas and dust around it, and many of them end up with planets. **Planet formation** is the story of how that happens: how particles smaller than a grain of smoke grow, over a few million years, into bodies thousands of kilometres across, and how some of those bodies then pull in enough gas to become giants like Jupiter. The idea is old. Immanuel Kant in 1755 and Pierre-Simon Laplace in 1796 proposed that the Sun and planets formed from a rotating cloud that flattened into a disk; this is the nebular hypothesis. The modern version, built on the work of Viktor Safronov and many others, is a ladder of growth stages, each run by different physics. The picture to keep in mind is a slowly spinning disk in which solids grow by sticking, then by gravity, until each growing planet has swept clean the strip of the disk it orbits in.

## The disk

A star forms when a cloud of gas collapses under its own gravity. The cloud always has some rotation, and because [angular momentum is conserved](../../mechanics/angular-momentum/conservation-of-angular-momentum.md) the material cannot fall straight in: it settles into a disk around the young star, a **protoplanetary disk**. Its gas and dust follow nearly circular orbits obeying [Kepler's laws](../../mechanics/gravitation-and-central-forces/keplers-laws.md), faster close to the star. Around a young Sun-like star the disk typically holds about $1$ to $3\,\%$ of the star's mass, extends up to hundreds of astronomical units, and keeps feeding gas onto the star for up to about ten million years before it disperses. Most of the disk's mass is gas, mainly hydrogen and helium; dust is a small fraction.

Temperature falls with distance from the star. Close in, above about $1000\unit{K}$, only rock and metal can exist as solids. Farther out, beyond the **frost line** (or snow line), where the temperature drops below roughly $150$ to $170\unit{K}$, water condenses into ice. In the young Solar System this happened somewhere between about $2.7$ and $5\unit{AU}$ from the Sun. Ice adds a lot of solid material, so bodies beyond the frost line have more to build from. This is the first-order reason that the Solar System has small rocky planets inside and giant planets outside.

## The growth ladder

![The stages of planet formation as a ladder of sizes, on a logarithmic axis from 0.1 μm to $10^6$ km. Each bar spans the sizes reached in one stage, labelled with its rough duration; the diameters of the Earth and Jupiter are marked for scale.](../../../figures/astrophysics/planetary-systems-and-exoplanets/growth-ladder.svg)

The figure lays out the stages: some fourteen orders of magnitude in size, crossed in a handful of steps.

**From dust to pebbles.** Micrometre-sized grains collide gently and stick by surface forces, as dust bunnies do. Observed disks contain grains of millimetres to centimetres, and models suggest that near $1\unit{AU}$ such sizes are reached within thousands of years. As the grains grow they also settle towards the disk's midplane, which makes the next collisions more frequent.

**From pebbles to planetesimals.** This is the least understood step. Sticking becomes inefficient for bodies of centimetres to metres: they bounce or shatter rather than merge. Worse, the gas, partly supported by its own pressure, orbits slightly slower than the Keplerian speed. Solids feel a headwind, and through [drag forces](../../mechanics/newtonian-dynamics/drag-forces.md) they lose angular momentum and spiral towards the star; for metre-sized bodies this drift is fastest, a problem known as the *metre-size barrier*. A favoured way across is the **streaming instability**: the drifting particles and the gas interact so that particles bunch into dense filaments, which collapse under their own gravity directly into bodies the size of large asteroids. The end products are **planetesimals**, bodies from about a kilometre upwards whose gravity is strong enough to hold them together and attract more material. Some survive today as asteroids and comets; the Kuiper-belt object Arrokoth is the most primitive one visited by a spacecraft.

**Runaway and oligarchic growth.** Once gravity dominates, a planetesimal's effective cross-section becomes much larger than its geometric one, because it bends the paths of passing bodies towards itself. This **gravitational focusing** gives a collision cross-section

$$
\sigma = \pi R^2\left(1 + \frac{v_\text{esc}^2}{v^2}\right),
$$

where $R$ is the body's radius, $v$ the typical random speed of the bodies around it, and $v_\text{esc} = \sqrt{2GM/R}$ its [escape velocity](../../mechanics/gravitation-and-central-forces/escape-velocity.md). The factor follows from conservation of energy and angular momentum for a hyperbolic flyby: a body approaching with speed $v$ and impact parameter $b$ just grazes the surface, at speed $v_\text{max}$, if $bv = Rv_\text{max}$ and $v_\text{max}^2 = v^2 + v_\text{esc}^2$, so $b^2 = R^2(1 + v_\text{esc}^2/v^2)$. Since $v_\text{esc}$ grows with size, the biggest bodies grow fastest: **runaway growth**, which in roughly ten thousand to a hundred thousand years produces bodies around $1000\unit{km}$ across. The largest then stir up the random speeds of their neighbours, which weakens focusing and slows growth; the disk enters **oligarchic growth**, in which about a hundred Moon- to Mars-sized embryos each grow in their own zone, spaced about ten Hill radii apart.

**Worked example: focusing and the Hill radius.** Take a body of radius $R = 500\unit{km}$ and density $3000\unit{kg/m^3}$. Its mass is $M = \tfrac43\pi R^3\rho = 1.57\times10^{21}\unit{kg}$ and its escape speed $v_\text{esc} = \sqrt{2GM/R} = 648\unit{m/s}$. If its neighbours move with random speeds of about $100\unit{m/s}$ (an assumed, illustrative value), the focusing factor is $1 + 648^2/100^2 \approx 43$: the body sweeps up material $43$ times faster than its size alone suggests. The zone a body controls is set by its **Hill radius**, the distance within which its gravity beats the tidal pull of the star (compare the [Lagrange points](../../mechanics/gravitation-and-central-forces/lagrange-points.md) $L_1$ and $L_2$, which lie at about this distance):

$$
r_H = a\left(\frac{M}{3M_\odot}\right)^{1/3}.
$$

For the Earth at $a = 1\unit{AU} = 1.496\times10^{11}\unit{m}$, $r_H = 1.496\times10^{11}\times(5.97\times10^{24}/5.97\times10^{30})^{1/3} = 1.50\times10^{9}\unit{m}$, or $0.010\unit{AU}$.

## Isolation mass

Oligarchic growth stops when an embryo has eaten all the solids within reach. If it feeds on a ring of width $\Delta a = b\,r_H$ with $b \approx 10$, and the disk holds a surface density $\Sigma$ of solids (mass per unit area), the ring contains $2\pi a\,\Delta a\,\Sigma$. Setting that equal to the embryo's own mass $M$,

$$
M = 2\pi a\,b\,a\left(\frac{M}{3M_\odot}\right)^{1/3}\Sigma
\quad\Rightarrow\quad
M_\text{iso} = \frac{(2\pi b\,a^2\Sigma)^{3/2}}{(3M_\odot)^{1/2}}.
$$

Dimensional check: $(\mathrm{m^2}\cdot\mathrm{kg\,m^{-2}})^{3/2}/\mathrm{kg}^{1/2} = \mathrm{kg}$.

**Worked example.** Suppose the disk holds $\Sigma = 100\unit{kg/m^2}$ ($10\unit{g/cm^2}$) of solids at $1\unit{AU}$, an assumed value for illustration. Then $M_\text{iso} = (20\pi\times(1.496\times10^{11})^2\times100)^{3/2}/(5.97\times10^{30})^{1/2} = 6.8\times10^{23}\unit{kg}$, about $0.11$ Earth masses, close to the mass of Mars. The feeding zone is $10\,r_H \approx 0.05\unit{AU}$ wide. That embryos at $1\unit{AU}$ stall near a Mars mass is just what models find, and it means the Earth could not have formed by oligarchic growth alone: it needed a last phase in which embryos, no longer kept apart by the gas, perturbed each other into crossing orbits and merged in **giant impacts**, over $10$ to $100$ million years.

**Check.** $M_\text{iso}$ grows as $a^3\Sigma^{3/2}$. If $\Sigma$ were the same at $5.2\unit{AU}$, where Jupiter orbits, the isolation mass would be $5.2^3 = 141$ times larger, about $16$ Earth masses. Real disks thin out with distance, which lowers this, but beyond the frost line ice adds solids, which raises it. Either way, embryos far out can reach around ten Earth masses, far more than near the star.

## Giant planets: core accretion

Ten Earth masses matters because it is roughly the mass at which a solid core can no longer hold a quiet, thin atmosphere. In the **core accretion** model a core of about $5$ to $10$ Earth masses starts to collect gas from the disk; once the planet passes about $30$ Earth masses its gravity pulls gas in faster and faster, and a Jupiter-like planet gains most of its mass in about ten thousand years. The race is against time: the core must grow before the disk's gas disappears, in about four million years or less for Jupiter. Cores that finish too late, as Uranus and Neptune may have, end up as ice giants with only modest envelopes. Planets also need not stay where they form: interactions with the disk and with each other can move them, which helps explain giant planets found very close to their stars.

## Common mistakes

- **"Gravity builds planets from the start."** Below about a kilometre, a body's self-gravity is negligible; dust grows by sticking, and the step to planetesimals relies on gas–particle dynamics, not gravity alone.
- **Treating the frost line as a fixed wall.** It moves as the disk evolves and the star changes, and its position depends on the model.
- **Thinking planets formed where they are now.** Migration is common, especially for giant planets.
- **Forgetting that the gas leaves.** Everything that needs gas, giant-planet envelopes and gas drag, has to happen within the disk's lifetime, up to about ten million years.
- **Assuming the stages are sharp.** The ladder is a simplification; in a real disk different zones are at different stages at the same time.

## Connections

The disk's orbital motion is the [two-body problem](../../mechanics/gravitation-and-central-forces/two-body-problem.md) applied to every grain, and the Hill radius comes from the same balance as the Lagrange points. *Solar system dynamics* takes up what happens after formation, as planets perturb each other over billions of years, and *Exoplanet detection methods* explains how the planets this process makes around other stars are found and weighed, which in turn tests the theory: the masses, orbits and frequency of exoplanets are the data that any formation model must reproduce.
