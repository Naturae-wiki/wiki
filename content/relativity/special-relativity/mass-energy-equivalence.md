---
id: relativity/special-relativity/mass-energy-equivalence
title: Mass-energy equivalence
summary: The rest energy of a body equals its mass times the square of the speed of light.
prerequisites: [relativity/special-relativity/relativistic-dynamics]
tags: [relativity, special-relativity, rest-energy, mass, binding-energy, invariant-mass]
aliases: [equivalenza massa-energia, energia a riposo]
references:
  - title: Tests of relativistic energy and momentum
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tests_of_relativistic_energy_and_momentum
    license: CC-BY-SA-4.0
    note: Checked Oliphant et al. (1933 and 1935, protons on lithium-7, within 0.5 per cent), the 2005 test with sulfur and silicon nuclei (4 parts in 10 million) and Einstein's suggestion of radium.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cup of hot tea has slightly more mass than the same cup when cold. So does a wound spring, compared with the same spring relaxed, or a charged battery compared with a flat one. The differences are far too small for any balance, but the principle has no exceptions: whatever adds energy to a body at rest adds to its mass, and the exchange rate is $c^2$. This is the content of the most famous equation of physics, and it is a statement about *all* energy, not about nuclear energy in particular.

## Statement

A body, or any isolated system, whose total momentum is zero has the **rest energy**

$$
E_0 = mc^2 ,
$$

where $E_0$ is its total energy in joules in that frame, $m$ its mass in kilograms and $c = 299\,792\,458\unit{m/s}$. The energy counts everything: rest energies of the parts, their kinetic energies, and the energies of their interactions. If a body at rest gives off an energy $\Delta E$ and stays at rest, its mass falls by

$$
\Delta m = \frac{\Delta E}{c^2} .
$$

In a frame in which the momentum is $\vec p$, the energy is larger, and the general relation of [relativistic dynamics](relativistic-dynamics.md) applies:

$$
E^2 = (mc^2)^2 + (pc)^2 .
$$

So $m$ is fixed by the invariant squared norm of the four-momentum, $m^2c^2 = P\cdot P$ (signature $+,-,-,-$), and the same number in every frame.

## Why mass must include energy: Einstein's argument

Relativistic dynamics gave the energy of a particle as $\gamma_umc^2$, in which $mc^2$ could look like a mere constant. In 1905 Einstein found an argument that gives it physical meaning. Here it is, in the language of four-vectors.

A body at rest in the frame $S$ emits two pulses of light at the same instant, in opposite directions, each of energy $L/2$. By symmetry it stays at rest. Its energy falls by $L$.

Look at the same process from a frame $S'$ that moves at velocity $-v$ along the line of the pulses, so that the body moves at $+v$. A light pulse has momentum equal to its energy divided by $c$, along its direction. Its four-momentum is $\left(\frac{L}{2c}, \pm\frac{L}{2c}\right)$ in the time and $x$ components. The transformation gives the energies in $S'$:

$$
E'_\pm = \gamma\left(\frac L2 \pm \beta\,\frac L2\right),\qquad E'_+ + E'_- = \gamma L .
$$

In $S'$ the light carries off the energy $\gamma L$, more than the $L$ of the frame $S$. By conservation of energy in each frame, the body loses $L$ in $S$ and $\gamma L$ in $S'$. The difference between the two energies of the same body is its kinetic energy in $S'$, up to a constant that does not change in the emission. So the kinetic energy falls by

$$
K_\text{before} - K_\text{after} = (\gamma - 1)\,L .
$$

But the *velocity* of the body has not changed: it is at rest in $S$ before and after. Its kinetic energy is $(\gamma-1)mc^2$, and with the same $\gamma$ it can only fall if the mass falls:

$$
(\gamma - 1)\,(m_\text{before} - m_\text{after})\,c^2 = (\gamma-1)\,L\quad\Rightarrow\quad \Delta m = \frac{L}{c^2}.
$$

The nature of the body and the source of the energy played no part. The argument assumes only that energy is conserved in both frames, and that light carries energy and momentum as a four-vector. It shows that *changes* of rest energy and of mass go together. That the whole of the mass is rest energy, with no part left over, is the natural completion; it is confirmed by annihilation, in which particles vanish into light and the entire $mc^2$ appears.

![Left: a body at rest sends out two equal pulses of light, and the same emission seen from a frame in which the body moves at 0.5 c. The forward pulse gains and the backward pulse loses, and the sum is larger than L by the factor γ = 1.15. Right: fraction of the mass given off in six processes, on a scale where each division is a factor of 1000: from water cooling down, through chemistry and nuclear reactions, to annihilation](../../../figures/relativity/special-relativity/rest-energy-released.svg)

## The mass of a composite system

Let a box of negligible mass at rest hold particles of masses $m_i$ and velocities $\vec u_i$, with zero total momentum and negligible interactions. The mass of the box with its contents is

$$
M = \frac1{c^2}\sum_iE_i = \sum_i\gamma_im_i \ge \sum_im_i .
$$

Two particles of mass $m$ moving in opposite directions at $0.6\,c$ form a system of mass $2\times1.25\,m = 2.5\,m$. Each still has mass $m$. Mass is not additive: the mass of the whole is the energy of the whole, in the frame where the total momentum is zero, divided by $c^2$. Even two photons, each without mass, form a system with mass, unless they travel in the same direction.

If the parts attract and are bound together, energy was given off when they joined, and the whole is *lighter* than the separate parts. With the **binding energy** $B$, the energy needed to take the system apart into its pieces at rest,

$$
M = \sum_im_i - \frac{B}{c^2} .
$$

For nuclei the difference is called the *mass defect*, and it is large enough to be weighed.

## Worked examples

**Hot water.** Heating $1\unit{kg}$ of water by $80\unit{K}$ takes $4186\times80\unit{J} = 3.35\times10^5\unit{J}$. The mass increases by $3.35\times10^5/(2.998\times10^8)^2\unit{kg} = 3.7\times10^{-12}\unit{kg}$, less than four billionths of a gram.

**Burning coal.** Forming one mole of carbon dioxide from carbon and oxygen releases $393.5\unit{kJ}$. The gas, once cooled, is lighter than its ingredients by $4.4\times10^{-12}\unit{kg}$ in $44\unit{g}$, one part in $10^{10}$. This is why chemists find mass to be conserved.

**Splitting lithium with a proton.** The reaction is $\mathrm{p} + {}^7\mathrm{Li} \to 2\,{}^4\mathrm{He}$. With atomic masses in atomic mass units, $1\unit{u}\,c^2 = 931.494\unit{MeV}$ (each side has four electrons, whose masses cancel):

$$
\Delta m = (1.007825 + 7.016003 - 2\times4.002603)\unit{u} = 0.018622\unit{u}.
$$

The helium nuclei should share $0.018622\times931.494\unit{MeV} = 17.3\unit{MeV}$ of extra kinetic energy, $0.23\,\%$ of the initial mass. Measurements by Oliphant and collaborators, published in 1933 and 1935, agreed with the mass difference within $0.5\,\%$.

**The Sun.** It radiates $3.83\times10^{26}\unit{W}$, so its mass falls by $3.83\times10^{26}/c^2 = 4.3\times10^9\unit{kg}$ every second. Over its $4.6$ billion years, at a constant rate, that makes about $0.03\,\%$ of its mass.

**One gram.** $10^{-3}\unit{kg}\times c^2 = 9.0\times10^{13}\unit{J}$, or $25$ million kilowatt hours. Only annihilation with a gram-for-gram share of antimatter releases rest energy completely. In the fusion of hydrogen to helium, $0.7\,\%$ is released.

## How well is it tested?

Einstein closed his argument by suggesting a test with salts of radium. The most direct modern test, in 2005, used excited nuclei of silicon and sulfur that emit gamma rays. The mass difference was measured by comparing ions in an electromagnetic trap, and the energy, independently, from the wavelength of the gamma rays. The two sides of $\Delta E = \Delta m\,c^2$ agreed to within about $4$ parts in $10$ million.

## Checks and limiting cases

- **Dimensions.** $\mathrm{kg\,(m/s)^2} = \mathrm{J}$.
- **Newtonian limit.** For slow bodies $E \approx mc^2 + \tfrac12mv^2$. In processes where masses change only by negligible fractions, the first term is a constant and drops out, leaving Newtonian energy conservation.
- **Two photons.** Two pulses with energies $L/2$ in opposite directions have total $E = L$, $p = 0$, hence a system mass $L/c^2$. This is exactly what the emitting body lost: the mass of body *and* light together does not change.

## Common mistakes

- **"Mass is converted into energy."** Total energy is conserved, and so is the mass of the whole isolated system, light included. What changes is the form: rest energy of some particles becomes kinetic energy or radiation.
- **Using $E = mc^2$ for a moving body.** With $m$ the invariant mass, that is the rest energy only. The total is $\gamma_umc^2$.
- **Giving photons a mass.** Their energy is $pc$, and their mass is zero. $E/c^2$ of one photon is not its mass.
- **Thinking that only nuclear reactions count.** Chemical reactions change the mass too, by a fraction about a million times or more smaller.
- **Reading it as a promise.** $mc^2$ is the energy a body *has*. How much can be got out is decided by other conservation laws; ordinary matter does not turn into radiation because the number of baryons (protons, neutrons and their relatives, with antiparticles counted as negative) has stayed the same in every process observed so far.

## Connections

The relation completes [relativistic dynamics](relativistic-dynamics.md), and it is what makes *relativistic collisions* so different from Newtonian ones, since kinetic energy can become the mass of new particles. In nuclear physics it turns a table of [nuclear masses](../../nuclear-physics/nuclear-properties/nuclear-mass.md) into a table of energies. In general relativity it means that all energy gravitates, which the [equivalence principle](../foundations-of-general-relativity/equivalence-principle.md) already suggests.
