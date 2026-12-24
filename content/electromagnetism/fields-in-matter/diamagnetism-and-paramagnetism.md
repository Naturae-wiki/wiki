---
id: electromagnetism/fields-in-matter/diamagnetism-and-paramagnetism
title: Diamagnetism and paramagnetism
summary: 'Weak magnetic responses of materials: induced opposing moments and alignment of permanent moments.'
prerequisites:
- electromagnetism/fields-in-matter/h-field
tags: [electromagnetism, fields-in-matter, diamagnetism, paramagnetism, magnetic-susceptibility, curie-law]
aliases: [diamagnetismo e paramagnetismo, legge di Curie, funzione di Langevin]
references:
  - title: "Physics and measurements of magnetic materials"
    author: "S. Sgobba"
    url: https://arxiv.org/abs/1103.1069
    license: CC-BY-3.0
    note: "Checked the sign and origin of the two responses, that every atom has a diamagnetic part, and that nitrogen is diamagnetic and oxygen paramagnetic."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most materials seem not to notice a magnet at all. With a strong magnet and a sensitive balance, though, every one of them responds. Water, copper and bismuth are pushed gently away from the strong field. Aluminium and oxygen are drawn gently towards it. The first kind of response is called **diamagnetism**, the second **paramagnetism**.

Two mechanisms are at work. A magnetic field disturbs the motion of the electrons in *every* atom, and the disturbance amounts to a small extra current whose moment points against the field. That is diamagnetism. In some atoms the moments of the electrons do not cancel, and the atom is a tiny permanent magnet. The field tries to turn these magnets along itself, while thermal agitation keeps scrambling them. The slight alignment that survives is paramagnetism. Where permanent moments exist, their effect usually wins.

## The susceptibility

In both cases the [magnetization](magnetization.md) $\vec M$, in $\mathrm{A/m}$, is proportional to the [auxiliary field](h-field.md) $\vec H$, also in $\mathrm{A/m}$, as long as the field is not too strong:

$$
\vec M = \chi_m\vec H,\qquad \vec B = \mu_0(1 + \chi_m)\vec H
$$

The susceptibility $\chi_m$ is a pure number. It is negative for a diamagnet and positive for a paramagnet, and typical sizes for solids and liquids are $10^{-6}$ to $10^{-3}$. (Superconductors, with $\chi_m = -1$ in weak fields, work by a different mechanism.)

Since $|\chi_m|\ll1$, the field produced by the material itself is negligible. In what follows $\vec B$ is the applied field, the field acting on each atom is taken to be this same $\vec B$, and $\vec M \approx \chi_m\vec B/\mu_0$.

## Diamagnetism: every electron orbit precesses

Take an electron, of charge $-e$ and mass $m_e$, bound to an atom by a force $\vec F_0$ that is symmetric about an axis through the nucleus parallel to $\vec B$. With the field on,

$$
m_e\vec a = \vec F_0 - e\,\vec v\times\vec B
$$

Watch the same motion from axes that rotate about the nucleus with a constant angular velocity $\vec\Omega$. If $\vec v\,'$ and $\vec a\,'$ are velocity and acceleration in the rotating axes, kinematics gives $\vec v = \vec v\,' + \vec\Omega\times\vec r$ and

$$
\vec a = \vec a\,' + 2\,\vec\Omega\times\vec v\,' + \vec\Omega\times(\vec\Omega\times\vec r)
$$

Substitute, and keep only terms of first order in $B$ and $\Omega$. This drops the last term of $\vec a$ and the part $\vec\Omega\times\vec r$ of $\vec v$ in the magnetic force. Since $-\vec v\,'\times\vec B = \vec B\times\vec v\,'$,

$$
m_e\vec a\,' = \vec F_0 + \left(e\vec B - 2m_e\vec\Omega\right)\times\vec v\,'
$$

The bracket vanishes for

$$
\vec\Omega = \frac{e\vec B}{2m_e}
$$

Seen from axes turning at this rate, the electron moves as if there were no field. So to first order the only effect of the field is that the whole motion acquires an extra rotation at the **Larmor angular frequency** $eB/2m_e$, whatever the original motion was. (We assume that the field is switched on slowly, so that the undisturbed motion itself is not altered.)

An electron at distance $\rho$ from the axis, carried round at angular velocity $\Omega$, passes $\Omega/2\pi$ times a second. It amounts to a current $-e\Omega/2\pi$ round an area $\pi\rho^2$. The additional moment is

$$
\Delta\vec m = -\tfrac12e\rho^2\,\vec\Omega = -\frac{e^2\rho^2}{4m_e}\,\vec B
$$

The sign is the point: the change is opposed to the field for every orbit, in whichever sense it was travelled. Average over the electron cloud of a spherical atom: with $r$ the distance from the nucleus, $\langle\rho^2\rangle = \langle x^2 + y^2\rangle = \tfrac23\langle r^2\rangle$. For $N$ atoms per unit volume with $Z$ electrons each, $\vec M = NZ\Delta\vec m$ gives

$$
\chi_m = -\frac{\mu_0NZe^2\langle r^2\rangle}{6m_e}
$$

Temperature does not appear. For water, with $NZ = 3.34\times10^{29}\unit{m^{-3}}$ and $\sqrt{\langle r^2\rangle}$ equal to the Bohr radius, $5.29\times10^{-11}\unit m$, this gives $-5.5\times10^{-6}$. The measured value is about $-9\times10^{-6}$. The page on [diamagnetism](../../condensed-matter-physics/magnetism/diamagnetism.md) works through this case and the levitation of diamagnets.

## Paramagnetism: alignment against heat

Now let each atom carry a permanent moment of fixed magnitude $m$. In the field its energy is $-\vec m\cdot\vec B = -mB\cos\theta$, lowest when it points along the field. The energies involved are small. For $m$ equal to one Bohr magneton, $\mu_B = e\hbar/2m_e = 9.27\times10^{-24}\unit{J/T}$, and $B = 1\unit T$, the ratio of $mB$ to the thermal energy $k_BT$ at $300\unit K$ is $0.0022$. Alignment must therefore be slight, and its size is a matter of statistics.

Assume that the moments do not influence each other, are in equilibrium at temperature $T$, and may point in any direction (the classical picture). The probability of a direction is proportional to the Boltzmann factor $e^{mB\cos\theta/k_BT}$. Put $x = mB/k_BT$ and $u = \cos\theta$. Equal intervals of $u$ correspond to equal solid angles, so

$$
\langle\cos\theta\rangle = \frac{\int_{-1}^{1}u\,e^{xu}\,\dd u}{\int_{-1}^{1}e^{xu}\,\dd u}
$$

The denominator is $D(x) = (e^x - e^{-x})/x = 2\sinh x/x$, and the numerator is its derivative $D'(x)$. The ratio is therefore the derivative of $\ln D = \ln2 + \ln\sinh x - \ln x$:

$$
\langle\cos\theta\rangle = \coth x - \frac1x \equiv L(x),\qquad M = Nm\,L\!\left(\frac{mB}{k_BT}\right)
$$

$L$ is the **Langevin function**. For small $x$, $\coth x = 1/x + x/3 - \dots$, so $L \approx x/3$ and

$$
M \approx \frac{Nm^2B}{3k_BT}\quad\Rightarrow\quad \chi_m = \frac{\mu_0Nm^2}{3k_BT} = \frac CT
$$

This is **Curie's law**: the susceptibility is inversely proportional to the absolute temperature. $C$, in kelvin, is the *Curie constant* of the material.

**The quantum version.** In reality the component of the moment along the field takes only certain values. The simplest case is one unpaired electron spin per atom, with component $+\mu_B$ or $-\mu_B$. The two Boltzmann factors are $e^{\pm x}$ with $x = \mu_BB/k_BT$, so

$$
M = N\mu_B\,\frac{e^x - e^{-x}}{e^x + e^{-x}} = N\mu_B\tanh x,\qquad \chi_m \approx \frac{\mu_0N\mu_B^2}{k_BT}
$$

Again $1/T$. It agrees with the classical formula if $m^2$ is read as $3\mu_B^2$, the quantum value of the square of the whole moment: each of its three components has square $\mu_B^2$. For other atoms $m^2$ has other values, but Curie's law keeps its form.

![Left: fraction of the maximum magnetization against the ratio of magnetic to thermal energy, for classical moments (solid) and for spin one half (dashed). The dotted straight lines are Curie's law, valid only near the origin. Right: calculated susceptibility against temperature for a dilute salt with 2e27 spins one half per cubic metre (solid), which falls as 1/T, and for water (dashed), small, negative and here taken as constant](../../../figures/electromagnetism/fields-in-matter/langevin-and-curie.svg)

## Worked examples

**Oxygen gas.** The $\mathrm{O_2}$ molecule has two unpaired electrons with parallel spins, for which $m^2 = 8\mu_B^2$. At $20\,^\circ\mathrm C$ and $1.013\times10^5\unit{Pa}$ there are $N = P/k_BT = 2.50\times10^{25}$ molecules per cubic metre. Curie's law gives

$$
\chi_m = \frac{\mu_0N\cdot8\mu_B^2}{3k_BT} = 1.8\times10^{-6}
$$

a positive value, within about $10\%$ of the measured one. Nitrogen, whose electrons are all paired, is diamagnetic. The difference is used to measure the oxygen content of gases.

**How far from saturation?** For one spin per atom at $1\unit T$ and $300\unit K$, $M/N\mu_B = \tanh0.0022 = 0.0022$: the excess of aligned moments is two in a thousand. To reach $x = 1$ at room temperature would take $450\unit T$. At $1\unit K$, instead, $x = 0.67$ and $M/N\mu_B = 0.59$. Saturation belongs to low temperatures.

**The force.** A small sample of volume $V$ has moment $\vec m_\text{s} = \chi_mV\vec B/\mu_0$. The force on a dipole in a static field without currents is $(\vec m_\text{s}\cdot\nabla)\vec B$, and there $\nabla\times\vec B = 0$ implies $(\vec B\cdot\nabla)\vec B = \tfrac12\nabla B^2$. Hence

$$
\vec F = \frac{\chi_mV}{2\mu_0}\nabla B^2
$$

Paramagnets move towards strong field and diamagnets away from it, whichever pole is near. Take $B = 0.50\unit T$, falling by $50\unit{T/m}$, as close to a small strong magnet. On water ($\chi_m = -9\times10^{-6}$) the force is about $180\unit{N/m^3}$, or $2\%$ of its weight. In liquid oxygen, at $90\unit K$, there are $2.15\times10^{28}$ molecules per cubic metre, and Curie's law gives $\chi_m = 5\times10^{-3}$. Neighbouring molecules interact there, so this is only an estimate, but it makes the force several times the weight. Liquid oxygen does cling to the poles of a magnet.

## Metals

Curie's law assumes independent moments, each free to flip. The conduction electrons of a metal are not. By the exclusion principle most of them can't reverse their spin, because the state with opposite spin is already occupied. Only the small fraction near the highest occupied energy, about $T/T_F$ with $T_F$ the *Fermi temperature* of the [electron gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md), can respond. This factor cancels the $1/T$, and the result, *Pauli paramagnetism*, is weak and almost independent of temperature. Aluminium is an example. In copper the diamagnetism of the inner electrons outweighs it.

## Checks

- **Dimensions.** $\mu_0m^2$ is in $\mathrm{(T\,m/A)(A\,m^2)^2 = T\,A\,m^5 = J\,m^3}$, because $\mathrm{T\,A\,m^2 = J}$. Times $N$ and divided by $k_BT$ it is a pure number.
- **Strong field.** For $x\to\infty$, $L\to1$ and $\tanh x\to1$: all moments aligned, $M = Nm$ (or $N\mu_B$).
- **High temperature.** For $T\to\infty$ the paramagnetic part vanishes and only the diamagnetic one is left.
- **Field reversed.** Both functions are odd, so $\vec M$ reverses with $\vec B$.

## Common mistakes and limits

- **Dividing materials into diamagnetic *or* paramagnetic by mechanism.** Every material has the diamagnetic response. The label refers to the sign of the total.
- **Believing that a paramagnet stays magnetized.** Without the field the moments point at random again.
- **Using Curie's law at low temperature and high field.** It requires $mB\ll k_BT$. It also fails when the moments interact, which in iron leads to *ferromagnetism*.
- **Mixing tables.** Susceptibilities may be given per volume, per mass or per mole, and values in Gaussian units are smaller by $4\pi$ for the same material.
- **Trusting the classical picture too far.** Applied consistently, classical statistical mechanics gives *no* magnetism in equilibrium, a result known as the Bohr-van Leeuwen theorem. Stable atoms and permanent moments of fixed size are put in by hand here; quantum mechanics supplies them.

## Connections

The page calculates the number $\chi_m$ that [the auxiliary field H](h-field.md) introduced as a property of the material. The alignment of electric dipoles in a polar *dielectric* follows the same statistics. If each moment also feels its neighbours, Curie's law changes into the behaviour studied in *ferromagnetism*.
