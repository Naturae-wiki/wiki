---
id: astrophysics/interstellar-medium-and-star-formation/star-formation
title: Star formation
summary: The collapse and fragmentation of molecular cloud cores into protostars and the resulting stellar mass distribution.
prerequisites: [astrophysics/interstellar-medium-and-star-formation/jeans-instability]
tags: [astrophysics, star-formation, protostars, protostellar-disks, initial-mass-function, pre-main-sequence]
aliases: [formazione stellare, protostella, funzione iniziale di massa]
references:
  - title: "Insights into the first and second hydrostatic core stages from numerical simulations"
    author: Alison K. Young
    url: https://arxiv.org/abs/2312.03039
    license: CC-BY-4.0
    note: Checked the first core (size, mass, lifetime), molecular dissociation near 2000 K, and the initial mass of the second core, 0.0015 to about 0.02 solar masses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Jeans criterion](jeans-instability.md) says which lumps of cold gas must collapse. It does not say what they become. Between a dense core and a star like the Sun the size shrinks by a factor of two million and the density grows by about nineteen powers of ten. On the way the gas must get rid of almost all its rotation and much of its energy, and the young star must stop growing at some mass. **Star formation** is the story of how this happens. It ends with a striking fact: wherever we can count newborn stars, small ones greatly outnumber large ones, in nearly the same proportions.

## Collapse from the inside out

A core is densest in the middle, and free fall takes a time $t_\text{ff}\propto\rho^{-1/2}$. The centre therefore falls first, and the outer layers follow later. A simple model shows the consequence. Suppose that a round core of uniform temperature is just in balance, with density $\rho = A/r^2$. The mass inside $r$ is $M(r) = 4\pi Ar$. Pressure is $c_s^2\rho$, where $c_s$ is the isothermal speed of sound, so hydrostatic balance requires

$$
c_s^2\frac{\dd\rho}{\dd r} = -\frac{GM(r)\rho}{r^2}\quad\Longrightarrow\quad\frac{2c_s^2}{r} = \frac{4\pi GA}{r}\quad\Longrightarrow\quad\rho = \frac{c_s^2}{2\pi Gr^2},\qquad M(r) = \frac{2c_s^2r}{G} .
$$

Let the centre give way. The news that support is gone travels outwards at the speed of sound, so at time $t$ it has reached $r = c_st$. The gas inside that radius, $2c_s^3t/G$, is falling, and a part of it has arrived. The infall rate must thus be a number times $c_s^3/G$, constant in time. Frank Shu's full calculation (1977) gives

$$
\dot M = 0.975\,\frac{c_s^3}{G} .
$$

At $T = 10\unit K$, $c_s = 188\unit{m/s}$ and $\dot M = 1.5\times10^{-6}\,M_\odot$ per year. One solar mass, contained in $0.06\unit{pc}$ of such a core, arrives in about $650\,000$ years. Real cores are neither perfectly round nor at rest at the start, and their infall is often faster at first and slower later. The scale $c_s^3/G$ remains a good guide.

**Dimensions.** $\mathrm{(m^3/s^3)/(m^3\,kg^{-1}\,s^{-2})} = \mathrm{kg/s}$.

## Two collapses and a protostar

While heat escapes, the gas stays near $10\unit K$. When the centre becomes opaque to its own infrared light, at about $10^{10}$ to $10^{11}$ molecules per $\mathrm{cm^3}$, it warms, pressure builds up and the fall halts. This **first core** has a radius of roughly five astronomical units, more if it rotates, and in most models lasts only hundreds to a few thousand years. Near $2000\unit K$ hydrogen molecules begin to break up. The breaking absorbs energy, so compression raises the pressure too slowly to resist gravity (the effective exponent $\gamma$ drops below $\tfrac43$), and a second collapse follows. It ends when hydrogen is mostly ionized and the pressure stiffens again. What is left in the middle is a **protostar**, at first only some thousandths to a few hundredths of a solar mass, growing by accretion.

**How large can it be?** By the virial theorem, half of the gravitational energy $|W|$ released stays as heat, and the rest is available for breaking molecules, stripping atoms, and radiation. If nothing were radiated,

$$
\tfrac12|W| = \tfrac12\cdot\tfrac67\,\frac{GM^2}{R} = E_\text{ion}.
$$

The factor $\tfrac67$ belongs to a fully convective star. Breaking all molecules ($4.48\unit{eV}$ each) and ionizing all hydrogen ($13.6\unit{eV}$) and helium ($79.0\unit{eV}$ for both electrons) in one solar mass, 71 percent hydrogen and 27 percent helium, takes $E_\text{ion} = 3.2\times10^{39}\unit J$. So $R\approx50\,R_\odot$ at most for $1\,M_\odot$. Since much of the energy does escape, real protostars are smaller, a few solar radii.

**It shines before it burns.** The infalling gas hits the protostar or its disk and, as in *accretion* on compact objects, releases

$$
L_\text{acc} = \frac{GM\dot M}{R} .
$$

For $0.5\,M_\odot$, $3\,R_\odot$ and the rate found above this is $8\,L_\odot$, all without nuclear fusion. We see none of it directly. The dust of the envelope absorbs the light and returns it in the infrared. Many protostars are observed to be fainter than such estimates. One explanation is that gas piles up in the disk and reaches the star in bursts.

![Left: four stages in the birth of a single star, drawn schematically. Black arrows show infall, blue arrows the jets. Right: the initial mass function in Kroupa's form, per equal step of logarithmic mass. The number of stars (solid) is greatest at the lowest masses shown, while the mass they contain (dashed) is greatest near half a solar mass](../../../figures/astrophysics/interstellar-medium-and-star-formation/star-birth-stages-and-imf.svg)

## The problem of rotation

A core turns very slowly, but it is huge. Let one solar mass start at the edge of a core of radius $R_c = 0.05\unit{pc}$ that rotates at $\omega = 2\times10^{-14}\unit{rad/s}$, one turn in ten million years. Rotation is then negligible: the ratio of centrifugal to gravitational force at the equator is $\omega^2R_c^3/GM = 0.011$. If each parcel keeps its angular momentum, $\omega r^2$ is constant, and shrinking to the radius of the Sun would speed up the rotation by $(R_c/R_\odot)^2 = 5\times10^{12}$, to one turn per minute. A star of the Sun's mass and radius flies apart if it turns in less than $2.8$ hours. This is the **angular momentum problem**.

Nature's solution is a disk. Gas with angular momentum per unit mass $\omega R_c^2$ falls until it can circle, where $\sqrt{GMr} = \omega R_c^2$:

$$
r_\text{d} = \frac{\omega^2R_c^4}{GM} .
$$

In our example $r_\text{d} = 110\unit{AU}$, comparable with observed disks. The mass that forms the star passes through the disk, handing its angular momentum outwards. Some gas is flung out along the axis in fast **jets**, which carry away angular momentum and drive the outflows seen around most protostars. Magnetic fields help earlier too, by braking the turning core. If a core has much rotation or turbulence, it can also break into two or more pieces, which is one reason why many stars are born in pairs.

## From protostar to star

After a few hundred thousand years the envelope is used up or blown away, and the star becomes visible. A low-mass star at this stage is called a **T Tauri star**. It still has a disk, which typically survives for a few million years, and it is there that *planet formation* takes place.

The star is not yet hot enough to burn hydrogen. It shines by shrinking. Its supply of gravitational energy, of order $GM^2/R$, lasts for the *Kelvin–Helmholtz time*

$$
t_\text{KH}\sim\frac{GM^2}{RL} = \frac{6.674\times10^{-11}\times(1.989\times10^{30})^2}{6.957\times10^8\times3.83\times10^{26}}\unit s = 3\times10^7\ \text{years}
$$

for the Sun's present values. As it contracts, the centre heats up, until at about $10^7\unit K$ hydrogen fusion balances the losses and contraction stops. The star has reached the main sequence of the *Hertzsprung–Russell diagram*. Below about $0.08\,M_\odot$ electrons become degenerate before this temperature is reached. The object never burns hydrogen steadily and cools as a **brown dwarf**.

For massive stars the order is different. Their luminosity is so great that $t_\text{KH}$ is shorter than the time of accretion. They burn hydrogen while still growing, hidden in their cloud, and their light pushes against the infalling gas. Disks let gas arrive along the plane while radiation leaves along the axis.

## The initial mass function

Let $\xi(m)\,\dd m$ be the number of stars born with masses between $m$ and $m+\dd m$. This is the **initial mass function** (IMF). In 1955 Edwin Salpeter found that near the Sun it follows a power law, $\xi\propto m^{-2.35}$, above a few tenths of a solar mass. Later counts of faint stars showed that it flattens at the low end. A common form, due to Pavel Kroupa, is

$$
\xi(m)\propto\begin{cases}m^{-1.3}, & 0.08<m/M_\odot<0.5\\ m^{-2.3}, & m/M_\odot>0.5\end{cases}
$$

with the two pieces joined continuously.

**Worked example.** Integrate this between $0.08$ and $120\,M_\odot$ (integrals of $\xi$ for numbers, of $m\xi$ for masses):

| Mass range ($M_\odot$) | Share of stars | Share of mass |
|---|---|---|
| 0.08 to 0.5 | 76 percent | 28 percent |
| 0.5 to 8 | 23 percent | 51 percent |
| above 8 | 0.6 percent | 22 percent |

The mean mass is $0.58\,M_\odot$. A cluster of $1000\,M_\odot$ contains about 1700 stars, but only 11 heavy enough to explode as supernovae. Yet the luminosity rises so steeply with mass that these few give most of the light. In a galaxy that makes $2\,M_\odot$ of stars per year, like ours, one star in every $92\,M_\odot$ formed ends as a supernova: about two per century, close to what is estimated for the Milky Way.

**Where does the shape come from?** The answer is still debated. The Jeans mass of dense gas sets a scale of around a solar mass or less, and turbulence compresses gas into lumps of many sizes. The masses of dense cores follow a curve of similar shape, shifted to masses about three times larger in one well-studied cloud, as if a core gave a fixed share of its gas to its star. Others stress competition: stars near the centre of a cluster collect more gas. The IMF looks much the same in most places measured in our Galaxy, but whether it is universal is not settled.

## Common mistakes and limits

- **"A star switches on when fusion starts."** It has been shining for millions of years by then. Fusion stops the contraction, and with it further heating.
- **"One Jeans mass makes one star."** Fragmentation, disks and outflows intervene. Usually only part of a core ends up in its star.
- **Reading the IMF as today's stars.** Massive stars die young, so counts of old populations contain fewer of them. The word *initial* matters.
- **Mixing up exponents.** Per unit mass Salpeter's slope is $-2.35$; per unit $\log m$ it is $-1.35$.
- **Extrapolating the power law.** Taking $m^{-2.35}$ down to $0.08\,M_\odot$ would put 51 percent of the mass in stars below $0.5\,M_\odot$, instead of 28.
- **Limits.** Shu's model leaves out rotation, magnetic fields and turbulence, and most stars form in groups, where neighbours disturb each other.

## Connections

The page continues [Jeans instability](jeans-instability.md) and explains what becomes of the cores of [molecular clouds](molecular-clouds.md). *Planet formation* takes up the disk, *stellar evolution* the life of the star, and *HII regions* the effect of the most massive newborn stars on their surroundings.
