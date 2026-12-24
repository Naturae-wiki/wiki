---
id: astrophysics/interstellar-medium-and-star-formation/molecular-clouds
title: Molecular clouds
summary: Cold dense clouds of molecular gas that are the birthplaces of stars.
prerequisites: [astrophysics/interstellar-medium-and-star-formation/interstellar-medium-phases]
tags: [astrophysics, interstellar-medium, molecular-hydrogen, carbon-monoxide, virial-mass, star-formation]
aliases: [nubi molecolari, nubi molecolari giganti]
references:
  - title: Molecular cloud
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Molecular_cloud
    license: CC-BY-SA-4.0
    note: Checked giant cloud sizes and masses, core densities, shares of volume and mass, molecular ring, CO as tracer, 1963-1970 discoveries, 2 percent efficiency, Taurus distance.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some patches of the Milky Way look like holes in the starry background. They are the opposite of holes: they are the densest and coldest parts of the interstellar gas, so full of dust that starlight cannot cross them. Inside, shielded from ultraviolet light, hydrogen atoms have paired up into molecules, and the temperature has fallen to $10$ or $20\unit K$. These **molecular clouds** fill less than 1 percent of the volume between the stars, yet hold a large share of the interstellar gas in the inner part of a galaxy like ours: roughly half of what lies inside the Sun's orbit. Almost all stars are born in them. Two questions shape their study. How do we weigh a cloud whose main ingredient emits no light? And why, with so much gravity and so little heat, has the whole cloud not already collapsed into stars?

## From giant clouds to cores

A cloud is not a uniform ball. It is a tangle of filaments and lumps inside larger lumps. The usual names mark rough steps on a continuous scale (typical orders of magnitude):

| Structure | Size (pc) | Mass ($M_\odot$) | $n(\mathrm H_2)$ ($\mathrm{cm^{-3}}$) |
|---|---|---|---|
| giant molecular cloud | 5 to 200 | $10^4$ to $10^7$ | about $10^2$ |
| clump | about 1 | $10^2$ to $10^3$ | $10^3$ to $10^4$ |
| dense core | about 0.1 | 1 to 10 | $10^4$ to $10^6$ |

Here $n(\mathrm H_2)$ is the number of hydrogen molecules per unit volume. Helium adds mass: with one helium atom for ten hydrogen atoms there are $2.8$ hydrogen-atom masses $m_\mathrm H$ of gas per $\mathrm H_2$ molecule, so

$$
\rho = 2.8\,m_\mathrm H\,n(\mathrm H_2),\qquad m_\mathrm H = 1.67\times10^{-27}\unit{kg}.
$$

A core becomes one star or a small group. A clump can make a cluster. In our Galaxy most molecular gas lies in a ring between about $3.5$ and $7.5\unit{kpc}$ from the centre. The Taurus cloud, one of the nearest, is $140\unit{pc}$ away.

## Why molecules need shade and dust

Two hydrogen atoms that meet in space usually bounce apart, because they cannot get rid of the binding energy, $4.5\unit{eV}$, during the brief encounter. On the surface of a **dust grain** they can: atoms stick, wander, meet, and the grain absorbs part of the energy.

If $n_\mathrm H$ is the number density of hydrogen nuclei, the rate of formation of molecules per unit volume is $\mathcal R\,n_\mathrm H\,n(\mathrm H)$, where $n(\mathrm H)$ is that of free atoms and $\mathcal R\approx3\times10^{-17}\unit{cm^3/s}$ in our Galaxy. Each molecule uses two atoms, so a gas of pure atoms turns molecular in a time of about

$$
t_{\mathrm H_2} = \frac{1}{2\mathcal R\,n_\mathrm H} .
$$

For $n_\mathrm H = 100\unit{cm^{-3}}$ this is $1.7\times10^{14}\unit s$, or 5 million years. In gas a hundred times thinner it would take half a billion years.

Molecules are broken by ultraviolet photons of wavelength between about $91$ and $111\unit{nm}$. Each photon must hit one of many narrow absorption lines, so the outer molecules use up exactly the photons that would destroy the inner ones. This **self-shielding**, helped by the dust, protects the interior. CO is rarer and shields itself less well. It therefore survives only deeper in, and every cloud has a skin of $\mathrm H_2$ without CO.

The same shade explains the cold. Starlight, the main heater of diffuse gas, is kept out. Cosmic rays still penetrate and heat a little, while CO and dust radiate the energy away. The balance settles near $10\unit K$.

## The dark molecule and the bright one

Why not simply observe $\mathrm H_2$? A molecule radiates at radio and infrared wavelengths when it drops to a slower state of rotation. The rotational energies are

$$
E_J = B\,J(J+1),\qquad J = 0,1,2,\dots,
$$

where $B$ is a constant inversely proportional to the moment of inertia. $\mathrm H_2$ is very light, so its levels are widely spaced. It is also perfectly symmetric. With no electric dipole moment, it can radiate only weakly and only in steps of $\Delta J = 2$. The lowest step, $J = 2\to0$, has a wavelength of $28.2\unit{\mu m}$, that is, an energy of $k_B\times510\unit K$. At $10\unit K$ the fraction of molecules in $J = 2$ relative to $J = 0$ is

$$
5\,e^{-510/10}\approx4\times10^{-22}:
$$

nobody is there to emit.

**Carbon monoxide** is heavier and slightly asymmetric. Its first step, $J = 1\to0$, is at $115.27\unit{GHz}$ ($2.60\unit{mm}$), and $h\nu/k_B = 5.5\unit K$. Collisions with $\mathrm H_2$ excite it easily even at $10\unit K$. So a molecule about ten thousand times rarer serves as the lamp by which hydrogen is seen.

![Left: the two lowest hydrogen levels that can be joined by radiation, 510 K apart, far above the thermal energy of gas at 10 K (dashed line). Middle: carbon monoxide levels, on a scale 12 times finer, with the wavelengths of the emitted lines. Right: computed share of carbon monoxide molecules in each level at 10 K. Hydrogen cannot glow in the cold, while most carbon monoxide molecules are excited](../../../figures/astrophysics/interstellar-medium-and-star-formation/co-and-h2-levels.svg)

The hydroxyl radical OH was the first molecule found at radio wavelengths, in 1963. CO and $\mathrm H_2$ (in the ultraviolet, from a rocket) were both detected around 1970, and the maps of CO that followed revealed the giant clouds.

## Weighing a cloud

**With gravity.** The width of a CO line gives the spread of velocities along the line of sight, $\sigma$ (the standard deviation, in $\mathrm{m/s}$), through the Doppler effect. Suppose that the cloud is a uniform sphere of mass $M$ and radius $R$, that gravity balances the internal motions, and that surface pressure and magnetic fields can be neglected. The virial theorem of [stellar structure](../stars/stellar-structure.md) then says that twice the kinetic energy equals the size of the gravitational energy. With equal spreads in three directions the kinetic energy is $\tfrac32M\sigma^2$, so

$$
2\cdot\frac32M\sigma^2 = \frac35\frac{GM^2}{R}
\quad\Longrightarrow\quad
M_\text{vir} = \frac{5\sigma^2R}{G} .
$$

**Example.** For $R = 20\unit{pc} = 6.17\times10^{17}\unit m$ and $\sigma = 2.0\unit{km/s}$,

$$
M_\text{vir} = \frac{5\times(2.0\times10^3)^2\times6.17\times10^{17}}{6.674\times10^{-11}}\unit{kg}
= 1.85\times10^{35}\unit{kg} = 9.3\times10^4\,M_\odot .
$$

The mean density is $\rho = 1.9\times10^{-19}\unit{kg/m^3}$, or 40 molecules per $\mathrm{cm^3}$. The mass per unit area is $M/\pi R^2 = 0.155\unit{kg/m^2}$, equal to $74\,M_\odot\unit{pc^{-2}}$. Two sheets of office paper have as much. It contains $6.6\times10^{25}$ hydrogen nuclei per $\mathrm{m^2}$. The dust that goes with them dims visible light by about $3.5$ magnitudes, a factor of 25 (see *interstellar dust and extinction*).

**With CO brightness.** The CO line is usually opaque: we see only the surface of each lump. It works as a scale all the same. The line's brightness, measured as a temperature $T_b$ and added up over velocity, is about $\sqrt{2\pi}\,T_b\,\sigma$ for a Gaussian line, and a cloud in virial balance has a $\sigma$ set by its mass. The ratio of surface density to line brightness is then

$$
\frac{M/\pi R^2}{\sqrt{2\pi}\,T_b\sigma} = \frac{5\,\sigma}{\sqrt{2\pi}\,\pi\,G\,R\,T_b} \propto\frac{\sqrt\rho}{T_b},
$$

because $\sigma/R\propto\sqrt{G\rho}$. If clouds are similar in density and temperature, the ratio is roughly constant. For our example with $T_b = 10\unit K$ it is $1.5\,M_\odot\unit{pc^{-2}}$ per $\mathrm{K\,km/s}$. The value adopted for the Milky Way, calibrated by other methods, is about $4.4$ in the same units, larger partly because the surface does not fill the view at $10\unit K$. The method is good to a factor of a few for a single cloud, and it fails in galaxies poor in heavy elements, where CO is scarce.

## Too much motion for so little heat

At $10\unit K$ the thermal speed of the gas in one direction is

$$
c_s = \sqrt{\frac{k_BT}{2.33\,m_\mathrm H}} = 0.19\unit{km/s},
$$

with $2.33\,m_\mathrm H$ the mean mass per particle, helium included. The observed $\sigma$ of $2\unit{km/s}$ is ten times larger. The motion is **turbulence**, faster than sound. In 1981 Richard Larson pointed out that $\sigma$ grows with size, roughly as $R^{0.4}$ to $R^{0.5}$. In a core of $0.05\unit{pc}$ radius the motions are nearly thermal, and the virial mass is $5c_s^2R/G = 2\,M_\odot$: the mass of a star. It is there that heat alone fights gravity, the case analysed in *Jeans instability*.

**The puzzle of slowness.** With no support at all, a uniform sphere falls to its centre in the free-fall time

$$
t_\text{ff} = \sqrt{\frac{3\pi}{32\,G\rho}} .
$$

(It is half the period of a [Kepler](../../mechanics/gravitation-and-central-forces/keplers-laws.md) orbit so narrow that it is a line: a surface element falling from $R$ follows an orbit of semi-major axis $R/2$, so $t_\text{ff} = \pi\sqrt{(R/2)^3/GM}$, and $M = \tfrac43\pi R^3\rho$.) For our cloud $t_\text{ff} = 4.9$ million years. The Galaxy has around $10^9\,M_\odot$ of molecular gas. If all of it collapsed at this rate it would make some $200\,M_\odot$ of stars per year, but the Galaxy makes only about 2. Only about 1 percent of the gas becomes stars per free-fall time, and a few percent over the life of a cloud.

Why so inefficient? Turbulence and magnetic fields oppose collapse on large scales. More decisive, probably, is that the first massive stars destroy their own cradle. Their ultraviolet light, winds and explosions disperse a giant cloud in roughly 10 to 30 million years. How the shares divide between these causes is still debated.

## Checks and common mistakes

- **Dimensions.** $\sigma^2R/G$: $\mathrm{(m^2/s^2)\,m/(m^3\,kg^{-1}\,s^{-2})} = \mathrm{kg}$. $G\rho$ is an inverse time squared.
- **Limits.** For $\sigma\to0$ no mass can be in balance: a motionless cold cloud must collapse.
- **"Dense" is relative.** A core of $10^5\unit{cm^{-3}}$ still has some $10^{14}$ times fewer molecules per unit volume than air.
- **"Virial" does not prove "bound".** A cloud in free collapse has nearly the same $\sigma$, within a factor $\sqrt2$, as one in balance.
- **Turbulence is not a permanent support.** Supersonic motions dissipate in shocks in about one crossing time, $2R/\sigma = 20$ million years here, unless something keeps stirring.
- **Dark is not always molecular cloud, nor the reverse.** Clouds without bright stars behind them do not look dark at all; CO finds them.

## Connections

This page develops the coldest entry of the [phases of the interstellar medium](interstellar-medium-phases.md). *Jeans instability* finds the smallest mass that heat cannot hold up, and *star formation* follows a core as it becomes a star. The clouds torn apart by hot young stars are seen as *HII regions*.
