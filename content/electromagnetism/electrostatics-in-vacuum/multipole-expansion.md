---
id: electromagnetism/electrostatics-in-vacuum/multipole-expansion
title: Multipole expansion
summary: Expansion of the potential of a localized charge distribution in monopole, dipole, quadrupole and higher terms.
prerequisites: [electromagnetism/electrostatics-in-vacuum/electric-dipole]
tags: [electromagnetism, electrostatics, multipole-expansion, quadrupole, legendre-polynomials, far-field]
aliases: [sviluppo in multipoli, espansione in multipoli, momento di quadrupolo elettrico]
references:
  - title: "Electrostatic multipole contributions to the binding energy of electrons"
    author: "A. D. Alhaidari, H. Bahlouli"
    url: "https://arxiv.org/abs/2210.13986"
    license: "CC-BY-4.0"
    note: "Eq. 2: monopole, dipole and axial quadrupole terms of the potential, their powers of distance and angular factors. Tensor form and origin shift not covered."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

From far enough away every charged object looks like a point. Come closer and you notice that its charge is lopsided; closer still, that it is stretched or flattened. The multipole expansion turns this into a formula. It writes the potential of any localized charge as a sum of terms, each falling off one power of distance faster than the one before, and each carrying one more detail of the shape.

The gain is economy. Instead of the full charge density, a function of three variables, a distant observer needs a few numbers: the total charge, then the [dipole moment](electric-dipole.md), then the quadrupole moment, and so on. How many are needed depends only on how far away one stands and how accurate one wants to be.

## The statement

Let a static charge density $\rho(\vec r\,')$, in $\mathrm{C/m^3}$, vanish outside a sphere of radius $R$ centred on the origin. At a point $\vec r = r\,\vers r$ with $r > R$, in otherwise empty space and with $\phi \to 0$ at infinity,

$$
\phi(\vec r) = \frac{1}{4\pi\varepsilon_0}\left[\frac Qr + \frac{\vec p\cdot\vers r}{r^2} + \frac{1}{2r^3}\sum_{i,j}Q_{ij}\,\hat r_i\hat r_j + \dots\right]
$$

where $\hat r_i$ are the Cartesian components of $\vers r$ and

$$
Q = \int\rho\,\dd V',\qquad \vec p = \int\rho\,\vec r\,'\,\dd V',\qquad Q_{ij} = \int\rho\,\left(3x_i'x_j' - r'^2\delta_{ij}\right)\dd V'
$$

are the **monopole** moment (the total charge, in $\mathrm C$), the **dipole** moment (in $\mathrm{C\,m}$) and the **quadrupole** tensor (in $\mathrm{C\,m^2}$). The symbol $\delta_{ij}$ is 1 for $i = j$ and 0 otherwise. For point charges the integrals become sums.

The tensor $Q_{ij}$ is symmetric, and its diagonal elements add up to $3r'^2 - 3r'^2 = 0$. So of its nine elements five are independent. Some books leave out the factor 3, which must then reappear in the potential.

## Derivation

By superposition of the [potentials](electric-potential.md) of the elements $\rho\,\dd V'$,

$$
\phi(\vec r) = \frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\vec r\,')}{|\vec r - \vec r\,'|}\,\dd V'
$$

Everything lies in expanding $1/|\vec r - \vec r\,'|$ for $r' < r$. Let $\gamma$ be the angle between $\vec r$ and $\vec r\,'$. The law of cosines gives

$$
|\vec r - \vec r\,'|^2 = r^2(1 + u),\qquad u = -2\,\frac{r'}{r}\cos\gamma + \frac{r'^2}{r^2}
$$

Use $(1 + u)^{-1/2} = 1 - \tfrac12u + \tfrac38u^2 - \dots$ and collect powers of $r'/r$ up to the second. The term $-\tfrac12u$ contributes $\frac{r'}{r}\cos\gamma - \frac{r'^2}{2r^2}$, and $\tfrac38u^2$ contributes $\tfrac38\cdot4\,\frac{r'^2}{r^2}\cos^2\gamma$. So

$$
\frac{1}{|\vec r - \vec r\,'|} = \frac1r\left[1 + \frac{r'}{r}\cos\gamma + \frac{r'^2}{r^2}\,\frac{3\cos^2\gamma - 1}{2} + \dots\right]
$$

Now insert this in the integral. The first term gives $Q/r$. In the second, $r'\cos\gamma = \vers r\cdot\vec r\,'$, and $\vers r$ comes out of the integral, leaving $\vec p\cdot\vers r/r^2$. In the third, $r'\cos\gamma = \sum_i\hat r_ix_i'$, and $1 = \sum_{ij}\hat r_i\hat r_j\delta_{ij}$ because $\vers r$ is a unit vector, so

$$
r'^2\,(3\cos^2\gamma - 1) = \sum_{i,j}\hat r_i\hat r_j\left(3x_i'x_j' - r'^2\delta_{ij}\right)
$$

whose integral is $\sum_{ij}Q_{ij}\hat r_i\hat r_j$. This proves the statement up to the third term.

**All orders.** The coefficients $1$, $\cos\gamma$, $\tfrac12(3\cos^2\gamma - 1)$ are the first [Legendre polynomials](../../differential-equations/special-functions/legendre-polynomials.md) $P_\ell(\cos\gamma)$, whose generating function is exactly this expansion. Hence

$$
\phi(\vec r) = \frac{1}{4\pi\varepsilon_0}\sum_{\ell=0}^\infty\frac{1}{r^{\ell+1}}\int\rho(\vec r\,')\,r'^\ell\,P_\ell(\cos\gamma)\,\dd V'
$$

Since $|P_\ell| \le 1$, the term of order $\ell$ is at most $(R/r)^\ell$ times $\frac{1}{4\pi\varepsilon_0r}\int|\rho|\,\dd V'$. The series converges for every $r > R$, and each further term is smaller by a factor of order $R/r$.

**Charge symmetric about an axis.** If $\rho$ does not change under rotation about the $z$ axis, then $Q_{xx} = Q_{yy}$, the off-diagonal elements vanish, and zero trace makes both equal to $-\tfrac12Q_{zz}$. With $\theta$ the angle between $\vec r$ and the axis, the quadrupole term becomes

$$
\phi_2 = \frac{1}{4\pi\varepsilon_0}\,\frac{Q_{zz}}{2r^3}\left(\cos^2\theta - \tfrac12\sin^2\theta\right) = \frac{1}{4\pi\varepsilon_0}\,\frac{Q_{zz}}{2r^3}\,P_2(\cos\theta)
$$

A positive $Q_{zz}$ describes, for positive charge, a shape stretched along the axis; a negative one a flattened shape.

![Left: potential on the axis, on logarithmic scales, of a single charge, of a pair of opposite charges and of a triple +q, -2q, +q, with spacing a between neighbours. The dashed lines are the leading multipole terms, with slopes -1, -2 and -3; the exact curves join them as the distance grows. Right: how the monopole, dipole and quadrupole terms of an axially symmetric charge vary with the angle from the vertical axis. The distance of the curve from the centre is the size of the term; solid parts are positive, dashed parts negative](../../../figures/electromagnetism/electrostatics-in-vacuum/multipole-falloff-and-patterns.svg)

## Which moments depend on the origin?

Move the origin by $\vec a$, so that every $\vec r\,'$ becomes $\vec r\,' - \vec a$. The charge $Q$ does not change, while $\vec p$ becomes $\vec p - Q\vec a$. The quadrupole tensor changes by terms containing $Q$ and $\vec p$:

$$
Q_{ij} \to Q_{ij} - 3(a_ip_j + a_jp_i) + 2\,\vec a\cdot\vec p\,\delta_{ij} + Q\,(3a_ia_j - a^2\delta_{ij})
$$

as one sees by expanding the products in the definition. So if $Q = 0$ the dipole moment is the same for every origin, and if $Q = 0$ and $\vec p = 0$ the quadrupole is too. The rule is general: *the first non-vanishing moment does not depend on the origin; the later ones in general do.* This makes sense, because the leading term is what survives at large distance, where a small shift of the origin cannot matter.

If $Q \ne 0$, choosing $\vec a = \vec p/Q$ makes the dipole moment vanish. That point is the **centre of charge**. The potential has not changed, of course, only the way it is shared among the terms. Even a single point charge has moments of all orders if the origin is not placed on it.

## Worked example: a linear quadrupole

Charges $+q$, $-2q$, $+q$ sit on the $z$ axis at $z = a$, $0$, $-a$. The total charge is zero, and the dipole moment is $qa - qa = 0$. The first moment left is

$$
Q_{zz} = 2q\,(3a^2 - a^2) = 4qa^2,\qquad \phi \approx \frac{1}{4\pi\varepsilon_0}\,\frac{2qa^2}{r^3}\,P_2(\cos\theta)
$$

Take $q = 10\unit{nC}$ and $a = 1.0\unit{cm}$. On the axis ($P_2 = 1$) at $r = 10\unit{cm}$,

$$
\phi \approx 8.988\times10^9\times\frac{2\times10^{-8}\times10^{-4}}{10^{-3}}\unit{V} = 17.98\unit{V}
$$

The exact value, $\frac{q}{4\pi\varepsilon_0}\left(\frac{1}{r-a} + \frac{1}{r+a} - \frac2r\right)$, is $18.16\unit{V}$, so the error is 1%. Combining the fractions, the exact potential is the quadrupole term divided by $1 - a^2/r^2$. The error is therefore $a^2/r^2$: $4\%$ at $5\unit{cm}$ and $25\%$ at $2\unit{cm}$. One of the outer charges alone would give about $900\unit{V}$ at $10\unit{cm}$. The cancellation is strong.

## Worked example: two unequal charges

Put $+3.0\unit{nC}$ at $z = +1.0\unit{cm}$ and $-1.0\unit{nC}$ at $z = -1.0\unit{cm}$. Then

- $Q = 2.0\unit{nC}$;
- $p_z = (3.0 + 1.0)\unit{nC}\times1.0\unit{cm} = 4.0\times10^{-11}\unit{C\,m}$;
- $Q_{zz} = 2\times(3.0 - 1.0)\unit{nC}\times(1.0\unit{cm})^2 = 4.0\times10^{-13}\unit{C\,m^2}$.

At $r = 10\unit{cm}$ and $\theta = 60^\circ$, where $\cos\theta = 0.5$ and $P_2 = -0.125$, the three terms are

$$
\phi \approx (179.75 + 17.98 - 0.22)\unit{V} = 197.50\unit{V}
$$

The direct sum over the two charges gives $197.34\unit{V}$; the difference is mostly the next term, $-0.16\unit{V}$. The monopole alone is off by 9%, with the dipole the error drops to 0.2%.

The centre of charge is at $z = p_z/Q = 2.0\unit{cm}$, *outside* the segment between the charges, which can happen when the signs differ. Seen from there the dipole term is absent.

## Checks

- **Dimensions.** $Q_{ij}/(\varepsilon_0r^3)$ has units $\mathrm{C\,m^2}/(\mathrm{C\,V^{-1}m^{-1}}\cdot\mathrm{m^3}) = \mathrm V$.
- **Sphere.** For a spherically symmetric charge centred on the origin, $\int x'^2\rho\,\dd V' = \tfrac13\int r'^2\rho\,\dd V'$, so $Q_{ij} = 0$. All higher moments vanish as well, because $P_\ell$ with $\ell \ge 1$ averages to zero over directions. Only $Q/r$ remains, as Gauss's law says.
- **Dipole recovered.** For $+q$ and $-q$ at $\pm\vec d/2$, $Q = 0$, $\vec p = q\vec d$ and $Q_{ij} = 0$, since the products $x_i'x_j'$ are equal at the two points and the charges opposite. The first correction to the dipole formula is thus smaller by $(d/r)^2$, not $d/r$.

## Common mistakes and limits

- **Using the expansion inside the charge.** For $r < R$ the series in $1/r$ in general fails. Charges farther out than $r$ need the opposite expansion, in powers of $r/r'$.
- **Quoting a dipole moment of a charged body without its origin.** It means nothing until the origin is given.
- **Adding fields as if directions did not matter.** The terms vary differently with angle: on the equatorial plane the dipole potential vanishes, so there the quadrupole term of a neutral body, if it has one, can lead even at large distance.
- **Assuming that neutral means no field.** Neutral only removes $Q/r$.
- **Forgetting that charges must be at rest.** For sources that vary in time the expansion holds, at best, at distances much smaller than the wavelength. Farther out, radiation takes over and its field falls only as $1/r$.

## Connections

The page extends the [electric dipole](electric-dipole.md) to any charge distribution. With [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) the term of order $\ell$ splits into $2\ell + 1$ independent moments, one for $\ell = 0$, three for the dipole and five for the quadrupole, matching the count above. The same expansion of $1/|\vec r - \vec r\,'|$ applied to currents gives the *magnetic dipole* as its leading term, and applied to mass it describes the gravity of a flattened planet. The slow fall-off of each order also underlies the hierarchy of *radiation* from oscillating sources.
