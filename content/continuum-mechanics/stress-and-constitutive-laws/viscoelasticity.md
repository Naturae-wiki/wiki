---
id: continuum-mechanics/stress-and-constitutive-laws/viscoelasticity
title: "Viscoelasticity"
summary: "Materials that combine elastic and viscous response, modeled by Maxwell and Kelvin-Voigt elements."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/elastic-moduli]
tags: [continuum-mechanics, viscoelasticity, creep, stress-relaxation, maxwell-model, polymers]
aliases: [viscoelasticità, modello di Maxwell, modello di Kelvin-Voigt]
references:
  - title: "Viscoelasticity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Viscoelasticity"
    license: "CC-BY-SA-4.0"
    note: "Checked the strengths and failures of the Maxwell, Kelvin-Voigt and standard linear models in creep and relaxation, and the examples of viscoelastic materials."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Roll a lump of silicone putty into a ball and drop it: it bounces. Leave the same ball on a table for an hour: it spreads into a puddle. Over a hundredth of a second the material is an elastic solid, over an hour it is a liquid. Nothing in it has changed except the time it was given to respond.

An elastic solid remembers its original shape for ever; its stress depends only on the present strain. A viscous liquid has no memory of shape at all; its stress depends only on the present *rate* of strain. A **viscoelastic** material lies between the two: it stores part of the work done on it and dissipates the rest, and its stress depends on the history of the strain. Polymers, biological tissues, hot metals and, over geological times, rocks behave in this way.

## Springs and dashpots

Consider a simple shear, with shear stress $\sigma=\sigma_{12}$, in pascals, and shear strain $\gamma=2\varepsilon_{12}$, a pure number. The two ideal responses are

$$
\sigma=G\,\gamma\quad\text{(elastic)},\qquad\sigma=\eta\,\dot\gamma\quad\text{(viscous)},
$$

where $G$ is the shear [modulus](elastic-moduli.md), in $\mathrm{Pa}$, and $\eta$ the viscosity, in $\mathrm{Pa\,s}$. The dot is a time derivative. One pictures the first as a spring and the second as a **dashpot**, a piston in oil. The ratio $\eta/G$ is a time, and it is the only time that one spring and one dashpot can produce.

The models below connect these elements in series or in parallel. They assume small strains, uniform stress, constant temperature and a **linear** response: doubling the history of the stress doubles that of the strain. For a pull with free sides the same equations hold with Young's modulus $Y$ in place of $G$ and a corresponding viscosity. The springs and dashpots are not parts of the material. They are a way to write differential equations that never create energy.

Two experiments tell the models apart:

- **stress relaxation**: impose a strain $\gamma_0$ suddenly, keep it, and watch the stress;
- **creep**: impose a stress $\sigma_0$ suddenly, keep it, and watch the strain.

## Maxwell: spring and dashpot in series

In series both elements carry the same stress and their strains add, $\gamma=\gamma_s+\gamma_d$. Differentiate, and insert $\dot\gamma_s=\dot\sigma/G$ and $\dot\gamma_d=\sigma/\eta$:

$$
\dot\gamma=\frac{\dot\sigma}{G}+\frac{\sigma}{\eta} .
$$

**Relaxation.** For $t>0$ the strain is constant, so $\dot\sigma=-(G/\eta)\,\sigma$. The sudden step is taken entirely by the spring, because a dashpot would need an infinite stress to jump. The initial stress is therefore $G\gamma_0$, and

$$
\sigma(t)=G\gamma_0\,e^{-t/t_M},\qquad t_M=\frac{\eta}{G} .
$$

$t_M$ is the **Maxwell time**. The spring slowly hands its strain over to the dashpot until no stress is left.

**Creep.** With $\sigma=\sigma_0$ constant, the spring gives a jump $\sigma_0/G$ and the dashpot a steady flow:

$$
\gamma(t)=\frac{\sigma_0}{G}+\frac{\sigma_0}{\eta}\,t .
$$

The strain never stops growing. The Maxwell model describes a *liquid* that is elastic at short times.

## Kelvin-Voigt: spring and dashpot in parallel

In parallel both elements have the same strain and their stresses add:

$$
\sigma=G\,\gamma+\eta\,\dot\gamma .
$$

**Creep.** With $\sigma=\sigma_0$ and $\gamma(0)=0$, because the dashpot forbids a jump, the difference $\sigma_0/G-\gamma$ decays exponentially:

$$
\gamma(t)=\frac{\sigma_0}{G}\left(1-e^{-t/t_K}\right),\qquad t_K=\frac{\eta}{G} .
$$

The elastic strain is reached, but late; after unloading it disappears with the same delay. This is a *solid* with internal friction. Its relaxation is unphysical, though: a sudden strain needs an infinite stress for an instant, and after it the stress is $G\gamma_0$ for ever. Neither two-element model describes a real solid in both experiments: Maxwell's flows without end in creep, and Kelvin-Voigt's cannot take a sudden strain.

## Three elements: the standard linear solid

Put a spring $G_\infty$ in parallel with a Maxwell arm made of a spring $G_1$ and a dashpot $\eta$. The stresses add, so after a sudden strain $\gamma_0$

$$
\sigma(t)=G(t)\,\gamma_0,\qquad G(t)=G_\infty+G_1\,e^{-t/t_M},\qquad t_M=\frac{\eta}{G_1} .
$$

$G(t)$ is the **relaxation modulus**. It falls from $G_0=G_\infty+G_1$ to $G_\infty$.

For creep, let $\sigma_1$ be the stress in the arm. Then $\sigma_0=G_\infty\gamma+\sigma_1$, so $\sigma_1=\sigma_0-G_\infty\gamma$ and $\dot\sigma_1=-G_\infty\dot\gamma$. Insert both in the Maxwell equation $\dot\gamma=\dot\sigma_1/G_1+\sigma_1/\eta$ and collect $\dot\gamma$:

$$
\left(1+\frac{G_\infty}{G_1}\right)\dot\gamma=\frac{\sigma_0-G_\infty\gamma}{\eta}
\quad\Rightarrow\quad
\gamma(t)=\frac{\sigma_0}{G_\infty}\left(1-\frac{G_1}{G_\infty+G_1}\,e^{-t/t_c}\right),\qquad t_c=t_M\,\frac{G_\infty+G_1}{G_\infty} .
$$

The amplitude of the exponential was fixed by the initial jump $\gamma(0)=\sigma_0/(G_\infty+G_1)$, taken by the two springs together. Creep is always slower than relaxation, $t_c>t_M$: the constants measured in the two experiments are not the same number.

![Response of three models, computed. Left: stress after a sudden strain that is then held. Right: strain under a constant stress. The Maxwell model (dashed) loses all its stress and flows without end; the Kelvin-Voigt model (dotted) keeps its stress and approaches a final strain without any initial jump; the standard linear solid (full line) has both an instantaneous and a delayed response. All are scaled to the long-time elastic value, except Maxwell, which has none and is scaled to its spring](../../../figures/continuum-mechanics/stress-and-constitutive-laws/creep-and-relaxation-models.svg)

**Any history.** Because the response is linear, a strain that changes in many small steps $\dd\gamma$ at the times $t'$ gives the sum of the relaxations of all the steps:

$$
\sigma(t)=\int_{-\infty}^{t}G(t-t')\,\dot\gamma(t')\,\dd t' .
$$

This is **Boltzmann's superposition**. Real polymers need a $G(t)$ with many exponentials, spread over many decades of time.

## Oscillating strain: storage and loss

Let $\gamma=\gamma_0\sin\omega t$. After the initial transient, a linear material answers at the same frequency with a phase lead:

$$
\sigma=\gamma_0\left(G'\sin\omega t+G''\cos\omega t\right).
$$

$G'$ is the **storage modulus**, in phase with the strain, and $G''$ the **loss modulus**, in phase with its rate. For a Maxwell element insert this in its equation, in the form $\dot\sigma+\sigma/t_M=G\dot\gamma$. The coefficients of $\sin\omega t$ and $\cos\omega t$ must match separately: $-\omega G''+G'/t_M=0$ and $\omega G'+G''/t_M=G\omega$. Solving,

$$
G'=G\,\frac{\omega^2t_M^2}{1+\omega^2t_M^2},\qquad G''=G\,\frac{\omega t_M}{1+\omega^2t_M^2} .
$$

For the standard linear solid, $G$ becomes $G_1$ and $G_\infty$ is added to $G'$. In one cycle the work done per unit volume is $\int\sigma\dot\gamma\,\dd t=\pi\gamma_0^2\,G''$, since only the cosine term survives. It is turned into heat. The ratio $\tan\delta=G''/G'$, the **loss tangent**, compares dissipation with storage. The loss modulus of one element is greatest at $\omega t_M=1$. Much faster, the dashpot has no time to move; much slower, it moves with almost no force.

## Worked examples

**A rubber seal.** Take a standard linear solid with assumed values $G_\infty=0.40\unit{MPa}$, $G_1=0.60\unit{MPa}$ and $t_M=10\unit{s}$. Sheared suddenly by $\gamma_0=0.20$ and held, it has a stress of $0.200\unit{MPa}$ at once, $0.124\unit{MPa}$ after $10\unit{s}$ and $0.080\unit{MPa}$ after a minute. Loaded instead with a constant $0.10\unit{MPa}$, it jumps to $\gamma=0.10$ and creeps towards $0.25$ with $t_c=10\cdot1.0/0.40=25\unit{s}$, passing $0.195$ at $t=25\unit{s}$.

Shaken with $\gamma_0=0.10$ at $\omega=0.10\unit{s^{-1}}$ (one cycle a minute), it has $G'=0.70\unit{MPa}$ and $G''=0.30\unit{MPa}$, so each cycle dissipates $\pi\cdot0.10^2\cdot3.0\times10^5=9.4\unit{kJ/m^3}$. At $1\unit{Hz}$, $G'=1.00$ and $G''=0.0095\unit{MPa}$: a stiffer and much springier material, with a loss of only $0.30\unit{kJ/m^3}$ a cycle.

**The Earth's mantle.** Take round values $G=70\unit{GPa}$ and $\eta=10^{21}\unit{Pa\,s}$, the usual order of magnitude for the mantle's viscosity. Treated as a Maxwell body, it has $t_M=10^{21}/(7\times10^{10})=1.4\times10^{10}\unit{s}$, about $450$ years. Seismic waves, with periods of seconds or minutes, see an elastic solid. Over millions of years the same rock flows.

## Checks

- **Dimensions.** $\eta/G$ is $\mathrm{Pa\,s/Pa}=\mathrm s$; $G''\gamma_0^2$ is $\mathrm{Pa}=\mathrm{J/m^3}$.
- **Limits of the standard solid.** $G_\infty\to0$ gives the Maxwell relaxation, and $t_c\to\infty$: creep without end. With $G_1\to\infty$ at fixed $\eta$, $t_c\to\eta/G_\infty$ and the initial jump vanishes: Kelvin-Voigt.
- **Slow Maxwell limit.** For $\omega t_M\ll1$, $G''\approx G\omega t_M=\eta\omega$ and $G'$ is negligible: a Newtonian liquid.

## Common mistakes and limits

- **Calling a material solid or liquid without giving a time.** What matters is the ratio of the relaxation time to the time of observation, the *Deborah number*.
- **Confusing viscoelasticity with plasticity.** A plastic material keeps a permanent strain once a threshold of stress is passed. A linear viscoelastic one has no threshold, and a viscoelastic solid recovers in the end.
- **Quoting "the" modulus of a polymer** without temperature and rate. Both can change it by orders of magnitude.
- **Using a single relaxation time** outside the range where it was fitted.
- **Applying linear models at large strain.** Then the response to two steps is no longer the sum of the responses.

## Connections

The page adds time to the [elastic moduli](elastic-moduli.md). Its equations are those of the [damped oscillator](../../mechanics/oscillations/damped-oscillator.md) without the mass, and a Kelvin-Voigt spring that carries a mass is exactly that oscillator. The relaxation of [polymers](../../condensed-matter-physics/soft-matter/polymers.md) comes from their long, entangled chains. *Plasticity* describes the other way in which solids fail to return to their shape.
