---
id: geology/stratigraphy-and-dating/radiometric-dating-principles
title: Principles of radiometric dating
summary: How rocks and minerals are dated from the decay of radioactive parent isotopes into daughters, with half-lives, the age equation, closure temperature, isochrons and the main sources of uncertainty.
prerequisites: [nuclear-physics/decays/radioactive-decay-law, evolutionary-biology/history-of-life/geological-time-scale]
tags: [geology, geochronology, radioactivity, isotopes]
aliases: [datazione radiometrica, datazione radioattiva, metodo dell'isocrona]
references:
  - title: "Half-Lives for Several Radioactive Isotopes"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68871/index.cnxml
    license: CC-BY-4.0
    note: Checked the half-lives of potassium-40, rubidium-87, thorium-232, uranium-235, uranium-238 and carbon-14.
  - title: "Half Life and Radiometric Dating"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m63183/index.cnxml
    license: CC-BY-4.0
    note: Checked that the uranium-238 series ends at lead-206 and that the parent to daughter ratio dates the solidification of a rock.
  - title: "Radiometric dating"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Radiometric_dating
    license: CC-BY-SA-4.0
    note: Checked closure temperature, argon closure in mica and hornblende, zircon, the rubidium-87 half-life and the electron-capture exception to constant decay.
  - title: "Isochron dating"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Isochron_dating
    license: CC-BY-SA-4.0
    note: Checked the isochron equation, the need for a stable reference isotope, cogenetic samples and the meaning of slope and intercept.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A radioactive isotope locked inside a crystal is a clock that cannot be wound back or sped up. From the moment the crystal stops exchanging atoms with its surroundings, the parent atoms decay at a rate fixed by nuclear physics, and their daughters pile up beside them. Measure how many parents are left and how many daughters have been made, and the elapsed time follows from the decay law. Radiometric dating is the craft of turning that idea into reliable ages: choosing a parent with a suitable half-life, knowing when the clock started, correcting for daughter atoms that were there from the beginning, and estimating how far the answer can be trusted. It is what put absolute numbers on the [geological time scale](../../evolutionary-biology/history-of-life/geological-time-scale.md).

## Parents, daughters and half-lives

A *parent* isotope is a radioactive nuclide; its *daughter* is the stable nuclide it ends up as, either in one step or at the end of a chain of short-lived intermediates. Potassium-40 decays to argon-40 (and to calcium-40), rubidium-87 to strontium-87 by beta decay, and uranium-238 to lead-206 through a series of alpha and beta decays whose intermediate members are short-lived compared with the parent. What makes a pair useful for geology is mostly its half-life. The values below are those listed in the OpenStax chemistry tables.

| Parent | Daughter | Half-life (years) |
|---|---|---|
| carbon-14 | nitrogen-14 | $5730$ |
| potassium-40 | argon-40, calcium-40 | $1.27\times10^{9}$ |
| uranium-235 | lead-207 | $7.03\times10^{8}$ |
| uranium-238 | lead-206 | $4.47\times10^{9}$ |
| thorium-232 | lead-208 | $1.4\times10^{10}$ |
| rubidium-87 | strontium-87 | $4.7\times10^{10}$ |

A clock is readable only while an appreciable amount of parent remains and an appreciable amount of daughter has formed. As a rough rule a method works from about a hundredth of a half-life to roughly ten half-lives, after which too little parent is left to measure well. That is why carbon-14 dates archaeological wood but not dinosaurs, while the long-lived uranium, thorium, rubidium and potassium isotopes date rocks from millions to billions of years old. Detailed methods have their own pages: *radiocarbon dating*, *potassium-argon and argon-argon dating* and *uranium-lead dating*.

## The age equation

The [radioactive decay law](../../nuclear-physics/decays/radioactive-decay-law.md) says that the number of parent atoms $P$ falls as $P = P_0 e^{-\lambda t}$, where $P_0$ is the number when the clock started, $t$ the elapsed time and $\lambda$ the decay constant in $\mathrm{yr^{-1}}$, related to the half-life by $\lambda = \ln 2 / t_{1/2}$. We cannot measure $P_0$, because nobody was there to count. But in a closed system every parent atom that has gone has become one daughter atom $D^*$ (the star marks radiogenic daughters), so

$$
D^* = P_0 - P = P\left(e^{\lambda t} - 1\right).
$$

Both quantities on the right are measured today. Solving for $t$ gives the age equation

$$
t = \frac{1}{\lambda}\ln\!\left(1 + \frac{D^*}{P}\right).
$$

Two checks. When $D^*/P$ is small, $\ln(1+x)\approx x$ and $t \approx (D^*/P)/\lambda$: daughters grow linearly at first, at a rate $\lambda P$. When $D^*/P = 1$, half the original parents are gone and $t = \ln 2/\lambda = t_{1/2}$, as it must be. Dimensionally, $D^*/P$ is a pure number and $1/\lambda$ is a time.

Ratios matter, not absolute amounts. A mass spectrometer measures isotope ratios far more precisely than it measures absolute quantities, which is why ages are always built from ratios such as $^{87}\mathrm{Sr}/^{86}\mathrm{Sr}$.

## When the clock starts: closure

The equation assumes that the system was *closed*: no parent or daughter entered or left after time zero. In a hot rock that is not true. Atoms diffuse through crystal lattices, and a small daughter such as argon, a noble gas, escapes easily. As a mineral cools, diffusion slows sharply, because the diffusion coefficient falls exponentially with inverse temperature. Below some temperature the daughter is effectively trapped. That temperature is the mineral's *closure temperature* for that isotope system, and the age measured is the time since the mineral cooled through it, not necessarily the time the rock formed.

Closure temperature depends on the mineral, the element, the grain size and the cooling rate. Zircon has a very high closure temperature for lead, so a zircon age usually records crystallisation of the magma, while for argon the closure temperature is only about $350\,°\mathrm{C}$ in mica and about $500\,°\mathrm{C}$ in hornblende. A granite can therefore give a zircon age older than its biotite age, and the difference measures how slowly the body cooled. Metamorphism that reheats a rock can reset low-closure systems while leaving high-closure ones intact. Far from being a nuisance, this lets geochronologists reconstruct thermal histories.

## Inherited daughters and the isochron

The second assumption is that all daughter atoms are radiogenic. Usually they are not. Strontium-87 is present in every magma before any rubidium decays, so the measured $^{87}\mathrm{Sr}$ is the initial amount plus the radiogenic part. Dividing every term by a stable, non-radiogenic isotope of the daughter element, here $^{86}\mathrm{Sr}$, gives

$$
\left(\frac{^{87}\mathrm{Sr}}{^{86}\mathrm{Sr}}\right)_\text{now} = \left(\frac{^{87}\mathrm{Sr}}{^{86}\mathrm{Sr}}\right)_0 + \frac{^{87}\mathrm{Rb}}{^{86}\mathrm{Sr}}\left(e^{\lambda t} - 1\right).
$$

This is the equation of a straight line, $y = y_0 + x\,(e^{\lambda t}-1)$. Minerals that crystallised together from one melt share the same initial ratio $y_0$, because chemical processes hardly separate isotopes of one heavy element, but they took up different amounts of rubidium. Plot each mineral's measured $x$ and $y$: if the system stayed closed, the points fall on a line, the *isochron*. Its slope gives the age and its intercept gives the initial ratio, so the unknown initial daughter is solved for rather than assumed. A straight, well-fitted line is itself a test of the closed-system assumption; scatter beyond the analytical error warns that something has disturbed the rock.

![Rubidium-strontium isochron of an illustrative granite: four minerals started on the dashed horizontal line of the initial ratio, each moved up by an amount proportional to its rubidium content, shown by the dotted arrows, and today lie on the solid line whose slope gives an age of 1.0 billion years.](../../../figures/geology/stratigraphy-and-dating/rb-sr-isochron.svg)

## A worked isochron

Consider four minerals separated from one granite. The numbers are invented for illustration but are of a realistic size. Their measured ratios are $^{87}\mathrm{Rb}/^{86}\mathrm{Sr} = 0.20, 1.00, 2.00, 3.50$ and $^{87}\mathrm{Sr}/^{86}\mathrm{Sr} = 0.7070, 0.7189, 0.7337, 0.7560$. The slope between the two end points is $(0.7560 - 0.7070)/(3.50 - 0.20) = 0.0148$. With $t_{1/2} = 4.7\times10^{10}$ years, $\lambda = 0.693/4.7\times10^{10} = 1.47\times10^{-11}\,\mathrm{yr^{-1}}$, and

$$
t = \frac{\ln(1 + 0.0148)}{1.47\times10^{-11}\,\mathrm{yr^{-1}}} \approx 1.0\times10^{9}\,\mathrm{yr}.
$$

A least-squares fit to all four points does the same job more carefully:

```python
import numpy as np
x = np.array([0.20, 1.00, 2.00, 3.50])        # 87Rb/86Sr
y = np.array([0.7070, 0.7189, 0.7337, 0.7560])  # 87Sr/86Sr
slope, y0 = np.polyfit(x, y, 1)
lam = np.log(2) / 4.7e10                        # per year
t = np.log(1 + slope) / lam
print(f"slope {slope:.5f}, initial ratio {y0:.4f}, age {t/1e9:.2f} Gyr")
```

```output
slope 0.01484, initial ratio 0.7040, age 1.00 Gyr
```

The initial ratio of $0.7040$ is a further piece of information: it tells us about the source of the magma, because rocks that have spent a long time rich in rubidium, such as old continental crust, carry higher strontium ratios than the mantle.

## How precise and how accurate

An age carries several kinds of uncertainty. *Analytical* uncertainty comes from counting ions in the mass spectrometer and from the scatter of points about an isochron; it shrinks with better instruments and more measurements. *Decay-constant* uncertainty affects every age from one system in the same way. The rubidium-87 half-life is an example: the OpenStax table gives $4.7\times10^{10}$ years, while other compilations round it to $5\times10^{10}$ years, a difference of about six percent. Because $t \approx (D^*/P)/\lambda$ for small ratios, a decay constant wrong by a few percent shifts every rubidium-strontium age by the same few percent. Comparing systems with independently measured decay constants, uranium-238 against uranium-235 for instance, is the standard cross-check. *Geological* uncertainty is the largest and hardest to quantify: open-system behaviour, mixing of magmas with different initial ratios, which can produce straight lines with no age meaning, and inherited older crystals.

It follows that a quoted age such as $1000 \pm 10$ million years is a statement about the measurement under stated assumptions. Accuracy depends on whether those assumptions hold, which is why dates are combined with field relations and, where possible, with several isotope systems.

## Common misunderstandings

A frequent mistake is to think that radiometric dating dates fossils or sediments directly. It dates the moment a mineral closed, usually in an igneous or metamorphic rock; sedimentary layers are bracketed by dating volcanic ash beds or intrusions above and below them, using the *principles of stratigraphy*. Radiocarbon, which dates once-living material itself, is the exception.

Another is to suppose that decay rates may have varied enough to undo the method. Decay constants depend on the nucleus, and the slight changes seen in electron-capture decays under extreme chemical conditions are far too small to matter. Agreement between systems with very different decay modes would be a remarkable coincidence if their rates had drifted.

Finally, an age is not "the age of the rock" in an absolute sense but the time since a particular mineral cooled through its closure temperature for a particular isotope system. Several honest, correct ages can be obtained from one rock.

## Where this leads

This page builds on the decay law and on the relative ordering of the time scale. The methods built on it, *radiocarbon dating*, *potassium-argon and argon-argon dating* and *uranium-lead dating* with its concordia diagram, treat the details of each system, and the *age of the Earth* page follows how lead isotopes in meteorites gave the age of the planet.
