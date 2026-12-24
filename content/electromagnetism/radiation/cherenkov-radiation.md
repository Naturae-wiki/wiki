---
id: electromagnetism/radiation/cherenkov-radiation
title: Cherenkov radiation
summary: Light emitted by a charge moving faster than the phase velocity of light in a medium, along a characteristic cone.
prerequisites:
- electromagnetism/fields-in-matter/dielectrics
- electromagnetism/electromagnetic-waves/plane-waves
tags: [electromagnetism, radiation, dielectrics, refractive-index, shock-wave, particle-detection]
aliases: [radiazione Cherenkov, effetto Cherenkov, luce Cherenkov]
references:
  - title: "On the rework and development of new Geant4 Cherenkov models"
    author: "B. Đurnić, A. Potylitsyn, A. Bogdanov, S. Gogolev"
    url: https://arxiv.org/abs/2409.20411
    license: CC-BY-4.0
    note: "Checked the emission angle, the threshold condition, the emission reaching soft X-rays, and the blurring of the cone on short paths."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A boat that moves faster than the water waves it makes leaves a V-shaped wake. An aircraft faster than sound drags a cone of sound behind it. Can a charge outrun its own light? In vacuum never. But in water light travels at only about three quarters of $c$, and a fast electron can go faster than that. It then leaves a wake too, a cone of light, bluish to the eye. It is the glow seen in the water around the core of a nuclear reactor.

This is **Cherenkov radiation**, named after Pavel Cherenkov, who studied it in the 1930s; Ilya Frank and Igor Tamm explained it. It has an unusual feature. A charge in *uniform* motion radiates, something impossible in vacuum. What shines is really the medium: the passing charge disturbs its molecules one after the other, and beyond a certain speed their small waves add up in step.

## The cone from a sum of wavelets

A charge $q$ moves along $z$ with constant speed $v = \beta c$ in a transparent, uniform, isotropic, non-magnetic medium of refractive index $n = \sqrt{\varepsilon_r}$. Light of the frequency considered travels there at the phase velocity $c/n$.

Each point of the path sends out a wavelet when the charge passes. In the time $t$ the charge covers $vt$, while the wavelet from the starting point reaches the radius $(c/n)t$.

- If $v < c/n$, each wavelet stays inside the earlier ones. In no direction do they all agree in phase, and at large distance they cancel.
- If $v > c/n$, the charge is ahead of its wavelets. They have a common tangent surface, a cone with its tip at the charge, along which all are in step.

The light travels at right angles to the surface of the cone. In the right-angled triangle whose hypotenuse is $vt$ and whose side along the light ray is $ct/n$, the angle $\theta_c$ between the light and the velocity satisfies

$$
\cos\theta_c = \frac{c/n}{v} = \frac{1}{\beta n}
$$

Since a cosine cannot exceed 1, emission requires

$$
\beta > \frac1n
$$

The *wake* itself has the half-angle $90^\circ - \theta_c$ behind the charge, if $n$ is the same at all the frequencies involved.

## Derivation from Maxwell's equations

The geometry gives the direction. The amount of light needs the fields. We assume that the charge is not slowed appreciably and that $n(\omega)$ is real at the frequencies considered.

**The source.** Resolve the current density $J_z = qv\,\delta(x)\delta(y)\,\delta(z - vt)$ into frequencies, $J_\omega = \int J_z\,e^{i\omega t}\,\dd t$. The last delta function puts $t = z/v$ and gives a factor $1/v$:

$$
J_\omega = q\,\delta(x)\delta(y)\,e^{i\omega z/v}
$$

Each frequency component is a wave of current running along the line at speed $v$.

**The potentials.** In the medium $\varepsilon_0$ is replaced by $n^2\varepsilon_0$. Choose the gauge condition $\nabla\cdot\vec A + (n^2/c^2)\,\partial\phi/\partial t = 0$. Then $A_z$ obeys the wave equation with speed $c/n$ and source $\mu_0J_z$. At frequency $\omega$,

$$
\left(\nabla^2 + \frac{n^2\omega^2}{c^2}\right)A_\omega = -\mu_0J_\omega
$$

Everything varies along $z$ as $e^{i\omega z/v}$. Put $A_\omega = f(x, y)\,e^{i\omega z/v}$:

$$
\left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + s^2\right)f = -\mu_0q\,\delta(x)\delta(y),\qquad s^2 = \frac{n^2\omega^2}{c^2} - \frac{\omega^2}{v^2} = \frac{\omega^2}{v^2}\,(\beta^2n^2 - 1)
$$

Here is the threshold again. The number $s$ is the component of the wave vector *across* the path. If $\beta n < 1$, $s$ is imaginary and the field dies away exponentially from the line. If $\beta n > 1$, $s$ is real and waves run outwards. Their wave vector has the size $n\omega/c$ and the component $\omega/v$ along $z$, so $\cos\theta_c = (\omega/v)/(n\omega/c) = 1/\beta n$, as before.

**The braking field.** The energy radiated is taken from the charge by the electric field at its own position. The gauge condition gives $\phi_\omega = (c^2/n^2v)A_\omega$, and so

$$
E_\omega = i\omega A_\omega - \frac{i\omega}{v}\phi_\omega = i\omega\left(1 - \frac{1}{\beta^2n^2}\right)A_\omega
$$

On the path, at $z = vt$, the factor $e^{i\omega z/v}$ cancels $e^{-i\omega t}$. The field there is $\frac{1}{2\pi}\int E_\omega\,\dd\omega$ over positive and negative frequencies, which is $\frac1\pi$ times the real part of the integral over positive ones. The factor $i$ then selects the *imaginary* part of $f(0, 0)$:

$$
E_z = -\frac1\pi\int_0^\infty\omega\left(1 - \frac{1}{\beta^2n^2}\right)\text{Im}f(0,0)\,\dd\omega
$$

**The value at the centre.** Write $f$ as a sum of waves in the plane, with wave vector $\vec p$:

$$
f(0,0) = \mu_0q\int\frac{\dd^2p}{4\pi^2}\,\frac{1}{p^2 - s^2 - i\eta},\qquad \eta \to 0^+
$$

The small $i\eta$ represents a trace of absorption, and selects outgoing waves. The real part of this integral contributes nothing to the braking. For the imaginary part, $\text{Im}\,\frac{1}{x - i\eta} \to \pi\delta(x)$, and $\dd^2p = 2\pi p\,\dd p = \pi\,\dd(p^2)$:

$$
\text{Im}f(0,0) = \frac{\mu_0q}{4\pi^2}\cdot\pi\cdot\pi = \frac{\mu_0q}{4}\quad\text{if } s^2 > 0,\qquad 0\ \text{ if } s^2 < 0
$$

**The result.** The energy lost per unit length is $-qE_z$. With $\sin^2\theta_c = 1 - 1/\beta^2n^2$, we have the **Frank-Tamm formula**:

$$
\frac{\dd W}{\dd x} = \frac{\mu_0q^2}{4\pi}\int_{\beta n(\omega) > 1}\omega\,\sin^2\theta_c\,\dd\omega
$$

in joules per metre. It does not contain the mass of the particle.

## How many photons, and why blue

A photon carries $\hbar\omega$. Divide the integrand by it, and take $q = Ze$, with $\alpha = \mu_0e^2c/4\pi\hbar \approx 1/137$. The number of photons per unit length and frequency interval is $(\alpha Z^2/c)\sin^2\theta_c$: the same for equal intervals of *frequency*. With $\omega = 2\pi c/\lambda$, where $\lambda$ is the wavelength in vacuum, and $n$ nearly constant between $\lambda_1$ and $\lambda_2$,

$$
\frac{\dd N}{\dd x} = 2\pi\alpha Z^2\sin^2\theta_c\left(\frac{1}{\lambda_1} - \frac{1}{\lambda_2}\right)
$$

Per interval of wavelength this goes as $1/\lambda^2$, so the spectrum is continuous and rich in short waves. The glow looks blue. It does not go on for ever: at X-ray frequencies $n$ is slightly below 1, apart from narrow bands near absorption edges of soft X-rays. The condition $\beta n > 1$ fails, and the integral converges.

![Left: wavelets from successive points of the path of a charge at 0.95 c in water, index 1.33. Their common tangent is the wake; the light leaves at right angles to it, at 37.7 degrees from the motion. Right: angle of the light in water against kinetic energy, on a logarithmic scale, for an electron (solid), a muon (dashed) and a proton (dotted). All tend to 41.2 degrees](../../../figures/electromagnetism/radiation/cherenkov-cone-and-threshold.svg)

## Worked examples

**Threshold in water.** With $n = 1.33$ the speed must exceed $c/1.33 = 0.752c$, that is $\gamma > 1/\sqrt{1 - 1/n^2} = 1.517$. The kinetic energy must be greater than $(\gamma - 1)mc^2 = 0.517\,mc^2$: $0.264\unit{MeV}$ for an electron, $54.6\unit{MeV}$ for a muon and $485\unit{MeV}$ for a proton. Electrons from beta decay often pass the threshold; alpha particles of a few MeV never do.

**An electron of $1.0\unit{MeV}$.** It has $\beta = 0.941$, so $\cos\theta_c = 1/(0.941\times1.33) = 0.799$ and $\theta_c = 37.0^\circ$. Between $400$ and $700\unit{nm}$ it emits, while its energy is still near that value,

$$
\frac{\dd N}{\dd x} = \frac{2\pi}{137}\times0.362\times\left(\frac{1}{4.0\times10^{-7}} - \frac{1}{7.0\times10^{-7}}\right)\unit{m^{-1}} = 1.8\times10^4\unit{m^{-1}}
$$

about 180 photons per centimetre. For $\beta \to 1$ the figure is 214, with a total energy of $520\unit{eV/cm}$. Collisions with electrons cost a particle about $2\unit{MeV/cm}$ in water, so visible Cherenkov light is a tiny part of the loss.

**In air.** At sea level $n \approx 1.00029$. The greatest angle is $1.4^\circ$, and an electron needs $\gamma > 41.5$, or $21\unit{MeV}$.

## Checks and limiting cases

- **Dimensions.** $\mu_0q^2\omega^2$ is in $\mathrm{(N/A^2)(A^2\,s^2)\,s^{-2}} = \mathrm N = \mathrm{J/m}$.
- **Vacuum.** $n = 1$ requires $\beta > 1$. A free charge in uniform motion does not radiate.
- **At threshold.** For $\beta \to 1/n$, $\theta_c \to 0$ and the intensity goes to zero as $\sin^2\theta_c$: the light switches on gradually, straight ahead.
- **Largest angle.** For $\beta \to 1$, $\cos\theta_c \to 1/n$. The angle then no longer reveals the speed.

## Common mistakes and limits

- **Saying that something moves faster than light in vacuum.** The charge stays below $c$. It exceeds the *phase velocity* in the medium.
- **Mixing up the two angles.** The light goes forward at $\theta_c$; the wake opens backward at $90^\circ - \theta_c$.
- **Calling it bremsstrahlung.** No acceleration is involved, and in a given medium the intensity depends only on the particle's charge and speed, not on its mass.
- **Using the static permittivity.** For water it is about 80; at optical frequencies $n^2 \approx 1.77$.
- **Short paths.** On a path of only a few wavelengths the wavelets do not cancel sharply outside $\theta_c$, and the cone is blurred. The formula assumes a long path.
- **Absorption.** Near an absorption line $n$ is complex. The same calculation then also contains energy left in the medium, and light can't be separated so simply.

## Connections

The page uses the response of a [dielectric](../fields-in-matter/dielectrics.md) and the speed $c/n$ of [plane waves](../electromagnetic-waves/plane-waves.md) in it. The variation of $n$ with frequency belongs to *dispersion*. Unlike *bremsstrahlung* and *synchrotron radiation*, the effect needs a medium and no acceleration. In particle detectors the angle gives the speed of a particle and, with its momentum, its mass. Great volumes of water or ice watched by light sensors detect neutrinos through the charged particles they produce.
