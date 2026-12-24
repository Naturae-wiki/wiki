---
id: medical-physics/medical-physics/radiation-protection
title: "Radiation protection"
summary: "Principles and limits for protecting people from ionizing radiation, based on dose and risk."
prerequisites: [medical-physics/medical-physics/radiation-dosimetry]
tags: [medical-physics, radiation-protection, dose-limits, alara, shielding, inverse-square-law]
aliases: [radioprotezione, protezione dalle radiazioni ionizzanti]
references:
  - title: "Radiation protection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiation_protection"
    license: "CC-BY-SA-4.0"
    note: "ICRP principles of justification, optimization and dose limitation; time, distance, shielding; ALARA; exposure situations; limits of 20 mSv/yr (5-yr average, 50 max) and 1 mSv/yr."
  - title: "International Commission on Radiological Protection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/International_Commission_on_Radiological_Protection"
    license: "CC-BY-SA-4.0"
    note: "Founded 1928; the three principles from Publication 26 (1977); Publication 103 (2007)."
  - title: "Sievert"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sievert"
    license: "CC-BY-SA-4.0"
    note: "Nominal cancer risk of 5.5% per sievert under the linear no-threshold model; deterministic versus stochastic effects."
  - title: "Linear no-threshold model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Linear_no-threshold_model"
    license: "CC-BY-SA-4.0"
    note: "LNT as a prudent basis for protection at low doses; ICRP advice against summing trivial doses over large populations to predict cancers."
  - title: "Background radiation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Background_radiation"
    license: "CC-BY-SA-4.0"
    note: "World average natural dose about 2.4 mSv/yr, radon about 1.26 mSv/yr; chest X-ray 20 microSv; CT 1 to 20 mSv."
  - title: "X-Ray Mass Attenuation Coefficients (NIST Standard Reference Database 126): lead"
    author: "J. H. Hubbell and S. M. Seltzer, NIST"
    url: "https://physics.nist.gov/PhysRefData/XrayMassCoef/ElemTab/z82.html"
    license: "public-domain"
    note: "Lead mu/rho = 0.07102 cm^2/g at 1 MeV, used for the shielding example."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Ionizing radiation is useful, in X-ray imaging, radiotherapy, nuclear power and industry, and it is also harmful: the energy it leaves in tissue can kill cells and damage DNA. **Radiation protection** is the set of principles, quantities and practical rules that let people use radiation while keeping that harm acceptably small. Its logic rests on two kinds of effect. Large doses cause **deterministic** (tissue) effects, such as skin burns or radiation sickness, which appear only above a threshold dose and grow worse with dose. Small doses are assumed to cause **stochastic** effects, chiefly cancer, whose *probability*, not severity, rises with dose. Protection aims to prevent deterministic effects altogether and to keep the risk of stochastic effects as low as reasonably achievable. The quantities it uses, absorbed, equivalent and effective dose, are defined in [dosimetry](radiation-dosimetry.md); this page explains how they are turned into principles, limits and practical measures.

## The three principles

The International Commission on Radiological Protection (ICRP), founded in 1928, sets out the framework that most national regulations follow. Its current general recommendations are ICRP Publication 103 (2007). They rest on three principles:

1. **Justification.** Any decision that changes radiation exposure must do more good than harm. An X-ray examination is justified if the diagnostic information outweighs the small risk; a scan with no clinical question is not.
2. **Optimization.** Once an exposure is justified, the number of people exposed and their doses should be kept **as low as reasonably achievable** (ALARA), taking economic and social factors into account. This is not "as low as possible": the effort spent should be in proportion to the risk avoided.
3. **Dose limits.** In planned situations, the total dose to an individual from all regulated sources must not exceed set limits.

The ICRP distinguishes **planned** exposure situations (a hospital department, a nuclear plant), **emergency** situations and **existing** ones (natural radon in homes), and three categories of exposed people: workers, patients and the public.

## Dose limits

The limits in ICRP Publication 103 are expressed in effective dose $E$, in sieverts:

| Category | Limit on effective dose |
|---|---|
| Occupational | $20\unit{mSv}$ per year, averaged over defined 5-year periods, and no more than $50\unit{mSv}$ in any single year |
| Public | $1\unit{mSv}$ per year |

Separate limits on equivalent dose protect particular organs, such as the lens of the eye and the skin, from deterministic effects. Medical exposures of patients have no dose limit: they are controlled by justification and optimization, since a limit could stop a patient from receiving a needed examination or treatment.

To judge these numbers, compare them with what everyone receives anyway. The worldwide average dose from natural background is about $2.4\unit{mSv}$ per year, about half of it from inhaled radon. A chest X-ray gives an effective dose of about $20\unit{\mu Sv}$, a CT scan from about $1$ to $20\unit{mSv}$.

## Where the limits come from: the linear no-threshold model

Deterministic effects have thresholds, of the order of $0.1\unit{Gy}$ or more of acute dose, so limits set well below them prevent those effects. For stochastic effects no threshold has been demonstrated, and at low doses the risk is too small to measure directly against the natural rate of cancer. Radiation protection therefore assumes the **linear no-threshold (LNT) model**: the extra risk is proportional to the effective dose, with no safe level,

$$
\text{risk} \approx \alpha\,E, \qquad \alpha \approx 5.5\%\ \text{per sievert},
$$

where $\alpha$ is the nominal risk coefficient for cancer adopted by the ICRP. LNT is a prudent working assumption, not an established law; some argue it overstates low-dose risk. It explains why optimization matters: if every dose carries some risk, reducing doses always helps, even far below the limits. With $\alpha = 5.5\%/\mathrm{Sv}$, the public limit of $1\unit{mSv}$ per year corresponds to an estimated extra lifetime risk of about $5.5\times10^{-5}$ per year of exposure.

## Time, distance and shielding

For an external source, the dose received is controlled in three ways.

**Time.** At a constant dose rate $\dot D$, the dose is $\dot D\,t$: halve the time, halve the dose.

**Distance.** A small source emits radiation equally in all directions. If the surrounding air absorbs little, the same number of photons per second crosses every sphere centred on the source, and a sphere of radius $r$ has area $4\pi r^2$. The fluence rate, and with it the dose rate, falls as the **inverse square** of the distance:

$$
\dot D(r) = \dot D(r_0)\left(\frac{r_0}{r}\right)^2 .
$$

**Shielding.** A layer of material of thickness $x$ reduces a narrow photon beam by $e^{-\mu x}$, where $\mu$ is the linear attenuation coefficient of the material at the photon energy (the subject of [photon attenuation](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md)). Dense, high-$Z$ materials such as lead are used for gamma rays and X-rays; concrete for large rooms; light materials such as plastic for beta particles, which also avoids the X-rays (bremsstrahlung) that fast electrons emit when stopped in heavy materials.

![Dose rate near a point gamma source of 1 MeV photons, assumed 200 μSv/h at 1 m, against distance on log-log axes: no shield (red, solid), behind 1 cm of lead (blue, dashed) and behind 3 cm of lead (green, dotted), with markers at 1, 2 and 3 m. Each curve falls with slope −2, the inverse-square law; lead moves it down by a constant factor. The ochre line is 10 μSv/h, 20 mSv spread over 2000 working hours.](../../../figures/medical-physics/medical-physics/time-distance-shielding.svg)

The figure combines the last two rules. On log-log axes the inverse-square law is a straight line of slope $-2$, and each centimetre of lead shifts the whole line down by the same factor.

## Worked example

A technician must spend $30$ minutes near a small source of $1\unit{MeV}$ gamma rays whose dose rate is $200\unit{\mu Sv/h}$ at $1\unit{m}$ (a value assumed for the example).

- **At 1 m, unshielded:** $200\unit{\mu Sv/h}\times 0.5\unit{h} = 100\unit{\mu Sv}$.
- **At 3 m:** the dose rate drops by $(1/3)^2 = 1/9$ to $22.2\unit{\mu Sv/h}$, and the dose to $11.1\unit{\mu Sv}$.
- **At 3 m behind 3 cm of lead:** for lead at $1\unit{MeV}$, NIST tabulates $\mu/\rho = 0.0710\unit{cm^2/g}$; with density $11.34\unit{g/cm^3}$, $\mu = 0.805\unit{cm^{-1}}$. Three centimetres transmit $e^{-0.805\times3} = e^{-2.42} = 0.089$, so the dose rate is $1.98\unit{\mu Sv/h}$ and the dose about $1.0\unit{\mu Sv}$.

Distance and shielding together cut the dose a hundredfold, from $100$ to about $1\unit{\mu Sv}$, without shortening the job. For scale, the natural background gives about $2.4\unit{mSv}/365 \approx 6.6\unit{\mu Sv}$ a day, and the annual occupational limit of $20\unit{mSv}$ is $200$ times the unshielded dose of this one task.

## Checks

- **Dimensions.** $\dot D\,t$ is $(\mathrm{Sv/h})(\mathrm{h}) = \mathrm{Sv}$. In $e^{-\mu x}$, $\mu x$ is a pure number. The risk $\alpha E$ is a probability, so $\alpha$ is per sievert.
- **Limits of the inverse-square law.** As $r \to 0$ it would predict an infinite dose rate; in reality the source has a finite size, and the law holds only at distances large compared with it. Far from the source, absorption and scattering in air add corrections.
- **The shield estimate is optimistic.** The narrow-beam factor $e^{-\mu x}$ ignores photons scattered in the shield that still reach the worker; a real calculation multiplies by a build-up factor greater than one.

## Common mistakes

- **Treating the limit as a safe line.** Under LNT, doses below the limit carry proportionally smaller risk, not zero risk, which is why optimization applies below it.
- **Using effective dose for one person, or for high doses.** Effective dose is a protection quantity for reference people. It is not meant to predict an individual's risk, nor to judge deterministic effects, which are assessed from absorbed dose in gray.
- **Multiplying tiny doses by huge populations.** The ICRP advises against using collective doses of trivial exposures to predict numbers of cancers.
- **Shielding beta sources with lead.** Fast electrons stopped in lead produce bremsstrahlung X-rays; a light material first, with lead behind it if needed, works better.
- **Applying inverse-square to a beam.** A collimated beam or a large flat source does not spread out spherically.

This page explains physics and is not medical or legal advice: limits in force are set by national regulators, and protection in practice is the responsibility of qualified experts.

## Connections

The page builds on [dosimetry](radiation-dosimetry.md) for absorbed, equivalent and effective dose, and on the exponential attenuation of photons (*photon attenuation*) for shielding. The same inverse-square geometry appears in the [energy transport by waves](../../mechanics/mechanical-waves/energy-transport-by-waves.md) from a point source. Later pages apply these principles: *X-ray imaging and CT*, where optimization means the lowest dose that gives a diagnostic image, *nuclear medicine*, where the source is inside the patient and the [radioactive decay law](../../nuclear-physics/decays/radioactive-decay-law.md) sets how long it stays, and *photon radiotherapy*, where large doses to a tumour are justified and the protection effort goes into sparing healthy tissue and staff.
