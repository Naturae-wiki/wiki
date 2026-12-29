---
id: materials-engineering/mechanical-behaviour/nondestructive-testing
title: "Non-destructive testing"
summary: "Finding cracks with ultrasound, X-rays, eddy currents, dyes and magnetic particles, and the probability of detection."
prerequisites: [acoustics/acoustics/ultrasound, materials-engineering/mechanical-behaviour/fatigue-of-materials]
tags: [nondestructive-testing, inspection, cracks, probability-of-detection]
aliases: ["controlli non distruttivi", "prove non distruttive", "probabilità di rilevamento"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Nondestructive testing"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nondestructive_testing
    license: CC-BY-SA-4.0
    note: "Checked: definition, penetrant and magnetic-particle principles, ultrasonic and radiographic testing as volumetric methods, POD rising with flaw size. Not a source for the formulas or numbers."
---

A tensile test tells how strong a specimen was, but the specimen is destroyed. For a part that will go into service, or is already there, another question matters: does *this* part contain a crack? **Non-destructive testing** (NDT) looks for flaws without damaging the part. Every method follows the same plan. Send something into the material, such as sound, radiation, a magnetic field or a coloured liquid, and look for the disturbance that a flaw causes. No method finds every flaw. A useful result therefore has two parts: what was found, and how large a flaw could have been missed.

## Five methods and what each can see

**Ultrasonic testing.** A short pulse, commonly of a few megahertz in metals, enters the part through a coupling liquid. A crack filled with air reflects it. If the echo returns after a time $t$ and the wave speed is $c$, the depth is $d = ct/2$, since the path is travelled twice. The page on [ultrasound](../../acoustics/acoustics/ultrasound.md) works out an example in steel. The method reaches deep flaws and needs access from one side only. A crack parallel to the beam can send almost nothing back, so several beam angles are used.

**Radiography.** X-rays or gamma rays pass through the part and form a shadow image. By the law of [photon attenuation](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md), the intensity behind a thickness $x$ is $I = I_0e^{-\mu x}$, with $\mu$ in $\mathrm{m^{-1}}$. A gap of length $\Delta x$ along the beam removes that much metal from the path, so

$$
\frac{I_\text{flaw}}{I_\text{sound}} = \frac{e^{-\mu(x - \Delta x)}}{e^{-\mu x}} = e^{\mu\,\Delta x} .
$$

The contrast depends on the size *along the beam*. With $\mu = 50\unit{m^{-1}}$, a pore $2\unit{mm}$ across gives $e^{0.10} = 1.105$, or $10.5\%$ more intensity. A crack lying flat across the beam and open by $20\unit{\mu m}$ gives only $0.1\%$, and is easily missed however wide it is.

**Eddy currents.** A coil carrying alternating current induces currents in a conducting part. A crack forces them to go round it, which changes the impedance of the coil. For a plane wave entering a [good conductor](../../electromagnetism/electromagnetic-waves/waves-in-conductors.md), the current density falls by a factor $e$ over the skin depth

$$
\delta = \frac{1}{\sqrt{\pi f\mu_0\mu_r\sigma}} ,
$$

where $f$ is the frequency in $\mathrm{Hz}$, $\sigma$ the conductivity in $\mathrm{S/m}$, $\mu_0 = 4\pi\times10^{-7}\unit{H/m}$ and $\mu_r$ the relative permeability. Under a small coil the decay is faster. For an aluminium alloy with $\sigma = 2.0\times10^7\unit{S/m}$ and $\mu_r = 1$, $\delta = 1.13\unit{mm}$ at $10\unit{kHz}$ and $0.11\unit{mm}$ at $1\unit{MHz}$. A high frequency suits fine surface cracks, a low one suits cracks a little below the surface. No contact liquid is needed, and thin paint can stay in place.

**Penetrant testing.** A coloured or fluorescent liquid is spread on the clean surface and drawn into narrow cracks by capillary action. The excess is wiped off, and a developer powder draws some liquid back out, making a line much wider than the crack. It is cheap and works on most non-porous materials, but it finds only flaws that are open to the surface.

**Magnetic particle testing.** A [ferromagnetic](../../electromagnetism/fields-in-matter/ferromagnetism.md) part is magnetised. At a crack the field lines leak out of the surface, and fine iron particles collect there. The leakage is strongest when the crack is perpendicular to the field, so the part is magnetised in two directions. It finds surface cracks and some just below the surface. It does not work on aluminium or on austenitic stainless steel, which are not ferromagnetic.

## Probability of detection

Give the same cracked part to many inspectors and some will miss the crack. Roughness, crack orientation, noise and human attention all play a part. The **probability of detection**, $\mathrm{POD}(a)$, is the fraction of cracks of size $a$ that a given procedure finds. It normally rises with $a$. A common model takes the logarithm of the odds as a linear function of $\ln a$:

$$
\ln\frac{\mathrm{POD}}{1 - \mathrm{POD}} = \beta\,\ln\frac{a}{a_{50}} .
$$

At $a = a_{50}$ the right side is zero, so the POD is one half. The pure number $\beta$ sets the steepness. Taking the exponential and solving for the POD gives

$$
\mathrm{POD}(a) = \frac{1}{1 + (a_{50}/a)^\beta} .
$$

The size found nine times out of ten, $a_{90}$, has odds of $0.9/0.1 = 9$. Hence $\ln 9 = \beta\ln(a_{90}/a_{50})$, or $a_{90} = 9^{1/\beta}a_{50}$.

These parameters are estimated from trials on parts with known cracks, so they are uncertain. Suppose that the true POD at some size were $0.90$. The chance of finding all of 29 independent cracks would be $0.90^{29} = 0.047$. Finding 29 out of 29 therefore shows, with $95\%$ [confidence](../../experimental-methods/statistics-for-physics/confidence-intervals.md), that the POD is above $0.90$. With 28 out of 28 the figure is $0.052$, just not enough. A crack size with this level of proof is written $a_{90/95}$.

![Left: a model curve of probability of detection against crack length, with a50 = 2 mm and a90 = 4 mm. Right: the growing fatigue crack of the example, with inspections every 9000 cycles (dots) and the probability of detection at each. The dotted line is a90 and the cross marks fracture.](../../../figures/materials-engineering/mechanical-behaviour/detection-probability-and-inspections.svg)

## Worked example: when to inspect

Take the cracked plate of the page on [fatigue](fatigue-of-materials.md). The edge crack starts at $1.0\unit{mm}$, grows by the Paris law with $m = 3$, and causes fracture at $21.6\unit{mm}$ after $36\,700$ cycles. With $B = 1.352\times10^{-3}\unit{m^{-1/2}}$ per cycle from that page, the length after $N$ cycles is

$$
a(N) = \left(a_0^{-1/2} - \tfrac12BN\right)^{-2} .
$$

The invented inspection method has $a_{50} = 2\unit{mm}$ and $a_{90} = 4\unit{mm}$, so $\beta = \ln9/\ln2 = 3.17$. Inspect every $9000$ cycles:

| Cycles | Crack length (mm) | POD | Missed every time so far |
|---|---|---|---|
| $9000$ | $1.53$ | $0.301$ | $0.699$ |
| $18\,000$ | $2.64$ | $0.707$ | $0.205$ |
| $27\,000$ | $5.59$ | $0.963$ | $0.0076$ |

The last column multiplies the probabilities $1 - \mathrm{POD}$, which assumes that the inspections are independent. After three of them, about one crack in $130$ is still undetected. A fourth, at $36\,000$ cycles, comes only about $700$ cycles before fracture and should not be counted on.

With an interval of $12\,000$ cycles there are two useful inspections and the chance of missing the crack is $5.0\%$. With $18\,000$ there is one, and it is $29\%$. Doubling the interval from $9000$ to $18\,000$ multiplies the risk by almost $40$.

A simpler method uses the time available between a crack that is reliably found and fracture. From $a_{90}$ to $21.6\unit{mm}$ the plate has $13\,300$ cycles. Dividing by 2 and rounding down gives an interval of $6600$ cycles, which leaves at least one further chance after a miss.

## Checks, mistakes and limits

- **Dimensions.** $\mu\,\Delta x$, $a/a_{50}$ and $\beta$ are pure numbers. In the skin depth, $f\mu_0\sigma$ has units $\mathrm{s^{-1}\,(\Omega\,s/m)\,(\Omega^{-1}m^{-1})} = \mathrm{m^{-2}}$.
- **Limits.** As $a \to 0$ the model POD tends to 0, and for $a \gg a_{50}$ it tends to 1. In real trials even some large flaws are missed, and noise gives false calls where there is no flaw.
- **"Nothing was found, so there is no crack."** The result means that a crack larger than about $a_{90}$ is unlikely. Calculations of remaining life must start from the size that could have been missed.
- **The smallest crack ever found is not the capability.** Design needs the largest one likely to be missed.
- **Repeated misses may be linked.** If a crack is hidden by its orientation or by dirt, a second identical inspection may miss it again. The product above is then too optimistic. A different method helps more than a repetition.
- **A single method for everything.** Penetrant and magnetic particles serve the surface, ultrasound and radiography the volume. Radiography is good for pores and ultrasound for flat cracks facing the beam.

NDT supplies the initial crack size for [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md), and it is a regular part of quality control in [welding](../../mechanical-engineering/manufacturing-and-reliability/welding.md) and [casting](../../mechanical-engineering/manufacturing-and-reliability/metal-casting.md).
