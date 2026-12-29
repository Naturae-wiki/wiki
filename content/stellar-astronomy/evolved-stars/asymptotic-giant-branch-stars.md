---
id: stellar-astronomy/evolved-stars/asymptotic-giant-branch-stars
title: Asymptotic giant branch stars
summary: The last nuclear-burning phase of low- and intermediate-mass stars, with two burning shells around a degenerate carbon-oxygen core, recurring helium-shell flashes, the third dredge-up, slow neutron captures and the making of carbon stars.
prerequisites: [stellar-astronomy/evolved-stars/horizontal-branch-and-red-clump, nuclear-physics/nuclear-astrophysics/r-and-s-processes]
tags: [stellar-astronomy, stellar-evolution, nucleosynthesis, s-process]
aliases: [ramo asintotico delle giganti, stelle AGB, pulsi termici]
references:
  - title: "s-process nucleosynthesis in low-mass AGB stars by the 13C(alpha,n)16O neutron source"
    author: I. Domínguez, C. Abia, M. Busso, O. Straniero, S. Palmerini
    url: https://arxiv.org/abs/2603.08140
    license: CC0-1.0
    note: Checked thin-shell instability, pulse temperatures, 22Ne activation near 3e8 K, helium luminosity up to 10^8 L_sun, both neutron sources and densities, carbon stars at 1.5 to 3 M_sun and Merrill's Tc.
  - title: "Further Evolution of Stars (Astronomy 2e, Stars from Adolescence to Old Age)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59928/index.cnxml
    license: CC-BY-4.0
    note: Checked the onion structure after core helium exhaustion and the return of the star to the giant region of the H-R diagram.
  - title: "The Death of Low-Mass Stars (Astronomy 2e, The Death of Stars)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59932/index.cnxml
    license: CC-BY-4.0
    note: Checked that stars born with up to about 8 solar masses lose enough mass to end as white dwarfs below 1.4 solar masses.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

When a star of low or intermediate mass has used up the helium in its core, it climbs the giant branch a second time. In the Hertzsprung-Russell diagram its new track runs close to, and approaches, the red giant branch it followed before, hence the name **asymptotic giant branch** (AGB). Inside, the star has become an onion: a degenerate carbon-oxygen core that no longer burns, a helium-burning shell, a layer of helium, a hydrogen-burning shell, and a huge convective envelope. Two shells cannot burn side by side peacefully. The helium shell switches on in violent flashes every so often, and after each flash the envelope reaches down and scoops up freshly made carbon and heavy elements. AGB stars are therefore factories: they make a large share of the galaxy's carbon and of its elements heavier than iron, and they blow them into space through slow, dusty winds before ending as white dwarfs.

## Structure on the asymptotic giant branch

After core helium burning, described in the page on the [horizontal branch and red clump](horizontal-branch-and-red-clump.md), the carbon-oxygen core contracts and becomes electron-degenerate. Its mass grows as the shells eat outwards, but the core is too light to ignite carbon, so it will never burn again. In a star born with up to about 8 solar masses, mass loss on the AGB removes enough of the envelope that the remnant ends below the Chandrasekhar mass of about 1.4 solar masses, as a [white dwarf](../../astrophysics/compact-objects/white-dwarfs.md).

Early on the AGB, helium burns in a shell above the core. Later the star settles into the *thermally pulsing* phase, which carries most of the interesting physics. The hydrogen shell does most of the work for long stretches, adding helium ash to the thin intershell layer below it. That layer is compressed and heated by the growing weight above it, until helium ignites in it abruptly.

![The layers of a thermally pulsing AGB star along the mass coordinate, not to scale: a degenerate carbon-oxygen core, the helium-burning shell that flares in pulses, the helium-rich intershell holding a thin carbon-13 pocket, the hydrogen-burning shell that burns steadily between pulses, and the convective envelope, whose base reaches down into the intershell after a pulse in the third dredge-up.](../../../figures/stellar-astronomy/evolved-stars/agb-layers.svg)

## Why a thin shell flashes

The instability of a thin burning shell can be shown with a few lines of algebra. Consider a shell of mass $m$, radius $r$ and thickness $l \ll r$. Its density is $\rho \approx m/(4\pi r^2 l)$. If the shell expands, its inner boundary stays nearly fixed on the core while its outer boundary moves out by $\dd r$, so $l$ grows by about $\dd r$ while $r$ hardly changes. The relative density change is then

$$
\frac{\dd\rho}{\rho} = -\frac{\dd l}{l} = -\frac{r}{l}\,\frac{\dd r}{r}.
$$

The pressure in the shell is set by the weight of the layers above it, and from hydrostatic equilibrium it scales as $P \propto M^2/r^4$, so $\dd P/P = -4\,\dd r/r$. Eliminating $\dd r/r$,

$$
\frac{\dd P}{P} = 4\,\frac{l}{r}\,\frac{\dd\rho}{\rho}.
$$

The equation of state links the same changes: $\dd P/P = \alpha\,\dd\rho/\rho + \beta\,\dd T/T$, with $\alpha = \beta = 1$ for an ideal gas. Equating the two expressions,

$$
\left(4\,\frac{l}{r} - \alpha\right)\frac{\dd\rho}{\rho} = \beta\,\frac{\dd T}{T}.
$$

Stability needs expansion ($\dd\rho < 0$) to bring cooling ($\dd T < 0$), which requires $4l/r > \alpha$. For a thin shell $l/r \to 0$ and the bracket is negative: if burning heats the shell and it expands, it heats further. Since the helium burning rate rises steeply with temperature, the result is a runaway, a *thermal pulse* or helium-shell flash. Note that degeneracy is not needed; the flash comes from geometry. In this simple model an ideal-gas shell is stable only if it is thicker than a quarter of its radius.

During a pulse the helium luminosity can reach $10^8$ solar luminosities for a short time, and the temperature at the base of the shell rises from about $1.5\times10^8\unit{K}$ to between $2.8$ and $3.5\times10^8\unit{K}$, depending on the stellar mass. Most of that energy goes into expanding the overlying layers; the surface brightness changes far less.

## The third dredge-up and carbon stars

The energy of the pulse drives convection through the whole intershell, spreading carbon made by the triple-alpha process. The intershell then expands and cools, the hydrogen shell switches off, and the base of the convective envelope moves inward past the former hydrogen-helium boundary. This is the **third dredge-up**: the envelope picks up carbon and the products of neutron captures and carries them to the surface. (The first dredge-up happens earlier, on the red giant branch, and in more massive stars a second one on the early AGB.) Then hydrogen burning restarts and the cycle begins again.

Repeated dredge-up raises the ratio of carbon to oxygen atoms at the surface. This ratio controls the chemistry of a cool atmosphere because carbon monoxide is so tightly bound that it locks up whichever of the two is less abundant. With more oxygen than carbon, the leftover oxygen forms oxides such as TiO, giving an M-type spectrum; with more carbon, the leftover carbon forms C$_2$, CN and other carbon molecules, giving a **carbon star**. Stars between about 1.5 and 3 solar masses dredge up enough carbon to cross C/O = 1. Intermediate S stars, with C/O near one, show ZrO and other oxides of s-process elements.

## Slow neutron captures

The [s process](../../nuclear-physics/nuclear-astrophysics/r-and-s-processes.md) needs a steady neutron supply. AGB stars have two sources. When the envelope recedes after a dredge-up, a little hydrogen is thought to mix into the top of the carbon-rich intershell; protons captured by carbon-12 produce carbon-13, forming a thin *carbon-13 pocket*. Between pulses this pocket heats to about $8$ to $9\times10^7\unit{K}$, and the reaction ${}^{13}\mathrm C + {}^4\mathrm{He} \rightarrow {}^{16}\mathrm O + n$ releases neutrons slowly, at densities below about $10^7\unit{cm^{-3}}$. In the hottest pulses, temperatures above about $3\times10^8\unit{K}$ also activate ${}^{22}\mathrm{Ne} + {}^4\mathrm{He} \rightarrow {}^{25}\mathrm{Mg} + n$, giving short bursts of higher neutron density. In low-mass AGB stars the carbon-13 source makes most of the main s-process component, from strontium up to lead. The mechanism that forms the pocket is still uncertain, and models treat it with adjustable mixing.

The direct proof that this happens inside the stars we see came from Paul Merrill's detection of technetium in the spectra of cool giants. Technetium has no stable isotope and its isotopes decay in at most a few million years, far shorter than the stars' ages, so it must have been made recently inside the star and brought to the surface.

## A worked example: how many dredge-ups?

The numbers here are illustrative, chosen to be plausible. Take an envelope of $1.5$ solar masses with carbon and oxygen mass fractions $X_\text{C} = 0.003$ and $X_\text{O} = 0.006$. The number ratio is

$$
\frac{\mathrm C}{\mathrm O} = \frac{X_\text{C}/12}{X_\text{O}/16} = \frac{0.003/12}{0.006/16} = 0.67.
$$

To reach C/O = 1 we need $X_\text{C} = \tfrac{12}{16}X_\text{O} = 0.0045$, so the envelope must gain $(0.0045 - 0.003)\times1.5 = 2.25\times10^{-3}$ solar masses of carbon, ignoring the small change in envelope mass. If each dredge-up brings up $2\times10^{-3}$ solar masses of intershell matter containing 20 per cent carbon by mass, it adds $4\times10^{-4}$ solar masses of carbon, and $2.25\times10^{-3}/4\times10^{-4} = 5.6$, so the sixth dredge-up makes the star a carbon star. Mass loss shrinks the envelope and speeds this up; a more massive envelope dilutes the carbon and slows it down.

The same stability formula can be checked with numbers. For $l/r = 0.01$, a one per cent expansion, $\dd\rho/\rho = -0.01$, gives $\dd T/T = (0.04 - 1)(-0.01) = +0.0096$: the shell heats by almost one per cent as it expands, and the flash is under way.

## Limits and misconceptions

The bracket $4l/r - \alpha$ shows when the argument fails: in a thick shell, $l/r > 1/4$ for an ideal gas, expansion cools and burning is steady, which is why core burning does not pulse in this way. A common misconception is that thermal pulses are the same as the pulsations of long-period variables such as Mira stars. AGB stars do pulsate radially, but that is an oscillation of the envelope, while thermal pulses are nuclear events deep inside that recur on far longer timescales. Another is that every AGB star becomes a carbon star; stars of lower mass dredge up too little carbon, and in the most massive AGB stars hydrogen burning at the base of the envelope can convert carbon to nitrogen. Finally, the AGB is not the helium flash of the red giant branch: that flash happens once, in a degenerate core, while the shell flashes recur.

## Connections

This phase follows core helium burning and relies on the neutron-capture physics of the s process. Its strong, dusty winds are the subject of the page on *stellar winds and mass loss*; when the envelope is gone, the hot core lights up the ejected gas as a *planetary nebula* and cools as a white dwarf. Carbon and s-process elements transferred from an AGB star to a companion explain the barium and extrinsic carbon stars discussed with *chemically peculiar stars*.
