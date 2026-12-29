---
id: planetary-science/magnetospheres-and-tides/planetary-aurorae
title: Planetary aurorae
summary: Why aurorae glow in rings around the magnetic poles of Earth, Jupiter, Saturn and other bodies, how magnetic field lines map the ring to distant parts of the magnetosphere, and how charged particles are accelerated down into the upper atmosphere.
prerequisites: [plasma-physics/fusion-and-space-plasmas/planetary-magnetospheres]
tags: [planetary-science, space-plasma, aurora, magnetospheres]
aliases: [aurora polare, aurore planetarie]
references:
  - title: "Space Weather (Astronomy 2e, 15.4)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59884/index.cnxml
    license: CC-BY-4.0
    note: Checked that solar wind and CME particles disturb the magnetosphere, that strong storms push aurorae to low latitudes, and the 1859 aurorae seen as far south as Hawaii and the Caribbean.
  - title: "An updated view of Jupiter's UV main auroral emission: large-scale analysis of UV and particle data from Juno's first 60 orbits"
    author: "Head, Grodent, Bonfond et al."
    url: https://arxiv.org/abs/2610.16602
    license: CC-BY-4.0
    note: Checked that Jupiter's main emission is a permanent band, the corotation-breakdown and Alfvenic theories, the scarcity of inverted-V signatures and that both mechanisms may contribute.
  - title: "Atmospheres of the Giant Planets (Astronomy 2e, 11.2)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59859/index.cnxml
    license: CC-BY-4.0
    note: Checked the Hubble observations of aurorae at both of Saturn's poles.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

An aurora is the glow of an upper atmosphere struck by fast charged particles from above. The particles do not fall at random. They travel along magnetic field lines, which converge near the magnetic poles, so the light appears in rings, the auroral ovals, around each pole. Where on the planet a ring lies is set by where its field lines go out in space: each point of the oval is connected by a field line to a distant region of the magnetosphere, so the oval is a picture of that region projected onto the sky. On Earth the energy comes mainly from the solar wind; on Jupiter it comes mostly from the planet's own rotation, which flings volcanic plasma from its moon Io outwards. In both cases the hard part of the physics is the same: some process must accelerate electrons to energies of thousands of electronvolts along the field before they hit the atmosphere.

## Particles that reach the atmosphere

A charged particle in a magnetic field gyrates around a field line while sliding along it. Its magnetic moment $\mu = m v_\perp^2/2B$ is conserved when the field changes slowly, so as the particle moves into the stronger field near the planet, $v_\perp$ grows. Energy is conserved too, so $v_\parallel$ must shrink. If $v_\parallel$ falls to zero before the particle reaches the atmosphere, it is reflected, a magnetic mirror. A particle with pitch angle $\alpha$ at the equator, where the field is $B_\text{eq}$, mirrors where $B = B_\text{eq}/\sin^2\alpha$. It reaches the atmosphere only if it would mirror below it, that is if

$$
\sin^2\alpha < \frac{B_\text{eq}}{B_\text{foot}},
$$

with $B_\text{foot}$ the field at the top of the atmosphere. These particles fill the **loss cone**. The ratio on the right is tiny for distant field lines, so only a few particles in a trapped population fall in. Bright aurorae therefore need a process that pushes particles into the loss cone or accelerates them along the field.

## Mapping the oval

For a dipole field, a field line that crosses the magnetic equator at distance $L$ planetary radii follows $r = L R \cos^2\lambda$, with $\lambda$ the magnetic latitude. Setting $r = R$ gives the latitude of its footprint:

$$
\cos^2\lambda = \frac{1}{L}.
$$

Field lines from far out land close to the pole; field lines close to the planet land near the equator. Along the same line the field strength is

$$
B(\lambda) = \frac{B_0}{L^3}\,\frac{\sqrt{1 + 3\sin^2\lambda}}{\cos^6\lambda},
$$

where $B_0$ is the equatorial field at the surface. Its value at $\lambda = 0$ and at the footprint gives the mirror ratio of the line.

![The latitude at which a dipole field line reaches the planet's surface, against the equatorial distance L of that field line in planetary radii, on a logarithmic axis. The curve rises steeply from the equator for L near 1 and approaches the pole slowly at large L; the dot marks L = 6.55, which lands at 67 degrees, the latitude used in the worked example.](../../../figures/planetary-science/magnetospheres-and-tides/auroral-latitude-dipole.svg)

## Worked example: where the Earth's aurora comes from

Suppose an aurora is overhead at a magnetic latitude of $67^\circ$, a typical value for the Earth's oval in quiet conditions taken here for illustration. Then $L = 1/\cos^2 67^\circ = 6.55$: the field line reaches 6.55 Earth radii, about $42\,000\unit{km}$, at the equator, in the outer magnetosphere on the night side where the plasma sheet lies. The mirror ratio is

$$
\frac{B_\text{eq}}{B_\text{foot}} = \frac{1}{L^3\sqrt{4 - 3/L}} = 1.9\times10^{-3},
$$

so the loss cone at the equator has a half-angle $\alpha = \arcsin\sqrt{1.9\times10^{-3}} = 2.5^\circ$. An isotropic population has only a small fraction of particles in so narrow a cone, which is why the aurora needs acceleration rather than simple leakage. In a strong storm the oval moves to lower latitudes: at $50^\circ$, $L = 2.4$, deep inside the magnetosphere, a sign that the storm has reshaped the field far from the planet. The Space Weather section of OpenStax describes aurorae seen as far south as Hawaii and the Caribbean in the great storm of 1859.

## How the particles are accelerated

On the Earth the best studied mechanism is a quasi-static electric field along the magnetic field a few thousand kilometres above the aurora. It is needed because the magnetosphere demands an upward electric current, carried by downgoing electrons, larger than the sparse plasma above the aurora can supply by thermal motion alone. A potential drop along the field accelerates electrons until enough current flows. The electrons arrive with a peaked energy distribution that rises and falls across the arc, the "inverted-V" signature seen by spacecraft. A second mechanism is acceleration by Alfvén waves, which carry energy down the field and accelerate electrons over a broad range of energies.

At Jupiter the main emission is a permanent band around each pole. The classical explanation is the breakdown of corotation: plasma from Io moving outwards cannot keep up with the planet's rotation, and the currents that try to enforce corotation flow up along the field and require field-aligned potentials, as on Earth. Measurements by the Juno spacecraft found fewer inverted-V signatures than this picture predicts and many broadband electron distributions, which point towards Alfvénic acceleration, although both mechanisms probably contribute. Which mechanism dominates where is an open question.

## Other bodies

Saturn, observed by the Hubble Space Telescope, shows aurorae around both poles, as Jupiter and the Earth do. Nothing in the mechanism requires a planet-sized dipole, however: wherever a field, intrinsic or induced, guides accelerated particles into an atmosphere, the same collisional excitation produces light. Where the field is irregular, the light follows the field's pattern rather than forming a neat oval, and the dipole mapping above no longer applies.

## Checks and limits

The dipole mapping gives $\lambda = 0$ at $L = 1$, the equator, and $\lambda \to 90^\circ$ as $L \to \infty$, as it should. The loss cone shrinks as $L^{-3/2}$ for large $L$, so distant populations are better trapped. Real fields are stretched on the night side and compressed on the day side, so the dipole formula places the oval only roughly.

## Common misconceptions

The aurora is not solar wind particles pouring in at the poles: most precipitating electrons come from the magnetosphere's own plasma, accelerated close to the planet. The auroral zone is a ring, not a cap centred on the pole. And the colours are emission from atmospheric atoms and molecules excited by collisions, not reflected sunlight.

## Connections

The page builds on [planetary magnetospheres](../../plasma-physics/fusion-and-space-plasmas/planetary-magnetospheres.md) and the [solar wind](../../plasma-physics/fusion-and-space-plasmas/solar-wind.md). The [induced magnetospheres](induced-magnetospheres.md) page describes how a body without a global field still gathers a magnetic field around it. *Magnetospheres of Jupiter and Saturn*, *The Io plasma torus and moon-magnetosphere interactions* and *Geomagnetic storms* develop the sources of auroral energy in more depth.
