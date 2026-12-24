---
id: electromagnetism/electrostatics-in-vacuum/electric-charge
title: "Electric charge"
summary: "A conserved, quantized property of matter that sources and responds to electromagnetic fields."
prerequisites: []
tags: [electromagnetism, electrostatics, electric-charge, conservation-laws, elementary-charge]
aliases: [carica elettrica]
references:
  - title: "Electric charge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electric_charge"
    license: "CC-BY-SA-4.0"
    note: "Exact value of e, coulomb as one ampere for one second, quark charges in thirds of e, relativistic invariance, Franklin's sign convention."
  - title: "Charge conservation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Charge_conservation"
    license: "CC-BY-SA-4.0"
    note: "Global and local conservation, continuity equation, link to gauge symmetry, equality of proton and electron charges to about 1e-21."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Rub a glass rod with silk and it will pick up scraps of paper; bring two such rods close and they push each other apart, while the rod and the silk pull together. Electric charge is the property of matter that these simple experiments reveal. It is the quantity that tells us how strongly a body takes part in electric and magnetic interactions: a body with charge creates an electric field around itself, and a body with charge placed in a field feels a force. Everything else in electromagnetism, from *Coulomb's law* to light, is built on this one property.

Three facts make charge special, and the rest of this page unpacks them. Charge comes in **two kinds**, which we call positive and negative, so that charges can cancel. Charge is **conserved**: it can move from one body to another, but the total never changes. And charge is **quantized**: every free particle carries a whole-number multiple of one basic amount, the elementary charge.

## Two kinds of charge and the sign convention

Experiment shows that charged bodies fall into two classes. Two bodies of the same class repel each other; two bodies of different classes attract. No third kind of charge, attracted by both classes or repelled by both, has ever been found, so two kinds are enough.

Labelling the classes with signs is a choice, made by Benjamin Franklin in the eighteenth century: the charge a glass rod takes on when rubbed with silk is called positive, and the charge on the silk is negative. With that convention the proton is positive and the electron negative. Nothing in nature would change if every sign were flipped; what matters is that the two kinds add algebraically, so a body holding equal amounts of each has a **net charge** of zero and behaves, from outside, as if it had no charge at all.

Ordinary matter is made of positively charged nuclei surrounded by negatively charged electrons, in numbers that almost exactly cancel. That is why most objects around us are electrically neutral, even though each one contains an enormous amount of positive and negative charge. "Neutral" means the two kinds balance, not that charge is absent.

## Precise statement and units

The charge of a body, written $q$ or $Q$, is a real number with a sign. In SI units it is measured in **coulombs** (C). One coulomb is the charge carried past a point by a steady current of one ampere in one second:

$$
1\unit{C} = 1\unit{A\,s}
$$

Since the 2019 revision of the SI, the coulomb is fixed by giving the elementary charge an exact value,

$$
e = 1.602176634\times10^{-19}\unit{C}
$$

so one coulomb is the charge of about $6.241509\times10^{18}$ protons. The dimension of charge is written $[Q] = [I][T]$, where $[I]$ is the dimension of current.

The properties of charge can be stated as three laws.

1. **Additivity.** The charge of a composite body is the algebraic sum of the charges of its parts: $Q = \sum_i q_i$.
2. **Quantization.** Every free particle has a charge $q = n e$ with $n$ an integer. The electron has $n = -1$, the proton $n = +1$, the neutron $n = 0$.
3. **Conservation.** In an isolated system the total charge $Q$ does not change in time, whatever processes happen inside it.

A fourth property, less obvious, is **invariance**: the charge of a body is the same for every observer, however fast the body moves. A molecule of deuterium and an atom of helium-4 hold the same particles (two protons, two neutrons, two electrons), but the protons packed in the helium nucleus move far faster than those in the two separate deuterium nuclei. Both are found to be neutral to high precision, which would fail if the charge of a proton depended on its speed.

## Where conservation comes from: the continuity equation

"Total charge is constant" is a global statement, but charge obeys something stronger: it is conserved **locally**. Charge cannot vanish in one place and reappear elsewhere at the same instant; to get from one region to another it must flow through the space between.

To write this down, describe the charge in a region by a **charge density** $\rho(\vec r, t)$, in $\mathrm{C/m^3}$, and its flow by a **current density** $\vec J(\vec r, t)$, in $\mathrm{A/m^2}$: the charge crossing a small surface $\dd A$ with unit normal $\vers n$ per unit time is $\vec J\cdot\vers n\,\dd A$. Take any fixed volume $V$ with closed boundary $S$ and outward normal. The charge inside is

$$
Q_V(t) = \int_V \rho\,\dd V
$$

If charge is neither created nor destroyed, the only way $Q_V$ can change is by flowing out through $S$. The net rate of outflow is the flux of $\vec J$ through $S$, so

$$
\frac{\dd Q_V}{\dd t} = -\oint_S \vec J\cdot\vers n\,\dd A
$$

The minus sign says that a positive outward flux lowers the charge inside. This is the integral form. Because $V$ is fixed, the time derivative moves inside the volume integral, and the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) turns the surface integral into a volume integral of the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md):

$$
\int_V \frac{\partial\rho}{\partial t}\,\dd V = -\int_V \nabla\cdot\vec J\,\dd V
$$

This holds for every volume $V$, however small, so the integrands must be equal at every point:

$$
\frac{\partial\rho}{\partial t} + \nabla\cdot\vec J = 0
$$

This is the **continuity equation**, the local form of charge conservation. Dimensional check: $\partial\rho/\partial t$ has units $\mathrm{C/(m^3\,s)}$; $\nabla\cdot\vec J$ has units $(\mathrm{A/m^2})/\mathrm{m} = \mathrm{C/(m^3\,s)}$, the same.

At a deeper level, charge conservation is tied to a symmetry of the laws of electromagnetism (a gauge symmetry), in the same way that [conservation of momentum](../../mechanics/newtonian-dynamics/conservation-of-momentum.md) follows from the symmetry of space under translations, through [Noether's theorem](../../mechanics/lagrangian-mechanics/noethers-theorem.md).

## Charging by transfer, and quantization

![Left: rubbing glass with silk moves electrons (e) from the glass to the silk; the total charge is zero before and after. Right: illustrative measurements of the charge on oil drops, which fall on whole multiples of the elementary charge $e$.](../../../figures/electromagnetism/electrostatics-in-vacuum/charge-transfer-and-quantization.svg)

When glass is rubbed with silk, no charge is made. Electrons are pulled off the glass and stick to the silk, leaving the glass with a deficit of electrons (net positive) and the silk with a surplus (net negative). If $N$ electrons move, the glass ends with $Q = +Ne$, the silk with $-Ne$, and the total is still zero, as the left panel of the figure shows. Every way of charging an object (rubbing, contact with a charged body, a battery pushing electrons round a circuit) moves existing charge around.

Quantization was first shown directly by Robert Millikan's oil-drop experiment in the early twentieth century: tiny charged drops were balanced between charged plates, and the charge needed to explain each drop's motion always came out as a whole multiple of the same small amount. The right panel shows what such data look like.

Quarks, the constituents of protons and neutrons, carry charges of $+\tfrac23 e$ (up) and $-\tfrac13 e$ (down). The proton (up, up, down) has $\tfrac23+\tfrac23-\tfrac13 = 1$ in units of $e$, and the neutron (up, down, down) has $\tfrac23-\tfrac13-\tfrac13 = 0$. Quarks are never found alone, only in combinations whose total charge is a whole multiple of $e$, so the quantization of observed charges still holds. The equality of the proton and electron charges is itself remarkable: experiments show their magnitudes agree to about one part in $10^{21}$.

## Worked examples

**A charged balloon.** A balloon rubbed on hair picks up a charge of $Q = -20\unit{nC}$. How many extra electrons is that? Each carries $-e$, so

$$
N = \frac{|Q|}{e} = \frac{2.0\times10^{-8}\unit{C}}{1.602\times10^{-19}\unit{C}} \approx 1.25\times10^{11}
$$

That sounds like a lot, but the balloon's rubber (about $2\unit{g}$) contains roughly $6\times10^{23}$ electrons, about one for every two nucleons. The fraction transferred is about $2\times10^{-13}$: everyday static electricity is a tiny imbalance between two huge amounts. The added mass, $N m_e = 1.25\times10^{11}\times 9.11\times10^{-31}\unit{kg} \approx 1.1\times10^{-19}\unit{kg}$, is far too small to weigh.

**Charge through a phone battery.** A battery rated $3000\unit{mAh}$ can deliver $3.0\unit{A}$ for one hour, a charge of $3.0\unit{A}\times3600\unit{s} = 1.08\times10^{4}\unit{C}$. That is $1.08\times10^4 / 1.602\times10^{-19} \approx 6.7\times10^{22}$ electrons pushed round the circuit. The battery does not run out of charge: it stays neutral throughout, and what it supplies is energy to move the electrons.

**Conservation in a nuclear decay.** Uranium-238 ($92$ protons) emits an alpha particle (a helium nucleus, $2$ protons) and becomes thorium-234 ($90$ protons). The charge before is $+92e$ and after is $+90e + 2e = +92e$. In beta decay a neutron becomes a proton, an electron and an antineutrino: $0 \to (+e) + (-e) + 0$. New charged particles do appear, but always in combinations whose charges sum to what was there before.

## Checks and limiting cases

Quantization is invisible at everyday scales. A charge of $1\unit{nC}$ is about $6\times10^{9}\,e$, so adding or removing one electron changes it by roughly one part in $10^{10}$. For bulk matter we can treat charge as a continuous quantity described by a density $\rho$, which is exactly what the continuity equation does. Only for atoms, ions and small particles does the step size $e$ show.

The continuity equation also has the right static limit: if nothing changes in time, $\partial\rho/\partial t = 0$ and so $\nabla\cdot\vec J = 0$. Whatever current flows into any region flows out again, which is the reason the current is the same everywhere along a single wire.

## Common mistakes

- **Thinking charging creates charge.** It only separates it; one body's gain is another's loss.
- **Confusing "neutral" with "uncharged matter".** A neutral body is full of charge whose positive and negative parts balance. Bringing a charged rod near it can shift those parts and produce attraction, which is why the rod picks up paper.
- **Believing positive charge flows in metals.** In metals the mobile carriers are electrons. The conventional current direction is the direction positive charge would move, opposite to the electrons' drift, a leftover of Franklin's sign choice.
- **Mixing up conservation and quantization.** They are independent: a conserved quantity need not come in steps (energy in classical mechanics does not), and a quantized one need not be conserved.
- **Using only global conservation.** A model in which charge disappears here and simultaneously appears far away keeps the total fixed but breaks the continuity equation, and nature does not allow it.

## Connections

This page needs no prerequisites. The next page, *Coulomb's law*, gives the force between two point charges at rest, proportional to the product of their charges; additivity of charge is what lets that law be applied to bodies made of many charges. The *electric field* and *Gauss's law* then describe how charge sources a field, using the charge density $\rho$ defined here, and the continuity equation reappears as the consistency condition that Maxwell's equations must satisfy once charges move.
