---
id: relativity/foundations-of-general-relativity/einstein-field-equations
title: Einstein field equations
summary: The equations relating spacetime curvature to the energy and momentum of matter.
prerequisites: [relativity/foundations-of-general-relativity/ricci-tensor, relativity/foundations-of-general-relativity/equivalence-principle]
tags: [general-relativity, einstein-field-equations, energy-momentum-tensor, cosmological-constant, gravitation]
aliases: [equazioni di campo di Einstein, equazione di campo di Einstein]
references:
  - title: "Twenty-Three Lectures on General Relativity"
    author: "William H. Kinney"
    url: "https://arxiv.org/abs/2612.06502"
    license: "CC-BY-SA-4.0"
    note: "Chapter 10: requirements on the equations, constant, trace-reversed and vacuum forms, geodesic motion of dust (opposite Riemann sign)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Newton's gravity has two halves. One says how masses produce a potential, the other how bodies move in it. General relativity replaces both. The second half is already in place: bodies in free fall follow geodesics of the metric. The first half is a law that says which metric a given distribution of matter produces, and this is what the **Einstein field equations** provide. Energy and momentum on one side, curvature on the other, compared at each event of spacetime.

The equations are local. Matter here fixes only part of the curvature here. The rest, the part felt in the vacuum around a star, is tied to it through the way curvature must vary from point to point, much as the electric field extends outside the charges that produce it.

## Statement

We use the signature $(-,+,+,+)$, $x^0 = ct$, and the [Ricci tensor](ricci-tensor.md) $R_{\mu\nu}$ and scalar $R$ in the conventions of their page. The equations are

$$
G_{\mu\nu} = R_{\mu\nu} - \tfrac12R\,g_{\mu\nu} = \frac{8\pi G}{c^4}\,T_{\mu\nu} .
$$

- $G_{\mu\nu}$ is the Einstein tensor, in $\mathrm{m^{-2}}$.
- $T_{\mu\nu}$ is the symmetric **energy-momentum tensor** of everything except gravity: matter, radiation, fields. Its unit is $\mathrm{J/m^3}$, the same as $\mathrm{Pa}$.
- $G$ without indices is Newton's constant. We write $\kappa = 8\pi G/c^4 = 2.08\times10^{-43}\unit{m^{-2}}$ per $\mathrm{J/m^3}$.

The indices are taken for coordinates that are lengths.

**The source.** For an observer at rest in a local inertial frame, $T^{00}$ is the energy density, $c\,T^{0i}$ the energy flux, and $T^{ij}$ the stress, with pressure on the diagonal (see [energy-momentum tensor](../../mechanics/classical-field-theory/energy-momentum-tensor.md)). These components do not depend on the choice of signature; the trace $g^{\mu\nu}T_{\mu\nu}$ does, and changes sign with it. A **perfect fluid** with mass density $\rho$ (energy density divided by $c^2$) and pressure $p$ in its rest frame, and four-velocity $U^\mu$, has

$$
T_{\mu\nu} = \left(\rho + \frac p{c^2}\right)U_\mu U_\nu + p\,g_{\mu\nu} .
$$

In the rest frame this is $\operatorname{diag}(\rho c^2, p, p, p)$. Matter without pressure is called **dust**.

## How the equations are found

The field equations are a law of nature and cannot be proved from earlier ones. A few reasonable demands, however, leave almost no choice.

1. **Same form in all coordinates.** Both sides must be tensors.
2. **The source is $T_{\mu\nu}$.** Mass density is not a scalar. An observer in motion sees more energy per particle and a contracted volume, and measures a density larger by $\gamma^2$. It is one component of $T_{\mu\nu}$, so all of them must appear.
3. **Second order.** Newton's equation $\nabla^2\Phi = 4\pi G\rho$ has second derivatives of $\Phi$, and $g_{00}\approx-(1 + 2\Phi/c^2)$. So the left side should contain up to second derivatives of the metric, that is, curvature.
4. **Local conservation.** In special relativity $\partial^\mu T_{\mu\nu} = 0$. By the [equivalence principle](equivalence-principle.md) this holds in each local inertial frame, which in general coordinates means $\nabla^\mu T_{\mu\nu} = 0$. The left side must have zero divergence too.

A combination linear in curvature has the form $R_{\mu\nu} + bRg_{\mu\nu} + \Lambda g_{\mu\nu}$, up to an overall factor. From the contracted Bianchi identity, $\nabla^\mu R_{\mu\nu} = \frac12\nabla_\nu R$, its divergence is $(\frac12 + b)\nabla_\nu R$. It vanishes for every metric only if $b = -\frac12$. We are led to $G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa T_{\mu\nu}$, with two constants to be determined. A theorem by Lovelock shows that in four dimensions linearity need not even be assumed: a symmetric, divergence-free tensor made from the metric and its first two derivatives must have this form. For now set $\Lambda = 0$.

**A second form.** Contract both sides with $g^{\mu\nu}$. Since $g^{\mu\nu}G_{\mu\nu} = -R$, we get $R = -\kappa T$, with $T = g^{\mu\nu}T_{\mu\nu}$. Insert this in the equations:

$$
R_{\mu\nu} = \kappa\left(T_{\mu\nu} - \tfrac12T\,g_{\mu\nu}\right).
$$

In vacuum, $T_{\mu\nu} = 0$ and the equations are simply $R_{\mu\nu} = 0$.

**The constant.** Take dust at rest with density $\rho$ in a weak static field. To lowest order $T_{00} = \rho c^2$, $g_{00} = -1$ and $T = -\rho c^2$. Then

$$
R_{00} = \kappa\left(\rho c^2 - \tfrac12\rho c^2\right) = \tfrac12\kappa\rho c^2 .
$$

The page on the Ricci tensor found $R_{00} = \nabla^2\Phi/c^2$ for such a field. Agreement with Poisson's equation, $\nabla^2\Phi = 4\pi G\rho$, requires $\frac12\kappa\rho c^2 = 4\pi G\rho/c^2$, so $\kappa = 8\pi G/c^4$.

## What the equations contain

**Pressure is a source.** For a perfect fluid $T = -\rho c^2 + 3p$. In a local inertial frame in which the fluid is at rest, the second form gives

$$
R_{00} = \frac{4\pi G}{c^2}\left(\rho + \frac{3p}{c^2}\right).
$$

A small ball of particles that feel only gravity, released at rest with respect to the fluid, has $\ddot V/V = -c^2R_{00}$, so what makes it shrink is $\rho + 3p/c^2$ and not $\rho$ alone. For ordinary matter $p\ll\rho c^2$ and the difference is negligible. For radiation $p = \rho c^2/3$, and the effect is twice that of dust with the same energy density.

**The motion of matter.** The identity $\nabla^\mu G_{\mu\nu} = 0$ forces $\nabla^\mu T_{\mu\nu} = 0$. For dust, $T^{\mu\nu} = \rho U^\mu U^\nu$ and

$$
0 = \nabla_\mu(\rho U^\mu U^\nu) = U^\nu\,\nabla_\mu(\rho U^\mu) + \rho\,U^\mu\nabla_\mu U^\nu .
$$

Multiply by $U_\nu$. As $U_\nu U^\nu = -c^2$ is constant, $U_\nu U^\mu\nabla_\mu U^\nu = 0$, and there remains $\nabla_\mu(\rho U^\mu) = 0$: mass is conserved. Then the second term must vanish by itself, $U^\mu\nabla_\mu U^\nu = 0$. Each grain follows a geodesic. In Newton's theory the law of motion is a separate postulate; here, for dust, it follows from the field equations.

**Counting.** There are $10$ equations for the $10$ functions $g_{\mu\nu}$. But the $4$ identities $\nabla^\mu G_{\mu\nu} = 0$ leave only $6$ independent equations for the evolution. This is as it should be: the $4$ coordinates may be chosen freely, so $4$ of the $10$ functions cannot be determined by physics.

**Nonlinearity.** The curvature contains products of $\Gamma$ and the inverse metric. The sum of two solutions is in general not a solution, and exact solutions are known mainly for cases with much symmetry.

## The cosmological constant

The term allowed above gives

$$
G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa T_{\mu\nu},
$$

with $\Lambda$ in $\mathrm{m^{-2}}$. In the signature $(+,-,-,-)$ the metric changes sign and $G_{\mu\nu}$ and $T_{\mu\nu}$ do not, so the term is written $-\Lambda g_{\mu\nu}$. Moved to the right, it acts like a fluid with $T_{\mu\nu} = -(\Lambda/\kappa)\,g_{\mu\nu}$. Comparison with the perfect fluid gives $p = -\rho c^2$ and $\rho = \Lambda c^2/(8\pi G)$, a constant density with negative pressure. Then $\rho + 3p/c^2 = -2\rho$, and for $\Lambda > 0$ free particles are driven apart. Einstein added the term in 1917 to obtain a static universe. It is used today to describe the accelerating expansion, and is far too small to matter in the Solar System.

## Worked examples

**An expanding universe.** For the flat [FLRW metric](../../cosmology/homogeneous-universe/flrw-metric.md), $G_{00} = 3\dot a^2/(c^2a^2)$. With matter at rest in these coordinates $T_{00} = \rho c^2$, and the $00$ equation reads

$$
\frac{3}{c^2}\frac{\dot a^2}{a^2} = \frac{8\pi G}{c^4}\,\rho c^2
\quad\Longrightarrow\quad
\left(\frac{\dot a}a\right)^2 = \frac{8\pi G}3\,\rho ,
$$

the first *Friedmann equation* with no spatial curvature.

**How stiff is spacetime?** In water, $\rho = 1000\unit{kg/m^3}$ and $\kappa\rho c^2 = 1.87\times10^{-23}\unit{m^{-2}}$. The corresponding length is $1/\sqrt{\kappa\rho c^2} = 2.3\times10^{11}\unit{m}$, more than the distance from the Earth to the Sun. A useful measure for a body of radius $r$ and mean density $\rho$ is $L = \sqrt{3c^2/(8\pi G\rho)}$, because

$$
\left(\frac rL\right)^2 = \frac{8\pi G\rho\,r^2}{3c^2} = \frac{2GM}{rc^2},\qquad M = \tfrac43\pi r^3\rho .
$$

This ratio, the **compactness**, is $1.4\times10^{-9}$ for the Earth, $4.2\times10^{-6}$ for the Sun, and $0.34$ for a neutron star of $1.4$ solar masses and radius $12\unit{km}$. When it is small, Newton's theory is a good approximation. When it approaches $1$, Newton's theory fails.

![Radius against mean density. On the thick line the size of a body equals the curvature length set by its density, that is, its compactness 2GM/rc² is 1; the parallel lines mark smaller values. The Earth, the Sun and even a white dwarf lie far below it, a neutron star close to it. The sphere with radius equal to the speed of light over the Hubble constant, filled at the critical density, lies on the line by definition](../../../figures/relativity/foundations-of-general-relativity/density-size-compactness.svg)

## Checks

- **Dimensions.** $G/c^4$ is in $\mathrm{(m^3\,kg^{-1}\,s^{-2})/(m^4\,s^{-4}) = s^2\,kg^{-1}\,m^{-1}}$. Times $\mathrm{J/m^3 = kg\,m^{-1}\,s^{-2}}$ it gives $\mathrm{m^{-2}}$.
- **No matter.** Flat spacetime solves the equations with $T_{\mu\nu} = 0$ and $\Lambda = 0$. It is not the only solution: the field of a star outside it, and gravitational waves, also have $R_{\mu\nu} = 0$.
- **Limit $G\to0$.** Matter no longer curves spacetime, and special relativity remains possible for any $T_{\mu\nu}$.

## Common mistakes

- **"No matter here, so no curvature here."** Only the Ricci part vanishes in vacuum. Tides remain.
- **Taking mass as the only source.** Energy, momentum, pressure and stress all count.
- **Looking for the energy of gravity in $T_{\mu\nu}$.** It is not included. Since a free-falling frame removes the field at a point, gravity has no local energy density that all observers agree on.
- **Solving for the metric with a $T_{\mu\nu}$ given in advance.** $T_{\mu\nu}$ usually contains the metric, and must satisfy $\nabla^\mu T_{\mu\nu} = 0$ in the metric to be found. Matter and geometry are solved together.

## Connections

Einstein presented the equations in their final form in November 1915. They complete the chain metric, [Christoffel symbols](christoffel-symbols.md), [Riemann tensor](riemann-curvature-tensor.md), [Ricci tensor](ricci-tensor.md). The *Newtonian limit* recovers ordinary gravity in detail. The *Schwarzschild solution* solves them outside a spherical mass, the *Friedmann equations* for the universe as a whole, and *linearized gravity* finds that weak disturbances travel as waves.
