---
id: quantum-field-theory/renormalization/asymptotic-freedom
title: Asymptotic freedom
summary: Property of some gauge theories whose coupling weakens at high energy, because the beta function is negative.
prerequisites: [quantum-field-theory/renormalization/beta-functions]
tags: [quantum-field-theory, asymptotic-freedom, qcd, running-coupling, antiscreening]
aliases: [libertà asintotica]
references:
  - title: Asymptotic freedom
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Asymptotic_freedom
    license: CC-BY-SA-4.0
    note: Checked the 1973 discovery, the 2004 Nobel Prize, the roles of quarks and gluons in screening, and the limit of 16 flavours.
  - title: "Historical curiosity: how asymptotic freedom of the Yang-Mills theory could have been discovered three times before Gross, Wilczek, and Politzer, but was not"
    author: M. Shifman
    url: https://arxiv.org/abs/2203.12030
    license: CC-BY-4.0
    note: Checked the earlier calculations of 1965, 1969 and 1971 and the SU(2) coefficient 22/3.
  - title: Determination of the strong coupling and its running from measurements of inclusive jet production
    author: CMS Collaboration
    url: https://arxiv.org/abs/2412.16665
    license: CC-BY-4.0
    note: Source of 0.1176 at the Z mass and of the five measured points of table 3, up to 1.6 TeV.
  - title: "The strong coupling constant: State of the art and the decade ahead"
    author: D. d'Enterria et al.
    url: https://arxiv.org/abs/2203.08271
    license: CC-BY-4.0
    note: "Source of the value 0.328 +/- 0.013 at the tau mass (eq. 3.5); checked the coefficients 11 - 2nf/3 and 102 - 38nf/3."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The strong interaction holds quarks so firmly that none has been found alone. Yet when a proton is hit very hard, its quarks respond as if they were almost free. **Asymptotic freedom** reconciles the two facts: the strong coupling is large at low energy and shrinks, slowly and without limit, as the energy grows. "Asymptotic" refers to the limit of infinite energy, where the quarks would be free. David Gross and Frank Wilczek, and independently David Politzer, discovered in 1973 that non-abelian gauge theories have this property, and received the 2004 Nobel Prize in Physics.

The picture to keep in mind is a cloud around a charge. In electrodynamics, pairs of virtual particles **screen** it: from far away the charge looks smaller than from nearby. Gluons carry the charge to which they couple. Their cloud does the opposite and makes the charge look larger from far away. This is **antiscreening**. In quantum chromodynamics (QCD) both effects are present, and the gluons win.

Natural units $\hbar = c = 1$ are used, and $\alpha_s = g^2/4\pi$ is the strong coupling.

## Precise statement

A theory is asymptotically free if its coupling $g(\mu)$ tends to zero as the scale $\mu \to \infty$. For a coupling that starts small, this requires a [beta function](beta-functions.md) that is negative near $g = 0$. For a gauge theory with symmetry group SU($N$), described on the page *Yang–Mills theory*, and $n_f$ species of quarks,

$$
\mu\frac{\dd g}{\dd\mu} = -\frac{b_0\,g^3}{16\pi^2} + O(g^5), \qquad b_0 = \frac{11}{3}N - \frac23n_f .
$$

The quarks are assumed much lighter than $\mu$, each species being a multiplet of $N$ Dirac fields. The first term comes from the gauge fields and the second from the quarks. For QCD, $N = 3$ and

$$
b_0 = 11 - \tfrac23n_f .
$$

This is positive, and the theory asymptotically free, for $n_f \le 16$. Six flavours are known.

## Where the 11 comes from

The standard derivation adds several one-loop diagrams. The following argument obtains the same number from the energy of the vacuum in a magnetic field and shows the reason for the sign.

**From charge to magnetism.** The vacuum looks the same to all observers moving at constant velocity, so in units with $c = 1$ its electric permittivity $\epsilon$ and magnetic permeability $\mu_\text{m}$ satisfy $\epsilon\mu_\text{m} = 1$. Screening, $\epsilon > 1$, means $\mu_\text{m} < 1$: a diamagnetic vacuum. Antiscreening means a paramagnetic one. So we ask how the energy of the vacuum changes in a magnetic field.

**Levels.** Let a massless particle have charge $t$ in units of $g$, and let its spin projection along the field be $+s$ or $-s$. In a uniform field $B$ put $h = tgB > 0$. Motion across the field is quantized in Landau levels, and with a gyromagnetic factor of 2, valid here for quarks and gluons alike,

$$
E^2 = k^2 + (2n + 1)h \mp 2sh, \qquad n = 0, 1, 2, \dots
$$

where $k$ is the momentum along the field. Each level holds $h/2\pi$ states per unit area. Each mode of a bosonic field has zero-point energy $\frac12E$. Particle and antiparticle together give $E$, and the energy density of one spin state is

$$
u = \frac{1}{2\pi}\,h\sum_nF\big((n + \tfrac12)h \mp sh\big), \qquad F(x) = \int\frac{\dd k}{2\pi}\sqrt{k^2 + 2x} .
$$

**Sum minus integral.** Two corrections of order $h^2$ appear.

1. *Orbital.* The midpoint rule for an integral has the known error $h\sum F((n + \frac12)h) = \int_0^\infty F\,\dd x + \frac{h^2}{24}F'(0)$.
2. *Spin.* The shift by $\mp sh$ moves the lower limit of the integral. Averaged over the two signs, it adds $-\frac12s^2h^2F'(0)$.

The slope is $F'(0) = \int\frac{\dd k}{2\pi}\frac{1}{|k|} = \frac1\pi\ln\frac{\Lambda}{\kappa}$. Here $\Lambda$ is the cutoff at high momentum, and $\kappa \approx \sqrt h$ is the momentum below which the levels are too widely spaced for this approximation. Adding the two corrections, the energy density of one spin state changes by

$$
\Delta u = -\frac{h^2}{16\pi^2}\left[(2s)^2 - \frac13\right]\ln\frac\Lambda\kappa .
$$

The term $(2s)^2$ is **paramagnetic**: spins align with the field and lower the energy. The term $-\frac13$ is the **diamagnetism** of the orbital motion. For fermions the zero-point energy is negative, and the whole expression changes sign.

**Reading off the coupling.** In terms of $gB$, the classical field energy is $(gB)^2/2g^2$. Adding the $\Delta u$ of all particles replaces $1/g^2$ by an effective value at the scale $\kappa$:

$$
\frac{1}{g^2(\kappa)} = \frac{1}{g^2(\Lambda)} - \frac{b_0}{8\pi^2}\ln\frac\Lambda\kappa, \qquad b_0 = \sum_\text{states}(\pm)\,t^2\left[(2s)^2 - \tfrac13\right],
$$

with $+$ for bosons and $-$ for fermions. Differentiating with respect to $\ln\kappa$ gives the beta function above.

**Counting.** Take SU(2), with the field along the third generator.

- *Gauge fields.* The two others combine into one charged particle, with $t = 1$, and its antiparticle. A massless vector has $s = 1$ and two spin states: $2\,(4 - \frac13) = \frac{22}{3}$. This is $\frac{11}{3}N$ with $N = 2$.
- *One quark doublet.* Its members have $t = \pm\frac12$, with $s = \frac12$ and two spin states each: $-2\cdot2\cdot\frac14\,(1 - \frac13) = -\frac23$.
- *The electron in QED.* With $t = 1$: $-2\,(1 - \frac13) = -\frac43$, hence $\beta(e) = +e^3/12\pi^2$, as on the previous page.

For quarks too the spin term is the larger one. But fermions enter with the opposite sign, so their paramagnetism produces screening. For SU($N$) the sum of $t^2$ over the gauge fields is proportional to the [Casimir number](../../algebra/lie-groups-and-lie-algebras/casimir-operators.md) of their multiplet, which is $N$. This turns $\frac{22}{3}$ into $\frac{11}{3}N$.

The lowest gluon level has $E^2 = k^2 - h$, negative for small $k$. A uniform field is therefore unstable. This concerns momenta below $\sqrt h$ and does not affect the coefficient of the logarithm.

![Left: the first coefficient against the number of quark flavours, a straight line falling from 11 for gluons alone to 7 for the six flavours of QCD and to zero at 16.5. Right: strong coupling against energy scale, from about 0.35 at 1.4 GeV to 0.08 at 2 TeV, computed at two loops, solid, and one loop, dashed; the values from jets lie on the curve and the one from tau decays lies slightly above it](../../../figures/quantum-field-theory/renormalization/strong-coupling-running.svg)

## The running coupling and the scale Λ

At one loop the equation $\dd(1/\alpha_s)/\dd\ln\mu = b_0/2\pi$ gives

$$
\alpha_s(\mu) = \frac{\alpha_s(\mu_0)}{1 + \frac{b_0}{2\pi}\alpha_s(\mu_0)\ln(\mu/\mu_0)} = \frac{2\pi}{b_0\ln(\mu/\Lambda_\text{QCD})}, \qquad \Lambda_\text{QCD} = \mu_0\,e^{-2\pi/b_0\alpha_s(\mu_0)} .
$$

The last form contains no dimensionless coupling, only an energy $\Lambda_\text{QCD}$, at which the formula diverges. A theory of massless quarks and gluons, whose Lagrangian has no scale, has acquired one. This is called **dimensional transmutation**. The divergence itself is not physical: the formula fails before, when $\alpha_s$ is of order 1.

## Worked example

Take $\alpha_s = 0.1176$ at $M_Z = 91.19\unit{GeV}$, measured by the CMS experiment, and five flavours, so $b_0 = \frac{23}{3}$ and $b_0/2\pi = 1.220$.

**Up to $1600\unit{GeV}$.** The logarithm is $\ln(1600/91.19) = 2.865$ and

$$
\frac{1}{\alpha_s} = 8.503 + 1.220\times2.865 = 12.00, \qquad \alpha_s = 0.0833 .
$$

With the two-loop term, whose coefficient is $b_1 = 102 - \frac{38}{3}n_f$, the result is $0.0824$. CMS found $0.0821^{+0.0010}_{-0.0008}$.

**Down to the tau mass, $1.777\unit{GeV}$.** Below the mass of the bottom quark, taken as $4.18\unit{GeV}$, use four flavours. One loop gives $0.277$ and two loops $0.310$. Decays of the tau lepton give $0.328 \pm 0.013$ (quoted for three flavours), about 1.4 standard deviations above the two-loop value. Over a factor of 900 in energy the measured coupling changes by a factor of about 4.0; the two-loop calculation gives 3.8.

**The scale.** At one loop $\Lambda_\text{QCD} = 91.19\,e^{-6.97}\unit{GeV} = 86\unit{MeV}$ for five flavours. The number depends strongly on the order of the calculation, on $n_f$ and on the scheme, and values without these labels cannot be compared.

## Checks

- **Dimensions.** $h$, $E^2$ and $k^2$ are squares of energy. $\Delta u$ is an energy to the fourth power, which is an energy density.
- **Abelian limit.** Without charged vector fields the 11 is absent and only screening remains.
- **Large $n_f$.** For $n_f = 17$, $b_0 = -\frac13$: quarks win and the coupling grows with energy.

## Common mistakes and limits

- **"The strong force vanishes at short distance."** The potential between two quarks, proportional to $\alpha_s(1/r)/r$, still grows as $r \to 0$, only a little more slowly than Coulomb's.
- **"Asymptotic freedom proves confinement."** It says that the coupling grows towards low energy as long as the calculation can be trusted. For $n_f = 16$, $b_1$ is negative and the two-loop beta function has a zero at $\alpha_s = 0.042$. The coupling stops growing there, and no confinement is expected.
- **"The self-interaction of the gauge field must give antiscreening whatever the matter".** Enough matter reverses the sign.
- **Forgetting the logarithm.** The decrease is slow: doubling the energy from $M_Z$ lowers $\alpha_s$ by about $9\,\%$.

**History.** The sign had appeared earlier: Vanyashin and Terent'ev in 1965 and Khriplovich in 1969 published calculations that contain it, and 't Hooft knew it in 1971–72. The connection with the strong interaction was made in 1973.

## Connections

The property is the negative case in the classification of [beta functions](beta-functions.md). The magnetic argument uses the ideas of ordinary [diamagnetism](../../condensed-matter-physics/magnetism/diamagnetism.md). Asymptotic freedom justifies the *parton model* and makes *perturbative QCD* possible. At low energy, where the coupling is large, one needs *lattice QCD*.
