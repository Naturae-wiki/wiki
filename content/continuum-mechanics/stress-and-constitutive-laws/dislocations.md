---
id: continuum-mechanics/stress-and-constitutive-laws/dislocations
title: "Dislocations"
summary: "Line defects in crystals whose motion explains plastic deformation."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/plasticity]
tags: [continuum-mechanics, dislocations, crystal-defects, burgers-vector, plasticity, hardening]
aliases: [dislocazioni, dislocazione a spigolo, dislocazione a vite]
references:
  - title: "Dislocation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dislocation"
    license: "CC-BY-SA-4.0"
    note: "Checked the history (Volterra 1907; Orowan, Polanyi and Taylor 1934; electron microscopy 1956), the predicted and measured shear strengths, and the edge and screw types."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To move a heavy carpet across a floor, you can pull its edge and fight the friction of the whole carpet. Or you can make a small ruck at one end and push the ruck along. When it comes out at the other side, the carpet has moved by a little, and at no moment did more than a narrow strip slide. Crystals do the same. When a metal bends for good, planes of atoms slide over one another, but not all at once: a line of misfit travels through the plane. That line is a **dislocation**.

## Why something of the kind must exist

Let us first compute the stress needed to slide a whole plane at once. Two neighbouring planes of atoms are a distance $a$ apart, and the atoms repeat with period $b$ in the direction of sliding. Shift the upper plane by $x$. The shear stress $\tau$ that holds it there must be zero at $x = 0$, at $x = b$, where the crystal is perfect again, and by symmetry halfway. The simplest such function is

$$
\tau = \tau_\text{max}\sin\frac{2\pi x}b .
$$

For small $x$ the planes respond elastically. The shear strain is $x/a$, so $\tau = Gx/a$, with $G$ the shear modulus in pascals. The sine gives $\tau \approx \tau_\text{max}\,2\pi x/b$. Comparing the two,

$$
\tau_\text{max} = \frac{Gb}{2\pi a} .
$$

Since $b$ and $a$ are similar, this is roughly $G/6$. For metals it amounts to several gigapascals. More realistic force laws lower the result, but it stays in the gigapascals for typical metals. Soft single crystals, instead, are measured to yield at $0.5$ to $10\unit{MPa}$, hundreds to thousands of times less.

In 1934 Egon Orowan, Michael Polanyi and G. I. Taylor independently proposed the way out: slip happens a little at a time, by the motion of line defects that are already there. The elastic fields of such defects had been worked out by Vito Volterra in 1907. Images from the electron microscope showed the lines in 1956.

## The defect and its Burgers vector

Think of a plane on which part of the crystal has slipped by one atomic step and the rest has not. The dislocation is the **boundary line** between the two parts. The step is a vector $\vec b$, the **Burgers vector**, with magnitude $b$ in metres. In the simplest case it joins two equivalent atoms of the lattice.

- In an **edge** dislocation $\vec b$ is perpendicular to the line. A half-plane of atoms is inserted in the crystal, and it ends at the line.
- In a **screw** dislocation $\vec b$ is parallel to the line. The atomic planes perpendicular to it are joined into a spiral ramp.
- In general the line is curved, and its character is **mixed**, changing from point to point.

A **Burgers circuit** measures $\vec b$. Walk from atom to atom around the line, making steps that would close in a perfect crystal: as many to the left as to the right, as many up as down. Around a dislocation the walk does not close, and the gap is $\vec b$. (Its sign depends on conventions for the sense of the walk and of the line.)

Now slide the circuit along the line, always through good crystal. The number of steps cannot change, so neither can the gap: $\vec b$ is the *same all along the line*. It also follows that a dislocation cannot simply end inside a perfect crystal, since past its end the circuit would have to close. It forms a loop, ends at a surface or a grain boundary, or meets other dislocations.

![Left: atoms around an edge dislocation, displaced as in elasticity theory; the inverted T marks the line, seen end on, where the extra half-plane stops. The dashed circuit has equal numbers of steps on opposite sides but fails to close by one step, the Burgers vector b. Right: slip by a travelling dislocation. The upper half of the crystal is pushed to the right; the misfit moves through, and finally the whole upper half has advanced by one step](../../../figures/continuum-mechanics/stress-and-constitutive-laws/edge-dislocation-and-slip.svg)

## From moving lines to plastic strain

Take a block of height $h$ and length $L$ along the slip direction. When a straight dislocation crosses the whole slip plane, the upper half advances by $b$. When it advances by only $x$, the *average* displacement of the upper half is $bx/L$. The plastic shear strain is then $bx/(Lh)$. With $N$ such lines, let $\rho = N/(Lh)$ be the **dislocation density**: the number of lines per unit area of the section, or equivalently the length of line per unit volume, in $\mathrm{m^{-2}}$. Summing,

$$
\gamma^p = \rho\,b\,\bar x,\qquad \dot\gamma^p = \rho\,b\,\bar v ,
$$

where $\bar x$ is the mean distance travelled and $\bar v$ the mean speed of the lines, at constant density $\rho$ of moving lines. This is **Orowan's relation**. It connects the plastic strain of the [plasticity](plasticity.md) page to what happens in the lattice.

**The force on a line.** Let a uniform shear stress $\tau$ act on the slip plane along $\vec b$. If a length $\ell$ of the line advances by $\dd x$, the area $\ell\,\dd x$ slips by $b$ and the stress does the work $(\tau\ell\,\dd x)\,b$. This equals a force times $\dd x$, so the force per unit length is

$$
f = \tau b ,
$$

in $\mathrm{N/m}$, perpendicular to the line within the slip plane.

In tension, the stress that counts is the component on the slip plane and in the slip direction. If these make angles $\phi$ (for the normal to the plane) and $\lambda$ with the axis, a force $F$ on a section $A$ gives $F\cos\lambda$ on an area $A/\cos\phi$:

$$
\tau = \sigma\cos\phi\cos\lambda .
$$

It is at most $\sigma/2$. Slip starts on the system where this **resolved shear stress** first reaches a critical value.

## The strain around a line, and its energy

Take a straight screw dislocation along $z$ in an isotropic elastic medium. On a turn around the line the displacement $u_z$ must grow by $b$, and by symmetry it grows evenly:

$$
u_z = \frac{b\,\theta}{2\pi} \quad\Rightarrow\quad \gamma_{\theta z} = \frac1r\frac{\partial u_z}{\partial\theta} = \frac b{2\pi r},\qquad \tau_{\theta z} = \frac{Gb}{2\pi r} .
$$

(This $u_z$ satisfies Laplace's equation, which is the condition of equilibrium here.) The stress falls only as $1/r$. For this reason dislocations feel each other at long distance. The formula fails in the **core**, within a few $b$ of the line, where the strain is no longer small.

The energy density is $\tau^2/(2G)$. Per unit length of line, between a core radius $r_0$ and an outer radius $R$,

$$
E = \int_{r_0}^R\frac{1}{2G}\left(\frac{Gb}{2\pi r}\right)^2 2\pi r\,\dd r = \frac{Gb^2}{4\pi}\ln\frac R{r_0} .
$$

The outer radius is the size of the crystal or, more often, the distance to other dislocations, whose fields cancel this one. For an edge dislocation the result is larger by $1/(1 - \nu)$, with $\nu$ Poisson's ratio. The logarithm varies slowly, and a convenient estimate is $E \approx \tfrac12Gb^2$. Two consequences follow. Since $E \propto b^2$, short Burgers vectors are favoured. And a line costs energy in proportion to its length, so it has a **line tension** $\approx \tfrac12Gb^2$, like a stretched string.

## Why metals harden

Pin a line at two points a distance $L$ apart and apply a stress $\tau$. It bows into an arc of radius $R$. On a small arc of angle $\dd\varphi$ the push is $\tau bR\,\dd\varphi$, and the tension $\tfrac12Gb^2$ at its two ends pulls back with $\tfrac12Gb^2\,\dd\varphi$. Hence

$$
\tau = \frac{Gb}{2R} .
$$

The radius is smallest, and the stress greatest, when the arc is a semicircle, $R = L/2$. The critical stress is

$$
\tau_\text{c} \approx \frac{Gb}L .
$$

Beyond it the arc is unstable. It swells, curls round the two pins and closes on itself, releasing a loop and leaving the original segment to start again. This **Frank-Read source** explains how a few lines can become many.

Other dislocations that cross the slip plane also act as pins. If their density is $\rho$, their spacing is about $1/\sqrt\rho$, so the stress needed to push lines between them is

$$
\tau \approx \alpha\,Gb\sqrt\rho ,
$$

the **Taylor relation**. The number $\alpha$, a few tenths, includes the fact that many obstacles give way before the semicircle is reached. Deformation multiplies the lines, and more lines obstruct each other more: this is **work hardening**. Small particles and grain boundaries also block dislocations, and alloys are made stronger by providing such obstacles.

## Worked example: copper

Treat copper as isotropic, with $G = 48\unit{GPa}$ and a cubic lattice constant of $0.3615\unit{nm}$. The shortest step between atoms is $b = 0.3615/\sqrt2\unit{nm} = 0.256\unit{nm}$, and the close-packed planes on which slip occurs are $a = 0.3615/\sqrt3\unit{nm} = 0.209\unit{nm}$ apart.

- **Whole-plane slip** would need $\tau_\text{max} = 48\times0.256/(2\pi\times0.209)\unit{GPa} = 9.4\unit{GPa}$.
- **Soft copper.** Assume $\rho = 10^{12}\unit{m^{-2}}$ and $\alpha = 0.3$. The spacing is $1\unit{\mu m}$ and $\tau = 0.3\times48\times10^9\times2.56\times10^{-10}\times10^6\unit{Pa} = 3.7\unit{MPa}$.
- **Heavily worked copper.** With $\rho = 10^{15}\unit{m^{-2}}$ the spacing is $32\unit{nm}$ and $\tau = 116\unit{MPa}$, some thirty times more.
- **Speed.** To shear at $10^{-3}\unit{s^{-1}}$ with $10^{12}\unit{m^{-2}}$ moving lines, $\bar v = 10^{-3}/(10^{12}\times2.56\times10^{-10})\unit{m/s} = 3.9\unit{\mu m/s}$ is enough.
- **Energy.** With $R = 1\unit{\mu m}$ and $r_0 = b$, $E = 2.1\times10^{-9}\unit{J/m}$, or $3.3\unit{eV}$ for each length $b$ of line. At room temperature thermal energy is about $0.025\unit{eV}$: heat alone does not create dislocations in a good crystal. They come from growth, surfaces and earlier deformation.

## Checks

- **Dimensions.** $\rho b\bar x$ is $\mathrm{m^{-2}\,m\,m}$, a pure number. $Gb\sqrt\rho$ is in pascals, and $Gb^2$ in $\mathrm{Pa\,m^2 = N = J/m}$.
- **Consistency.** One line crossing the whole block, $\bar x = L$ and $\rho = 1/(Lh)$, gives $\gamma^p = b/h$, as it must.
- **No dislocations.** The Taylor formula would give zero strength for $\rho \to 0$. It does not apply there: without lines to move, the stress must approach the ideal one. Very thin, nearly perfect crystals, called whiskers, are indeed exceptionally strong.

## Common mistakes and limits

- **Thinking that atoms travel with the dislocation.** The pattern crosses the crystal. Each atom moves by about one step.
- **Taking a dislocation for a crack.** The bonds across the slip plane are re-formed behind it. After a complete passage the lattice inside is perfect.
- **Concluding that defects always weaken.** A few mobile lines make a crystal soft; many entangled ones make it hard.
- **Forgetting that a dislocation glides in a plane that contains both the line and $\vec b$.** For a screw this leaves several planes open, and it can change from one to another (*cross-slip*). For an edge there is a single one, which it leaves by **climb**, which needs atoms or vacancies to diffuse to it. This happens mainly in hot metals and contributes to creep.
- **Assuming that all crystals slip easily.** In crystals with strong directional bonds, such as silicon, the lattice itself resists the motion of the lines, and at room temperature they usually break first.
- **Using the elastic formulas in the core.** There the individual atoms must be treated.

## Connections

The page gives the microscopic reason for the facts used in [plasticity](plasticity.md): slip moves planes past each other, so it keeps the volume and responds to shear, not to pressure; and the threshold rises with strain. The energy uses the shear modulus from [elastic moduli](elastic-moduli.md). In *fracture mechanics*, dislocations moving near the tip of a crack blunt it and make metals tough. The other imperfections of lattices, from vacancies to grain boundaries, belong to *crystal defects*.
