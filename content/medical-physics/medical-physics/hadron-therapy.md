---
id: medical-physics/medical-physics/hadron-therapy
title: "Hadron therapy"
summary: "Cancer treatment with protons or heavy ions exploiting the Bragg peak to spare healthy tissue."
prerequisites: [medical-physics/medical-physics/photon-radiotherapy]
tags: [medical-physics, radiotherapy, proton-therapy, carbon-ions, bragg-peak, stopping-power]
aliases: [adroterapia, protonterapia, picco di Bragg]
references:
  - title: "Bethe formula"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bethe_formula"
    license: "CC-BY-SA-4.0"
    note: "Form of the relativistic stopping power, its history (1930, 1932, Bloch 1933), the fall with the square of speed and the corrections left out here."
  - title: "An approximate analytical solution of the Bethe equation for charged particles in the radiotherapeutic energy range"
    author: "D. R. Grimes, D. R. Warren, M. Partridge"
    url: "https://doi.org/10.1038/s41598-017-10554-0"
    license: "CC-BY-4.0"
    note: "Tabulated and measured ranges of protons and carbon ions in water, electron density of water, spread of published excitation energies."
  - title: "Proton Radiobiology"
    author: "F. Tommasino, M. Durante"
    url: "https://doi.org/10.3390/cancers7010353"
    license: "CC-BY-4.0"
    note: "Fixed clinical RBE of 1.1 for protons and evidence that RBE rises with LET towards the end of the range."
  - title: "Carbon ion radiotherapy: impact of tumor differentiation on local control in experimental prostate carcinomas"
    author: "C. Glowa, P. Peschke, S. Brons, O. C. Neels, K. Kopka, J. Debus, C. P. Karger"
    url: "https://doi.org/10.1186/s13014-017-0914-9"
    license: "CC-BY-4.0"
    note: "Doses for 50 per cent tumour control in rats with photons and carbon ions; RBE from 1.62 to 2.30 and its dependence on tumour type."
  - title: "Proton Radiation Therapy: A Systematic Review of Treatment-Related Side Effects and Toxicities"
    author: "P. P. Salem and others"
    url: "https://doi.org/10.3390/ijms252010969"
    license: "CC-BY-4.0"
    note: "Range and biological uncertainties of protons; toxicities are reported in many organs."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A photon beam fades as it crosses the body but never stops, so it always leaves dose behind the tumour. A beam of protons behaves differently. Each proton loses energy in countless small collisions, slows down, and comes to rest at a depth fixed by its starting energy. Because a slow proton loses energy faster than a fast one, most of the dose appears just before it stops, in the **Bragg peak**. The picture to keep in mind is a ball rolling through grass that grips harder the slower the ball goes. **Hadron therapy** is radiotherapy with protons or with heavier nuclei, mainly carbon. This page derives the depth dose from the physics of slowing down, shows how peaks are added to cover a tumour, and states what the physical advantage does and does not prove. It is not medical advice.

## Why slow particles lose more energy

Take an ion of charge $ze$ and speed $v$ passing an electron, at rest, at distance $b$. By symmetry only the sideways force counts. Its integral over time, the momentum given to the electron, is

$$
\Delta p = \int_{-\infty}^{\infty} \frac{ze^2}{4\pi\varepsilon_0}\,\frac{b\,\dd t}{(b^2 + v^2t^2)^{3/2}} = \frac{ze^2}{4\pi\varepsilon_0}\,\frac{2}{b v} .
$$

The factor $1/v$ is the point: a slow ion stays near the electron for longer. The energy handed over is $\Delta p^2/2m_e$. A layer $\dd x$ with $n$ electrons per unit volume contains $n\,2\pi b\,\dd b\,\dd x$ of them at distance $b$. Integrating over $b$ gives the energy lost per unit length, the **stopping power**:

$$
S = -\frac{\dd E}{\dd x} = \frac{4\pi n z^2}{m_e v^2}\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2 \ln\frac{b_\text{max}}{b_\text{min}} .
$$

This is Bohr's classical argument. Quantum mechanics fixes the limits. The result, due to Bethe, is for $\beta = v/c$, $\gamma = (1-\beta^2)^{-1/2}$ and mean excitation energy $I$ (about $75\unit{eV}$ for water)

$$
S = \frac{4\pi n z^2}{m_e c^2 \beta^2}\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2 \left[\ln\frac{2 m_e c^2 \beta^2\gamma^2}{I} - \beta^2\right],
$$

quoted here without its small corrections. What matters is $S \propto z^2/v^2$, up to a slowly varying logarithm.

**Numbers for water**, with $n = 3.34\times10^{23}\unit{cm^{-3}}$: a proton of $150\unit{MeV}$ ($\beta = 0.51$) loses $5.4\unit{MeV/cm}$. At $10\unit{MeV}$ it loses $46\unit{MeV/cm}$, and at $1\unit{MeV}$ about $270\unit{MeV/cm}$, fifty times the entrance value. (At such low energies the omitted corrections begin to count, and the last figure is a few per cent too high.)

**Dimensions.** $e^2/4\pi\varepsilon_0$ is energy times length; its square times $n$, divided by the energy $m_ec^2$, is energy per length, as required.

## Range

The average depth reached is

$$
R(E_0) = \int_0^{E_0} \frac{\dd E}{S(E)} .
$$

Integrating the formula above numerically gives $7.7$, $15.8$, $25.9$ and $37.9\unit{cm}$ in water for $100$, $150$, $200$ and $250\unit{MeV}$, within $0.4\,\%$ of the standard PSTAR tables. A power law fits these values within about $1\,\%$:

$$
R = \alpha E_0^{\,p}, \qquad p = 1.74, \quad \alpha = 2.6\times10^{-3}\unit{cm\,MeV^{-p}} .
$$

If $S$ were exactly proportional to $1/v^2$, that is to $1/E$, the integral would give $p = 2$. The logarithm and relativity lower it. More digits, $p = 1.738$ and $\alpha = 0.002593$, are needed for that accuracy and are used in the numbers below.

## The Bragg peak

At depth $x$ a proton still has to travel $R - x$, so its remaining energy obeys $R - x = \alpha E^p$, or $E(x) = \left[(R-x)/\alpha\right]^{1/p}$. The energy deposited per unit length is minus the derivative:

$$
S(x) = -\frac{\dd E}{\dd x} = \frac{1}{p\,\alpha^{1/p}}\,(R - x)^{\frac1p - 1} .
$$

The exponent is $1/1.738 - 1 = -0.425$: the loss grows without limit as $x \to R$. The infinity is harmless, since the energy left in the last stretch $\delta$ is a fraction $(\delta/R)^{1/p}$ of the total. For $R = 15.8\unit{cm}$ the last centimetre receives $20\,\%$ of the energy in $6\,\%$ of the path.

Real peaks are finite because collisions are random and protons of equal energy stop at slightly different depths. This **range straggling** has a standard deviation of about $1.1\,\%$ of the range (from Bohr's formula for the spread), here $1.7\unit{mm}$.

![Left: dose against depth in water. The 10 MV photon curve peaks at 2.3 cm and falls slowly, still 36 per cent at 20 cm. The 150 MeV proton curve starts near 15 per cent, rises to a sharp peak at 15.6 cm and drops to zero beyond 16.5 cm. Right: twenty-one proton peaks with ranges between 10 and 15 cm, six of them drawn, add up to a flat dose across the shaded target; the sum begins at 49 per cent at the surface and falls to zero just beyond the target.](../../../figures/medical-physics/medical-physics/bragg-peak-and-spread-out-peak.svg)

The model in the figure omits **nuclear reactions**, which remove protons on the way in, and the spread of the initial energy. Both lower the peak relative to the entrance, so a measured peak is less tall.

## Covering a tumour

One peak is millimetres wide and a tumour is centimetres thick. Beams of several energies are therefore added, the deepest with the largest weight, because each deep beam also deposits dose in front of its own peak. The flat sum is the **spread-out Bragg peak** (SOBP).

**Worked example.** A target lies between $10$ and $15\unit{cm}$ of water.

- *Energies.* $E_0 = (R/\alpha)^{1/p}$ gives $116\unit{MeV}$ for $10\unit{cm}$ and $146\unit{MeV}$ for $15\unit{cm}$.
- *Entrance dose.* With fitted weights, the dose at the surface is $49\,\%$ of the target dose, much more than for one peak. A wide target loses part of the advantage.
- *Beyond the target.* At $16\unit{cm}$ the model dose is zero. The primary-only $10\unit{MV}$ photon beam of the [photon page](photon-radiotherapy.md) still gives $48\,\%$ of its maximum at $15\unit{cm}$ and $36\,\%$ at $20\unit{cm}$.
- *How many protons?* For fluence $\Phi$ (particles per area) the dose is $D = \Phi S/\rho$. For $1\unit{Gy} = 6.24\times10^{9}\unit{MeV/g}$ at the entrance of a $150\unit{MeV}$ beam, $\Phi = 6.24\times10^{9}/5.45 = 1.1\times10^{9}$ protons per $\mathrm{cm^2}$.

In practice the energy is varied by absorbers in the beam or at the accelerator. The beam is spread sideways by scattering foils, or a narrow **pencil beam** is steered by magnets across each layer.

## Heavier ions

An ion of mass number $M$ and energy per nucleon $\epsilon$ has the same speed as a proton of energy $\epsilon$. Then $S = z^2 S_p(\epsilon)$ and $E = M\epsilon$, so

$$
R_\text{ion}(\epsilon) = \int \frac{M\,\dd\epsilon}{z^2 S_p(\epsilon)} = \frac{M}{z^2}\,R_p(\epsilon) .
$$

For carbon, $M/z^2 = 12/36 = 1/3$. **Check:** at $270\unit{MeV}$ per nucleon the proton power law gives $43.6\unit{cm}$ and one third is $14.5\unit{cm}$; the measured carbon range is $14.45\unit{cm}$. So carbon needs over $3\unit{GeV}$ in total for this depth, and a larger accelerator.

Carbon scatters and straggles less, so its peak is sharper. But carbon nuclei also break up, and the lighter **fragments** travel further and leave a tail of dose behind the peak.

## Equal dose, unequal effect

Biological effect depends on how closely the ionizations are packed, measured by the **linear energy transfer** (LET), close to the stopping power. The **relative biological effectiveness** is

$$
\text{RBE} = \frac{D_\text{photon}}{D_\text{ion}} \quad\text{for the same effect.}
$$

For protons, clinical practice uses a fixed value of $1.1$. Experiments show that RBE actually rises with LET, so it is higher at the far end of the SOBP.

For carbon the RBE is larger and more variable. In rats with three kinds of prostate tumour, the dose controlling half of the tumours was $75.7$, $62.4$ and $38.2\unit{Gy}$ with photons but $32.9$, $30.0$ and $23.6\unit{Gy}$ with carbon. The ratios are $2.30$, $2.08$ and $1.62$: one ion, one laboratory, three values. RBE is therefore a property of the beam, the dose, the tissue and the effect together, and it must be modelled in planning. The unit $\mathrm{Gy(RBE)}$ marks a dose already multiplied by it.

## Common mistakes and limits

- **"The sharp edge makes it more precise."** The edge is sharp, but where it falls depends on the tissue crossed. Changing $I$ of water from $67$ to $80\unit{eV}$, about the spread of published values, moves the $150\unit{MeV}$ range from $15.5$ to $15.9\unit{cm}$. Converting CT numbers to stopping power, organ motion and changes in the patient add to this. A photon beam would hardly notice; a proton beam may miss part of the tumour or enter the organ behind it. Plans therefore include margins.
- **"No dose reaches healthy tissue."** Tissue in front of the target always receives dose.
- **"The protons are absorbed by the tumour."** They stop at a depth set by energy and material, whether or not a tumour is there.
- **"Better dose distribution means better outcome."** This does not follow from physics. Whether patients live longer or have fewer side effects must be answered for each disease by clinical trials and systematic reviews, and this page makes no such claim. Side effects are reported in many organs after proton treatment too.

## Connections

This page continues [photon radiotherapy](photon-radiotherapy.md) and uses the absorbed dose of [radiation dosimetry](radiation-dosimetry.md). Nuclear fragments and scattering are followed in detail with [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md). *X-ray imaging and CT* supplies the maps from which ranges are computed, and *PET and SPECT* can detect positron emitters that the beam creates in tissue.
