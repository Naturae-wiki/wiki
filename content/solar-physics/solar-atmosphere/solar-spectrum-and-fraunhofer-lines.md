---
id: solar-physics/solar-atmosphere/solar-spectrum-and-fraunhofer-lines
title: The solar spectrum and Fraunhofer lines
summary: The continuum and absorption lines of sunlight, line formation in the photosphere and what the lines reveal.
prerequisites: [solar-physics/solar-atmosphere/solar-photosphere, astrophysics/observational-foundations/astronomical-spectroscopy]
tags: [solar-physics, spectroscopy, absorption-lines, photosphere, line-formation]
aliases: [spettro solare, righe di Fraunhofer]
references:
  - title: Fraunhofer lines
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fraunhofer_lines
    license: CC-BY-SA-4.0
    note: Source of the letters, elements and wavelengths of the lines, and of the work of Wollaston, Fraunhofer, Kirchhoff and Bunsen.
  - title: Compendium solar spectrum formation
    author: Robert J. Rutten
    url: https://arxiv.org/abs/2103.02369
    license: CC-BY-SA-4.0
    note: Checked the strongest optical lines, the crowding of iron lines in the violet, the metal edges, scattering in strong lines, the calcium core reversals and the absence of helium lines.
  - title: "Astronomy 2e, Spectroscopy in Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59793/index.cnxml
    license: CC-BY-4.0
    note: Checked Wollaston's interpretation in 1802 and Kirchhoff's identification of sodium.
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked the composition by mass, Payne-Gaposchkin's thesis, the discovery of helium and the motion of granules.
  - title: "Astronomy 2e, The Solar Cycle"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Source of the rotation period of 25 days at the equator.
  - title: Convective characteristics of Fe I lines across the solar disc
    author: M. Ellwarth, B. Ehmann, S. Schäfer, A. Reiners
    url: https://arxiv.org/abs/2310.15782
    license: CC-BY-4.0
    note: Checked that granulation gives absorption lines a net blueshift, larger for weaker lines than for the deepest ones.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Spread sunlight with a good spectrograph and the rainbow turns out to be full of gaps. Thousands of narrow dark lines cross it, some faint, some almost black. Most of them mark a wavelength at which atoms, or a few kinds of molecule, in the [photosphere](solar-photosphere.md) absorb more strongly than the gas around them.

A dark line is best thought of as a view of a higher, cooler level of the Sun. In the clear colours between the lines we look down to the deep photosphere. In a line the gas is more opaque, our view stops higher up, and there it is cooler and gives less light. A spectrum is therefore more than a list of elements. It is a set of soundings at different heights, and each line also carries the marks of the motion and temperature of its own layer.

## The continuum

The smooth background, or **continuum**, is roughly that of a black body at the effective temperature, $5772\unit K$. Such a body has its maximum per unit wavelength at $502\unit{nm}$. It would emit 12 percent of its power below $400\unit{nm}$, 37 percent between $400$ and $700\unit{nm}$ and 51 percent at longer wavelengths.

The Sun departs from it in a way the photosphere explains. At each wavelength we see down to optical depth 1, and that lies at a different temperature for each opacity. Near $1.6\unit{\mu m}$ the negative hydrogen ion absorbs least, and we see somewhat hotter gas. Below $400\unit{nm}$ two things happen. Metals such as magnesium, silicon and iron absorb by ionization, and the lines of iron become so numerous that they overlap into a veil, the **line haze**. The ultraviolet Sun is consequently fainter than the black body.

## The lines and their letters

William Wollaston noticed some dark gaps in 1802 and took them for natural borders between colours. Joseph Fraunhofer mapped more than 570 from 1814 onwards and gave letters to the most prominent. The letters are still in use, although they say nothing about the origin. Around 1859 Gustav Kirchhoff and Robert Bunsen matched them with the bright lines of heated elements, and sodium was among the first to be recognised in the Sun.

| Letter | Wavelength (nm) | Origin |
|---|---|---|
| K, H | 393.4, 396.8 | ionized calcium, $\mathrm{Ca^+}$ |
| G | about 430.8 | iron, calcium and the molecule CH |
| F | 486.1 | hydrogen, H$\beta$ |
| b | 516.7 to 518.4 | mostly magnesium |
| E | 527.0 | iron |
| D | 589.0, 589.6 | sodium |
| C | 656.3 | hydrogen, H$\alpha$ |
| B, A | 686.7, 759.4 | oxygen in the Earth's atmosphere |

![The main Fraunhofer lines on the Planck curve for 5772 K. Solid lines are formed in the Sun, the two dashed ones in the air above the observer. The curve is the ideal black body, and real lines have various depths and widths.](../../../figures/solar-physics/solar-atmosphere/fraunhofer-lines-map.svg)

The last row needs care. Lines added by our own air are called **telluric**. They deepen when the Sun is low and its light crosses more air. They also stay fixed in wavelength, while the solar ones shift between the approaching and the receding edge of the rotating Sun.

## A line profile from the limb law

At a distance $\Delta\lambda$ from the centre of a line, let the line opacity be $\eta$ times that of the continuum, where $\eta$ depends on $\Delta\lambda$ but, for simplicity, not on depth. If $\tau$ is the optical depth in the continuum, the total one is $t=(1+\eta)\tau$. At the centre of the disc, in local thermodynamic equilibrium,

$$
I(\Delta\lambda)=\int_0^\infty S\!\left(\frac{t}{1+\eta}\right)e^{-t}\,\dd t .
$$

The page on the photosphere found the source function from limb darkening, $S=I_c\,(a_0+a_1\tau+\frac12a_2\tau^2)$, with $I_c$ the central continuum intensity and $a_0=0.30$, $a_1=0.93$, $a_2=-0.23$ at $550\unit{nm}$. Put $\tau=t/(1+\eta)$ and use $\int_0^\infty t^ke^{-t}\dd t=k!$. The factor $\frac12$ cancels against $2!$, and

$$
\frac{I(\Delta\lambda)}{I_c}=a_0+\frac{a_1}{1+\eta}+\frac{a_2}{(1+\eta)^2}.
$$

This is the limb-darkening law with $\mu$ replaced by $1/(1+\eta)$. Looking into a line at the centre of the disc is like looking at the continuum near the edge: in both cases the view stops higher.

- $\eta=0$: the ratio is $1$, the continuum.
- $\eta=1$: $0.300+0.465-0.058=0.71$.
- $\eta=10$: $0.300+0.085-0.002=0.38$.
- $\eta\to\infty$: the ratio tends to $0.30$, the brightness of the top layer, and not to zero.

![Left: profiles computed from the formula for a line opacity of 1, 30 and 3000 times the continuum at the centre, with illustrative Doppler and damping widths. A weak line grows deeper, a stronger one saturates, and a very strong one grows wide wings. Right: the source function of the photosphere; the continuum, the wing and the core of a line sample it at smaller and smaller depths.](../../../figures/solar-physics/solar-atmosphere/line-profile-formation.svg)

The dependence of $\eta$ on $\Delta\lambda$ has two parts. The random motions of the atoms give a bell-shaped core. The finite lifetime of the atomic levels, shortened by collisions, gives faint wings that fall only as $1/\Delta\lambda^2$. In most lines the wings are too weak to notice. In lines like H and K the opacity at the centre is so enormous that even its far wings exceed the continuum, and the line becomes broad.

## Why calcium beats hydrogen

The K line is much stronger than H$\alpha$, although the Sun has several hundred thousand hydrogen atoms for each one of calcium. Let us compute it at a typical level, where the photosphere model of that page gives $T=5190\unit K$, hence $k_BT=0.447\unit{eV}$, and $n_e=7.6\times10^{18}\unit{m^{-3}}$.

**Hydrogen.** H$\alpha$ is absorbed by atoms in the level $n=2$, at $10.2\unit{eV}$: $n_2/n_1=4e^{-10.2/0.447}=5\times10^{-10}$.

**Calcium.** Its first ionization takes only $6.11\unit{eV}$. The Saha equation has the prefactor $(2\pi m_ek_BT/h^2)^{3/2}=9.0\times10^{26}\unit{m^{-3}}$. The statistical factor is twice the ratio of the weights of ion and atom, about $2\times2.2$, where the $2.2$ includes a low excited level of the ion. So

$$
\frac{n(\mathrm{Ca^+})}{n(\mathrm{Ca})}=\frac{4.4\times9.0\times10^{26}}{7.6\times10^{18}}\,e^{-6.11/0.447}\approx600 .
$$

Practically all calcium is singly ionized. The second ionization, at $11.9\unit{eV}$, is negligible. The K line starts from the ground level of the ion, which holds $2/2.2$, or about 90 percent, of the ions.

**Comparison.** With one calcium atom for $5\times10^5$ of hydrogen, the absorbers of K outnumber those of H$\alpha$ by $0.9\times2\times10^{-6}/(5\times10^{-10})\approx3600$. The calcium line wins by excitation and not by abundance. Helium is the extreme case. It makes up about a quarter of the solar mass, but its visible lines start from levels some $21\unit{eV}$ up, with a Boltzmann factor of $4\times10^{-21}$ here. The photosphere shows practically no helium lines. The element was found in 1868 through a yellow emission line of the *chromosphere*.

## What the lines reveal

**Composition.** With temperature and pressure known, line strengths give the number of atoms. In 1925 Cecilia Payne-Gaposchkin did this for stars, taking excitation and ionization into account, and found hydrogen and helium vastly more abundant than all the rest. By mass the Sun is about 73 percent hydrogen, 25 percent helium and 2 percent everything else.

**Velocity.** At the equator the Sun turns once in about 25 days, so its edge moves at $2\pi\times6.96\times10^5\unit{km}/(2.16\times10^6\unit s)=2.0\unit{km/s}$. An iron line at $617.3\unit{nm}$ is displaced by $617.3\times2.0/(3.0\times10^5)=0.0042\unit{nm}$, to the blue at the approaching edge and to the red at the other. This is about the width that thermal motion alone gives such a line, $2.1\unit{km/s}$ between half-depth points for iron at $5190\unit K$.

**Convection.** The bright centres of granules rise and the dark lanes sink. The bright gas contributes more light, so an average over many granules leaves most weak lines slightly shifted to the blue and asymmetric.

**Gravity.** Light loses energy climbing out of the Sun. The shift is $GM/(Rc^2)=2.12\times10^{-6}$, equivalent to a recession of $0.64\unit{km/s}$. Together with the convective shift it must be allowed for when absolute velocities are wanted.

**Magnetism.** In a magnetic field many lines split into polarized components, the basis of *solar magnetography*.

## Checks and limits

- **No gradient, no line.** With $a_1=a_2=0$ the ratio is 1 for every $\eta$. Limb darkening and dark lines have the same cause.
- **Towards the limb.** At an angle with cosine $\mu$, every $1/(1+\eta)$ is multiplied by $\mu$. For $\mu\to0$ line and continuum both tend to $a_0$, so in this model the lines fade at the edge.
- **Equilibrium fails in strong cores.** The sodium D and calcium lines are darker at the centre than $0.30$. High up the gas is thin, and atoms scatter photons more often than collisions create them. The source function then drops below the Planck function, because photons escape into space. In H and K a weak brightening appears inside the dark core, a sign of hotter gas above the photosphere.

## Common mistakes

- **"Dark lines contain no light."** They are dark by contrast. Seen alone, the core of a line with 30 percent of the continuum would be dazzling.
- **"A cool shell lies over a hot surface."** There is no separate absorbing layer. Continuum and lines form in the same gas, at overlapping heights.
- **"The strongest lines belong to the commonest elements."** Calcium and helium show the opposite.

## Connections

The page combines the [solar photosphere](solar-photosphere.md) with the tools of [astronomical spectroscopy](../../astrophysics/observational-foundations/astronomical-spectroscopy.md), and applies to the Sun the general theory of [stellar atmospheres](../../astrophysics/stars/stellar-atmospheres.md). Turning line strengths into precise numbers is the subject of *solar chemical abundances*, and the line cores lead upwards to *the chromosphere and transition region*.
