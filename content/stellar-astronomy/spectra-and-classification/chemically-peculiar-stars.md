---
id: stellar-astronomy/spectra-and-classification/chemically-peculiar-stars
title: Chemically peculiar stars
summary: Stars whose spectra show odd surface abundances, the Am, Ap and mercury-manganese stars of the upper main sequence and the barium, CH and S stars, and the diffusion, magnetic and mass-transfer processes that make their surfaces unlike their interiors.
prerequisites: [stellar-astronomy/spectra-and-classification/luminosity-classes-and-the-mk-system]
tags: [stellar-astronomy, spectroscopy, abundances, stellar-classification]
aliases: [stelle chimicamente peculiari, stelle Ap, stelle al bario]
references:
  - title: "Variability and stellar pulsation incidence in Am/Fm stars using TESS and Gaia data"
    author: Durfeldt-Pedros et al.
    url: https://arxiv.org/abs/2408.11657
    license: CC-BY-4.0
    note: Checked the Am abundance pattern, diffusion with settling and levitation, rotation below 120 km/s, binary fractions of Am and HgMn stars, and the magnetic spots and elements of Ap stars.
  - title: "Chemical Signatures of AGB Mass Transfer in Gaia White Dwarf Companions"
    author: Yamaguchi, El-Badry, Reggiani, Andrae, Shahaf
    url: https://arxiv.org/abs/2512.07972
    license: CC-BY-4.0
    note: Checked that barium stars are s-process-rich stars polluted by an AGB companion now a white dwarf, that barium dwarfs exist, and the link to carbon-rich CEMP-s stars.
  - title: "The Solar Cycle (Astronomy 2e, The Sun: A Garden-Variety Star)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Checked the Zeeman effect, line splitting proportional to field strength, as the way magnetic fields are measured.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Most stellar spectra can be placed on the grid of the MK system by two numbers, temperature and luminosity, and the composition of a star is then a third, slowly varying parameter. Some stars refuse. Their spectra show lines of certain elements far stronger or weaker than any normal star of the same type: calcium too weak, strontium or europium too strong, mercury lines where none should be, or barium and carbon in a giant that is too young to have made them. These are the **chemically peculiar stars**. The key idea is that in most of them the peculiarity is only skin deep. The interior has ordinary composition; something sorts or adds atoms in the thin outer layers that we see. Three processes do this: atomic diffusion in a very calm atmosphere, the same diffusion organised by a strong magnetic field, and pollution by a companion star.

## The classes

On the upper main sequence, spectral types late B to early F, the peculiar stars are common: among A-type stars about 30 per cent show some peculiarity. The **Am stars** (and their cooler relatives, the Fm stars) have weak lines of calcium and scandium and strong lines of metals such as zinc, strontium, yttrium, zirconium and barium. A telltale sign is that their calcium K line suggests an earlier type than their metal lines do, so they cannot be given a single MK type. They rotate slowly, below about $120\unit{km/s}$, and some 60 to 70 per cent are in binaries, where tides have braked their spin.

The **mercury-manganese (HgMn) stars** are late B stars with strong lines of ionised mercury and manganese. They can be seen as the hotter counterparts of Am stars, are also slow rotators, and about two thirds are binaries. Like Am stars they show no strong, ordered magnetic field.

The **Ap stars** (and the hotter Bp stars) have strong, organised magnetic fields and rotate slowly. Their spectra show overabundances of chromium, strontium and rare-earth elements such as europium. The line strengths vary periodically as the star rotates, because the elements are concentrated in patches on the surface.

Finally, among cool stars, the **barium stars**, **CH stars** and many **S stars** show excess s-process elements such as barium, strontium and zirconium, and often carbon. These stars are mostly giants or dwarfs that are not in the [asymptotic giant branch](../evolved-stars/asymptotic-giant-branch-stars.md) phase, so they cannot have made these elements themselves.

## Atomic diffusion: settling against radiative levitation

In a star with no strong mixing, atoms of each element drift relative to the hydrogen. Gravity pulls heavy atoms down. Radiation pushes up on any ion that absorbs strongly in the part of the spectrum where the flux is large. The net acceleration of an ion of element $i$ is

$$
a_i = g_{\text{rad},i} - g, \qquad g_{\text{rad},i} = \frac{\kappa_i F}{c},
$$

where $g = GM/R^2$ is the surface gravity, $F$ is the radiative flux in $\mathrm{W/m^2}$, $c$ is the speed of light and $\kappa_i$ is the effective opacity per unit mass of the element's ions, in $\mathrm{m^2/kg}$. Units: $\mathrm{(m^2/kg)(W/m^2)/(m/s)} = \mathrm{m/s^2}$, an acceleration as required. Elements whose ions have many strong lines near the flux maximum and few ions to share the photons can have $g_{\text{rad}} > g$ and are pushed up; elements whose relevant ions have few lines, or whose lines are saturated, sink. The resulting drift is very slow, so it only shows if nothing stirs the layers for a long time.

That is why the peculiar stars cluster where they do. Stars of types A and late B have only thin outer convection zones, and a slow rotator also lacks strong rotational mixing. In such a calm atmosphere, helium, calcium and scandium settle and some metals are levitated, giving the Am pattern. In a rapid rotator, mixing erases the effect, which is why normal A stars are on average faster rotators than Am stars.

## Magnetic fields and spots

In an Ap star the field adds two things. It suppresses convection and turbulence, so diffusion works even more cleanly, and it channels the motion of ions, which move easily along field lines but not across them. Elements therefore pile up in patches whose shape follows the field geometry. If the magnetic axis is tilted to the rotation axis, an observer sees different patches as the star turns, and the line strengths and the measured field vary with the rotation period.

The fields are measured with the Zeeman effect: in a field $B$ an atomic level splits into sublevels separated by about $\mu_\text{B}B$, where $\mu_\text{B} = e\hbar/(2m_e)$ is the Bohr magneton. The corresponding line splitting in frequency is $\Delta\nu = eB/(4\pi m_e)$ for a normal Zeeman triplet, and in wavelength

$$
\Delta\lambda = \frac{\lambda^2}{c}\,\Delta\nu = \frac{e\,\lambda^2 B}{4\pi m_e c}.
$$

![Three ways a stellar surface becomes chemically peculiar. Left, in a calm, slowly rotating atmosphere gravity makes helium, calcium and scandium sink while radiation lifts some metals, as in Am and mercury-manganese stars. Centre, in an Ap star a strong field tilted to the rotation axis gathers chromium, strontium and rare earths into spots, so the lines vary as the star turns. Right, an AGB star transfers carbon and s-process elements to its companion, which later appears as a barium star orbiting a white dwarf.](../../../figures/stellar-astronomy/spectra-and-classification/peculiar-star-mechanisms.svg)

## Worked example: levitation and Zeeman splitting

Take an illustrative A star of 2 solar masses, radius 2 solar radii and effective temperature $9000\unit{K}$. Its surface gravity is $g = GM/R^2 = (6.674\times10^{-11})(3.98\times10^{30})/(1.39\times10^9)^2 = 137\unit{m/s^2}$, or $\log g = 4.14$ in the cgs units used by spectroscopists. The surface flux is $F = \sigma T^4 = 5.67\times10^{-8}\times9000^4 = 3.72\times10^8\unit{W/m^2}$, so $F/c = 1.24\unit{Pa}$. Free electrons, with the Thomson opacity of ionised hydrogen, $\sigma_\text{T}/m_p = 0.040\unit{m^2/kg}$, feel only $g_\text{rad} = 0.049\unit{m/s^2}$, far below gravity: the star is not close to blowing off its atmosphere. An ion is levitated only if its effective opacity exceeds $gc/F = 137/1.24 = 110\unit{m^2/kg}$, more than two thousand times the electron value. Strong resonance lines can provide that for a trace element, because the photons in its lines are shared among very few absorbers; abundant elements saturate their lines and cannot.

For the Zeeman effect, the constant $e/(4\pi m_e c)$ equals $46.7\unit{m^{-1}\,T^{-1}}$. A field of $1\unit{T}$, an illustrative value for a strongly magnetic Ap star, splits a line at $500\unit{nm}$ by $46.7\times(5\times10^{-7})^2\times1 = 1.17\times10^{-11}\unit{m} = 0.012\unit{nm}$. That is small but measurable in a slowly rotating star with sharp lines; in a fast rotator the rotational broadening would swamp it, which is one more reason the strongly magnetic stars are found among the slow rotators.

## Mass transfer: barium, CH and S stars

The barium stars have a different cause. Their s-process elements and carbon were made in a companion that went through the AGB phase, dredged them up and passed some of its envelope to the present star by wind or overflow. The companion is now a white dwarf, often too faint to see directly, and its presence is shown by the orbital motion of the peculiar star. Barium dwarfs, main-sequence stars with the same signature, confirm that the material was accreted rather than made inside. At low metallicity the same process gives carbon-enhanced metal-poor stars rich in s-process elements, which are closely related.

S stars come in two kinds. *Intrinsic* S stars are thermally pulsing AGB stars that make their own s-process elements. *Extrinsic* S stars are binaries polluted like barium stars.

## Checks and misconceptions

The electron estimate above is a useful check on the whole picture: if radiation lifted everything equally, it would lift the most abundant particles too, and the star would be close to its Eddington limit. A main-sequence A star is far from that limit, so levitation must be selective, which is exactly what produces anomalies of single elements rather than a uniform change.

The commonest misconception is that a peculiar spectrum means a peculiar star: that an Am star was born with extra zinc and too little calcium. For diffusion and magnetic stars the bulk composition is normal and only a thin layer is altered; for barium stars the extra elements were imported. Nor does "peculiar" mean rare: among A stars these spectra are common. Finally, carbon stars are not all of one kind: some are AGB stars making their own carbon, others, like CH stars and carbon dwarfs, were polluted by a companion.

## Connections

The classes here are extensions of the spectral types and [luminosity classes of the MK system](luminosity-classes-and-the-mk-system.md), which assume normal composition, and of the [Harvard classification](harvard-spectral-classification.md). The nuclear source of barium and carbon is treated with [asymptotic giant branch stars](../evolved-stars/asymptotic-giant-branch-stars.md), and the white dwarf companions with [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md). Slow rotation, central to the diffusion picture, connects to [stellar rotation](../rotation-and-magnetism/stellar-rotation.md).
