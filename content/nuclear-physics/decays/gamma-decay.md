---
id: nuclear-physics/decays/gamma-decay
title: Gamma decay
summary: Electromagnetic de-excitation of a nucleus with emission of photons, subject to multipole selection rules.
prerequisites: [nuclear-physics/nuclear-properties/nuclear-spin]
tags: [nuclear-physics, gamma-decay, multipole-radiation, selection-rules, nuclear-isomer]
aliases: [decadimento gamma, emissione gamma]
references:
  - title: Gamma ray
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gamma_ray
    license: CC-BY-SA-4.0
    note: Checked the discovery by Villard in 1900 and Rutherford's name of 1903, the energy range of gamma rays from radioactive decay, the typical emission time and the existence of long-lived isomers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A nucleus, like an atom, has excited states. After an alpha or a beta decay, or after a nuclear reaction, the nucleus is often left in one of them, and it usually gets rid of the energy by emitting a photon. This is gamma decay. The numbers of protons and neutrons do not change; the nucleus only rearranges itself. Paul Villard discovered the radiation in 1900 while studying radium, and Ernest Rutherford named it in 1903. Gamma rays from radioactive nuclei have energies from about $10\unit{keV}$ to $10\unit{MeV}$, and because they come from sharp levels, their energies identify the nuclide that emitted them.

## The idea in words

Two questions decide what a gamma decay looks like. The first is how much energy the photon has, and energy conservation answers it: the difference between two levels. The second is how long the nucleus waits, and here angular momentum matters most. A photon must carry away at least one unit of angular momentum, and it must account for the change in the [nuclear spin](../nuclear-properties/nuclear-spin.md) and parity.

A nucleus is much smaller than the wavelength of the photon, so it is a poor antenna. It radiates best by swinging its charge back and forth, as an electric dipole. If the spins of the two states demand more angular momentum, it has to use a more complicated pattern of charges or currents, and each step up in complexity makes the emission thousands of times slower or more. Most excited states therefore last about $10^{-12}\unit{s}$ or less, while a few survive for minutes, years or longer. These long-lived states are called *isomers*.

## Precise statement

**Energy.** Let the initial and final states differ in energy by $\Delta E$, and let the final nucleus have mass $M$. A nucleus at rest emits a photon of energy $E_\gamma$ and momentum $E_\gamma/c$, and recoils with the same momentum, so $\Delta E=E_\gamma+E_\gamma^2/(2Mc^2)$. Since $E_\gamma\ll Mc^2$,

$$
E_\gamma\approx\Delta E-\frac{(\Delta E)^2}{2Mc^2}.
$$

**Multipoles.** A photon state of definite angular momentum has a quantum number $L=1,2,3,\dots$ called the *multipole order* ($2^L$-pole: dipole, quadrupole, octupole). For each $L$ there are two types with opposite parity: *electric*, $EL$, radiated by oscillating charges, and *magnetic*, $ML$, radiated by currents and magnetic moments.

**Selection rules.** For a transition from spin and parity $I_i^{\pi_i}$ to $I_f^{\pi_f}$,

$$
|I_i-I_f|\le L\le I_i+I_f,\qquad L\ge1,
$$

$$
\pi_i\pi_f=(-1)^L\ \text{for}\ EL,\qquad \pi_i\pi_f=(-1)^{L+1}\ \text{for}\ ML .
$$

The first line is the rule for adding angular momenta, $\vec I_i=\vec I_f+\vec L$. The second is parity conservation, which holds for the electromagnetic interaction. An electric multipole is a moment such as $\sum e\,z$ or $\sum e\,(3z^2-r^2)$, a polynomial of degree $L$ in the coordinates, which gains the factor $(-1)^L$ when all coordinates change sign. A magnetic moment is built on $\vec r\times\vec v$, which does not change sign for $L=1$; this accounts for the additional factor $-1$.

There is no $L=0$ photon, because electromagnetic waves are transverse and a spherically symmetric transverse field does not exist. A single photon can therefore never connect two states of spin zero.

## How the rate depends on multipole order

**Electric dipole.** A classical dipole of amplitude $d$ oscillating at angular frequency $\omega$ radiates the average power $P=\omega^4d^2/(12\pi\varepsilon_0c^3)$, where $\varepsilon_0$ is the vacuum permittivity. In quantum mechanics the amplitude $d$ corresponds to $2|\vec d_{fi}|$, twice the matrix element of the dipole operator between the two states. The $2$ appears because $\cos\omega t$ is the sum of two exponentials with weight one half. Dividing the power by the energy $\hbar\omega$ of one photon gives the number of photons per second:

$$
\lambda(E1)=\frac{\omega^3|\vec d_{fi}|^2}{3\pi\varepsilon_0\hbar c^3}.
$$

The full quantum calculation gives the same formula.

**Size of the matrix element.** Suppose one proton moves from a state with one unit of orbital angular momentum to a state with none, and take both radial wave functions constant inside the nuclear radius $R$ and zero outside. The average of $r$ is then $\int_0^Rr^3\,\dd r\big/\int_0^Rr^2\,\dd r=\frac34R$, and the angular integral of $\cos\theta$ between the two states is $1/\sqrt3$. So $|\vec d_{fi}|^2=\frac3{16}e^2R^2$, with $e$ the elementary charge. Writing $k=\omega/c=E_\gamma/(\hbar c)$ and $\alpha=e^2/(4\pi\varepsilon_0\hbar c)\approx1/137$,

$$
\lambda(E1)\approx\frac{\alpha}{4}\,\frac cR\,(kR)^3 .
$$

**Higher multipoles.** The photon field varies across the nucleus as $e^{i\vec k\cdot\vec r}=1+i\vec k\cdot\vec r+\dots$. Each further power of $\vec k\cdot\vec r$ allows one more unit of $L$ and multiplies the amplitude by roughly $kR$, hence the rate by $(kR)^2$. The complete result of the same one-proton model is the *Weisskopf estimate*:

$$
\lambda(EL)\approx\frac{2(L+1)}{L\,[(2L+1)!!]^2}\left(\frac3{L+3}\right)^2\alpha\,\frac cR\,(kR)^{2L+1},
$$

with $(2L+1)!!=1\cdot3\cdot5\cdots(2L+1)$. For $L=1$ it reduces to the expression above. For magnetic radiation the conventional estimate is $\lambda(ML)\approx10\,[\hbar/(m_pcR)]^2\,\lambda(EL)$, where $m_p$ is the proton mass; the bracket is the ratio of a magnetic to an electric moment.

![Left: cobalt-60 feeds the 4⁺ level of nickel-60, which decays in two E2 steps through the 2⁺ level. Right: single-particle half-lives for mass number 100 against photon energy, electric multipoles solid and magnetic dashed. The circle is the 1.333 MeV level of nickel-60, the square the isomer of barium-137](../../../figures/nuclear-physics/decays/gamma-cascade-and-weisskopf-estimates.svg)

**Numbers.** For $A=100$ the radius is $R=1.2A^{1/3}\unit{fm}=5.57\unit{fm}$. At $E_\gamma=1\unit{MeV}$, $kR=5.57/197.3=0.0282$ and $(kR)^2=8\times10^{-4}$. The half-lives $\ln2/\lambda$ are $3.1\times10^{-16}\unit{s}$ for $E1$, $2.2\times10^{-14}\unit{s}$ for $M1$, $2.1\times10^{-11}\unit{s}$ for $E2$, $2.0\times10^{-6}\unit{s}$ for $E3$ and $0.30\unit{s}$ for $E4$. The lowest allowed $L$ therefore nearly always wins. The exception is a mixture of $M1$ and $E2$, which obey the same parity rule: collective motion of many protons can make $E2$ strong enough to compete.

## Worked examples

**Cobalt-60.** Its beta decay, with a half-life of $5.27$ years, almost always leaves nickel-60 in a $4^+$ level at $2.506\unit{MeV}$. Below it are a $2^+$ level at $1.333\unit{MeV}$ and the $0^+$ ground state.

- $4^+\to2^+$: $L$ from $2$ to $6$, no change of parity, so $E2$, $M3$, $E4$ and so on. $E2$ dominates, and the photon has $1.173\unit{MeV}$.
- $2^+\to0^+$: only $L=2$ is possible. The transition is pure $E2$, with $1.333\unit{MeV}$.
- $4^+\to0^+$ directly: only $E4$. The estimate gives a rate more than $10^7$ times smaller than for the first step. The nucleus emits two photons in cascade rather than one of $2.506\unit{MeV}$.

For $2^+\to0^+$ the estimate with $A=60$ is $9.7\times10^{-12}\unit{s}$. The measured half-life is about $0.7\times10^{-12}\unit{s}$, some $13$ times shorter. The excess means that several protons move together, one of the signs of collective motion in nuclei.

**An isomer.** Caesium-137 decays mostly to an excited state of barium-137 at $0.662\unit{MeV}$ with $I^\pi=\frac{11}2^-$. The ground state is $\frac32^+$. Then $L\ge4$, and the parity changes. $E4$ would need equal parities, so the lowest allowed multipole is $M4$. The estimate for $A=137$ is $460\unit{s}$; the measured half-life is $2.55$ minutes, or $153\unit{s}$. An $E1$ photon of the same energy would leave in about $10^{-15}\unit{s}$. The $0.662\unit{MeV}$ gamma ray attributed to "caesium-137" is in fact emitted by barium.

## Checks

- **Dimensions.** $\omega^3d^2/(\varepsilon_0\hbar c^3)$: $d^2/\varepsilon_0$ is an energy times a volume, dividing by $\hbar$ gives a volume per second, and $(\omega/c)^3$ is an inverse volume. What remains is $\mathrm{s^{-1}}$.
- **Recoil.** For the $1.333\unit{MeV}$ photon and nickel-60, $E_\gamma^2/(2Mc^2)=16\unit{eV}$, a hundred-thousandth of the photon energy. Yet the natural width of the level, $\hbar/\tau$ with $\tau$ the mean lifetime, is only about $0.6\unit{meV}$. The recoil shift is thus far larger than the width, and a free nucleus at rest cannot reabsorb the photon of another.
- **Long wavelength.** As $kR\to0$ every rate goes to zero, and the higher multipoles vanish fastest.

## Common mistakes

- **Allowing $0^+\to0^+$ with one photon.** The energy leaves in other ways, for example with an atomic electron or, above $1.022\unit{MeV}$, as an electron-positron pair.
- **Giving electric and magnetic multipoles the same parity.** For equal $L$ they are opposite.
- **Treating the Weisskopf formula as a prediction.** It is a yardstick. Real rates may differ by powers of ten, and the ratio to the estimate is what carries information about structure.
- **Forgetting internal conversion.** The nucleus can also transfer its energy directly to an atomic electron. This adds to the decay rate, most of all for low energies, high $L$ and large $Z$.
- **Calling gamma decay a change of element.** $Z$ and $A$ are unchanged.

## Connections

The selection rules use the spins and parities explained in [nuclear spin](../nuclear-properties/nuclear-spin.md). An isomer decays by the [radioactive decay law](radioactive-decay-law.md) with its own half-life. *Internal conversion* treats the competing process, and the enhanced $E2$ rates lead to the *collective model* and *deformed nuclei*. What happens to the photons afterwards is described in [photon attenuation](../radiation-matter-interaction/photon-attenuation.md).
