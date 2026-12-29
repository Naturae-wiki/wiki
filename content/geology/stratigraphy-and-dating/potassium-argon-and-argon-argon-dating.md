---
id: geology/stratigraphy-and-dating/potassium-argon-and-argon-argon-dating
title: "Potassium-argon and argon-argon dating"
summary: "Dating volcanic rocks by the decay of potassium-40, step heating in the argon-argon method, and argon loss."
prerequisites: [geology/stratigraphy-and-dating/radiometric-dating-principles]
tags: [radiometric-dating, geochronology, argon, potassium, closure-temperature]
aliases: ["datazione potassio-argon", "metodo argon-argon", "metodo K-Ar"]
references:
  - title: "K–Ar dating"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/K%E2%80%93Ar_dating
    license: CC-BY-SA-4.0
    note: "Checked: age equation, decay constants, isotopic abundance, composition of air argon, excess and lost argon, 1948 test by Aldrich and Nier, 3840-year sanidine."
  - title: "Argon–argon dating"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Argon%E2%80%93argon_dating
    license: CC-BY-SA-4.0
    note: "Checked: irradiation, age equation with J, need for a standard, closure temperatures, recalibration by 0.65 percent."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Potassium is a common element in rocks, and a tiny part of it is radioactive. One of its decay products is argon, a gas that forms no chemical bonds. While lava is molten, argon can escape. Once crystals have formed and cooled, new argon atoms are trapped inside them. A volcanic mineral thus works like an hourglass that is emptied by the eruption and then begins to fill. Measure how much argon has collected and how much potassium feeds it, and you know when the eruption took place.

Few methods cover such a range: from a few thousand years, in favourable cases, to the age of the oldest rocks. The method's weak point is the same as its strength. A gas that leaves the melt so easily may also leave a crystal that is later reheated.

## The clock

Natural potassium contains $0.0117\%$ of $\mathrm{^{40}K}$. This isotope decays in two ways: about $89.6\%$ of the decays give $\mathrm{^{40}Ca}$ and $10.4\%$ give $\mathrm{^{40}Ar}$. With the decay constants

$$
\lambda_\text{Ar} = 0.5757\times10^{-10}\unit{yr^{-1}},\qquad \lambda_\text{Ca} = 4.9548\times10^{-10}\unit{yr^{-1}},
$$

the total is $\lambda = \lambda_\text{Ar} + \lambda_\text{Ca} = 5.5305\times10^{-10}\unit{yr^{-1}}$, a half-life of $1.25$ billion years.

Let $K$ be the number of $\mathrm{^{40}K}$ atoms today and $A$ the number of $\mathrm{^{40}Ar}$ atoms produced by decay since the clock started, called **radiogenic** argon, $\mathrm{^{40}Ar^*}$. The [decay law](../../nuclear-physics/decays/radioactive-decay-law.md) gives the number of potassium atoms at the start as $Ke^{\lambda t}$. The number that have decayed is $K(e^{\lambda t} - 1)$, and a fraction $\lambda_\text{Ar}/\lambda$ of these became argon:

$$
A = \frac{\lambda_\text{Ar}}{\lambda}\,K\left(e^{\lambda t} - 1\right)
\quad\Longrightarrow\quad
t = \frac1\lambda\ln\left(1 + \frac{\lambda}{\lambda_\text{Ar}}\frac AK\right).
$$

The calcium branch is useless for most rocks, since they contain plenty of ordinary $\mathrm{^{40}Ca}$ already. For young rocks $\lambda t$ is small and $t \approx A/(\lambda_\text{Ar}K)$, which is too old by about $1\%$ at $40\unit{Ma}$.

The equation gives a true age if no radiogenic argon was present at the start, if none has been gained or lost since, and if argon from the air has been subtracted.

## A potassium-argon age

Potassium and argon are measured on two separate portions of the sample. The argon is released by melting in a vacuum and counted with a [mass spectrometer](../../analytical-chemistry/spectroscopic-analysis/mass-spectrometry.md), after adding a known amount of $\mathrm{^{38}Ar}$ for comparison.

**Example (invented measurements).** A basalt contains $1.2\%$ potassium by mass. One gram holds $0.012/39.10 = 3.07\times10^{-4}\unit{mol}$ of potassium, and $1.17\times10^{-4}$ of it is $\mathrm{^{40}K}$: $K = 3.59\times10^{-8}\unit{mol}$. The gas contains $1.050\times10^{-11}\unit{mol}$ of $\mathrm{^{40}Ar}$ and $2.40\times10^{-14}\unit{mol}$ of $\mathrm{^{36}Ar}$.

*Air correction.* The isotope $\mathrm{^{36}Ar}$ is not made by potassium, so it is taken to come from the air, where $\mathrm{^{40}Ar/^{36}Ar} = 99.6/0.337 \approx 295.5$. The atmospheric part of the $\mathrm{^{40}Ar}$ is $295.5\times2.40\times10^{-14} = 7.09\times10^{-12}\unit{mol}$, about two thirds of the total. The radiogenic part is $A = 3.41\times10^{-12}\unit{mol}$.

*Age.* $A/K = 9.49\times10^{-5}$, and

$$
t = \frac{\ln(1 + 9.607\times9.49\times10^{-5})}{5.5305\times10^{-10}\unit{yr^{-1}}} = 1.65\times10^6\unit{yr}.
$$

*Sensitivity.* If the air correction is wrong by $1\%$, the age changes by $2.1\%$. In a rock only $10\,000$ years old the radiogenic part would be $2.1\times10^{-14}\unit{mol}$. With the same amount of air it would be $0.3\%$ of the total, lost in the uncertainty. Young samples therefore need minerals rich in potassium and special care. In this way sanidine crystals from southern Italy have been dated to $3840 \pm 180$ years, in agreement with radiocarbon.

## The argon-argon method

In the $\mathrm{^{40}Ar/^{39}Ar}$ method the sample is first placed in a nuclear reactor. Fast neutrons turn some of the ordinary potassium into argon:

$$
\mathrm{^{39}K} + \mathrm n \rightarrow \mathrm{^{39}Ar} + \mathrm p .
$$

This $\mathrm{^{39}Ar}$ stands in for the potassium. Parent and daughter are now two isotopes of the same gas, and their ratio $R = \mathrm{^{40}Ar^*/^{39}Ar}$ comes from a single measurement on a single grain. The number of $\mathrm{^{39}Ar}$ atoms is proportional to $K$, so the age equation becomes

$$
t = \frac1\lambda\ln(1 + JR).
$$

The constant $J$ contains the neutron dose, which is hard to calculate. It is found from a **standard** of known age irradiated beside the sample. If a standard of $28.2\unit{Ma}$ gives $R_s = 7.80$, then $J = (e^{\lambda t_s} - 1)/R_s = 2.015\times10^{-3}$. A sample with $R = 18.4$ in the same package has $t = 65.8\unit{Ma}$. The method is thus relative: an error in the age of the standard passes to every sample. When the common standard was recalibrated against astronomical cycles in sediments, ages rose by about $0.65\%$, which moved the end of the Cretaceous from $65.5$ to about $66.0\unit{Ma}$.

## Step heating and argon loss

The great advantage of a single gas is that it can be released a little at a time. The sample is heated in steps, and each step gives an apparent age. The plot of age against the fraction of $\mathrm{^{39}Ar}$ released is the **age spectrum**.

In an undisturbed grain every step gives the same age, a **plateau**. Suppose instead that a grain formed at $100\unit{Ma}$ was reheated at $20\unit{Ma}$. Argon [diffuses](../../materials-engineering/microstructure-and-metals/solid-state-diffusion.md) out through the surface, so the rim is emptied and the centre keeps most of its gas.

![Computed model of a spherical grain that formed at 100 Ma and lost 25 percent of its argon at 20 Ma. Left: radiogenic argon from the centre (0) to the rim (1). Right: age spectrum. The first steps, fed by the rim, approach the age of the heating; the last approach the original age; a potassium-argon analysis of the whole grain would give 80 Ma](../../../figures/geology/stratigraphy-and-dating/argon-loss-and-age-spectrum.svg)

In the model a quarter of the argon is lost. The first step gives $25\unit{Ma}$, close to the heating. The last gives $95\unit{Ma}$, a minimum for the formation. A K-Ar analysis, which melts everything at once, would give $80\unit{Ma}$, the date of no event at all, and nothing would reveal the problem.

Slow cooling can be read in a similar way. A mineral starts to hold its argon below its [closure temperature](radiometric-dating-principles.md): about $550\unit{^\circ C}$ for hornblende, $400\unit{^\circ C}$ for muscovite, $300\unit{^\circ C}$ for biotite. If these minerals from one granite give, say, $60$, $54$ and $50\unit{Ma}$, the rock cooled by $25\unit{^\circ C}$ per million years throughout. None of the three is the age of intrusion.

## Common mistakes and limits

- **Assuming that no argon was present at the start.** Lava chilled under deep water can trap *excess argon* before it escapes. Some sea-floor basalts known to be young have given ages up to $43$ million years. Fragments of older rock in a lava have a similar effect. Both make the age too old.
- **Forgetting loss.** Reheating and weathering remove argon, and so do minerals that do not hold it well, such as some feldspars. The age is then too young.
- **Dating a sandstone by its grains.** They carry the ages of the rocks they came from. Dating a bed of volcanic ash between the sediments is a better way.
- **Trusting any flat spectrum.** Excess argon, if evenly spread, can produce a false plateau. Several grains and an independent method are the best check.
- **Irradiating very fine clays.** The reaction gives the $\mathrm{^{39}Ar}$ nucleus a kick (*recoil*), which can throw it out of a grain less than $2\unit{\mu m}$ thick. K-Ar remains useful there.
- **Comparing old and new ages carelessly.** Published ages depend on the decay constants and standards used. Half-lives between $1.25$ and $1.27$ billion years can be found in current sources.

The method became practical after 1948, when Aldrich and Nier showed that old potassium minerals contain more $\mathrm{^{40}Ar}$, relative to $\mathrm{^{36}Ar}$, than air does. It supplied the ages for the first [magnetic polarity time scale](magnetostratigraphy.md) and dated lavas at sites of early [human evolution](../../evolutionary-biology/history-of-life/human-evolution.md) in East Africa, such as Olduvai Gorge. For very old rocks [uranium-lead dating](uranium-lead-dating.md) is usually more precise, and for organic remains younger than about $50\,000$ years [radiocarbon](radiocarbon-dating.md) is the natural choice.
