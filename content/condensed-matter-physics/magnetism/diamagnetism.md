---
id: condensed-matter-physics/magnetism/diamagnetism
title: Diamagnetism
summary: Weak magnetic response opposing an applied field, arising from induced orbital currents in all materials.
prerequisites: []
tags: [magnetism, susceptibility, diamagnetism, levitation]
aliases: [diamagnetismo]
references:
  - title: Diamagnetism
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Diamagnetism
    license: CC-BY-SA-4.0
    note: Table of volume susceptibilities; superconductors as perfect diamagnets; classical theory and its limits; stable levitation of diamagnets.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Bring a strong magnet close to a drop of water, a piece of copper or a sliver of graphite and they are pushed away, very slightly. This repulsion is **diamagnetism**. It happens because a magnetic field switched on near an atom changes the motion of its electrons, and by Lenz's law the change produces a magnetic moment that opposes the field. Every material has this response, since every material contains electrons bound in orbits. In most substances it is tiny, and when atoms carry permanent magnetic moments, as in iron or oxygen, the much larger paramagnetic or ferromagnetic response hides it completely. Diamagnetism is seen on its own only in materials whose electrons are all paired, which includes water, most organic matter and noble gases, and in metals such as copper and gold, where the weak paramagnetism of the conduction electrons is outweighed. The picture to keep in mind is each atom acting as a tiny induction coil that resists any change of the field threading it.

## Statement

The magnetic response of a material is described by its magnetization $\vec M$, the magnetic moment per unit volume (in $\mathrm{A/m}$). In a weak field $\vec H$ (also in $\mathrm{A/m}$), a linear material has

$$
\vec M=\chi\,\vec H,\qquad \vec B=\mu_0(\vec H+\vec M)=\mu_0(1+\chi)\vec H ,
$$

where $\chi$ is the dimensionless volume susceptibility in SI units and $\mu_0=4\pi\times10^{-7}\unit{T\,m/A}$. A material is **diamagnetic** when $\chi<0$, so the magnetization points against the field. For ordinary diamagnets $|\chi|$ lies between about $10^{-6}$ and $10^{-3}$, does not depend on temperature, and comes from the electrons' orbital motion. For a material with $n$ atoms per unit volume, each with $Z$ electrons, the classical (Langevin) result is

$$
\chi=-\frac{\mu_0\,n\,Z\,e^2\,\langle r^2\rangle}{6\,m_\text{e}},
$$

with $e$ the elementary charge, $m_\text{e}$ the electron mass and $\langle r^2\rangle$ the mean square distance of the electrons from the nucleus. A superconductor, which expels the field from its interior, is the extreme case $\chi=-1$, a perfect diamagnet.

## Where it comes from

Model one electron as moving on a circle of radius $\rho$ around the nucleus, in a plane perpendicular to the $z$ axis. Its orbital magnetic moment has magnitude $\mu=ev\rho/2$, because the circulating charge is a current $e v/(2\pi\rho)$ around an area $\pi\rho^2$.

Now raise the field along $z$ from $0$ to $B$. While it changes, Faraday's law gives an electric field around the orbit: the circulation $2\pi\rho E$ equals minus the rate of change of the flux $\pi\rho^2B$, so $E=-\tfrac12\rho\,\dd B/\dd t$. This tangential field acts on the electron with force $-eE$, changing its speed at the rate $m_\text{e}\,\dd v/\dd t=\tfrac12e\rho\,\dd B/\dd t$ in the sense that makes the induced current oppose the change. Integrating while $B$ rises, assuming the radius stays the same,

$$
\Delta v=\frac{e\rho B}{2m_\text{e}},\qquad \Delta\mu=-\frac{e\rho\,\Delta v}{2}=-\frac{e^2\rho^2}{4m_\text{e}}\,B .
$$

The minus sign records that the change of moment points against $\vec B$, whichever way the electron was originally going. Electrons circulating one way speed up, those circulating the other way slow down, and both changes make the same contribution. The angular rate of this change, $eB/(2m_\text{e})$, is the Larmor frequency.

In a real atom the electron's distance from the $z$ axis varies. For a spherically symmetric atom $\langle x^2\rangle=\langle y^2\rangle=\langle z^2\rangle$, so $\langle\rho^2\rangle=\langle x^2+y^2\rangle=\tfrac23\langle r^2\rangle$. Summing over $Z$ electrons gives an induced moment per atom $-Ze^2\langle r^2\rangle B/(6m_\text{e})$. Multiplying by $n$ gives $M$, and with $B\approx\mu_0H$ (since $|\chi|\ll1$) the susceptibility is the Langevin formula above.

Dimensional check: $\mu_0e^2\langle r^2\rangle n/m_\text{e}$ has units $\mathrm{(T\,m/A)\,C^2\,m^2\,m^{-3}/kg}$. With $\mathrm{T}=\mathrm{kg/(A\,s^2)}$ and $\mathrm{C}=\mathrm{A\,s}$ this is $\mathrm{(kg\,m/(A^2s^2))\,A^2s^2/kg\cdot m^{-1}}$, a pure number, as a susceptibility must be.

## Worked example: water

Water has $3.34\times10^{28}$ molecules per cubic metre and $Z=10$ electrons per molecule, so $nZ=3.34\times10^{29}\unit{m^{-3}}$. Taking $\langle r^2\rangle\approx a_0^2$, with the Bohr radius $a_0=5.29\times10^{-11}\unit{m}$, so $a_0^2=2.80\times10^{-21}\unit{m^2}$:

$$
|\chi|\approx\frac{1.26\times10^{-6}\times3.34\times10^{29}\times(1.60\times10^{-19})^2\times2.80\times10^{-21}}{6\times9.11\times10^{-31}}\approx5.5\times10^{-6}.
$$

The measured value is $\chi=-9.05\times10^{-6}$. The crude estimate has the right sign and size; matching it exactly needs an rms electron radius of about $1.3\,a_0$, reasonable for the outer electrons of oxygen.

The same small number can still lift things. The energy of a diamagnet per unit volume in a field is $-\chi B^2/(2\mu_0)$, which is positive for $\chi<0$, so the material is pushed towards weaker field with a force per unit volume $(|\chi|/2\mu_0)\,\dd(B^2)/\dd z$. Balancing this against the weight per unit volume $\rho_\text{m}g$ requires

$$
B\frac{\dd B}{\dd z}=\frac{\mu_0\rho_\text{m}g}{|\chi|}.
$$

For water, $\mu_0\rho_\text{m}g/|\chi|=1.26\times10^{-6}\times1000\times9.81/9.05\times10^{-6}\approx1.4\times10^3\unit{T^2/m}$. A field of about $10\unit{T}$ falling off by about $135\unit{T}$ per metre does it. That is what is found near the top of the coil of a laboratory magnet with about $16\unit{T}$ at its centre, and it is how a living frog, mostly water, has been levitated. Pyrolytic carbon, with $|\chi|=4.09\times10^{-4}$ and a density of about $2\,200\unit{kg/m^3}$, needs about twenty times less and floats over ordinary permanent magnets. Such levitation is stable, unlike any static arrangement with ferromagnets or paramagnets, because a diamagnet is drawn to a minimum of the field strength.

![Diamagnetic volume susceptibilities on a logarithmic scale: water, copper, graphite, diamond and gold sit near $10^{-5}$, bismuth and pyrolytic carbon at a few times $10^{-4}$, and a superconductor at 1](../../../figures/condensed-matter-physics/magnetism/diamagnetic-susceptibilities.svg)

## Checks and limits of the classical picture

- **Temperature.** Nothing in the derivation depends on temperature, in agreement with measurement: diamagnetic susceptibilities are nearly constant, unlike paramagnetic ones, which fall as $1/T$.
- **Scaling.** $|\chi|\propto Z\langle r^2\rangle$: large, loosely bound electron clouds respond more. Heavy atoms and the delocalised electrons in graphite and bismuth give the largest values.
- **Classical physics alone fails.** The Bohr-van Leeuwen theorem shows that a fully classical system of charges in thermal equilibrium has no magnetization at all: the diamagnetic currents inside are cancelled by the currents of electrons skipping along the surface. The derivation above works because it assumes stable orbits of fixed size, which only quantum mechanics provides. A quantum calculation gives the same formula, with $\langle r^2\rangle$ taken from the atomic wavefunctions.
- **Free electrons.** Conduction electrons in a metal also have a diamagnetic response from their curved paths, Landau diamagnetism, about one third of their spin paramagnetism and opposite to it.

## Common mistakes

- **"Only some materials are diamagnetic."** All are; most are labelled paramagnetic or ferromagnetic because a larger effect dominates.
- **Confusing diamagnets with superconductors.** Both expel field, but a superconductor does so completely and by persistent macroscopic currents; an ordinary diamagnet reduces the field inside by parts per hundred thousand.
- **Mixing unit systems.** Tables in CGS units list susceptibilities smaller by a factor $4\pi$, and molar or mass susceptibilities differ from volume ones. Always check which is meant.
- **Expecting a permanent effect.** The induced moment exists only while the field is applied; diamagnets keep no magnetization when it is removed.
- **Forgetting the sign in the force.** Diamagnets move towards weaker fields, not away from the magnet's poles as such; between poles they settle where the field is smallest.

## Connections

Diamagnetism is the first and weakest of the magnetic responses of matter. It rests on Faraday's law of induction and on the orbital magnetic moment of electrons, and it is always present underneath *paramagnetism* from unpaired spins and the collective order of *ferromagnetism*. Its extreme form, $\chi=-1$, is the *Meissner effect* in superconductors, and its free-electron version, *Landau diamagnetism*, leads to the oscillations of magnetization in strong fields used to map the Fermi surfaces of metals.
