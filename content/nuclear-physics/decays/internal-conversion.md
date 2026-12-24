---
id: nuclear-physics/decays/internal-conversion
title: Internal conversion
summary: Transfer of nuclear excitation energy directly to an atomic electron, competing with gamma emission.
prerequisites: [nuclear-physics/decays/gamma-decay]
tags: [nuclear-physics, internal-conversion, conversion-electrons, nuclear-isomer, multipole-radiation]
aliases: [conversione interna]
references:
  - title: Tuned electron-nucleus resonance as a tool of producing the 229mTh isomer
    author: F. F. Karpeshin
    url: https://arxiv.org/abs/2403.16924
    license: CC-BY-4.0
    note: Checked the energy, the conversion coefficient near 10^9 and the lifetime of about 10 microseconds of the thorium-229 isomer in neutral atoms.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An excited nucleus does not have to emit a photon to get rid of its energy. It is surrounded by electrons, and it can hand the energy to one of them, which then leaves the atom. This process is called **internal conversion**. It competes with [gamma decay](gamma-decay.md) in every excited nucleus that has its electrons. For high energies and light atoms it is a small correction. For low energies, heavy atoms or large changes of spin it can be faster than photon emission by factors of a thousand or more, and it is the way in which some isomers decay almost exclusively.

## The idea in words

The electrons closest to the nucleus, those of the K shell, have a wave function that is largest at the nucleus itself. When the nuclear charges rearrange, the electric field around them changes, and the electron feels this change directly, as it feels the constant attraction of the total charge. If the nucleus loses the energy $E$, the electron can take it.

The description "the nucleus emits a gamma ray, which then knocks out an electron" is wrong. It would be a *photoelectric effect* in the same atom, a two-step process with a tiny probability. In internal conversion no real photon appears at any moment. The most direct proof is that conversion also happens where the emission of a single photon is strictly forbidden, between two nuclear states of spin zero.

What comes out is easy to recognize. The electrons of *beta decay* have a continuous spectrum, because a neutrino shares the energy. Conversion electrons have no such partner and form sharp lines.

## Precise statement

**Energy.** Let $E$ be the energy of the nuclear transition and $B_i$ the binding energy of an electron in shell $i=\mathrm K,\mathrm L,\mathrm M,\dots$ of the atom in question. Neglecting the small recoil, the electron leaves with kinetic energy

$$
T_i=E-B_i .
$$

Conversion in shell $i$ is possible only if $E>B_i$.

**Conversion coefficient.** Let $\lambda_\gamma$ be the probability per unit time of photon emission and $\lambda_{e,i}$ that of conversion in shell $i$. Define

$$
\alpha_i=\frac{\lambda_{e,i}}{\lambda_\gamma},\qquad \alpha=\alpha_\mathrm K+\alpha_\mathrm L+\alpha_\mathrm M+\dots
$$

These are pure numbers. They may exceed $1$; $\alpha$ is a ratio of electrons to photons, not a fraction. The total rate is

$$
\lambda=\lambda_\gamma+\sum_i\lambda_{e,i}=\lambda_\gamma(1+\alpha),
$$

so a fraction $1/(1+\alpha)$ of the decays gives a photon and $\alpha/(1+\alpha)$ an electron. To avoid confusion, the fine-structure constant is written $\alpha_\text{em}\approx1/137$ on this page.

## Derivation of the K coefficient

We treat an electric transition of multipole order $L$, with a non-relativistic electron.

**The interaction.** Outside the nucleus, the changing part of its electric potential is that of a multipole. The energy of an electron at distance $r$ is, apart from sign,

$$
V=\alpha_\text{em}\hbar c\,\frac{4\pi}{2L+1}\,\frac{q}{r^{L+1}}\,Y_{LM}(\theta,\varphi),
$$

where $q$, in units of $\mathrm m^L$, is the matrix element of the nuclear multipole divided by the elementary charge, and $Y_{LM}$ is a spherical harmonic.

**The electron.** Before the transition it is in the K shell, whose extent is of order $a/Z$. Here $a=\hbar/(m_ec\,\alpha_\text{em})$ is the Bohr radius, $m_e$ the electron mass and $Z$ the atomic number. If the outgoing wave number $k$ satisfies $ka/Z\gg1$, only small distances matter. There the initial wave function has the constant value $\psi(0)$, with $|\psi(0)|^2=Z^3/(\pi a^3)$. We take the final state to be a plane wave, in a box of volume $\Omega$.

**The integral.** Only the part of the plane wave with angular momentum $L$ contributes. It contains the spherical Bessel function $j_L(kr)$, and the radial integral is

$$
\int_0^\infty j_L(kr)\,r^{1-L}\,\dd r=\frac{k^{L-2}}{(2L-1)!!},
$$

because $x^{1-L}j_L(x)$ is minus the derivative of $x^{1-L}j_{L-1}(x)$, which tends to $1/(2L-1)!!$ for $x\to0$. The matrix element is therefore, up to a phase,

$$
V_{fi}=\alpha_\text{em}\hbar c\,\frac{(4\pi)^2q\,\psi(0)\,k^{L-2}}{(2L+1)!!\,\sqrt\Omega}\,Y_{LM}(\vers k).
$$

**The rate.** The golden rule multiplies $|V_{fi}|^2$ by $2\pi/\hbar$ and by the number of final states per unit energy, $\Omega m_ek/(8\pi^3\hbar^2)$ per unit solid angle. The integral of $|Y_{LM}|^2$ over directions is $1$, and there are two K electrons:

$$
\lambda_{e,\mathrm K}=\frac{128\pi\,\alpha_\text{em}^2c^2\,|q|^2Z^3m_e}{[(2L+1)!!]^2\,\hbar\,a^3}\,k^{2L-3}.
$$

**The ratio.** Photon emission by the same multipole has the rate

$$
\lambda_\gamma=\frac{8\pi(L+1)}{L\,[(2L+1)!!]^2}\,\alpha_\text{em}c\,|q|^2\left(\frac E{\hbar c}\right)^{2L+1},
$$

the general form of the estimate given for gamma decay. The unknown $|q|^2$ cancels. Setting $\hbar^2k^2=2m_eE$ (binding neglected) and inserting $a$, we obtain

$$
\alpha_\mathrm K(EL)=\frac L{L+1}\,Z^3\alpha_\text{em}^4\left(\frac{2m_ec^2}E\right)^{L+5/2}.
$$

This is the main point of the subject: **the coefficient does not depend on the structure of the nucleus**, only on $Z$, $E$ and the multipole. Measuring it therefore identifies the multipole, and with it the change of spin and parity. The formula shows the three trends. Conversion grows with $Z^3$, because K electrons are more concentrated at the nucleus. It grows as the energy falls. And it grows with $L$, since photon emission is suppressed by high multipoles far more than the near field is.

## Worked examples

**A test of the formula.** Vanadium-48 ($Z=23$) has an $E2$ transition of $308.2\unit{keV}$. With $2m_ec^2=1022\unit{keV}$,

$$
\alpha_\mathrm K=\tfrac23\times23^3\times2.836\times10^{-9}\times(3.316)^{4.5}=5.1\times10^{-3}.
$$

Full relativistic calculations give $4.7\times10^{-3}$. Agreement this good is limited to a narrow range. At $153\unit{keV}$ in vanadium-49 the formula is $1.8$ times too large, and for the $1.33\unit{MeV}$ transition of nickel-60 it is $9$ times too small, because the electron is relativistic and the formula also omits the magnetic part of the interaction.

**Caesium-137.** Its beta decay feeds the $661.66\unit{keV}$ level of barium-137, which decays by an $M4$ transition. Tables give $\alpha_\mathrm K=0.0915$ and $\alpha=0.112$. A fraction $1/1.112=89.9\%$ of the decays emits the photon, $8.2\%$ a K electron. Since $94.7\%$ of caesium decays pass through this level, $100$ of them give $85$ photons and $7.8$ K electrons. With $B_\mathrm K=37.44\unit{keV}$, the binding energy in *barium*, $T_\mathrm K=624.2\unit{keV}$. The L electrons have about $656\unit{keV}$.

![Left: calculated electron spectrum of caesium-137 per 100 decays. The continuous spectrum of the main beta branch ends at 514 keV; beyond it stand the conversion lines, K at 624 keV and the smaller group L, M near 656 keV, drawn with a width of 12 keV. Right: K coefficient divided by the cube of Z against energy. Lines are the formula for E1, E2 and E3; circles and squares are tabulated E2 values for light and heavy atoms](../../../figures/nuclear-physics/decays/conversion-lines-and-coefficients.svg)

**Erbium-166.** The first excited state, at $80.6\unit{keV}$, decays by $E2$. Its transition strength can be measured without waiting for the decay, by exciting the nucleus with the electric field of passing alpha particles. From that strength, photon emission alone would give a mean lifetime of $20.6\unit{ns}$. The lifetime measured directly is $2.67\unit{ns}$, shorter by a factor of $7.7$. The tabulated $\alpha=6.78$ predicts almost the same factor, $1+\alpha=7.78$. Seven decays out of eight produce an electron.

## After the electron has left

The atom is left with a hole in an inner shell. An outer electron falls into it, and the energy is released as a characteristic *X-ray* or by the ejection of another, less energetic electron, the *Auger effect*. Barium-137 therefore also emits X-rays of about $32\unit{keV}$.

If the initial and final nuclear states both have $I^\pi=0^+$, the transition is called $E0$. The multipole potential outside the nucleus vanishes, but an electron inside the nuclear volume feels the change in the charge radius. The $691\unit{keV}$ state of germanium-72 decays in this way. Above $2m_ec^2=1.022\unit{MeV}$, the creation of an electron-positron pair is also possible.

## Checks

- **Dimensions.** In $\lambda_{e,\mathrm K}$, $|q|^2k^{2L-3}/a^3$ has units $\mathrm{m^{2L}\,m^{3-2L}\,m^{-3}}=1$. What remains, $m_ec^2/\hbar$, is $\mathrm{s^{-1}}$.
- **No electrons.** A fully ionized atom has $\alpha=0$ and lives longer. For bare barium-137 the half-life of $153\unit{s}$ would become $153\times1.112=170\unit{s}$.
- **Extreme case.** The isomer of thorium-229 lies only $8.36\unit{eV}$ above the ground state, which is enough to remove the outermost electron of the neutral atom. There the calculated $\alpha$ is near $10^9$, and the lifetime is about $10\unit{\mu s}$. In a transparent crystal, where every electron is bound more tightly than that, conversion is impossible and the isomer emits a photon, with a half-life measured in magnesium fluoride of about eleven minutes. That is some $10^8$ times longer.

## Common mistakes and limits

- **Treating it as a photoelectric effect.** See above: no photon is emitted.
- **Subtracting the wrong binding energy.** Use the atom in which the transition takes place, which after a beta decay is the daughter.
- **Calling conversion electrons beta particles.** They were already in the atom, no neutrino accompanies them, and neither $Z$ nor $A$ changes.
- **Thinking that conversion takes photons away.** It adds a second channel. $\lambda_\gamma$ stays the same and the lifetime becomes shorter.
- **Using the formula for precise work.** It requires $B_\mathrm K\ll E\ll m_ec^2$, and magnetic transitions follow a different law. Practical values come from tables computed with relativistic wave functions, and the best measurements agree with them at the level of about one percent.

## Connections

The multipoles and their selection rules are those of [gamma decay](gamma-decay.md), and lifetimes follow the [radioactive decay law](radioactive-decay-law.md) with the total $\lambda$. Conversion is strongest in the low-energy transitions of *Deformed nuclei*, such as erbium-166. The photons that do escape are absorbed as described in [photon attenuation](../radiation-matter-interaction/photon-attenuation.md).
