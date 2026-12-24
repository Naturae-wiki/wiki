---
id: quantum-mechanics/angular-momentum/spin
title: Spin
summary: Intrinsic angular momentum of a particle with no classical counterpart, such as spin one half for the electron.
prerequisites:
  - quantum-mechanics/angular-momentum/angular-momentum-algebra
  - quantum-mechanics/origins/stern-gerlach-experiment
tags: [quantum-mechanics, spin, angular-momentum, two-state-systems]
aliases: [momento angolare intrinseco, spin dell'elettrone]
references:
  - title: Spin (physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spin_(physics)
    license: CC-BY-SA-4.0
    note: Checked the history from 1922 to 1940, the electron g-factor, the spins of the particles listed, the 720 degree rotation and spin-statistics.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An electron at rest still has angular momentum. It cannot be removed, sped up or slowed down, and it does not come from any motion through space. It is called **spin**, and it is as much a fixed property of the electron as its mass and charge. Spin explains why a beam of silver atoms splits in two in the [Stern-Gerlach experiment](../origins/stern-gerlach-experiment.md). It also decides how identical particles share states, and so it stands behind the structure of atoms.

## The idea in words

The algebra of angular momentum allows multiplets with $2j+1$ states for $j=0,\tfrac12,1,\dots$. Orbital motion uses only the integer values, which always give an *odd* number of states. A beam that splits into *two* needs $2j+1=2$, that is $j=\tfrac12$, and no orbital motion can supply that. The electron must carry an extra internal degree of freedom with exactly two independent states, usually called "up" and "down" along a chosen axis.

The picture of a small spinning ball is useful as a reminder that spin is angular momentum, but it fails as a mechanism. A better picture is a two-level system that has a direction in space: for every state of a spin one-half there is one axis along which the measurement surely gives "up".

The idea took shape in the 1920s. Wolfgang Pauli proposed a two-valued degree of freedom for the electron in 1924. Ralph Kronig thought of a rotating electron in early 1925 but did not publish. George Uhlenbeck and Samuel Goudsmit published the idea later that year. Pauli gave the non-relativistic theory in 1927.

## Precise statement

The spin of a particle is a set of three self-adjoint operators $S_x,S_y,S_z$, in units of J s, which obey the [angular momentum algebra](angular-momentum-algebra.md)

$$
[S_x,S_y]=\mathrm i\hbar S_z\quad\text{and cyclic permutations,}
$$

and which commute with the position and momentum operators. The squared length is the same in every state of the particle:

$$
S^2=\hbar^2s(s+1)\,\mathbb 1 .
$$

The number $s$ is the **spin** of the particle, and it is fixed for each kind of particle. The electron, the quarks and the neutrinos have $s=\tfrac12$; the photon has spin 1; the Higgs boson has $s=0$. A composite particle or a nucleus also has a total angular momentum in its rest frame, which is called its spin; see [nuclear spin](../../nuclear-physics/nuclear-properties/nuclear-spin.md). For a massive particle, the component along any axis takes the $2s+1$ values $\hbar m_s$ with $m_s=-s,\dots,s$. Massless particles are different: the photon has only two states, with spin along or against its motion.

For $s=\tfrac12$, write $|\uparrow\rangle$ and $|\downarrow\rangle$ for the eigenstates of $S_z$ with eigenvalues $+\hbar/2$ and $-\hbar/2$. A general spin state is

$$
|\chi\rangle=\alpha|\uparrow\rangle+\beta|\downarrow\rangle,\qquad |\alpha|^2+|\beta|^2=1 ,
$$

with complex numbers $\alpha$ and $\beta$. The column $(\alpha,\beta)$ is called a **spinor**. If the particle also moves in space, $\alpha$ and $\beta$ become functions of position, so its state is a two-component wave function.

A charged particle with spin has a magnetic moment. For the electron,

$$
\vec\mu=-g\,\mu_\text{B}\,\frac{\vec S}{\hbar},\qquad \mu_\text{B}=\frac{e\hbar}{2m_e}=9.274\times10^{-24}\unit{J/T},\qquad g=2.0023 ,
$$

where $e$ is the elementary charge, $m_e$ the electron mass and $\mu_\text{B}$ the Bohr magneton. The minus sign reflects the negative charge. Orbital motion would give $g=1$, so spin is about twice as effective at producing magnetism.

## Derivation: spin along an arbitrary direction

**The operators.** For $s=\tfrac12$ the ladder operators $S_\pm=S_x\pm\mathrm iS_y$ have a single non-zero factor, $\sqrt{\tfrac12\cdot\tfrac32-(-\tfrac12)(\tfrac12)}=1$. Hence $S_+|\downarrow\rangle=\hbar|\uparrow\rangle$ and $S_-|\uparrow\rangle=\hbar|\downarrow\rangle$. From $S_x=(S_++S_-)/2$ and $S_y=(S_+-S_-)/2\mathrm i$ we get

$$
S_x|\uparrow\rangle=\tfrac{\hbar}{2}|\downarrow\rangle,\quad S_x|\downarrow\rangle=\tfrac{\hbar}{2}|\uparrow\rangle,\quad
S_y|\uparrow\rangle=\tfrac{\mathrm i\hbar}{2}|\downarrow\rangle,\quad S_y|\downarrow\rangle=-\tfrac{\mathrm i\hbar}{2}|\uparrow\rangle .
$$

**A tilted axis.** Take the unit vector $\vers n$ in the $xz$ plane, at angle $\theta$ from $z$. The spin along it is $S_n=S_x\sin\theta+S_z\cos\theta$. Try the state $|\chi\rangle=\cos\tfrac\theta2|\uparrow\rangle+\sin\tfrac\theta2|\downarrow\rangle$:

$$
S_n|\chi\rangle=\frac\hbar2\left[\left(\cos\theta\cos\tfrac\theta2+\sin\theta\sin\tfrac\theta2\right)|\uparrow\rangle+\left(\sin\theta\cos\tfrac\theta2-\cos\theta\sin\tfrac\theta2\right)|\downarrow\rangle\right].
$$

The angle-difference formulas turn the brackets into $\cos(\theta-\tfrac\theta2)=\cos\tfrac\theta2$ and $\sin(\theta-\tfrac\theta2)=\sin\tfrac\theta2$. So $S_n|\chi\rangle=\tfrac\hbar2|\chi\rangle$: this is the state "up along $\vers n$". For an axis outside the $xz$ plane, with azimuth $\varphi$, the second coefficient only acquires a phase and becomes $\mathrm e^{\mathrm i\varphi}\sin\tfrac\theta2$. Every pair $(\alpha,\beta)$ can be written in this form, up to an overall phase, so every state is "up" along some axis. If $S_z$ is then measured, the probability of "up" is

$$
P(\uparrow)=\cos^2\frac\theta2 .
$$

**Half angles and full turns.** The state above also results from rotating $|\uparrow\rangle$ by $\theta$ about the $y$ axis. The rotation operator is $\mathrm e^{-\mathrm i\theta S_y/\hbar}$, so the rotated state must satisfy $\dd|\chi\rangle/\dd\theta=-(\mathrm i/\hbar)S_y|\chi\rangle$. The right-hand side is $\tfrac12\cos\tfrac\theta2|\downarrow\rangle-\tfrac12\sin\tfrac\theta2|\uparrow\rangle$, which is indeed the derivative of $|\chi\rangle$. At $\theta=360^\circ$ the state is $-|\uparrow\rangle$, and only at $720^\circ$ does it return to $+|\uparrow\rangle$.

![Amplitude and probability of finding a spin up along z after rotating it by an angle about the y axis. The solid amplitude is minus one after one full turn and returns to plus one after two; the dashed probability repeats after one turn. Squares mark 60 degrees](../../../figures/quantum-mechanics/angular-momentum/spin-half-rotation.svg)

The sign has no effect on the probabilities of a single rotated spin. It becomes visible when a rotated beam interferes with an unrotated one, as described on the page on [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md).

## Worked example: two magnets and a field

**Two analysers.** A first Stern-Gerlach magnet selects "up" along an axis tilted by $\theta=60^\circ$ from $z$. A second one measures $S_z$. The amplitude for "up" is $\cos30^\circ=0.866$, so the probability is $0.75$, and "down" has probability $0.25$. The mean is $\langle S_z\rangle=\tfrac\hbar2(0.75-0.25)=\tfrac\hbar2\cdot0.5$, equal to $\tfrac\hbar2\cos60^\circ$. The *average* follows the projection of a classical arrow, while each single result is still $\pm\hbar/2$.

**An electron in a magnetic field.** In a field $B=1\unit{T}$ along $z$ the energy is $-\vec\mu\cdot\vec B=g\mu_\text{B}Bm_s$. The two levels differ by

$$
\Delta E=g\mu_\text{B}B=1.857\times10^{-23}\unit{J}=1.16\times10^{-4}\unit{eV} ,
$$

which corresponds to a frequency $\Delta E/h=28.0\unit{GHz}$, in the microwave range. The lower level is $m_s=-\tfrac12$, with the moment along the field. At $T=300\unit{K}$ the population ratio of the upper to the lower level is $\mathrm e^{-\Delta E/k_\text{B}T}=0.9955$, where $k_\text{B}$ is the Boltzmann constant. The excess in the lower level is only $0.22\%$ of the electrons.

## Checks

**Limits.** At $\theta=0$ the probability of "up" is 1; at $90^\circ$ it is $\tfrac12$; at $180^\circ$ it is 0, since "up along $-z$" is "down along $z$".

**Length.** $|\vec S|=\tfrac{\sqrt3}{2}\hbar=9.13\times10^{-35}\unit{J\,s}$ is larger than the maximum component, $5.27\times10^{-35}\unit{J\,s}$, as the algebra requires.

**The spinning ball fails.** Suppose the electron were a uniform solid ball with the classical electron radius $R=2.82\times10^{-15}\unit{m}$. Its angular momentum would be $\tfrac25m_eRv$, with $v$ the speed at the equator. Setting this equal to $\hbar/2$ gives $v=5\hbar/(4m_eR)=5.1\times10^{10}\unit{m/s}$, about 170 times the speed of light. The estimate is not relativistic, but it shows that no ordinary rotation of so small an object can work.

## Common mistakes

- **Thinking that spin up and spin down are perpendicular in space.** The arrows are opposite in space, but the states are orthogonal in the Hilbert space. This is another effect of the half angle.
- **Thinking that "up" exists before the axis is chosen.** The state "up along $x$" is an equal superposition of up and down along $z$, not an unknown one of the two.
- **Assuming that spin can change size.** Interactions change the direction of the spin and the value $m_s$, never $s$ for an elementary particle.
- **Taking spin as purely relativistic.** The Dirac equation predicts $g=2$ for the electron, but the algebra and the two-component description also exist in non-relativistic quantum mechanics, where spin is an added input.

## Connections

The matrices of $2\vec S/\hbar$ for spin one half are the *Pauli matrices*, and the mathematics of objects that change sign under a full turn is that of [spinors](../../algebra/lie-groups-and-lie-algebras/spinors.md). *Addition of angular momenta* combines spin with orbital motion. The spin-statistics theorem of relativistic quantum theory states that particles with half-integer spin are fermions, which obey the *Pauli exclusion principle*, and those with integer spin are bosons. The precession of nuclear spins in a field is the basis of [magnetic resonance imaging](../../medical-physics/medical-physics/magnetic-resonance-imaging.md).
