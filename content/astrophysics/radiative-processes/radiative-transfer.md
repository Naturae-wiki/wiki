---
id: astrophysics/radiative-processes/radiative-transfer
title: Radiative transfer
summary: The equation describing how radiation intensity changes through emission, absorption and scattering in a medium.
prerequisites: []
tags: [astrophysics, radiation, optical-depth, source-function]
aliases: [trasporto radiativo, equazione del trasporto radiativo]
references:
  - title: Radiative transfer
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Radiative_transfer
    license: CC-BY-SA-4.0
    note: Checked the units of specific intensity, the terms of the transfer equation, the LTE link between emission, absorption and the Planck function, and the Eddington approximation.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Almost everything known about stars, gas clouds and galaxies arrives as light that has travelled through matter on its way out. Radiative transfer is the bookkeeping for that journey. It follows a single beam and asks two questions at every step: how much of the beam is removed by the material it crosses, and how much the material adds by shining itself. The answer explains why the Sun has a sharp edge, why some nebulae show emission lines and others absorption lines, and how the temperature of a cloud can be read off its brightness.

## The idea in words

Imagine a narrow pencil of light moving through a gas. Over a short distance some photons are absorbed or scattered out of the pencil, in proportion to how many are there: a bright beam loses more than a faint one. At the same time the gas emits photons, some of them into the pencil, at a rate that depends only on the gas, not on the beam. The intensity therefore drifts towards a balance in which losses equal gains. That balance value is the **source function**, and how far the beam gets towards it depends on a single number, the **optical depth**, which counts how many absorption lengths the beam has crossed.

The figure shows the result for a uniform slab: whatever intensity enters, the intensity that leaves an optically thick slab is the source function of the slab itself.

![Left: a ray with intensity I₀ crosses a slab that absorbs and emits, and leaves with intensity I. Right: I/S against optical depth τ for incoming intensities 2S, 0.5S and 0; all curves approach S once τ exceeds a few](../../../figures/astrophysics/radiative-processes/slab-intensity.svg)

## Precise statement

The **specific intensity** $I_\nu$ is the energy carried by radiation per unit time, per unit area perpendicular to the beam, per unit solid angle and per unit frequency, with units $\mathrm{W\,m^{-2}\,sr^{-1}\,Hz^{-1}}$. In empty space it is constant along a ray: a star's surface looks equally bright from any distance, although it subtends a smaller solid angle when farther away.

In a medium, let $s$ be the path length along the ray. The **equation of radiative transfer** reads

$$
\frac{\dd I_\nu}{\dd s} = -\alpha_\nu I_\nu + j_\nu
$$

where $\alpha_\nu$ ($\mathrm{m^{-1}}$) is the **absorption coefficient**, the fraction of the beam removed per unit length, and $j_\nu$ ($\mathrm{W\,m^{-3}\,sr^{-1}\,Hz^{-1}}$) is the **emission coefficient**, the power emitted into the beam per unit volume, solid angle and frequency. For particles of number density $n$ and cross-section $\sigma_\nu$, $\alpha_\nu = n\sigma_\nu$, and $1/\alpha_\nu$ is the photon [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md).

Two derived quantities make the equation simpler:

$$
\dd\tau_\nu = \alpha_\nu\,\dd s,\qquad S_\nu = \frac{j_\nu}{\alpha_\nu}
$$

The **optical depth** $\tau_\nu$ is dimensionless; the **source function** $S_\nu$ has the units of intensity. With them,

$$
\frac{\dd I_\nu}{\dd\tau_\nu} = S_\nu - I_\nu
$$

**Scattering** removes photons from the beam just as absorption does, so it adds to $\alpha_\nu$, but it also puts photons scattered from other directions back in. For isotropic scattering with coefficient $\sigma_\nu^\text{sc}$ this adds $\sigma_\nu^\text{sc} J_\nu$ to $j_\nu$, where $J_\nu$ is the intensity averaged over all directions. The equation then couples every direction to every other, which is what makes scattering problems hard.

## Where it comes from

**The terms.** Consider a cylinder of cross-section $\dd A$ and length $\dd s$ along the beam, and count the energy in solid angle $\dd\Omega$ and frequency range $\dd\nu$ during $\dd t$. Energy enters through one face, $I_\nu(s)\,\dd A\,\dd\Omega\,\dd\nu\,\dd t$, and leaves through the other, $I_\nu(s+\dd s)$ times the same factors. Inside, absorbers remove the fraction $\alpha_\nu\,\dd s$ of the beam, and the volume $\dd A\,\dd s$ emits $j_\nu\,\dd A\,\dd s\,\dd\Omega\,\dd\nu\,\dd t$ into it. Balancing, and dividing by $\dd A\,\dd s\,\dd\Omega\,\dd\nu\,\dd t$, gives the transfer equation.

**The formal solution.** Multiply $\dd I/\dd\tau + I = S$ by the integrating factor $e^{\tau}$: the left side becomes $\dd(Ie^{\tau})/\dd\tau$. Integrating from $0$ to $\tau$,

$$
I_\nu(\tau) = I_\nu(0)\,e^{-\tau} + \int_0^{\tau} S_\nu(\tau')\,e^{-(\tau-\tau')}\,\dd\tau'
$$

The first term is the incoming beam attenuated by $e^{-\tau}$; the second adds the emission at each depth $\tau'$, attenuated by the material still to be crossed. For a uniform source function the integral is elementary:

$$
I_\nu = I_\nu(0)\,e^{-\tau} + S_\nu\big(1 - e^{-\tau}\big)
$$

**Thermal emission.** When the matter is in local thermodynamic equilibrium (LTE) at temperature $T$, emission and absorption are linked by Kirchhoff's law, $j_\nu = \alpha_\nu B_\nu(T)$, with $B_\nu$ the Planck function. The source function is then simply $S_\nu = B_\nu(T)$. This is the same physics as the statement, in [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md), that good absorbers are good emitters. It follows because, in a closed cavity in equilibrium, the intensity must be $B_\nu$ everywhere; the transfer equation with $\dd I/\dd s = 0$ then forces $j_\nu/\alpha_\nu = B_\nu$, and since $j_\nu$ and $\alpha_\nu$ are properties of the material alone, the relation holds outside the cavity too.

## Worked example: an ionized cloud in front of the cosmic background

At radio frequencies $h\nu \ll k_BT$, and the Planck function reduces to the Rayleigh–Jeans form $B_\nu \approx 2\nu^2 k_BT/c^2$, proportional to $T$. Radio astronomers therefore describe an intensity by its **brightness temperature** $T_b = c^2 I_\nu/(2\nu^2 k_B)$. Because the uniform-slab solution is linear in $I$ and $S$, it carries over directly:

$$
T_b = T_\text{bg}\,e^{-\tau} + T\big(1 - e^{-\tau}\big)
$$

Take a cloud of ionized hydrogen at $T = 8000\unit K$ seen against the cosmic microwave background, $T_\text{bg} = 2.73\unit K$, at $1.4\unit{GHz}$, where $h\nu/k_B = 0.067\unit K$, so the Rayleigh–Jeans form holds even for the background.

- If the cloud has $\tau = 0.1$: $T_b = 2.73\times e^{-0.1} + 8000\times(1 - e^{-0.1}) = 2.47 + 761 = 764\unit K$. The cloud is **optically thin**: $T_b \approx \tau T$, and the brightness measures the amount of emitting gas along the line of sight, not its temperature.
- If $\tau = 3$: $T_b = 2.73\times0.050 + 8000\times0.950 = 0.14 + 7602 = 7602\unit K$. The cloud is **optically thick**: $T_b \to T$, so the brightness now measures the temperature, and the background is hidden.

Because free–free absorption in such a cloud grows steeply towards low frequencies, the same cloud is usually thin at high frequencies and thick at low ones. Measuring the turnover frequency, below which $T_b$ stops rising, gives both $T$ and the amount of gas.

## Checks

**Limits.** With no emission ($S = 0$) the solution is $I = I_0 e^{-\tau}$, the Beer–Lambert law of attenuation. With no absorption ($\alpha \to 0$ at fixed $j$) expand $e^{-\tau} \approx 1 - \tau$: $I \approx I_0 + S\tau = I_0 + j\,\Delta s$, emission simply adding up along the path. With $\tau \to \infty$, $I \to S$ regardless of $I_0$.

**Dimensions.** $\alpha\,\dd s$ is dimensionless, so $\tau$ is a pure number. $j/\alpha$ has units $\mathrm{W\,m^{-3}\,sr^{-1}\,Hz^{-1}}/\mathrm{m^{-1}} = \mathrm{W\,m^{-2}\,sr^{-1}\,Hz^{-1}}$, the units of $I_\nu$, as $S_\nu$ must have.

**Equilibrium.** If $I_0 = S$, the formal solution gives $I = S$ at every depth: radiation already in balance with the gas passes through unchanged, as it should in a cavity at uniform temperature.

**Emission and absorption lines.** If the source function falls outward, a line frequency (large $\alpha_\nu$) sees only the cooler outer layers, which look darker than the continuum, so an absorption line appears; if $S$ rises outward, as in a hot chromosphere, the line is in emission. A single equation thus covers both kinds of spectra.

## Common mistakes

- **Confusing intensity with flux.** Intensity is per steradian and does not fall with distance in vacuum; the flux received from a source does fall, as $1/r^2$, because the source subtends a smaller solid angle.
- **Equating optically thick with opaque to everything.** Optical depth depends on frequency. A gas can be optically thick in a spectral line and transparent in the nearby continuum.
- **Assuming $S = B_\nu(T)$ always.** Kirchhoff's law needs LTE. In thin, strongly irradiated gas, or where scattering dominates, the source function differs from the Planck function, and the level populations have to be computed.
- **Treating scattering as absorption.** A scattered photon is redirected, not destroyed. Lumping scattering into absorption without the $J_\nu$ term loses energy and gives the wrong emergent spectrum.
- **Reading $T_b$ as a temperature.** The brightness temperature of an optically thin source is $\tau T$, well below the gas temperature, and for non-thermal sources it need not be related to any temperature at all.

## Connections

The page uses the energy bookkeeping of [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md) and the idea of a [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md). Later pages supply the coefficients $\alpha_\nu$ and $j_\nu$ for particular processes: *Blackbody radiation in astrophysics* treats the optically thick, LTE limit $I \to B_\nu(T)$; *Thermal bremsstrahlung* gives the free–free coefficients used in the worked example; and *Synchrotron emission in astrophysics* gives those of relativistic electrons in magnetic fields, a source whose $S_\nu$ is not a Planck function. In stellar atmospheres the same equation, with the Eddington approximation for the angular dependence of $I_\nu$, sets the temperature structure and the limb darkening of the Sun.
