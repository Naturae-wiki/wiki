---
id: relativity/advanced-topics/black-hole-thermodynamics
title: Black hole thermodynamics
summary: The laws governing horizon area, surface gravity and mass, analogous to the laws of thermodynamics.
prerequisites: [relativity/solutions/event-horizons]
tags: [general-relativity, black-holes, entropy, surface-gravity, horizon-area, bekenstein-hawking-entropy]
aliases: [termodinamica dei buchi neri, meccanica dei buchi neri, entropia di Bekenstein-Hawking]
references:
  - title: Black hole thermodynamics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Black_hole_thermodynamics
    license: CC-BY-SA-4.0
    note: "Statements of the four laws, Bardeen, Carter and Hawking 1973, Bekenstein's conjecture of 1972, Hawking 1974, area test with GW250114."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pour a cup of hot tea into a black hole. The tea had entropy, and now, for anyone outside, it is gone. Has the entropy of the world gone down? If so, a black hole would be a machine for breaking the second law.

Something else has changed, though: the hole has gained mass, and its horizon has grown. In general relativity, under conditions stated below, the total area of the horizons never decreases. Jacob Bekenstein conjectured in 1972 that this is no coincidence, and that the area *is* an entropy. In 1973 James Bardeen, Brandon Carter and Stephen Hawking wrote down four laws of black hole mechanics that copy the laws of thermodynamics almost word for word. The resemblance looked formal until 1974, when Hawking found that black holes have a true temperature.

## The quantities

We use the area $A$ of the horizon (in $\mathrm{m^2}$) and the surface gravity $\kappa$ (in $\mathrm{m/s^2}$), which, for a hole that does not rotate, is the acceleration needed to hold a body still just above the horizon, as measured through a rope from far away. For a hole of mass $M$ without rotation or charge, the page on [event horizons](../solutions/event-horizons.md) found

$$
A = \frac{16\pi G^2M^2}{c^4},\qquad \kappa = \frac{c^4}{4GM} .
$$

A hole can also rotate, with angular momentum $J$ (in $\mathrm{kg\,m^2/s}$). From the *Kerr solution* we take one result. With $r_\text s = 2GM/c^2$ and $a = J/(Mc)$, the horizon is at $r_+ = \frac12r_\text s+\sqrt{\frac14r_\text s^2-a^2}$, has area $A = 4\pi r_\text sr_+$, and turns with angular velocity $\Omega_\text H = ca/(r_\text sr_+)$. It exists for $J\le GM^2/c$. Electric charge is left out here; it would add one more term of the same kind.

## The four laws

**Zeroth law.** On the horizon of a stationary black hole, $\kappa$ has the same value everywhere. Without rotation this is just symmetry. With rotation the horizon is flattened, and the statement says something new. Compare: in thermal equilibrium the temperature is uniform.

**First law.** Between two neighbouring stationary holes in vacuum,

$$
c^2\,\dd M = \frac{c^2\kappa}{8\pi G}\,\dd A+\Omega_\text H\,\dd J .
$$

Compare: $\dd E = T\,\dd S$ plus work, the [first law](../../thermodynamics/first-law/first-law-of-thermodynamics.md) for reversible changes. $\Omega_\text H\,\dd J$ is the work done in spinning up a body.

**Second law.** The total area of the horizons does not decrease, $\Delta A\ge0$. This is Hawking's area theorem. It assumes that matter does not have negative energy density for any observer (or a slightly weaker condition along light rays), and that no singularities are visible from outside. Compare: the [increase of entropy](../../thermodynamics/second-law/principle-of-increase-of-entropy.md).

**Third law.** No finite sequence of steps brings $\kappa$ to zero, which for a rotating hole means $J = GM^2/c$. This one is on weaker ground. In 2022 Christoph Kehle and Ryan Unger constructed mathematical examples, with charged matter, in which a hole with $\kappa = 0$ does form in a finite time.

## Deriving the first law

**Without rotation.** Differentiate $A$: $\dd A = 32\pi G^2M\,\dd M/c^4$. Multiply by $c^2\kappa/8\pi G = c^6/(32\pi G^2M)$. The result is $c^2\,\dd M$.

**With rotation.** We want $M$ as a function of $A$ and $J$. Put $x = A/4\pi = r_\text sr_+$ and $j = r_\text sa = 2GJ/c^3$, both areas. Then

$$
x-\frac{r_\text s^2}2 = \sqrt{\frac{r_\text s^4}4-j^2}
\quad\Longrightarrow\quad x^2-x\,r_\text s^2+j^2 = 0
\quad\Longrightarrow\quad r_\text s^2 = x+\frac{j^2}x .
$$

Since $M^2 = c^4r_\text s^2/4G^2$,

$$
M^2 = \frac{c^4A}{16\pi G^2}+\frac{4\pi J^2}{c^2A} .
$$

Differentiate with respect to $J$ and multiply by $c^2/2M$:

$$
c^2\frac{\partial M}{\partial J} = \frac{4\pi J}{MA} = \frac{4\pi ca}{4\pi r_\text sr_+} = \Omega_\text H ,
$$

which is the coefficient claimed. The derivative with respect to $A$ gives

$$
\kappa = \frac{8\pi G}{c^2}\,\frac{c^2}{2M}\left(\frac{c^4}{16\pi G^2}-\frac{4\pi J^2}{c^2A^2}\right)
= \frac{c^4}{4GM}\left(1-\frac{j^2}{x^2}\right) = \frac{c^4}{4GM}\left(1-\frac{a^2}{r_+^2}\right).
$$

This agrees with the surface gravity computed directly from the rotating metric, a calculation we do not repeat. It equals $c^4/4GM$ at $J = 0$ and vanishes at the largest spin, where $r_+ = a$.

## What the second law forbids

**Energy from spin.** The first term of the formula for $M^2$ defines the *irreducible mass*, $M_\text{irr} = \sqrt{c^4A/16\pi G^2}$. It cannot decrease. The rest of the mass belongs to rotation and can in principle be extracted. For the largest spin, $j = r_\text s^2/2$ and $x = r_\text s^2/2$, so $M_\text{irr} = M/\sqrt2$. At most $1-1/\sqrt2 = 29.3\%$ of the energy can be taken out.

**Energy from mergers.** For two holes without spin, far apart, $A\propto M_1^2+M_2^2$. The final hole has $M_\text{irr}\le M_\text f$, so

$$
M_\text f\ge\sqrt{M_1^2+M_2^2} :
$$

the final mass is at least the hypotenuse of a right triangle whose sides are the two initial masses. For equal masses, the limit on the energy radiated is again $29.3\%$.

![Left: the area law for two holes without spin, drawn as a right triangle. The legs are the masses 36 and 29 of the first observed merger, in solar masses; the final irreducible mass cannot be shorter than the hypotenuse, 46.2. The bar below shows the value reached, about 58, and the total initial mass, 65. Right: irreducible mass (solid) and surface gravity (dashed) of a hole of fixed mass against spin; the shaded part is the energy that rotation can give up](../../../figures/relativity/advanced-topics/black-hole-area-law-and-spin.svg)

## From analogy to entropy

In the first law $\kappa$ stands where $T$ should be and $A$ where $S$ should be, but only the product $\frac{c^2\kappa}{8\pi G}\dd A$ is fixed. Classical physics goes no further, and in fact resists: a hole that absorbs everything and emits nothing has temperature zero.

Quantum theory closes the gap. *Hawking radiation* gives the hole the temperature

$$
T_\text H = \frac{\hbar\kappa}{2\pi ck_\text B} ,
$$

with $\hbar$ the reduced Planck constant and $k_\text B$ Boltzmann's constant. We take this as given. Then $T_\text H\,\dd S = (c^2\kappa/8\pi G)\,\dd A$ requires $\dd S = (k_\text Bc^3/4G\hbar)\,\dd A$, and with $S = 0$ for $A = 0$

$$
S_\text{BH} = \frac{k_\text Bc^3A}{4G\hbar} = \frac{k_\text B}4\,\frac{A}{\ell_\text P^2},\qquad \ell_\text P^2 = \frac{G\hbar}{c^3} = 2.61\times10^{-70}\unit{m^2} .
$$

This is the **Bekenstein-Hawking [entropy](../../thermodynamics/second-law/entropy.md)**: one quarter of the area counted in Planck units.

**Generalized second law.** Once the hole radiates, its area can shrink, because quantum fields can violate the energy condition of the area theorem. What is expected not to decrease is the sum $S_\text{BH}+S_\text{outside}$. The tea is safe: what it carried in is more than paid for by the growth of the horizon.

## Worked examples

**Ten solar masses, no spin.** With $M = 1.99\times10^{31}\unit{kg}$: $A = 1.10\times10^{10}\unit{m^2}$, about $11\,000\unit{km^2}$, and $\kappa = 1.52\times10^{12}\unit{m/s^2}$. The temperature is $T_\text H = 6.2\times10^{-9}\unit K$, and the entropy $S_\text{BH} = 1.4\times10^{56}\unit{J/K} = 1.0\times10^{79}\,k_\text B$. The entropy of the Sun is of order $10^{58}\,k_\text B$. Collapse to a black hole is an enormous increase of entropy.

**One kilogram falls in.** The area grows by $32\pi G^2M/c^4\times1\unit{kg} = 1.1\times10^{-21}\unit{m^2}$, tiny, but this is $4\times10^{48}$ Planck areas. The entropy grows by $c^2\times1\unit{kg}/T_\text H = 1.5\times10^{25}\unit{J/K}$. The kilogram of tea carried a few thousand $\mathrm{J/K}$.

**The first observed merger.** For the 2015 event the estimated masses were $36$ and $29$ solar masses before, and $62$ after. The area law requires $M_\text{irr}\ge\sqrt{36^2+29^2} = 46.2$. (If the initial holes had spin, their areas were smaller, and the bound is weaker.) With the estimated final spin, $0.67$ of the maximum, $M_\text{irr} = 0.933\times62 = 57.9$. Neglecting the initial spins, the area grew by a factor of about $1.6$, although three solar masses were radiated. The louder signal GW250114, of 2025, allowed a sharper test: the final area exceeds the initial total with high credibility.

## Checks

- **Dimensions.** $c^2\kappa/8\pi G$ is $\mathrm{(m^2/s^2)(m/s^2)/(m^3\,kg^{-1}\,s^{-2})} = \mathrm{kg/s^2} = \mathrm{J/m^2}$, an energy per area.
- **Classical limit.** For $\hbar\to0$, $T_\text H\to0$ and $S_\text{BH}\to\infty$ with their product fixed. This is why no classical argument could find them separately.
- **Heat capacity.** Without rotation $T_\text H\propto1/M$ and $E = Mc^2$, so $\dd E/\dd T = -Mc^2/T_\text H<0$. A hole that gains energy gets colder. It cannot be in stable equilibrium with a very large heat bath.

## Common mistakes

- **"The entropy is that of the matter that fell in."** It is far larger, and depends only on the final $M$ and $J$.
- **"Entropy is proportional to volume."** For ordinary matter in bulk, yes. Here it goes with the area, so doubling the mass multiplies it by four.
- **"$\kappa\to0$ means $S\to0$."** For the largest spin the area is $8\pi G^2M^2/c^4$, not zero. The usual form of the [third law](../../thermodynamics/thermodynamic-potentials/third-law.md) of thermodynamics has no counterpart here.
- **Applying the first law to violent processes.** It compares neighbouring stationary states. The area theorem has no such limit.
- **Thinking that the microscopic states are known.** The laws give the amount of entropy, not what is being counted. String theory reproduces the formula by counting states for some special holes. For ordinary ones the question is open.

## Connections

The page starts from the $A$ and $\kappa$ of [event horizons](../solutions/event-horizons.md) and uses the *Kerr solution* for spin. *Hawking radiation* derives $T_\text H$ and follows the hole as it loses mass. The reason why areas of horizons grow, the focusing of light by matter, is explained with the *singularity theorems*.
