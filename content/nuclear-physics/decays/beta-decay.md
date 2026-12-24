---
id: nuclear-physics/decays/beta-decay
title: Beta decay
summary: Conversion of a neutron into a proton or vice versa with emission of an electron or positron and a neutrino, treated by Fermi theory.
prerequisites: [nuclear-physics/decays/radioactive-decay-law]
tags: [nuclear-physics, radioactivity, beta-decay, neutrino, weak-interaction]
aliases: [decadimento beta, teoria di Fermi del decadimento beta]
references:
  - title: Beta decay
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Beta_decay
    license: CC-BY-SA-4.0
    note: Checked the history from 1914 to 1956, the mass conditions for the three modes, the Kurie plot, the table of forbidden transitions and the energies of the neutron, tritium and carbon-14.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Beta decay changes the kind of a nucleon without changing how many there are. A neutron becomes a proton, or a proton becomes a neutron, and light particles are created to balance charge and energy. The mass number $A$ stays fixed while the atomic number $Z$ moves by one, so a nucleus with an unfavourable ratio of neutrons to protons can slide along a line of constant $A$ to the most stable member. The process is caused by the weak interaction. It is slow on nuclear time scales, with half-lives from milliseconds to many billions of years.

## The idea in words

The electron that comes out was not inside the nucleus before. It is created at the moment of decay, as a photon is created when an atom radiates. With it comes a second particle that is almost never seen, the neutrino.

The neutrino was invented to save energy conservation. If a nucleus split into just two bodies, the electron would always have the same energy, as an alpha particle does. In 1914 James Chadwick found instead that electrons from beta decay have a continuous range of energies, from zero up to a maximum. Wolfgang Pauli proposed in 1930 that a light neutral particle shares the energy with the electron. Enrico Fermi gave it its name and built the theory explained below in the early 1930s. Clyde Cowan and Frederick Reines announced its direct detection in 1956.

## Precise statement

There are three modes, written here for a nucleus X of atomic number $Z$ and a daughter Y:

- **$\beta^-$ decay**, $n\to p+e^-+\bar\nu_e$: ${}^A_Z\mathrm X\to{}^A_{Z+1}\mathrm Y+e^-+\bar\nu_e$;
- **$\beta^+$ decay**, a bound proton turns into a neutron: ${}^A_Z\mathrm X\to{}^A_{Z-1}\mathrm Y+e^++\nu_e$;
- **electron capture** (EC), $p+e^-\to n+\nu_e$, with an electron from the atom's own shells: ${}^A_Z\mathrm X+e^-\to{}^A_{Z-1}\mathrm Y+\nu_e$.

Here $e^+$ is the positron, $\nu_e$ the electron neutrino and $\bar\nu_e$ its antiparticle.

**Energy released.** Let $M$ be masses of neutral atoms, $m_e$ the electron mass with $m_ec^2=0.511\unit{MeV}$, and $c$ the speed of light. Then

$$
Q_{\beta^-}=(M_\mathrm X-M_\mathrm Y)c^2,\quad Q_{\beta^+}=(M_\mathrm X-M_\mathrm Y-2m_e)c^2,\quad Q_\text{EC}=(M_\mathrm X-M_\mathrm Y)c^2-B_e ,
$$

where $B_e$ is the binding energy of the captured electron. To see where the $2m_e$ comes from, write each nuclear mass as the atomic mass minus its electrons, neglecting their binding. For $\beta^+$ decay, $(M_\mathrm X-Zm_e)-[M_\mathrm Y-(Z-1)m_e]-m_e=M_\mathrm X-M_\mathrm Y-2m_e$. For $\beta^-$ decay the same bookkeeping, with $Z+1$ in the daughter, cancels completely.

**Shape of the spectrum.** For *allowed* transitions, defined below, the number of electrons with momentum between $p$ and $p+\dd p$ is

$$
\frac{\dd\lambda}{\dd p}=\frac{G_F^2|M_{fi}|^2}{2\pi^3\hbar^7c^3}\;F(Z',T)\,p^2\,(Q-T)^2 .
$$

$T$ is the kinetic energy of the electron, $\lambda$ the decay constant, $G_F$ the Fermi constant, $M_{fi}$ a dimensionless nuclear matrix element and $\hbar$ the reduced Planck constant. The *Fermi function* $F$ corrects for the electric force of the daughter, of atomic number $Z'$, on the emitted particle.

## Derivation from Fermi theory

**The golden rule.** For a weak interaction the transition rate is $\frac{2\pi}\hbar|H_{fi}|^2\rho$, where $H_{fi}$ is the matrix element of the interaction between initial and final states and $\rho$ is the number of final states per unit energy.

**The matrix element.** Fermi assumed that the four particles meet at a point, with strength $G_F$. In a box of volume $\Omega$ the electron and the neutrino are plane waves $\Omega^{-1/2}e^{i\vec p\cdot\vec r/\hbar}$. An electron with the largest momentum of neutron decay, $1.19\unit{MeV}/c$, has $pr/\hbar\approx0.04$ at $r=6\unit{fm}$, so both exponentials can be replaced by $1$. This is the *allowed approximation*. It leaves $|H_{fi}|^2=G_F^2|M_{fi}|^2/\Omega^2$, with no dependence on $p$. The electric distortion of the electron wave multiplies this by $F$.

**Counting states.** Let $q$ and $E_\nu$ be the momentum and energy of the neutrino. The numbers of states of the electron and the neutrino are

$$
\dd n_e=\frac{4\pi p^2\,\dd p\,\Omega}{(2\pi\hbar)^3},\qquad \dd n_\nu=\frac{4\pi q^2\,\dd q\,\Omega}{(2\pi\hbar)^3}.
$$

The heavy daughter absorbs any momentum at almost no cost in energy, so $p$ and $q$ are independent, and energy conservation reads $E_\nu=Q-T$. For a massless neutrino $q=E_\nu/c$. At fixed $p$ the number of neutrino states per unit energy is therefore $4\pi\Omega(Q-T)^2/[(2\pi\hbar)^3c^3]$.

**Result.** Multiplying, $\Omega$ cancels, and the constants are $\frac{2\pi}{\hbar}\cdot\frac{(4\pi)^2}{(2\pi\hbar)^6c^3}=\frac1{2\pi^3\hbar^7c^3}$. This is the spectrum stated above. The factor $p^2$ makes it vanish at low momentum and $(Q-T)^2$ at the endpoint. Both count states: the shape shows how two particles share an energy at random. In terms of energy, with $E=T+m_ec^2$, the relation $c^2p\,\dd p=E\,\dd T$ gives $\dd\lambda/\dd T\propto F\,p\,E\,(Q-T)^2$.

**Kurie plot.** Consequently $\sqrt{(\dd\lambda/\dd T)/(F\,p\,E)}$ is proportional to $Q-T$. Plotted against $T$ it is a straight line that meets the axis at $Q$. A neutrino mass would bend the last part of the line downwards, which is why the endpoint of tritium decay, with its small $Q=18.6\unit{keV}$, is used to look for one.

![Left: calculated spectra of copper-64, each of unit area. Attraction by the daughter shifts electrons (solid) to low energy compared with the spectrum without Coulomb force (dotted), and repulsion removes slow positrons (dashed). Right: the Kurie plot of the electrons is straight and ends at Q = 0.580 MeV only if the Fermi function is included](../../../figures/nuclear-physics/decays/beta-spectrum-and-kurie-plot.svg)

**Total rate.** Integrating over $p$, and measuring momenta in $m_ec$ and energies in $m_ec^2$,

$$
\lambda=\frac{G_F^2|M_{fi}|^2m_e^5c^4}{2\pi^3\hbar^7}\,f,\qquad f=\frac1{m_e^5c^7}\int_0^{p_\text{max}}F\,p^2(Q-T)^2\,\dd p .
$$

The number $f$ is known once $Q$ and $Z'$ are. The product $ft_{1/2}$ then depends only on the matrix element, so it compares transitions with energy removed.

## Selection rules

With the plane waves set to $1$, the leptons carry no orbital angular momentum. Their two spins one half add up to $0$ (*Fermi* transitions) or $1$ (*Gamow-Teller* transitions). The nuclear spin can therefore change only by $\Delta I=0$ or $\pm1$, and the nuclear parity does not change. A Gamow-Teller transition between two states of spin zero is impossible.

Transitions that break these rules proceed through the next terms of the exponential, each smaller by about $pr/\hbar$. They are called *forbidden*, but they are only slow. A first-forbidden decay changes the parity and has $|\Delta I|\le2$.

The values of $\log_{10}(ft_{1/2})$, with $t_{1/2}$ in seconds, show the hierarchy. Tritium gives $3.05$, because its daughter helium-3 has nearly the same wave function. Carbon-14 gives $9.04$. Its decay obeys the allowed rules, but its matrix element happens to be extremely small.

## Worked examples

**Copper-64 decays in all three ways.** The atomic masses are $63.929764\unit{u}$ for copper-64, $63.929142\unit{u}$ for zinc-64 and $63.927966\unit{u}$ for nickel-64, with $1\unit{u}\,c^2=931.494\unit{MeV}$. The first difference gives $Q_{\beta^-}=0.580\unit{MeV}$. Towards nickel, $Q_\text{EC}\approx1.675\unit{MeV}$ and $Q_{\beta^+}=1.675-1.022=0.653\unit{MeV}$. Beryllium-7 is $0.862\unit{MeV}$ above lithium-7, less than $1.022\unit{MeV}$, so it can decay only by electron capture.

**Lifetime of the neutron.** The mass difference between neutron and hydrogen atom gives $Q=0.782\unit{MeV}$, and numerical integration gives $f=1.69$. The constant $G_F^2m_e^5c^4/(2\pi^3\hbar^7)$ is $1.161\times10^{-4}\unit{s^{-1}}$ for $G_F/(\hbar c)^3=1.1664\times10^{-5}\unit{GeV^{-2}}$. For a free neutron $|M_{fi}|^2=V_{ud}^2(1+3g_A^2)$. The $1$ is the Fermi part and $3g_A^2$ the Gamow-Teller part; $g_A=1.275$ is the measured axial coupling and $V_{ud}=0.974$ the quark mixing factor. This is $5.57$, so

$$
\tau=\frac1{1.161\times10^{-4}\times5.57\times1.69}\unit{s}\approx910\unit{s}.
$$

The measured mean lifetime is about $880\unit{s}$. Radiative corrections, left out here, raise the rate by about $4\%$ and close the gap.

## Checks

- **Dimensions.** $G_F$ is an energy times a volume, $\mathrm{J\,m^3}$. Then $G_F^2m_e^5c^4/\hbar^7$ has units $\mathrm{J^2m^6\,kg^5\,m^4s^{-4}/(J^7s^7)}$. With $\mathrm{J=kg\,m^2s^{-2}}$ this is $\mathrm{s^{-1}}$.
- **Large energy.** If $Q\gg m_ec^2$ and $F=1$, then $T\approx pc$ and the integral is $\int_0^Qx^2(Q-x)^2\,\dd x=Q^5/30$. The rate grows as $Q^5$, known as Sargent's rule. At $Q=1\unit{MeV}$ the local exponent is still only about $4$.
- **Recoil.** After neutron decay the proton has at most $p^2/2m_p=0.75\unit{keV}$, about a thousandth of $Q$, which justifies neglecting it.

## Common mistakes

- **Subtracting electron masses in $\beta^-$ decay.** With atomic masses they are already accounted for. Only $\beta^+$ needs $2m_ec^2$.
- **Expecting a free proton to decay.** It is lighter than the neutron. Only inside a nucleus can the difference in binding energy pay for the change.
- **Reading the peak of the spectrum as $Q$.** $Q$ is the endpoint. The mean electron energy is much lower: $0.30\unit{MeV}$ for the neutron and $5.7\unit{keV}$ for tritium.
- **Taking the point interaction as fundamental.** It is the low-energy limit of the exchange of a $W$ boson, whose rest energy of about $80\unit{GeV}$ is enormous compared with nuclear energies.

## Connections

The rates found here are the decay constants of the [radioactive decay law](radioactive-decay-law.md); the interaction itself is introduced in [particles and interactions](../../particle-physics/overview/particles-and-interactions.md). *Fermi's golden rule* derives the starting formula. *Parity violation in beta decay* shows that the leptons are emitted with a preferred handedness, which the averaged spectrum here does not reveal. Beta decays alternate with *alpha decays* in *decay chains*, and in the *r- and s-processes* they compete with neutron capture in making the heavy elements.
