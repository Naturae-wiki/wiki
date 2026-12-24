---
id: optics/wave-optics/birefringence
title: Birefringence
summary: Materials with direction-dependent refractive index split light into two polarized beams; waveplates.
prerequisites: [optics/wave-optics/polarization-of-light]
tags: [optics, polarization, birefringence, waveplates, crystals, refractive-index]
aliases: [birifrangenza, doppia rifrazione, lamine di ritardo]
references:
  - title: "Birefringence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Birefringence"
    license: "CC-BY-SA-4.0"
    note: "Indices of calcite, quartz, ice and rutile at 590 nm, sign convention, sideways shift of the extraordinary ray, Bartholin 1669, Fresnel's explanation, stress birefringence."
  - title: "Waveplate"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Waveplate"
    license: "CC-BY-SA-4.0"
    note: "Half-wave and quarter-wave plates and their action on linear light, fast axis of calcite, multiple-order and zero-order plates."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Lay a clear crystal of calcite on a printed page and every letter appears twice. Rotate the crystal and one of the two images stays put while the other circles round it. Look through a polarizer and you can make either image vanish: the two are made of light polarized in perpendicular directions. The crystal has sorted the light by polarization. This is **birefringence**, or double refraction: the refractive index of the material depends on the direction in which the electric field oscillates.

The reason is mechanical in spirit. Light travels slower in matter because its electric field shakes the electrons, which radiate in turn. In glass or water all directions are alike. In many crystals the atoms are arranged so that electrons yield more easily along one direction than along another, like a mattress with stiffer springs one way. A field along the soft direction polarizes the material more and travels more slowly. Any wave can be split into two components along the special directions, and these run through the crystal at different speeds. Two effects follow: the beams may separate in space, and, even if they do not, they come out with a phase difference. The second effect is what makes **waveplates**.

## Ordinary and extraordinary waves

The simplest birefringent crystals are **uniaxial**: they have one special direction, the **optic axis**. It is a direction, not a particular line in the crystal. The optical properties are contained in the relative permittivity at the frequency of the light, which relates the displacement $\vec D$ (in $\mathrm{C/m^2}$) to the field $\vec E$ (in $\mathrm{V/m}$). With $z$ along the optic axis,

$$
D_x = \varepsilon_0n_\text{o}^2E_x,\qquad D_y = \varepsilon_0n_\text{o}^2E_y,\qquad D_z = \varepsilon_0n_\text{e}^2E_z .
$$

Here $\varepsilon_0$ is the vacuum permittivity and the pure numbers $n_\text{o}$ and $n_\text{e}$ are the **ordinary** and **extraordinary** principal refractive indices. The **birefringence** is $\Delta n = n_\text{e} - n_\text{o}$; the crystal is called positive or negative according to its sign. For yellow light of $590\unit{nm}$:

| Crystal | $n_\text{o}$ | $n_\text{e}$ | $\Delta n$ |
|---|---|---|---|
| calcite | $1.658$ | $1.486$ | $-0.172$ |
| quartz | $1.544$ | $1.553$ | $+0.009$ |
| ice | $1.3090$ | $1.3104$ | $+0.0014$ |
| rutile | $2.616$ | $2.903$ | $+0.287$ |

Let a plane wave travel with its wave vector $\vec k$ at an angle $\theta$ to the optic axis. Two linear polarizations pass through the crystal unchanged:

- the **ordinary wave**, with $\vec E$ perpendicular to both the optic axis and $\vec k$. It always sees $n_\text{o}$;
- the **extraordinary wave**, with $\vec E$ in the plane of the optic axis and $\vec k$. It sees an index $n(\theta)$ between $n_\text{o}$ and $n_\text{e}$, given by

$$
\frac{1}{n(\theta)^2} = \frac{\cos^2\theta}{n_\text{o}^2} + \frac{\sin^2\theta}{n_\text{e}^2} .
$$

Along the axis, $\theta = 0$, both waves see $n_\text{o}$ and there is no birefringence at all. Across it, $\theta = 90^\circ$, the difference is the full $\Delta n$.

## Derivation of the two indices

For a plane wave of angular frequency $\omega$ in a non-magnetic medium, every field varies as $e^{i(\vec k\cdot\vec r - \omega t)}$. Maxwell's equations become $\vec k\times\vec E = \omega\vec B$ and $\vec k\times\vec B = -\omega\mu_0\vec D$, with $\mu_0$ the vacuum permeability. Eliminate $\vec B$ and expand $\vec k\times(\vec k\times\vec E) = \vec k(\vec k\cdot\vec E) - k^2\vec E$:

$$
k^2\vec E - \vec k\,(\vec k\cdot\vec E) = \omega^2\mu_0\vec D .
$$

Choose the $x$ axis so that $\vec k = \frac{n\omega}{c}(\sin\theta, 0, \cos\theta)$, where $n$ is the index to be found, and use $\varepsilon_0\mu_0 = 1/c^2$. Dividing by $\omega^2/c^2$, the three components are

$$
\begin{aligned}
x:&\quad n^2\cos^2\theta\,E_x - n^2\sin\theta\cos\theta\,E_z = n_\text{o}^2E_x\\
y:&\quad n^2E_y = n_\text{o}^2E_y\\
z:&\quad n^2\sin^2\theta\,E_z - n^2\sin\theta\cos\theta\,E_x = n_\text{e}^2E_z
\end{aligned}
$$

The $y$ equation stands alone: a field along $y$ needs $n = n_\text{o}$, for any $\theta$. This is the ordinary wave. The other two are coupled, and have a non-zero solution only if their determinant vanishes:

$$
(n^2\cos^2\theta - n_\text{o}^2)(n^2\sin^2\theta - n_\text{e}^2) - n^4\sin^2\theta\cos^2\theta = 0 .
$$

The terms in $n^4$ cancel, leaving $n_\text{o}^2n_\text{e}^2 = n^2(n_\text{e}^2\cos^2\theta + n_\text{o}^2\sin^2\theta)$. Dividing by $n^2n_\text{o}^2n_\text{e}^2$ gives the formula for $n(\theta)$.

**Why the beams separate.** From $\vec k\times\vec B = -\omega\mu_0\vec D$, the vector $\vec D$ is perpendicular to $\vec k$. But energy flows along the Poynting vector, which is perpendicular to $\vec E$. In the extraordinary wave $\vec E$ and $\vec D$ are not parallel, so energy does not flow along $\vec k$. The condition $\vec D\cdot\vec k = 0$ reads $n_\text{o}^2E_x\sin\theta + n_\text{e}^2E_z\cos\theta = 0$. The ray direction lies in the same plane and is perpendicular to $\vec E$, so it makes with the axis an angle $\theta_\text{r}$ with $\tan\theta_\text{r} = -E_z/E_x$. Hence

$$
\tan\theta_\text{r} = \frac{n_\text{o}^2}{n_\text{e}^2}\tan\theta .
$$

The difference $\theta_\text{r} - \theta$ is the **walk-off angle**. It vanishes along the axis and at right angles to it.

![Left, a beam meets a calcite plate head on, with the optic axis at 45 degrees to it. The ordinary ray, polarized perpendicular to the page (dots), goes straight on; the extraordinary ray, polarized in the page (bars), is shifted sideways at 6.2 degrees and leaves parallel to it. Right, the refractive index of calcite, drawn as the distance from the origin in each direction of the wave vector: a circle for the ordinary wave (dashed), an oval for the extraordinary wave (solid), touching on the optic axis](../../../figures/optics/wave-optics/calcite-double-refraction.svg)

## Waveplates

Cut a plate with the optic axis *in* its faces and send light in perpendicularly. Then $\theta = 90^\circ$, there is no walk-off, and the two components travel along the same line with indices $n_\text{o}$ and $n_\text{e}$. The direction of $\vec E$ with the smaller index is the **fast axis**, the other the **slow axis**. In a thickness $\ell$ the phases advance by $2\pi n_\text{o}\ell/\lambda$ and $2\pi n_\text{e}\ell/\lambda$, where $\lambda$ is the wavelength in vacuum, so the slow component comes out behind the fast one by a phase, the **retardance**

$$
\Gamma = \frac{2\pi\,|\Delta n|\,\ell}{\lambda} .
$$

If the incoming light is linear at an angle $\alpha$ to the fast axis, its [Jones vector](polarization-of-light.md) along the (fast, slow) axes changes from $(\cos\alpha, \sin\alpha)$ to $(\cos\alpha, \sin\alpha\,e^{i\Gamma})$, apart from a common phase. The sign is that of waves written as $e^{i(kz - \omega t)}$, used throughout this page, in which a delay is a positive phase. No light is lost; only the state changes.

- **Half-wave plate,** $\Gamma = \pi$. The result is $(\cos\alpha, -\sin\alpha)$: linear light at $-\alpha$. The polarization is mirrored in the fast axis, which turns it by $2\alpha$.
- **Quarter-wave plate,** $\Gamma = \pi/2$. The result is $(\cos\alpha, i\sin\alpha)$. At $\alpha = 45^\circ$ it is circular light; at other angles, elliptical, with axes along those of the plate.

**Between crossed polarizers.** Let the first polarizer make the angle $\alpha$ with the fast axis, so that the light entering the plate is $(\cos\alpha, \sin\alpha)$. The second passes the perpendicular direction $(-\sin\alpha, \cos\alpha)$. The transmitted amplitude is the projection $\sin\alpha\cos\alpha\,(e^{i\Gamma} - 1)$. Since $|e^{i\Gamma} - 1| = 2|\sin(\Gamma/2)|$,

$$
I = I_0\sin^2(2\alpha)\sin^2\frac\Gamma2 ,
$$

with $I_0$ the intensity after the first polarizer. Without the plate nothing would pass. As $\Gamma$ depends on $\lambda$, white light comes out coloured if the plate delays it by no more than a few wavelengths. This is how geologists identify minerals in thin sections, and how engineers see stress: glass and plastics under load become slightly birefringent.

## Worked examples

**Splitting by calcite.** A calcite plate $10\unit{mm}$ thick has its optic axis at $45^\circ$ to the faces, and light enters perpendicularly. Then $1/n^2 = 0.5/1.658^2 + 0.5/1.486^2$ gives $n(45^\circ) = 1.565$. The ray direction is $\tan\theta_\text{r} = (1.658/1.486)^2 = 1.245$, so $\theta_\text{r} = 51.2^\circ$ and the walk-off is $6.2^\circ$. The extraordinary beam leaves $10\tan6.2^\circ = 1.1\unit{mm}$ to the side of the ordinary one, enough to see double. Quartz of the same thickness would give a shift of only $0.06\unit{mm}$.

**A quarter-wave plate.** Setting $\Gamma = \pi/2$ gives $\ell = \lambda/(4|\Delta n|)$. For quartz at $590\unit{nm}$, $\ell = 590\unit{nm}/(4\times0.009) = 16\unit{\mu m}$, thin and fragile. For calcite it would be $0.86\unit{\mu m}$. In practice one may add whole wavelengths of retardance: a quartz plate about $1\unit{mm}$ thick has $|\Delta n|\ell/\lambda \approx 15$ and can be polished to exactly $15.25$. Such a *multiple-order* plate is sturdy but sensitive to wavelength and temperature.

## Checks

- **Isotropic limit.** If $n_\text{e} = n_\text{o}$, then $n(\theta) = n_\text{o}$, the ray follows $\vec k$ and $\Gamma = 0$.
- **Dimensions.** $\Delta n\,\ell/\lambda$ is a length over a length; $\Gamma$ is an angle.
- **Aligned light.** For $\alpha = 0$ or $90^\circ$ the light is already along one axis, and no plate changes it: the crossed polarizers stay dark.
- **Two quarter-wave plates** with parallel axes add to $\Gamma = \pi$, a half-wave plate.

## Common mistakes

- **Taking the optic axis for the axis of the instrument.** It is a direction in the crystal, and the one direction *without* birefringence.
- **Calling the extraordinary wave the slow one.** In calcite $n_\text{e} < n_\text{o}$ and the extraordinary wave is faster; in quartz it is slower.
- **Thinking a half-wave plate turns light by a fixed angle.** It turns linear light by twice the angle between the light and the fast axis.
- **Expecting a waveplate to polarize light.** Unpolarized light stays unpolarized: the two components had no fixed phase relation, and a constant delay does not create one.
- **Using one plate at all wavelengths.** The $16\unit{\mu m}$ quarter-wave plate for $590\unit{nm}$ delays violet light of $450\unit{nm}$ by about $118^\circ$, even if $\Delta n$ is taken as constant.

The model covers uniaxial, transparent crystals. Crystals of lower symmetry have two optic axes, and quartz along its axis also rotates the polarization, an effect left out here.

## Connections

The page builds on the states and Jones vectors of [polarization of light](polarization-of-light.md). Rasmus Bartholin described the double image in calcite in 1669; why the two beams are polarized became understandable only in the nineteenth century, when Augustin-Jean Fresnel recognized that light waves are transverse. *Crystal optics* extends the treatment to two optic axes with the index ellipsoid. In nonlinear optics, *phase matching* uses birefringence to make waves of two frequencies travel at the same speed.
