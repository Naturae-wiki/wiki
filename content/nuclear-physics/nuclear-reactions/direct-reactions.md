---
id: nuclear-physics/nuclear-reactions/direct-reactions
title: Direct reactions
summary: Fast one-step processes such as stripping and pick-up that probe single-particle structure.
prerequisites: [nuclear-physics/nuclear-reactions/nuclear-reaction-kinematics]
tags: [nuclear-physics, nuclear-reactions, transfer-reactions, stripping, nuclear-structure]
aliases: [reazioni dirette, reazioni di stripping e pick-up]
references:
  - title: Stripping reaction (physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stripping_reaction_(physics)
    license: CC-BY-SA-4.0
    note: Checked the definition of stripping, the forward motion of the remaining fragment, and Butler's first description in 1950.
  - title: Nuclear reaction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_reaction
    license: CC-BY-SA-4.0
    note: Checked the definitions of stripping and pick-up, the examples of inelastic scattering and charge transfer, and the short time scale of quick reactions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some nuclear reactions are over almost as soon as they begin. The projectile passes the edge of the nucleus, exchanges a nucleon or some energy with it, and flies on, while most of the nucleons take no part. Such processes are called **direct reactions**. Because so little happens, the outcome keeps a clear record of the initial and final states. By measuring the energy and direction of the outgoing particle one can find out in which orbit a nucleon was placed, or from which orbit it was removed. Much of what is known about single-particle levels in nuclei was learned in this way.

## The idea in words

Throw a pair of balls tied by a weak string past a rough surface. One of them catches; the other continues in nearly the same direction and at nearly the same speed. A deuteron is such a pair: a proton and a neutron bound by only $2.22\unit{MeV}$. When it grazes a nucleus, the neutron may be captured into an empty orbit while the proton goes on. This is **stripping**, written $(d,p)$.

The reverse is **pick-up**: a passing proton takes a neutron out of the target and leaves as a deuteron, $(p,d)$. Stripping explores empty orbits, pick-up explores occupied ones. Other direct reactions are

- inelastic scattering such as $(p,p')$, in which the projectile only excites the target;
- charge exchange such as $(p,n)$, in which a proton and a neutron swap roles;
- knock-out such as $(p,2p)$, in which a nucleon is struck and expelled.

The time involved is about that of a fly-by. A $10\unit{MeV}$ deuteron moves at $0.103\,c$ and covers $10\unit{fm}$ in $3\times10^{-22}\unit{s}$. In the opposite mechanism, *compound nucleus reactions*, the projectile is absorbed, its energy is shared by all the nucleons, and decay comes much later, with no memory of the beam direction.

## Precise statement

Consider the stripping reaction $A(d,p)B$, where $B$ is the target $A$ plus one neutron. Three facts characterize it.

**Energy.** The proton energy selects the final level. The Q value for leaving $B$ at excitation energy $E_x$ is

$$
Q=S_n(B)-B_d-E_x ,
$$

where $S_n(B)$ is the energy needed to remove a neutron from $B$ in its ground state and $B_d=2.2246\unit{MeV}$ is the binding energy of the deuteron. It follows from writing the reaction as "break the deuteron, then add the neutron".

**Angular momentum and parity.** If the neutron enters an orbit with orbital quantum number $l$, then

$$
|J_A-J_B|\le l\pm\tfrac12\le J_A+J_B,\qquad \pi_A\pi_B=(-1)^l ,
$$

where $J$ and $\pi$ are spins and parities. The first relation must hold for at least one choice of the sign, that is, for the total angular momentum $j=l\pm\tfrac12$ of the neutron.

**Angle.** In the plane-wave approximation derived below, the [cross section](../../particle-physics/overview/cross-sections.md) per unit solid angle varies as

$$
\frac{\dd\sigma}{\dd\Omega}\propto\left|j_l(qR)\right|^2,\qquad \vec q=\vec k_d-\frac{A}{A+1}\vec k_p .
$$

Here $j_l$ is the spherical [Bessel function](../../differential-equations/special-functions/bessel-functions.md), $R$ the distance from the centre at which the transfer takes place, $\vec k_d$ and $\vec k_p$ the wave vectors in the centre-of-mass frame, in $\mathrm{fm^{-1}}$, and $A$ the mass number of the target. The vector $\hbar\vec q$ is the momentum delivered with the neutron.

## Deriving the angular distribution

Quantum mechanics gives the transition amplitude as an overlap integral of the initial state, the interaction and the final state. Take the interaction $V_{np}$ between neutron and proton as the cause of the transfer. Let $\vec r_n$ and $\vec r_p$ be the positions relative to the centre of $A$, and set $\vec s=\vec r_p-\vec r_n$.

**Phases.** Describe the incoming deuteron by the plane wave $e^{\mathrm i\vec k_d\cdot(\vec r_n+\vec r_p)/2}$ times its internal wave function $\varphi_d(s)$. The outgoing proton moves relative to the centre of mass of $B$, which lies at $\vec r_n/(A+1)$. Its wave is $e^{\mathrm i\vec k_p\cdot[\vec r_p-\vec r_n/(A+1)]}$. Substitute $\vec r_p=\vec r_n+\vec s$ and collect the exponents of (incoming) times (outgoing)$^*$:

$$
\vec k_d\cdot\left(\vec r_n+\tfrac12\vec s\right)-\vec k_p\cdot\left(\tfrac{A}{A+1}\vec r_n+\vec s\right)=\vec q\cdot\vec r_n+\left(\tfrac12\vec k_d-\vec k_p\right)\cdot\vec s .
$$

**Separation.** The amplitude splits into two factors:

$$
M\propto\left[\int e^{\mathrm i(\vec k_d/2-\vec k_p)\cdot\vec s}\,V_{np}(s)\,\varphi_d(s)\,\dd^3s\right]\left[\int e^{\mathrm i\vec q\cdot\vec r}\,\psi_{lm}^*(\vec r)\,\dd^3r\right].
$$

The first contains only the deuteron and changes slowly with angle, because $V_{np}$ has a short range. The second contains the wave function $\psi_{lm}(\vec r)=u_l(r)\,Y_{lm}(\theta,\varphi)$ of the orbit that receives the neutron, where $Y_{lm}$ is a [spherical harmonic](../../differential-equations/special-functions/spherical-harmonics.md).

**Selecting $l$.** A plane wave is a sum of waves of definite angular momentum,

$$
e^{\mathrm i\vec q\cdot\vec r}=4\pi\sum_{l,m}\mathrm i^l\,j_l(qr)\,Y_{lm}^*(\vers q)\,Y_{lm}(\vers r).
$$

The harmonics are orthogonal, so the integral over directions keeps only the term with the $l$ of the orbit. What remains is $\int j_l(qr)\,u_l(r)\,r^2\dd r$.

**Surface.** A deuteron that penetrates the nucleus is usually broken up or absorbed and does not contribute to this channel. Far outside, $u_l$ falls off exponentially. The integral is therefore dominated by a shell near the surface, $r\approx R$, and is roughly proportional to $j_l(qR)$. Squaring gives the stated result, first obtained in a related form by S. T. Butler in 1950.

**Classical reading.** A neutron with momentum $\hbar q$ arriving at distance $R$ can bring at most the angular momentum $\hbar qR$. To deliver $l$ units one needs $qR\gtrsim l$. Small angles mean small $q$, so a transfer with large $l$ is suppressed in the forward direction and peaks at a larger angle.

![Left: a deuteron grazes oxygen-16, the neutron stays at the surface and the proton continues; below, the momentum triangle at 45 degrees, where the vector from the proton arrow, scaled by 16/17, to the deuteron arrow is q. Right: calculated proton angular distributions, peaked at zero degrees for l = 0 and near 49 degrees for l = 2](../../../figures/nuclear-physics/nuclear-reactions/stripping-angular-distributions.svg)

## Worked example: oxygen-17

Let $10\unit{MeV}$ deuterons strike oxygen-16 in the reaction $^{16}\mathrm O(d,p)^{17}\mathrm O$.

**Energies.** The neutron separation energy of $^{17}\mathrm O$ is $4.143\unit{MeV}$, so the ground state has $Q=4.143-2.225=1.919\unit{MeV}$. The level at $0.871\unit{MeV}$ has $Q=1.048\unit{MeV}$.

**Wave numbers.** In the centre-of-mass frame the initial kinetic energy is $10\times15.995/18.009=8.88\unit{MeV}$ and the final one, for the ground state, is $10.80\unit{MeV}$. With $k=\sqrt{2\mu T}/\hbar$ and $\mu$ the reduced mass, $k_d=0.872\unit{fm^{-1}}$ and $k_p=0.701\unit{fm^{-1}}$, so $\tfrac{16}{17}k_p=0.660\unit{fm^{-1}}$. The smallest momentum transfer, at $0°$, is $q=0.872-0.660=0.212\unit{fm^{-1}}$.

**The ground state.** Take $R=5\unit{fm}$, about $3\unit{fm}$ for the oxygen nucleus plus $2\unit{fm}$ for the extent of the deuteron. The first maximum of $j_2(x)^2$ is at $x=3.34$, which means $q=0.668\unit{fm^{-1}}$. The triangle gives

$$
\cos\theta=\frac{0.872^2+0.660^2-0.668^2}{2\times0.872\times0.660}=0.65,\qquad \theta\approx49°.
$$

**The excited state.** Its angular distribution is largest at $0°$ and has a first minimum near $46°$, where $qR=\pi$. This is the signature of $l=0$.

**What we learn.** Oxygen-16 has $J^\pi=0^+$. A transfer with $l=2$ gives positive parity and $J=\tfrac32$ or $\tfrac52$; one with $l=0$ gives $\tfrac12^+$. The known assignments are $\tfrac52^+$ for the ground state and $\tfrac12^+$ for the level at $0.871\unit{MeV}$. The ninth neutron of oxygen can thus sit in a $1d_{5/2}$ or a $2s_{1/2}$ orbit, as the *nuclear shell model* predicts.

## How much of a single-particle state?

A real level is rarely a pure "target plus one neutron in an orbit". The **spectroscopic factor** $S$ measures how closely it resembles one. For stripping,

$$
\left(\frac{\dd\sigma}{\dd\Omega}\right)_\text{exp}=\frac{2J_B+1}{2J_A+1}\,S\left(\frac{\dd\sigma}{\dd\Omega}\right)_\text{calc},
$$

where the calculated cross section assumes a pure orbit and is an average over the $2j+1$ orientations of the neutron's angular momentum. For an empty orbit outside a closed shell, $S=1$ in the ideal case. In pick-up, the spectroscopic factors of all the levels reached by emptying one orbit add up to the number of nucleons that it contained. When the strength of an orbit is spread over many levels, the individual factors show how.

## Checks

- **Q value.** Atomic masses give directly $2.014102+15.994915-1.007825-16.999132=0.002060\unit{u}$, that is $1.919\unit{MeV}$, in agreement with the value from separation energies.
- **Heavy target.** For $A\to\infty$, $\vec q\to\vec k_d-\vec k_p$, the ordinary difference of wave vectors.
- **Forward limit.** For small $x$, $j_l(x)\propto x^l$. Only $l=0$ survives when $q\to0$, as the classical argument suggests.

## Common mistakes and limits

- **Taking $l$ for the spin of the final level.** The shape gives $l$. The choice between $j=l+\tfrac12$ and $j=l-\tfrac12$ usually needs more information, such as measurements with polarized beams.
- **Trusting the plane waves quantitatively.** The Coulomb force and absorption distort the waves. Real peaks are shifted, by many degrees in some cases, and the zeros are filled in. Practical analyses use the *distorted-wave Born approximation*.
- **Treating $S$ as directly measured.** It is a ratio of a measurement to a model, and depends on the assumed potentials.
- **Drawing a sharp border.** Direct and compound mechanisms compete in the same reaction. Direct processes favour forward angles, low-lying final levels and higher beam energies; compound ones give distributions symmetric about $90°$ on average.

## Connections

The proton energies and the conversion to laboratory angles follow from [nuclear reaction kinematics](nuclear-reaction-kinematics.md). The spins and parities refer to the rules on the page on [nuclear spin](../nuclear-properties/nuclear-spin.md). *Compound nucleus reactions* describe the slow alternative. The orbits of the *nuclear shell model* and the gaps at the *magic numbers* are tested with data of the kind discussed here, and the *Born approximation* supplies the general form of the overlap integral.
