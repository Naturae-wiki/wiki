---
id: quantum-mechanics/scattering/partial-wave-expansion
title: Partial wave expansion
summary: Decomposition of the scattering wave into angular momentum components for central potentials.
prerequisites:
  - quantum-mechanics/scattering/scattering-cross-section
  - differential-equations/special-functions/spherical-harmonics
tags: [quantum-mechanics, scattering, partial-waves, angular-momentum]
aliases: [sviluppo in onde parziali, metodo delle onde parziali]
references:
  - title: Partial-wave analysis
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Partial-wave_analysis
    license: CC-BY-SA-4.0
    note: "Checked in words the Bessel and Legendre expansion of the plane wave, the change of the outgoing part only, unit modulus of S under flux conservation, and the Coulomb caveat."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A plane wave has a definite momentum but no definite angular momentum. A central potential does the opposite: it conserves the angular momentum and changes the direction of motion. The partial wave expansion resolves this mismatch. It writes the wave as a sum of components with angular momentum $\ell=0,1,2,\dots$, each of which is scattered independently of the others. The three-dimensional problem becomes a list of one-dimensional ones, and at low energy the list is short.

## The idea in words

Imagine the beam divided into rings around its axis. A classical particle with momentum $p=\hbar k$ in the ring at distance $b$ has angular momentum $L=\hbar kb$. If the angular momentum is $\hbar\ell$, the distance is $b=\ell/k$. The component $\ell$ of the wave therefore corresponds roughly to the ring between $b=\ell/k$ and $b=(\ell+1)/k$, whose area is

$$
\pi\,\frac{(\ell+1)^2-\ell^2}{k^2}=\frac{\pi(2\ell+1)}{k^2}
$$

If the potential has a range $R$, rings with $b>R$ miss it. Only values of $\ell$ up to about $kR$ matter. For a slow particle with $kR\ll1$ only $\ell=0$ is left, and the scattered wave is the same in all directions.

## Precise statement

A particle of mass $\mu$ and wave number $k=\sqrt{2\mu E}/\hbar$ moves along $z$ in a central, localized potential energy $V(r)$. With the asymptotic wave $e^{\mathrm ikz}+f(\theta)\,e^{\mathrm ikr}/r$ of the page [Scattering cross section](scattering-cross-section.md), the amplitude can be written as

$$
f(\theta)=\sum_{\ell=0}^\infty(2\ell+1)\,f_\ell\,P_\ell(\cos\theta)
$$

- $P_\ell$ is the [Legendre polynomial](../../differential-equations/special-functions/legendre-polynomials.md) of degree $\ell$, with $P_\ell(1)=1$. It is proportional to the [spherical harmonic](../../differential-equations/special-functions/spherical-harmonics.md) $Y_\ell^0$. Only $m=0$ occurs, because the beam and the potential are symmetric about $z$.
- $f_\ell$ is the **partial-wave amplitude**, a complex number with the dimension of a length that depends on $k$ but not on the angle.

It is useful to define the dimensionless number $S_\ell=1+2\mathrm ik f_\ell$. Conservation of probability requires $|S_\ell|=1$. The total cross section is a sum without interference,

$$
\sigma=\sum_{\ell=0}^\infty\sigma_\ell,\qquad\sigma_\ell=4\pi(2\ell+1)|f_\ell|^2\le\frac{4\pi(2\ell+1)}{k^2}
$$

## Derivation

**The plane wave.** The function $e^{\mathrm ikz}=e^{\mathrm ikr\cos\theta}$ solves the free equation, is regular at the origin and does not depend on $\varphi$. The regular free solutions with $m=0$ are $j_\ell(kr)P_\ell(\cos\theta)$, where $j_\ell$ is the spherical [Bessel function](../../differential-equations/special-functions/bessel-functions.md). So $e^{\mathrm ikz}=\sum_\ell c_\ell\,j_\ell(kr)P_\ell(\cos\theta)$. Set $x=kr$ and $w=\cos\theta$, multiply by $P_\ell(w)$, and integrate using $\int_{-1}^1P_\ell^2\,\dd w=2/(2\ell+1)$:

$$
c_\ell\,j_\ell(x)=\frac{2\ell+1}{2}\int_{-1}^1e^{\mathrm ixw}P_\ell(w)\,\dd w
$$

To find $c_\ell$ compare the lowest power of $x$. Powers of $w$ below $\ell$ are orthogonal to $P_\ell$, so the first contribution on the right is $(\mathrm ix)^\ell/\ell!$ times $\int w^\ell P_\ell\,\dd w=2^{\ell+1}(\ell!)^2/(2\ell+1)!$. On the left, $j_\ell(x)\approx2^\ell\,\ell!\,x^\ell/(2\ell+1)!$. The factorials cancel and leave $c_\ell=\mathrm i^\ell(2\ell+1)$:

$$
e^{\mathrm ikz}=\sum_{\ell=0}^\infty\mathrm i^\ell(2\ell+1)\,j_\ell(kr)\,P_\ell(\cos\theta)
$$

**Far from the target.** For $kr\gg\ell(\ell+1)$ the Bessel function becomes $j_\ell(kr)\approx\sin(kr-\ell\pi/2)/kr$. Write the sine with exponentials and use $\mathrm i^\ell e^{-\mathrm i\ell\pi/2}=1$ and $\mathrm i^\ell e^{\mathrm i\ell\pi/2}=(-1)^\ell$:

$$
e^{\mathrm ikz}\to\frac{1}{2\mathrm ikr}\sum_\ell(2\ell+1)P_\ell(\cos\theta)\left[e^{\mathrm ikr}-(-1)^\ell e^{-\mathrm ikr}\right]
$$

Each component is an incoming spherical wave and an outgoing one of equal strength.

**Adding the scattered wave.** The term $f\,e^{\mathrm ikr}/r$ contains only outgoing waves. Any function of $\theta$ can be expanded in Legendre polynomials, so $f=\sum(2\ell+1)f_\ell P_\ell$. Adding it changes the bracket to

$$
(1+2\mathrm ik f_\ell)\,e^{\mathrm ikr}-(-1)^\ell e^{-\mathrm ikr}
$$

The target can only alter the outgoing part, by the factor $S_\ell$.

**Why $|S_\ell|=1$.** The radial function $u_\ell(r)$ of each component obeys the radial equation of [Central potentials](../three-dimensional-problems/central-potentials.md) with $u_\ell(0)=0$. For real $V$ the equation and the condition are real, so $u_\ell$ can be chosen real, up to a constant factor. A real combination of $e^{\mathrm ikr}$ and $e^{-\mathrm ikr}$ has complex-conjugate coefficients, hence equal moduli. Comparing with the bracket gives $|S_\ell|=1$. Physically, as many particles with angular momentum $\ell$ leave as arrive. It follows that $|f_\ell|=|S_\ell-1|/2k\le1/k$.

**Total cross section.** In $\int|f|^2\,\dd\Omega$ the products of different $\ell$ vanish by orthogonality, and $\int P_\ell^2\,\dd\Omega=4\pi/(2\ell+1)$. This gives the sum stated above. The largest possible $\sigma_\ell$ is four times the area of the classical ring.

## Worked example: an impenetrable sphere

Let $V=+\infty$ for $r<R$ and $V=0$ outside. Outside, the component $\ell$ is the free one plus an outgoing wave. The exact outgoing solution is the spherical Hankel function $h_\ell=j_\ell+\mathrm in_\ell$, where $n_\ell$ is the free solution that is singular at the origin; at large $r$, $h_\ell(kr)\to(-\mathrm i)^{\ell+1}e^{\mathrm ikr}/kr$. Matching to $f_\ell\,e^{\mathrm ikr}/r$ shows that the radial part is $j_\ell(kr)+\mathrm ikf_\ell\,h_\ell(kr)$. It must vanish at $r=R$, so

$$
f_\ell=\frac{\mathrm i}{k}\,\frac{j_\ell(kR)}{h_\ell(kR)}
$$

**Numbers.** Take neutrons and a fixed sphere of radius $R=5.0\unit{fm}$, with $k=0.60\unit{fm^{-1}}$, that is $E=7.46\unit{MeV}$. Then $kR=3$, and $\pi R^2=78.5\unit{fm^2}$.

| $\ell$ | $\sigma_\ell/\pi R^2$ | largest possible |
|---|---|---|
| 0 | 0.009 | 0.444 |
| 1 | 1.291 | 1.333 |
| 2 | 1.235 | 2.222 |
| 3 | 0.256 | 3.111 |
| 4 | 0.015 | 4.000 |
| 5 | 0.0003 | 4.889 |

The sum is $2.805\,\pi R^2=220\unit{fm^2}=2.20\unit{b}$. The terms fall quickly beyond $\ell=kR=3$. The small value for $\ell=0$ is not a sign of weakness. For this wave $|kf_0|=|\sin kR|$, and $kR=3$ happens to lie close to $\pi$.

![Left: for a hard sphere with kR = 3, the cross section of each ℓ compared with its largest possible value; ℓ = 1 almost reaches it and the values beyond ℓ = 3 are negligible. Right: the angular distribution calculated with waves up to ℓ = 1, up to ℓ = 2 and with all waves; the forward peak grows from 1.0 to 6.6 in units of R squared](../../../figures/quantum-mechanics/scattering/hard-sphere-partial-waves.svg)

The angular distribution converges more slowly than the total, because it is sensitive to interference. In the forward direction the sums up to $\ell=1,2,3,4$ give $1.00,\ 3.98,\ 5.93,\ 6.47$ in units of $R^2$ per steradian, and the final value is $6.55$. Forward scattering is strong because all $P_\ell(1)=1$ add up.

## Checks

**Low energy.** For $kR\to0$ only $\ell=0$ survives, $f_0\to-R$ and $\sigma\to4\pi R^2$. This is four times the geometrical area. A long wave surrounds the sphere and is scattered by its whole surface.

**High energy.** Summing the series numerically gives $\sigma/\pi R^2=2.40$ at $kR=10$, $2.09$ at $100$ and $2.02$ at $1000$. The limit is $2$ and not $1$. One area $\pi R^2$ is reflected. A second one is diffracted into a narrow forward cone: it is the wave that must exist behind the sphere to cancel the incident wave and form the shadow.

**Dimensions.** $f_\ell$ is $1/k$ times a pure number, a length.

## Common mistakes

- **Looking for interference in $\sigma$.** Different $\ell$ interfere in $\dd\sigma/\dd\Omega$, but not in the total cross section.
- **Cutting the sum at too small $\ell$.** The estimate $\ell\approx kR$ marks where the terms begin to fall. A few more are needed for accurate angular distributions.
- **Forgetting the factor $2\ell+1$.** Some books include it in the definition of $f_\ell$, and some omit the factor $1/k$. Conventions must be compared before formulas are combined.
- **Applying it to a Coulomb potential unchanged.** An infinite range means that all $\ell$ contribute. The $1/r$ part is then solved separately and the expansion is applied to the rest.

## Limits and connections

In practice the expansion turns scattering into a routine calculation. For each $\ell$ one integrates the radial equation outwards from the origin, compares the result with the free solutions beyond the range of the potential, and reads off $f_\ell$. The process stops when further values of $\ell$ no longer change the result. In the opposite direction, measured angular distributions are fitted with a few $f_\ell$, which then serve as data on the force.

The method requires a central potential. A spin-orbit force needs the total angular momentum in place of $\ell$. If particles can be absorbed, the outgoing wave is weaker than the incoming one and $|S_\ell|<1$.

At high energy the number of terms grows like $kR$, and the *Born approximation* is often simpler. The condition $|S_\ell|=1$ means that each wave is described by one real angle; the page *Phase shifts* develops this. The numbers $S_\ell$ are the diagonal elements of the *Scattering matrix*.
