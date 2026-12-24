---
id: electromagnetism/fields-in-matter/ferromagnetism
title: Ferromagnetism
summary: Spontaneous magnetization, hysteresis and domains in materials such as iron.
prerequisites:
- electromagnetism/fields-in-matter/h-field
tags: [electromagnetism, fields-in-matter, ferromagnetism, hysteresis, magnetic-domains, curie-temperature]
aliases: [ferromagnetismo, ciclo di isteresi, domini di Weiss]
references:
- title: Ferromagnetism
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Ferromagnetism
  license: CC-BY-SA-4.0
  note: Checked the Curie temperatures of iron, cobalt and nickel, exchange being far stronger than the dipole interaction, domains and walls, and the pinning of walls by defects in hysteresis.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Stroke a needle with a magnet and it becomes a magnet itself. Take the magnet away and the needle remembers. Heat it until it glows and the memory is gone. Iron, cobalt, nickel and some of their compounds and alloys behave in this way, and their magnetization can be more than a million times stronger than that of aluminium in the same field.

The atomic moments of iron are no bigger than those of many substances that hardly respond to a magnet. What is special is that neighbouring moments hold each other parallel. No field from outside is needed: well below a certain temperature a small region of iron is *always* magnetized almost to the limit. A piece that seems unmagnetized is divided into many such regions, the **domains**, whose directions compensate. An applied field does not create the magnetization. It rearranges what is already there. The rearrangement partly sticks, and that is the origin of the memory, called **hysteresis**.

## Spontaneous magnetization and the Curie temperature

A material is **ferromagnetic** at temperature $T$ if in equilibrium it has, inside a domain, a [magnetization](magnetization.md) $M_s(T) \ne 0$ even where the [auxiliary field](h-field.md) $\vec H$ is zero. This **spontaneous magnetization**, in $\mathrm{A/m}$, decreases as $T$ rises and vanishes at the **Curie temperature** $T_\text{C}$, above which the material is paramagnetic. For iron $T_\text{C}$ is about $1043\unit K$, for cobalt about $1390\unit K$, for nickel about $630\unit K$.

**What holds the moments parallel?** Not their magnetic fields. Two iron atoms, with moments $m = 2.2\mu_B = 2.0\times10^{-23}\unit{A\,m^2}$ (with $\mu_B$ the Bohr magneton) at the distance of nearest neighbours, $0.248\unit{nm}$, have a magnetic interaction energy of at most

$$
\frac{\mu_0}{4\pi}\,\frac{2m^2}{r^3} = 5.5\times10^{-24}\unit J = k_B\times0.4\unit K
$$

Thermal agitation would destroy such an order at a fraction of a kelvin or a few kelvin, not at a thousand. The real cause is the *exchange interaction*. The exclusion principle correlates the positions of electrons with their relative spin, so the *electrostatic* energy depends on whether the spins are parallel. In iron parallel alignment is favoured, and electrostatic energies are large enough to give $T_\text{C}\sim10^3\unit K$.

## The mean-field model

Pierre Weiss's idea was to replace the influence of the neighbours by an average: each moment feels an extra field proportional to the magnetization itself. Write the field that aligns the moments as

$$
B_\text{eff} = \mu_0(H + \lambda M)
$$

where the pure number $\lambda$ measures the strength of the interaction. It stands for exchange and is not a true magnetic field.

Suppose that each of the $N$ atoms per unit volume has a moment that can only point along the field or against it, with energy $\mp mB_\text{eff}$. In equilibrium the two populations are in the ratio of their Boltzmann factors, and the average moment is $m(e^x - e^{-x})/(e^x + e^{-x}) = m\tanh x$ with $x = mB_\text{eff}/k_BT$. So $M$ must satisfy

$$
M = Nm\tanh\left[\frac{\mu_0m(H + \lambda M)}{k_BT}\right]
$$

The unknown is on both sides: the magnetization sustains the field that sustains the magnetization.

**Without external field.** Put $H = 0$, $\mu = M/Nm$ (between 0 and 1) and define

$$
T_\text{C} = \frac{\mu_0\lambda Nm^2}{k_B}\qquad\Rightarrow\qquad \mu = \tanh\left(\frac{T_\text{C}}{T}\,\mu\right)
$$

The curve $\tanh(\mu T_\text{C}/T)$ starts from the origin with slope $T_\text{C}/T$ and bends downwards. If $T > T_\text{C}$ it starts below the line $\mu$ and stays below: the only solution is $\mu = 0$. If $T < T_\text{C}$ it starts above the line and must cross it, because it never exceeds 1. A solution with $\mu > 0$ appears, together with its mirror image $-\mu$. The non-zero solutions are the stable ones, since a tiny $\mu$ produces a larger one. The parameter $T_\text{C}$ is the Curie temperature.

**Near $T_\text{C}$** $\mu$ is small. Write the equation as $\operatorname{artanh}\mu = \mu T_\text{C}/T$ and expand the left side, $\mu + \mu^3/3$. Then

$$
\mu^2 \approx 3\left(\frac{T_\text{C}}{T} - 1\right)
$$

$M_s$ goes to zero continuously, with a vertical tangent. **At low temperature** $\mu\to1$. At room temperature, for iron, $T/T_\text{C} = 0.28$ and the model gives $\mu = 0.998$.

**Above $T_\text{C}$**, in a weak field, $\tanh x \approx x$ and the equation becomes $M = (C/T)(H + \lambda M)$, with $C = \mu_0Nm^2/k_B$. Note that $C\lambda = T_\text{C}$. Solving for $M$,

$$
\chi_m = \frac MH = \frac{C}{T - T_\text{C}}
$$

the **Curie-Weiss law**. The susceptibility grows without limit as the material is cooled to $T_\text{C}$, a sign that magnetization is about to appear by itself.

![Left: spontaneous magnetization against temperature in the mean-field model (solid), and above the Curie temperature the inverse susceptibility, a straight line (dashed, arbitrary scale). Right: a schematic hysteresis loop. The dotted curve starts from the demagnetized state; after saturation the material follows the solid loop in the sense of the arrows, crossing the axes at the remanence and at the coercive field](../../../figures/electromagnetism/fields-in-matter/mean-field-and-hysteresis.svg)

## Domains

If iron is magnetized almost completely at room temperature, why is a nail not a magnet? A uniformly magnetized body produces a field outside and a demagnetizing field inside, and these cost energy. For a wide plate magnetized perpendicular to its faces $\vec H = -\vec M$ inside, and the energy per unit volume is $\tfrac12\mu_0M^2$, for iron at room temperature ($M = 1.7\times10^6\unit{A/m}$) $1.8\times10^6\unit{J/m^3}$. If the plate splits into strips magnetized alternately up and down, the field lines close from one strip to the next near the surface, and most of this energy is saved.

The division has a price. Between two domains there is a **domain wall**, a thin layer in which the moments turn gradually from one direction to the other, and neighbours that are not quite parallel cost exchange energy. Let $\gamma$ be the wall energy per unit area. For strips of width $w$ in a plate of thickness $L$, much larger than $w$, the walls cost $\gamma L/w$ per unit area of plate. The field near the two faces extends to a depth of order $w$, and its energy per unit area is $a\mu_0M^2w$; summing the field of the strips gives $a = 0.136$, if the magnetization stays exactly perpendicular to the faces. The total is smallest where the derivative with respect to $w$ vanishes:

$$
-\frac{\gamma L}{w^2} + a\mu_0M^2 = 0\quad\Rightarrow\quad w = \sqrt{\frac{\gamma L}{a\mu_0M^2}}
$$

With $L = 1\unit{cm}$, the same $M$ and a wall energy of order $10^{-3}\unit{J/m^2}$, $w$ is of the order of $5\unit{\mu m}$, and the energy falls from $1.8\times10^4$ to about $4\unit{J/m^2}$. This is a guide to orders of magnitude. In real iron, small domains at the surface close the flux inside the metal, and the strips can be much wider. In very small particles, on the other hand, a wall costs more than it saves, and the particle is a single domain.

## Hysteresis

Start from a demagnetized sample and increase $H$, for example with a coil wound on a ring. Domains that happen to lie along the field grow at the expense of the others, as the walls move. At first the walls move reversibly. Then they jump past impurities and defects that hold them. In strong fields the magnetization of whole domains rotates towards the field, until $M$ reaches **saturation**.

Now reduce $H$. The walls are held again and do not go back by the same path. At $H = 0$ a **remanent** magnetization $M_r$ is left. To cancel it an opposite field is needed, of magnitude $H_c$, the **coercive field**. Taking $H$ back and forth traces a closed curve, the **hysteresis loop**. So $\vec M$ is not a function of $\vec H$: it depends on the history, and no single $\chi_m$ describes the material.

**The area of the loop is heat.** Take a ring of section $A$ and mean length $\ell$, with $n$ turns carrying a current $I$, so $H = nI/\ell$. When $B$ changes, a voltage $nA\,\dd B/\dd t$ is induced, and the source must do the work

$$
\dd W = I\,nA\,\dd B = \frac{H\ell}{n}\,nA\,\dd B = A\ell\,H\,\dd B
$$

Per unit volume and over a complete cycle, slow enough for eddy currents to be negligible,

$$
w_\text{cycle} = \oint H\,\dd B = \mu_0\oint H\,\dd M
$$

(The part $\mu_0\oint H\,\dd H$ is zero.) After the cycle the material is back in its initial state, so this energy has become heat.

**Soft and hard.** *Soft* materials, such as pure iron and iron-silicon alloys, have a narrow loop, with $H_c$ of up to some hundreds of $\mathrm{A/m}$. They suit transformers and electromagnets. *Hard* materials have $H_c$ of $10^5$ to $10^6\unit{A/m}$, and are used for permanent magnets, which must resist their own demagnetizing field.

## Worked examples

**Interaction strength in iron.** With $N = 8.49\times10^{28}\unit{m^{-3}}$ and $m = 2.2\mu_B$, $C = \mu_0Nm^2/k_B = 3.2\unit K$, and $\lambda = T_\text{C}/C = 324$. The equivalent field at full alignment is

$$
\mu_0\lambda Nm = \frac{k_BT_\text{C}}{m} \approx 7\times10^2\unit T
$$

hundreds of times larger than $\mu_0M_s = 2.2\unit T$, the scale of the true field of the moments. This is the earlier conclusion again: magnetic forces are far too weak.

**Loss in a transformer core.** Approximate the loop of a soft steel by a rectangle with $H_c = 50\unit{A/m}$ and $B$ between $-1.5$ and $+1.5\unit T$ (illustrative values). Its area is

$$
2H_c\times2B = 100\unit{A/m}\times3.0\unit T = 300\unit{J/m^3}
$$

At $50\unit{Hz}$ this makes $15\unit{kW/m^3}$ or, with a density of $7650\unit{kg/m^3}$, $2.0\unit{W/kg}$. A hard material with $H_c = 10^6\unit{A/m}$, taken through the same range of $B$, would dissipate twenty thousand times more.

## Checks

- **Dimensions.** $H\,\dd B$ is in $\mathrm{(A/m)\,T = J/m^3}$, since $\mathrm{T = J/(A\,m^2)}$. $\gamma L/w$ and $\mu_0M^2w$ are both in $\mathrm{J/m^2}$.
- **No interaction.** For $\lambda = 0$, $T_\text{C} = 0$ and the susceptibility becomes $C/T$, Curie's law of independent moments.
- **No pinning.** If the walls moved freely the loop would shrink to a line, and its area, the loss, to zero.

## Common mistakes and limits

- **Attributing the alignment to magnetic forces between atoms.** They shape the domains, but the parallelism of neighbours is due to exchange.
- **Saying that heating above $T_\text{C}$ removes the atomic moments.** They remain; their order is lost.
- **Reading $M_s$ as the magnetization of the sample.** It is the value inside a domain.
- **Treating $\mu_r$ of iron as a constant.** It is a rough summary of one part of one curve.
- **Relying on mean field near $T_\text{C}$.** It neglects fluctuations. In iron $M_s$ vanishes more abruptly than the square root predicted here. The two-direction model of localized moments is also only a sketch of a metal in which the electrons travel.

## Connections

This page gives the relation between $\vec B$ and [H](h-field.md) in the iron ring and in magnets. Without the coupling $\lambda$ it reduces to the *paramagnetism* of independent moments. The microscopic theory of exchange, and materials in which neighbours align in opposite directions, belong to *ferromagnetism and antiferromagnetism* in condensed matter. The disappearance of $M_s$ at $T_\text{C}$ is a standard example of a continuous *phase transition*.
