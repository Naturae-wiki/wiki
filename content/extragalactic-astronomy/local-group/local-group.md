---
id: extragalactic-astronomy/local-group/local-group
title: The Local Group of galaxies
summary: The Milky Way, Andromeda, Triangulum and about a hundred known dwarfs bound together, how their approach weighs the group, and what decides whether the two giants will merge.
prerequisites: [extragalactic-astronomy/galaxy-types/hubble-sequence, extragalactic-astronomy/galaxy-types/dwarf-galaxies]
tags: [extragalactic-astronomy, local-group, timing-argument, dark-matter, galaxy-dynamics]
aliases: [Gruppo Locale, gruppo locale di galassie]
references:
  - title: "Apocalypse When? No Certainty of a Milky Way - Andromeda Collision"
    author: Sawala, Delhomelle, Deason et al.
    url: https://arxiv.org/abs/2408.00064
    license: CC-BY-4.0
    note: Checked the number of members, distance moduli, halo masses, merger probabilities and times, and the roles of M33 and the LMC.
  - title: "Proper Motions of M31 and M33 From Gaia DR4: Tighter Constraints on a Milky Way-Andromeda Merger"
    author: Wu, Huang, Zhang
    url: https://arxiv.org/abs/2612.10982
    license: CC-BY-4.0
    note: Checked the transverse velocity of 19 km/s, the 94.3 percent merger probability within 10 billion years and the median time of 5.1 billion years.
  - title: "Implications of Gaia DR4 proper motions for the dynamics of the Local Group"
    author: Sawala, Häkkinen, Kivekäs
    url: https://arxiv.org/abs/2612.07969
    license: CC-BY-4.0
    note: Checked the transverse speed of 181 km/s from the full Gaia DR4 sample and its consequences for the binding mass and the merger.
  - title: "Why the Milky Way-M31 orbit is nearly radial"
    author: Wempe, Laporte
    url: https://arxiv.org/abs/2612.35499
    license: CC-BY-4.0
    note: Checked the independent DR4 analysis with foreground stars modelled, and the nearly radial orbit found in reconstructions.
  - title: "The effect of the LMC on the Milky Way system"
    author: Eugene Vasiliev
    url: https://arxiv.org/abs/2304.09136
    license: CC-BY-4.0
    note: Checked the timing argument, the radial velocity of 114 km/s, the Hubble-flow mass and the corrections for the LMC and cosmic bias.
  - title: "The M31-M33 Interaction: Impact on M31's Center of Mass Motion and Satellite Orbits"
    author: Patel, Garavito-Camargo, Escala
    url: https://arxiv.org/abs/2504.02805
    license: CC-BY-4.0
    note: Took the Galactocentric position and velocity vectors of M31 and the position of M33 from Table 1.
  - title: "Astronomy 2e, The Distribution of Galaxies in Space"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59972/index.cnxml
    license: CC-BY-4.0
    note: Checked the three spirals, the other types of members, the Sagittarius dwarf and the place of the group in the Virgo Supercluster.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Our Galaxy does not travel alone. Within a few million light-years there are two other spirals, Andromeda and Triangulum, and about a hundred known smaller galaxies. Together they form the **Local Group**. What makes it a group, and not just a list of neighbours, is gravity: its members no longer take part in the expansion of the universe, and its two largest galaxies are falling towards each other. That fall can be used as a balance. From one distance, one velocity and the age of the universe we can estimate the mass of the whole system, most of which does not shine.

## The members

Most of the mass sits in two places, the Milky Way and the Andromeda galaxy (M31), each with its own court of satellites. The third spiral, Triangulum (M33), lies close to Andromeda. The Large Magellanic Cloud (LMC) and its smaller companion (SMC) lie close to us. The table lists the five galaxies that matter most for the dynamics. Distances are measured from the Sun, and masses are those of the whole dark halo, in units of $10^{12}$ solar masses. The halo masses are uncertain by 20 to 30 percent or more.

| Galaxy | Type | Distance (kpc) | Halo mass ($10^{12}\,M_\odot$) |
|---|---|---|---|
| Milky Way | barred spiral | 8 (its centre) | 1.0 |
| Andromeda, M31 | spiral | 761 | 1.3 |
| Triangulum, M33 | spiral | 859 | 0.3 |
| LMC | Magellanic, irregular | 49.6 | 0.15 |
| SMC | irregular | 62.8 | 0.015 |

The other members are [dwarf galaxies](../galaxy-types/dwarf-galaxies.md), with a few brighter ellipticals beside Andromeda. Most dwarfs cluster around one of the two giants, and some live isolated between them or at the edges. The census is not closed, because the faintest dwarfs contain so few stars that they are hard to tell from the foreground of our own Galaxy. There is no giant elliptical in the group.

The distances come from standard candles such as Cepheids. A distance modulus $\mu$ gives $d = 10^{\mu/5+1}\unit{pc}$: for M31, $\mu = 24.407$ and $d = 761\unit{kpc}$, or $2.48$ million light-years. Other recent measurements give up to $785\unit{kpc}$, a difference of 3 percent.

## A map from three vectors

Distance and direction together give a position in space. In kiloparsecs, with the centre of the Milky Way as the origin, one recent determination is

$$
\vec r_\text{M31} = (-382.5,\ 617.6,\ -284.4),\qquad \vec r_\text{M33} = (-515.4,\ 531.3,\ -445.3).
$$

Their lengths are $780$ and $864\unit{kpc}$. The difference between the vectors is $(132.9,\ 86.3,\ 160.9)$, with length $226\unit{kpc}$. Triangulum is therefore almost four times closer to Andromeda than to us and is usually regarded as a companion of Andromeda.

![The Local Group to scale in the plane through the Milky Way, Andromeda and Triangulum. The two giants, 780 kiloparsecs apart, hold most of the mass, and each has a large companion nearby. The small ring shows only the distance of the Large Magellanic Cloud, which is not in this plane. The dashed circle is the turnaround radius computed in the text for a mass of 2.3 million million Suns.](../../../figures/extragalactic-astronomy/local-group/local-group-map.svg)

## Is it bound?

Seen from the centre of the Milky Way, Andromeda approaches at $114\unit{km/s}$. Its motion across the line of sight, measured from tiny shifts of its stars on the sky, is much harder to pin down. Earlier measurements gave mostly $20$ to $100\unit{km/s}$. The fourth data release of the Gaia satellite (DR4), of December 2026, has been read in two ways. A sample cleaned strictly of foreground stars gives $19\pm8\unit{km/s}$. The larger sample of the Gaia team implies about $180\unit{km/s}$, but the authors of the first value and a further group trace the excess to foreground stars of our own Galaxy. Two bodies of total mass $M$ with relative speed $v$ at separation $r$ are bound if their [orbital energy](../../mechanics/gravitation-and-central-forces/orbital-energy.md) is negative, that is if $v^2/2<GM/r$, or

$$
M>\frac{v^2r}{2G}.
$$

With $G = 4.30\times10^{-6}\unit{kpc\,(km/s)^2}$ per solar mass, $r = 780\unit{kpc}$ and $v = 114\unit{km/s}$, the limit is $1.2\times10^{12}\,M_\odot$. A sideways speed of $19\unit{km/s}$ hardly changes it. The two halo masses in the table add up to $2.3\times10^{12}\,M_\odot$, so the pair is then bound. A sideways speed of $181\unit{km/s}$ would raise $v$ to $214\unit{km/s}$ and the limit to $4.2\times10^{12}\,M_\odot$, more than the two haloes hold, which is one reason to doubt it. The stars alone would not be enough: those of the Milky Way have about $5\times10^{10}\,M_\odot$.

## The timing argument

Being bound says that $M$ is above a limit. The **timing argument** goes further. Shortly after the Big Bang the matter of the two galaxies was close together and moving apart with the expansion. Now it is approaching. In the $13.8\unit{Gyr}$ available, the pair has had time to separate, stop and start to fall back, and this fixes the strength of the pull.

Treat the galaxies as two points moving on a straight line. Their separation obeys $\ddot r = -GM/r^2$. The solution that starts from $r = 0$ at $t = 0$ is written with a parameter $\eta$:

$$
r = a(1-\cos\eta),\qquad t = \sqrt{\frac{a^3}{GM}}\,(\eta-\sin\eta).
$$

To check it, divide the derivatives with respect to $\eta$:

$$
\dot r = \sqrt{\frac{GM}{a}}\,\frac{\sin\eta}{1-\cos\eta}.
$$

Then $\tfrac12\dot r^2-GM/r = \frac{GM}{2a}\,\frac{\sin^2\eta-2(1-\cos\eta)}{(1-\cos\eta)^2}$. The numerator equals $-(1-\cos\eta)^2$, so the energy is the constant $-GM/2a$, as it must be. The separation is largest, $2a$, at $\eta = \pi$.

Mass and size cancel in the combination

$$
\frac{\dot r\,t}{r} = \frac{\sin\eta\,(\eta-\sin\eta)}{(1-\cos\eta)^2},
$$

whose left side is observed. For small $\eta$ the right side tends to $2/3$, the value for free expansion in a universe of matter alone, and it is zero at turnaround. A negative value means that $\eta>\pi$.

**The numbers.** Since $1\unit{km/s} = 1.0227\unit{kpc/Gyr}$, the approach speed is $116.6\unit{kpc/Gyr}$ and

$$
\frac{\dot r\,t}{r} = -\frac{116.6\times13.8}{780} = -2.06 .
$$

Trying values of $\eta$ gives $\eta = 4.218$, where $\sin\eta = -0.880$ and $\cos\eta = -0.475$. Then $a = 780/1.475 = 529\unit{kpc}$. In these units $G = 4.50\times10^{-6}\unit{kpc^3/Gyr^2}$ per solar mass, so

$$
M = \frac{a^3(\eta-\sin\eta)^2}{G\,t^2} = \frac{529^3\times5.098^2}{4.50\times10^{-6}\times13.8^2} = 4.5\times10^{12}\,M_\odot .
$$

![Separation of the Milky Way and Andromeda in the timing argument. The two were carried apart, turned round about 5 billion years ago at 1060 kiloparsecs and are now falling back. The dashed part continues the model, which assumes a head-on orbit of two points; the real orbit need not end like this.](../../../figures/extragalactic-astronomy/local-group/local-group-timing.svg)

## How far to trust the mass

The result is about twice the sum of the haloes, and the simplifications are to blame for much of that. Pairs of galaxies in cosmological simulations show that the method overestimates the true mass, and the calibration lowers the answer by about 40 percent. The LMC, now near its closest point to us, tugs our Galaxy along, which changes the velocity we measure for Andromeda. Correcting for it removes about another 10 percent.

An independent method uses the galaxies just outside the group, whose recession the group has slowed. It gives $(2.3\pm0.7)\times10^{12}\,M_\odot$. The same cycloid shows how far this pull reaches. A shell of matter that is turning round today has $\eta = \pi$, so its radius is $2a$ with $t = \pi\sqrt{a^3/GM}$:

$$
r_\text{ta} = \left(\frac{8GMt^2}{\pi^2}\right)^{1/3} \approx 1.2\unit{Mpc}
$$

for that mass. Matter inside is falling back and matter outside is still receding. Dark energy, left out here, makes this radius somewhat smaller.

## Will the Milky Way and Andromeda merge?

For years the answer was a confident yes, in about five billion years. The radial approach is secure, but a merger needs the galaxies to pass close enough for [dynamical friction](../interactions-and-mergers/dynamical-friction.md) between their haloes to brake them. A study of 2024 followed thousands of orbits compatible with the measured positions, velocities and masses. Orbits that came within about $200\unit{kpc}$ decayed and ended in a [merger](../interactions-and-mergers/galaxy-mergers.md); wider ones did not. Within 10 billion years the two outcomes were almost equally likely, and where a merger did occur its median time was about 8 billion years from now. The gravity of Triangulum makes it more likely, and that of the LMC less.

In December 2026 the same kind of calculation, with the DR4 sideways speed of $19\unit{km/s}$, gave a probability of 94 percent and a median time of about 5 billion years. The same group had found 90 percent just before DR4, so the new motion explains only part of the difference from 2024. Still, the figure stands or falls with that motion: with $180\unit{km/s}$ a merger would be almost excluded. Reconstructions of the Local Group within the standard cosmology also favour a nearly head-on orbit and a merger. It is therefore the likelier outcome as of that month, but the measurement is still being debated.

## Common misconceptions

- **"All galaxies recede from us."** Bound neighbours need not. Andromeda's light is shifted to the blue.
- **"Divide the distance by the speed to get the collision time."** $780\unit{kpc}$ at $114\unit{km/s}$ gives $6.7\unit{Gyr}$. The head-on model gives $3.2\unit{Gyr}$, because the fall accelerates. A large enough sideways motion would avoid the encounter altogether.
- **"The Milky Way is at the centre."** The centre of mass lies between the two giants. Satellites look concentrated around us partly because faint dwarfs are easier to find nearby.

## Connections

The group is the best place to study galaxies star by star. The next pages describe the *Andromeda galaxy*, the *Magellanic Clouds* and the counts of satellites that test cold dark matter. *Galaxy groups* elsewhere are the same kind of system seen from outside. On a larger scale the Local Group lies in the outskirts of the Virgo Supercluster, a part of the [cosmic web](../galaxy-evolution-and-surveys/cosmic-web-as-observed.md).
