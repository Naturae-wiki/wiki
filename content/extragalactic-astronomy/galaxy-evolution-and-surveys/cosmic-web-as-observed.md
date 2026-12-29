---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/cosmic-web-as-observed
title: The cosmic web as observed
summary: Filaments, walls, clusters and voids traced by galaxies, the Great Wall and the measurement of their statistics.
prerequisites: [extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-redshift-surveys, cosmology/large-scale-structure/matter-power-spectrum]
tags: [astronomy, galaxies, large-scale-structure, cosmic-web, voids, correlation-function]
aliases: [rete cosmica, struttura a grande scala dell'universo, vuoti cosmici]
references:
  - title: "Astronomy 2e, The Distribution of Galaxies in Space"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59972/index.cnxml
    license: CC-BY-4.0
    note: Checked the Harvard slices, the size and thickness of superclusters, void diameters, the 90 and 10 percent statement and the colour dependence of clustering.
  - title: "DESIVAST: Catalogs of Low-Redshift Voids using Data from the DESI Data Release 1 Bright Galaxy Survey"
    author: H. Rincon, S. BenZvi, K. Douglass et al.
    url: https://arxiv.org/abs/2411.00148
    license: CC-BY-4.0
    note: Checked the VoidFinder method, sample size and volume, void radii, and the volume and galaxy fractions of the different algorithms.
  - title: "A universal and physically motivated threshold for Hessian-based cosmic web identification: V-Web case"
    author: E. Olex, W. A. Hellwing, A. Knebe
    url: https://arxiv.org/abs/2412.09531
    license: CC-BY-4.0
    note: Checked the classification by the signs of three eigenvalues and the 8, 42, 42 and 8 percent of a Gaussian field.
  - title: "Effects of Baryonic Feedback on the Cosmic Web"
    author: J. Sunseri, Z. Li, J. Liu
    url: https://arxiv.org/abs/2212.05927
    license: CC-BY-4.0
    note: Checked the mass and volume fractions of haloes, filaments, walls and voids in the IllustrisTNG simulation (Fig. 2).
  - title: "A Giant Arc on the Sky"
    author: A. M. Lopez, R. G. Clowes, G. M. Williger
    url: https://arxiv.org/abs/2201.06875
    license: CC-BY-4.0
    note: Checked redshifts and lengths of the Great Wall and the Sloan Great Wall (Table 1) and the reported larger structures.
  - title: "DESI 2024 III: Baryon Acoustic Oscillations from Galaxies and Quasars"
    author: DESI Collaboration
    url: https://arxiv.org/abs/2404.03000
    license: CC-BY-4.0
    note: Checked the use of random catalogues and the Landy-Szalay estimator, and the acoustic scale near 100 Mpc/h.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Plot the galaxies of a redshift survey in three dimensions and they do not look like dust scattered in a room. They look like foam. Large, nearly empty regions are surrounded by thin sheets of galaxies, the sheets meet along threads, and where threads meet there are rich clusters. This pattern is the **cosmic web**. Its parts are called voids, walls (or sheets), filaments and clusters (or knots).

The web raises two questions that this page takes in turn. Why does gravity, which pulls equally in all directions, make sheets and threads? And how can a pattern so easy to recognise by eye be turned into numbers that a theory can be tested against?

## From a slice of the sky to the Great Wall

Until the redshifts of many galaxies were known, maps showed only positions on the sky, with near and far structures on top of each other. Margaret Geller, John Huchra and their colleagues at the Harvard-Smithsonian Center for Astrophysics chose a strategy suited to a small telescope: measure every bright galaxy in a thin strip of sky, so as to obtain a slice of space. The first slice, published in 1986, already showed galaxies on the surfaces of bubble-like empty regions. In 1989 further slices revealed the **Great Wall**, a sheet at redshift $0.029$ whose length is given as $240\unit{Mpc}$ (almost 800 million light-years). The Sloan Digital Sky Survey later found a longer one, the Sloan Great Wall, at redshift $0.073$ and about $450\unit{Mpc}$ long.

Such structures are extended in two dimensions and thin in the third, only some $3$ to $6\unit{Mpc}$. The voids between them have typical diameters of about $45\unit{Mpc}$. The boundaries of a wall are not sharp, so quoted lengths depend on the method and should be read as rough values.

## Why gravity makes sheets and threads

Matter began almost uniform. Follow a small element from its initial comoving position $\vec q$. In the approximation introduced by Yakov Zel'dovich it keeps moving in its initial direction, by an amount set by the growth factor $D(t)$:

$$
\vec x(\vec q,t) = \vec q + D(t)\,\vec\psi(\vec q),\qquad \vec\psi = -\nabla\Phi .
$$

Here $\Phi$ is proportional to the initial gravitational potential. A small cube of matter is deformed by the matrix $\partial x_i/\partial q_j = \delta_{ij} - D\,\partial^2\Phi/\partial q_i\partial q_j$. Let $\lambda_1\ge\lambda_2\ge\lambda_3$ be the eigenvalues of the symmetric matrix $\partial^2\Phi/\partial q_i\partial q_j$. Along its three perpendicular axes the sides of the cube are multiplied by $1-D\lambda_i$. The mass is unchanged, so the density is

$$
\rho = \frac{\bar\rho}{(1-D\lambda_1)(1-D\lambda_2)(1-D\lambda_3)} .
$$

As $D$ grows, the first factor to reach zero is the one with the largest eigenvalue. The cube is then flat, not a point: collapse happens along *one axis first*, and makes a wall. If $\lambda_2$ is positive too, the wall later contracts into a filament, and if all three are positive the filament drains into a knot. Where all three are negative, the element expands in every direction and becomes a void. The reason for the web is therefore that random initial conditions almost never give three equal eigenvalues.

In a [Gaussian random field](../../cosmology/large-scale-structure/matter-power-spectrum.md) the chance of three, two, one or no positive eigenvalues is $8$, $42$, $42$ and $8$ percent. These are fractions of the initial *mass*. The regions with negative eigenvalues then swell and the others shrink, so voids come to fill most of the volume. In the IllustrisTNG simulation of the present universe, with a different way of drawing the boundaries, voids hold $62\%$ of the volume but $8\%$ of the mass. Filaments and haloes together hold about $80\%$ of the mass in $17\%$ of the volume.

![A two-dimensional toy model. (a) Points from an even grid, displaced once by a smooth random field as in the Zel'dovich approximation, gather in threads and knots around empty regions. (b) The same number of points scattered at random, with no structure except chance clumps. (c) The excess of pairs over a random distribution as a function of separation, measured from (a) and (b).](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/toy-cosmic-web.svg)

The approximation fails once streams of matter cross, since it lets them pass through each other. Real walls and filaments stay thin because gravity holds the crossing streams together.

## Statistics: counting pairs

The simplest number that distinguishes panels (a) and (b) is the **two-point correlation function** $\xi(r)$. For galaxies of mean density $n$, the expected number in a volume $\dd V$ at distance $r$ from a given galaxy is

$$
\dd N = n\,[1+\xi(r)]\,\dd V .
$$

A random scatter has $\xi=0$. A real survey has edges and gaps, which also change the number of pairs, so one builds a catalogue of random points with the same edges and gaps. If $DD$, $DR$ and $RR$ are the normalised numbers of data-data, data-random and random-random pairs at separation $r$, the Landy-Szalay estimator is

$$
\hat\xi = \frac{DD-2DR+RR}{RR} .
$$

It is the square of a density contrast: writing data as $D = R(1+\delta)$, the numerator is $(D-R)^2$ and what is left is the average of $\delta\delta$.

Up to separations of ten or twenty megaparsecs, observations are close to a power law $\xi = (r/r_0)^{-\gamma}$ with $\gamma\approx1.8$ and $r_0$ between about $5$ and $7\,h^{-1}\unit{Mpc}$, larger for more luminous galaxies ($h$ is the Hubble constant in units of $100\unit{km\,s^{-1}\,Mpc^{-1}}$). Red galaxies are more strongly clustered than blue ones. At $100\,h^{-1}\unit{Mpc}$ a weak bump appears, the acoustic scale explained in [matter power spectrum](../../cosmology/large-scale-structure/matter-power-spectrum.md).

Yet $\xi$ and its transform $P(k)$ miss something. They fix the *strength* of each wave but not the relative positions of the crests, the phases. Shuffle the phases of a map and $P(k)$ is the same while the filaments vanish. To capture the web one needs more: three-point functions, counts in cells, the abundance of voids by size, or algorithms that classify each place by the eigenvalues above.

## Worked example: how empty is a void?

A catalogue from the Dark Energy Spectroscopic Instrument (DESI) uses $479\,486$ bright galaxies in $0.085\,h^{-3}\unit{Gpc^3}$. Its VoidFinder algorithm first removes isolated galaxies, then grows spheres in the holes until they touch galaxies of the walls, and merges overlapping spheres. The voids found have a median effective radius of $15.7\,h^{-1}\unit{Mpc}$, and contain $62.8\%$ of the volume but $22.8\%$ of the galaxies.

**Density contrast.** Relative to the mean, the density of galaxies in voids is $0.228/0.628 = 0.36$, so $\delta = -0.64$. Outside it is $0.772/0.372 = 2.1$. Voids are poor in galaxies, not empty.

**Could it be chance?** The mean density is $n = 479\,486/(8.5\times10^7) = 5.6\times10^{-3}\,h^3\unit{Mpc^{-3}}$. A sphere of the median radius has $V = 1.62\times10^4\,h^{-3}\unit{Mpc^3}$ and would hold $91$ galaxies on average. At the density of the voids it holds $33$. For independent points the scatter would be $\sqrt{91} = 9.5$, so the deficit is six standard deviations, repeated in void after void. The algorithm does look for holes on purpose, so the strict test is to run it on random points as well.

**Neighbours.** Take $\gamma=1.8$ and $r_0=5\,h^{-1}\unit{Mpc}$ for illustration. Averaging the power law over a sphere of radius $R$ gives

$$
\bar\xi(R) = \frac{3}{R^3}\int_0^R\left(\frac{r}{r_0}\right)^{-\gamma}r^2\,\dd r = \frac{3}{3-\gamma}\left(\frac{r_0}{R}\right)^{\gamma} .
$$

Within $5\,h^{-1}\unit{Mpc}$ of a galaxy, $\bar\xi = 3/1.2 = 2.5$, and instead of $2.95$ neighbours there are $10.3$. Within $20\,h^{-1}\unit{Mpc}$, $\bar\xi = 0.21$: $228$ instead of $189$. Clustering fades with scale, as homogeneity requires.

## Limits and misconceptions

- **"Voids fill 63 percent of space" is not a fact independent of the definition.** On the same DESI galaxies, another algorithm assigns $69\%$ of the volume to voids and a third nearly all of it. An older rule of thumb says that $90\%$ of galaxies occupy less than $10\%$ of the volume. Each number needs its method, galaxy sample and smoothing length.
- **Walls are not bound objects in equilibrium.** At an illustrative $500\unit{km/s}$ a galaxy would need $470$ billion years to travel $240\unit{Mpc}$. Clusters have had time to settle, but the great walls are still a record of the initial conditions.
- **Redshift is not distance.** Velocities inside clusters stretch them along the line of sight, and infall flattens larger structures. A thin wall seen face-on looks sharper than it is.
- **Very large structures.** Patterns of $1000\unit{Mpc}$ and more have been reported, mostly from sparse tracers such as quasars. Whether they conflict with the [cosmological principle](../../cosmology/homogeneous-universe/cosmological-principle.md) is disputed, since chance alignments are easily found in random points.
- **Galaxies are not the matter.** They trace it with a bias, and bright galaxies are scarcer in voids than dark matter is.

## Connections

The three-dimensional maps come from [galaxy redshift surveys](galaxy-redshift-surveys.md), and the growth factor from [cosmological perturbations](../../cosmology/large-scale-structure/cosmological-perturbations.md). The diffuse gas of the web is seen in absorption in the [Lyman-alpha forest](lyman-alpha-forest-and-intergalactic-medium.md). The knots are the subject of *galaxy clusters*, and the influence of surroundings on a galaxy that of *environmental effects on galaxies*.
