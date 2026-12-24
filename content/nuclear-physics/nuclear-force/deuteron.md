---
id: nuclear-physics/nuclear-force/deuteron
title: Deuteron
summary: The only bound two-nucleon system, whose properties reveal the spin dependence and tensor character of the nuclear force.
prerequisites: [nuclear-physics/nuclear-properties/nuclear-binding-energy]
tags: [nuclear-physics, deuteron, nuclear-force, tensor-force, square-well]
aliases: [deutone, deuterone]
references:
  - title: Deuterium
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Deuterium
    license: CC-BY-SA-4.0
    note: Checked binding energy, spin and parity, magnetic and quadrupole moments, charge radius, the mostly l = 0 state with some l = 2, and the unbound singlet.
  - title: Nuclear force
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_force
    license: CC-BY-SA-4.0
    note: Checked that the force depends on spin and has a tensor component, and that the quadrupole moment of the deuteron was found in 1939.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The deuteron is the nucleus of deuterium, or heavy hydrogen: one proton and one neutron. It is the only bound system of two nucleons, and it has no bound excited state. For the nuclear force it plays the part that the hydrogen atom plays for the electric force, as the simplest system in which the force can be studied. It offers far less information than hydrogen, a handful of numbers instead of a spectrum, but each number says something definite.

## The idea in words

Three facts organize the page.

First, the deuteron is barely bound. Its [binding energy](../nuclear-properties/nuclear-binding-energy.md) is about $1.1\unit{MeV}$ per nucleon, against about $8\unit{MeV}$ in most nuclei. A weakly bound quantum state spreads far beyond the force that holds it, so the two nucleons spend most of their time out of each other's reach.

Second, it exists only with the spins of proton and neutron parallel. The nuclear force must therefore depend on spin.

Third, it is slightly elongated along its spin. A force that depends only on distance would give a spherical ground state, so part of the nuclear force depends on the direction of the line joining the nucleons relative to their spins. This part is called the **tensor force**.

## Measured properties

| Property | Value |
|---|---|
| Binding energy $B$ | $2.2246\unit{MeV}$ |
| Spin and parity $J^\pi$ | $1^+$ |
| Magnetic dipole moment $\mu_d$ | $0.8574\,\mu_N$ |
| Electric quadrupole moment $Q$ | $0.286\unit{fm^2}$ |
| Charge radius (root mean square) | $2.13\unit{fm}$ |

Here $\mu_N=e\hbar/2m_p$ is the nuclear magneton, with $e$ the elementary charge and $m_p$ the proton mass. The total angular momentum $\vec J=\vec L+\vec S$ combines the total spin $\vec S$ of the two nucleons with their relative orbital angular momentum $\vec L$. The quantum number $S$ is $1$ (parallel spins, *triplet*) or $0$ (antiparallel, *singlet*).

**Which $L$ and $S$ are allowed?** The parity of the relative motion is $(-1)^L$, and it is positive, so $L$ is even. To reach $J=1$ with $S=0$ one would need $L=1$, which is odd. Hence $S=1$, and then $J=1$ allows $L=0,1,2$, of which only the even values survive. The state is a mixture of $L=0$ (S wave) and $L=2$ (D wave).

## Size and depth from the binding energy

Neglect the D wave for now and describe the force by a square well: potential energy $V=-V_0$ when the distance $r$ between the nucleons is below $R$, and zero beyond. Relative motion has the reduced mass $\mu=m_pm_n/(m_p+m_n)$, for which $\hbar^2/2\mu=41.47\unit{MeV\,fm^2}$. For $L=0$ write the wave function as $u(r)/r$, up to a constant. The Schrödinger equation with energy $-B$ becomes

$$
-\frac{\hbar^2}{2\mu}\,u''+V(r)\,u=-B\,u,\qquad u(0)=0 ,
$$

where $u(0)=0$ keeps the wave function finite at the centre, and $u^2\,\dd r$ is proportional to the probability of a distance between $r$ and $r+\dd r$.

Inside, the solution that vanishes at the origin is $u=A\sin Kr$, with $K=\sqrt{2\mu(V_0-B)}/\hbar$. Outside, the solution that does not grow is

$$
u=D\,e^{-\gamma r},\qquad \gamma=\frac{\sqrt{2\mu B}}{\hbar}=0.2316\unit{fm^{-1}},\qquad \frac1\gamma=4.32\unit{fm}.
$$

The constants $A$ and $D$ are eliminated by requiring $u'/u$ to be continuous at $R$:

$$
K\cot KR=-\gamma .
$$

The right-hand side is negative, so $KR$ lies between $\pi/2$ and $\pi$: the wave must have just turned over before the edge, in order to join a falling exponential. If $B\to0$ then $KR\to\pi/2$, so a well binds only if

$$
V_0>\frac{\hbar^2}{2\mu}\left(\frac{\pi}{2R}\right)^2 .
$$

## Worked example

Take $R=2.10\unit{fm}$. The minimum depth for binding is $41.47\times(0.7480)^2=23.2\unit{MeV}$. Solving the matching condition numerically for the measured $B$ gives $V_0=33.7\unit{MeV}$. As a check, $K=\sqrt{(33.73-2.22)/41.47}=0.8717\unit{fm^{-1}}$, so $KR=1.8305$ and $K\cot KR=0.8717\times(-0.2657)=-0.2316\unit{fm^{-1}}$, as required.

**Where are the nucleons?** The integral of $u^2$ is $A^2\left(\frac R2-\frac{\sin2KR}{4K}\right)$ inside and $A^2\sin^2(KR)/2\gamma$ outside. The brackets give $1.192\unit{fm}$ and $2.016\unit{fm}$. The probability of finding the nucleons beyond the range of the force is $2.016/3.209=63\%$.

**How large is it?** The root-mean-square distance in this state is $3.89\unit{fm}$. Each nucleon is at half that distance from the centre of mass, so the predicted radius is $1.95\unit{fm}$. The measured charge radius is larger, because the proton has its own radius of $0.84\unit{fm}$. Combining the two in quadrature gives $\sqrt{1.95^2+0.84^2}=2.12\unit{fm}$, close to the measured value.

**Energies.** The mean potential energy is $-33.73\times1.192/3.209=-12.5\unit{MeV}$ and the mean kinetic energy is $+10.3\unit{MeV}$. The binding energy is the small remainder of two large, nearly cancelling terms.

![Left: radial function of the deuteron in a square well of radius 2.1 fm. It turns over just inside the edge and then decays with length 4.32 fm; 63 percent of the probability lies outside the well. Right: for parallel spins the tensor force attracts when the nucleons are placed end to end along the spin and repels when they are side by side](../../../figures/nuclear-physics/nuclear-force/deuteron-wave-and-tensor-force.svg)

## The force depends on spin

If the force ignored spin, the proton and neutron would bind equally well with antiparallel spins and there would be a second state with $J=0$. None exists. In a well of the same radius, the depth for antiparallel spins must be below $23.2\unit{MeV}$, at least 30% less than the $33.7\unit{MeV}$ found for parallel spins.

This also explains why two neutrons or two protons do not bind. The exclusion principle requires the state of two identical nucleons to change sign when they are exchanged. The S wave is symmetric in space, so the spins must be in the antisymmetric singlet, the combination that is not bound even for a proton and a neutron.

## The tensor force and the D wave

**Quadrupole moment.** An S wave is spherical and would have $Q=0$. The positive measured $Q$ means a charge distribution stretched along the spin. The scale is set by the mean square distance of the proton from the centre, about $3.8\unit{fm^2}$ in the well model, so $Q$ corresponds to a deformation of several percent.

The simplest potential that can mix $L=0$ and $L=2$ is $V_T(r)\,S_{12}$, with

$$
S_{12}=3(\vec\sigma_1\cdot\vers r)(\vec\sigma_2\cdot\vers r)-\vec\sigma_1\cdot\vec\sigma_2 .
$$

Here $\vec\sigma_1$ and $\vec\sigma_2$ are the Pauli spin operators of the nucleons (twice the spin in units of $\hbar$), $\vers r$ is the unit vector from one to the other, and $V_T$ is a function of distance. Like the quadrupole itself it is built from a [tensor of rank two](../../quantum-mechanics/angular-momentum/tensor-operators.md). Take both spins up along $z$. If $\vers r$ is along $z$, the mean value of $S_{12}$ is $3-1=2$; if $\vers r$ is perpendicular to $z$, it is $0-1=-1$. The elongated shape requires the first arrangement to be favoured, so $V_T$ is predominantly negative.

**Magnetic moment.** The same mixture shows up here. Only the proton's orbital motion carries a current, and the proton has half of the relative orbital angular momentum. In units of $\mu_N$ and $\hbar$,

$$
\mu_d=(\mu_p+\mu_n)\,\langle S_z\rangle+\tfrac12\langle L_z\rangle ,
$$

evaluated for $J_z=1$, where $\mu_p=2.7928$ and $\mu_n=-1.9130$. The coefficient of $S_z$ is right because $S_z=1$ must give the sum of the two moments. In the S wave, $\langle S_z\rangle=1$ and $\langle L_z\rangle=0$, giving $0.8798$. In the D wave the projection onto $\vec J$ gives

$$
\langle S_z\rangle=\frac{J(J+1)+S(S+1)-L(L+1)}{2(J+1)}=\frac{2+2-6}{4}=-\frac12,\qquad \langle L_z\rangle=1-\langle S_z\rangle=\frac32 ,
$$

so the moment would be $-0.4399+0.75=0.3101$. Neither operator connects $L=0$ with $L=2$, so there are no cross terms. If $P_D$ is the D-wave probability,

$$
0.8574=0.8798\,(1-P_D)+0.3101\,P_D\quad\Rightarrow\quad P_D=0.039 .
$$

About 4% of D wave accounts for the moment.

## Checks

- **Dimensions.** $\sqrt{2\mu B}$ is a momentum, and a momentum divided by $\hbar$ is an inverse length, as $\gamma$ must be.
- **Weak-binding limit.** As $B\to0$, $1/\gamma\to\infty$: the state becomes arbitrarily large and the well radius stops mattering. This is why such a crude model gives a good size.
- **Changing the model.** With $R=1.70\unit{fm}$ the depth becomes $48.1\unit{MeV}$ but the predicted radius only changes from $1.95$ to $1.86\unit{fm}$. The binding energy fixes a combination of depth and radius, not each separately.

## Common mistakes and limits

- **Picturing two touching spheres.** The mean separation is well beyond the range of the force.
- **Blaming electric repulsion for the missing two-proton nucleus.** Two neutrons have no electric repulsion, and they do not bind either. The reason is the spin dependence.
- **Taking 4% as a measured quantity.** The estimate ignores currents due to exchanged mesons and relativistic effects, of a size comparable with the small difference being explained. $P_D$ depends on the model of the force; modern potentials give about 4 to 6%.
- **Taking the well literally.** Real nucleons repel at short distance, and in realistic forces the tensor coupling to the D wave supplies much of the binding.

## Connections

The matching condition is that of the *finite square well* in one dimension, restricted to odd states. The same well, with the depth found here, predicts how neutrons scatter from protons, the subject of *nucleon-nucleon scattering*. In the language of *isospin in nuclei* the deuteron is the state of isospin zero. The tensor force finds its origin in the exchange of pions, discussed with the *Yukawa potential*. The rules for combining angular momenta are those of [nuclear spin](../nuclear-properties/nuclear-spin.md).
