---
id: particle-physics/standard-model/standard-model-gauge-group
title: The Standard Model gauge group
summary: The gauge symmetry SU(3) x SU(2) x U(1) and the resulting particle content and couplings.
prerequisites: [particle-physics/electromagnetic-and-strong-interactions/color, particle-physics/weak-interactions/w-and-z-bosons]
tags: [particle-physics, standard-model, gauge-symmetry, hypercharge, electroweak]
aliases: [gruppo di gauge del Modello Standard, Modello Standard]
references:
  - title: Mathematical formulation of the Standard Model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mathematical_formulation_of_the_Standard_Model
    license: CC-BY-SA-4.0
    note: Checked the representations and hypercharges (there Y is twice ours), the count of 19 parameters and the accidental symmetries. Read through a summarizing fetch.
  - title: Measurement of the Drell-Yan forward-backward asymmetry and of the effective leptonic weak mixing angle
    author: CMS Collaboration
    url: https://arxiv.org/abs/2408.07622
    license: CC-BY-4.0
    note: Source of the weak mixing angle, 0.2315, used for the numerical couplings (as on the page about W and Z bosons).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Standard Model describes the strong, weak and electromagnetic interactions with one principle and a short list. The principle is that the laws do not change when certain internal labels of the fields are rotated independently at every point of space and time. The list says which rotations are allowed, and how each kind of particle responds. The rotations form the **gauge group**

$$
\mathrm{SU}(3)_\text{c}\times\mathrm{SU}(2)_L\times\mathrm U(1)_Y .
$$

Given the group and the list, the force carriers and the form of all their couplings follow. For the forces themselves, only the three strengths remain to be measured.

## The idea in words

The page on [color](../electromagnetic-and-strong-interactions/color.md) described the first factor. A quark has three color components, and mixing them differently at each point is harmless provided that eight gluon fields compensate for the mismatch.

The weak force suggests a second pattern. A $W$ turns $e_L$ into $\nu_L$ and $d_L$ into $u_L$. These pairs behave like the "up" and "down" of a spin, so they are placed in doublets that a two-by-two matrix rotates. The letter $L$ marks that only left-chiral fields take part. The third factor multiplies each field by a phase, at a rate set by a number called **weak hypercharge**, $Y$.

It is tempting to identify the last factor with electromagnetism. It cannot be: $\nu_L$ and $e_L$ sit in one doublet but have different electric charges, while a phase that commutes with $\mathrm{SU}(2)$ must be the same for both. Electromagnetism is a combination of the second and third factors.

## Precise statement

We use $\hbar=c=1$. Each generation of matter consists of five multiplets. The bold numbers give the size of the color and weak multiplets.

| field | color | weak | $Y$ | $Q=T_3+Y$ |
|---|---|---|---|---|
| $Q_L=(u_L,d_L)$ | $\mathbf3$ | $\mathbf2$ | $\tfrac16$ | $\tfrac23,\,-\tfrac13$ |
| $u_R$ | $\mathbf3$ | $\mathbf1$ | $\tfrac23$ | $\tfrac23$ |
| $d_R$ | $\mathbf3$ | $\mathbf1$ | $-\tfrac13$ | $-\tfrac13$ |
| $L_L=(\nu_L,e_L)$ | $\mathbf1$ | $\mathbf2$ | $-\tfrac12$ | $0,\,-1$ |
| $e_R$ | $\mathbf1$ | $\mathbf1$ | $-1$ | $-1$ |
| Higgs $\phi=(\phi^+,\phi^0)$ | $\mathbf1$ | $\mathbf2$ | $\tfrac12$ | $1,\,0$ |

$T_3$ is $\pm\frac12$ in a doublet and $0$ for a singlet; $Q$ is the electric charge in units of the proton charge. The Higgs doublet is the only spin-0 field and appears once. Many texts use a hypercharge twice as large, with $Q=T_3+Y/2$.

The gauge fields are $G_\mu^a$ ($a=1,\dots,8$) for color, $W_\mu^i$ ($i=1,2,3$) for weak isospin and $B_\mu$ for hypercharge: $8+3+1=12$, one per generator. They enter through the **covariant derivative**

$$
D_\mu=\partial_\mu+\mathrm ig_sG_\mu^aT_a+\mathrm igW_\mu^i\frac{\sigma_i}2+\mathrm ig'YB_\mu ,
$$

where $T_a=\lambda_a/2$ are the color generators and $\sigma_i$ the Pauli matrices. A term is dropped when the field is a singlet of that factor. The three couplings $g_s$, $g$, $g'$ are dimensionless. A term $\mathrm i\bar\psi\gamma^\mu D_\mu\psi$ for each fermion multiplet then contains every interaction of fermions with gauge bosons.

![Left: the fields of one generation and the Higgs doublet placed by weak isospin and hypercharge; quarks are squares, leptons circles, Higgs components triangles, and dotted diagonals join fields of equal electric charge. Right: a right triangle with legs g = 0.653 and g′ = 0.358, hypotenuse 0.744, whose height on the hypotenuse is e = 0.314 and whose angle beside g is the weak mixing angle](../../../figures/particle-physics/standard-model/charges-and-coupling-triangle.svg)

## Deriving the photon and the Z

The two neutral fields $W^3$ and $B$ may mix. Define an angle $\theta_W$ and two new fields,

$$
A_\mu=\sin\theta_W\,W^3_\mu+\cos\theta_W\,B_\mu,\qquad Z_\mu=\cos\theta_W\,W^3_\mu-\sin\theta_W\,B_\mu .
$$

Solving for the old ones, $W^3=\cos\theta_WZ+\sin\theta_WA$ and $B=\cos\theta_WA-\sin\theta_WZ$. The neutral part of the covariant derivative becomes

$$
gT_3W^3+g'YB=\left(g\sin\theta_W\,T_3+g'\cos\theta_W\,Y\right)A+\left(g\cos\theta_W\,T_3-g'\sin\theta_W\,Y\right)Z .
$$

For $A$ to be the photon, its coupling must be $eQ=e(T_3+Y)$ for *every* field. This requires

$$
g\sin\theta_W=g'\cos\theta_W=e\quad\Rightarrow\quad\tan\theta_W=\frac{g'}g,\qquad e=\frac{gg'}{\sqrt{g^2+g'^2}} .
$$

In the $Z$ coupling put $Y=Q-T_3$ and $g'=g\sin\theta_W/\cos\theta_W$:

$$
g\cos\theta_WT_3-\frac{g\sin^2\theta_W}{\cos\theta_W}(Q-T_3)=\frac g{\cos\theta_W}\left(T_3-Q\sin^2\theta_W\right).
$$

These are the couplings $g_L$ and $g_R$ quoted without proof on the page about [W and Z bosons](../weak-interactions/w-and-z-bosons.md): $T_3$ vanishes for right-chiral fields, which leaves $-Q\sin^2\theta_W$. The remaining fields $W^1$, $W^2$ combine into $W^\pm=(W^1\mp\mathrm iW^2)/\sqrt2$, with coupling $g/\sqrt2$.

The algebra alone does not tell nature to use this mixture. The choice is made by the Higgs field. Its constant value in the vacuum sits in the component with $Q=0$, so of the last two factors it leaves exactly the symmetry generated by $Q$ intact. The photon stays massless and the $W$ and $Z$ do not. This is the *Higgs mechanism*.

## Worked example 1: the three strengths

At the energy scale of the $Z$ mass, take $e=0.314$ and $\sin^2\theta_W=0.2315$ from the page on W and Z bosons, and $\alpha_s=g_s^2/4\pi=0.118$. Then

$$
g=\frac{0.314}{\sqrt{0.2315}}=0.653,\qquad g'=\frac{0.314}{\sqrt{0.7685}}=0.358,\qquad g_s=\sqrt{4\pi\times0.118}=1.22 .
$$

The strong coupling is about twice the weak one and $3.4$ times that of hypercharge. These are not three wildly different numbers. The weak force looks feeble at low energy because of the $W$ mass, not because of $g$.

## Worked example 2: why hydrogen is neutral

Gauge symmetry by itself permits any value of $Y$ for each multiplet. There is a further condition. In a quantum theory with chiral fermions, loops of fermions can spoil the gauge symmetry, an effect called an *anomaly*. It is absent when certain sums, taken over left-chiral fields minus right-chiral fields, vanish. Leave the five hypercharges of one generation unknown and call them $a$ for $Q_L$, $u$, $d$, $l$ for $L_L$ and $r$ for $e_R$. Counting colors and doublet members, the conditions that involve $Y$ are

$$
2a-u-d=0,\qquad 3a+l=0,\qquad 6a-3u-3d+2l-r=0,
$$

$$
6a^3-3u^3-3d^3+2l^3-r^3=0 .
$$

They come from hypercharge combined with two gluons, with two $W$ fields, with gravity, and with itself. The second gives $l=-3a$. The first turns the third into $r=2l=-6a$. The last becomes $u^3+d^3=(2-18+72)a^3=56a^3$. Write $u=a+b$, $d=a-b$, which satisfies the first condition. Then $2a^3+6ab^2=56a^3$, so for $a\ne0$ we get $b=\pm3a$. The two signs only exchange the names of $u$ and $d$:

$$
u=4a,\qquad d=-2a,\qquad l=-3a,\qquad r=-6a .
$$

With $a=\frac16$ this is the table. One number remains free, yet the proton charge is $2(\frac12+a)+(-\frac12+a)=\frac12+3a$ and that of the left-chiral electron is $-\frac12-3a$. They are exactly opposite for any $a$. A massive electron must have the same charge in both chiralities, $-6a=-\frac12-3a$, and this fixes $a=\frac16$. (The solution with $a=0$, in which only $u=-d$ may differ from zero, fails this test.) The argument assumes no other charged chiral fermions. If a right-chiral neutrino with hypercharge is added, one more parameter becomes free.

## What the symmetry forbids and what it leaves open

**Mass terms.** A fermion mass joins a left-chiral and a right-chiral field. Since $e_L$ and $e_R$ transform differently, $m\,\bar e_Le_R$ is forbidden. Their hypercharges differ by $-\frac12-(-1)=\frac12$, which is the hypercharge of the Higgs doublet, so the product $\bar L_L\phi\,e_R$ is allowed. The same works for quarks. Masses of the gauge bosons are forbidden as well. The $W$ and $Z$ acquire theirs because the Higgs field takes a constant value.

**Self-interactions.** Generators of $\mathrm{SU}(3)$ and $\mathrm{SU}(2)$ do not commute, so gluons couple to gluons and $W$ bosons to $W$, $Z$ and photon. $B$ does not couple to itself.

**Free parameters.** With massless neutrinos the model has 19: three gauge couplings, nine fermion masses, four quark-mixing parameters, two for the Higgs field, and one angle for possible CP violation by the strong force. The number of generations is not predicted either.

**Conserved numbers.** Baryon number and lepton number were not imposed. They are accidental symmetries of the simplest allowed terms, and extensions of the model often violate them.

## Established and open

The twelve gauge bosons and the Higgs boson, found in 2012, have been observed, and all fermions of three generations as well. Neutrino oscillations show that neutrinos have mass, which the table above does not provide for; what must be added is not yet known. Why the group has three factors, and whether they come from one larger group, is the subject of hypotheses such as *grand unification*. Gravity is outside the scheme.

## Checks

- **Dimensions.** In natural units a gauge field has the dimension of energy, as $\partial_\mu$ has, so $g_s$, $g$, $g'$ and $Y$ are pure numbers.
- **Limit $g'\to0$.** Then $\theta_W\to0$, $e\to0$ and $Z\to W^3$: a purely left-handed triplet with no electromagnetism.
- **Sum of charges.** Over one generation, $3\left(\tfrac23-\tfrac13\right)+0-1=0$. Three colors are essential.

## Common mistakes

- **"U(1) is electromagnetism."** $\mathrm U(1)_Y$ is hypercharge. The electromagnetic $\mathrm U(1)$ lies across the last two factors.
- **"The electroweak theory unifies two forces into one."** Two independent couplings remain, $g$ and $g'$. The theory mixes the forces.
- **Mixing hypercharge conventions.** With $Q=T_3+Y/2$ the coupling term must contain $g'Y/2$.
- **Confusing weak isospin and hypercharge with the hadronic ones.** [Isospin of hadrons](../symmetries/particle-isospin.md) is an approximate symmetry of the strong force and treats both chiralities alike.
- **"Right-chiral particles feel no weak force."** They do not couple to the $W$, but the charged ones couple to the $Z$.

## Connections

This page combines [color](../electromagnetic-and-strong-interactions/color.md) with the couplings of the [W and Z bosons](../weak-interactions/w-and-z-bosons.md), and uses the groups [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md) and [SU(3)](../../algebra/lie-groups-and-lie-algebras/su3-group.md). *Yang-Mills theory* derives the covariant derivative and self-interactions, *chiral anomalies* the four conditions used above, and *fermion masses* the consequences of the Higgs couplings. *Precision tests of the Standard Model* compares the relations between $g$, $g'$ and the masses with data.
