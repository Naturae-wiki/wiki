---
id: thermodynamics/kinetic-theory-of-gases/molecular-model-of-an-ideal-gas
title: "Molecular model of an ideal gas"
summary: "The assumptions of kinetic theory: point molecules, elastic collisions, random motion."
prerequisites: [thermodynamics/temperature-and-heat/ideal-gas-law, mechanics/newtonian-dynamics/collisions]
tags: [kinetic-theory, ideal-gas]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Microscopic Description of an Ideal Gas\" and \"Evidence for the kinetic theory\"."
aliases: [modello molecolare del gas ideale, modello cinetico del gas perfetto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **kinetic theory of gases** explains the macroscopic behaviour of a gas (pressure, temperature, heat capacity, viscosity) from the motion of its molecules, treated with Newton's laws and averaged statistically.

## Assumptions of the ideal-gas model

1. The gas consists of a very large number $N$ of identical molecules of mass $m$.
2. The molecules are small compared with the distances between them: their own volume is negligible.
3. They move in all directions at random; no direction is preferred.
4. They interact only in brief collisions, with each other and with the walls, which are **elastic**. Between collisions they move in straight lines at constant speed (gravity is neglected).
5. The gas is in equilibrium: the distribution of velocities does not change in time.

## Orders of magnitude

At room conditions a cubic metre of air contains about $n = p/(k_\text{B}T) \approx 2.5\times10^{25}$ molecules, with an average spacing of about $3.4\unit{nm}$, roughly ten times the size of a molecule ($\approx 0.3\unit{nm}$). Molecules move at several hundred metres per second, and each undergoes about $10^{10}$ collisions per second, travelling on average about $70\unit{nm}$ between them ([mean free path](mean-free-path-of-gas-molecules.md)).

## Evidence

- **Brownian motion** (1827): small particles suspended in a fluid jiggle irregularly, kicked by molecular collisions. Einstein's theory of it (1905) and Perrin's measurements (1908) gave Avogadro's number and convinced the remaining sceptics that atoms exist.
- **Diffusion and effusion:** gases mix and leak through small holes at rates that depend on molecular mass as kinetic theory predicts (Graham's law, rate $\propto 1/\sqrt m$).
- **Specific heats** of monatomic gases, $C_V = \frac32R$, match the prediction of [equipartition](equipartition-of-energy.md).
- Direct measurement of molecular speeds with rotating-slit selectors confirms the [Maxwell distribution](distribution-of-molecular-speeds.md).

## What the model explains

Pressure as the average momentum transfer to the walls ([pressure from molecular motion](pressure-from-molecular-motion.md)), temperature as a measure of the mean kinetic energy ([temperature and molecular kinetic energy](temperature-and-molecular-kinetic-energy.md)), and, with collisions included, transport properties such as viscosity and thermal conductivity.

## Limits

The model ignores intermolecular attraction and molecular size, which matter for dense or cold gases ([real gases](../thermodynamic-phase-transitions/real-gases.md)), and treats molecules classically, which fails for internal vibrations and rotations at low temperature, where quantum effects freeze them out.
