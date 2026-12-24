---
id: physical-chemistry/electrochemistry/debye-huckel-theory
title: "Debye-Hückel theory"
summary: "The ionic atmosphere around each ion in a dilute electrolyte and the limiting law for activity coefficients that follows from it."
prerequisites: [physical-chemistry/electrochemistry/activity-and-ionic-strength]
tags: [physical-chemistry, electrochemistry, debye-huckel, ionic-atmosphere, activity-coefficients, screening]
aliases: [teoria di Debye-Hückel, atmosfera ionica, legge limite di Debye-Hückel]
references:
  - title: "Debye–Hückel theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Debye%E2%80%93H%C3%BCckel_theory"
    license: "CC-BY-SA-4.0"
    note: "Publication in 1923, assumptions of the model, proportionality to the square root of I, constant 0.51 for water at 25 °C, range of validity and limitations."
  - title: "Theoretical Mean Activity Coefficients of Strong Electrolytes in Aqueous Solutions from 0 to 100 °C"
    author: "Walter J. Hamer"
    url: "https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds24.pdf"
    license: "public-domain"
    note: "NSRDS-NBS 24 (1968). Constants at 25 °C on the molar scale: A = 0.5116 and B = 3.292 per nm, against 0.511 and 3.289 computed here."
  - title: "Traceable Values for Activity and Osmotic Coefficients in Aqueous Sodium Chloride Solutions at Temperatures from 273.15 to 373.15 K up to the Saturated Solutions"
    author: "Lauri J. Partanen, Jaakko I. Partanen"
    url: "https://acris.aalto.fi/ws/portalfiles/portal/53170593/acs.jced.0c00402.pdf"
    license: "CC-BY-4.0"
    note: "Equation fitted to measurements on NaCl at 25 °C, valid up to about 0.2 mol/kg, used as the experimental curve."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In a salt solution a cation has, on average, slightly more anions than cations around it. No anion stays there for long: thermal motion mixes everything continually. But if one could follow the cation and average over time, a faint cloud of negative charge would appear, denser near the ion and fading outwards. Every anion likewise has a positive cloud. This cloud is the **ionic atmosphere**.

An ion inside a cloud of opposite charge has a lower energy than it would have alone. Lower energy means a lower chemical potential, hence an [activity coefficient](activity-and-ionic-strength.md) below 1. Peter Debye and Erich Hückel turned this picture into a calculation in 1923, and obtained without any adjustable parameter the behaviour of all electrolytes at high dilution.

## The model

- The electrolyte is fully dissociated into ions, treated as point charges $z_ie$ with $e$ the elementary charge.
- The solvent is a continuous medium. Its only property is the permittivity $\varepsilon = \varepsilon_r\varepsilon_0$, in $\mathrm{F/m}$; for water at $25\,^\circ\mathrm{C}$, $\varepsilon_r = 78.4$.
- The interactions between ions are Coulombic, and weak compared with the thermal energy $k_\mathrm{B}T$ ($k_\mathrm{B}$ is the Boltzmann constant).
- The many moving neighbours of an ion are replaced by their average, a smooth charge density with spherical symmetry.

## The potential around an ion

Place one ion of charge $z_je$ at the origin, and let $\psi(r)$ be the average electric potential at the distance $r$.

**Distribution of the other ions.** An ion of kind $i$ at $r$ has the potential energy $z_ie\psi$. By Boltzmann's law its number density is

$$
n_i(r) = n_i\,e^{-z_ie\psi/k_\mathrm{B}T}
$$

where $n_i$ is the average value in the solution. The charge density is $\rho = \sum_iz_ie\,n_i(r)$.

**Linearisation.** For $|z_ie\psi|\ll k_\mathrm{B}T$ use $e^{-x}\approx1-x$:

$$
\rho \approx \sum_iz_ie\,n_i - \frac{e^2}{k_\mathrm{B}T}\Big(\sum_in_iz_i^2\Big)\psi
$$

The first sum is zero, because the solution as a whole is neutral. With $n_i = N_\mathrm{A}c_i$ ($c_i$ in $\mathrm{mol/m^3}$), the second contains twice the ionic strength, $\sum_in_iz_i^2 = 2N_\mathrm{A}I$. It is here that $I$ enters, with its squared charges.

**Poisson's equation.** Potential and charge are related by the [Poisson equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), $\nabla^2\psi = -\rho/\varepsilon$. For spherical symmetry

$$
\frac1r\frac{\dd^2(r\psi)}{\dd r^2} = \kappa^2\psi, \qquad \kappa^2 = \frac{2N_\mathrm{A}e^2I}{\varepsilon k_\mathrm{B}T}
$$

(This $\kappa$ is an inverse length, not the conductivity.) So $r\psi$ is a combination of $e^{-\kappa r}$ and $e^{+\kappa r}$. The second grows without limit and is excluded. Close to the ion the potential must become that of the bare charge, which fixes the coefficient:

$$
\psi(r) = \frac{z_je}{4\pi\varepsilon r}\,e^{-\kappa r}
$$

The exponential is the effect of the atmosphere. It *screens* the ion.

## The size of the atmosphere

The length $1/\kappa$ is the **Debye length**, the same quantity that describes [screening in a plasma](../../plasma-physics/basic-concepts/debye-length.md). For water at $25\,^\circ\mathrm{C}$ the constants give

$$
\frac1\kappa = \frac{0.304\unit{nm}}{\sqrt{I/(1\unit{mol/L})}}
$$

that is $9.6\unit{nm}$ at $0.001$, $3.0\unit{nm}$ at $0.01$ and $0.96\unit{nm}$ at $0.1\unit{mol/L}$.

Where is the charge of the atmosphere? A shell between $r$ and $r+\dd r$ contains $4\pi r^2\rho\,\dd r$ with $\rho = -\varepsilon\kappa^2\psi$, hence $-z_je\,\kappa^2r\,e^{-\kappa r}\,\dd r$. Integrated from $0$ to $\infty$ this gives $-z_je$: the atmosphere carries exactly the charge that compensates the ion. The function $r\,e^{-\kappa r}$ has its maximum at $r = 1/\kappa$, as the left panel shows. The Debye length is thus the distance of the richest shell. It is not an edge, for only 26% of the charge lies inside it.

![Left: fraction of the atmosphere's charge per nanometre of distance from a central ion in a 1:1 electrolyte. The maximum is at the Debye length, 0.96 nm at 0.1 mol/L and 3.0 nm at 0.01 mol/L. Right: decimal logarithm of the mean activity coefficient of sodium chloride against the square root of the ionic strength. The measured curve is tangent to the straight limiting law at zero and then lies above it; the extended equation with an ion size of 0.40 nm stays close to it.](../../../figures/physical-chemistry/electrochemistry/ionic-atmosphere-and-limiting-law.svg)

## From the potential to the activity coefficient

**Potential due to the atmosphere alone.** Subtract the ion's own contribution and let $r\to0$:

$$
\psi_\text{atm} = \lim_{r\to0}\frac{z_je}{4\pi\varepsilon}\,\frac{e^{-\kappa r}-1}{r} = -\frac{z_je\,\kappa}{4\pi\varepsilon}
$$

It is as if all the opposite charge sat on a sphere of radius $1/\kappa$.

**Energy of the ion.** Imagine charging the ion gradually, in the presence of the other ions at fixed temperature. At the stage when its charge is $q$, the atmosphere produces the potential $-q\kappa/4\pi\varepsilon$, and adding $\dd q$ requires the work $-q\kappa\,\dd q/4\pi\varepsilon$. The total reversible work is

$$
w = -\frac{\kappa}{4\pi\varepsilon}\int_0^{z_je}q\,\dd q = -\frac{z_j^2e^2\kappa}{8\pi\varepsilon}
$$

The factor $\frac12$ appears because the atmosphere is built up together with the charge. This work is the difference, per ion, between the real chemical potential and the ideal one, namely $k_\mathrm{B}T\ln\gamma_j$. So

$$
\ln\gamma_j = -\frac{z_j^2e^2\kappa}{8\pi\varepsilon k_\mathrm{B}T}
$$

**Mean coefficient.** For a salt with $\nu_+$ cations and $\nu_-$ anions, the mean of $z^2$ over its ions is $(\nu_+z_+^2+\nu_-z_-^2)/\nu$. Neutrality, $\nu_+z_+ = \nu_-|z_-|$, turns the numerator into $\nu_-|z_-|z_++\nu_+z_+|z_-| = \nu z_+|z_-|$. Putting in the numbers for water at $25\,^\circ\mathrm{C}$ and changing to decimal logarithms gives the **Debye-Hückel limiting law**:

$$
\log_{10}\gamma_\pm = -A\,|z_+z_-|\,\sqrt{I/(1\unit{mol/L})}, \qquad A = 0.51
$$

The constant contains only $e$, $k_\mathrm{B}$, $N_\mathrm{A}$, the temperature and the permittivity. Since $\kappa\propto(\varepsilon T)^{-1/2}$, $A$ is proportional to $(\varepsilon_rT)^{-3/2}$, so deviations are much larger in solvents of low permittivity.

**Dimensions.** $e^2/\varepsilon$ is in $\mathrm{J\,m}$ and $\kappa$ in $\mathrm{m^{-1}}$, so $e^2\kappa/\varepsilon k_\mathrm{B}T$ is a pure number, as a logarithm must be.

## A finite size for the ions

Real ions cannot come closer than some distance $a$ between their centres. Letting the atmosphere begin at $r = a$ replaces $\kappa$ by $\kappa/(1+\kappa a)$ in the result, which leads to the **extended equation**

$$
\log_{10}\gamma_\pm = -\frac{A\,|z_+z_-|\sqrt I}{1+Ba\sqrt I}
$$

with $I$ in $\mathrm{mol/L}$ and $B = 3.29\unit{nm^{-1}}$ for water at $25\,^\circ\mathrm{C}$. In practice $a$, typically $0.3$ to $0.9\unit{nm}$, is chosen to fit the data. For $\sqrt I\to0$ the denominator tends to 1 and the limiting law returns, whatever the ion. This is why the limiting law holds for all: at great dilution the ions are too far apart for their sizes to matter.

## Worked example and comparison with experiment

*Sodium chloride at* $0.0100\unit{mol/L}$. Here $I = 0.0100\unit{mol/L}$ and $\sqrt I = 0.100$.

1. Limiting law: $\log_{10}\gamma_\pm = -0.051$, so $\gamma_\pm = 0.889$.
2. Extended equation with $a = 0.40\unit{nm}$: the denominator is $1+3.29\times0.40\times0.100 = 1.13$, so $\gamma_\pm = 0.901$.
3. Experiment: $0.903$.

At $0.001\unit{mol/L}$ the three values are $0.964$, $0.965$ and $0.965$; at $0.1\unit{mol/L}$ they are $0.690$, $0.769$ and $0.779$. The straight line is a true limit: good to about $0.2$% at the first concentration, and more than 10% wrong at the last.

*Calcium chloride at* $0.00100\unit{mol/L}$. Now $I = 3\times0.00100 = 0.00300\unit{mol/L}$, $|z_+z_-| = 2$, and $\log_{10}\gamma_\pm = -0.51\times2\times0.0548 = -0.0559$, so $\gamma_\pm = 0.88$. At one tenth of the concentration of the first example, the double charge gives a similar deviation.

## Where the theory stops

- **The linear step.** Two unit charges in water have a Coulomb energy equal to $k_\mathrm{B}T$ at $0.71\unit{nm}$. Closer than that the expansion fails. For ions with charge 2 or 3 the distance is several times larger, and the ions form pairs which the theory ignores.
- **The smooth cloud.** At $0.1\unit{mol/L}$ the Debye length, $0.96\unit{nm}$, is less than the average spacing of the ions, $2.0\unit{nm}$. A continuous cloud thinner than the distance between its particles is hard to take literally.
- **The solvent.** Near an ion, water is not a uniform dielectric. The rise of $\gamma_\pm$ at high concentration, connected with ion size and hydration, is outside the theory: the extended equation can never give an increase.

As a guide, the limiting law is good up to about $10^{-3}$ to $10^{-2}\unit{mol/L}$ for singly charged ions, and the extended equation up to about $0.1$.

## Common mistakes

- **Imagining a fixed shell of counter-ions.** The atmosphere is an average excess, made by ions that come and go.
- **Using the molar concentration of the salt in place of $I$.** They coincide only for a fully dissociated 1:1 electrolyte with no other salt present.
- **Mixing logarithms.** $0.51$ belongs to $\log_{10}$; with natural logarithms the constant is $1.18$.
- **Reading $\gamma<1$ as evidence of undissociated salt.** The theory assumes complete dissociation, and still gives $\gamma<1$.

## Connections

The theory supplies the reason for the $\sqrt I$ in [activity and ionic strength](activity-and-ionic-strength.md), and the same atmosphere, disturbed by motion, produces Kohlrausch's $\sqrt c$ in the *conductivity of electrolyte solutions*. In the *electrical double layer* the central ion is replaced by a charged plane, and the potential again decays over a Debye length.
