---
id: observational-astronomy/photometry-astrometry-and-spectroscopy/multi-object-and-integral-field-spectroscopy
title: Multi-object and integral-field spectroscopy
summary: How fibre-fed and slit-mask spectrographs take spectra of hundreds or thousands of objects at once, how integral-field units record a spectrum at every point of an extended image, and the detector budget that every such design shares.
prerequisites: [observational-astronomy/photometry-astrometry-and-spectroscopy/spectrograph-design]
tags: [astronomy, spectroscopy, instrumentation, surveys]
aliases: [spettroscopia multioggetto, spettroscopia a campo integrale]
references:
  - title: "On-sky Fibre-Target-Alignment of the 4MOST instrument: calibration and performance"
    author: Winkler, Sun, Sablowski et al.
    url: https://arxiv.org/abs/2606.27882
    license: CC-BY-4.0
    note: Checked 2436 science fibres over a 4.2 square degree field, the tilting-spine positioner, three spectrographs and the 24 micrometre (0.4 arcsecond) RMS fibre placement.
  - title: "Visible-Light Detectors and Instruments"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59821/index.cnxml
    license: CC-BY-4.0
    note: Checked the slit spectrometer layout, dispersion by prism or grating onto a CCD, and that faint objects need exposures of hours.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A conventional slit spectrograph records the spectrum of whatever falls on a narrow slit: usually one star or one strip across a galaxy. Yet a telescope's field of view holds thousands of galaxies, and a single galaxy has a different spectrum at every point. Two families of instruments exploit this. **Multi-object spectrographs** pick out many separate targets scattered across the field and send the light of each to the spectrograph. **Integral-field spectrographs** take a small, contiguous patch of sky and record a spectrum at every point of it, producing a data cube with two spatial axes and one of wavelength. Both rest on the same trick: the two-dimensional focal plane is cut up and rearranged into the one-dimensional line that a spectrograph's slit can accept.

## Rearranging the sky onto a slit

A spectrograph disperses light along one detector axis, so the other axis is the only one available for position. In a [slit spectrograph](spectrograph-design.md) that axis records position along the slit. Any instrument that observes many objects must therefore map its targets onto a line, the **pseudo-slit**, and every point on that line becomes one spectrum on the detector.

**Slit masks** do this directly in the focal plane. A metal plate is cut with many short slits, one per target, at positions matched to a particular field. Each slitlet produces its own short spectrum, and the slitlets are arranged so their spectra do not overlap on the detector. Masks give good sky subtraction, because the sky is recorded on either side of each object along its slitlet, but a new mask must be made for every field.

**Fibre-fed spectrographs** place the end of an optical fibre on each target and carry the light to a spectrograph, often bench-mounted in a stable room, where the far ends of the fibres are lined up along the pseudo-slit. Early instruments used drilled plates; modern ones use robotic positioners that move each fibre to its target in minutes. The 4MOST facility on ESO's VISTA telescope, for example, places 2436 science fibres across a field of $4.2$ square degrees with a tilting-spine positioner, feeding three spectrographs. Fibres free the layout of the focal plane from that of the slit, but a fibre sees only its own small aperture, so the sky must be measured with separate fibres placed on blank sky.

## Integral-field units

An integral-field unit (IFU) slices a contiguous field into spatial elements, called **spaxels**, and reformats them onto the pseudo-slit. Three designs are common. A *lenslet array* in the focal plane breaks the image into small pupils whose spectra are dispersed side by side, tilted so they interleave without overlap. A *fibre bundle*, usually with lenslets in front to avoid gaps between fibres, takes the image apart point by point and lines the fibres up along a slit. An *image slicer* uses a stack of narrow, angled mirrors to cut the field into strips and lay them end to end; it keeps the spatial information within each strip and loses little light, which suits the infrared.

After reduction, each spaxel's spectrum is put back at its sky position to build the data cube. From it one can make an image in any spectral line, a velocity map from the Doppler shift of that line, or the spectrum of any region of the object.

![Schematic of how the focal plane is reformatted. Top: a fibre multi-object spectrograph carries the light of five scattered targets to a pseudo-slit, and each target gives one spectrum on the detector. Bottom: an integral-field unit cuts a contiguous field into a 3 by 3 grid of spaxels, lines them up along the slit, and the nine spectra are later rebuilt into a cube with two spatial axes and one of wavelength.](../../../figures/observational-astronomy/photometry-astrometry-and-spectroscopy/mos-ifu-reformatting.svg)

## The detector budget

All these instruments share one constraint: the number of detector pixels. Suppose each spectrum is $N_\lambda$ pixels long and needs $k$ pixels across the slit direction, including the gap that keeps neighbouring spectra from contaminating each other. A detector with $N_\text{pix}$ pixels then holds at most

$$
N_\text{spec} = \frac{N_\text{pix}}{k\,N_\lambda}
$$

spectra. For an IFU, $N_\text{spec}$ is the number of spaxels, and the product of spatial and spectral elements is fixed by the detector. A larger field means fewer wavelength pixels per spectrum or more detectors; this is the integral-field version of the trade-off between resolution and coverage that already appears in a single-object spectrograph. The light-gathering cost is the same as for any spectrograph: spreading light into more bins leaves fewer photons in each, so long exposures and large telescopes are needed.

## Worked example: fibres, spectrographs and pixels

Take the 4MOST numbers. The target density that can be observed in one pointing is

$$
\frac{2436}{4.2\unit{deg^2}} = 580\ \text{targets per square degree}.
$$

Its fibres are placed with an RMS error of $24\unit{\mu m}$, which corresponds on the sky to $0.4$ arcseconds; the plate scale is therefore $24/0.4 = 60\unit{\mu m}$ per arcsecond. A placement error comparable to a fraction of the seeing disc is what is needed for a fibre to collect most of a star's light.

Dividing the fibres among the three spectrographs gives $2436/3 = 812$ fibres each. If each spectrograph had a detector $4096$ pixels across the slit direction (an illustrative value), each fibre would get $4096/812 = 5.0$ pixels for its spectrum and the gap beside it. With $N_\lambda = 4000$ and $k = 5$, the budget formula gives $4096^2/(5\times4000) = 839$ spectra per detector, consistent with that split. An IFU on the same detector could at most give about 840 spaxels, a field of only $29\times29$ elements, which is why integral-field instruments either cover small fields or use many detectors.

## Checks

The budget formula has the right limits. With $N_\lambda = 1$ the instrument becomes a camera with $N_\text{pix}/k$ resolution elements; with a single spectrum allowed to use the whole detector it becomes a single-object spectrograph with very long wavelength coverage. Doubling the spectral length halves the number of objects, as conservation of pixels requires.

## Common misconceptions

Multi-object spectroscopy does not deliver the spectra of everything in the field: only the targets that received a fibre or slit are observed, and fibres cannot be placed closer than their positioners allow, so close pairs need repeated visits. A fibre spectrum is not the spectrum of the whole galaxy either: it samples only the part of the object inside the fibre aperture, which biases measurements of extended objects; integral-field units exist precisely to overcome this. Finally, an IFU is not a camera with filters: every spaxel has a full spectrum, so lines can be measured at any velocity, not just within a fixed band.

## Connections

These instruments extend [spectrograph design](spectrograph-design.md) from one object to many. Their raw frames need the steps of *spectroscopic data reduction*: tracing each spectrum, sky subtraction with blank-sky fibres or slitlet edges, and wavelength calibration. Their main scientific products are the large redshift surveys described in *sky surveys*, and the stellar velocity maps of galaxies measured with techniques from [measuring radial velocities](measuring-radial-velocities.md).
