---
id: stellar-astronomy/evolved-stars/red-giant-branch
title: The red giant branch and the helium flash
summary: How a low-mass star that has used up its core hydrogen burns hydrogen in a shell, swells into a red giant, mixes processed material to its surface, and ignites helium in a runaway flash inside a degenerate core.
prerequisites: [astrophysics/stars/stellar-evolution]
tags: [astrophysics, stellar-evolution, red-giants, degeneracy]
aliases: [ramo delle giganti rosse, flash dell'elio, gigante rossa]
references:
  - title: "Red-giant branch"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Red-giant_branch
    license: CC-BY-SA-4.0
    note: Checked the mass range, the 2 billion years for a solar-mass star, first dredge-up, the bump, tip luminosity 2000-2500 L_sun, core mass near 0.5 M_sun and the 2 M_sun limit.
  - title: "Further Evolution of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59928/index.cnxml
    license: CC-BY-4.0
    note: Checked the 100 million K ignition of the triple-alpha process, the flash in stars of about 0.8 to 2 solar masses and the move to hotter, fainter positions after it.
  - title: "Helium flash"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Helium_flash
    license: CC-BY-SA-4.0
    note: Checked that the runaway reaches about 100 billion times normal output for a few seconds, ends when thermal pressure lifts degeneracy, and is not visible at the surface.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

When a star like the Sun has turned the hydrogen at its centre into helium, it does not simply fade. Its core, now without fuel, contracts and heats; a thin shell of hydrogen around it starts to burn; and the star's envelope swells to tens or a hundred times its former radius while its surface cools to a dull orange-red. Over a long climb the star ascends the red giant branch of the Hertzsprung-Russell diagram, growing brighter as its helium core grows heavier. The climb ends abruptly. When the core reaches about half a solar mass and a temperature of about $10^8\unit{K}$, helium ignites, and because the core is degenerate it ignites in a thermal runaway, the helium flash. This page explains why each of these steps happens.

## From core burning to shell burning

The [stellar evolution](../../astrophysics/stars/stellar-evolution.md) page follows a star to the end of the main sequence. At that point the central region is helium, which cannot fuse at the temperature where hydrogen did, so the core has no energy source and contracts. The released gravitational energy heats the hydrogen just outside it until that layer fuses. Stars from about $0.4$ to about $12$ solar masses (about $8$ at low metallicity) pass through this phase of hydrogen shell burning and become red giants.

In stars below about $2$ solar masses, the inert helium core becomes dense enough that its electrons are degenerate before helium can ignite. More massive stars ignite helium gently before that happens and never experience a flash. The rest of the page is about the low-mass case. For a star of one solar mass, the passage from core hydrogen exhaustion through the subgiant branch to the top of the red giant branch takes roughly two billion years.

## Why the envelope swells

The shell sits on the surface of a compact core, so its temperature and density are set by the core's gravity. As the shell adds helium ash to the core, the core grows in mass and shrinks in radius, so the gravity at the shell rises. Hydrostatic equilibrium then requires a higher pressure and temperature in the shell, and hydrogen burning by the CNO cycle is extremely sensitive to temperature. The luminosity therefore rises steeply with core mass. Detailed models find that, along the upper branch, the luminosity depends almost only on the core mass and hardly at all on the envelope.

The extra energy has to cross the envelope. As the envelope expands and cools, its opacity rises and it becomes convective from the surface down to near the shell. A convective envelope with a cool photosphere has a nearly fixed surface temperature for a given mass and composition, close to the Hayashi limit, so more luminosity means a larger radius at almost the same temperature: by $L = 4\pi R^2\sigma T_\text{eff}^4$, a hundredfold rise in $L$ at constant $T_\text{eff}$ is a tenfold rise in $R$. That is why the giant branch on the diagram is nearly vertical.

## Mixing: the first dredge-up and the bump

As the convective envelope deepens, it reaches layers that were partly processed by hydrogen burning during the main sequence. Material from there is mixed to the surface, changing its abundances of helium, carbon, nitrogen and oxygen; this is the first dredge-up.

Later, the hydrogen-burning shell moves outwards through the core mass and reaches the composition discontinuity left behind where the convective envelope penetrated deepest. Suddenly it burns into fresh, hydrogen-richer material, the luminosity dips briefly and then resumes its climb. Stars therefore linger at that luminosity, and in a cluster's colour-magnitude diagram they pile up as the RGB bump.

![Schematic track of a star of about one solar mass on the Hertzsprung-Russell diagram, with luminosity on a logarithmic vertical axis and temperature decreasing to the right. The main sequence leads into the subgiant branch and then the nearly vertical red giant branch, with marked points for the first dredge-up, the bump and the tip near 2000 to 2500 solar luminosities, from which a dashed arrow drops to the core helium burning position after the flash.](../../../figures/stellar-astronomy/evolved-stars/rgb-track.svg)

## How fast the core grows: a worked example

Every kilogram of hydrogen fused to helium releases about $0.7$ per cent of its rest energy, $q = 0.007c^2 = 6.3\times10^{14}\unit{J/kg}$. The material that the shell eats has a hydrogen mass fraction $X \approx 0.7$, and all of it ends up in the core. So the core mass $M_\text{c}$ grows at

$$
\frac{\dd M_\text{c}}{\dd t} = \frac{L}{X q}.
$$

Near the tip, take $L = 2300\,L_\odot = 2300\times3.83\times10^{26}\unit{W} = 8.8\times10^{29}\unit{W}$. Then

$$
\frac{\dd M_\text{c}}{\dd t} = \frac{8.8\times10^{29}}{0.7\times6.3\times10^{14}}\unit{kg/s} = 2.0\times10^{15}\unit{kg/s}.
$$

Dividing by the solar mass, $1.99\times10^{30}\unit{kg}$, and multiplying by $3.16\times10^{13}\unit{s}$ per million years gives about $0.03$ solar masses per million years. At $10\,L_\odot$, low on the branch, the same formula gives $1.4\times10^{-4}$ solar masses per million years, more than 200 times slower. Since the core must grow by a few tenths of a solar mass, almost all the time on the branch is spent near its base, and the bright upper giants are rare. This is the same reason the bump is visible at all: a pause in the climb shows up as a crowd of stars.

```python
c, Lsun, Msun, Myr = 2.998e8, 3.828e26, 1.989e30, 3.156e13
q, X = 0.007 * c**2, 0.7
for L in (10, 100, 2300):
    rate = L * Lsun / (X * q) / Msun * Myr
    print(f"L = {L:5d} Lsun: core grows {rate:.1e} Msun per Myr")
```

```output
L =    10 Lsun: core grows 1.4e-04 Msun per Myr
L =   100 Lsun: core grows 1.4e-03 Msun per Myr
L =  2300 Lsun: core grows 3.2e-02 Msun per Myr
```

## Why helium ignites in a flash

Helium burns by the triple-alpha process, which needs about $10^8\unit{K}$. In an ordinary gas, nuclear burning is self-regulating: extra heat raises the pressure, the gas expands and cools, and the burning slows. In a degenerate electron gas the pressure is set by the density through the Pauli principle and hardly depends on temperature. Extra heat therefore does not expand the core; it only raises the temperature, which speeds up the triple-alpha rate, which releases more heat. The burning runs away until the temperature is high enough to lift the degeneracy, at which point the core expands and burning settles down.

The condition for degeneracy can be checked. Electrons are degenerate when their Fermi energy $p_\text{F}^2/2m_e$ exceeds $kT$, with $p_\text{F} = \hbar(3\pi^2 n_e)^{1/3}$. Setting the two equal at $T = 10^8\unit{K}$ gives $n_e = (2m_e kT)^{3/2}/(3\pi^2\hbar^3) \approx 3.6\times10^{33}\unit{m^{-3}}$, or a mass density of about $1.2\times10^7\unit{kg/m^3}$ for helium, with two nucleon masses per electron. A core of about half a solar mass is similar to a [white dwarf](../../astrophysics/compact-objects/white-dwarfs.md), whose typical mean density is about $4\times10^8\unit{kg/m^3}$, some thirty times higher, so the electrons are well into the degenerate regime. Because every degenerate core reaches ignition at nearly the same mass, almost $0.5$ solar masses, all low-mass giants end the branch at nearly the same luminosity, about $2000$ to $2500\,L_\odot$ depending on metallicity. This tip of the red giant branch, near absolute magnitude $-3$, is a standard candle used to measure distances to nearby galaxies.

## What is and is not seen

For a few seconds the core's energy production climbs to about a hundred billion times the star's normal rate, but almost none of it reaches the surface: it goes into lifting the degeneracy and expanding the core. There is no visible outburst. Afterwards the star settles with a non-degenerate helium-burning core and a hydrogen shell, becoming hotter and less luminous, and moves to the horizontal branch or red clump. A common misconception is that the flash blows the star apart; another is that all red giants have a flash, which is true only below about two solar masses. It is also wrong to think that the star stays the same mass: giants lose mass in winds, most of it shortly before the flash, and this sets where the star lands afterwards.

## Connections

The page relies on the main-sequence evolution of the [stellar evolution](../../astrophysics/stars/stellar-evolution.md) page and on degeneracy pressure as introduced for [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md). Red giants dominate the light of old systems such as [globular clusters](../clusters-and-populations/globular-clusters.md). The next stages are treated on the pages on *the horizontal branch and red clump*, *asymptotic giant branch stars* and *stellar winds and mass loss*.
