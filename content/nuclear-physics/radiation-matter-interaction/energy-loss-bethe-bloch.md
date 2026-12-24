---
id: nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch
title: "Energy loss and the Bethe-Bloch formula"
summary: "How fast a charged particle loses energy by ionizing the matter it crosses (its stopping power), and why that loss peaks just before it stops: the Bragg peak."
prerequisites: []
tags: [nuclear-physics, stopping-power, bethe-bloch, bragg-peak, ionization, range]
aliases: [formula di Bethe-Bloch, potere frenante, perdita di energia per ionizzazione]
references:
  - title: "Review of Particle Physics, ch. 34: Passage of particles through matter"
    author: "Particle Data Group (S. Navas et al.), Phys. Rev. D 110, 030001 (2024); chapter by D. E. Groom and S. R. Klein"
    url: "https://pdg.lbl.gov/2024/reviews/rpp2024-rev-passage-particles-matter.pdf"
    license: "CC-BY-4.0"
    note: "Bethe equation (34.5), K = 0.307075 MeV mol^-1 cm^2, W_max (34.4), validity 0.1 < beta gamma < 1000 to a few percent, minimum at beta gamma of 3.0 to 3.8."
  - title: "Bethe formula"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bethe_formula"
    license: "CC-BY-SA-4.0"
    note: "History (Bethe 1930 and 1932, Bloch 1933), loss falling as 1/v^2 at low speed, minimum near 3 Mc^2, Barkas, Bloch, shell and density corrections."
  - title: "Bragg peak"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bragg_peak"
    license: "CC-BY-SA-4.0"
    note: "Discovery by W. H. Bragg in 1903 with alpha particles, straggling, R. R. Wilson's 1946 proposal of proton therapy, spread-out Bragg peak."
  - title: "Stopping power (particle radiation)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stopping_power_(particle_radiation)"
    license: "CC-BY-SA-4.0"
    note: "Electronic and nuclear stopping, CSDA range as the integral of 1/S, Bethe accurate to a few percent above several hundred keV per nucleon."
  - title: "NIST PSTAR: stopping-power and range tables for protons (composition of liquid water)"
    author: "M. J. Berger, J. S. Coursey, M. A. Zucker, J. Chang (NIST)"
    url: "https://physics.nist.gov/PhysRefData/Star/Text/PSTAR.html"
    license: "public-domain"
    note: "Liquid water: density 1 g/cm^3, I = 75 eV, mass fractions of H and O; CSDA range of 150 MeV protons in water 15.77 g/cm^2."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A fast charged particle, such as a proton, an alpha particle or a muon, that enters matter does not stop at once. It ploughs through the electron clouds of the atoms, and each electron it passes gets a small electric kick. Each kick takes only a tiny part of the particle's energy, but there are enormous numbers of them per centimetre, so the particle slows down almost smoothly. The rate of that slowing, the energy lost per unit path length, is the **stopping power**. The **Bethe-Bloch formula** (often just the Bethe formula) gives it in terms of the particle's charge and speed and two properties of the material. It explains why slow particles lose energy faster than fast ones, so that the loss is largest just before the particle stops, at the **Bragg peak**, and why particles of one kind and energy all travel nearly the same distance, their **range**.

## The Bethe formula

For a particle of charge $ze$ and speed $v = \beta c$, with Lorentz factor $\gamma = 1/\sqrt{1-\beta^2}$, crossing a material of atomic number $Z$ and atomic mass $A$ (in grams per mole), the mean energy lost per unit of **mass thickness** $\rho\,\dd x$ is

$$
-\frac{1}{\rho}\frac{\dd E}{\dd x} = K z^2\,\frac{Z}{A}\,\frac{1}{\beta^2}\left[\frac12\ln\frac{2m_e c^2\beta^2\gamma^2\,W_\text{max}}{I^2} - \beta^2 - \frac{\delta(\beta\gamma)}{2}\right].
$$

The symbols are:

- $K = 4\pi N_A r_e^2 m_e c^2 = 0.307075\unit{MeV\,cm^2/mol}$, built from Avogadro's number $N_A$, the classical electron radius $r_e = e^2/(4\pi\varepsilon_0 m_e c^2) = 2.818\unit{fm}$ and the electron rest energy $m_e c^2 = 0.511\unit{MeV}$;
- $W_\text{max}$, the largest energy that can be handed to a free electron in one head-on collision,
  $$
  W_\text{max} = \frac{2m_e c^2\beta^2\gamma^2}{1 + 2\gamma m_e/M + (m_e/M)^2},
  $$
  which is close to $2m_e c^2\beta^2\gamma^2$ whenever the projectile mass $M$ is much larger than $\gamma m_e$;
- $I$, the **mean excitation energy** of the material, a weighted average of the energies needed to excite or ionize its electrons; it is measured rather than calculated, and for liquid water the NIST tables use $I = 75\unit{eV}$;
- $\delta(\beta\gamma)$, the **density-effect correction**, which matters only for highly relativistic particles.

The result is a **mass stopping power**, usually quoted in $\mathrm{MeV\,cm^2/g}$; multiplying by the density gives the loss per centimetre. Hans Bethe derived the non-relativistic formula from quantum mechanics in 1930 and the relativistic one in 1932; Felix Bloch added corrections in 1933, hence the double name. The Particle Data Group quotes it as accurate to a few per cent for $0.1 \lesssim \beta\gamma \lesssim 1000$.

Three features are worth reading off before any derivation. The particle's mass appears only inside the small correction to $W_\text{max}$: what counts is its **speed and its charge**, with the loss growing as $z^2$. The material enters mainly through $Z/A$, which is between about $0.4$ and $0.5$ for everything except hydrogen, and through $I$, which sits inside a logarithm, so in grams per square centimetre all materials stop particles roughly alike. And the prefactor $1/\beta^2$ makes slow particles lose energy fast.

## Where the formula comes from

Niels Bohr's classical argument captures the physics. Let the heavy particle fly in a straight line past a free electron at rest, at **impact parameter** $b$. The collision is short, so use the [impulse approximation](../../mechanics/newtonian-dynamics/impulse.md): the electron barely moves while the particle passes, and its momentum change is the time integral of the force. The force along the line of flight averages to zero by symmetry, while the perpendicular component $F_\perp = z e^2 b / [4\pi\varepsilon_0 (b^2 + v^2t^2)^{3/2}]$ integrates to

$$
\Delta p = \int_{-\infty}^{\infty} F_\perp\,\dd t = \frac{2 z e^2}{4\pi\varepsilon_0\, b\, v}.
$$

The energy given to the electron is $\Delta E(b) = (\Delta p)^2/2m_e = 2 z^2 r_e^2\, m_e c^2/(\beta^2 b^2)$, after writing $e^2/4\pi\varepsilon_0 = r_e m_e c^2$. In a length $\dd x$ of material with $n$ electrons per unit volume, the number of electrons with impact parameter between $b$ and $b + \dd b$ is $n\,2\pi b\,\dd b\,\dd x$. Adding up their energies,

$$
-\frac{\dd E}{\dd x} = \int_{b_\text{min}}^{b_\text{max}} \Delta E(b)\; n\,2\pi b\,\dd b = \frac{4\pi n z^2 r_e^2\, m_e c^2}{\beta^2}\,\ln\frac{b_\text{max}}{b_\text{min}}.
$$

The integral diverges at both ends, and the cut-offs carry the physics. **Far away**, the electron is bound: it orbits at some typical angular frequency $\bar\omega$ with $\hbar\bar\omega \approx I$, and if the passage takes longer than an orbit it simply follows the field back and gains nothing. The passage time is about $b/(\gamma v)$, since the field of a fast charge is squeezed along the line of flight by $\gamma$, so $b_\text{max} \approx \gamma v/\bar\omega$. **Close in**, the electron cannot be located better than its de Broglie wavelength in the particle's frame, $b_\text{min} \approx \hbar/(2\gamma m_e v)$. For a $150\unit{MeV}$ proton in water these are about $1.5\unit{nm}$ and $3\times10^{-4}\unit{nm}$. The ratio is

$$
\frac{b_\text{max}}{b_\text{min}} \approx \frac{2\gamma^2 m_e v^2}{\hbar\bar\omega} = \frac{2 m_e c^2\beta^2\gamma^2}{I}.
$$

Finally, $n = \rho N_A Z/A$ electrons per unit volume, so $4\pi n r_e^2 m_e c^2 = \rho K Z/A$, and the classical estimate becomes $K z^2 (Z/A)\beta^{-2}\ln(2m_e c^2\beta^2\gamma^2/I)$ per unit mass thickness. With $W_\text{max} \approx 2m_e c^2\beta^2\gamma^2$ this is exactly the logarithm of the Bethe formula. Bethe's quantum calculation, which treats each collision as a transition between atomic states, confirms this structure and supplies the extra $-\beta^2$.

Two checks follow from the derivation. Collisions with **nuclei** are left out: a nucleus of charge $Ze$ gets a momentum kick $Z$ times larger, but the energy $(\Delta p)^2/2M_N$ has the much larger nuclear mass $M_N$ below it, so it is $Z^2 m_e/M_N$ times the energy given to one electron. Compared with the $Z$ electrons of the same atom together, the nucleus takes a fraction $Zm_e/M_N$, about $1/3600$ for oxygen, so electrons do almost all the stopping. **Dimensions**: $K$ has units $\mathrm{MeV\,cm^2/mol}$ and $Z/A$ units $\mathrm{mol/g}$, so the product is $\mathrm{MeV\,cm^2/g}$, an energy per mass thickness, as it must be.

## The shape of the curve

The left panel of the figure plots the formula for protons in water. At low speed the $1/\beta^2$ factor dominates and the loss climbs steeply as the particle slows. It reaches a broad **minimum** at $\beta\gamma \approx 3$, about $2\unit{MeV\,cm^2/g}$ in water; a particle near this minimum is called **minimum ionizing**, and most cosmic-ray muons reaching sea level are not far from it. Beyond it the logarithm makes the loss rise slowly, the **relativistic rise**, because the flattened field of the particle reaches electrons farther away. In a dense material the field polarizes the medium and is partly screened; the term $\delta$ takes this into account and flattens the rise into a plateau, which is left out of the curve in the figure but must be kept for highly relativistic particles.

The formula also fails at the other end. Below a few hundred keV per nucleon the particle is slow enough to pick up electrons from the medium, so its effective charge falls below $ze$, and the inner-shell electrons no longer behave as free. The **shell**, **Barkas** (proportional to $z^3$) and **Bloch** (proportional to $z^4$) corrections repair part of this; below that, tabulated stopping powers are used.

![Left: mass stopping power of protons in liquid water from the Bethe formula against $\beta\gamma$, with kinetic energies of 1 MeV, 100 MeV and 10 GeV marked along the top. It falls as $1/\beta^2$, has a minimum of about 2.0 MeV cm²/g near $\beta\gamma \approx 3.3$ and then rises slowly (the density-effect correction is left out). Right: stopping power against depth for a 150 MeV proton in water: a flat plateau, then the Bragg peak just before the range of 15.8 cm, without straggling (dashed) and averaged over Bohr's range straggling (solid).](../../../figures/nuclear-physics/radiation-matter-interaction/bethe-stopping-power-and-bragg-peak.svg)

## Range and the Bragg peak

Because the energy loss is nearly continuous, the path length needed to stop a particle of initial kinetic energy $T_0$ follows by adding up the distance for each slice of energy. This **continuous slowing-down approximation (CSDA) range** is

$$
R(T_0) = \int_0^{T_0} \frac{\dd T}{S(T)}, \qquad S = -\frac{\dd E}{\dd x}.
$$

As the particle slows, $S$ grows, so the last few millimetres of the track take the most energy per unit length. The plot of stopping power against depth, the **Bragg curve**, therefore has a long low plateau and a sharp peak at the end of the range, followed by a steep fall to zero. William Henry Bragg found this peak in 1903 with alpha particles from radium. X-rays behave completely differently: a photon beam loses intensity exponentially, with no end of range (see *Photon attenuation*).

Real particles do not all stop at the same depth. The number of collisions and the energy taken in each fluctuate, so ranges are spread out around the mean, an effect called **range straggling**. Each particle loses energy in very many independent collisions, so by the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md) the spread is close to a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md). Bohr's estimate of the variance, with its relativistic factor, of the energy loss per unit mass thickness is $K m_e c^2 z^2 (Z/A)\,(1-\beta^2/2)/(1-\beta^2)$, and adding these variances along the track gives the spread of the range.

## Worked example: a 150 MeV proton in water

Take $T = 150\unit{MeV}$ and $Mc^2 = 938.27\unit{MeV}$. Then

- $\gamma = 1 + T/Mc^2 = 1.1599$, $\beta^2 = 1 - 1/\gamma^2 = 0.2567$ ($\beta = 0.507$), $\beta^2\gamma^2 = 0.3453$;
- $W_\text{max} = 0.3524\unit{MeV}$, almost the same as $2m_e c^2\beta^2\gamma^2 = 0.3529\unit{MeV}$, because the proton is $1836$ times heavier than the electron;
- prefactor $K\,(Z/A)/\beta^2 = 0.307075 \times 0.5551 / 0.2567 = 0.664\unit{MeV\,cm^2/g}$, with $Z/A = 10/18.015\unit{mol/g}$ for water;
- bracket: $\tfrac12\ln[2 \times 0.511 \times 0.3453 \times 0.3524 / (75\times10^{-6})^2] - 0.257 = \tfrac12\ln(2.21\times10^{7}) - 0.257 = 8.456 - 0.257 = 8.20$.

So $S/\rho = 0.664 \times 8.20 = 5.45\unit{MeV\,cm^2/g}$: the proton loses about $5.4\unit{MeV}$ in its first centimetre of water. Integrating $1/S$ numerically from $150\unit{MeV}$ down to $1\unit{MeV}$ gives $R = 15.77\unit{cm}$; the last megaelectronvolt adds only a few hundredths of a millimetre, so the uncertainty of the formula at low energy hardly matters. The NIST PSTAR tables give $15.77\unit{g/cm^2}$, the same to the quoted digits. Adding up Bohr's variance along the track gives a range straggling of $\sigma_R \approx 0.17\unit{cm}$, about $1.1\,\%$ of the range, which is why the solid curve of the figure has a rounded peak, about $1\unit{cm}$ wide at half its height.

## Checks

- **Scaling with charge and mass.** An alpha particle ($z = 2$) moving at the same speed as the proton, $150\unit{MeV}$ per nucleon, has four times the stopping power, $21.8\unit{MeV\,cm^2/g}$. Since $S$ depends only on speed, $\dd T = M c^2\,\dd(\gamma)$ makes the range scale as $M/z^2$: the alpha particle has four times the mass and four times $z^2$, so the same range, while a deuteron of the same speed goes twice as far.
- **Range-energy law.** If the logarithm were constant, $S \propto 1/T$ at low speed would give $R \propto T^2$. The slow growth of the logarithm softens this: the computed ranges $4.07\unit{cm}$ at $70\unit{MeV}$ and $15.77\unit{cm}$ at $150\unit{MeV}$ give $R \propto T^{1.78}$ in between.
- **Validity.** For the proton above, $\beta\gamma = 0.59$, well inside the range where the formula holds.

## Common mistakes

- **Thinking heavier particles lose more energy.** At the same speed a muon, a pion and a proton of the same charge lose energy at the same rate. At the same *kinetic energy* the heavier particle is slower and loses more.
- **Using the formula for electrons.** An electron hit by an electron can lose up to half its energy in one collision, the two are identical particles, and at high energy it loses more by bremsstrahlung than by ionization. The Bethe formula for heavy particles does not apply as written.
- **Reading the mean loss as the typical loss.** In a thin layer, rare hard collisions produce fast electrons (delta rays) that pull the mean above the most probable loss, which follows the asymmetric Landau-Vavilov distribution.
- **Forgetting nuclear reactions.** Protons of therapy energies sometimes undergo nuclear interactions, which remove them from the beam; the Bethe formula describes only the electronic stopping of those that survive.

## Connections

The derivation is a cousin of [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md), seen from the other side: there the light projectile is deflected by a heavy nucleus, here the heavy projectile kicks light electrons. The stopping power links straight into [dosimetry](../../medical-physics/medical-physics/radiation-dosimetry.md), where the ratio of stopping powers of water and air converts ionization-chamber readings into dose, and into *hadron therapy*, which places the Bragg peak of protons or carbon ions inside a tumour; Robert R. Wilson proposed this use in 1946, and summing peaks of different energies into a *spread-out Bragg peak* covers a whole tumour. The companion page *Photon attenuation* treats the uncharged radiation that loses energy in single, all-or-nothing events instead. In particle detectors, measuring both momentum and energy loss tells a pion from a kaon or a proton.
