---
id: stellar-astronomy/young-stars/protostars
title: Protostars and their evolutionary classes
summary: How embedded young stars are sorted from Class 0 to Class III by the shape of their infrared spectral energy distributions, why the slope of that distribution tracks the dispersal of envelope and disc, and what it says about the accretion that builds a star.
prerequisites: [astrophysics/interstellar-medium-and-star-formation/star-formation]
tags: [astrophysics, star-formation, young-stars, infrared]
aliases: [protostelle, classi evolutive dei protostelle, oggetti stellari giovani]
references:
  - title: "Star Formation, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59923/index.cnxml
    license: CC-BY-4.0
    note: Checked the definition of a protostar, the disc of about 100 AU, the envelope that hides it at visible wavelengths, the infrared view, T Tauri stars, jets and Herbig-Haro objects.
  - title: "The Rate, Amplitude and Duration of Outbursts from Class 0 Protostars in Orion"
    author: Zakri, Megeath, Fischer, Gutermuth, Furlan, Hartmann et al.
    url: https://arxiv.org/abs/2201.04647
    license: CC-BY-4.0
    note: Checked that Class 0 is the earliest protostellar phase, deeply embedded in a dense infalling envelope, and that Class I and flat-spectrum protostars follow it.
  - title: "Young stellar object"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Young_stellar_object
    license: CC-BY-SA-4.0
    note: Checked the definition of alpha, the 2.2 to 20 micrometre range, the class boundaries 0.3, -0.3, -1.6, Class 0 (Andre 1993) and the Class II/CTTS, Class III/WTTS mapping.
  - title: "T Tauri star"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/T_Tauri_star
    license: CC-BY-SA-4.0
    note: Checked that T Tauri stars are young pre-main-sequence stars contracting towards the main sequence, of classical and weak-line types.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A star in the making cannot be seen in visible light. It sits inside a cocoon of dusty gas that absorbs its radiation and re-emits it in the infrared and at submillimetre wavelengths. What an astronomer can measure is the **spectral energy distribution**, the energy emitted per logarithmic interval of wavelength, from the near infrared to the millimetre range. As the young star grows and clears its surroundings, the dust that reprocesses its light gets less and warmer, and the distribution shifts from long to short wavelengths. Sorting young stellar objects by this shape gives an evolutionary sequence of four classes, 0, I, II and III, from a deeply embedded protostar still gathering most of its mass to a nearly bare pre-main-sequence star. The physical picture behind the collapse, the disc and the energy budget is on the page on [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md); this page is about how the stages are recognised.

## The spectral index

The shape is summarised by the slope of the distribution in the near- and mid-infrared,

$$
\alpha = \frac{\dd\log_{10}(\lambda F_\lambda)}{\dd\log_{10}\lambda},
$$

where $F_\lambda$ is the flux per unit wavelength, in $\mathrm{W\,m^{-2}\,m^{-1}}$, and $\lambda F_\lambda$ is the flux per logarithmic interval, in $\mathrm{W\,m^{-2}}$. In practice $\alpha$ is a straight-line fit between two or more infrared points, often a near-infrared band around $2\unit{\mu m}$ and a mid-infrared band of a few tens of micrometres. A positive $\alpha$ means that more energy comes out at longer wavelengths, a negative one the reverse. In the scheme introduced by Lada and still in use, the fit covers roughly $2.2$ to $20\unit{\mu m}$.

## Two slopes that can be derived

Two reference values of $\alpha$ follow from first principles and anchor the classification.

**A bare photosphere.** At wavelengths much longer than the peak, $hc/\lambda k_BT \ll 1$, the Planck function becomes $B_\lambda \approx 2ck_BT/\lambda^4$. Then $\lambda F_\lambda \propto \lambda^{-3}$ and $\alpha = -3$. A star of a few thousand kelvin, with nothing around it, has its infrared spectrum close to this Rayleigh–Jeans tail.

**A flat disc.** Suppose a thin disc around the star has a temperature that falls with radius as $T \propto r^{-3/4}$. That law arises for a disc heated by viscous accretion, and also for a flat disc that absorbs starlight at grazing incidence, where the absorbed flux falls as $r^{-3}$ and $\sigma T^4$ must match it. Each annulus emits mainly near the wavelength $\lambda \approx hc/(4k_BT)$, so the radius that dominates at wavelength $\lambda$ satisfies $T(r_\lambda)\propto\lambda^{-1}$, giving $r_\lambda \propto \lambda^{4/3}$. The energy from that annulus is its area times $\sigma T^4$, and an annulus of logarithmic width has area proportional to $r^2$:

$$
\lambda F_\lambda \propto r_\lambda^2\,T(r_\lambda)^4 \propto r_\lambda^{2}\,r_\lambda^{-3} = r_\lambda^{-1} \propto \lambda^{-4/3}.
$$

So a disc gives $\alpha = -4/3$, much flatter than a photosphere. A disc that flares, intercepting more starlight at large radii, is warmer far out and flatter still. An infalling envelope that absorbs nearly all the light and re-radiates it from cool dust at large radii makes the distribution rise towards the far infrared, $\alpha > 0$.

![Model spectral energy distributions computed from Planck functions for the four classes, each scaled to its own peak: Class 0 is a cold envelope emitting almost all its energy in the far infrared and submillimetre; Class I a warmer envelope rising through the mid-infrared; Class II a star plus a disc, with an infrared excess falling roughly as the derived slope of minus four thirds; Class III nearly a bare stellar photosphere, falling with the Rayleigh–Jeans slope of minus three.](../../../figures/stellar-astronomy/young-stars/protostar-sed-classes.svg)

## The four classes

**Class 0** objects are the youngest protostars. The central object is deeply embedded in a dense, infalling envelope, and at least half of the star's final mass is thought to be accreted in this phase. The whole system is so enshrouded that it is very faint or undetected shortward of about $20\unit{\mu m}$. Its energy emerges in the far infrared and submillimetre, from cold dust, so the class was added later, by André and collaborators in 1993, from submillimetre observations rather than from $\alpha$. Class 0 protostars already drive outflows.

**Class I** sources have a rising infrared distribution, $\alpha > 0.3$. The protostar has gathered much of its eventual mass, but it is still embedded in an infalling envelope and surrounded by a disc. These are the objects that the OpenStax account describes as observable only in the infrared, with jets and Herbig–Haro objects tracing where their outflows strike the surrounding gas. Between Classes I and II, objects with $-0.3 < \alpha < 0.3$ are called flat-spectrum sources.

**Class II** objects have shed their envelopes. The star is visible in optical light, and its infrared excess comes from a disc, with $-1.6 < \alpha < -0.3$, a range that contains the disc value derived above. Classical T Tauri stars, low-mass stars that have almost reached their final mass and are still surrounded by discs, are the typical members.

**Class III** objects have $\alpha < -1.6$, approaching the photospheric $-3$, with little or no infrared excess. Any disc that remains is thin in dust or has an inner hole. Weak-line T Tauri stars fall here. They are still contracting towards the main sequence.

The sequence is one of increasing age on average, because each step reflects the loss of circumstellar material: the envelope first, then the inner disc.

## A worked example

The fluxes here are illustrative. An infrared source has $\lambda F_\lambda = 2.0\times10^{-14}\unit{W\,m^{-2}}$ at $2.2\unit{\mu m}$ and $6.0\times10^{-14}\unit{W\,m^{-2}}$ at $24\unit{\mu m}$. The spectral index between the two points is

$$
\alpha = \frac{\log_{10}(6.0/2.0)}{\log_{10}(24/2.2)} = \frac{0.477}{1.038} = 0.46 .
$$

The distribution rises, with $\alpha$ above $0.3$: this is a Class I source, an embedded protostar. A second source with $8.0\times10^{-14}$ at $2.2\unit{\mu m}$ and $1.6\times10^{-14}\unit{W\,m^{-2}}$ at $24\unit{\mu m}$ gives $\alpha = \log_{10}(0.2)/1.038 = -0.67$, falling, but much more slowly than a photosphere and inside the range $-1.6$ to $-0.3$: a star with a disc, Class II. For comparison, a bare photosphere with the same $2.2\unit{\mu m}$ flux would have $8.0\times10^{-14}\times(24/2.2)^{-3} = 6.2\times10^{-17}\unit{W\,m^{-2}}$ at $24\unit{\mu m}$, more than two hundred times less than the second source emits there. That excess is the disc.

## Checks and limitations

The derived slopes pass a simple test: as the circumstellar material disappears, $\alpha$ should move from positive values, through the disc value of $-4/3$, to the photospheric $-3$, and the classes are ordered in just that way. But the classification measures geometry as much as age. A Class II disc seen edge-on hides its star behind the disc and can look like a Class I source, and a Class I source seen down its outflow cavity can look more evolved than it is. Foreground extinction by the parent cloud also steepens the near-infrared part and raises $\alpha$. For these reasons the classes describe the observed distribution, and turning them into ages needs statistics over many objects.

## Common misconceptions

A protostar does not shine by fusion: its luminosity comes from accretion and contraction, as the [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md) page shows. The infrared emission of an embedded object is not the star's own photosphere but reprocessed light from dust. And the classes are not sharp stages that every star passes through for fixed times; they are bins on a continuous change of shape, with boundaries set by convention.

## Connections

This page builds on the collapse, disc and accretion physics of [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md) and on the infrared emission of [interstellar dust](../../astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction.md). The later stages are followed in *T Tauri stars*, *Pre-main-sequence evolution and Hayashi tracks* and *Protostellar jets and Herbig–Haro objects*, and the discs that survive into Class II and III are where *planet formation* proceeds.
