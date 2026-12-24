---
id: nuclear-physics/nuclear-force/nucleon-nucleon-scattering
title: Nucleon-nucleon scattering
summary: Low-energy scattering of two nucleons described by phase shifts, scattering lengths and effective range.
prerequisites: [nuclear-physics/nuclear-force/deuteron]
tags: [nuclear-physics, scattering, scattering-length, effective-range, nuclear-force]
aliases: [diffusione nucleone-nucleone, scattering nucleone-nucleone]
references:
  - title: Nuclear force
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_force
    license: CC-BY-SA-4.0
    note: Checked the use of phase shifts to summarize scattering data, the spin dependence, and the repulsion below about 0.7 fm.
  - title: Deuterium
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Deuterium
    license: CC-BY-SA-4.0
    note: Checked that the spin-singlet neutron-proton state is unbound, a virtual state at about 60 keV.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [deuteron](deuteron.md) is a single bound state, and it tests the nuclear force at one energy and for one arrangement of spins. To learn more, one sends nucleons against nucleons. A beam of protons or neutrons on a proton target can be studied at any energy and with chosen spin directions. The remarkable result at low energy is how little of the force can be seen: two lengths for each spin state are enough to describe all the data.

## The idea in words

A slow nucleon has a long wavelength. At a laboratory energy of $1\unit{MeV}$ the relative motion of a neutron and a proton has a wavelength of $57\unit{fm}$, while the force acts over about $2\unit{fm}$. Such a wave cannot resolve the shape of the potential, just as visible light cannot resolve an atom. It only responds to the overall effect of the force: how far the wave outside has been displaced.

That displacement, at zero energy, is measured by the **scattering length**. The first correction, as the energy rises, is measured by the **effective range**, a length close to the real extent of the force. Two potentials with very different shapes but with the same two lengths give the same low-energy scattering.

## Precise statement

Work in the centre-of-mass frame. For a projectile of laboratory kinetic energy $T$ hitting a nucleon at rest, the energy of relative motion is $E\approx T/2$, because the masses are almost equal. The wave number is

$$
k=\frac{\sqrt{2\mu E}}{\hbar},\qquad \frac{\hbar^2}{2\mu}=41.47\unit{MeV\,fm^2},
$$

with $\mu$ the reduced mass of neutron and proton.

**Only the S wave matters.** A particle with orbital angular momentum $\ell\hbar$ and momentum $\hbar k$ passes at a distance of about $\ell/k$. If this exceeds the range $R$ of the force, nothing happens. For $R\approx2\unit{fm}$, $kR=1$ is reached at $T\approx21\unit{MeV}$, and well below that energy only $\ell=0$ is affected.

**Phase shift.** For $\ell=0$ write the radial wave function as $u(r)/r$. Without a force $u=\sin kr$. With a force, and beyond its range,

$$
u(r)\propto\sin(kr+\delta),
$$

where the angle $\delta(k)$ is the **phase shift**. The scattered wave is isotropic and the cross section, an area, is

$$
\sigma=\frac{4\pi}{k^2}\sin^2\delta=\frac{4\pi}{k^2+(k\cot\delta)^2} .
$$

The second form uses $\sin^2\delta=1/(1+\cot^2\delta)$.

**Effective-range expansion.** At low energy

$$
k\cot\delta=-\frac1a+\frac12r_ek^2+\dots
$$

with $a$ the scattering length and $r_e$ the effective range. With this sign convention a hard sphere of radius $R$ has $a=R$. As $k\to0$, $\sigma\to4\pi a^2$.

**Spin.** Total spin $S=1$ (triplet, subscript $t$) and $S=0$ (singlet, subscript $s$) feel different forces and have separate parameters. With unpolarized particles three of the four spin states are triplet, so

$$
\sigma=\tfrac34\,\sigma_t+\tfrac14\,\sigma_s .
$$

## Derivation of the expansion

Let $u_k$ be the exact S-wave function at wave number $k$ and $u_0$ the one at zero energy. With $U=2\mu V/\hbar^2$ they satisfy $u_k''=(U-k^2)u_k$ and $u_0''=Uu_0$. Both vanish at $r=0$. Let $v_k$ and $v_0$ be the functions without potential that they join outside the range, normalized to $1$ at $r=0$:

$$
v_k=\frac{\sin(kr+\delta)}{\sin\delta},\qquad v_0=1-\frac ra .
$$

The second is a straight line, since $v_0''=0$, and it is the limit of the first when $k\cot\delta\to-1/a$. It crosses zero at $r=a$, which is the geometric meaning of the scattering length.

Multiply the equations crosswise and subtract. The potential cancels:

$$
\frac{\dd}{\dd r}\left(u_ku_0'-u_k'u_0\right)=k^2u_ku_0,\qquad
\frac{\dd}{\dd r}\left(v_kv_0'-v_k'v_0\right)=k^2v_kv_0 .
$$

Subtract the first from the second and integrate from $0$ to a point beyond the force. There $u=v$ and the upper limit gives nothing. At $r=0$ the $u$ terms vanish, while $v_k(0)=v_0(0)=1$, $v_0'(0)=-1/a$ and $v_k'(0)=k\cot\delta$. Therefore

$$
k\cot\delta+\frac1a=k^2\int_0^\infty\left(v_kv_0-u_ku_0\right)\dd r .
$$

This is exact. The integrand differs from zero only inside the range, where the kinetic energy at infinity is negligible compared with the potential. There $v_k\approx v_0$ and $u_k\approx u_0$, and the expansion follows with

$$
r_e=2\int_0^\infty\left(v_0^2-u_0^2\right)\dd r .
$$

**Link with the deuteron.** The derivation also holds for the bound state. Its outer function is $v=e^{-\gamma r}$, so $v'(0)=-\gamma$ replaces $k\cot\delta$, and its energy is negative, so $k^2$ becomes $-\gamma^2$. The result is

$$
\frac1{a_t}=\gamma-\frac12r_{e,t}\gamma^2 .
$$

## Worked example: neutron on proton

The measured neutron-proton values are

| Spin state | $a$ | $r_e$ |
|---|---|---|
| Triplet, $S=1$ | $+5.42\unit{fm}$ | $1.75\unit{fm}$ |
| Singlet, $S=0$ | $-23.74\unit{fm}$ | $2.77\unit{fm}$ |

**Zero energy.** The cross sections are $4\pi a_t^2=369\unit{fm^2}=3.69\unit{b}$ and $4\pi a_s^2=70.8\unit{b}$. The weighted average is

$$
\sigma=\tfrac34(3.69)+\tfrac14(70.8)=20.5\unit{b},
$$

the value observed for slow neutrons on free protons. The triplet alone, fixed by the deuteron, gives less than a fifth of it. The large cross section is thus evidence that the singlet force is different.

**At $T=1\unit{MeV}$.** Here $E=0.50\unit{MeV}$ and $k=0.1098\unit{fm^{-1}}$. For the triplet, $k\cot\delta_t=-0.1845+0.0106=-0.1740\unit{fm^{-1}}$. The cotangent is negative, so $\delta_t=147.8°$ and $\sigma_t=2.97\unit{b}$. For the singlet, $k\cot\delta_s=0.0421+0.0167=0.0588\unit{fm^{-1}}$, so $\delta_s=61.8°$ and $\sigma_s=8.10\unit{b}$. The average is $4.25\unit{b}$. The singlet has fallen by almost a factor of nine.

**From the deuteron.** With $\gamma=0.2316\unit{fm^{-1}}$ and $a_t=5.42\unit{fm}$, the link above gives $r_{e,t}=(2/\gamma)(1-1/\gamma a_t)=1.76\unit{fm}$, in agreement with the table.

![Left: neutron-proton cross section against laboratory energy on logarithmic axes. The unpolarized value, 20.5 b at low energy, lies between the singlet, 70.8 b, and the triplet, 3.7 b. Right: waves at zero energy. The outer straight line crosses the axis at the scattering length, plus 5.4 fm for the triplet and minus 23.7 fm for the singlet](../../../figures/nuclear-physics/nuclear-force/np-cross-section-and-scattering-lengths.svg)

## What the signs mean

In the triplet well the wave has turned over inside the range and comes out falling, so the line meets the axis at a positive $r$. This happens when there is a weakly bound state. In the singlet the wave has almost, but not quite, turned over. It comes out still rising slowly, and the line continued backwards meets the axis at a large negative $r$. A square well of radius $2.65\unit{fm}$ that reproduces the singlet has depth $13.4\unit{MeV}$, 92% of the $14.6\unit{MeV}$ needed to bind.

The near miss is called a **virtual state**. Using the bound-state relation with $a_s$ and $r_{e,s}$ gives $\gamma=-0.040\unit{fm^{-1}}$. The negative sign means a growing exponential, not an acceptable bound state. Its energy scale is $\hbar^2\gamma^2/2\mu=0.066\unit{MeV}$, very small on the nuclear scale.

A total cross section contains $a^2$ and cannot give the sign. Interference can. When very slow neutrons scatter from many protons in phase, the amplitudes of the spin states add, in the combination $\frac34a_t+\frac14a_s$. Four times this is $3\times5.42-23.74=-7.48\unit{fm}$, a strong cancellation, which is observed. With $a_s=+23.74\unit{fm}$ it would be $+40\unit{fm}$.

## Protons, neutrons and higher energies

Two protons or two neutrons in an S wave can only be singlets, because of the exclusion principle. For protons the Coulomb force interferes with the nuclear one, and its effect must be removed by calculation. Two free neutrons cannot be made into a beam and a target, so their scattering length is inferred from reactions that leave two slow neutrons. The results are about $-17.3\unit{fm}$ for two protons and $-18.9\unit{fm}$ for two neutrons, each with an uncertainty of about $0.4\unit{fm}$. Both are close to one another, and of the same kind as the neutron-proton value.

At higher energies more partial waves enter, and polarization experiments are needed to separate them. The singlet S-wave phase shift decreases and becomes negative at a laboratory energy near $250\unit{MeV}$. A negative phase shift is the sign of repulsion: fast nucleons, which probe shorter distances, meet a repulsive core at separations below roughly $0.5$ to $0.7\unit{fm}$.

## Checks

- **Dimensions.** $k\cot\delta$, $1/a$ and $r_ek^2$ are all inverse lengths.
- **Maximum cross section.** If $1/a\to0$, then $\sigma\to4\pi/k^2$ when $k r_e\ll1$, the largest value the S wave allows. The singlet, with its large $|a|$, comes close: at $T=1\unit{MeV}$ it reaches $\sin^2\delta_s=78\%$ of it.
- **Weak binding.** If $\gamma r_e\ll1$, then $a\approx1/\gamma$. For the deuteron this would give $4.32\unit{fm}$, 20% below $a_t$: the finite range is a visible correction.

## Common mistakes

- **Reading a negative $a$ as repulsion.** Both nucleon-nucleon scattering lengths come from attractive forces. A repulsive one has $a>0$, and so does an attractive one with a weakly bound state.
- **Taking $|a|$ as the size of the nucleon or the range of the force.** The singlet length is about ten times the range, because of the virtual state.
- **Mixing the frames.** $T=1\unit{MeV}$ in the laboratory is only $0.5\unit{MeV}$ of relative motion.
- **Using the 20.5 b for hydrogen in molecules at any energy.** That value holds for free protons. Neutrons of thermal energy see the proton bound in its molecule, and the cross section is larger.

## Connections

The general theory of $\delta$ for every $\ell$ is on the page on *phase shifts*, where the well of the [deuteron](deuteron.md) is used at $10\unit{MeV}$. The near equality of the three singlet forces is the starting point of *isospin in nuclei*. The *Yukawa potential* explains the range of the force through the mass of the pion.
