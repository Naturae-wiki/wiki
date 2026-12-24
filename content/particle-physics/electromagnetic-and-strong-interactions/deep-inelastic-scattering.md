---
id: particle-physics/electromagnetic-and-strong-interactions/deep-inelastic-scattering
title: Deep inelastic scattering
summary: High-energy lepton scattering off nucleons revealing pointlike constituents and structure functions.
prerequisites: [particle-physics/electromagnetic-and-strong-interactions/phenomenological-qed]
tags: [particle-physics, deep-inelastic-scattering, structure-functions, quarks, bjorken-scaling]
aliases: [diffusione profondamente anelastica, scattering profondamente anelastico, funzioni di struttura]
references:
  - title: Deep inelastic scattering
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Deep_inelastic_scattering
    license: CC-BY-SA-4.0
    note: Checked the 1968 SLAC experiments, the 1990 Nobel Prize to Friedman, Kendall and Taylor, the meaning of the name, and the use of electrons, muons and neutrinos.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To see what is inside a proton, one hits it with something simple and well understood, and watches how that something bounces. In **deep inelastic scattering** (DIS) the probe is a lepton, usually an electron, whose electromagnetic interaction is described by [QED](phenomenological-qed.md). The electron exchanges a virtual photon with the proton, and the proton breaks up. In experiments at the Stanford Linear Accelerator Center (SLAC) beginning in 1968, far more electrons were scattered through large angles than a soft, spread-out proton would allow. They were bouncing off something small and hard. These measurements gave the first convincing evidence that quarks are real constituents of matter, and Jerome Friedman, Henry Kendall and Richard Taylor received the 1990 Nobel Prize in Physics for them.

## The idea in words

The name has two parts. *Inelastic* means that the proton does not survive: part of the energy goes into creating new particles, mostly pions. *Deep* means that the exchanged photon has a wavelength much shorter than the size of the proton, so it sees details inside.

Compare a bag of feathers with a bag of marbles, both invisible, at which small pellets are fired. Feathers deflect pellets gently, and strong deflections are rare. Marbles occasionally send a pellet back at a large angle. The logic is that of [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md), which revealed the nucleus inside the atom, repeated with a probe that resolves distances hundreds of times shorter.

Remarkably, one only has to look at the scattered electron. Its energy and angle fix everything about the photon that struck the proton. Whatever the proton turned into can be left unrecorded, and the measurement is then called *inclusive*.

## Precise statement: the kinematic variables

We use $\hbar=c=1$ and $a\cdot b=a^0b^0-\vec a\cdot\vec b$. An electron with four-momentum $k$ and energy $E$ scatters through an angle $\theta$ to four-momentum $k'$ and energy $E'$, from a proton with four-momentum $P$ and mass $M$. In the laboratory the proton is at rest, $P=(M,\vec0)$. The photon carries $q=k-k'$. The electron mass is neglected. Define

$$
Q^2=-q^2,\qquad\nu=\frac{P\cdot q}{M},\qquad x=\frac{Q^2}{2P\cdot q}=\frac{Q^2}{2M\nu},\qquad y=\frac{P\cdot q}{P\cdot k},
$$

and let $W$ be the invariant mass of the final hadrons, $W^2=(P+q)^2$. In the laboratory frame

- $Q^2=4EE'\sin^2(\theta/2)$ is the resolving power, in $\mathrm{GeV^2}$; the photon resolves distances of about $1/Q$;
- $\nu=E-E'$ is the energy lost by the electron, in $\mathrm{GeV}$;
- $x$, the **Bjorken variable**, is dimensionless and lies between 0 and 1;
- $y=\nu/E$ is the fraction of the energy lost, also between 0 and 1.

The deep inelastic region is $Q^2\gg M^2$ and $W\gg M$; in practice $Q^2\gtrsim1\unit{GeV^2}$ and $W\gtrsim2\unit{GeV}$.

**Where these forms come from.** Expanding $Q^2=-(k-k')^2=2k\cdot k'=2EE'(1-\cos\theta)$ gives the first. Expanding $W^2$ gives

$$
W^2=M^2+2M\nu-Q^2=M^2+Q^2\,\frac{1-x}{x}.
$$

The proton is the lightest state with its baryon number, so $W\ge M$, which means $x\le1$. The value $x=1$ is elastic scattering: then $Q^2=2M\nu$, and the angle alone fixes $E'$. In inelastic scattering $E'$ and $\theta$ are independent.

![Left: energy transfer and Q² for a 16 GeV electron beam on protons at rest; elastic scattering lies on the line x = 1, and the shaded deep inelastic region is bounded by W = 2 GeV, Q² = 1 GeV² and the backward limit; the square is the worked example. Right: the factor that suppresses elastic scattering from a whole proton falls steeply with Q², while for a point-like target it stays at 1](../../../figures/particle-physics/electromagnetic-and-strong-interactions/dis-plane-and-form-factor.svg)

## Structure functions

The electron side of the process is known from QED. The proton side is not, but its form is strongly limited. After summing over all final hadrons and averaging over spins, it can depend only on the vectors $P$ and $q$. Lorentz invariance, conservation of electric current and parity then leave just two unknown functions of the two invariants $x$ and $Q^2$. They are the **structure functions** $F_1(x,Q^2)$ and $F_2(x,Q^2)$, both dimensionless. The cross section for one-photon exchange is

$$
\frac{\dd^2\sigma}{\dd\Omega\,\dd E'}=\frac{\alpha^2\cos^2(\theta/2)}{4E^2\sin^4(\theta/2)}\left[\frac{F_2}{\nu}+\frac{2F_1}{M}\tan^2\frac\theta2\right],
$$

where $\alpha\approx1/137$. The factor in front is the **Mott cross section**, for scattering of a relativistic electron from a fixed point charge. The same result in invariant variables, for $Q^2\gg x^2y^2M^2$, is

$$
\frac{\dd^2\sigma}{\dd x\,\dd Q^2}=\frac{4\pi\alpha^2}{Q^4}\left[(1-y)\frac{F_2}{x}+y^2F_1\right].
$$

Measuring at the same $x$ and $Q^2$ with different beam energies changes $y$ and separates $F_1$ from $F_2$.

## What point-like constituents predict

Suppose that the electron scatters elastically from a free, point-like, spin-$\tfrac12$ constituent of charge $e_i$ (in units of the proton charge), which carries a fraction $\xi$ of the proton's four-momentum. This is sensible in a frame where the proton moves so fast that all masses and transverse motions are negligible.

**The meaning of $x$.** After absorbing the photon the constituent must still have negligible mass:

$$
(\xi P+q)^2\approx2\xi P\cdot q-Q^2=0\quad\Rightarrow\quad\xi=\frac{Q^2}{2P\cdot q}=x .
$$

So the electron measures the momentum fraction of whatever it hit.

**The cross section.** For the elementary collision the squared energy is $\hat s=(xP+k)^2\approx2xP\cdot k$, the momentum transfer is $\hat t=-Q^2$, and $\hat u=-\hat s-\hat t=-\hat s(1-y)$, because $Q^2=y\hat s$. The electron-muon formula of [phenomenological QED](phenomenological-qed.md), converted from solid angle to $Q^2$ with $\dd\sigma/\dd Q^2=(4\pi/\hat s)\,\dd\sigma/\dd\Omega$, gives

$$
\frac{\dd\sigma}{\dd Q^2}=\frac{2\pi\alpha^2e_i^2}{\hat s^2}\,\frac{\hat s^2+\hat u^2}{\hat t^2}=\frac{2\pi\alpha^2e_i^2}{Q^4}\left[1+(1-y)^2\right].
$$

Let $f_i(x)\,\dd x$ be the mean number of constituents of type $i$ with fraction between $x$ and $x+\dd x$. Multiplying by $f_i$, summing over $i$, and using $1+(1-y)^2=2(1-y)+y^2$, we can compare with the general formula term by term:

$$
F_2(x)=x\sum_ie_i^2f_i(x),\qquad F_1(x)=\frac12\sum_ie_i^2f_i(x).
$$

Two predictions follow.

1. **Bjorken scaling**: at fixed $x$ the structure functions do not depend on $Q^2$. A point has no size, so looking at it with better resolution shows nothing new.
2. **The Callan-Gross relation**, $F_2=2xF_1$, which holds for spin $\tfrac12$. Constituents of spin 0 would give $F_1=0$.

Both hold approximately in the data. The contrast is elastic scattering from the whole proton. Its cross section is reduced, roughly, by the square of a form factor $G=(1+Q^2/0.71\unit{GeV^2})^{-2}$, an empirical fit that reflects the proton's extended charge. The right panel of the figure shows how fast it falls.

## Worked example

A $16\unit{GeV}$ electron leaves a hydrogen target at $\theta=10°$ with $E'=8\unit{GeV}$. Then

$$
Q^2=4\times16\times8\times\sin^2 5°=3.89\unit{GeV^2},\qquad\nu=8\unit{GeV},
$$

$$
x=\frac{3.89}{2\times0.938\times8}=0.259,\qquad y=0.5,\qquad W=\sqrt{0.880+15.01-3.89}\unit{GeV}=3.46\unit{GeV}.
$$

The event is deep inelastic. The resolution is $\hbar c/Q=0.1973\unit{GeV\,fm}/1.97\unit{GeV}=0.10\unit{fm}$, about an eighth of the proton's charge radius of $0.84\unit{fm}$. An elastically scattered electron at this angle would have $12.7\unit{GeV}$.

For the rate, take $F_2=0.3$, a representative value chosen for this illustration, and $F_1=F_2/(2x)=0.58$. The Mott factor is $348\unit{nb/sr}$. The bracket is $(0.0375+0.0094)\unit{GeV^{-1}}$, so $\dd^2\sigma/\dd\Omega\,\dd E'\approx16\unit{nb\,sr^{-1}\,GeV^{-1}}$. By contrast, the elastic suppression factor at this $Q^2$ is $G^2=5.7\times10^{-4}$.

**A collider.** At HERA in Hamburg, $27.5\unit{GeV}$ electrons or positrons met $920\unit{GeV}$ protons, so $s=4\times27.5\times920\approx1.01\times10^5\unit{GeV^2}$ and $\sqrt s=318\unit{GeV}$. On protons at rest this would need a beam of about $54\unit{TeV}$.

## Checks

- **Dimensions.** The Mott factor is an area per steradian and the bracket an inverse energy, as required. In the invariant formula $1/Q^4$ is an area per $\mathrm{GeV^2}$.
- **Limits of $y$.** For $y\to0$ only $F_2$ contributes: the electron barely loses energy. For $y=1$ only $F_1$ survives, and in the constituent formula the factor falls from 2 to 1.
- **Consistency.** Evaluating both forms of the cross section at the example point, with the mass term $-x^2y^2M^2/Q^2$ restored next to $(1-y)$, gives the same number after the change of variables from $(x,Q^2)$ to $(E',\cos\theta)$.

## Common mistakes and limits

- **Thinking that $W$ is the energy of the beam.** It is the mass of the hadronic debris, and it follows from the electron alone.
- **Reading $x$ as a position.** It is a momentum fraction, and that reading holds only at large $Q^2$.
- **Expecting quarks to fly out.** They are never detected in isolation. The struck quark turns into a spray of hadrons.
- **Taking scaling as exact.** Quarks radiate gluons, and the structure functions change slowly, logarithmically, with $Q^2$. At small $x$ they rise with $Q^2$, at large $x$ they fall. *Quantum chromodynamics* predicts this pattern.
- **Using one-photon exchange at any $Q^2$.** When $Q^2$ approaches the squared mass of the $Z$, about $8300\unit{GeV^2}$, weak exchange must be added, together with a third structure function. Radiation of photons by the electron must also be corrected for.
- **Applying the picture at low $Q^2$.** Below about $1\unit{GeV^2}$ the photon sees the proton as a whole, and the constituents cannot be treated as free.

## Connections

The calculation takes the electron-muon result from [phenomenological QED](phenomenological-qed.md) and the invariants from [relativistic kinematics](../overview/relativistic-kinematics.md). Elastic electron scattering at lower energy measures the [size of nuclei](../../nuclear-physics/nuclear-properties/nuclear-size.md). The *parton model* develops the functions $f_i(x)$, their sum rules and the identification of the constituents with the quarks of the *quark model*. Why quarks look free at short distances but never escape is the subject of *asymptotic freedom* and *confinement*.
