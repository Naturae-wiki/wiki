---
id: plasma-physics/kinetic-theory-of-plasmas/plasma-collisions
title: Coulomb collisions
summary: Cumulative small-angle Coulomb scattering that relaxes plasmas toward equilibrium.
prerequisites: [plasma-physics/kinetic-theory-of-plasmas/vlasov-equation]
tags: [plasma-physics, collisions, coulomb-logarithm, relaxation, kinetic-theory]
aliases: [collisioni coulombiane, logaritmo coulombiano]
references:
  - title: "Coulomb collision"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coulomb_collision"
    license: "CC-BY-SA-4.0"
    note: "Impulse estimate of the sideways kick, Debye length as upper cutoff, 90-degree or de Broglie lower cutoff, Landau (1936) and Chandrasekhar (1943)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Two billiard balls either hit or miss. Two charged particles never quite miss: the Coulomb force has no edge, so an electron crossing a plasma is deflected a little by every ion it passes, near or far. A close encounter that turns it right round is rare. Distant passages are extremely common, and each changes the velocity by a tiny, random amount. The direction of the electron therefore does not jump. It *diffuses*, like a walker who takes many small steps at random.

The [Vlasov equation](vlasov-equation.md) keeps only the smooth field of all the charges together and leaves these individual deflections out. They are weak, but they do what the smooth field cannot: they produce friction and electrical resistance, make electrons and ions share their energy, and drive any velocity distribution towards a Maxwellian. This page calculates how fast. The answer contains a characteristic number, the **Coulomb logarithm**, which measures how strongly the many weak encounters outweigh the few strong ones.

## One encounter

Take an electron of mass $m$, charge $-e$ and speed $v$, passing a fixed ion of charge $Ze$. The **impact parameter** $b$ is the distance at which it would pass if it were not deflected. The solution of the two-body problem, given on the page on [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md), is a hyperbola whose deflection angle $\theta$ satisfies

$$
\tan\frac{\theta}{2}=\frac{b_0}{b},\qquad b_0=\frac{Ze^2}{4\pi\varepsilon_0mv^2},
$$

with $\varepsilon_0$ the vacuum permittivity. At $b=b_0$ the deflection is exactly $90^\circ$, so $b_0$ is the distance that separates strong encounters from weak ones.

For $b\gg b_0$ the deflection is small, $\theta\approx2b_0/b$, and the electron gains a velocity across its original direction

$$
\Delta v_\perp\approx v\theta\approx\frac{2b_0v}{b}.
$$

The same result follows from a quick estimate. The force is about $Ze^2/(4\pi\varepsilon_0b^2)$ and acts for a time of about $2b/v$; the product, divided by $m$, is $2b_0v/b$.

The ion is so heavy that it takes almost no energy, so the speed stays the same. If the velocity turns through $\theta$, the component along the original direction falls by

$$
v(1-\cos\theta)=\frac{2v}{1+b^2/b_0^2}\approx\frac{2b_0^2v}{b^2},
$$

where the exact form uses $1-\cos\theta=2\tan^2\frac\theta2/(1+\tan^2\frac\theta2)$. The sideways kick is of first order in $b_0/b$, and the loss along the original direction of second order.

## Adding up many encounters

Let the ions have density $n_i$, in $\mathrm{m^{-3}}$. In a time $\dd t$ the electron passes $n_iv\,\dd t\,2\pi b\,\dd b$ ions with impact parameter between $b$ and $b+\dd b$.

**Sideways diffusion.** The kicks point in all directions round the original one, so their mean is zero. Their squares add:

$$
\frac{\dd\langle\Delta v_\perp^2\rangle}{\dd t}
=n_iv\int\left(\frac{2b_0v}{b}\right)^22\pi b\,\dd b
=8\pi n_ib_0^2v^3\int_{b_\text{min}}^{b_\text{max}}\frac{\dd b}{b}.
$$

The integral is a logarithm. It diverges at both ends, so both limits need a physical reason.

- **Lower limit.** The small-angle formula fails near $b_0$. The exact expression above stays finite there, and using it amounts to taking $b_\text{min}=b_0$.
- **Upper limit.** Beyond a [Debye length](../basic-concepts/debye-length.md) $\lambda_D$ the ion is screened by the surrounding plasma and exerts almost no force. So $b_\text{max}=\lambda_D$.

The result is the **Coulomb logarithm**, introduced by Lev Landau in 1936 and independently by Subrahmanyan Chandrasekhar in 1943,

$$
\ln\Lambda=\ln\frac{\lambda_D}{b_0}.
$$

**Friction.** The losses along the original direction all have the same sign, so they add directly:

$$
\frac{\dd\langle v_\parallel\rangle}{\dd t}=-n_iv\int_0^{\lambda_D}\frac{2v}{1+b^2/b_0^2}\,2\pi b\,\dd b
=-2\pi n_ib_0^2v^2\ln\left(1+\frac{\lambda_D^2}{b_0^2}\right)\approx-4\pi n_ib_0^2v^2\ln\Lambda .
$$

Writing this as $-\nu v$ defines the **collision frequency** for loss of directed motion:

$$
\nu=4\pi n_ib_0^2v\ln\Lambda=\frac{n_iZ^2e^4\ln\Lambda}{4\pi\varepsilon_0^2m^2v^3}.
$$

It is in $\mathrm{s^{-1}}$, and $1/\nu$ is the time in which an electron forgets its original direction. The two results are consistent: with the speed constant, $\Delta v_\parallel=-\Delta v_\perp^2/2v$ on average, and indeed $8\pi n_ib_0^2v^3\ln\Lambda/2v$ is the friction just found.

![(a) Computed paths of electrons passing an ion (dot) with impact parameters of 1, 2, 4 and 8 times $b_0$: only the closest is turned through 90 degrees. (b) Contribution of each logarithmic interval of impact parameter to the friction, for the glow discharge of the example. It is constant over more than five decades between $b_0$ and the Debye length, where screening cuts it off; the shaded area is the Coulomb logarithm.](../../../figures/plasma-physics/kinetic-theory-of-plasmas/coulomb-scattering-impact-parameters.svg)

## Why small angles win

Encounters that deflect by more than $90^\circ$ have $b<b_0$ and occur at the rate $n_iv\,\pi b_0^2$. Comparing,

$$
\frac{\nu}{n_iv\,\pi b_0^2}=4\ln\Lambda .
$$

With $\ln\Lambda$ between about $10$ and $20$ in most plasmas, the cumulative effect of weak deflections is $40$ to $80$ times faster than single strong ones.

The figure shows the reason. Doubling $b$ makes each deflection half as large, and its square a quarter. But a ring of twice the radius and twice the width contains four times as many ions. Every factor of two in distance contributes equally, up to the Debye length.

The value of $\Lambda$ is linked to the number of particles in a Debye sphere, $N_D=\frac{4\pi}{3}n\lambda_D^3$. For $Z=1$ take a typical thermal electron, with $mv^2=3k_BT$. Then $b_0=e^2/(12\pi\varepsilon_0k_BT)=1/(12\pi n\lambda_D^2)$, and

$$
\Lambda=\frac{\lambda_D}{b_0}=12\pi n\lambda_D^3=9N_D .
$$

## Worked examples

**A glow discharge.** Take $n=1.0\times10^{16}\unit{m^{-3}}$, $T=3.0\times10^4\unit{K}$ and $Z=1$, as on the page on the Debye length, where $\lambda_D=0.12\unit{mm}$.

- Speed: $v=\sqrt{3k_BT/m}=1.17\times10^6\unit{m/s}$.
- Strong-encounter distance: $b_0=1.86\times10^{-10}\unit{m}$. The mean spacing between ions, $n^{-1/3}=4.6\unit{\mu m}$, is $25\,000$ times larger.
- Coulomb logarithm: $\Lambda=6.4\times10^5$, so $\ln\Lambda=13.4$.
- Collision frequency: $\nu=4\pi n b_0^2v\ln\Lambda=6.8\times10^4\unit{s^{-1}}$, a time of $15\unit{\mu s}$ and a path $v/\nu$ of $17\unit{m}$.

The path is far longer than any discharge tube, and the plasma frequency, $5.6\times10^9\unit{s^{-1}}$, is over $80\,000$ times larger than $\nu$. Leaving out Coulomb collisions is an excellent approximation for fast processes. In a real, weakly ionized discharge, collisions with neutral atoms, not treated here, usually matter more.

**A fusion plasma.** Take $n=10^{20}\unit{m^{-3}}$ and $k_BT=10\unit{keV}$. Now $v=7.3\times10^7\unit{m/s}$ and $b_0=4.8\times10^{-14}\unit{m}$. This is smaller than the electron's reduced wavelength $\hbar/mv=1.6\times10^{-12}\unit{m}$, so quantum diffraction blurs the closest passages and $\hbar/mv$ is the better lower limit. Then $\ln\Lambda=\ln(7.4\times10^{-5}/1.6\times10^{-12})\approx17.7$, and $\nu\approx3.7\times10^3\unit{s^{-1}}$. An electron travels about $20\unit{km}$ before losing its direction. The density is ten thousand times that of the discharge, yet collisions are rarer, because of the factor $v^{-3}$.

## Relaxation in stages

The same calculation applies to every pair of species, with the reduced mass and relative velocity, and gives an ordered sequence of times.

1. **Electrons with ions and with each other.** Electrons lose their direction in a time $1/\nu$, and exchange energy among themselves in a comparable time. They become Maxwellian first.
2. **Ions with each other.** At equal temperature and $Z=1$, $\nu\propto1/(m^2v^3)$ with $v\propto m^{-1/2}$ gives $\nu\propto m^{-1/2}$. Ions are slower by about $\sqrt{m_i/m_e}\approx43$ for hydrogen.
3. **Electrons with ions, in energy.** In a nearly elastic collision a light particle gives a heavy one only a fraction of order $m_e/m_i$ of its energy. The two temperatures equalize in a time of order $(m_i/m_e)/\nu$, for hydrogen nearly two thousand times longer than step 1.

This is why electrons and ions can keep different temperatures for a long time. The friction of step 1 is also the source of electrical **resistivity**. A steady current requires $eE=m\nu u$, with $E$ the electric field and $u$ the drift velocity, so $\eta=E/(neu)\approx m\nu/(ne^2)$. Since $\nu\propto n\,T^{-3/2}$, the resistivity is almost independent of density and falls as $T^{-3/2}$: a hot plasma is an excellent conductor.

## Checks

- **Dimensions.** $n_ib_0^2v$ is $\mathrm{m^{-3}\,m^2\,m\,s^{-1}}=\mathrm{s^{-1}}$.
- **Collisionless limit.** With $\omega_p=\sqrt{k_BT/m}/\lambda_D$ and the relations above, $\nu/\omega_p=\ln\Lambda/(\sqrt3\,\Lambda)$. It vanishes as $N_D\to\infty$, which is the condition for the Vlasov equation.
- **Sensitivity to the cutoffs.** Doubling $\lambda_D$ in the first example adds $\ln2=0.69$ to $13.4$, a change of $5\,\%$. The cutoffs are only known within a factor of order one, and so $\nu$ is reliable to about ten per cent.

## Common mistakes

- **Using $n_iv\pi b_0^2$ as the collision rate.** It misses the small angles and is too low by a factor $4\ln\Lambda$.
- **Thinking that hotter means more collisional**, as in a gas of hard spheres. Here $\nu\propto v^{-3}$. The fastest electrons feel almost no friction, and in a strong enough electric field they *run away* to high energies.
- **Quoting one collision time.** Direction, electron temperature and equality of the two temperatures relax at very different rates.
- **Applying the result when $\ln\Lambda$ is not large.** If $\Lambda$ is close to one, strong encounters matter, many particles interact at once, and the whole scheme fails.

## Connections

The page adds to the [Vlasov equation](vlasov-equation.md) the effect it leaves out. The two averages found here, a drag $\dd\langle v_\parallel\rangle/\dd t$ and a diffusion $\dd\langle\Delta v_\perp^2\rangle/\dd t$, are the ingredients of the *Fokker-Planck collision operator*, which describes their action on the whole distribution function. Even rare collisions matter for *Landau damping*, because they finally erase the fine structure in velocity that the collisionless process creates.
