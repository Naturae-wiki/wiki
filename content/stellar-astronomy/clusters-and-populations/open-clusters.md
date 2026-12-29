---
id: stellar-astronomy/clusters-and-populations/open-clusters
title: Open clusters and stellar associations
summary: Young, loosely bound clusters and unbound OB associations in the Galactic disc, how their members are identified, and why the Galactic tide, gas loss and passing clouds dissolve them within a few hundred million years.
prerequisites: [astrophysics/galaxies/milky-way]
tags: [astrophysics, star-clusters, stellar-dynamics, galactic-disc]
aliases: [ammasso aperto, associazione stellare, ammassi galattici]
references:
  - title: "Star Clusters"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59926/index.cnxml
    license: CC-BY-4.0
    note: Checked sizes, masses, star numbers and ages of open clusters and associations, the Jewel Box, the Hyades and the Orion association, and the causes of dissolution.
  - title: "Open cluster"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Open_cluster
    license: CC-BY-SA-4.0
    note: Checked the count of over 1,100 known clusters, survival times, gas expulsion within ten million years, proper-motion membership, Hyades and Praesepe, and molecular-cloud encounters.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Stars are not born alone. A collapsing molecular cloud turns a small part of its gas into a crowd of stars at once, and for a while those stars travel together. Whether the crowd stays together depends on how strongly it is bound. If its own gravity outweighs the random motions of its members and the stretching pull of the Galaxy, it is an open cluster, a group of tens to a few thousand stars that can last for hundreds of millions of years. If not, it is a stellar association, a loose spray of young stars that is already flying apart while its most massive members are still shining. Both live in the disc of the [Milky Way](../../astrophysics/galaxies/milky-way.md), and both are snapshots of recent star formation.

## Two kinds of young stellar group

Open clusters usually have diameters under about 30 light-years and contain from several dozen to a few thousand stars, with total masses of order $10^2$ to $10^3$ solar masses. Their stars appear well separated even in the centre, which is where the name comes from. More than 1,100 have been catalogued in the Milky Way, and the true number may be ten times higher, because interstellar dust in the disc hides distant ones. Their ages run from a few million years to, in a few massive examples, several billion; most dissolve within a few hundred million years. Familiar examples are the Pleiades and the Hyades in Taurus, both visible to the unaided eye, and the Jewel Box in the southern sky, about 6400 light-years away.

An association is larger and sparser. A typical OB association contains 5 to 50 hot, luminous O and B stars spread over a region 100 to 500 light-years across, together with hundreds to thousands of fainter low-mass stars. Because O stars live only a few million years, an association that still has them must have formed within roughly that time. Most of the bright stars of Orion belong to one of the nearest associations.

The contrast with [globular clusters](globular-clusters.md) is sharp. Those are old, metal-poor, spherical and bound by hundreds of thousands of stars in the halo; open clusters are young, have the composition of the present disc, and are fragile.

## What decides whether a group survives

Three effects work against a young cluster, and each can be put in numbers.

First, gas expulsion. The stars form inside a cloud whose gas may outweigh them. Ultraviolet light from the hot stars ionises the gas into an H II region, winds push it out, and after a few million years the first supernovae add their energy. In most cases the gas is gone within ten million years. The stars had speeds set by the deeper potential of stars plus gas; once the gas leaves, many of them move faster than the new escape speed. Even a cluster that survives may keep only a fraction of its original stars. A group that loses its binding altogether becomes an association.

Second, internal encounters. Stars exchange energy in close passages, and occasionally one is kicked above the escape speed. This slow leakage, called evaporation, is faster in small clusters, whose relaxation time is short.

Third, the Galactic tide. A cluster orbiting the Galaxy feels a slightly stronger pull on its inner side than on its outer side, and in the frame that rotates with the cluster there is also a centrifugal effect. Together they stretch the cluster along the line to the Galactic centre. To find where the cluster's own gravity loses, place a star at a small distance $x$ from the cluster centre, along that line. The Galaxy's radial acceleration at radius $R$ is $-\Omega^2 R$ for a circular orbit with angular speed $\Omega(R)$, so its change across $x$ is $-\dd(\Omega^2R)/\dd R\,x$. In the rotating frame the centrifugal acceleration adds $\Omega^2 x$. The net outward tidal acceleration is

$$
a_\text{tide} = \left[\Omega^2 - \frac{\dd(\Omega^2R)}{\dd R}\right]x = -2R\,\Omega\,\frac{\dd\Omega}{\dd R}\,x .
$$

With the Oort constants of the Milky Way page, $A = -\tfrac12 R\,\dd\Omega/\dd R$ and $A - B = \Omega$, this becomes $a_\text{tide} = 4A(A-B)\,x$. Setting it equal to the cluster's pull $GM/x^2$ gives the tidal or Jacobi radius,

$$
r_\text{J} = \left[\frac{GM}{4A(A-B)}\right]^{1/3}.
$$

Dimensions check: $A$ has units of inverse time, so the bracket is $[L^3T^{-2}]/[T^{-2}] = [L^3]$. Stars that drift beyond $r_\text{J}$ are lost and spread along the cluster's orbit as tidal tails. Since tides and the giant molecular clouds that also tear clusters apart are both concentrated towards the inner Galaxy, clusters there dissolve younger than those farther out. About every half-billion years a cluster passes close to such a cloud, and the tidal shock of the encounter can unbind it.

![The tidal radius of a cluster near the Sun rises as the cube root of its mass, from about 6 pc at 100 solar masses to about 14 pc at 1000. A box for open clusters, radii below 5 pc, lies well inside the curve; a box for OB associations, radii from 15 to 75 pc at similar masses, lies above it, so associations cannot be held together by their own gravity.](../../../figures/stellar-astronomy/clusters-and-populations/jacobi-radius.svg)

## A worked example

Take a cluster of $800$ solar masses with a radius of $3\unit{pc}$, illustrative values close to a rich nearby cluster. Use $G = 4.30\times10^{-3}\unit{pc\,(km/s)^2}$ per solar mass and the Oort constants measured with Gaia and quoted on the Milky Way page, $A = 15.3$ and $B = -11.9\unit{km\,s^{-1}\,kpc^{-1}}$.

The tidal term is $4A(A-B) = 4\times15.3\times27.2 = 1665\unit{(km/s)^2\,kpc^{-2}}$, or $1.665\times10^{-3}\unit{(km/s)^2\,pc^{-2}}$. Then

$$
r_\text{J} = \left(\frac{4.30\times10^{-3}\times800}{1.665\times10^{-3}}\right)^{1/3}\unit{pc} = (2066)^{1/3}\unit{pc} \approx 12.7\unit{pc},
$$

comfortably larger than the cluster. The escape speed from its edge is

$$
v_\text{esc} = \sqrt{\frac{2GM}{R}} = \sqrt{\frac{2\times4.30\times10^{-3}\times800}{3}}\unit{km/s} \approx 1.5\unit{km/s}.
$$

That is tiny: a star moving at $1\unit{km/s}$ travels about $1\unit{pc}$ per million years, since $1\unit{pc} = 3.086\times10^{13}\unit{km}$ and a million years is $3.156\times10^{13}\unit{s}$. The cluster's internal velocity dispersion, from the virial estimate $\langle v^2\rangle \approx 0.4\,GM/R$, is only about $0.7\unit{km/s}$, so it holds together, but a modest kick removes a star.

Now spread the same $800$ solar masses over a radius of $40\unit{pc}$, as in an association. The escape speed falls to $0.4\unit{km/s}$, and the tidal radius, still $12.7\unit{pc}$, is smaller than the group itself. The Galactic tide alone would pull such a group apart, and any internal speeds above $0.4\unit{km/s}$ carry stars away even without it; the group expands, and its members can be traced back to a common origin.

## How membership is established

Stars seen in the direction of a cluster include many foreground and background stars. Members share a distance, an age, a composition and, most usefully, a space velocity. Stars of a cluster such as the Pleiades share a common proper motion, which shows up on images taken decades apart, and this remains the main test: members cluster tightly in proper motion, parallax and radial velocity, while field stars scatter. Precise astrometry from space now allows members of associations and dissolving clusters to be picked out over tens of degrees of sky. Membership also allows clusters to be traced backwards: the motions of the Hyades and Praesepe suggest they formed in the same cloud about 600 million years ago.

## Misconceptions

Open clusters are not simply small globular clusters. They are younger, more metal-rich, confined to the disc, and too sparse to survive for most of the Galaxy's age, although a few massive ones last several billion years. An association is not a failed cluster in the sense of something unusual: many stars form in groups that do not stay bound, and even surviving clusters lose most of their members, so much of the disc's field population once belonged to a cluster or association. Finally, the Jacobi radius is not a sharp wall; it is the distance at which a star on the line to the Galactic centre feels no net force in the rotating frame, and escape also depends on the star's direction of motion.

## Connections

This page uses the rotation of the [Milky Way](../../astrophysics/galaxies/milky-way.md) and the cloud collapse described under [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md) and [H II regions](../../astrophysics/interstellar-medium-and-star-formation/hii-regions.md). Because open clusters span a wide range of ages at roughly solar composition, they are the main calibrators on later pages about *colour-magnitude diagrams of star clusters*, *isochrone ages*, *main-sequence fitting* and the *initial mass function*.
