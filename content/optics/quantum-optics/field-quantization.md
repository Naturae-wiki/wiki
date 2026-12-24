---
id: optics/quantum-optics/field-quantization
title: Quantization of the electromagnetic field
summary: Describing the modes of the electromagnetic field as harmonic oscillators, with photons as their quanta.
prerequisites: []
tags: [quantum-optics, field-quantization, photons, harmonic-oscillator, cavity-modes, vacuum-fluctuations]
aliases: [quantizzazione del campo elettromagnetico, quantizzazione del campo di radiazione, seconda quantizzazione del campo elettromagnetico]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: Quantization of the electromagnetic field
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantization_of_the_electromagnetic_field
    license: CC-BY-SA-4.0
    note: "Expansion in a box of volume V, modes as independent oscillators of energy ħω, photon momentum ħk, two transverse polarizations (spin projections ±1)."
  - title: Photon
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Photon
    license: CC-BY-SA-4.0
    note: "History: Born, Heisenberg and Jordan (1925) read a mode of energy nhν as a state of n photons; Dirac (1927) quantized the field itself."
---

Light in a box can only vibrate in certain patterns, its **modes**, just as a string fixed at both ends can only vibrate in its [standing waves](../../mechanics/mechanical-waves/standing-waves.md). Each mode of the electromagnetic field has a fixed shape in space and an amplitude that swings back and forth in time at the mode's frequency, with the energy passing between the electric and the magnetic field the way it passes between potential and kinetic energy in a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md). The analogy is exact: Maxwell's equations make every mode a harmonic oscillator, independent of all the others. Quantizing the field means applying the rules of quantum mechanics to these oscillators. The energy of a quantum oscillator of angular frequency $\omega$ climbs a ladder with equal steps $\hbar\omega$, and one step of that ladder is a **photon**. The picture to keep in mind is that a photon is not a small ball flying through the cavity: it is one quantum of excitation of a mode that fills the whole cavity.

SI units are used. Operators are written without hats, and $[A, B] = AB - BA$.

## Statement

In a region of volume $V$ with no charges, the electromagnetic field is a set of independent harmonic oscillators, one for each mode. A mode is labelled by its wave vector $\vec k$ and by one of two polarizations $s$, and has angular frequency $\omega_k = c|\vec k|$. Each mode has an **annihilation operator** $a_{\vec k s}$ and a **creation operator** $a_{\vec k s}^\dagger$, with

$$
[a_{\vec k s}, a_{\vec k' s'}^\dagger] = \delta_{\vec k\vec k'}\,\delta_{ss'}, \qquad [a_{\vec k s}, a_{\vec k' s'}] = 0 ,
$$

and the energy of the field is

$$
H = \sum_{\vec k, s}\hbar\omega_k\left(a_{\vec k s}^\dagger a_{\vec k s} + \tfrac12\right).
$$

The operator $a^\dagger a$ of a mode has the eigenvalues $n = 0, 1, 2, \dots$: the number of photons in that mode. Each photon carries energy $\hbar\omega_k$ and momentum $\hbar\vec k$. For running waves in a box with periodic boundary conditions, the electric field is the operator

$$
\vec E(\vec r, t) = i\sum_{\vec k, s}\sqrt{\frac{\hbar\omega_k}{2\varepsilon_0 V}}\left(a_{\vec k s}\,\vec\epsilon_{\vec k s}\,e^{i(\vec k\cdot\vec r - \omega_k t)} - a_{\vec k s}^\dagger\,\vec\epsilon_{\vec k s}^{\,*}\,e^{-i(\vec k\cdot\vec r - \omega_k t)}\right),
$$

where $\varepsilon_0$ is the vacuum permittivity and $\vec\epsilon_{\vec k s}$ is a unit polarization vector. Gauss's law without charges, $\nabla\cdot\vec E = 0$, requires $\vec k\cdot\vec\epsilon_{\vec k s} = 0$: the field is transverse, which is why there are two polarizations for each $\vec k$ and not three.

## One mode of a cavity

The derivation is clearest for a single standing wave. Take two perfectly conducting mirrors at $z = 0$ and $z = L$, and a field polarized along $x$ that is uniform over the cross-section of area $A$, so that $V = AL$. The electric field parallel to a perfect conductor vanishes at its surface, which allows the profiles $\sin(kz)$ with $k = j\pi/L$ and $j = 1, 2, 3, \dots$ Write the field of one of them as

$$
E_x(z, t) = \sqrt{\frac{2\omega^2}{\varepsilon_0 V}}\;q(t)\,\sin(kz), \qquad B_y(z, t) = \frac{1}{c^2 k}\sqrt{\frac{2\omega^2}{\varepsilon_0 V}}\;\dot q(t)\,\cos(kz),
$$

with $\omega = ck$. The function $q(t)$ is the amplitude of the mode, and the prefactor is chosen to make the energy simple. The Ampère–Maxwell law for this geometry, $-\partial B_y/\partial z = (1/c^2)\,\partial E_x/\partial t$, is satisfied identically. Faraday's law, $\partial E_x/\partial z = -\partial B_y/\partial t$, gives $k\,q = -\ddot q/(c^2k)$, that is

$$
\ddot q = -\omega^2 q .
$$

This is the equation of a harmonic oscillator. The energy of the field, with $\mu_0$ the vacuum permeability and $c^2 = 1/(\mu_0\varepsilon_0)$, is

$$
H = \frac12\int\left(\varepsilon_0 E_x^2 + \frac{B_y^2}{\mu_0}\right)\dd V = \tfrac12\left(p^2 + \omega^2 q^2\right), \qquad p = \dot q ,
$$

because $\sin^2(kz)$ and $\cos^2(kz)$ both average to $\tfrac12$ over the cavity: the electric term gives $\tfrac12\varepsilon_0\cdot\frac{2\omega^2}{\varepsilon_0V}q^2\cdot\frac V2 = \tfrac12\omega^2q^2$, and the magnetic term gives $\frac{1}{2\mu_0}\cdot\frac{2\omega^2}{c^4k^2\varepsilon_0V}\,p^2\cdot\frac V2 = \tfrac12p^2$. So $H$ is the energy of an oscillator of unit mass with coordinate $q$ and momentum $p$: the electric field plays the part of the position, the magnetic field that of the momentum.

**Quantization.** The coordinate and momentum become operators with $[q, p] = i\hbar$, the rule that replaces the classical [Poisson bracket](../../mechanics/hamiltonian-mechanics/poisson-brackets.md). Define

$$
a = \frac{\omega q + ip}{\sqrt{2\hbar\omega}}, \qquad a^\dagger = \frac{\omega q - ip}{\sqrt{2\hbar\omega}} .
$$

Then $[a, a^\dagger] = \frac{-2i\omega[q, p]}{2\hbar\omega} = 1$, and multiplying out, $\hbar\omega\,a^\dagger a = \tfrac12(p^2 + \omega^2q^2) + \tfrac{i\omega}{2}[q, p] = H - \tfrac12\hbar\omega$, so

$$
H = \hbar\omega\left(a^\dagger a + \tfrac12\right).
$$

From $[a, a^\dagger] = 1$ follows $[H, a^\dagger] = \hbar\omega\,a^\dagger$: if $|\psi\rangle$ has energy $E$, then $a^\dagger|\psi\rangle$ has energy $E + \hbar\omega$, and $a|\psi\rangle$ has $E - \hbar\omega$. Since $H$ is a sum of squares it cannot be negative, so the lowering must stop at a state $|0\rangle$ with $a|0\rangle = 0$, the **vacuum** of the mode. The states reached from it, $|n\rangle \propto (a^\dagger)^n|0\rangle$, have energies $\left(n + \tfrac12\right)\hbar\omega$, and when normalized they obey

$$
a|n\rangle = \sqrt n\,|n - 1\rangle, \qquad a^\dagger|n\rangle = \sqrt{n + 1}\,|n + 1\rangle, \qquad a^\dagger a|n\rangle = n|n\rangle .
$$

These are the number states, or Fock states, of the mode: $|n\rangle$ holds $n$ photons.

![Left: the electric field profiles $\sin(j\pi z/L)$ of the first three modes between two mirrors. Right: any one mode is a harmonic oscillator in its amplitude $q$; its energies $(n + \tfrac12)\hbar\omega$ are drawn between the classical turning points, and $n$ is the number of photons in the mode.](../../../figures/optics/quantum-optics/field-quantization-modes.svg)

The figure shows the two halves of the argument: on the left the shapes of the modes, fixed by the mirrors, and on the right the ladder of energies that each of those shapes can hold.

**The field operator.** Inverting the definitions, $q = \sqrt{\hbar/2\omega}\,(a + a^\dagger)$, so

$$
E_x(z) = \mathcal E_0\,(a + a^\dagger)\sin(kz), \qquad \mathcal E_0 = \sqrt{\frac{\hbar\omega}{\varepsilon_0 V}} .
$$

In a number state $\langle n|E_x|n\rangle = 0$, because $a$ and $a^\dagger$ change $n$ by one. But $(a + a^\dagger)^2 = a^2 + a^{\dagger 2} + 2a^\dagger a + 1$, so

$$
\langle n|E_x^2|n\rangle = \mathcal E_0^2\,(2n + 1)\sin^2(kz) .
$$

Even with no photons the field has a non-zero mean square: these are the **vacuum fluctuations**, and $\mathcal E_0$ is their root-mean-square value at an antinode.

## Worked example

A cavity has length $L = 1.20\unit{cm}$ and cross-section $A = 1.00\unit{mm^2}$, so $V = 1.20\times10^{-8}\unit{m^3}$. Its mode $j = 40\,000$ has wavelength $2L/j = 600\unit{nm}$ (orange light), $k = j\pi/L = 1.047\times10^{7}\unit{m^{-1}}$ and $\omega = ck = 3.139\times10^{15}\unit{rad/s}$.

- One photon has energy $\hbar\omega = 1.0546\times10^{-34}\unit{J\,s}\times3.139\times10^{15}\unit{s^{-1}} = 3.31\times10^{-19}\unit{J} = 2.07\unit{eV}$.
- The vacuum field is

  $$
  \mathcal E_0 = \sqrt{\frac{3.31\times10^{-19}\unit{J}}{8.854\times10^{-12}\unit{F/m}\times1.20\times10^{-8}\unit{m^3}}} = 1.77\unit{V/m}.
  $$

  With one photon the root-mean-square field at an antinode is $\sqrt3\,\mathcal E_0 = 3.06\unit{V/m}$.
- With $n = 10^{10}$ photons the energy above the vacuum is $n\hbar\omega = 3.31\unit{nJ}$ and the root-mean-square field is $\mathcal E_0\sqrt{2n + 1} = 2.50\times10^{5}\unit{V/m}$.
- At $T = 300\unit{K}$ the ratio $\hbar\omega/k_\text BT$ is $79.9$, and the mean thermal photon number of the Planck distribution (see [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md)), $1/(e^{\hbar\omega/k_\text BT} - 1)$, is $1.9\times10^{-35}$. An optical mode at room temperature is in its vacuum state unless a source fills it.

**Classical limit.** A classical standing wave $E_\text{max}\sin(kz)\cos(\omega t)$ stores the energy $U = \tfrac14\varepsilon_0E_\text{max}^2V$, and its field squared, averaged over time, is $\tfrac12E_\text{max}^2 = 2U/(\varepsilon_0V)$ at an antinode. For $U = n\hbar\omega$ this is $2n\,\mathcal E_0^2$, which agrees with the quantum result $(2n + 1)\,\mathcal E_0^2$ when $n \gg 1$: here both give $2.50\times10^{5}\unit{V/m}$.

**Energy of the vacuum.** The electric energy of the vacuum is $\tfrac12\varepsilon_0\mathcal E_0^2\cdot\tfrac V2 = \tfrac14\hbar\omega$. The magnetic field contributes the same, and the sum is the zero-point energy $\tfrac12\hbar\omega$, as it must be.

**Dimensions.** $\hbar\omega$ is an energy, and $\varepsilon_0E^2$ is an energy per volume, so $\sqrt{\hbar\omega/(\varepsilon_0V)}$ is an electric field. The amplitude $q$ has the dimension $[M]^{1/2}[L]$, which makes $\tfrac12\omega^2q^2$ an energy.

## Common mistakes and limits

- **A photon is not a localized particle.** A photon of this cavity is spread over the whole mode. It has a definite energy but no position, and there is no wave function $\psi(\vec r)$ for a photon in the sense there is for an electron.
- **A number state is not a classical wave.** In $|n\rangle$ the mean field is zero at all times, however large $n$ is: the energy is sharp and the phase of the oscillation is completely undefined. A wave with a definite amplitude and phase, like that of a laser, is a superposition of many number states.
- **The factor in $\mathcal E_0$ depends on the mode shape.** A standing wave has $\sqrt{\hbar\omega/\varepsilon_0V}$, a running wave $\sqrt{\hbar\omega/2\varepsilon_0V}$, because $\sin^2$ averages to $\tfrac12$ and $|e^{i\vec k\cdot\vec r}|^2$ does not. The volume $V$ is physical for a real cavity. For free space it is a device: results must not depend on it once the sum over modes is done.
- **The zero-point energies add up to infinity.** The sum of $\tfrac12\hbar\omega_k$ over all modes diverges. It is a constant, so it cancels from every energy difference, but its change when the boundaries move is finite and measurable: it gives the Casimir force between two conducting plates.
- **Limits of the model.** The mirrors were perfect and space was empty. Real mirrors leak, so a photon stays in the mode for a finite time, and matter inside the cavity couples the modes to atoms and to each other.

## Connections

The same construction for a field with a mass is on the page [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md); the electromagnetic field differs by being massless ($\omega = c|\vec k|$) and by having two polarizations. The modes themselves are the [normal modes](../../mechanics/oscillations/normal-modes.md) of the classical field. Historically, Born, Heisenberg and Jordan (1925) first read a mode of energy $n\hbar\omega$ as a state of $n$ photons, and Dirac (1927) quantized the field itself and derived from it the emission and absorption of light by atoms.

Later pages of this section start here. The page on Fock states studies the states $|n\rangle$ and their photon statistics. Coherent states are the superpositions of number states that behave like classical waves, and squeezed states redistribute the vacuum fluctuations between the two quadratures $q$ and $p$. The vacuum fluctuations have measurable consequences for atoms, such as spontaneous emission and the [Lamb shift](../../atomic-molecular-optical-physics/one-electron-atoms/lamb-shift.md).
