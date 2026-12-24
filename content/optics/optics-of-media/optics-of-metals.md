---
id: optics/optics-of-media/optics-of-metals
title: Optics of metals
summary: Reflection and absorption of light by metals described by the complex dielectric function.
prerequisites: [optics/optics-of-media/lorentz-oscillator-model]
tags: [optics, metals, dielectric-function, plasma-frequency, skin-depth, reflectance]
aliases: [ottica dei metalli, proprietà ottiche dei metalli]
references:
  - title: Plasmon
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Plasmon
    license: CC-BY-SA-4.0
    note: Checked reflection below and transmission above the plasma frequency, its position in the ultraviolet for most metals, and the interband transitions of copper and gold in the visible.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sheet of glass a metre thick lets light through; a film of silver a tenth of a micrometre thick stops almost all of it. Yet the silver absorbs almost nothing. It sends the light back. A metal is a mirror because some of its electrons are not bound to any atom. An electron on a spring, pushed below its resonance, moves *with* the force. A free electron has inertia only. Shaken quickly by a force, it moves in *opposition* to it: when the force points right, the electron is at the left end of its swing. The dipoles of a metal therefore oppose the field so strongly that the wave cannot exist inside: it enters a few tens of nanometres, dying out as it goes, and all its energy has to turn back.

If the light oscillates too fast, even the free electrons cannot keep up. Then the metal becomes transparent. The frequency that separates the two behaviours is the plasma frequency.

## The dielectric function of free electrons

Take the [Lorentz oscillator model](lorentz-oscillator-model.md) and remove the spring, $\omega_0 = 0$. For $N$ free electrons per cubic metre, with damping rate $\Gamma$, in $\mathrm{s^{-1}}$, the relative permittivity at the angular frequency $\omega$ is

$$
\varepsilon(\omega) = 1 - \frac{\omega_p^2}{\omega^2 + i\Gamma\omega}, \qquad \omega_p^2 = \frac{Ne^2}{\varepsilon_0m} .
$$

This is the **Drude dielectric function**. The assumptions are independent electrons, a single $\Gamma$ (collisions with vibrations and defects), and a field that varies little over the distance an electron travels between collisions. Fields vary as $e^{-i\omega t}$.

**It contains the ordinary conductivity.** The equation of motion $m\dot v + m\Gamma v = -eE$ gives $v_0 = -eE_0/[m(\Gamma - i\omega)]$, so the current density $J = -Nev = \sigma E$ has

$$
\sigma(\omega) = \frac{\varepsilon_0\omega_p^2}{\Gamma - i\omega}, \qquad \varepsilon = 1 + \frac{i\sigma}{\varepsilon_0\omega} .
$$

At low frequency $\sigma \to \sigma_0 = \varepsilon_0\omega_p^2/\Gamma$. So $\Gamma$ can be found from the electrical resistivity: optics and electrical measurements see the same electrons.

**Real and imaginary parts.** Multiplying above and below by $\omega - i\Gamma$,

$$
\varepsilon' = 1 - \frac{\omega_p^2}{\omega^2+\Gamma^2}, \qquad \varepsilon'' = \frac{\omega_p^2\,\Gamma}{\omega(\omega^2+\Gamma^2)} .
$$

For a good metal $\Gamma \ll \omega_p$, and $\varepsilon'$ is *negative* for every frequency up to about $\omega_p$.

**Meaning of the plasma frequency.** Displace all the electrons by $x$. The surfaces acquire charges $\mp Nex$ per unit area, and the field between them is $E = Nex/\varepsilon_0$. It pulls the electrons back: $m\ddot x = -eE = -(Ne^2/\varepsilon_0)x$. So $\ddot x = -\omega_p^2x$, a free oscillation of the whole electron gas at $\omega_p$.

## Reflectance of a complex index

Light of amplitude 1 arrives perpendicularly from vacuum on a surface at $z = 0$. Beyond it the index is $\tilde n = \sqrt\varepsilon = n + i\kappa$. The reflected amplitude is $r$, the transmitted one $t$. The tangential electric and magnetic fields are continuous. The magnetic field is proportional to $\tilde nE$, with the opposite sign for the wave that travels backwards. So

$$
1 + r = t, \qquad 1 - r = \tilde nt \quad\Rightarrow\quad r = \frac{1-\tilde n}{1+\tilde n} ,
$$

and the reflected fraction of the power, the **reflectance**, is

$$
R = |r|^2 = \frac{(n-1)^2+\kappa^2}{(n+1)^2+\kappa^2} .
$$

What is not reflected, $1 - R = 4n/[(n+1)^2+\kappa^2]$, enters, and in a thick metal it is all absorbed. Inside, the field decays as $e^{-z/\delta}$ with the **skin depth** $\delta = c/(\kappa\omega)$. The intensity decays twice as fast.

There are two ways to have $R$ near 1: a very large $|\tilde n|$, or $n \approx 0$ with any $\kappa$. Metals use both, at different frequencies.

![Left: electric field of light arriving from the left on a free-electron metal without losses, at two instants a quarter of a period apart (solid and dashed). Below the plasma frequency the reflected wave has the full amplitude, a standing wave forms, and the field only leans into the metal; at the second instant it is zero everywhere. Above it a wave travels into the metal, with a longer wavelength than in vacuum. Right: computed reflectance for a damping of 0.01 plasma frequencies. With free electrons only, the metal is a mirror up to the plasma frequency. Bound electrons, represented by a background permittivity of 5, move the edge to 0.45.](../../../figures/optics/optics-of-media/metal-reflection.svg)

## Three regimes

**1. Low frequency, $\omega \ll \Gamma$.** The current follows the field, and $\varepsilon \approx i\sigma_0/(\varepsilon_0\omega)$ is large and imaginary. Since $\sqrt i = (1+i)/\sqrt2$,

$$
n \approx \kappa \approx \sqrt{\frac{\sigma_0}{2\varepsilon_0\omega}} \gg 1, \qquad \delta = \frac c{\kappa\omega} = \sqrt{\frac{2}{\mu_0\sigma_0\omega}} ,
$$

with $\mu_0 = 1/(\varepsilon_0c^2)$. The absorbed fraction is $4n/(2n^2) = 2/n$, so

$$
R \approx 1 - 2\sqrt{\frac{2\varepsilon_0\omega}{\sigma_0}} ,
$$

the **Hagen-Rubens relation**. A better conductor is a better mirror.

**2. Between, $\Gamma \ll \omega < \omega_p$.** Now inertia rules. Without damping $\varepsilon = 1 - \omega_p^2/\omega^2$ is real and negative, $n = 0$ and

$$
\kappa = \sqrt{\frac{\omega_p^2}{\omega^2}-1}, \qquad \delta = \frac{c}{\sqrt{\omega_p^2-\omega^2}} , \qquad R = \frac{1+\kappa^2}{1+\kappa^2} = 1 .
$$

The field is evanescent, as beyond the critical angle in total internal reflection. For $\omega \ll \omega_p$ the depth has the value $c/\omega_p$, independent of colour. A small damping gives $\varepsilon'' \approx \omega_p^2\Gamma/\omega^3$, and from $2n\kappa = \varepsilon''$ a small $n$. With $1 + \kappa^2 \approx \omega_p^2/\omega^2$,

$$
1 - R \approx \frac{4n}{1+\kappa^2} = \frac{2\varepsilon''}{\kappa}\,\frac{\omega^2}{\omega_p^2} = \frac{2\Gamma}{\kappa\omega} = \frac{2\Gamma}{\sqrt{\omega_p^2-\omega^2}} .
$$

Well below $\omega_p$, but still above $\Gamma$, the absorption is $2\Gamma/\omega_p$.

**3. High frequency, $\omega > \omega_p$.** The permittivity is positive, $n = \sqrt{1-\omega_p^2/\omega^2} < 1$, and light propagates. At $1.3\,\omega_p$, $n = 0.64$ and $R = 4.9\%$, about that of a glass surface.

## Worked example: copper

Copper has $N = 8.47\times10^{28}\unit{m^{-3}}$, one electron per atom, and $\sigma_0 = 5.95\times10^7\unit{S/m}$ at room temperature. Then

- $\omega_p = 1.64\times10^{16}\unit{rad/s}$, a photon energy of $10.8\unit{eV}$ and a wavelength of $115\unit{nm}$;
- $\Gamma = \varepsilon_0\omega_p^2/\sigma_0 = 4.0\times10^{13}\unit{s^{-1}}$, so $\Gamma/\omega_p = 0.0024$. The change from regime 1 to 2 is at $\omega = \Gamma$, $\lambda = 47\unit{\mu m}$.

**Radio.** At $50\unit{Hz}$, $\delta = 9.2\unit{mm}$; at $1\unit{GHz}$ it is $2.1\unit{\mu m}$. At that frequency a foil $20\unit{\mu m}$ thick lets through practically nothing.

**Far infrared.** At $\lambda = 1\unit{mm}$ the Hagen-Rubens relation gives $1 - R = 0.15\%$, as does the full formula.

**A carbon dioxide laser, $\lambda = 10.6\unit{\mu m}$.** Here $\omega = 4.4\,\Gamma$. The full formula gives $\varepsilon = -8120 + 1830i$, $\tilde n = 10.1 + 90.7i$ and $1 - R = 0.48\%$. The estimate $2\Gamma/\omega_p = 0.49\%$ is good, while Hagen-Rubens, used outside its range, would say $1.5\%$. The field penetrates $19\unit{nm}$, less than a five-hundredth of a wavelength.

## Colour: the bound electrons return

The free-electron model predicts that copper reflects all visible light equally, like silver. It is red. What is missing are the electrons of the filled inner bands. Photons above a threshold energy can lift them into empty states: these are **interband transitions**, and they contribute to $\varepsilon$ like the resonances of the Lorentz model. In copper and gold the threshold is in the visible, near $2\unit{eV}$ and $2.5\unit{eV}$; in silver in the ultraviolet, near $4\unit{eV}$.

They have two effects. *Above* the threshold they absorb. Gold has roughly $\tilde n = 0.17 + 3.1i$ at $650\unit{nm}$ and $1.0 + 1.9i$ at $500\unit{nm}$. The formula for $R$ gives roughly $95\%$ and $50\%$: red and yellow come back, while about half of the blue-green is absorbed. *Below* it they add a nearly constant positive background $\varepsilon_b$:

$$
\varepsilon(\omega) \approx \varepsilon_b - \frac{\omega_p^2}{\omega^2+i\Gamma\omega} ,
$$

which vanishes at the lower frequency $\omega_p/\sqrt{\varepsilon_b}$. Silver, with one electron per atom, has $\hbar\omega_p = 9.0\unit{eV}$. Its reflectance nevertheless collapses near $3.9\unit{eV}$, about $320\unit{nm}$, as if $\varepsilon_b$ were about 5. Sodium has weak interband absorption, and for it the simple model works: $N = 2.54\times10^{28}\unit{m^{-3}}$ gives transparency below $210\unit{nm}$, close to what is observed.

## Checks

- **Dimensions.** $\varepsilon_0\omega/\sigma_0$ is a pure number; $c/\omega_p$ is a length.
- **Sum of the parts.** For $\Gamma = 0$ and $\omega < \omega_p$, $\varepsilon$ is real: no energy is absorbed. The average energy flux inside is zero although the field is not.
- **No electrons.** For $\omega_p \to 0$, $\varepsilon = 1$ and $R = 0$.
- **Regimes 1 and 2 meet.** At $\omega = \Gamma$ the Hagen-Rubens absorption is $2\sqrt2\,\Gamma/\omega_p$, of the same size as $2\Gamma/\omega_p$.

## Common mistakes and limits

- **Explaining reflection by absorption.** A perfect absorber is black. A metal reflects because the wave cannot propagate in it.
- **Reading $n < 1$ as motion faster than light.** $c/n$ is the speed of the crests. Signals travel more slowly than $c$.
- **Using $\delta \propto 1/\sqrt\omega$ for visible light.** Beyond $\omega \approx \Gamma$ the depth stops shrinking and stays near $c/\omega_p$.
- **Mixing depths.** The field falls to $1/e$ in $\delta$, the intensity in $\delta/2$.
- **Local response.** In very pure, cold metals an electron travels farther between collisions than the depth of the field. Then the current at a point depends on the field elsewhere, and the formula fails (*anomalous skin effect*).
- **Real surfaces.** Oxides, roughness and thin-film structure change the measured $\tilde n$, so tables differ from one another.

## Connections

The page is the case $\omega_0 = 0$ of the [Lorentz oscillator model](lorentz-oscillator-model.md); the *Drude model* of conduction gives the same electrons at zero frequency. The negative $\varepsilon'$ found here is what allows waves bound to a metal surface, the subject of *plasmonics*. The *skin effect* in wires is regime 1.
