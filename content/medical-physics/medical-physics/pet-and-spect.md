---
id: medical-physics/medical-physics/pet-and-spect
title: "PET and SPECT"
summary: "Nuclear medicine imaging that detects radiotracer emissions to map physiological function."
prerequisites: [medical-physics/medical-physics/x-ray-imaging-and-ct]
tags: [medical-physics, nuclear-medicine, pet, spect, radiotracer, tomography]
aliases: [tomografia a emissione di positroni, tomografia a emissione di fotone singolo, scintigrafia tomografica]
references:
  - title: "Positron emission tomography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Positron_emission_tomography"
    license: "CC-BY-SA-4.0"
    note: "Annihilation photons, coincidence windows, half-lives, trapping of fluorodeoxyglucose, reconstruction and CT-based attenuation correction."
  - title: "Recent developments in time-of-flight PET"
    author: "S. Vandenberghe, E. Mikhaylova, E. D'Hoe, P. Mollet, J. S. Karp"
    url: "https://doi.org/10.1186/s40658-016-0138-3"
    license: "CC-BY-4.0"
    note: "Time-of-flight localisation, timing resolution of clinical systems, gain estimate, randoms and the coincidence window."
  - title: "Positron Range Corrections and Denoising Techniques for Gallium-68 PET Imaging: A Literature Review"
    author: "P. Gavriilidis, M. Koole, S. Annunziata, F. M. Mottaghy, R. Wierts"
    url: "https://doi.org/10.3390/diagnostics12102335"
    license: "CC-BY-4.0"
    note: "Maximum positron energies of fluorine-18 and gallium-68 and blurring by positron range."
  - title: "Technological Advances in SPECT and SPECT/CT Imaging"
    author: "Y. Bouchareb and others"
    url: "https://doi.org/10.3390/diagnostics14131431"
    license: "CC-BY-4.0"
    note: "Gamma camera, sodium iodide crystals, role of the collimator, iterative reconstruction, attenuation and scatter correction."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A CT scan sends radiation through the body and shows what the body is made of. Nuclear medicine works the other way round: the source is inside. A small amount of a radioactive substance, the **radiotracer**, is given to the patient, travels with the blood, and gathers where a chosen process takes it up. Detectors outside count the photons it emits, and a computer works out where they came from. The picture to keep in mind is a dark city seen at night from outside: you do not see the buildings, you see where the lights are on. **PET** and **SPECT** are the two tomographic forms of this idea. They differ in one question: how does the detector know the direction from which a photon came? This page explains the physics and is not medical advice.

## Two kinds of tracer

**SPECT** (single photon emission computed tomography) uses nuclei that emit gamma photons one at a time. The usual one is technetium-99m, which emits at $140\unit{keV}$ and has a half-life of about $6$ hours.

**PET** (positron emission tomography) uses nuclei that emit a **positron**. It travels a short way, slows down, meets an electron and annihilates with it. The energy $2m_ec^2 = 1.022\unit{MeV}$ appears as two photons. The pair is nearly at rest, so the total momentum is nearly zero and the photons must have equal energies and opposite directions: $511\unit{keV}$ each, back to back.

Common half-lives are $110$ minutes for fluorine-18, $68$ for gallium-68, $20$ for carbon-11, $10$ for nitrogen-13 and $2$ for oxygen-15. The activity falls as $A = A_0\,2^{-t/T_{1/2}}$, so of an amount of $\mathrm{^{18}F}$ $69\,\%$ remains after one hour, half after $110$ minutes and a quarter after $220$.

The molecule sets the meaning of the image. In **fluorodeoxyglucose** (FDG), a glucose analogue carrying $\mathrm{^{18}F}$, cells take up the molecule and phosphorylate it, after which it is largely trapped. The image therefore shows glucose uptake, high in the brain, in many tumours and in inflamed tissue alike.

## How the direction is found

![Left: a ring of detectors around an elliptical body. A point source emits two 511 keV photons in opposite directions; two opposite detectors, highlighted, define a line. The path lengths in the body on the two sides are d1 and d2, and survival depends only on their sum. Right: a point source of 140 keV photons at distance z above a collimator of lead walls and holes of length l, with a sodium iodide crystal beneath. A photon along a hole reaches the crystal; two oblique ones stop in the lead.](../../../figures/medical-physics/medical-physics/pet-lines-and-spect-collimator.svg)

**SPECT: a lead collimator.** A plate with many long narrow holes lies in front of a scintillating crystal, usually sodium iodide doped with thallium. Only photons moving almost along a hole get through. The camera turns round the patient and records views from many angles.

Holes of width $d$ and length $l$ accept a small cone. A ray crossing a hole from corner to corner has slope $d/l$. Followed to a source at distance $z$ from the collimator, similar triangles give the width that one hole sees:

$$
R_g = d\,\frac{l + z}{l} .
$$

At $z = 0$ this is $d$, the hole itself, and it grows linearly with distance, so the camera is kept close to the patient.

The price is counts. Take hole area $a$ and one hole per area $A$ of plate. Let a point source lie at distance $r = l + z$ from the back of the plate. A point at the back of a hole looks out through the front opening and sees an area $a\,(r/l)^2$ of the source plane. Turned round, the source is seen on average by $a\,(r/l)^2/A$ holes. Each of them receives, over its back opening $a$, a fraction $a/4\pi r^2$ of the photons. The product is

$$
g \approx \frac{a^2}{4\pi\,l^2 A},
$$

in which $r$ has cancelled: in air, sensitivity does not depend on distance.

**PET: electronic collimation.** No lead is needed. If two detectors fire within a few nanoseconds, the annihilation is assumed to lie on the line joining them, the **line of response**.

**Worked example 1.** A collimator with round holes, $d = 1.5\unit{mm}$, $l = 25\unit{mm}$, walls $0.2\unit{mm}$ (illustrative values), at $z = 100\unit{mm}$:

- $R_g = 1.5\times125/25 = 7.5\unit{mm}$. With an intrinsic crystal resolution of $3.5\unit{mm}$, adding in quadrature gives $8.3\unit{mm}$.
- $a = \pi d^2/4 = 1.77\unit{mm^2}$, and for a hexagonal array $A = \tfrac{\sqrt3}{2}(1.7)^2 = 2.50\unit{mm^2}$. So $g = 1.6\times10^{-4}$: about one photon in $6300$ is used.
- Compare a PET ring of diameter $D_r = 800\unit{mm}$ and axial length $L = 200\unit{mm}$. For a source at the centre, the fraction of back-to-back pairs that hit the ring is $L/\sqrt{D_r^2 + L^2} = 0.24$. If each photon is detected with probability $0.8$, both are with $0.64$, giving $0.16$, about a thousand times more.

Absorption in the body is left out, which reduces the gap. A SPECT system also uses two or more heads, and PET accepts fewer pairs away from the centre.

## Attenuation

Photons are absorbed or scattered on the way out. In SPECT a photon from depth $x$ survives with probability $e^{-\mu x}$, and $x$ is unknown in advance.

In PET both photons must escape. If they cross $d_1$ and $d_2$ of tissue,

$$
P = e^{-\mu d_1}\,e^{-\mu d_2} = e^{-\mu(d_1 + d_2)} .
$$

This depends only on the total chord, not on where the annihilation happened. A CT scan, rescaled from its own photon energies to $511\unit{keV}$, gives $\int\mu\,\dd l$ along every line, so the correction is a simple factor for each line.

**Worked example 2.** For water at $511\unit{keV}$, $\mu = 0.096\unit{cm^{-1}}$. Through $20\unit{cm}$, $P = e^{-1.92} = 0.15$, and the counts on that line must be multiplied by $6.8$. At $140\unit{keV}$, $\mu \approx 0.15\unit{cm^{-1}}$, and a photon from $10\unit{cm}$ deep escapes with probability $0.22$. Although PET photons penetrate better, both must survive, so attenuation in PET is severe.

## True, scattered and random pairs

- **True** coincidences come from one annihilation, neither photon deflected.
- **Scattered** ones come from one annihilation, but a photon changed direction, so the line is wrong. It has lost energy, and an energy threshold rejects part of them.
- **Random** ones are photons from two different annihilations. If two detectors count single photons at rates $S_1$ and $S_2$, and two signals are paired when they differ by less than $\tau$, then each count in the first opens an interval $2\tau$ in which the second fires by chance $2\tau S_2$ times:

$$
R = 2\tau S_1 S_2 .
$$

Trues grow in proportion to the activity, randoms with its square. A higher activity therefore does not improve the image without limit. The time $\tau$ cannot be made arbitrarily short either: light takes $2.3\unit{ns}$ to cross $70\unit{cm}$.

## From counts to an image

Ignoring attenuation and other losses, each measurement is a line integral of the activity, so the data form the sinogram of [X-ray imaging and CT](x-ray-imaging-and-ct.md) and filtered back-projection applies. But the counts are few and noisy, and statistical methods do better.

Let $\lambda_j$ be the mean number of decays in voxel $j$ and $a_{ij}$ the probability that a decay there is recorded in bin $i$. The count $y_i$ follows a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean $\bar y_i = \sum_j a_{ij}\lambda_j$. The logarithm of the likelihood is, up to a constant, $\ell = \sum_i (y_i\ln\bar y_i - \bar y_i)$. At its maximum, for $\lambda_j > 0$,

$$
\frac{\partial \ell}{\partial\lambda_j} = \sum_i a_{ij}\frac{y_i}{\bar y_i} - \sum_i a_{ij} = 0 .
$$

The ratio of the two sums is $1$ at the solution, which suggests using it as a correction factor:

$$
\lambda_j \leftarrow \frac{\lambda_j}{\sum_i a_{ij}}\sum_i a_{ij}\,\frac{y_i}{\bar y_i} .
$$

This is the **MLEM** algorithm. In words: predict the counts, compare with the measured ones, and spread the ratios back over the image. The activity stays positive, and attenuation and blur can be built into $a_{ij}$. **OSEM** is a faster version that uses part of the data at each step.

**Check.** Multiply by $\sum_i a_{ij}$ and sum over $j$: the right side becomes $\sum_i y_i\bar y_i/\bar y_i = \sum_i y_i$. After every step the predicted total equals the measured total.

## Limits to sharpness

In PET, three effects blur the image. The detector elements have a finite width. The positron travels before annihilating: its maximum energy is $0.635\unit{MeV}$ for $\mathrm{^{18}F}$ but $1.899\unit{MeV}$ for $\mathrm{^{68}Ga}$, whose images are blurrier for this reason. And the pair is not quite at rest, so the angle differs from $180°$ by about half a degree (full width at half maximum), which blurs by about $0.0022\,D_r$ at the centre.

For $4\unit{mm}$ detectors, contributing $2\unit{mm}$ at the centre, and $D_r = 800\unit{mm}$, contributing $1.8\unit{mm}$, the total is $\sqrt{2^2 + 1.76^2} = 2.7\unit{mm}$ before the positron range and reconstruction. Clinical images are coarser, typically $5$ to $7\unit{mm}$, and SPECT images $10$ to $14\unit{mm}$.

**Time of flight.** If the photons arrive $\Delta t$ apart, the annihilation lies $\Delta x = c\,\Delta t/2$ from the middle of the line. A timing resolution of $500\unit{ps}$ gives $75\unit{mm}$. That is far too coarse to replace reconstruction, but it confines each event to part of the line and reduces noise, most in large patients.

## Common mistakes

- **"A bright spot means cancer."** It means tracer. FDG also gathers in healthy brain and in inflammation.
- **"The positron is detected."** It stops within millimetres; the detectors see annihilation photons.
- **"PET shows anatomy."** It shows function, which is why it is combined with CT or MRI.
- **"A small faint lesion has low uptake."** Blur spreads the signal of an object smaller than the resolution, so its apparent activity is too low (the **partial volume effect**).

## Connections

This page reuses the projections of [X-ray imaging and CT](x-ray-imaging-and-ct.md). *Medical image processing* covers filtering and the alignment of PET with CT. *Radiation protection* deals with the dose, which here comes from inside the body and continues until the tracer has decayed or left.
