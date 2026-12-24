---
id: condensed-matter-physics/optical-and-dielectric-properties/polaritons
title: Polaritons
summary: Hybrid modes from strong coupling of light with material excitations such as phonons or excitons.
prerequisites:
  - condensed-matter-physics/optical-and-dielectric-properties/dielectric-function
  - condensed-matter-physics/lattice-dynamics/phonons
tags: [condensed-matter, light-matter-coupling, phonons, quasiparticles, avoided-crossing]
aliases: [polaritoni, polaritone]
references:
  - title: "Polariton"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Polariton
    license: CC-BY-SA-4.0
    note: "Checked the work of Tolpygo (1950) and Huang (1951), the origin of the name with Hopfield, the avoided crossing and the list of types."
  - title: "Dispersion models describing coupled systems in doped crystals. II."
    author: D. Franta, B. Hroncová, M. Muresan, S. Zollner
    url: https://arxiv.org/abs/2607.23868
    license: CC-BY-4.0
    note: "TO and LO phonon frequencies of undoped GaAs at 300 K (268.13 and 291.46 per cm)."
  - title: "refractiveindex.info database: gallium arsenide (Franta 2026)"
    author: M. N. Polyanskiy and contributors
    url: https://github.com/polyanskiy/refractiveindex.info-database/blob/main/database/data/main/GaAs/nk/Franta-300K.yml
    license: CC0-1.0
    note: "Values of n and kappa of undoped GaAs used for the reflectivity in the figure, the fitted background and damping, and the static value."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Inside a crystal, light is not the same thing as in vacuum. When its frequency comes close to that of a lattice vibration or of another excitation carrying an electric dipole, light and excitation exchange energy back and forth faster than either loses it. Neither is then an independent wave. The waves that travel through the crystal are mixtures, partly light and partly matter, and their quanta are called **polaritons**.

## The idea in words

Take two pendulums of equal frequency joined by a weak spring. If only one is set swinging, the motion passes to the other and back again. The patterns that keep a steady frequency are the two in which both pendulums swing, in step or opposed, and their frequencies differ. This is the behaviour of [coupled oscillators](../../mechanics/oscillations/coupled-oscillators.md).

Replace one pendulum by a light wave and the other by a vibration of the same wavelength, in which positive and negative ions move against each other. The electric field of the light pushes the ions, and the moving ions radiate. Light has a frequency proportional to its wave number, while the frequency of the vibration hardly depends on it. The two lines should cross. The coupling prevents this: the curves bend away from each other, which is called an **avoided crossing**.

## Precise statement

Fields are written as $e^{\mathrm i(\vec k\cdot\vec r-\omega t)}$, the convention of the [dielectric function](dielectric-function.md) page. Consider an isotropic crystal with one optical [phonon](../lattice-dynamics/phonons.md) that carries a dipole moment. Its **transverse** waves, with the electric field perpendicular to $\vec k$, satisfy

$$
c^2k^2 = \omega^2\,\varepsilon(\omega),\qquad\varepsilon(\omega) = \varepsilon_\infty\,\frac{\omega_\text{LO}^2-\omega^2}{\omega_\text{TO}^2-\omega^2}
$$

when damping is neglected. Here

- $c$ is the speed of light in vacuum;
- $\omega_\text{TO}$ is the frequency of the transverse optical phonon without coupling to light;
- $\omega_\text{LO}$ is that of the longitudinal optical phonon, with $\omega_\text{LO}>\omega_\text{TO}$;
- $\varepsilon_\infty$ is the dielectric function well above the phonon frequencies but well below the electronic transitions.

For each $k$ there are two solutions, the **lower** and the **upper polariton branch**. Between $\omega_\text{TO}$ and $\omega_\text{LO}$ the dielectric function is negative, and no wave propagates.

## Derivation

**The ions.** Let $u$ be the relative displacement of the positive and negative ions of a cell, $m_r$ their reduced mass, $\mathcal N$ the number of cells per unit volume and $Q$ the effective charge, defined so that a displacement $u$ produces the dipole moment $Qu$. We neglect the dependence of the phonon frequency on $k$. In a field $E$,

$$
m_r\ddot u = -m_r\omega_\text{TO}^2u+QE,\qquad P = \mathcal NQu+\varepsilon_0(\varepsilon_\infty-1)E
$$

The second term of the polarization $P$ comes from the electrons, which follow the field almost instantly, and $\varepsilon_0$ is the vacuum permittivity. With $e^{-\mathrm i\omega t}$, the first equation gives $u = (Q/m_r)E/(\omega_\text{TO}^2-\omega^2)$. Using $\varepsilon = 1+P/\varepsilon_0E$,

$$
\varepsilon(\omega) = \varepsilon_\infty+\frac{A}{\omega_\text{TO}^2-\omega^2},\qquad A = \frac{\mathcal NQ^2}{\varepsilon_0m_r}
$$

**The longitudinal frequency.** Without external charges $\nabla\cdot\vec D = 0$. For a wave with $\vec E$ parallel to $\vec k$ this requires $\varepsilon = 0$, as for plasmons. The zero is at $\omega^2 = \omega_\text{TO}^2+A/\varepsilon_\infty$, which we call $\omega_\text{LO}^2$. Putting $A = \varepsilon_\infty(\omega_\text{LO}^2-\omega_\text{TO}^2)$ back gives the form stated above. Physically, the longitudinal wave creates layers of charge whose field adds to the restoring force.

**The Lyddane-Sachs-Teller relation.** At $\omega = 0$ the formula gives the static value

$$
\frac{\varepsilon(0)}{\varepsilon_\infty} = \frac{\omega_\text{LO}^2}{\omega_\text{TO}^2}
$$

**The branches.** Let $\Omega = ck/\sqrt{\varepsilon_\infty}$ be the frequency light would have if the ions were fixed. The condition $c^2k^2 = \omega^2\varepsilon$ becomes

$$
(\omega^2-\Omega^2)(\omega^2-\omega_\text{TO}^2) = \omega^2\,(\omega_\text{LO}^2-\omega_\text{TO}^2)
$$

The left side alone describes two independent waves. The right side is the coupling. This is a quadratic equation in $\omega^2$, with the solutions

$$
\omega_\pm^2 = \tfrac12\left[\omega_\text{LO}^2+\Omega^2\pm\sqrt{(\omega_\text{LO}^2+\Omega^2)^2-4\,\omega_\text{TO}^2\Omega^2}\right]
$$

**The splitting.** From the sum and product of the roots, $(\omega_+-\omega_-)^2 = \omega_\text{LO}^2+\Omega^2-2\,\omega_\text{TO}\Omega$. At the crossing point $\Omega = \omega_\text{TO}$,

$$
\omega_+-\omega_- = \sqrt{\omega_\text{LO}^2-\omega_\text{TO}^2}
$$

![Left: calculated polariton branches of GaAs, solid lower branch and dashed upper branch; the dotted lines are the uncoupled light and phonon, and the arrow marks the splitting of 114 per cm at their crossing. The wave number is in units of its value at the crossing. Right: reflectivity of a GaAs crystal at 300 K from measured optical constants, on the same frequency axis. It is high in the shaded band, where no wave propagates](../../../figures/condensed-matter-physics/optical-and-dielectric-properties/gaas-phonon-polaritons.svg)

## Worked example: gallium arsenide

Spectroscopists give frequencies as $\omega/2\pi c$ in $\mathrm{cm^{-1}}$. For gallium arsenide at $300\unit K$ the values are $268.1$ (TO) and $291.5$ (LO), or $33.2$ and $36.1\unit{meV}$. A fit of the damped form of $\varepsilon(\omega)$ to infrared data between $200$ and $360\unit{cm^{-1}}$ gives $\varepsilon_\infty = 10.95$.

- **Static value.** $\varepsilon(0) = 10.95\times(291.5/268.1)^2 = 12.9$. The tabulated data at $25\unit{cm^{-1}}$, well outside the fitted range, also give $12.9$.
- **Splitting.** $\sqrt{291.5^2-268.1^2} = 114\unit{cm^{-1}}$, or $14\unit{meV}$. The two modes at the crossing lie at $217$ and $331\unit{cm^{-1}}$.
- **Where the crossing is.** $k_0 = 2\pi\times268.1\unit{cm^{-1}}\times\sqrt{10.95} = 5.6\times10^5\unit{m^{-1}}$. The Brillouin zone has a size of about $2\pi/0.565\unit{nm} = 1.1\times10^{10}\unit{m^{-1}}$, twenty thousand times more. This is why the change of the phonon frequency with $k$ could be neglected.
- **Strong coupling.** In the fit the damping rate of the transverse phonon is $2.5\unit{cm^{-1}}$. The splitting is $46$ times larger, so energy passes between field and ions many times before it is lost.

**Reflectivity.** A crystal reflects strongly between the two phonon frequencies, up to $92\,\%$, because no wave can travel inside. This is the **reststrahlen band**. At $294\unit{cm^{-1}}$, just above $\omega_\text{LO}$, $\varepsilon$ is close to $1$ and the reflectivity falls to $1\,\%$.

## How much is light?

Near the crossing, set $\omega+\Omega\approx\omega+\omega_\text{TO}\approx2\omega$ in the equation for the branches. It reduces to

$$
(\omega-\Omega)(\omega-\omega_\text{TO}) = g^2,\qquad g = \tfrac12\sqrt{\omega_\text{LO}^2-\omega_\text{TO}^2}
$$

These are the eigenvalues of the matrix with diagonal elements $\Omega$, $\omega_\text{TO}$ and off-diagonal element $g$. With the difference $\delta = \Omega-\omega_\text{TO}$, the squared components of its eigenvectors give the light fraction of the lower branch:

$$
w_\text{light} = \frac12\left(1-\frac{\delta}{\sqrt{\delta^2+4g^2}}\right)
$$

At the crossing the lower polariton is half light and half phonon. At $\Omega = 2\omega_\text{TO}$, or $k = 2k_0$, the formula gives $4\,\%$ light: the lower branch has become an ordinary phonon. This approximation requires $g$ and $\delta$ to be small compared with $\omega_\text{TO}$, so far from the crossing it is only a guide. In quantum theory the same mixing defines the operators that create one polariton. For few excitations, polaritons behave as bosons.

## Other polaritons

The same equations describe any excitation with a dipole moment. An exciton, a bound electron-hole pair in a semiconductor, takes the place of the phonon in an **exciton polariton**, usually near the energy of the gap. Because an exciton can move, its energy depends on $k$, and the lower branch keeps rising instead of becoming flat.

If the crystal is placed between two mirrors a few half-wavelengths apart, the light has a fixed wave number across the gap. Its energy then depends on the sideways wave number like that of a particle of mass $\hbar\omega\,\varepsilon/c^2$. For $\hbar\omega = 1.5\unit{eV}$ and $\varepsilon = 12.9$ this is $4\times10^{-5}$ electron masses. **Cavity polaritons** inherit this very small mass from their light part and the ability to collide from their exciton part.

## Checks

**Small $k$.** The lower branch tends to $\omega = ck/\sqrt{\varepsilon(0)}$: slow light, with ions that follow the field. The upper branch starts at $\omega_\text{LO}$. At $k = 0$ there is no difference between transverse and longitudinal waves, so the frequencies must agree.

**Large $k$.** The lower branch tends to $\omega_\text{TO}$, and the upper one to light with ions that are too slow to respond, $\omega = ck/\sqrt{\varepsilon_\infty}$.

**No coupling.** If $Q = 0$, $\omega_\text{LO} = \omega_\text{TO}$ and the lines cross. This is the case of silicon, whose two atoms are equal: its optical phonon has no dipole moment to first order.

**Dimensions.** $\mathcal NQ^2/\varepsilon_0m_r$ has the form of a squared plasma frequency, in $\mathrm{s^{-2}}$. For gallium arsenide the measured splitting corresponds to $Q = 2.2\,e$.

## Common mistakes and limits

- **Calling the polariton a photon that is absorbed and re-emitted.** It is a steady wave. Absorption requires a further process, such as the decay of the phonon part into other phonons.
- **Looking for polaritons across the whole Brillouin zone.** The mixing is strong only at very small $k$. At larger $k$ phonons are phonons.
- **Expecting the longitudinal phonon to join.** Its field is parallel to $\vec k$, so in the bulk of an isotropic crystal it does not mix with light.
- **Confusing the forbidden band with the splitting.** The band has the width $\omega_\text{LO}-\omega_\text{TO} = 23\unit{cm^{-1}}$. The splitting at fixed $k$ is $114\unit{cm^{-1}}$.
- **Ignoring damping.** If the damping rates exceed the splitting, there are no separate branches: the light is simply absorbed. With damping, some field also penetrates in the forbidden band.

## Connections

Kirill Tolpygo in 1950 and, independently, Huang Kun in 1951 found the coupled waves of light and lattice vibrations. The name is due to John Hopfield. The page joins the [dielectric function](dielectric-function.md) with the [phonons](../lattice-dynamics/phonons.md) of a crystal with different ions. *Plasmons* uses the condition $\varepsilon = 0$ for electrons, and *Excitons* describes the other main partner of light. The quantum treatment starts from [field quantization](../../optics/quantum-optics/field-quantization.md).
