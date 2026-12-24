---
id: continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics
title: "Fracture mechanics"
summary: "The study of crack growth in solids, with stress concentration and the Griffith criterion."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/elastic-moduli]
tags: [continuum-mechanics, fracture, cracks, griffith-criterion, stress-intensity-factor, toughness]
aliases: [meccanica della frattura, criterio di Griffith, tenacità alla frattura]
references:
  - title: "Fracture mechanics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fracture_mechanics"
    license: "CC-BY-SA-4.0"
    note: "Checked the measured and theoretical strength of glass, Griffith's energy argument, the role of plastic dissipation in steel and the scaling of the plastic zone."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To cut glass, one scratches it and bends it. The scratch is a fraction of a millimetre deep in a sheet several millimetres thick, so it hardly reduces the section that carries the load. Yet the sheet breaks there, at a load far below the one it would otherwise bear. Strength, it seems, is not only a property of the material. It depends on the flaws.

Two facts explain this. First, a crack concentrates stress at its tip. Second, and more useful, a crack that grows releases elastic energy from the material around it, but must pay for the new surface it creates. If the release exceeds the price, the crack runs. **Fracture mechanics** turns this balance into numbers: given a crack, what stress is safe; given a stress, what crack is tolerable.

## How strong should a solid be?

To separate two planes of atoms one must create two new surfaces, each costing the **surface energy** $\gamma_s$, in $\mathrm{J/m^2}$ (the subscript distinguishes it from the shear strain). A rough estimate takes the planes a distance $d$ apart, with a pull that rises as $\sigma_\text{th}\sin(\pi x/d)$ with the extra separation $x$ and returns to zero at $x=d$. The initial slope must agree with [Young's modulus](elastic-moduli.md) $Y$, so $\sigma_\text{th}\,\pi/d=Y/d$ and $\sigma_\text{th}=Y/\pi$. If the range of the pull is fixed instead by requiring that its total work be $2\gamma_s$, the same steps give $\sigma_\text{th}=\sqrt{Y\gamma_s/d}$, of similar size: for glass, with $Y=70\unit{GPa}$, $\gamma_s\approx1\unit{J/m^2}$ and $d=0.3\unit{nm}$, about $15\unit{GPa}$.

Ordinary glass breaks at some tens of megapascals, up to about a hundred: a hundred times less, or worse. Something must multiply the stress locally.

## Stress concentration

Take a large plate pulled with stress $\sigma$, with an elliptical hole of half-length $a$ across the pull and half-width $b$ along it. The solution of the equations of plane elasticity, quoted here without proof, gives at the ends of the long axis

$$
\sigma_\text{max}=\sigma\left(1+\frac{2a}{b}\right)=\sigma\left(1+2\sqrt{\frac{a}{\rho_t}}\right),
$$

where $\rho_t=b^2/a$ is the radius of curvature at the tip. A circular hole triples the stress, whatever its size. A crack $1\unit{\mu m}$ in half-length with a tip of radius $1\unit{nm}$ multiplies it by $64$.

For an ideally sharp crack $\rho_t\to0$ and the stress is infinite, for any load at all. A criterion based on the greatest stress would say that a sharply cracked body has no strength, which is false. The way out, due to Griffith, is to compare energies.

## Griffith's energy balance

Assume an isotropic, linear elastic plate in plane stress (thin, with free faces), large compared with a straight crack of length $2a$ that goes right through it, perpendicular to a uniform pull $\sigma$. Let the edges of the plate be held fixed, so that no external work is done while the crack grows.

**Energy released.** Under load the crack opens. Elasticity theory gives the displacement of each face at the distance $x$ from the centre:

$$
u(x)=\frac{2\sigma}{Y}\sqrt{a^2-x^2} .
$$

Imagine closing the crack again by pulling its faces together with forces that grow from zero to $\sigma$ per unit area. At the end the plate is uniformly stretched, as if the crack were not there. The work needed, per unit thickness, is the energy which the opening of the crack released. It is half the final stress times the volume closed:

$$
\Delta U=\tfrac12\sigma\int_{-a}^{a}2u\,\dd x=\frac{2\sigma^2}{Y}\int_{-a}^{a}\sqrt{a^2-x^2}\,\dd x=\frac{\pi\sigma^2a^2}{Y},
$$

because the last integral is the area of a half disc, $\pi a^2/2$.

**Energy paid.** The crack has two faces of length $2a$, so it costs $4a\gamma_s$ per unit thickness.

**Balance.** The energy relative to the plate without a crack is

$$
U(a)=4a\gamma_s-\frac{\pi\sigma^2a^2}{Y} .
$$

The cost grows as $a$, the gain as $a^2$. For small $a$ the cost wins, for large $a$ the gain, and between them is a maximum where $\dd U/\dd a=0$:

$$
4\gamma_s=\frac{2\pi\sigma^2a}{Y}\qquad\Rightarrow\qquad \sigma_f=\sqrt{\frac{2Y\gamma_s}{\pi a}} .
$$

This is the **Griffith criterion**. At a stress below $\sigma_f$ the crack does not grow. Above it, growth lowers the energy, and the longer the crack the more it lowers it: the growth is unstable, and the plate breaks. If the load is kept constant instead of the edges, the loading device does work, half of which goes into elastic energy, and the energy available for the crack is the same.

![Left: energy of a cracked glass plate per unit thickness, computed for a surface energy of 1 J/m² and a stress of 50 MPa. The cost of the surfaces (dotted) grows in proportion to the half-length, the elastic energy released (dashed) as its square; their sum (full line) has a maximum at 18 micrometres, beyond which the crack runs. Right: stress ahead of the tip, on the line of the crack; the full line is the elastic solution, the dashed one its square-root form near the tip](../../../figures/continuum-mechanics/stress-and-constitutive-laws/griffith-energy-and-tip-stress.svg)

## Toughness and the stress intensity factor

Define the **energy release rate** $\mathcal G$ as the energy released per unit area of crack advance, in $\mathrm{J/m^2}$. In the plate above both tips advance, so for each

$$
\mathcal G=\frac12\frac{\dd(\Delta U)}{\dd a}=\frac{\pi\sigma^2a}{Y} .
$$

The crack grows when $\mathcal G$ reaches a critical value $\mathcal G_c$. For Griffith's ideal brittle solid $\mathcal G_c=2\gamma_s$. In a metal, the material near the tip deforms plastically before it separates, and this can dissipate thousands of times more energy than the surfaces cost. The argument survives if $\mathcal G_c$ is *measured* and the plastic zone is small compared with the crack and the body.

The same criterion can be stated with stresses. On the line of the crack, beyond its tip, the elastic solution is

$$
\sigma_{yy}=\frac{\sigma\,x}{\sqrt{x^2-a^2}},\qquad x>a .
$$

Put $x=a+r$ with $r\ll a$. Then $x^2-a^2=r(2a+r)\approx2ar$, and

$$
\sigma_{yy}\approx\sigma\sqrt{\frac{a}{2r}}=\frac{K_I}{\sqrt{2\pi r}},\qquad K_I=\sigma\sqrt{\pi a} .
$$

All the information about load and crack is contained in one number, the **stress intensity factor** $K_I$, in $\mathrm{Pa\,m^{1/2}}$. The index I marks a crack being opened by a pull, and $K_I$ is unrelated to the bulk modulus. In other geometries $K_I=f\sigma\sqrt{\pi a}$ with a numerical factor $f$ of order 1; for a short crack of depth $a$ at an edge $f\approx1.12$. Comparing with $\mathcal G$,

$$
\mathcal G=\frac{K_I^2}{Y}\quad\text{(plane stress)},\qquad \mathcal G=\frac{K_I^2(1-\nu^2)}{Y}\quad\text{(plane strain)},
$$

the second for thick plates, where the lateral contraction is prevented. Fracture occurs at $K_I=K_c$, the **fracture toughness**. In metals its measured value depends on the thickness of the plate, and is lowest in thick plates, in plane strain.

**Plastic zone.** The stress cannot exceed the yield stress $\sigma_y$ by much. Setting $K_I/\sqrt{2\pi r}=\sigma_y$ gives the order of magnitude of the size of the yielded region, $r_y\approx K_I^2/(2\pi\sigma_y^2)$.

## Worked examples

**Glass.** With $Y=70\unit{GPa}$ and $\gamma_s=1\unit{J/m^2}$ (assumed), a crack of half-length $1\unit{\mu m}$ gives $\sigma_f=\sqrt{2\cdot7\times10^{10}/(\pi\cdot10^{-6})}=211\unit{MPa}$. With $100\unit{\mu m}$ it is $21\unit{MPa}$, and with $1\unit{mm}$ only $6.7\unit{MPa}$. Invisible flaws are enough to account for the ordinary strength of glass, and thin fibres with small flaws can be much stronger.

**A steel plate.** Take $K_c=50\unit{MPa\,m^{1/2}}$ and $\sigma_y=500\unit{MPa}$, plausible for a structural steel, and a working stress of $200\unit{MPa}$. The critical half-length of a central crack is

$$
a_c=\frac1\pi\left(\frac{K_c}{\sigma}\right)^2=\frac1\pi\left(\frac{50}{200}\right)^2\unit{m}=20\unit{mm} .
$$

The energy per unit area is $\mathcal G_c=K_c^2/Y=12.5\unit{kJ/m^2}$ (plane stress), some $6000$ times the $2\gamma_s=2\unit{J/m^2}$ of the ideal glass above. The plastic zone is $r_y\approx1.6\unit{mm}$, small compared with $a_c$, so the linear theory is acceptable. Doubling the stress divides $a_c$ by four, to $5\unit{mm}$; the theory is then less accurate, because $r_y$ is no longer much smaller than $a_c$.

## Checks

- **Dimensions.** $Y\gamma_s/a$ is $\mathrm{Pa\cdot(Pa\,m)/m}=\mathrm{Pa^2}$, since $1\unit{J/m^2}=1\unit{Pa\,m}$.
- **Atomic limit.** For $a$ of the order of the atomic spacing $\sigma_f\sim\sqrt{Y\gamma_s/a}$, the theoretical strength.
- **Far from the tip.** The full solution tends to $\sigma$ as $x\to\infty$, whereas the square-root form tends to zero: it is valid only near the tip.

## Common mistakes and limits

- **Confusing toughness with strength.** Within a family of alloys, a treatment that raises the yield stress often lowers $K_c$.
- **Mixing $a$ and $2a$.** The half-length enters for an internal crack, the full depth for an edge crack.
- **Reading the infinite stress literally.** It signals that linear elasticity fails at the tip. $K_I$ is still meaningful if that region is small.
- **Applying the linear theory to very ductile metals or small pieces.** If the plastic zone is not small, nonlinear theories are needed.
- **Thinking that a crack below the critical length is harmless.** Repeated loads make it advance a little at each cycle (**fatigue**), and water or other agents can make it creep, until it reaches $a_c$. Hence periodic inspections.

## Connections

The page uses the elastic energy of [Hooke's law](linear-elasticity-and-hookes-law.md) and the [moduli](elastic-moduli.md). The maximum of $U(a)$ is an unstable equilibrium, as in the page on [stability](../../mechanics/work-and-energy/stability-of-equilibrium.md), and the competition between a surface cost and a bulk gain returns in the nucleation of a droplet or a crystal. *Plasticity* explains the origin of toughness in metals, and *dislocations* what happens in the plastic zone.
