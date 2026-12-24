---
id: medical-physics/medical-physics/photon-radiotherapy
title: "Photon radiotherapy"
summary: "Treating cancer with beams of high-energy X-rays: how the beams are made, how they deposit dose in the body, and how treatments are planned and delivered."
prerequisites: [medical-physics/medical-physics/radiation-dosimetry]
tags: [medical-physics, radiotherapy, linear-accelerator, depth-dose, treatment-planning, imrt]
aliases: [radioterapia con fotoni, radioterapia a fasci esterni]
references:
  - title: "External beam radiotherapy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/External_beam_radiotherapy"
    license: "CC-BY-SA-4.0"
    note: "Linac energies 4 to 25 MeV, mean photon energy about a third of the maximum, d_max of 1, 1.5, 2.3 and 3.8 cm, cobalt-60 lines, MLC, flattening filter, IMRT, VMAT, IGRT."
  - title: "Linear particle accelerator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Linear_particle_accelerator"
    license: "CC-BY-SA-4.0"
    note: "Medical linacs: standing-wave waveguide, 4 to 25 MeV electrons, tungsten target, bending magnet; first patient in 1953 at Hammersmith Hospital with an 8 MV machine."
  - title: "Radiation therapy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiation_therapy"
    license: "CC-BY-SA-4.0"
    note: "DNA damage, direct and through hydroxyl radicals; hypoxic cells 2 to 3 times more resistant; fractions of 1.8 to 2 Gy five days a week; totals of 60 to 80 Gy and 20 to 40 Gy."
  - title: "Radiation treatment planning"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiation_treatment_planning"
    license: "CC-BY-SA-4.0"
    note: "Forward and inverse planning, dose-volume histograms, pencil-beam, convolution-superposition and Monte Carlo dose algorithms."
  - title: "Percentage depth dose curve"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Percentage_depth_dose_curve"
    license: "CC-BY-SA-4.0"
    note: "Definition of percentage depth dose relative to d_max, measured in water; increase with field size (scatter) and with source-to-surface distance."
  - title: "X-ray mass attenuation coefficients: water, liquid (NIST Standard Reference Database 126)"
    author: "J. H. Hubbell and S. M. Seltzer (NIST)"
    url: "https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/water.html"
    license: "public-domain"
    note: "Mass attenuation coefficient of water: 0.04942 cm^2/g at 2 MeV and 0.03969 cm^2/g at 3 MeV."
  - title: "Compton scattering"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Compton_scattering"
    license: "CC-BY-SA-4.0"
    note: "Compton scattering as the most probable interaction of high-energy X-rays and gamma rays in living matter."
  - title: "Commissioning measurements for photon beam data on three TrueBeam linear accelerators, and comparison with Trilogy and Clinac 2100 linear accelerators"
    author: "G. P. Beyer, J. Appl. Clin. Med. Phys. 14(1), 273-288 (2013)"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5714054/"
    license: "CC-BY-3.0"
    note: "Measured percentage depth dose at 10 cm of about 66% for 6 MV and a 10 cm x 10 cm field."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Radiotherapy kills cancer cells by depositing energy in them, as measured by the absorbed dose of [dosimetry](radiation-dosimetry.md). The difficulty is that the beam must pass through healthy tissue on its way in and on its way out, and that tissue is damaged by the same mechanism. **Photon radiotherapy**, the most common form, solves this with geometry and timing. Beams of megavoltage X-rays are aimed at the tumour from several directions, so that they overlap only there: each path through healthy tissue gets a fraction of the dose, the tumour gets the sum. And the total dose is split into many small daily **fractions**, so that healthy tissue can repair itself between sessions. This page explains how the beams are produced, how a photon beam deposits dose with depth, and how the beams are combined into a treatment plan. It describes physics, not medical advice.

## How a treatment beam is made

Almost all photon beams today come from a medical **linear accelerator** (linac). Electrons are accelerated along a short waveguide in which radio-frequency power sets up a standing wave, reaching kinetic energies between about $4$ and $25\unit{MeV}$; in higher-energy machines a bending magnet turns the beam towards the patient. The electrons then strike a dense target, typically tungsten, where they are slowed down and emit **bremsstrahlung** X-rays with a continuous spectrum extending up to the electron energy. Such a beam is labelled by the accelerating potential, for example "6 MV": it contains photons of every energy up to $6\unit{MeV}$, with a mean of roughly a third of the maximum, about $2\unit{MeV}$. Older units used the gamma rays of cobalt-60, at $1.17$ and $1.33\unit{MeV}$.

The beam is then shaped in the head of the machine. A conical **flattening filter** evens out the intensity across the field (some machines omit it to deliver a higher dose rate), movable jaws set a rectangular field, and a **multileaf collimator** (MLC), two opposing banks of narrow leaves (from $40$ to $160$ of them, each about $5$ to $10\unit{mm}$ thick), cuts the field to the outline of the target as seen from the source. The whole head rotates around the patient on a gantry, so the beam can enter from any angle. The first patient treated with a linac was treated in 1953 at Hammersmith Hospital in London, with an $8\unit{MV}$ machine.

## How a photon beam deposits dose

Photons do not deposit dose directly. At megavoltage energies in tissue, most of them interact by Compton scattering, each interaction setting a fast electron in motion; the electron, travelling up to a few centimetres, does the ionizing (see *Photon attenuation* for the interaction processes). The dose along the central axis of the beam, divided by its maximum and expressed as a percentage, is the **percentage depth dose** (PDD). It has two regions.

**Build-up.** At the skin few electrons have yet been set in motion, so the dose is low. It rises with depth until the number of electrons stopping in each layer balances the number being created: the charged-particle equilibrium described in [dosimetry](radiation-dosimetry.md). The depth of maximum dose $d_\text{max}$ grows with beam energy, because faster electrons travel farther: it is about $1\unit{cm}$ at $4\unit{MV}$, $1.5\unit{cm}$ at $6\unit{MV}$, $2.3\unit{cm}$ at $10\unit{MV}$ and $3.8\unit{cm}$ at $25\unit{MV}$. This **skin sparing** is a main reason for using megavoltage rather than kilovoltage beams, which put their maximum at the surface.

**Fall-off.** Beyond $d_\text{max}$, the dose follows the number of primary photons. Two effects reduce it. The beam spreads out from a nearly point-like source at distance $f$ from the skin (the source-to-surface distance), so the fluence falls with the **inverse square** of the distance from the source; and photons are removed by interactions at a rate $\mu$ per unit length, the **linear attenuation coefficient**, giving an exponential decrease. Multiplying the two, and normalising to $d_\text{max}$,

$$
\text{PDD}(d) \approx 100\,\% \times e^{-\mu\,(d - d_\text{max})}\left(\frac{f + d_\text{max}}{f + d}\right)^{2}, \qquad d \ge d_\text{max}.
$$

This **primary-only model** leaves out photons scattered in the patient, which add dose, more so for larger fields. It is the backbone that real dose-calculation algorithms refine.

![Left: percentage depth dose in water for 6 MV (solid) and 10 MV (dashed) beams in the primary-only model, with source-to-surface distance 100 cm and attenuation coefficients of water at 2 and 3 MeV. The dose rises through a build-up region (drawn schematically) to a maximum at 1.5 and 2.3 cm, then falls; the higher-energy beam penetrates further. Right: two opposed 6 MV beams through a body 20 cm thick. Each beam alone (dashed from the left, dotted from the right) falls with depth; their sum (solid) is within about 18 % of the midline dose everywhere beyond the build-up regions.](../../../figures/medical-physics/medical-physics/photon-beam-depth-dose.svg)

## Worked example: one beam, two beams, four beams

Take a $6\unit{MV}$ beam with $f = 100\unit{cm}$ and $d_\text{max} = 1.5\unit{cm}$. As an effective attenuation coefficient use that of water at the mean energy of $2\unit{MeV}$, $\mu/\rho = 0.04942\unit{cm^2/g}$, so $\mu = 0.0494\unit{cm^{-1}}$. At a depth of $10\unit{cm}$:

- attenuation: $e^{-0.0494 \times 8.5} = 0.657$;
- inverse square: $(101.5/110)^2 = 0.851$;
- PDD: $0.657 \times 0.851 = 55.9\,\%$.

For a $10\unit{MV}$ beam ($\mu = 0.0397\unit{cm^{-1}}$ at $3\unit{MeV}$, $d_\text{max} = 2.3\unit{cm}$) the same steps give $63.7\,\%$: higher energy penetrates better. Measured depth doses are clearly higher, about $66\,\%$ at $6\unit{MV}$ and $73\,\%$ at $10\unit{MV}$ for a field $10\unit{cm}$ wide, because scattered photons add to the primary beam; the primary-only model gets the trend right but underestimates the dose at depth by a tenth to a sixth.

In this model a single $6\unit{MV}$ beam gives a tumour at $10\unit{cm}$ depth only $56\,\%$ of the dose at $1.5\unit{cm}$: the healthy tissue in front receives $1/0.559 = 1.79$ times the tumour dose. Now add a second, identical beam from the opposite side of a body $20\unit{cm}$ thick. At the midline each beam contributes $0.559$, total $1.119$. At $1.5\unit{cm}$ from either surface the near beam gives $1.000$ and the far beam, after $18.5\unit{cm}$, gives $0.317$, total $1.317$. The dose near the surfaces is now only $1.317/1.119 = 1.18$ times the midline dose, instead of $1.79$: the **parallel-opposed pair** gives a nearly uniform dose through the whole thickness, as the right panel of the figure shows.

Add two more beams at right angles (a **four-field box**). The tumour at the centre receives $4 \times 0.559 = 2.24$, while a point $1.5\unit{cm}$ under the skin on the axis of one pair, outside the other two beams, still receives $1.317$, or $59\,\%$ of the tumour dose. Each added direction spreads the entrance dose over more healthy tissue while the tumour collects every contribution. Modern techniques push this to its limit, with many beam directions or a continuous arc.

## Checks on the model

- **Limits.** With $\mu \to 0$ only the inverse-square law is left, and the PDD at $10\unit{cm}$ would be $85\,\%$; with $f \to \infty$ (a parallel beam) only the exponential is left, $65.7\,\%$. The model, which has both effects, lies below either limit, as it must.
- **Units.** $\mu/\rho$ in $\mathrm{cm^2/g}$ times the density of water in $\mathrm{g/cm^3}$ gives $\mu$ in $\mathrm{cm^{-1}}$, so $\mu d$ is a pure number.
- **Symmetry.** For the opposed pair, the dose profile is symmetric about the midline, and its minimum is at the midline, where both beams are weakest together.

## Planning and delivering a treatment

Planning starts from a CT scan of the patient in the treatment position, which gives both the anatomy and the electron density needed for dose calculation (see *X-ray imaging and CT*). The clinicians outline the tumour, a margin for microscopic spread and for movement and set-up errors, and the healthy organs to be spared. In **forward planning** the planner chooses beam angles, shapes and weights and inspects the result; in **inverse planning** the clinicians state the dose they want in the target and the limits for each organ, and an optimisation program searches for beam settings that best meet them. The dose is computed by algorithms of increasing accuracy and cost: pencil-beam methods, convolution-superposition, and [Monte Carlo](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) simulation of individual photons and electrons. Plans are judged with **dose-volume histograms**, which show what fraction of each structure receives at least a given dose.

**Intensity-modulated radiotherapy** (IMRT) divides each beam into many small beamlets of different intensity, produced by moving the MLC leaves during or between exposures; **volumetric modulated arc therapy** (VMAT) does so while the gantry rotates. Both let the high-dose region wrap around concave targets next to sensitive organs. **Image guidance** (IGRT) images the patient on the treatment couch before each session, so that the target is where the plan assumes.

**Timing.** The cells are killed mainly through damage to DNA, both directly and through free radicals, chiefly hydroxyl radicals, made from water; double-strand breaks are the hardest to repair. Cells low in oxygen can be as much as two to three times more resistant. Giving the dose in fractions lets normal tissue repair sublethal damage between sessions while tumour cells, which repair less efficiently, move into sensitive phases of the cell cycle and reoxygenate. A common adult schedule uses fractions of $1.8$ to $2\unit{Gy}$, five days a week; curative totals for solid epithelial tumours are typically $60$ to $80\unit{Gy}$, and $20$ to $40\unit{Gy}$ for lymphomas. These are descriptive figures from the literature, not recommendations; prescriptions are made by the treating team.

## Common mistakes

- **Reading "6 MV" as 6 MeV photons.** The label is the accelerating potential; the photons have a spectrum up to $6\unit{MeV}$ with a mean near $2\unit{MeV}$.
- **Expecting the maximum dose at the skin.** For megavoltage beams it lies centimetres deep, after the build-up.
- **Thinking photons stop in the tumour.** A photon beam has no range: it continues past the target and leaves an exit dose. This is the main physical argument for *hadron therapy*.
- **Treating the primary-only model as exact.** Scatter, tissue inhomogeneities such as lung and bone, and the beam spectrum all matter, which is why clinical calculations use the algorithms above and are checked by measurement.
- **Mixing gray and sievert.** Treatment doses are absorbed doses in gray; the sievert belongs to *radiation protection*.

## Connections

This page builds on [dosimetry](radiation-dosimetry.md), whose absorbed dose, kerma and charged-particle equilibrium explain the build-up, and whose ionization chambers calibrate every treatment beam. *Photon attenuation* gives the physics behind $\mu$. *Hadron therapy* replaces photons by protons or carbon ions, whose dose peaks at the end of their range in a *Bragg peak*; the comparison with the photon depth dose above is the starting point there. *Radiation protection* deals with shielding the treatment room and protecting staff, and *X-ray imaging and CT* supplies the images on which plans are built.
