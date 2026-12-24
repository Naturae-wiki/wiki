---
id: electromagnetism/fields-in-matter/magnetization
title: Magnetization
summary: The magnetic moment per unit volume of a material, and the bound currents it produces.
prerequisites:
- electromagnetism/magnetostatics/magnetic-dipole
tags: [electromagnetism, fields-in-matter, magnetization, bound-current, magnetic-moment, permanent-magnet]
aliases: [magnetizzazione, vettore magnetizzazione, intensità di magnetizzazione]
references:
  - title: "Physics and measurements of magnetic materials"
    author: "S. Sgobba"
    url: https://arxiv.org/abs/1103.1069
    license: CC-BY-3.0
    note: "Checked the relation between B, H and M, and the saturation of iron, about 2.15 T."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A bar magnet has no battery and no wires, yet it produces the same kind of field as a coil carrying a current. The source is inside its atoms. Electrons have magnetic moments, due to their orbital motion and their spin, and in a magnet a large number of these moments point the same way. Each one is a tiny [magnetic dipole](../magnetostatics/magnetic-dipole.md). Together they add up to a field that can lift a piece of iron.

Two ideas make the sum manageable. The first is to replace the enormous number of atomic moments by their density, a smooth vector field $\vec M$. The second is a picture due to Ampère: treat each moment as a small loop of current. Where equal loops sit side by side, the currents along the common side run in opposite directions and cancel. At the edge of the body there is no neighbour, and a current is left over that runs round the outside. A uniformly magnetized bar is equivalent to a solenoid.

## Definition

The **magnetization** $\vec M(\vec r)$ is the magnetic moment per unit volume. In a small volume $\Delta V$ around $\vec r$,

$$
\vec M = \frac{1}{\Delta V}\sum_{i\,\in\,\Delta V}\vec m_i = N\langle\vec m\rangle
$$

where $\vec m_i$ are the atomic moments in $\mathrm{A\,m^2}$, $N$ is the number of atoms per unit volume and $\langle\vec m\rangle$ their average moment. The volume $\Delta V$ must contain many atoms and still be small on the scale of the experiment. The unit is

$$
\frac{\mathrm{A\,m^2}}{\mathrm{m^3}} = \mathrm{A/m}
$$

a current per unit length, which already hints at the current that runs round the surface.

Matter becomes magnetized in different ways. In every material a field slightly changes the motion of the electrons and induces moments opposed to it (*diamagnetism*). Atoms with a permanent moment are partly aligned by a field against thermal agitation (*paramagnetism*). In a few materials, such as iron, neighbouring moments align with each other even without a field (*ferromagnetism*). Whatever the cause, what follows depends only on $\vec M$.

## The bound currents

Let the body fill a volume $V$ with surface $S$ and outward normal $\vers n$. We want its vector potential at a point $\vec r$ outside it. A moment $\vec m$ at $\vec r'$ contributes

$$
\vec A(\vec r) = \frac{\mu_0}{4\pi}\,\frac{\vec m\times\vec s}{s^3},\qquad \vec s = \vec r - \vec r'
$$

**Step 1: sum the dipoles.** The element $\dd V'$ has moment $\vec M(\vec r')\,\dd V'$. Let $\nabla'$ act on $\vec r'$. Since $\nabla's = -\vec s/s$, we have $\nabla'(1/s) = \vec s/s^3$, and so

$$
\vec A(\vec r) = \frac{\mu_0}{4\pi}\int_V\vec M(\vec r')\times\nabla'\frac1s\,\dd V'
$$

**Step 2: product rule.** The [curl](../../geometry/vector-and-tensor-calculus/curl.md) of a product is $\nabla'\times(\vec M/s) = (\nabla'\times\vec M)/s + \nabla'(1/s)\times\vec M$. Reversing the order of the last product changes its sign, which gives

$$
\vec M\times\nabla'\frac1s = \frac{\nabla'\times\vec M}{s} - \nabla'\times\frac{\vec M}{s}
$$

**Step 3: the integral of a curl.** For any vector field $\vec G$,

$$
\int_V\nabla'\times\vec G\,\dd V' = \oint_S\vers n\times\vec G\,\dd A'
$$

To see this, apply the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) to $\vec G\times\vec c$, with $\vec c$ any constant vector. Its divergence is $\vec c\cdot(\nabla'\times\vec G)$, and its flux density is $(\vec G\times\vec c)\cdot\vers n = \vec c\cdot(\vers n\times\vec G)$. The two integrals have the same component along every $\vec c$, so they are equal.

**Step 4: result.** With $\vec G = \vec M/s$ and $-\vers n\times\vec M = \vec M\times\vers n$,

$$
\vec A(\vec r) = \frac{\mu_0}{4\pi}\int_V\frac{\nabla'\times\vec M}{s}\,\dd V' + \frac{\mu_0}{4\pi}\oint_S\frac{\vec M\times\vers n}{s}\,\dd A'
$$

These are the [potentials](../magnetostatics/magnetic-vector-potential.md) of a current spread through the volume and of one flowing on the surface, with densities

$$
\vec J_\text{b} = \nabla\times\vec M,\qquad \vec K_\text{b} = \vec M\times\vers n
$$

$\vec J_\text{b}$ is in $\mathrm{A/m^2}$; $\vec K_\text{b}$ is a current per unit width of surface, in $\mathrm{A/m}$. They are called **bound currents**: they are the sum of motions and spins inside the atoms, and no charge has to travel round the body.

## Seeing it with loops

![Left: cells of equal magnetization pointing out of the page, each with its loop of current. Sides shared by two cells cancel and a current runs only along the outline. Right: when the magnetization grows to the right, in steps from 1 to 4, each shared side keeps a net downward current of 1, and the outer edge carries 4 upwards](../../../figures/electromagnetism/fields-in-matter/bound-current-from-loops.svg)

The same formulas follow from counting. Cut a slab of thickness $h$ into cells, with $\vec M$ out of the page along $z$. A cell of area $S$ has moment $M\,Sh$. A current $I$ round its edge would have moment $IS$, so $I = Mh$: a current $M$ per unit thickness. If $\vec M$ is uniform, currents survive only on the outer edge, where $K_\text{b} = M$. Its direction, counterclockwise, is that of $\vec M\times\vers n$.

Now let $M$ depend on $x$. On the line between two cells the left one sends a current $M(x)h$ upwards and the right one $M(x + \dd x)h$ downwards. The net upward current is $-(\partial M/\partial x)\,h\,\dd x$, spread over the section $h\,\dd x$, so $J_{\text{b},y} = -\partial M_z/\partial x$. That is the $y$ component of $\nabla\times\vec M$ when only $M_z$ is present.

**The total is always zero.** Bound current goes round inside the body and carries no net charge through it. On the right of the figure, the currents through the section add up to zero.

**Ampere's law in matter.** The field $\vec B$ is produced by every current, the free ones $\vec J_\text{f}$ (in wires, for example) and the bound ones. For steady currents [Ampere's law](../magnetostatics/amperes-law.md) becomes

$$
\nabla\times\vec B = \mu_0(\vec J_\text{f} + \nabla\times\vec M)
$$

## Fields of uniformly magnetized bodies

**A long bar** magnetized along its axis has $K_\text{b} = M$ on its side and nothing on its ends, where $\vec M\parallel\vers n$. It is a solenoid with $nI$ replaced by $M$. Far from the ends, inside, $\vec B = \mu_0\vec M$.

**A thin plate** magnetized perpendicular to its faces has only a narrow band of current round its rim. In the middle of a wide plate the field tends to zero. Shape matters as much as magnetization.

**A sphere** of radius $R$. The integral of Step 1 converges inside the body as well, where it gives the averaged potential. Take the constant $\vec M$ out of it:

$$
\vec A = \frac{\mu_0}{4\pi}\,\vec M\times\int_V\frac{\vec s}{s^3}\,\dd V'
$$

The integral is $4\pi\varepsilon_0$ times the electric field of a ball with unit charge density. By Gauss's law it equals $\tfrac{4\pi}{3}\vec r$ inside and $\tfrac{4\pi}{3}R^3\,\vec r/r^3$ outside. Inside, therefore, $\vec A = \tfrac{\mu_0}{3}\vec M\times\vec r$. Since $\nabla\times(\vec M\times\vec r) = 2\vec M$,

$$
\vec B = \tfrac23\mu_0\vec M
$$

uniform and *parallel* to $\vec M$. Outside, $\vec A$ is exactly that of a dipole $\tfrac43\pi R^3\vec M$ at the centre. A uniformly polarized sphere has instead an electric field *opposed* to its polarization: inside, a loop and a pair of charges differ.

## Worked examples

**Iron at its strongest.** At low temperature iron has a moment of about $2.2$ Bohr magnetons per atom. With density $7874\unit{kg/m^3}$ and molar mass $55.85\unit{g/mol}$ there are $N = 8.49\times10^{28}$ atoms per cubic metre. If all the moments are aligned,

$$
M = 2.2\times9.27\times10^{-24}\times8.49\times10^{28}\unit{A/m} = 1.7\times10^6\unit{A/m}
$$

and $\mu_0M = 2.2\unit T$. This limit is the *saturation magnetization*. Inside a long bar magnetized along its axis, this is the most that the iron can contribute to the field.

**A bar magnet.** Take a cylinder of length $L = 5.0\unit{cm}$ and radius $R = 1.0\unit{cm}$ with uniform $M = 1.0\times10^6\unit{A/m}$, of the order found in strong permanent magnets. The bound current round its side is $ML = 5.0\times10^4\unit A$: a coil of a thousand turns would need $50\unit A$. Adding the fields of the rings of current, the field on the axis at distance $z$ from the centre is

$$
B = \frac{\mu_0M}{2}\left[\frac{z + L/2}{\sqrt{(z + L/2)^2 + R^2}} - \frac{z - L/2}{\sqrt{(z - L/2)^2 + R^2}}\right]
$$

This gives $1.17\unit T$ at the centre, close to $\mu_0M = 1.26\unit T$, and $0.62\unit T$ at the middle of an end face, about half. At $5.0\unit{cm}$ beyond the face it is $9.1\unit{mT}$. The magnet's total moment is $m = M\pi R^2L = 15.7\unit{A\,m^2}$, and the dipole formula, used at $7.5\unit{cm}$ from the centre, gives $7.4\unit{mT}$.

**A disc of the same material.** With $L = 2.0\unit{mm}$ the formula gives only $0.125\unit T$ at the centre.

**A non-uniform case.** A long cylinder of radius $R$ has $\vec M = k\rho\,\vers\varphi$, circling the axis, with $\rho$ the distance from the axis and $\vers\varphi$ the direction round it. Then $\vec J_\text{b} = 2k\,\uK$, and on the surface $\vec K_\text{b} = kR\,\vers\varphi\times\vers\rho = -kR\,\uK$. The total current along the axis is $2k\cdot\pi R^2 - kR\cdot2\pi R = 0$, as required.

## Common mistakes and limits

- **Placing the bound current on the end faces.** It runs round the sides. At the ends $\vec M\times\vers n = 0$.
- **Expecting bound current to heat the magnet.** It isn't a flow of free electrons through a resistive material, and Ohm's law does not apply to it.
- **Assuming that uniform $\vec M$ means no field.** The volume current vanishes, but the surface current does not.
- **Taking $\vec B = \mu_0\vec M$ for any magnet.** That is the limit of a long bar.
- **Assuming $\vec M$ is proportional to the field.** Many materials behave so in weak fields. A permanent magnet does not.
- **Taking the loops literally.** Most of the moment of iron comes from electron spin, which is not a circulating charge. The averaged field outside and inside is still the one given by the bound currents.

The description is an average over many atoms. Between one atom and the next the true field varies strongly, and $\vec B$ here means its smooth part. The bar and the sphere were given a perfectly uniform $\vec M$; in real magnets it varies, especially near the edges.

## Connections

The page repeats for the [magnetic dipole](../magnetostatics/magnetic-dipole.md) what *electric polarization* does for the electric one, with currents in place of charges. In Ampere's law above, the two curls can be collected on one side, and this defines *the auxiliary field H*. How $\vec M$ responds to a field is the subject of *diamagnetism and paramagnetism* and of *ferromagnetism*.
