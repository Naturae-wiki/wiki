---
id: quantum-mechanics/relativistic-quantum-mechanics/klein-paradox
title: Klein paradox
summary: Unexpectedly large transmission of relativistic particles through a high potential step, linked to pair creation.
prerequisites:
  - quantum-mechanics/relativistic-quantum-mechanics/dirac-equation
tags: [quantum-mechanics, relativistic-quantum-mechanics, klein-paradox, pair-creation, scattering]
aliases: [paradosso di Klein]
references:
  - title: Klein paradox
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Klein_paradox
    license: CC-BY-SA-4.0
    note: Checked the 1929 origin, Bohr's and Sauter's roles, the negative wave vector behind the step, full transmission for zero mass, the pair-creation reading and the graphene experiments.
  - title: Klein–Gordon equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Klein%E2%80%93Gordon_equation
    license: CC-BY-SA-4.0
    note: Checked that for spin zero a very high step gives reflection above one and negative transmission, explained by pair creation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In non-relativistic quantum mechanics a potential step higher than the particle's energy reflects it completely, and behind the step the wave dies out. Oskar Klein applied the Dirac equation to the same problem in 1929 and found something different. If the step is higher than the kinetic energy by more than twice the rest energy, the electron passes through, and making the step still higher does not stop it. The puzzle is resolved by pair creation: such a strong potential produces electrons and positrons, so the problem is no longer about one particle.

## The idea in words

A free Dirac electron has two bands of allowed energies: above $+mc^2$ and below $-mc^2$, with a gap of width $2mc^2$ between them. A potential energy $V_0$ lifts both bands by $V_0$. Behind a moderate step, the energy of the incoming electron falls in the lifted gap, where no travelling wave exists, and the electron is reflected.

If the step is high enough, the *lower* band behind it is lifted to the height of the incoming energy. There are travelling waves again, and the electron can leave through them. These states belong to the negative-energy band, which in Dirac's picture is a sea already filled with electrons. What looks like the passage of an electron is connected with holes in the sea, that is, with positrons, which a high step for electrons attracts.

![Left: allowed energies before and behind a step of five rest energies; the arrow shows an electron of total energy two rest energies meeting the lifted lower band. Right: transmission probability of this electron against the step height, with a gap of total reflection between one and three rest energies](../../../figures/quantum-mechanics/relativistic-quantum-mechanics/klein-step-bands-and-transmission.svg)

## Precise statement

An electron of mass $m$ and total energy $E>mc^2$, rest energy included, moves along $x$ towards the step

$$
V(x)=\begin{cases}0&x<0\\V_0&x>0\end{cases}
$$

where $V_0>0$ is a potential energy in joules. Let $p>0$ be the momentum in front of the step, and define the number $q$ from the momentum relation behind it:

$$
cp=\sqrt{E^2-m^2c^4},\qquad cq=\sqrt{(E-V_0)^2-m^2c^4} .
$$

The step has three regimes:

- $V_0<E-mc^2$: $q$ is real, and the electron is partly transmitted into the upper band;
- $E-mc^2<V_0<E+mc^2$: $q$ is imaginary, and reflection is total;
- $V_0>E+mc^2$, the **Klein region**: $q$ is real again.

Outside the middle regime the transmission and reflection probabilities, defined as ratios of currents, are

$$
T=\frac{4\kappa}{(1+\kappa)^2},\qquad R=\left(\frac{1-\kappa}{1+\kappa}\right)^2,\qquad
\kappa=\frac{q}{p}\,\left|\frac{E+mc^2}{E-V_0+mc^2}\right| .
$$

Here $\kappa$ is a dimensionless ratio, and $R+T=1$.

## Derivation

**A two-component problem.** We use the [Dirac equation](dirac-equation.md) with metric $(+,-,-,-)$ and the Dirac representation. For motion along $x$ the matrix $\alpha_x$ links the first component of the spinor only to the fourth. Call them $\varphi$ and $\chi$. The other pair obeys the same equations, so the spin plays no role. With $\hat p=-\mathrm i\hbar\,\dd/\dd x$, stationary states satisfy

$$
(E-V-mc^2)\,\varphi=c\hat p\,\chi,\qquad (E-V+mc^2)\,\chi=c\hat p\,\varphi .
$$

A plane wave $e^{\mathrm ikx/\hbar}$ in a region of constant $V$ has $\chi/\varphi=ck/(E-V+mc^2)$. The density is $|\varphi|^2+|\chi|^2$ and the current is $j=2c\,\mathrm{Re}(\varphi^*\chi)$.

**Which wave moves to the right?** Behind the step $(E-V_0)^2=c^2k^2+m^2c^4$, so the group velocity is

$$
v=\frac{\dd E}{\dd k}=\frac{c^2k}{E-V_0} .
$$

In the Klein region $E-V_0<0$. Velocity and momentum point in *opposite* directions. The transmitted wave must move away from the step, so it has $k=-q$. Its component ratio is

$$
b=\frac{-cq}{E-V_0+mc^2}=\frac{cq}{V_0-E-mc^2}>0 .
$$

**Matching.** In front of the step, let $a=cp/(E+mc^2)$. An incident wave of unit amplitude and a reflected one of amplitude $r$ have $\varphi=1+r$ and $\chi=a(1-r)$ at $x=0$. The transmitted wave of amplitude $t$ has $\varphi=t$ and $\chi=bt$. The Dirac equation is of first order, so a finite jump of $V$ leaves both components continuous. There is no condition on derivatives. Thus

$$
1+r=t,\quad a(1-r)=bt\quad\Longrightarrow\quad r=\frac{a-b}{a+b},\qquad t=\frac{2a}{a+b} .
$$

**Probabilities.** The incident, reflected and transmitted currents are $2ca$, $-2ca\,r^2$ and $2cb\,t^2$. With $\kappa=b/a$ we get $R=r^2$ and $T=\kappa t^2=4\kappa/(1+\kappa)^2$. In the first regime $k=+q$ and the same formulas hold. In the middle regime $b$ is imaginary, $|a-b|=|a+b|$ and $R=1$.

**A step without limit.** As $V_0\to\infty$, $q/(V_0-E-mc^2)\to1/c$ and $\kappa\to1/a$. Using $1+a^2=2E/(E+mc^2)$,

$$
T\to\frac{4a}{(1+a)^2}=\frac{2cp}{E+cp} .
$$

This is not zero. For a fast electron, $cp\approx E$, it approaches 1.

## Worked example

Take $E=2mc^2=1.022\unit{MeV}$ and $V_0=5mc^2=2.555\unit{MeV}$. The step exceeds $E+mc^2=3mc^2$, so we are in the Klein region. In units of $mc^2$:

- $cp=\sqrt{4-1}=1.732$ and $a=1.732/3=0.577$;
- $cq=\sqrt{(-3)^2-1}=2.828$ and $b=2.828/(5-2-1)=1.414$;
- $\kappa=1.414/0.577=2.449$, so $T=9.798/11.90=0.823$ and $R=0.177$.

The transmitted wave moves at $cq/|E-V_0|=0.943$ of the speed of light. For an infinite step $T=2\times1.732/3.732=0.928$. The Schrödinger equation gives $T=0$ for every step above the kinetic energy $mc^2$.

## The resolution: pairs

A state at the energy $E$ exists on both sides of the step when $mc^2<E<V_0-mc^2$, which is possible only if $V_0>2mc^2$. The electrons of the filled sea on the right then have the same energy as empty states on the left. They can cross the step with the probability $T$, by the same matching calculation run from right to left. Each one that crosses becomes a real electron on the left and leaves a hole on the right. The hole is a positron moving away from the step. The kinetic energies of the pair add up to

$$
(E-mc^2)+(V_0-E-mc^2)=V_0-2mc^2 ,
$$

which is the work done by the potential minus the cost of two rest energies.

So the step emits pairs even when nothing is sent against it. The sea picture also shows what happens to an incident electron. The states behind the step at its energy are occupied, and the *Pauli exclusion principle* allows only one electron in each outgoing state. In the outgoing state on the left, the incident electron contributes $R$ and the sea contributes $T$, in total $R+T=1$. One electron always comes back, and the presence of the incident electron merely blocks the emission of a pair in that state. The large $T$ of the one-particle calculation is really the probability, for each incoming state of the sea, that a pair is created. Quantum field theory reaches this conclusion without a sea.

## Checks

**Dimensions.** $a$, $b$ and $\kappa$ are ratios of energies.

**No step.** For $V_0=0$, $q=p$, $\kappa=1$ and $T=1$.

**Zero mass.** With $m=0$, $\kappa=1$ for every $V_0$, and transmission is perfect. For a massless particle moving along $x$ no reflected state can be reached, because $V$ does not couple the solutions that move right and left.

**A smooth step.** Let the potential rise linearly over a distance $d$, with force $V_0/d$. The electron must cross the region where $|E-V|<mc^2$, in which the wave decays. The semiclassical tunneling factor is

$$
T\approx\exp\left[-\frac{2}{\hbar c}\int\sqrt{m^2c^4-(E-V)^2}\,\dd x\right]=\exp\left(-\pi\,\frac{mc^2}{V_0}\,\frac{d}{\hbar/mc}\right),
$$

since the integral is the area of a half disc of radius $mc^2$, times $d/V_0$. The reduced Compton wavelength is $\hbar/mc=3.86\times10^{-13}\unit{m}$. For $V_0=5mc^2$ and $d=5\hbar/mc$ this gives $0.043$, and a numerical solution of the Dirac equation gives $0.044$. For $d=1\unit{nm}$ it is about $10^{-707}$. The effect needs a step that is sharp on the scale of the Compton wavelength, and this is why it is not seen in ordinary laboratory fields.

## Common mistakes

- **Choosing $k=+q$ in the Klein region.** That wave moves towards the step. The formulas would then give $R>1$ and $T<0$, a form in which the paradox is often stated.
- **Requiring a continuous derivative.** That rule belongs to second-order equations such as Schrödinger's.
- **Calling it ordinary tunneling.** Behind the step the wave does not decay. It is a travelling wave of the other band.
- **Carrying the result over to spin zero.** For the [Klein-Gordon equation](klein-gordon-equation.md) $R>1$ is found even with the correct direction of motion. The transmitted charge has the opposite sign, and bosons in the incident state enhance pair creation instead of blocking it.

## Limits and connections

A step of infinite sharpness is an idealization. Niels Bohr suspected that it was the cause of the effect, and Fritz Sauter confirmed that a gradual rise suppresses it. The one-particle Dirac equation is reliable while potentials change by much less than $2mc^2$ over a Compton wavelength.

The electrons of graphene behave at low energy like massless Dirac particles in two dimensions, with a speed far below $c$. At normal incidence they should cross a potential step without reflection, and experiments on graphene junctions reported in 2009 support this. No electron-positron pairs are involved there: the lower band is the filled valence band of the material. In a one-electron atom, a similar breakdown of the one-particle theory appears for very strong nuclear charge, as discussed in *Fine structure from Dirac theory*.
