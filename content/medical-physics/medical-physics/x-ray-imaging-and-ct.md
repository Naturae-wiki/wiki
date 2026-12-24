---
id: medical-physics/medical-physics/x-ray-imaging-and-ct
title: "X-ray imaging and CT"
summary: "Imaging based on X-ray attenuation, with tomographic reconstruction in computed tomography."
prerequisites: [medical-physics/medical-physics/radiation-dosimetry]
tags: [medical-physics, x-rays, radiography, computed-tomography, attenuation, image-reconstruction]
references:
  - title: "X-Ray Mass Attenuation Coefficients (NIST Standard Reference Database 126)"
    author: "J. H. Hubbell and S. M. Seltzer, NIST"
    url: "https://physics.nist.gov/PhysRefData/XrayMassCoef/"
    license: "public-domain"
    note: "mu/rho of water, cortical bone, adipose tissue and dry air at 40-100 keV; densities 1.00, 1.92, 0.95 and 0.001205 g/cm3."
  - title: "CT scan"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/CT_scan"
    license: "CC-BY-SA-4.0"
    note: "Hounsfield and Cormack, Nobel Prize 1979, EMI scanners of the early 1970s, Radon 1917, helical CT, iodine contrast, typical effective doses of CT and chest radiography."
  - title: "Hounsfield scale"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hounsfield_scale"
    license: "CC-BY-SA-4.0"
    note: "Water 0 HU and air -1000 HU by definition; fat -120 to -90, lung -700 to -600, cortical bone +500 to +1900 HU."
  - title: "Radon transform"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radon_transform"
    license: "CC-BY-SA-4.0"
    note: "Line integrals over the plane, Radon 1917, projection-slice theorem, filtered back-projection with the ramp filter."
  - title: "X-ray tube"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/X-ray_tube"
    license: "CC-BY-SA-4.0"
    note: "Bremsstrahlung and characteristic radiation, tube voltages of about 30 to 150 kV, tungsten anodes, about 1 % of the energy emitted as X-rays, aluminium filters."
  - title: "Radiography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiography"
    license: "CC-BY-SA-4.0"
    note: "Röntgen's discovery on 8 November 1895, radiograph of his wife's hand, anti-scatter grids."
aliases: [radiologia e tomografia computerizzata, tomografia computerizzata, TC]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An X-ray picture is a shadow. X-rays cross the body, some are absorbed or scattered on the way, and a detector behind the patient records how many got through. Bone, which removes more X-rays than soft tissue, casts a pale shadow; air in the lungs, which removes almost none, leaves the detector dark. Wilhelm Röntgen discovered the rays on 8 November 1895 and within weeks had made a picture of his wife's hand. The limitation of such a shadow is that it piles up everything along each ray into one value: ribs, heart and spine are superimposed. **Computed tomography** (CT) removes that limitation. It records shadows from many directions around the patient and *computes* from them a map of the attenuation at every point of a slice. This page explains the attenuation law behind both techniques, how the slice is reconstructed, and the scale on which CT images are read. It uses the dose quantities of [dosimetry](radiation-dosimetry.md).

## Making the X-rays

In an X-ray tube, electrons accelerated through a voltage $V$, typically $30$ to $150\unit{kV}$, strike a metal anode, usually tungsten. As they slow down in the anode they radiate a continuous spectrum, *bremsstrahlung* ("braking radiation"), and they also knock out inner electrons of the anode atoms, which gives sharp characteristic lines on top. An electron cannot give a photon more energy than it has, so the spectrum ends at $E_\text{max} = eV$: a tube run at $120\unit{kV}$ produces photons of up to $120\unit{keV}$. Only about $1\,\%$ of the electron beam's energy comes out as X-rays; the rest heats the anode. Aluminium filters remove the softest photons, which would be absorbed in the skin, adding dose without reaching the detector.

## The attenuation law

Consider a narrow beam of photons of a single energy crossing a thin layer $\dd x$ of material. Each photon has the same small chance $\mu\,\dd x$ of being absorbed or scattered out of the beam, where $\mu$ is the **linear attenuation coefficient** (units $\mathrm{m^{-1}}$ or $\mathrm{cm^{-1}}$). The number removed is proportional to the number present, $\dd I = -\mu I\,\dd x$, which integrates to

$$
I = I_0\, e^{-\mu x}
$$

for a uniform layer of thickness $x$. In the body $\mu$ changes along the path $L$ of the ray, and the layers simply multiply, so

$$
I = I_0 \exp\left(-\int_L \mu\,\dd l\right)
\qquad\Longleftrightarrow\qquad
p \equiv -\ln\frac{I}{I_0} = \int_L \mu\,\dd l .
$$

The quantity $p$, the **projection**, is the line integral of $\mu$ along the ray. How $\mu$ depends on the material and on the photon energy, through photoelectric absorption and Compton scattering, is the subject of *photon attenuation*. Two facts matter here. First, it is often convenient to tabulate $\mu/\rho$, the mass attenuation coefficient, which depends on composition but not on density. Second, contrast between bone and soft tissue comes partly from bone's higher density and partly from photoelectric absorption by calcium, which falls steeply with energy: from the NIST tables, cortical bone has $2.48$ times the mass attenuation coefficient of water at $40\unit{keV}$ but only $1.09$ times at $100\unit{keV}$. Low tube voltages give contrast; high voltages give penetration.

**Worked example 1: a shadow of bone.** Take $60\unit{keV}$ photons, where NIST gives $\mu/\rho = 0.2059\unit{cm^2/g}$ for water and $0.3148\unit{cm^2/g}$ for cortical bone of density $1.92\unit{g/cm^3}$, so $\mu_\text{w} = 0.206\unit{cm^{-1}}$ and $\mu_\text{b} = 0.604\unit{cm^{-1}}$. Through $20\unit{cm}$ of water, $p = 4.12$ and $I/I_0 = e^{-4.12} = 1.6\,\%$. If $2\unit{cm}$ of that path is bone instead, $p = 0.206\times18 + 0.604\times2 = 4.92$ and $I/I_0 = 0.73\,\%$: the bone casts a shadow with $45\,\%$ of the neighbouring intensity, easy to see. Replace the bone by $2\unit{cm}$ of fat ($\mu = 0.1974\times0.95 = 0.188\unit{cm^{-1}}$) and the intensity changes by under $4\,\%$, hard to see against the superimposed structures. That is why a plain radiograph shows bones well and soft-tissue differences poorly, and why CT, which recovers $\mu$ point by point, does much better.

## From projections to a slice

Put the slice in the $xy$ plane. A ray at angle $\theta$ is the line of points with $x\cos\theta + y\sin\theta = s$, where $s$ is its signed distance from the centre. Collecting the projections for all $s$ and $\theta$ gives

$$
p(s,\theta) = \iint \mu(x,y)\,\delta(x\cos\theta + y\sin\theta - s)\,\dd x\,\dd y ,
$$

the **Radon transform** of $\mu$, named after Johann Radon, who studied it and found its inverse in 1917. Plotted with $\theta$ across and $s$ up, it is called a **sinogram**, because a small object at $(x_0, y_0)$ appears in it as the sine curve $s = x_0\cos\theta + y_0\sin\theta$.

![Left: horizontal rays crossing a water disc of radius 10 cm containing a bone insert of radius 1.5 cm, and the projection $p = -\ln(I/I_0)$ they give at 60 keV: 4.12 through the centre, 5.12 through the insert. Right: the sinogram; the edges of the disc are horizontal lines and the insert traces a sine curve, with the angle of the left panel marked.](../../../figures/medical-physics/medical-physics/ct-projection-sinogram.svg)

The figure shows one projection of a simple phantom and how the insert moves across the detector as the tube turns. The task of reconstruction is to undo the Radon transform.

**Projection-slice theorem.** Take the one-dimensional [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of a projection in $s$, with the convention $\tilde f(k) = \int f(s)\,e^{-iks}\,\dd s$. The delta function sets $s = x\cos\theta + y\sin\theta$, so

$$
\tilde p(k,\theta) = \iint \mu(x,y)\, e^{-ik(x\cos\theta + y\sin\theta)}\,\dd x\,\dd y = \tilde\mu(k\cos\theta,\, k\sin\theta).
$$

Each projection gives the two-dimensional Fourier transform of the slice along one line through the origin of frequency space. Projections over $180°$ fill that whole space.

**Filtered back-projection.** Invert the two-dimensional transform, $\mu(x,y) = (2\pi)^{-2}\iint\tilde\mu\,e^{i(k_x x + k_y y)}\,\dd k_x\,\dd k_y$, in polar coordinates with $k$ from $-\infty$ to $\infty$ and $\theta$ from $0$ to $\pi$, where $\dd k_x\,\dd k_y = |k|\,\dd k\,\dd\theta$:

$$
\mu(x,y) = \frac{1}{2\pi}\int_0^\pi \left[\frac{1}{2\pi}\int_{-\infty}^{\infty} |k|\,\tilde p(k,\theta)\, e^{iks}\,\dd k\right]_{s = x\cos\theta + y\sin\theta}\dd\theta .
$$

Read from the inside out: multiply each projection's spectrum by the **ramp filter** $|k|$, transform back, then "smear" each filtered projection back across the image along its own rays and add over angles. Without the filter, plain back-projection blurs: a single bright point produces one line through itself for every angle, and the density of lines at distance $r$ from the point is their number divided by the circumference $2\pi r$, so the point is spread out as $1/r$. The factor $|k|$ is exactly what removes this blur. Because it amplifies high frequencies, it also amplifies noise, so real scanners soften it, or use iterative reconstruction, which can include prior knowledge of the object at the cost of more computation.

## The Hounsfield scale

CT reports not $\mu$ itself but the **CT number**, in Hounsfield units (HU), after Godfrey Hounsfield, who built the first clinical scanners at EMI in the early 1970s and shared the 1979 Nobel Prize in Physiology or Medicine with Allan Cormack:

$$
\mathrm{HU} = 1000\,\frac{\mu - \mu_\text{water}}{\mu_\text{water} - \mu_\text{air}} .
$$

By construction water is $0\unit{HU}$ and air $-1000\unit{HU}$.

**Worked example 2.** At $60\unit{keV}$, NIST gives $\mu_\text{air} = 0.1875\times0.001205 = 2.3\times10^{-4}\unit{cm^{-1}}$. Fat ($0.188\unit{cm^{-1}}$) then has $1000\times(0.188 - 0.206)/(0.206 - 0.0002) \approx -89\unit{HU}$, and cortical bone ($0.604\unit{cm^{-1}}$) about $+1940\unit{HU}$. The usual ranges, fat about $-120$ to $-90\unit{HU}$ and cortical bone $+500$ to $+1900\unit{HU}$, are close. They are not identical because a real tube gives a spread of energies and real tissues vary.

## Checks

- **Dimensions.** $\mu$ is an inverse length, so $\int\mu\,\dd l$ and $p$ are dimensionless, as the argument of an exponential must be. HU is a ratio of differences of $\mu$, also dimensionless.
- **Uniform disc.** For a uniform disc of radius $R$, the projection is $2\mu\sqrt{R^2 - s^2}$, the same at every angle: the sinogram is a band of constant height, as for the water in the figure.
- **Thin layer.** For $\mu x \ll 1$, $e^{-\mu x} \approx 1 - \mu x$: the fraction removed is just $\mu x$, the definition of $\mu$.

## Common mistakes

- **Reading HU as density.** CT numbers measure attenuation, which depends on composition and photon energy as well as density. The same tissue can show different values at $80$ and $140\unit{kV}$.
- **Ignoring the spectrum.** The exponential law holds for one energy. In a real beam the softer photons are absorbed first, so the beam "hardens" with depth and a uniform object can appear to have lower $\mu$ at its centre unless corrected.
- **Treating dose as an afterthought.** A CT scan gives far more dose than a radiograph: typical effective doses are about $0.02\unit{mSv}$ for a chest radiograph, $1$ to $2\unit{mSv}$ for a head CT and $5$ to $8\unit{mSv}$ for chest or abdominal CT. Image noise falls as dose rises, so every protocol balances the two; this belongs to *radiation protection*.
- **Thinking a projection gives depth.** A single radiograph cannot tell whether an opacity lies in front of or behind another; that needs a second view or tomography.

This page explains physics and is not medical advice: decisions about imaging belong to the clinicians and medical physicists responsible.

## Connections

The page builds on [dosimetry](radiation-dosimetry.md) for dose and uses the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) and [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md): filtering a projection by $|k|$ is a convolution in $s$. *Photon attenuation* explains the coefficient $\mu$ in detail. *PET and SPECT* reconstruct emission rather than transmission images, with the same Radon-transform mathematics, and *medical image processing* starts from the reconstructed slices defined here.
