---
id: solar-physics/solar-magnetism/solar-magnetography
title: Measuring the solar magnetic field
summary: Zeeman splitting and polarization of spectral lines as tools to map the Sun's magnetic field with magnetographs.
prerequisites: [solar-physics/solar-atmosphere/solar-photosphere, atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect]
tags: [solar-physics, magnetic-fields, zeeman-effect, polarimetry]
aliases: [magnetografia solare, magnetogramma, misura del campo magnetico solare]
references:
  - title: "Astronomy 2e, The Solar Cycle"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Checked the use of the Zeeman effect in sunspots and the black and white convention of magnetograms.
  - title: "On-Orbit Performance of the Helioseismic and Magnetic Imager Instrument onboard the Solar Dynamics Observatory"
    author: Hoeksema et al., Solar Physics 293, 45 (2018)
    url: https://doi.org/10.1007/s11207-018-1259-8
    license: CC-BY-4.0
    note: Checked the line at 617.3343 nm, the six wavelengths and six polarization states, the detector size and the 45 s and 720 s products.
  - title: "On Identifying and Mitigating Bias in Inferred Measurements for Solar Vector Magnetic-Field Data"
    author: Leka et al., Solar Physics 297, 121 (2022)
    url: https://doi.org/10.1007/s11207-022-02039-9
    license: CC-BY-4.0
    note: Checked first and second derivative scaling of V and Q, U, the 180 degree ambiguity, filling factors, and noise assumed along and across the line of sight.
  - title: "Solar Cycle Variation of the Distribution of Photospheric Magnetic Flux Features"
    author: Noble, Parnell and Neukirch, Solar Physics 301, 122 (2026)
    url: https://doi.org/10.1007/s11207-026-02715-0
    license: CC-BY-4.0
    note: Checked the pixel size and the noise level of about 6 to 8 gauss of HMI magnetograms, and that they give flux density.
  - title: "Flare-productive active regions"
    author: Toriumi and Wang, Living Reviews in Solar Physics 16, 3 (2019)
    url: https://doi.org/10.1007/s41116-019-0019-7
    license: CC-BY-4.0
    note: Checked Hale's 1908 report of magnetic fields in sunspots, umbral field strengths and coronal fields computed from photospheric magnetograms.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

No probe has ever touched the surface of the Sun, yet its magnetic field is mapped every few minutes. The compass is the atom. A field in the gas shifts the energy levels of iron and other atoms, and the light they absorb carries the trace of that shift in two forms: the wavelength of the spectral lines and, above all, their **polarization**. Light absorbed on one side of a line is polarized one way, light absorbed on the other side the opposite way. An instrument that photographs the Sun in the two polarizations and subtracts the pictures shows where the field points towards us and where it points away. Such an instrument is a **magnetograph** and its picture is a *magnetogram*.

## The size of the splitting

In a field $B$ the [Zeeman effect](../../atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect.md) splits a line into $\pi$ components ($\Delta m=0$) and $\sigma$ components ($\Delta m=\pm1$). Take the simplest pattern, a triplet: the $\pi$ component stays in place and the two $\sigma$ components move by an energy $\pm g\mu_BB$, where $\mu_B$ is the Bohr magneton and $g$ the *effective Landé factor* of the line. The photon energy is $E=hc/\lambda$, so a small change $\Delta E$ corresponds to $|\Delta\lambda|=\lambda^2|\Delta E|/hc$, and

$$
\Delta\lambda=\frac{\mu_B}{hc}\,g\lambda^2B=\left(46.7\unit{m^{-1}\,T^{-1}}\right)g\lambda^2B .
$$

A widely used line of neutral iron lies at $617.33\unit{nm}$. It joins a lower level with $L=1$, $S=2$, $J=1$ to an upper level with $J=0$. The Landé formula gives the lower level

$$
g=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}=1+\frac{2+6-2}{4}=2.5 ,
$$

and the upper level does not split at all, so the pattern is a true triplet. The shift is $44.5\unit{pm}$ per tesla.

Is that a lot? The line is about $10\unit{pm}$ wide, mostly because of the thermal and convective motions of the gas. In the dark centre of a sunspot, where fields of about $0.3\unit{T}$ are found, the shift is $13\unit{pm}$ and the components separate visibly. This is how George Hale could report magnetic fields in sunspots in 1908. In a field of $0.01\unit{T}$ the shift is $0.44\unit{pm}$, a small fraction of the line width, and the intensity spectrum looks almost unchanged. Polarization is then the only practical handle.

## What polarization adds

Polarized light is described by four **Stokes parameters**: $I$ is the total intensity, $V$ the difference between the two circular polarizations, and $Q$ and $U$ are differences between linear polarizations at right angles ($Q$ for one pair of axes, $U$ for a pair turned by $45^\circ$).

Look first along the field. The $\pi$ component is absent, and each $\sigma$ component absorbs one circular polarization. Let $I_0(\lambda)$ be the line profile without a field. Half of the light then has the profile $\tfrac12I_0(\lambda-\Delta\lambda)$ and the other half $\tfrac12I_0(\lambda+\Delta\lambda)$. The difference is $V$. For a shift much smaller than the line width, expand both to first order:

$$
V(\lambda)=\tfrac12\left[I_0(\lambda-\Delta\lambda)-I_0(\lambda+\Delta\lambda)\right]\approx-\Delta\lambda\,\frac{\dd I_0}{\dd\lambda}.
$$

If the field makes an angle $\gamma$ with the line of sight, the circular part of each $\sigma$ component is reduced by $\cos\gamma$, and

$$
V(\lambda)\approx-\Delta\lambda\,\cos\gamma\,\frac{\dd I_0}{\dd\lambda}\propto B\cos\gamma=B_\text{los}.
$$

So in this *weak-field* regime $V$ measures the field component along the line of sight, sign included. The overall sign of $V$ is a convention.

The transverse component shows up in linear polarization. Seen across the field, light of the $\pi$ component is polarized along $\vec B$ and light of the $\sigma$ components at right angles to it. With no splitting the two contributions cancel exactly. With a small splitting, what is left compares the profile at the centre with the mean of the two shifted profiles. In that mean the first-order terms cancel and the second-order term remains:

$$
|Q|\approx\tfrac14\,\Delta\lambda^2\sin^2\gamma\left|\frac{\dd^2I_0}{\dd\lambda^2}\right|\propto B^2\sin^2\gamma
$$

when the axes for $Q$ are aligned with the field. The factor $\tfrac14$ is the $\tfrac12$ of the Taylor series times a $\tfrac12$ from the strength of the components. This quadratic law makes weak transverse fields much harder to detect than weak longitudinal ones.

![Left: intensity profile of a model iron line with no field, with 0.03 tesla and with 0.3 tesla along the line of sight; the weaker field hardly changes it. Centre: the circular polarization of the same line, which changes sign across the line centre and reveals the weaker field clearly. Right: the polarization at a single wavelength on the short-wavelength flank of the line grows in proportion to the field only at first, then peaks near 0.11 tesla and falls. Intensities are fractions of the continuum.](../../../figures/solar-physics/solar-magnetism/solar-magnetography.svg)

## How a magnetograph works

A magnetograph needs three elements: a narrow filter or spectrograph that isolates one flank of a line, a device that lets through one polarization at a time, and a detector that records an image in each. The difference of two images divided by their sum is $V/I$. Dividing cancels the brightness of the scene, so a dark spot does not masquerade as a weak field.

One fixed wavelength is simple but saturates. In the right panel of the figure, $0.23\unit{T}$ gives the same signal as $0.03\unit{T}$, because the $\sigma$ component has moved past the filter. Sampling the whole line cures this. The Helioseismic and Magnetic Imager (HMI) on the *Solar Dynamics Observatory*, in regular operation since May 2010, takes full-disc images of $4096\times4096$ pixels at six wavelengths across the $617.33\unit{nm}$ line and in six polarization states. For each pixel one finds the position of the line in each circular polarization. A motion of the gas, or of the spacecraft, moves both lines together. A magnetic field moves them apart. Expressed as Doppler velocities, $c\,\Delta\lambda/\lambda=21.6\unit{km/s}$ per tesla for each polarization, so

$$
B_\text{los}=\frac{v_1-v_2}{43.2\unit{km/s}}\unit{T}.
$$

Maps of the line-of-sight field are produced every $45\unit{s}$. In a study of 260 HMI maps the noise in one pixel was about $0.6$ to $0.8\unit{mT}$ (6 to 8 gauss, the unit most solar papers use: $1\unit{G}=10^{-4}\unit{T}$).

**Vector** maps use $I$, $Q$, $U$ and $V$ together. A computer model of the line-forming layer is adjusted until its four profiles match the observed ones, a procedure called *inversion*. One defect remains: $Q$ and $U$ depend on the direction $\chi$ of the transverse field through $\cos2\chi$ and $\sin2\chi$, which do not change if $\chi$ increases by $180^\circ$. The sign of the transverse field is therefore unknown and has to be chosen by an extra assumption, for example that the field varies smoothly.

## Worked example: along and across

Model the line as a Gaussian with depth $d=0.6$ of the continuum $I_\text{c}$ and full width $10\unit{pm}$ at half depth, so $\sigma=10/2.355=4.25\unit{pm}$. (These are rounded values for illustration.) Take a field of $0.01\unit{T}$, for which $\Delta\lambda=0.445\unit{pm}$.

**Along the line of sight.** The slope is steepest at a distance $\sigma$ from the centre, where it equals $d\,e^{-1/2}I_\text{c}/\sigma=0.0857\,I_\text{c}$ per picometre. Hence $V=0.445\times0.0857\,I_\text{c}=0.038\,I_\text{c}$, a signal of $3.8\%$.

**Across the line of sight.** The second derivative is largest at the centre, $dI_\text{c}/\sigma^2=0.0333\,I_\text{c}\unit{pm^{-2}}$. Hence $|Q|=\tfrac14\times0.445^2\times0.0333\,I_\text{c}=0.0016\,I_\text{c}$, about 23 times less.

**Detection limits.** Suppose the polarization can be measured to $10^{-3}I_\text{c}$. This corresponds to $0.26\unit{mT}$ along the line of sight, by proportion, and to $0.01\unit{T}\times\sqrt{0.001/0.00165}=7.8\unit{mT}$ across it. The ratio is 30. Artificial data made to imitate HMI vector maps assume the same kind of imbalance, with random errors 6 to 20 times larger across the line of sight than along it.

## What one pixel averages

An HMI pixel covers $0.5''$, or $360\unit{km}$ on the Sun. Outside sunspots much of the field is gathered in strands narrower than this. If a fraction $f$ of the pixel (the *filling factor*) holds a field $B_\text{los}$ and the rest holds none, the weak-field signal is that of the average $fB_\text{los}$. A strand of $0.15\unit{T}$ filling $5\%$ of the pixel reads $7.5\unit{mT}$. For this reason magnetograms are best read as **flux density**, magnetic flux per unit area. Two strands of opposite polarity in one pixel can cancel completely and leave no signal.

The method also fails higher up. The Zeeman shift grows as $\lambda^2$, but the Doppler width only as $\lambda$, so short wavelengths are unfavourable. For an ultraviolet line of the corona at $17.1\unit{nm}$, with $g=1$ and $0.01\unit{T}$, the shift is equivalent to $2.4\unit{m/s}$, while iron ions at $10^6\unit{K}$ move at $17\unit{km/s}$. The three-dimensional coronal field is therefore usually calculated from maps of the photosphere.

## Checks and misconceptions

- **Dimensions.** $\mu_B/hc$ has units $\mathrm{(J/T)/(J\,m)=m^{-1}\,T^{-1}}$. Multiplied by $\lambda^2B$ it gives a length.
- **Limits.** For $B\to0$ all polarization vanishes. For $\gamma=90^\circ$, $V$ vanishes: a purely transverse field is invisible in a line-of-sight magnetogram, however strong it is. A vertical field near the limb therefore looks weak.
- **"Black means no field."** In the usual display grey means no measured field. White is a field pointing towards us, black one pointing away.
- **"Any broadening of a line shows a field."** Heat and motion broaden lines too. The polarization is what identifies the field.

## Connections

The line forms in the thin layer described in [the photosphere](../solar-atmosphere/solar-photosphere.md), and that is where the measured field belongs. The next pages use these maps: *sunspots* for the strongest concentrations, *active regions* for the pattern around them, and *the solar cycle* for the way polarities reverse over the years.
