---
id: quantum-field-theory/non-perturbative-solutions/magnetic-monopoles
title: Magnetic monopoles
summary: Topological solitons of gauge theories carrying magnetic charge, such as the 't Hooft-Polyakov monopole.
prerequisites: [quantum-field-theory/non-perturbative-solutions/solitons, quantum-field-theory/electroweak-theory/higgs-mechanism]
tags: [quantum-field-theory, non-perturbative, magnetic-monopole, topological-charge, charge-quantization]
aliases: [monopoli magnetici, "monopolo di 't Hooft-Polyakov"]
references:
  - title: Shapes of magnetic monopoles in effective SU(2) models
    author: P. Beneš, F. Blaschke
    url: https://arxiv.org/abs/2303.15602
    license: CC-BY-4.0
    note: "Sections II to V: SU(2) theory with a scalar triplet, boundary conditions of H and K, first-order equations, mass 4 pi v/g and magnetic charge."
  - title: Hidden BPS states of electroweak monopole and a new bound estimate
    author: A. Gunawan, H. S. Ramadhan, I. Prasetyo
    url: https://arxiv.org/abs/2404.08881
    license: CC-BY-4.0
    note: "Introduction and references: Dirac string, papers of 1974 to 1976, vacuum manifold of the Standard Model and its trivial second homotopy group."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cut a bar magnet in two and you obtain two magnets, each with a north and a south pole. A single pole, the magnetic counterpart of an electric charge, has never been confirmed in an experiment. Theory looks at the matter differently. In 1931 Paul Dirac showed that quantum mechanics permits a magnetic pole, provided that electric charge comes in multiples of a unit. In 1974 Gerard 't Hooft and Alexander Polyakov, independently, showed that some gauge theories do not merely permit poles: they contain them as [solitons](solitons.md), with a finite size and a calculable mass. The picture to keep in mind is a hedgehog. The Higgs field is a small arrow at each point of space, and in a monopole every arrow points away from the centre. No smooth change confined to a finite region can comb the spines flat.

Natural units $\hbar = c = 1$ are used, with charges in Heaviside–Lorentz units, so that $\alpha = e^2/4\pi$.

## Dirac's condition

A pole of magnetic charge $Q_m$ has the field $\vec B = Q_m\,\vers{r}/4\pi r^2$, and the flux through a sphere around it is $Q_m$. A vector potential with $\vec B = \nabla\times\vec A$ defined on the whole sphere would give zero flux. Two potentials are needed, one for the northern and one for the southern part. In polar angles $\theta$, $\varphi$,

$$
\vec A_N = \frac{Q_m}{4\pi r}\,\frac{1 - \cos\theta}{\sin\theta}\,\vers{\varphi}, \qquad \vec A_S = -\frac{Q_m}{4\pi r}\,\frac{1 + \cos\theta}{\sin\theta}\,\vers{\varphi} .
$$

The first is regular except on the negative $z$ axis, the second except on the positive one. Where both hold, their difference is a gradient:

$$
\vec A_N - \vec A_S = \frac{Q_m}{2\pi r\sin\theta}\,\vers{\varphi} = \nabla\left(\frac{Q_m\varphi}{2\pi}\right) .
$$

It is a gauge transformation, which multiplies the wave function of a particle of charge $q$ by $e^{iqQ_m\varphi/2\pi}$. After a full turn, $\varphi \to \varphi + 2\pi$, the wave function must return to its value. Therefore

$$
qQ_m = 2\pi n, \qquad n = 0, \pm1, \pm2, \dots
$$

If one pole exists anywhere, all electric charges are multiples of $2\pi/Q_m$. In this treatment the pole itself is a point, with infinite field energy.

## The 't Hooft–Polyakov monopole

**The model.** Take the gauge group SU(2) with coupling $g$ and three real scalars $\phi^a$ that rotate as a vector:

$$
\mathcal L = -\tfrac14F^a_{\mu\nu}F^{a\,\mu\nu} + \tfrac12(D_\mu\phi)^a(D^\mu\phi)^a - \tfrac\lambda4\left(\phi^a\phi^a - v^2\right)^2, \qquad (D_\mu\phi)^a = \partial_\mu\phi^a - g\epsilon^{abc}A^b_\mu\phi^c .
$$

A vacuum has $\phi$ of length $v$ in a fixed direction. By the [Higgs mechanism](../electroweak-theory/higgs-mechanism.md), rotations about that direction remain a symmetry, and their gauge field is a photon. The other two gauge bosons, $W^\pm$, get the mass $m_W = gv$ and have electric charge $\pm g$. The Higgs particle has mass $m_H = \sqrt{2\lambda}\,v$.

**The topological charge.** For a static field with only magnetic components the energy is

$$
E = \int\dd^3x\left[\tfrac12B^a_iB^a_i + \tfrac12(D_i\phi)^a(D_i\phi)^a + \tfrac\lambda4(\phi^a\phi^a - v^2)^2\right], \qquad B^a_i = -\tfrac12\epsilon_{ijk}F^a_{jk} .
$$

If $E$ is finite, $|\phi| \to v$ far away. The direction of $\phi$ may still depend on the direction in space. This defines a map from the sphere at infinity to the sphere $|\phi| = v$ of vacua. Such maps are classified by an integer $n$, the number of times the first sphere covers the second, as explained in [topology for physicists](../../geometry/differential-geometry/topology-for-physicists.md). A continuous change cannot alter an integer, so a field with $n = 1$ never decays into the vacuum. This integer takes the place of the kink's charge.

**The hedgehog.** The simplest field with $n = 1$ has $\phi$ parallel to the position vector:

$$
\phi^a = vH(\xi)\,\frac{x^a}{r}, \qquad A^a_i = -\epsilon_{aij}\frac{x^j}{gr^2}\left[1 - K(\xi)\right], \qquad \xi = gvr = m_Wr .
$$

Here $A^a_i$ has a lower space index. At the centre $H(0) = 0$ and $K(0) = 1$, so that the fields are regular. Far away $H \to 1$ and $K \to 0$.

**Why a gauge field is needed.** Without it, $\partial_i\phi^a \approx v(\delta_{ai} - \hat x_a\hat x_i)/r$, where $\hat x = \vec x/r$. The gradient energy density $v^2/r^2$ integrates to an infinite energy, in agreement with Derrick's theorem. With $K = 0$ the gauge term is

$$
-g\epsilon^{abc}A^b_i\phi^c = \frac vr\,\epsilon_{abc}\epsilon_{bij}\hat x_j\hat x_c = -\frac vr\left(\delta_{ai} - \hat x_a\hat x_i\right) ,
$$

and the derivative cancels: $D_i\phi \to 0$.

**The magnetic charge.** The potential left at large distance falls as $1/r$, so its field falls as $1/r^2$. Inserting it in $F^a_{\mu\nu}$ gives $B^a_i = -\hat x_a\hat x_i/(gr^2)$. The photon field is the component along $\phi$, $B_i = B^a_i\phi^a/v = -\hat x_i/(gr^2)$. This is the field of a pole with

$$
|Q_m| = \frac{4\pi}{g} .
$$

The sign depends on the sign conventions for $g$, and the opposite field also exists. The product with the $W$ charge is $4\pi$, that is $n = 2$ in Dirac's condition. Matter in SU(2) doublets has charge $\pm g/2$ and gives $n = 1$. Dirac's condition is thus satisfied automatically, and no string or singular point is present.

![Left: arrows of the scalar field in a plane through the centre of the monopole, pointing outward and shrinking to zero at the centre; the dashed circle has the radius 1/m_W. Right: scalar profile H, rising from 0 to 1, and gauge profile K, falling from 1 to 0, against distance in units of 1/m_W, for a Higgs mass equal to the W mass, solid, and for a massless Higgs particle, dashed](../../../figures/quantum-field-theory/non-perturbative-solutions/monopole-hedgehog-and-profiles.svg)

## The mass

As for the kink, complete the square:

$$
E = \int\dd^3x\left[\tfrac12\left(B^a_i \pm (D_i\phi)^a\right)^2 + V\right] \mp \int\dd^3x\,B^a_i(D_i\phi)^a .
$$

The identity $D_iB_i = 0$, which follows from the definition of $F$, turns the last integrand into the divergence $\partial_i(B^a_i\phi^a)$. Its integral is the flux at infinity, $vQ_m$. Choosing the sign that makes the term positive,

$$
M \ge v\,|Q_m| = \frac{4\pi v}{g} = \frac{m_W}{\alpha_g}, \qquad \alpha_g = \frac{g^2}{4\pi} .
$$

This is the **Bogomolny bound**. It is reached only for $\lambda \to 0$, with $|\phi| \to v$ kept as a boundary condition, by fields with $B^a_i = \mp(D_i\phi)^a$. With the hedgehog this becomes, a prime denoting $\dd/\dd\xi$,

$$
K' = -KH, \qquad H' = \frac{1 - K^2}{\xi^2} .
$$

The solution, found by Prasad and Sommerfield in 1975, is

$$
K = \frac{\xi}{\sinh\xi}, \qquad H = \coth\xi - \frac1\xi .
$$

To verify the first equation, take the logarithm: $K'/K = 1/\xi - \coth\xi = -H$. For the second, $H' = 1/\xi^2 - 1/\sinh^2\xi = (1 - K^2)/\xi^2$.

For $\lambda > 0$ the mass is $M = C\,m_W/\alpha_g$, where $C$ depends on $m_H/m_W$. Solving the field equations numerically gives

| $m_H/m_W$ | $0$ | $0.141$ | $1$ | $4.47$ | $\infty$ |
|---|---|---|---|---|---|
| $C$ | $1$ | $1.055$ | $1.238$ | $1.494$ | $1.787$ |

The mass is thus known within a factor of $1.8$ even if the Higgs mass is not. It grows as $1/g$ at fixed $v$. A weakly coupled theory has heavy monopoles, which perturbation theory does not show.

## Worked examples

**A Dirac pole in the laboratory.** In SI units, with $Q_m$ measured in webers, the smallest pole compatible with the electron charge is $Q_m = h/e = 4.136\times10^{-15}\unit{Wb}$. At a distance of $1\unit{nm}$ its field is $Q_m/4\pi r^2 = 329\unit{T}$. Two such poles attract or repel each other $1/(4\alpha^2) = 4.7\times10^3$ times as strongly as two electrons at the same distance.

**A grand unified monopole.** Theories that unite the strong and electroweak forces in a group such as SU(5) contain monopoles, because the electromagnetic U(1) is then part of a larger group. With gauge bosons of $10^{16}\unit{GeV}$ and $\alpha_g = 1/40$, illustrative values, the mass is about $4\times10^{17}\unit{GeV}$, or $0.7\unit{\mu g}$. No accelerator can produce such a particle. One looks for relics of the early universe that cross a detector slowly. The MACRO experiment at Gran Sasso found none and set an upper limit of $1.4\times10^{-16}\unit{cm^{-2}\,s^{-1}\,sr^{-1}}$ on their flux, at 90% confidence, for speeds above $4\times10^{-5}$ of the speed of light.

## Checks

- **Dimensions.** $v/g$ is a mass, and $Q_m$ is a number, as $qQ_m = 2\pi n$ requires.
- **Classical treatment.** The core has a radius of about $1/m_W$, and the quantum wavelength of the monopole is $1/M \approx \alpha_g/m_W$. For $\alpha_g \ll 1$ the object is much larger than its wavelength, so the classical solution is a good first approximation.
- **Unbroken theory.** For $v \to 0$ the bound goes to zero and the core becomes infinite. Without a Higgs field there is no soliton.

## Common mistakes and limits

- **Looking for this monopole in the Standard Model.** There the vacua form the sphere $S^3$, and every map from $S^2$ to $S^3$ can be shrunk to a point. The masses of $W$ and $Z$ do not imply a monopole.
- **Thinking that $\nabla\cdot\vec B = 0$ fails everywhere.** It fails in the core, where the photon is not separate from the other gauge fields. Outside, the ordinary Maxwell equations hold.
- **Using $m_W = gv$ in the electroweak theory.** There the scalar is a doublet and $M_W = \frac12gv$.
- **Taking the hedgehog for a magnetic field.** The arrows are directions in the internal space. They can be turned locally by a gauge transformation, but not everywhere without a singularity.
- **Applying the charge condition to quarks alone.** Fractional charges seem to require a larger pole. A monopole can also carry colour-magnetic charge, and the condition then involves both.

## Connections

The construction follows the kink on the page on [solitons](solitons.md), with the vacua of the [Higgs mechanism](../electroweak-theory/higgs-mechanism.md) forming a sphere. The two potentials of Dirac are the standard example of a connection on a nontrivial bundle, described under [fiber bundles and gauge connections](../../geometry/differential-geometry/fiber-bundles-and-gauge-connections.md). *Instantons* use the same argument with one more dimension. *Grand unification* discusses the theories in which monopoles are expected.
