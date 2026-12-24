---
id: experimental-methods/detectors-and-accelerators/semiconductor-detectors
title: "Semiconductor detectors"
summary: "Silicon and germanium detectors that collect charge from electron-hole pairs created by radiation."
prerequisites: []
tags: [experimental-methods, radiation-detectors, silicon, germanium, pn-junction, energy-resolution]
aliases: [rivelatori a semiconduttore, rivelatori al silicio, rivelatori al germanio iperpuro]
references:
  - title: "Semiconductor detector"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Semiconductor_detector"
    license: "CC-BY-SA-4.0"
    note: "Pairs proportional to energy, cheaper than ion pairs in gas, higher density, better resolution, germanium layers of centimetres cooled to 77 K. No numerical values for silicon."
  - title: "Depletion region"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Depletion_region"
    license: "CC-BY-SA-4.0"
    note: "Fixed ionized donors and acceptors, wider layer under reverse bias, extending mainly into the lightly doped side, field and potential by integrating the charge density."
  - title: "Germanium and Silicon Detectors for WIMP Searches: Key Experimental Insights"
    author: "M. Mirzakhani, S. Maludze"
    url: "https://arxiv.org/abs/2409.08900"
    license: "CC-BY-4.0"
    note: "Germanium only: about 2.9 eV per electron-hole pair at low temperature and a gap of about 0.7 eV."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A semiconductor detector is a solid version of an ionization chamber. Radiation crossing a crystal of silicon or germanium frees charges along its path, an electric field sweeps them to electrodes, and the charge collected measures the energy deposited. Two things make the solid better than a gas. It is over a thousand times denser, so a thin layer is enough to detect a particle. And freeing one pair of charges costs only about $3\unit{eV}$, a tenth of what it costs in a gas, so the same energy gives ten times more charge and smaller relative fluctuations.

There is one difficulty. Unlike a gas, a semiconductor at room temperature already conducts: it contains mobile charges of its own, far more than the radiation adds. The trick that makes these detectors possible is to sweep the crystal clean of mobile charges first, by using it as a reverse-biased diode.

## Electron-hole pairs

In a semiconductor crystal the electrons that bind the atoms fill a band of energies, the *valence band*. Above it, separated by a **band gap** $E_g$, lies the nearly empty *conduction band*, where electrons are free to move. Radiation lifts electrons across the gap. Each leaves behind a **hole**, a vacancy that moves through the crystal like a positive charge $+e$, as neighbouring electrons step into it. An electron and a hole are the solid's equivalent of the electron-ion pair in a gas, except that both are mobile and fast.

If the radiation deposits an energy $E$, the mean number of pairs is

$$
N = \frac{E}{w},
$$

with $w$ the mean energy per pair.

| | silicon | germanium |
|---|---|---|
| band gap at $300\unit{K}$ | $1.12\unit{eV}$ | $0.67\unit{eV}$ |
| energy per pair $w$ | $3.65\unit{eV}$ ($300\unit{K}$) | $2.96\unit{eV}$ ($77\unit{K}$) |
| atomic number | $14$ | $32$ |
| density | $2.33\unit{g/cm^3}$ | $5.32\unit{g/cm^3}$ |

The energy $w$ is several times $E_g$ because the fast electrons and holes also lose energy to vibrations of the crystal, and a pair can be made only if both energy and momentum balance.

**Signal and background.** A fast particle crossing $300\unit{\mu m}$ of silicon typically frees about $80$ pairs per micrometre, $24\,000$ in all, a charge of $3.8\times10^{-15}\unit{C}$. Pure silicon at room temperature contains about $10^{10}$ thermally freed electrons per $\mathrm{cm^3}$, so a plate $1\unit{cm^2}$ wide and $300\unit{\mu m}$ thick holds $3\times10^8$ of them, ten thousand times the signal. Doped silicon holds many more.

## Emptying the crystal: the depletion layer

Real crystals contain impurities. A **donor** atom gives up an electron to the conduction band and stays behind as a fixed positive ion; an **acceptor** captures an electron, leaving a mobile hole and a fixed negative ion. Material with excess donors is called n-type, with excess acceptors p-type.

Take a plate of lightly doped n-type silicon, with $N_D$ donors per unit volume, and make one face heavily p-type (p+). Apply a **reverse bias**: the p+ side negative, the opposite face positive. The electrons are pulled away from the junction and leave a **depletion layer** with no mobile charges, only the fixed donor ions, of charge density $\rho = eN_D$.

The width of this layer follows from *Gauss's law*, in the one-dimensional form $\dd E_x/\dd x = \rho/\varepsilon$, where $\varepsilon$ is the permittivity of the crystal ($11.7\,\varepsilon_0$ for silicon, $16\,\varepsilon_0$ for germanium). Let $x$ be the depth from the junction and $W$ the depletion width, and assume that $N_D$ is uniform, that the layer has a sharp edge, and that the p+ side is doped so heavily that its own depleted part is negligible. The field points towards the p+ side, so $E_x < 0$; let $\mathcal E = -E_x$ be its magnitude. It vanishes at the edge of the layer, $x = W$, so integrating from there gives

$$
\mathcal E(x) = \frac{eN_D}{\varepsilon}\,(W - x).
$$

The voltage across the layer is the integral of the field,

$$
V = \int_0^W \mathcal E\,\dd x = \frac{eN_D W^2}{2\varepsilon}
\quad\Longrightarrow\quad
W = \sqrt{\frac{2\varepsilon V}{eN_D}}.
$$

(Strictly, $V$ is the applied voltage plus the junction's built-in potential, about half a volt, which is negligible here.) The layer grows as the square root of the voltage. The whole plate of thickness $d$ is active once $W = d$, at the **full depletion voltage**

$$
V_d = \frac{eN_D d^2}{2\varepsilon}.
$$

**Example: silicon.** For $N_D = 10^{12}\unit{cm^{-3}}$ and $d = 300\unit{\mu m}$, $V_d = 70\unit{V}$. At $30\unit{V}$ only $197\unit{\mu m}$ would be depleted. At $100\unit{V}$ the mean field is $V/d = 3.3\unit{kV/cm}$. With mobilities (drift speed per unit field) of $1350\unit{cm^2/(V\,s)}$ for electrons and $450\unit{cm^2/(V\,s)}$ for holes, crossing the plate at the mean field takes about $7\unit{ns}$ and $20\unit{ns}$. The true times are somewhat longer, because at such fields the drift speed no longer grows in proportion to the field, but this is a fast detector.

**Example: germanium.** To absorb gamma rays one needs centimetres, not micrometres. With the same doping, $1\unit{cm}$ of silicon would need $77\unit{kV}$. The way out is purity. Germanium can be refined until only about $10^{10}$ electrically active impurities per $\mathrm{cm^3}$ remain, fewer than one per $10^{12}$ atoms, and then $V_d = 565\unit{V}$ for $1\unit{cm}$. This is **high-purity germanium** (HPGe).

![Left: a silicon plate used as a reverse-biased diode. A particle frees electrons and holes that drift to opposite faces; below, the field against depth at 30 V (dashed), where the last third of the plate is not depleted and has no field, and at 100 V (solid), above the full depletion voltage of 70 V. Right: the two gamma lines of cobalt-60 as recorded with germanium (solid, width 1.8 keV) and with a sodium iodide scintillator (dashed, width 73 keV), for equal numbers of counts, on a logarithmic scale and without the continuum under the peaks.](../../../figures/experimental-methods/detectors-and-accelerators/depleted-diode-and-germanium-lines.svg)

## Leakage current and cooling

Depletion removes the mobile charges, but heat keeps creating new pairs, and the field collects them as a **leakage current** whose fluctuations are noise. The number of thermal carriers varies mainly as $e^{-E_g/2k_BT}$, with $k_B$ the Boltzmann constant. In silicon the current roughly doubles for every $8\unit{K}$ near room temperature, and many silicon detectors can still work without strong cooling. Germanium has a smaller gap, and its leakage at room temperature would hide any signal. Cooling to $77\unit{K}$, the boiling point of liquid nitrogen, reduces its thermal carriers by more than fifteen powers of ten, and a germanium detector is always operated near that temperature (see [cryogenics](../instrumentation/cryogenics.md)).

## Energy resolution

If the ionizations were independent, $N$ would have a variance equal to its mean. They are not, because the total energy is fixed: the variance is $FN$, where the **Fano factor** $F$ is about $0.11$ in both materials. Since $E = wN$, the standard deviation of the energy is $\sigma_E = w\sqrt{FN} = \sqrt{FwE}$, and the full width at half maximum of a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) peak is

$$
\Delta E = 2.355\sqrt{F\,w\,E}.
$$

**Example.** Cobalt-60 emits a gamma ray of $1332.5\unit{keV}$. Fully absorbed in germanium it frees $N = 1332.5\times10^3/2.96 = 4.5\times10^5$ pairs, and

$$
\Delta E = 2.355\sqrt{0.11\times2.96\unit{eV}\times1.3325\times10^6\unit{eV}} \approx 1.55\unit{keV}.
$$

With electronic noise and incomplete charge collection added, good detectors achieve about $1.8\unit{keV}$, a resolution of $0.14\%$. Without the Fano factor the formula would give $4.7\unit{keV}$, more than what is observed, which shows directly that the ionizations are correlated. A NaI(Tl) crystal, for which every $662\unit{keV}$ gives only about $5000$ photoelectrons, has a width of some $70\unit{keV}$ at this energy. Germanium separates gamma lines that a *scintillation detector* merges into one bump.

## Measuring position

The electrode of a silicon plate can be divided into narrow strips or into pixels, each with its own amplifier. The strip that gives the signal tells where the particle passed. If strips are spaced by a pitch $p$, only one strip fires, and all positions across it are equally likely, the error $x$ is uniform between $-p/2$ and $p/2$, and

$$
\sigma_x^2 = \frac1p\int_{-p/2}^{p/2}x^2\,\dd x = \frac{p^2}{12}, \qquad \sigma_x = \frac{p}{\sqrt{12}}.
$$

A pitch of $50\unit{\mu m}$ gives $14\unit{\mu m}$. Sharing of charge between neighbouring strips can improve on this. Layers of such sensors around the collision point of an accelerator reconstruct tracks well enough to find particles that decayed after flying a few millimetres.

## Checks

- **Dimensions.** $eN_Dd^2/\varepsilon$ has units $(\mathrm{C\,m^{-3}})(\mathrm{m^2})/(\mathrm{F\,m^{-1}}) = \mathrm{C/F} = \mathrm{V}$.
- **Pure limit.** For $N_D \to 0$, $V_d \to 0$ and the field is uniform, $V/d$, as between the plates of a capacitor.
- **Above full depletion.** For $V > V_d$ the extra voltage adds a uniform field $(V - V_d)/d$: at $100\unit{V}$ the field in the example falls from $5.7$ to $1.0\unit{kV/cm}$ across the plate, with mean $3.3\unit{kV/cm}$.

## Common mistakes

- **Counting the charge twice.** $N$ pairs give a collected charge $Ne$, not $2Ne$. The electron and the hole of one pair together induce exactly one $e$ in the external circuit, each contributing the fraction of the plate's thickness that it crosses.
- **Identifying $w$ with the band gap.** Using $1.12\unit{eV}$ for silicon would overestimate the signal by a factor of three.
- **Expecting amplification.** In an ordinary silicon or germanium detector there is no gas-like multiplication, so low-noise electronics are essential. Avalanche photodiodes, which do multiply, are a separate design.
- **Choosing silicon for gamma spectroscopy.** At $1\unit{MeV}$ the photoelectric effect in silicon is tiny because of its low atomic number. Silicon suits charged particles and soft X-rays; germanium suits gamma rays.
- **Forgetting damage.** Intense radiation displaces atoms and creates traps and new charged centres, which raise the leakage current and change the depletion voltage.

## Connections

The ionization chamber, one of the *gaseous detectors*, shares the principle; the depletion layer is the *pn junction* of semiconductor physics put to work as a detector. The number of pairs from a charged particle follows from the [Bethe-Bloch formula](../../nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch.md), and gamma rays interact as described in [photon attenuation](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md). Silicon layers also serve as the active part of some *calorimeters*.
