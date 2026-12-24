---
id: biophysics/biophysics/fluorescence-microscopy
title: "Fluorescence microscopy"
summary: "Imaging technique using fluorescent labels to visualize molecules and structures in cells."
prerequisites: [biophysics/biophysics/biological-membranes]
tags: [biophysics, fluorescence, microscopy, diffraction-limit, confocal, super-resolution, photobleaching]
aliases: [microscopia a fluorescenza, microscopio a fluorescenza]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Transient Fluorescence Labeling: Low Affinity—High Benefits"
    author: "M. M. Perfilov, A. S. Gavrikov, K. A. Lukyanov, A. S. Mishin"
    url: "https://doi.org/10.3390/ijms222111799"
    license: "CC-BY-4.0"
    note: "Antibodies, fluorescent proteins and dyes, their sizes and effects on the target, photobleaching, localisation of single bursts, TIRF, limits of STED power."
  - title: "Recent Advances in Fluorescent Nanoparticles for Stimulated Emission Depletion Imaging"
    author: "L. Qi, S. Liu, J. Ping, X. Yao, L. Chen, D. Yang et al."
    url: "https://doi.org/10.3390/bios14070314"
    license: "CC-BY-4.0"
    note: "Abbe limit near 200 nm, principle and resolution formula of STED, measured resolutions with nanoparticles (about 230 nm confocal, 50 nm STED)."
  - title: "Probing the 3D architecture of the plant nucleus with microscopy approaches: challenges and solutions"
    author: "T. Dumur, S. Duncan, K. Graumann, S. Desset, R. S. Randall, O. Mittelsten Scheid et al."
    url: "https://doi.org/10.1080/19491034.2019.1644592"
    license: "CC-BY-4.0"
    note: "Abbe formula and about 200 nm at NA 1.4, out-of-focus light and the confocal pinhole, light-sheet imaging, photobleaching and light damage in living samples."
---
A cell under an ordinary microscope is a nearly transparent bag. Thousands of kinds of protein lie in it, and none of them stands out. **Fluorescence microscopy** makes one of them glow. A label is attached to the molecule of interest, light of one colour is shone on the sample, and only the light of a different colour that the labels send back is recorded. The picture to keep in mind is a city seen from the air at night: the buildings are invisible, but every lamp of the chosen kind shines against black. A single molecule can be seen in this way, although it is a hundred times smaller than the wavelength of light. Being *seen*, however, is not the same as being *resolved*, and most of this page is about that difference.

## Light in, redder light out

A **fluorophore** is a molecule that absorbs a photon, passes to an excited state, and a few nanoseconds later returns to the ground state by emitting another photon. In between it loses some energy to vibrations of itself and its surroundings. The emitted photon therefore has less energy and a longer wavelength. This difference is the **Stokes shift**, and it is what makes the method work: coloured filters can separate the weak emission from the far stronger illumination.

In the usual arrangement the same objective lens illuminates and collects. A **dichroic mirror**, which reflects the short wavelength and transmits the long one, sends the exciting light down to the sample and lets the returning fluorescence pass to the camera. A second filter removes what is left of the exciting light.

**How bright is one molecule?** Let the illumination have intensity $I$ and photon energy $h\nu$. A molecule with absorption cross-section $\sigma$ is excited at the rate $k = \sigma I/h\nu$. If the excited state lasts a mean time $\tau$, one cycle takes on average $1/k + \tau$. If a fraction $q$ of the cycles, the **quantum yield**, ends with a photon, the emission rate is

$$
R = \frac{q}{1/k + \tau} = \frac{qk}{1 + k\tau} .
$$

*Dimensions:* $\sigma I/h\nu$ is $\mathrm{m^2\,(W/m^2)/J = s^{-1}}$. *Limits:* in weak light $R \approx qk$, proportional to the intensity. In very strong light $R \to q/\tau$: the molecule is never in the ground state for long, and more light brings only more background and damage.

Take illustrative values for a good label excited at $488\unit{nm}$: $\sigma = 2.1\times10^{-20}\unit{m^2}$ (a molar absorption coefficient of $55\,000\unit{L\,mol^{-1}\,cm^{-1}}$), $\tau = 3\unit{ns}$, $q = 0.6$. With $10\unit{\mu W}$ focused on a disc of radius $0.25\unit{\mu m}$, $k = 2.6\times10^6\unit{s^{-1}}$ and $R \approx 1.6\times10^6$ photons per second. The molecule is excited less than $1\,\%$ of the time.

**Labels.** Fluorescent *antibodies* bind a chosen protein, but they are more than $10\unit{nm}$ long and in general require fixed, that is dead, cells. *Fluorescent proteins*, such as the green fluorescent protein, are encoded in the gene of the target, so that a living cell makes the labelled protein itself; they are about $5\unit{nm}$ across. *Organic dyes* are smaller and often brighter, and reach their target through a binding molecule or an engineered tag.

![Three panels. Left, light path: exciting light is reflected down by a dichroic mirror through the objective onto the sample, and the longer-wavelength fluorescence returns through the mirror and a filter to the camera. Middle, computed images of two point sources at 510 nm and numerical aperture 1.4: 120 nm apart they form one peak, 222 nm apart two peaks with a shallow dip, 400 nm apart two separate peaks. Right, computed uncertainty of the position of one molecule against the number of photons on logarithmic axes: 25 nm at 10 photons, 2.5 nm at 1000, far below the width of the image](../../../figures/biophysics/biophysics/fluorescence-microscopy.svg)

## The diffraction limit

A lens accepts only rays within a cone of half-angle $\theta$. Its **numerical aperture** is $\text{NA} = n\sin\theta$, with $n$ the refractive index of the medium between lens and sample. Light of vacuum wavelength $\lambda$ has in the medium a wavevector of length $2\pi n/\lambda$, whose sideways component is at most

$$
k_\text{max} = \frac{2\pi n\sin\theta}{\lambda} = \frac{2\pi\,\text{NA}}{\lambda}.
$$

The image of a point is built by the interference of these waves. The camera records intensity, the square of the field, and squaring produces terms that oscillate with the *difference* of two sideways components. The largest difference is $k_\text{max} - (-k_\text{max}) = 2k_\text{max}$. The finest pattern the lens can transmit thus has the period

$$
d = \frac{2\pi}{2k_\text{max}} = \frac{\lambda}{2\,\text{NA}} .
$$

This is **Abbe's limit**. Finer detail is not faint in the image; it is absent. A related measure is the shape of the image of a point, the **point spread function**. For a round lens it is a bright disc whose first dark ring lies at $0.61\,\lambda/\text{NA}$.

Along the optical axis the same argument uses the axial components, which run from $2\pi n\cos\theta/\lambda$ to $2\pi n/\lambda$. Their largest difference gives

$$
d_z = \frac{\lambda}{n(1-\cos\theta)} = \frac{\lambda}{n - \sqrt{n^2 - \text{NA}^2}} .
$$

**Numbers.** For green light, $\lambda = 510\unit{nm}$, and an oil-immersion objective with $\text{NA} = 1.4$ and $n = 1.52$: $d = 182\unit{nm}$, a dark ring at $222\unit{nm}$, and $d_z = 0.55\unit{\mu m}$. *Check:* for small $\theta$, $1-\cos\theta \approx \tfrac12\sin^2\theta$, so $d_z \approx 2n\lambda/\text{NA}^2$. Depth resolution worsens faster than sideways resolution when a weaker lens is used. With $\text{NA} = 0.4$ in air the two are $0.64$ and $6.1\unit{\mu m}$.

A [membrane](biological-membranes.md) is about $5\unit{nm}$ thick. In such an image it is a line some $200\unit{nm}$ wide, whatever the magnification.

## Seeing one plane: confocal and other ways

In the simple *wide-field* microscope the whole depth of the sample is lit. A uniformly labelled plane contributes the same total light wherever it lies, in focus or not, because the light is only spread out, not lost. A thick sample drowns in its own haze.

A **confocal** microscope lights one point at a time with a focused laser and places a pinhole in front of the detector, where the image of that point falls. At a distance $z$ from the focus the cone of light covers an area proportional to $z^2$, and only a fraction proportional to $1/z^2$ of the light from there gets through the pinhole. The signal from an out-of-focus plane now fades as $1/z^2$ instead of staying constant. Scanning point after point, plane after plane, gives a three-dimensional image. The cost is time, and light thrown away at the pinhole.

**TIRF** microscopy lights only a thin layer next to the glass by total internal reflection. **Light-sheet** microscopy illuminates one plane from the side, so that the rest of the sample is spared.

## Beyond the limit

The limit applies to molecules that shine *at the same time*. If they shine one after another, it can be got round.

**Localisation.** The image of a lone molecule is a blur of standard deviation $s$, but its centre can be found much better. Each detected photon lands at a random point of the blur, with variance $s^2$ about the true position. The mean of $N$ independent photons has variance $s^2/N$, so the uncertainty is

$$
\delta = \frac{s}{\sqrt N} .
$$

In the example the central peak is $187\unit{nm}$ wide at half height; dividing by $2.355$ gives $s \approx 80\unit{nm}$. With $1000$ photons $\delta = 2.5\unit{nm}$. In localisation methods (PALM, STORM, PAINT) only a few scattered molecules are made to shine in each frame. Their centres are recorded, and thousands of frames are added up to a map. The formula is the best case: background light, the pixels of the camera and drift of the stage make $\delta$ larger.

**Stimulated emission depletion** (STED) keeps the molecules in the outer part of the laser spot dark. A second, ring-shaped beam forces them back to the ground state before they fluoresce. With $I$ its intensity and $I_\text{sat}$ the value needed to switch the label off,

$$
d = \frac{\lambda}{2\,\text{NA}\sqrt{1 + I/I_\text{sat}}} .
$$

For $I = 0$ this is Abbe's limit, and for $I/I_\text{sat} = 50$ it is seven times smaller. In one test with nanoparticles resolution improved from $230\unit{nm}$ to about $50$. Neither method abolishes diffraction. Both replace the size of the wave by knowledge of *which* molecules can be shining.

## Worked example: the photon budget

Every excitation carries a small risk of destroying the fluorophore for good. This is **photobleaching**. Suppose that a molecule emits on average $10^5$ photons before it bleaches (an assumed round number). The objective collects the fraction of the sphere inside its cone,

$$
\frac{1 - \cos\theta}{2}, \qquad \sin\theta = \frac{1.4}{1.52} \;\Rightarrow\; \theta \approx 67^\circ, \quad \frac{1-0.39}{2} \approx 0.31 .
$$

If the optics and camera register half of that, $1.5\times10^4$ photons are detected in all. They can be spent in one shot, for a position good to $80/\sqrt{15\,000} \approx 0.65\unit{nm}$, or divided among 15 frames of $1000$, each good to $2.5\unit{nm}$, to follow a motion. More light does not add photons to the budget. It only spends them sooner: at the rate $R$ found above the molecule lasts about $60\unit{ms}$.

Bleaching can be put to use. If a strong pulse bleaches a spot of radius $w = 1\unit{\mu m}$ in a labelled membrane, the spot recovers as unbleached lipids diffuse in, in a time of order $w^2/4D$. With $D = 7.8\unit{\mu m^2/s}$, the value for free vesicles quoted under *Biological membranes*, that is about $30\unit{ms}$. The method is called fluorescence recovery after photobleaching (**FRAP**). If the spot recovers only in part, some of the molecules are not free to move.

## Common mistakes and limits

- **"More magnification shows more detail."** Beyond the diffraction limit it only enlarges the blur.
- **"A bright dot is one molecule, and its size is that of the object."** Anything smaller than about $200\unit{nm}$ gives a dot of the same size, whether it is one protein or a hundred.
- **"Two colours that overlap are bound to each other."** They are within a couple of hundred nanometres, which is a long way for proteins.
- **"The label is a neutral observer."** It has a size and may change where a protein goes or what it does. Unlabelled places are simply dark, so absence of signal proves little.
- **Light harms.** Excitation can damage a living cell as well as the dye.
- **Cells glow by themselves.** This *autofluorescence* sets a floor below which a weak label is lost.

## Where this leads

The microscope is the usual way to see what [membranes](biological-membranes.md) do, and to follow *Molecular motors* step by step, where localisation to a nanometre or so is what counts. Combined with *Optical tweezers* it shows a molecule while it is being pulled.
