---
id: particle-physics/weak-interactions/fermi-theory
title: Fermi theory
summary: Four-fermion contact interaction describing beta decay and muon decay at low energy.
prerequisites: [particle-physics/overview/particle-decays]
tags: [particle-physics, weak-interaction, beta-decay, muon-decay, effective-theory]
aliases: [teoria di Fermi, interazione di Fermi, teoria di Fermi del decadimento beta]
references:
  - title: "Fermi's interaction"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fermi%27s_interaction
    license: CC-BY-SA-4.0
    note: Checked the 1933-1934 publications, the vector form of the original coupling, the V-A form of 1958, the growth of cross sections with energy and the use of the muon lifetime.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A free neutron turns into a proton, an electron and an antineutrino after about a quarter of an hour. A muon turns into an electron and two neutrinos in two millionths of a second. Fermi's theory explains both with one interaction of one strength. Enrico Fermi proposed it in 1933 for beta decay, and published full accounts in Italian and German in 1934. It is still the everyday tool for weak processes at low energy, and it is also the standard example of an **effective theory**: a description that is accurate below a certain energy and announces its own failure above it.

## The idea in words

Electrons do not sit inside a nucleus waiting to get out. Fermi took as his model the emission of light: an atom does not contain the photon it emits, the photon is created in the transition. In the same way, he supposed, the electron and the neutrino are *created* at the moment when a neutron becomes a proton.

The simplest possible interaction does everything at one point of space. A neutron disappears, and a proton, an electron and an antineutrino appear, all in the same place. Four spin-$\tfrac12$ particles (fermions) meet at a point, hence the name **four-fermion contact interaction**. One constant sets how often it happens.

We know today that the interaction is not really at a point. It is carried by the $W$ boson, whose mass is about 86 times that of the proton. The range is about $1/M_W\approx2.5\times10^{-3}\unit{fm}$. A nucleus that releases a few MeV cannot resolve such a distance, just as a satellite picture cannot show the thickness of a wall.

## Precise statement

We use $\hbar=c=1$. Let $\psi_n,\psi_p,\psi_e,\psi_\nu$ be the quantum fields of the particles; $\psi$ removes a particle and $\bar\psi$ creates one. Fermi's interaction energy density multiplies two **currents**, each of which turns one particle into another:

$$
\mathcal H=G\left(\bar\psi_p\,\gamma^\mu\,\psi_n\right)\left(\bar\psi_e\,\gamma_\mu\,\psi_\nu\right)+\text{h.c.}
$$

Here $\gamma^\mu$ are the $4\times4$ Dirac matrices, a repeated index $\mu$ is summed, and "h.c." is the Hermitian conjugate, which describes the inverse processes. The form is copied from electromagnetism, where a vector current meets a vector field. Since 1958 the accepted form replaces $\gamma^\mu$ by $\gamma^\mu(1-\gamma^5)$ for leptons, which makes the interaction violate parity, and writes $G=G_F/\sqrt2$. The **Fermi constant** is

$$
G_F=1.16638\times10^{-5}\unit{GeV^{-2}} .
$$

An energy density has dimension (energy)$^4$ and a fermion field (energy)$^{3/2}$, so four fields give (energy)$^6$ and the constant must be an inverse energy squared. This simple count controls everything that follows.

## Beta decay from the golden rule

Take a nucleus (or a single neutron) much heavier than the energy released, $\Delta$, which is the mass difference between the initial and the final nucleus. The recoil energy is negligible, so the electron energy $E$ and the neutrino energy $E_\nu$ satisfy $E+E_\nu=\Delta$. The recoiling nucleus takes up whatever momentum is needed, so the electron and neutrino directions are independent.

For a contact interaction and leptons with wavelengths much longer than the nucleus, the lepton waves are constant over it. The matrix element is then a constant, $G_\beta\,|M|/V$, where $V$ is the normalization volume, $G_\beta$ is the strength and $|M|^2$ is a dimensionless number of order 1 that depends on the spins and the nuclear states. The number of states of the electron with momentum between $p$ and $p+\dd p$ is $V\,4\pi p^2\,\dd p/(2\pi)^3$, and similarly for the neutrino, with $p_\nu=E_\nu$ if its mass is neglected. The golden rule from [particle decays](../overview/particle-decays.md) gives

$$
\frac{\dd\Gamma}{\dd p}=2\pi\,G_\beta^2|M|^2\,\frac{4\pi p^2}{(2\pi)^3}\,\frac{4\pi E_\nu^2}{(2\pi)^3}=\frac{G_\beta^2|M|^2}{2\pi^3}\,p^2(\Delta-E)^2 .
$$

The volume cancels. This is the **beta spectrum**. Since $p\,\dd p=E\,\dd E$, the rate per unit energy is proportional to $pE(\Delta-E)^2$, the form shown in the left panel of the figure. The electron can have any energy from its mass $m_e$ up to $\Delta$. The attraction of the nucleus on the electron multiplies the formula by a known correction, the Fermi function, left out here.

If $\Delta\gg m_e$, then $p\approx E$ and $\int_0^\Delta E^2(\Delta-E)^2\,\dd E=\Delta^5/30$, so

$$
\Gamma\approx\frac{G_\beta^2|M|^2}{60\pi^3}\,\Delta^5 .
$$

This fifth-power law, **Sargent's rule**, explains why beta lifetimes spread over so many orders of magnitude.

![Left: electron spectrum of neutron decay from the phase-space formula, ending at 0.782 MeV. Right: cross section of muon-neutrino scattering on electrons with a muon produced; the contact theory rises in proportion to s and crosses the unitarity limit at 617 GeV, while W exchange levels off near 100 pb](../../../figures/particle-physics/weak-interactions/beta-spectrum-and-unitarity.svg)

## Muon decay

In $\mu^-\to e^-\bar\nu_e\nu_\mu$ there are no nuclear complications, but all the products are light. Neglecting their masses, the modern form of the interaction gives a squared amplitude, averaged over the muon spin,

$$
\overline{|\mathcal M|^2}=64\,G_F^2\,(p_\mu\cdot k)(p_e\cdot k'),
$$

which we quote; $k$ and $k'$ are the four-momenta of $\bar\nu_e$ and $\nu_\mu$, and $a\cdot b=a^0b^0-\vec a\cdot\vec b$. For a muon at rest with mass $m$, and $\omega$ the energy of the $\bar\nu_e$, we have $p_\mu\cdot k=m\omega$. The pair $e^-\nu_\mu$ has four-momentum $p_\mu-k$, so $2p_e\cdot k'=(p_\mu-k)^2=m^2-2m\omega$. The amplitude depends on $\omega$ only. The phase space of the pair of massless particles contributes $1/(8\pi)$, and that of the $\bar\nu_e$ contributes $\omega\,\dd\omega/(4\pi^2)$, with $\omega\le m/2$:

$$
\Gamma=\frac1{2m}\int_0^{m/2}\frac{\omega\,\dd\omega}{4\pi^2}\,\frac1{8\pi}\,64G_F^2\,m\omega\,\frac{m(m-2\omega)}2=\frac{G_F^2m}{2\pi^3}\int_0^{m/2}\omega^2(m-2\omega)\,\dd\omega .
$$

The last integral is $m^4/24-m^4/32=m^4/96$. Therefore

$$
\Gamma=\frac{G_F^2m_\mu^5}{192\pi^3}.
$$

## Worked examples

**The muon lifetime.** With $m_\mu=0.105658\unit{GeV}$, $\Gamma=3.009\times10^{-19}\unit{GeV}$ and $\tau=\hbar/\Gamma=2.187\unit{\mu s}$. The measured value is $2.197\unit{\mu s}$. The missing $0.4\%$ comes mostly from electromagnetic corrections, which multiply the rate by $1+\frac{\alpha}{2\pi}\left(\frac{25}4-\pi^2\right)=0.9958$, with $\alpha\approx1/137$. In practice the argument is reversed: the muon lifetime is the measurement that *defines* the value of $G_F$.

**The neutron lifetime.** Here $\Delta=m_n-m_p=1.2933\unit{MeV}$ is not large compared with $m_e=0.5110\unit{MeV}$, so the integral must be done exactly. In units of $m_e^5$ it is

$$
f=\int_1^{\Delta/m_e}\varepsilon\sqrt{\varepsilon^2-1}\left(\frac\Delta{m_e}-\varepsilon\right)^2\dd\varepsilon=1.636 .
$$

For the neutron, $G_\beta=G_FV_{ud}$ with $V_{ud}=0.974$, a factor from quark mixing, and $|M|^2=1+3g_A^2$. The 1 comes from the vector current. The rest comes from the axial current, which can flip the nucleon spin, with $g_A=1.275$. Then

$$
\tau_n=\frac{2\pi^3\hbar}{G_F^2V_{ud}^2(1+3g_A^2)\,m_e^5f}\approx944\unit{s}.
$$

The measured lifetime is about $880\unit{s}$. The Coulomb attraction between electron and proton and electromagnetic corrections raise the rate by about $7\%$ and close the gap. Two decays whose lifetimes differ by a factor of $4\times10^8$ are thus governed by the same constant.

## Checks: where the theory must fail

- **Dimensions.** A rate is an energy. Since $G_F^2$ is (energy)$^{-4}$, the rate must be proportional to (energy)$^5$, and the only energy available is $m_\mu$ or $\Delta$.
- **Closing the channel.** For $\Delta\to m_e$ the integral $f$ vanishes and the decay stops.
- **High energy.** By the same count, a cross section, an inverse energy squared, must grow as $G_F^2s$, where $\sqrt s$ is the centre-of-mass energy. For $\nu_\mu e^-\to\mu^-\nu_e$ well above threshold, the theory gives $\sigma=G_F^2s/\pi$. But a contact interaction acts only at zero impact parameter (orbital angular momentum zero), and conservation of probability limits such a cross section. For a reaction that changes the particles, the limit is $\pi/p^2=4\pi/s$, with $p=\sqrt s/2$ the momentum of each particle. Only one of the two electron helicities takes part, so the average is limited to $2\pi/s$. The two curves meet at

$$
\sqrt s=\left(\frac{\sqrt2\,\pi}{G_F}\right)^{1/2}\approx617\unit{GeV}.
$$

Beyond this point the lowest-order theory gives probabilities larger than 1.

**The cure.** Exchange of a $W$ of mass $M_W=80.4\unit{GeV}$ and coupling $g$ replaces the constant by a function of the four-momentum transfer $q$:

$$
\frac{G_F}{\sqrt2}\;\longrightarrow\;\frac{g^2}{8}\,\frac1{M_W^2-q^2},\qquad\text{so}\qquad\frac{G_F}{\sqrt2}=\frac{g^2}{8M_W^2}\ \text{ for }|q^2|\ll M_W^2 .
$$

This gives $g\approx0.65$, which is larger than the electric charge $e\approx0.30$. The weak interaction is feeble at low energy because the $W$ is heavy, not because its coupling is small. In muon decay the neglected terms are of relative order $m_\mu^2/M_W^2\approx2\times10^{-6}$.

## Common mistakes

- **Comparing $G_F$ with $\alpha$ directly.** One has dimensions, the other does not. A comparison needs an energy: the relevant number is $G_FE^2$.
- **Thinking that the shape of the spectrum proves the interaction.** In allowed decays it is mostly phase space. The strength $G_\beta|M|$ carries the information about the dynamics.
- **Using Sargent's rule for the neutron.** The formula with $\Delta^5/30$ would overestimate $f$ by a factor of 2.
- **Calling the theory wrong.** Below a few GeV its errors from the missing $W$ are tiny. It is incomplete, with a known limit of validity.
- **Expecting better accuracy from higher orders.** Beyond lowest order the contact theory needs new constants at every step. It is not *renormalizable*, though it remains useful order by order in $E^2/M_W^2$.

## Connections

The rates rest on the golden rule and on the widths and lifetimes of [particle decays](../overview/particle-decays.md), with the conversions of [natural units](../overview/natural-units.md). The exponential law of beta emitters is the [radioactive decay law](../../nuclear-physics/decays/radioactive-decay-law.md). The page on *V-A structure* explains the factor $1-\gamma^5$ and the violation of [parity](../symmetries/intrinsic-parity.md), and *W and Z bosons* replaces the contact by an exchange. The factor $V_{ud}$ is an entry of the *CKM matrix*. In nuclear physics, *beta decay* applies the spectrum formula to real nuclei.
