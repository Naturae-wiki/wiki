---
id: medical-physics/medical-physics/radiation-dosimetry
title: "Dosimetry"
summary: "Quantities and methods for measuring the energy that ionizing radiation deposits in matter and tissue."
prerequisites: []
tags: [medical-physics, dosimetry, ionizing-radiation, absorbed-dose, radiation-protection]
aliases: [dosimetria]
references:
  - title: "Absorbed dose"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Absorbed_dose"
    license: "CC-BY-SA-4.0"
    note: "Gray = J/kg, 1 Gy = 100 rad, kerma, roentgen 2.58e-4 C/kg, typical doses from acute radiation syndrome to food irradiation."
  - title: "Equivalent dose"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Equivalent_dose"
    license: "CC-BY-SA-4.0"
    note: "Sievert, radiation weighting factors of ICRP 103: photons and electrons 1, protons 2, alpha particles 20, neutrons a function of energy."
  - title: "Effective dose (radiation)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Effective_dose_(radiation)"
    license: "CC-BY-SA-4.0"
    note: "Tissue weighting factors of ICRP 103 summing to 1; effective dose is calculated, not measured, and does not describe deterministic effects."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Ionizing radiation, such as X-rays, gamma rays, electrons, protons, neutrons and alpha particles, does its work by leaving energy behind in the material it crosses. That energy breaks chemical bonds, ionizes atoms and, in living tissue, damages DNA. **Dosimetry** is the measurement and calculation of how much energy is left behind, where, and with what biological weight. It is the common language of radiotherapy, diagnostic imaging and radiation protection: a treatment plan, an X-ray report and a worker's annual record are all written in dosimetric quantities. This page sets out those quantities, the units in which they are measured, and the two classic ways of measuring dose: counting the ions made in a gas, and measuring the heat left in a block of water.

## Absorbed dose

The basic physical quantity is the **absorbed dose**. If radiation deposits a mean energy $\dd\varepsilon$ in a small mass $\dd m$ of material, the absorbed dose at that point is

$$
D = \frac{\dd\varepsilon}{\dd m}.
$$

Its SI unit is the **gray**, $1\unit{Gy} = 1\unit{J/kg}$. An older unit, the rad, is still met in older literature: $1\unit{Gy} = 100\unit{rad}$. The absorbed dose is defined for any material, so one must always say *in what*: a dose in water, a dose in air and a dose in bone from the same beam differ, because the materials absorb differently.

A gray is a small amount of energy but a large amount of radiation. One gray in water heats it by only $\Delta T = D/c = (1\unit{J/kg})/(4186\unit{J/(kg\,K)}) \approx 2.4\times10^{-4}\unit{K}$, a quarter of a thousandth of a degree, using the specific heat from [heat capacity](../../thermodynamics/temperature-and-heat/heat-capacity.md). Yet a whole-body dose of $1$ to $2\unit{Gy}$ delivered at once causes radiation sickness, and doses above about $30\unit{Gy}$ to the whole body are fatal within days. The harm comes not from the heat but from where the energy goes: into individual ionizations along tracks, each able to break a molecule. At the other extreme, food is sterilized with doses of up to tens of kilograys, and radiotherapy gives a tumour a total of tens of grays, spread over many sessions so that healthy tissue can recover between them.

## From the beam to the dose

It helps to follow the energy step by step, as in the figure. The radiation field is described by its **fluence**, the number of particles crossing unit area. Uncharged radiation, photons and neutrons, does not ionize directly: it first hands energy to charged particles, electrons for photons and recoil nuclei for neutrons. The energy transferred to charged particles per unit mass is the **kerma** (kinetic energy released per unit mass), also measured in gray. The charged particles then travel some distance, ionizing as they go, before they stop. The absorbed dose counts only the energy actually deposited at the point.

Kerma and dose are therefore not the same thing. Near the surface of a patient struck by a high-energy photon beam, many electrons are set in motion but few have yet come to rest, so the dose is lower than the kerma; it builds up over the first centimetres. Deeper in, a steady state called **charged-particle equilibrium** is reached, in which as much electron energy enters each small volume as leaves it. There, and when the energy carried away by bremsstrahlung photons is small, the dose equals the kerma. This "build-up" region is why high-energy treatment beams spare the skin.

![Top: the chain of dose quantities, from fluence through kerma and absorbed dose (gray, physical quantities, solid boxes) to equivalent and effective dose (sievert, protection quantities, dashed boxes), with the weighting steps marked on the arrows. Bottom: radiation weighting factors from ICRP Publication 103: 1 for photons, electrons and muons, 2 for protons, 20 for alpha particles, and a range from about 2.5 to 20 for neutrons depending on energy.](../../../figures/medical-physics/medical-physics/dose-quantities-chain.svg)

## Weighting for biology: equivalent and effective dose

The same absorbed dose does not do the same damage for every kind of radiation. Densely ionizing particles such as alpha particles concentrate their energy along short tracks and are much more likely to cause breaks in DNA that the cell cannot repair. Radiation protection accounts for this with a **radiation weighting factor** $w_R$. The **equivalent dose** to a tissue or organ $T$ is

$$
H_T = \sum_R w_R\, D_{T,R},
$$

where $D_{T,R}$ is the mean absorbed dose in that organ from radiation type $R$. The factors recommended by the International Commission on Radiological Protection (ICRP Publication 103) are $1$ for photons, electrons and muons, $2$ for protons, $20$ for alpha particles and heavy nuclei, and a continuous function of energy for neutrons, between about $2.5$ and $20$.

Organs also differ in how readily radiation leads to cancer or heritable effects. The **effective dose** weights each organ by a **tissue weighting factor** $w_T$:

$$
E = \sum_T w_T\, H_T, \qquad \sum_T w_T = 1.
$$

Because the $w_T$ add to one, a uniform equivalent dose $H$ to the whole body gives $E = H$. In ICRP 103 the largest factors, $0.12$, go to red bone marrow, colon, lung, stomach and breast, while skin and brain get $0.01$.

Equivalent and effective dose are measured in the **sievert**. Like the gray, $1\unit{Sv} = 1\unit{J/kg}$, but the two units must never be mixed: the sievert is reserved for the weighted protection quantities, the gray for physical dose. Effective dose cannot be measured directly. It is calculated with reference models of the human body, and it is meant for planning, for comparing exposures and for checking legal dose limits, not for predicting what will happen to one particular person, nor for the acute effects of high doses, which are judged from the absorbed dose in gray.

## Measuring dose with an ionization chamber

The most common dosimeter in a hospital is the **ionization chamber**: a small volume of air between two electrodes. Radiation makes ion pairs in the air, the voltage sweeps them to the electrodes, and an electrometer measures the collected charge $Q$. In dry air, on average $W = 33.97\unit{eV}$ is spent to make one ion pair, so $W/e = 33.97\unit{J/C}$. The dose to the air in the chamber is

$$
D_\text{air} = \frac{Q}{m_\text{air}}\,\frac{W}{e}.
$$

**Worked example.** A thimble chamber of volume $0.6\unit{cm^3}$ contains air of density $1.205\unit{kg/m^3}$, so $m_\text{air} = 0.6\times10^{-6}\unit{m^3}\times 1.205\unit{kg/m^3} = 7.23\times10^{-7}\unit{kg}$. If it collects $Q = 20\unit{nC}$, then

$$
D_\text{air} = \frac{2.0\times10^{-8}\unit{C}}{7.23\times10^{-7}\unit{kg}}\times 33.97\unit{J/C} \approx 0.94\unit{Gy}.
$$

The patient, however, is mostly water, not air. The **Bragg–Gray cavity theory** bridges the gap: if the cavity is small enough not to disturb the flow of electrons, the electrons crossing it deposit energy in proportion to the stopping power of each material, so

$$
D_\text{med} = D_\text{gas}\,\left(\frac{S}{\rho}\right)_\text{med/gas},
$$

where $(S/\rho)_\text{med/gas}$ is the ratio of mass collision stopping powers. For water and air this ratio is a little above one for typical therapy beams. In practice clinics follow written calibration protocols that also correct for air temperature and pressure (which change the mass of air in the chamber), for incomplete ion collection and for the chamber's own walls.

An older quantity, **exposure**, measures the charge made in air directly, without converting to energy. Its old unit, the roentgen, is $1\unit{R} = 2.58\times10^{-4}\unit{C/kg}$, which corresponds to about $0.00876\unit{Gy}$ in air; the number is just $2.58\times10^{-4}\times 33.97$.

## Measuring dose as heat

The most direct measurement is **calorimetry**, as described in [calorimetry](../../thermodynamics/temperature-and-heat/calorimetry.md): if all deposited energy ends up as heat, the dose is $D = c\,\Delta T$. The difficulty is the size of the signal. A typical therapy dose of $2\unit{Gy}$ warms water by only about $0.5\unit{mK}$, so water and graphite calorimeters need thermistors reading to micro-kelvins and careful corrections for heat flow and for energy that goes into chemistry rather than heat. National standards laboratories use them as primary standards, against which the ionization chambers used in hospitals are calibrated. Other dosimeters, such as photographic and radiochromic film, thermoluminescent crystals, semiconductor diodes and chemical systems, are normally calibrated in the end against such standards.

## Checks

- **Units.** In $D_\text{air} = (Q/m)(W/e)$, coulombs per kilogram times joules per coulomb gives joules per kilogram: grays, as it must.
- **Limits.** For pure photons and electrons $w_R = 1$, so the equivalent dose in sieverts equals the absorbed dose in grays numerically. For a uniform whole-body exposure the effective dose equals the equivalent dose, since $\sum w_T = 1$.
- **Size.** One gray raises water by a fraction of a millikelvin. If a calculation of a radiation dose gives a temperature rise of degrees, something is wrong by many orders of magnitude, unless the dose is in the kilogray range of industrial sterilization.

## Common mistakes

- **Mixing gray and sievert.** They have the same dimensions but answer different questions. A tumour dose is in grays; a worker's dose limit is in sieverts.
- **Confusing dose with activity.** The activity of a source, in becquerels, counts decays per second. How much dose it gives depends on the radiation emitted, the distance and the time spent nearby.
- **Forgetting the material.** "The dose was $1\unit{Gy}$" is incomplete: in water, in air or in bone?
- **Equating kerma and dose everywhere.** They agree only under charged-particle equilibrium, which fails near surfaces and boundaries.
- **Using effective dose for individual predictions.** It is a protection quantity averaged over reference people, sexes and ages.

This page explains physics and is not medical advice: decisions about medical exposures belong to the clinicians and medical physicists responsible.

## Connections

This page needs no prerequisites; it uses the specific heat from thermodynamics and the idea of collected [electric charge](../../electromagnetism/electrostatics-in-vacuum/electric-charge.md). Later pages build on it: [radiation protection](radiation-protection.md) turns effective dose into limits and shielding, *photon radiotherapy* plans absorbed dose to tumours, and *X-ray imaging and CT* weighs image quality against the dose to the patient.
