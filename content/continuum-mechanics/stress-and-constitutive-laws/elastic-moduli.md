---
id: continuum-mechanics/stress-and-constitutive-laws/elastic-moduli
title: "Elastic moduli"
summary: "Young's modulus, Poisson's ratio, shear and bulk moduli, and the relations among them for isotropic solids."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/linear-elasticity-and-hookes-law]
tags: [continuum-mechanics, elasticity, youngs-modulus, poissons-ratio, shear-modulus, bulk-modulus]
aliases: [moduli elastici, modulo di Young, coefficiente di Poisson]
references:
  - title: "Elastic modulus"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Elastic_modulus"
    license: "CC-BY-SA-4.0"
    note: "Definitions of Young's, shear and bulk moduli, two moduli fix all others in an isotropic solid, zero shear and Young's moduli for fluids. Conversion formulas not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How stiff is a material? The answer depends on what one does to it. One can pull a bar, press a block from all sides, or slide the top of a block over its base. Each test gives its own ratio of stress to strain, its own **modulus**. A rubber eraser is easy to pull or shear, but very hard to squeeze into a smaller volume.

For an isotropic solid, though, [Hooke's law](linear-elasticity-and-hookes-law.md) contains only two constants. So the results of all these tests must be linked: measure any two moduli and the others follow. This page defines the moduli through the experiments that measure them and derives the links.

## Four tests, five constants

Throughout, the solid is assumed isotropic, linear and elastic, with small strains and uniform temperature. The law, in terms of the Lamé parameters $\lambda$ and $\mu$, and its inverse are

$$
\sigma_{ij}=\lambda\,\varepsilon_{kk}\,\delta_{ij}+2\mu\,\varepsilon_{ij},\qquad
\varepsilon_{ij}=\frac1{2\mu}\left(\sigma_{ij}-\frac{\lambda}{3\lambda+2\mu}\,\sigma_{kk}\,\delta_{ij}\right).
$$

**Pulling a bar with free sides.** The only stress is $\sigma_{11}=\sigma$. **Young's modulus** is the ratio of the stress to the elongation, and **Poisson's ratio** compares the contraction of the sides with that elongation:

$$
Y=\frac{\sigma_{11}}{\varepsilon_{11}},\qquad \nu=-\frac{\varepsilon_{22}}{\varepsilon_{11}} .
$$

$Y$ is in pascals and $\nu$ is a pure number. Engineering texts write $E$ for Young's modulus; $Y$ avoids confusion with energy.

**Shearing.** The only stress is $\sigma_{12}=\tau$. The **shear modulus** is $G=\tau/\gamma_{12}$, with $\gamma_{12}=2\varepsilon_{12}$ the change of the right angle. Hooke's law gives $\tau=2\mu\varepsilon_{12}=\mu\gamma_{12}$, so $G=\mu$: they are two names for one constant.

**Pressing from all sides.** With a pressure $p$ on every face, $\sigma_{ij}=-p\,\delta_{ij}$. The **bulk modulus** is the ratio of the pressure to the relative loss of volume, $K=-p/\varepsilon_{kk}$. The trace of Hooke's law, $-3p=(3\lambda+2\mu)\varepsilon_{kk}$, gives

$$
K=\lambda+\tfrac23\mu .
$$

**Pulling or pressing with the sides held fixed.** With $\varepsilon_{22}=\varepsilon_{33}=0$ the stress is $\sigma_{11}=(\lambda+2\mu)\varepsilon_{11}$. The ratio is the **longitudinal** (or P-wave) modulus

$$
M=\lambda+2\mu=K+\tfrac43G .
$$

## Young's modulus and Poisson's ratio from Lamé's constants

Put $\sigma_{11}=\sigma$ and all other stresses equal to zero in the inverse law. The trace is $\sigma_{kk}=\sigma$, so

$$
\varepsilon_{11}=\frac{\sigma}{2\mu}\left(1-\frac{\lambda}{3\lambda+2\mu}\right)=\frac{\sigma}{2\mu}\cdot\frac{2\lambda+2\mu}{3\lambda+2\mu}=\frac{(\lambda+\mu)}{\mu(3\lambda+2\mu)}\,\sigma,
\qquad
\varepsilon_{22}=-\frac{\lambda}{2\mu(3\lambda+2\mu)}\,\sigma .
$$

Hence

$$
Y=\frac{\mu(3\lambda+2\mu)}{\lambda+\mu},\qquad \nu=\frac{\lambda}{2(\lambda+\mu)} .
$$

To invert these, note that $1+\nu=(3\lambda+2\mu)/[2(\lambda+\mu)]$ and $1-2\nu=\mu/(\lambda+\mu)$. The first gives $Y=2\mu(1+\nu)$. For the second, $3K(1-2\nu)=(3\lambda+2\mu)\,\mu/(\lambda+\mu)=Y$. So

$$
G=\frac{Y}{2(1+\nu)},\qquad K=\frac{Y}{3(1-2\nu)},\qquad \lambda=\frac{Y\nu}{(1+\nu)(1-2\nu)},\qquad M=\frac{Y(1-\nu)}{(1+\nu)(1-2\nu)} .
$$

Eliminating $\nu$ between the first two gives $\dfrac9Y=\dfrac3G+\dfrac1K$, a compact form of the link: pulling a bar is partly a change of shape and partly a change of volume, and the two compliances add. In terms of $Y$ and $\nu$ the inverse law reads

$$
\varepsilon_{11}=\frac1Y\left[\sigma_{11}-\nu(\sigma_{22}+\sigma_{33})\right],\qquad \varepsilon_{12}=\frac{\sigma_{12}}{2G},
$$

and similarly for the other components. This is the form most used in engineering.

## The range of Poisson's ratio

If a stress-free solid is to be stable, every small deformation must cost energy. A pure shear costs $\tfrac12G\gamma^2$ and a pure change of volume $\tfrac12K\varepsilon_{kk}^2$ per unit volume, so $G>0$ and $K>0$. Then $Y$ is positive too, by $9/Y=3/G+1/K$. From the expressions above, $G>0$ requires $1+\nu>0$ and $K>0$ requires $1-2\nu>0$:

$$
-1<\nu<\tfrac12 .
$$

- **$\nu\to\tfrac12$.** $K/Y\to\infty$: the volume cannot change. In a stretched bar $\varepsilon_{kk}=(1-2\nu)\varepsilon_{11}$ vanishes. Rubber is close to this.
- **$\nu=0$.** The bar does not become thinner when pulled, and $M=Y$. Cork is close to this, which helps when a cork is pushed into a bottle.
- **$\nu<0$.** The bar becomes *thicker* when pulled. Such **auxetic** materials exist, for example some foams with folded cells.

Most metals, glasses and rocks lie between about $0.2$ and $0.45$.

![Shear, bulk and longitudinal moduli divided by Young's modulus, against Poisson's ratio, over the whole range allowed by stability. Towards one half the bulk and longitudinal moduli grow without limit and the solid behaves as incompressible; towards minus one the shear and longitudinal moduli do. The vertical dotted line marks 0.29, typical of steel](../../../figures/continuum-mechanics/stress-and-constitutive-laws/moduli-against-poisson-ratio.svg)

## Typical values

Values of $Y$ and $\nu$ are rounded and vary with composition and treatment. The last three columns are computed from them with the formulas above.

| Material | $Y$ (GPa) | $\nu$ | $G$ (GPa) | $K$ (GPa) | $M$ (GPa) |
|---|---|---|---|---|---|
| steel | $200$ | $0.29$ | $78$ | $159$ | $262$ |
| copper | $130$ | $0.34$ | $49$ | $135$ | $200$ |
| aluminium | $70$ | $0.35$ | $26$ | $78$ | $112$ |
| window glass | $70$ | $0.22$ | $29$ | $42$ | $80$ |
| soft rubber | $0.002$ | $0.4998$ | $0.00067$ | $1.7$ | $1.7$ |

The rubber row shows how misleading one number can be. Its Young's modulus is a hundred thousand times smaller than that of steel, its bulk modulus only about a hundred times. That bulk modulus depends entirely on the tiny difference $1-2\nu$, so in practice it is measured directly and $\nu$ is deduced from it.

## Worked examples

**A loaded wire.** A steel wire of length $L=2.0\unit{m}$ and diameter $1.0\unit{mm}$ carries a mass of $10\unit{kg}$. The section is $A=7.85\times10^{-7}\unit{m^2}$ and the stress $98.1\unit{N}/A=125\unit{MPa}$. The strain is $\sigma/Y=6.2\times10^{-4}$, so the wire lengthens by $1.25\unit{mm}$. Its diameter shrinks by $\nu\cdot6.2\times10^{-4}\cdot1.0\unit{mm}=0.18\unit{\mu m}$. The volume grows by the fraction $(1-2\nu)\cdot6.2\times10^{-4}=2.6\times10^{-4}$. The wire acts as a [spring](../../mechanics/newtonian-dynamics/spring-force.md) of constant $YA/L=7.9\times10^4\unit{N/m}$.

**Pressure at depth.** At a pressure of $100\unit{MPa}$, that of about $10\unit{km}$ of sea water, a block of steel loses the fraction $p/K=100\unit{MPa}/159\unit{GPa}=6.3\times10^{-4}$ of its volume, and each side shortens by a third of that, $2.1\times10^{-4}$.

**Poisson's ratio from two moduli.** Tests on a metal give $Y=70.0\unit{GPa}$ and $G=26.0\unit{GPa}$. Then $\nu=Y/(2G)-1=0.346$ and $K=Y/[3(1-2\nu)]=75.8\unit{GPa}$. But suppose that $G$ is uncertain by $\pm0.5\unit{GPa}$, or $2\%$. With $G=26.5$ one finds $\nu=0.321$ and $K=65\unit{GPa}$; with $G=25.5$, $\nu=0.373$ and $K=92\unit{GPa}$. A small error has become one of 14 to 21 per cent, because $1-2\nu$ is a difference of similar numbers. In practice $K$ is better measured directly, or from the speeds of sound.

## Checks

- **Dimensions.** All moduli are stresses divided by pure numbers, in pascals.
- **Consistency.** For steel $3/G+1/K=3/77.5+1/158.7=0.0450\unit{GPa^{-1}}$, which equals $9/200$.
- **Fluid.** With $G=0$, $9/Y=3/G+1/K$ gives $Y=0$: a fluid column cannot be pulled as a bar, but still has a bulk modulus.

## Common mistakes and limits

- **Mixing up stiffness and strength.** The modulus says how much a material deforms under a load, not the load at which it breaks. Mild and high-strength steel have nearly the same $Y$.
- **Mixing up modulus and stiffness of an object.** A thick bar is stiffer than a thin one of the same material: the spring constant $YA/L$ depends on the shape, $Y$ does not.
- **Using $Y$ when the sides are held.** In a very thin layer glued between rigid plates, or in a plane wave in a large block, the modulus is close to $M$. For the rubber of the table $M/Y\approx830$.
- **Using the relations for a single crystal, wood or a fibre composite.** These are anisotropic. They have more than two constants, and $G=Y/[2(1+\nu)]$ does not hold.
- **Ignoring how the test is done.** A fast compression is adiabatic and a slow one isothermal, and $K$ differs slightly. In solids at room temperature the difference is usually a few per cent or less, in gases it is large.

## Connections

The moduli are the measured face of the constants in [Hooke's law](linear-elasticity-and-hookes-law.md). $M$ and $G$ set the speeds of the two kinds of *elastic waves*. $Y$ rules *beam bending*, where the fibres of the beam are pulled and pressed with free sides. *Viscoelasticity* describes solids whose moduli depend on time, *plasticity* and *fracture mechanics* what happens when the linear range ends.
