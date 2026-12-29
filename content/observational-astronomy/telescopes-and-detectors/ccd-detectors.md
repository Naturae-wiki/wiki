---
id: observational-astronomy/telescopes-and-detectors/ccd-detectors
title: Charge-coupled devices in astronomy
summary: How a CCD turns photons into stored electrons in an array of potential wells, moves the charge packets to a single amplifier for readout, and why its efficiency and linearity replaced the photographic plate.
prerequisites: [experimental-methods/detectors-and-accelerators/semiconductor-detectors]
tags: [astronomy, detectors, instrumentation, semiconductors]
aliases: [CCD, dispositivo ad accoppiamento di carica, sensore CCD]
references:
  - title: "Astronomical Instruments, Visible-Light Detectors and Instruments"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59821/index.cnxml
    license: CC-BY-4.0
    note: Checked film efficiency of about 1 percent, CCD efficiencies of 60 to 70 percent and above 90 percent for the best, pixels and digital output, and the 1 micrometre long-wavelength limit.
  - title: "Large-format imaging systems based on solid-state detectors in optical astronomy"
    author: Vlasyuk, Afanasieva et al.
    url: https://arxiv.org/abs/2412.10833
    license: CC-BY-4.0
    note: Checked row-by-row transfer to an output register and one amplifier, cooled CCDs, transfer efficiencies near 0.999995, and that CMOS sensors have an amplifier in each pixel.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A photographic plate records perhaps one photon in a hundred and turns the rest into nothing. A **charge-coupled device**, or CCD, records most of the photons that reach it, keeps each pixel's count as a packet of electrons, and at the end of the exposure hands the astronomer a table of numbers proportional to the light that fell on each pixel. The idea behind it is simple: light frees electrons in silicon, a grid of electrodes holds those electrons where they were made, and by changing the electrode voltages in sequence the packets are passed from pixel to pixel, like buckets along a line, to one amplifier at the edge of the chip. That combination of high efficiency, linear response and digital output is why CCDs took over from photography as the standard detector for visible-light astronomy.

## A pixel as a potential well

A CCD is a slab of silicon covered by a thin insulating oxide on which rows of metal or polysilicon electrodes, the **gates**, are laid. Each gate with the oxide and silicon beneath it forms a metal-oxide-semiconductor capacitor. A positive voltage on a gate repels the majority holes in the p-type silicon below it and leaves a depleted region in which free electrons have lower potential energy than in the surroundings: a **potential well**. Channel stops, strips of heavily doped silicon, wall the wells off in the other direction. A pixel is a group of usually three adjacent gates together with its channel stops, so the chip is a two-dimensional array of wells that can each hold a packet of electrons.

## From photon to electron

As explained for [semiconductor detectors](../../experimental-methods/detectors-and-accelerators/semiconductor-detectors.md), a photon absorbed in silicon can lift an electron from the valence band to the conduction band if its energy exceeds the band gap, $E_g = 1.12\unit{eV}$ at room temperature. The longest wavelength that can do this is

$$
\lambda_\text{max} = \frac{hc}{E_g} = \frac{1240\unit{eV\,nm}}{1.12\unit{eV}} = 1110\unit{nm},
$$

which is why silicon CCDs, like photographic emulsions, become insensitive at about $1\unit{\mu m}$; in practice the sensitivity falls before this limit because longer-wavelength photons pass through the thin sensitive layer without being absorbed. A visible photon has an energy of $2$ to $3\unit{eV}$, less than the average $3.65\unit{eV}$ needed per electron-hole pair, so it frees one electron. X-ray photons free many, which lets a CCD measure their energy as well.

The fraction of incident photons that produce a collected electron is the **quantum efficiency** (QE). Photons can be reflected at the surface, absorbed in the gate structure before reaching the silicon, or pass through it. Illuminating the chip from the back, after thinning it so that the electrons are made close to the wells, and adding an anti-reflection coating raise the QE. Typical astronomical CCDs record $60$ to $70$ percent of the photons, and the best exceed $90$ percent, against about $1$ percent for a photographic plate.

## Moving the charge: clocking and readout

During the exposure the gate voltages stay fixed and each well fills in proportion to the light. To read out, the voltages are cycled. In a three-phase device every third gate is wired together, giving three phases $\varphi_1$, $\varphi_2$, $\varphi_3$. If $\varphi_1$ is high the electrons sit under the $\varphi_1$ gates. Raising $\varphi_2$ widens the well over two gates, and then lowering $\varphi_1$ squeezes the packet under $\varphi_2$ alone. Three such steps move every packet one pixel along its column, all at once.

![Three-phase clocking in a CCD: at time t1 the electrons sit in the deep well under a high phase-1 gate, at t2 phases 1 and 2 are both high and the well spreads over two gates, and at t3 only phase 2 is high, so the packet has moved one gate to the right; three such steps move it a whole pixel.](../../../figures/observational-astronomy/telescopes-and-detectors/ccd-charge-transfer.svg)

The packets in the last row are shifted into a **serial register**, which moves them one at a time, by the same clocking, to an output amplifier. There each packet is converted to a small voltage, then digitised by an analogue-to-digital converter. The result is recorded in analogue-to-digital units (ADU), related to electrons by a fixed, calibrated gain. Because the whole image passes through one or a few amplifiers, readout of a large chip takes many seconds, and in the common full-frame design the shutter must be closed while it happens, since light falling during the transfer would smear the image along the columns.

Each transfer leaves a tiny fraction of the charge behind. If the **charge transfer efficiency** per pixel shift is $\eta$, a packet that travels $N$ pixels arrives with a fraction $\eta^N$ of its electrons. The farthest pixel of a $4096 \times 4096$ chip travels about $4096$ rows and $4096$ columns, so $N \approx 8192$. For an illustrative $\eta = 0.99999$ this gives $\eta^{8192} = 0.92$, an $8$ percent loss, whereas $\eta = 0.999999$ gives $0.992$. Large astronomical arrays therefore need transfer efficiencies extremely close to one.

## What limits a measurement

A well can hold only so many electrons, its **full-well capacity**; beyond that, charge spills along the column and the star's image grows a bright streak. Up to that point the response is linear: twice the light gives twice the electrons, which makes photometry straightforward in a way that photographic emulsions, with their non-linear response, never allowed. At the low end the count is blurred by the amplifier's **read noise**, a small number of electrons per pixel added at each readout, and by **dark current**, electrons released thermally even without light. Dark current falls steeply with temperature, so astronomical CCDs are cooled to far below room temperature. The arrival of photons is itself random, with Poisson fluctuations of $\sqrt{N}$ on a count of $N$; how these noise terms combine is the subject of *the CCD signal-to-noise equation*.

## Worked example: CCD against plate

Suppose a faint galaxy delivers $50$ photons per second to one pixel, and the observer wants $10\,000$ recorded events in that pixel so that the photon noise is $\sqrt{10\,000} = 100$, or $1$ percent. With a CCD of quantum efficiency $0.90$ the required exposure is

$$
t_\text{CCD} = \frac{10\,000}{50\unit{s^{-1}} \times 0.90} = 222\unit{s}.
$$

A plate with an efficiency of $0.01$ needs

$$
t_\text{plate} = \frac{10\,000}{50\unit{s^{-1}} \times 0.01} = 20\,000\unit{s} = 5.6\unit{h},
$$

ninety times longer for the same statistical quality, and the plate's non-linear response would then make the brightness hard to calibrate. Seen the other way, in the same exposure time the CCD reaches sources about ninety times fainter, or $2.5\log_{10}90 = 4.9$ magnitudes deeper, if photon noise from the source alone set the limit.

## Checks and limits

The cut-off wavelength scales as $1/E_g$: a material with a smaller gap, such as germanium or mercury cadmium telluride, reaches further into the infrared, which is why infrared arrays use other materials and must be cooled harder against thermal noise. If $\eta \to 1$ the losses vanish for any chip size, and if $\eta^N$ were small the far side of the image would look systematically fainter, which is exactly the signature astronomers check for. The efficiency ratio of the worked example assumes the source dominates the noise; with a bright sky or large read noise the advantage is smaller.

## Common misconceptions

A CCD does not count photons one by one as they arrive; it integrates charge and is read once, so it carries no timing information within an exposure. Its pixels do not record colour; colour comes from filters or a spectrograph placed in front. A higher QE does not mean higher resolution, which is set by the optics, the atmosphere and the pixel size. And a CCD and the CMOS sensor of a phone camera both use silicon photodetection but differ in readout: in CMOS each pixel has its own amplifier, while a CCD moves its charge to a shared one.

## Connections

The CCD records the focal plane produced by the [telescope optical designs](telescope-optical-designs.md) and relies on the physics of [semiconductor detectors](../../experimental-methods/detectors-and-accelerators/semiconductor-detectors.md). Its raw images need the corrections described in *CCD image reduction*, and its noise sets the exposure times computed in *detector noise and the CCD signal-to-noise equation*.
