---
id: electromagnetism/fields-in-matter/polarization
title: Electric polarization
summary: The dipole moment per unit volume of a material, and the bound charges it produces.
prerequisites:
- electromagnetism/electrostatics-in-vacuum/electric-dipole
- electromagnetism/electrostatics-in-vacuum/gauss-law
tags: [electromagnetism, fields-in-matter, polarization, bound-charge, electric-dipole, insulators]
aliases: [polarizzazione elettrica, polarizzazione dei dielettrici, vettore di polarizzazione]
references:
- title: Polarization density
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Polarization_density
  license: CC-BY-SA-4.0
  note: Checked the definition and unit of P, bound charge as minus the flux of P, the linear relation with susceptibility, the ambiguity of P in crystals and the polarization current.
- title: Electric dipole moment
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Electric_dipole_moment
  license: CC-BY-SA-4.0
  note: Checked the dipole moment of the water molecule in the vapour, 1.85 D, the bound charge obtained by integration by parts and the sign of the surface charge.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A charged comb attracts bits of paper that carry no net charge. The paper is an insulator, so its electrons are not free to run to one side as they would in a metal. But inside each molecule the charges can shift a little, the positive ones along the field and the negative ones against it, and every molecule becomes a tiny dipole. A material in which the molecular dipoles line up, even slightly, is *polarized*.

Two ideas make this manageable. First, instead of following $10^{22}$ dipoles one by one, we describe them by their density, a smooth vector field $\vec P$. Second, the field that all these dipoles produce is the same as that of an ordinary distribution of charge, located where the alignment begins, ends or changes. Inside a uniformly polarized block the head of each dipole sits next to the tail of the next and they cancel; only at the two faces is something left over.

## Definition

The **polarization** $\vec P(\vec r)$ is the [dipole moment](../electrostatics-in-vacuum/electric-dipole.md) per unit volume. In a small volume $\Delta V$ around $\vec r$,

$$
\vec P = \frac{1}{\Delta V}\sum_{i\,\in\,\Delta V}\vec p_i = N\langle\vec p\rangle
$$

where $\vec p_i$ are the molecular dipole moments in $\mathrm{C\,m}$, $N$ is the number of molecules per unit volume and $\langle\vec p\rangle$ their average moment. The volume $\Delta V$ must hold many molecules and still be small on the scale of the experiment. The unit of $\vec P$ is

$$
\frac{\mathrm{C\,m}}{\mathrm{m^3}} = \mathrm{C/m^2}
$$

the same as a surface charge density, and we shall see that this is no accident.

There are three common ways to polarize matter:

- **Electronic:** the field shifts the electron cloud of each atom relative to the nucleus. It happens in every material.
- **Ionic:** in a crystal such as salt, positive and negative ions move in opposite directions.
- **Orientational:** molecules with a permanent dipole, such as water, point in random directions until a field turns them partly into line, against thermal agitation.

## The bound charges

Let the polarized body fill a volume $V$ with surface $S$ and outward normal $\vers n$. We look for its [potential](../electrostatics-in-vacuum/electric-potential.md) $\phi$ at a point $\vec r$ outside it. A dipole $\vec p$ at $\vec r'$ gives

$$
\phi(\vec r) = \frac{1}{4\pi\varepsilon_0}\,\frac{\vec p\cdot\vec s}{s^3},\qquad \vec s = \vec r - \vec r'
$$

**Step 1: sum the dipoles.** The volume element $\dd V'$ has moment $\vec P(\vec r')\,\dd V'$, so

$$
\phi(\vec r) = \frac{1}{4\pi\varepsilon_0}\int_V\frac{\vec P(\vec r')\cdot\vec s}{s^3}\,\dd V'
$$

**Step 2: recognise a gradient.** Let $\nabla'$ act on $\vec r'$. Since $s = |\vec r - \vec r'|$ grows when $\vec r'$ moves away from $\vec r$, $\nabla's = -\vec s/s$, and $\nabla'(1/s) = -(1/s^2)\nabla's = \vec s/s^3$. The integrand is $\vec P\cdot\nabla'(1/s)$.

**Step 3: product rule.** From $\nabla'\cdot(\vec P/s) = (\nabla'\cdot\vec P)/s + \vec P\cdot\nabla'(1/s)$,

$$
\vec P\cdot\nabla'\frac1s = \nabla'\cdot\left(\frac{\vec P}{s}\right) - \frac{\nabla'\cdot\vec P}{s}
$$

**Step 4: divergence theorem.** The first term, integrated over $V$, becomes a [flux through the surface](../../geometry/vector-and-tensor-calculus/divergence-theorem.md):

$$
\phi(\vec r) = \frac{1}{4\pi\varepsilon_0}\oint_S\frac{\vec P\cdot\vers n}{s}\,\dd A' + \frac{1}{4\pi\varepsilon_0}\int_V\frac{-\nabla'\cdot\vec P}{s}\,\dd V'
$$

These are exactly the potentials of a surface charge and of a volume charge, with densities

$$
\sigma_\text{b} = \vec P\cdot\vers n,\qquad \rho_\text{b} = -\nabla\cdot\vec P
$$

They are called **bound charges**, because they belong to molecules and cannot be carried away by a wire.

## Why this is real charge

The result is more than a mathematical trick. Suppose that polarizing the material moves positive charge, of density $Nq$, by a small displacement $\vec d$ while the negative charge stays in place. Then $\vec P = Nq\vec d$. Through a small area $\dd A$ inside the material passes all the charge contained in the slanted prism of base $\dd A$ and side $\vec d$, which is $Nq\,\vec d\cdot\vers n\,\dd A = \vec P\cdot\vers n\,\dd A$. So $\vec P\cdot\vers n$ is the charge per unit area that has crossed a surface during the polarization. At the outer face of the body this charge stops there: it is $\sigma_\text{b}$. For a closed surface inside the material, the charge that has left is $\oint\vec P\cdot\vers n\,\dd A$, and the volume, neutral at first, is left with the opposite:

$$
Q_\text{b} = -\oint_S\vec P\cdot\vers n\,\dd A = -\int_V\nabla\cdot\vec P\,\dd V
$$

This is $\rho_\text{b} = -\nabla\cdot\vec P$ again. If the polarization changes with time, the moving bound charge is a current, with density $\vec J_\text{b} = \partial\vec P/\partial t$.

![Two bars divided into cells, each a dipole (arrow) with a negative left end and an equal positive right end. Bottom: the net charge where cells meet and at the two faces. With equal dipoles (left) the interior cancels and only the faces are charged. When the dipoles grow to the right (right), each junction keeps a small negative charge, minus the change of P, and the total is still zero](../../../figures/electromagnetism/fields-in-matter/bound-charge-from-dipoles.svg)

**The total is always zero.** Adding the two kinds of bound charge over the whole body, $\oint_S\vec P\cdot\vers n\,\dd A - \int_V\nabla\cdot\vec P\,\dd V = 0$ by the divergence theorem. Polarizing a body separates charge and creates none.

**Gauss's law in matter.** The electric field is produced by all charges, the free ones $\rho_\text{f}$ and the bound ones, so [Gauss's law](../electrostatics-in-vacuum/gauss-law.md) reads

$$
\nabla\cdot\vec E = \frac{\rho_\text{f} + \rho_\text{b}}{\varepsilon_0} = \frac{\rho_\text{f} - \nabla\cdot\vec P}{\varepsilon_0}
$$

## Fields of uniformly polarized bodies

**A thin slab**, polarized perpendicular to its faces, has $\sigma_\text{b} = +P$ on one face and $-P$ on the other. Two opposite charged planes give a field $\sigma/\varepsilon_0$ between them, from the positive to the negative one, so inside $\vec E = -\vec P/\varepsilon_0$.

**A sphere** of radius $R$ can be seen as two balls of charge density $+\rho$ and $-\rho$, displaced by $\vec d$, with $\vec P = \rho\vec d$. Gauss's law gives the field inside one uniform ball, $\rho\vec r_c/3\varepsilon_0$, where $\vec r_c$ is measured from its own centre. With the centres at $\pm\vec d/2$,

$$
\vec E = \frac{\rho}{3\varepsilon_0}\left[\left(\vec r - \frac{\vec d}{2}\right) - \left(\vec r + \frac{\vec d}{2}\right)\right] = -\frac{\rho\vec d}{3\varepsilon_0} = -\frac{\vec P}{3\varepsilon_0}
$$

The field is uniform inside, and outside it is that of a dipole $\tfrac43\pi R^3\vec P$ at the centre. In both cases the field of the bound charges inside points *against* $\vec P$: it is called the **depolarizing field**.

## Worked examples

**How far do the charges move?** Model an atom as a nucleus $+Ze$ in a ball of electrons of radius $a = 0.1\unit{nm}$ and total charge $-Ze$. Displaced by $d$ from the centre, the nucleus feels the field $Zed/(4\pi\varepsilon_0a^3)$ pulling it back. Equilibrium with an applied field $E$ gives

$$
p = Zed = 4\pi\varepsilon_0a^3E
$$

In a strong field $E = 10^6\unit{V/m}$, $p = 1.1\times10^{-34}\unit{C\,m}$. For $Z = 10$ the displacement is $d = 7\times10^{-17}\unit m$, less than a millionth of the size of the atom. In a gas with $N = 2.5\times10^{25}\unit{m^{-3}}$ this gives $P = 2.8\times10^{-9}\unit{C/m^2}$.

**The most water could do.** A water molecule in the vapour has $p = 1.85\unit D = 6.17\times10^{-30}\unit{C\,m}$. Liquid water has $N = 3.34\times10^{28}\unit{m^{-3}}$. With every molecule aligned, $P = Np = 0.21\unit{C/m^2}$, a surface charge of about $1.3$ elementary charges per square nanometre. An ordinary field falls far short of this: at $10^6\unit{V/m}$ and $300\unit K$ the ratio $pE/k_BT$ is only $1.5\times10^{-3}$, so thermal agitation wins easily.

**A permanently polarized sphere** (an *electret*) with $P = 1.0\times10^{-5}\unit{C/m^2}$ has inside a field $P/3\varepsilon_0 = 3.8\times10^5\unit{V/m}$, opposite to $\vec P$, with no free charge anywhere.

**A non-uniform case.** Let a ball of radius $R$ have $\vec P = k\vec r$. Since $\nabla\cdot\vec r = 3$, $\rho_\text{b} = -3k$, and $\sigma_\text{b} = kR$. The total is $4\pi R^2\cdot kR - 3k\cdot\tfrac43\pi R^3 = 0$, as required.

## Common mistakes and limits

- **Getting the sign wrong.** $\vec P$ points from negative to positive bound charge, while the field of those charges, inside a slab, points from positive to negative.
- **Expecting volume charge in every polarized body.** If $\vec P$ is uniform, $\rho_\text{b} = 0$ and only the surface is charged.
- **Treating bound charge as fictitious.** It produces a field like any other charge. What it cannot do is leave the material.
- **Assuming $\vec P$ is always proportional to $\vec E$.** In many materials $\vec P = \varepsilon_0\chi\vec E$, with $\chi$ the susceptibility, but this is a property of those materials and not part of the definition. An electret has $\vec P$ without an applied field.
- **Reading $\vec P$ as a unique property of a crystal.** In a periodic solid the dipole moment of a cell depends on how the cell is chosen. Only *changes* of $\vec P$, the charge that has flowed, are measured without ambiguity.

The description is an average. On the scale of a molecule the true field varies wildly, and $\vec E$ and $\vec P$ are smooth only over regions holding many molecules.

## Connections

The page combines the [electric dipole](../electrostatics-in-vacuum/electric-dipole.md) with [Gauss's law](../electrostatics-in-vacuum/gauss-law.md). In the last form of Gauss's law the divergences can be collected on one side, and this defines the *electric displacement* $\varepsilon_0\vec E + \vec P$, whose divergence is set by the free charge alone. *Dielectrics* studies materials with $\vec P$ proportional to $\vec E$. When the field oscillates, the size of the induced dipoles depends on the frequency, which leads to *dispersion*, and their radiation is *Rayleigh scattering*. *Magnetization* repeats the whole construction for magnetic moments.
