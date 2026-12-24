---
id: cosmology/homogeneous-universe/cosmological-redshift
title: Cosmological redshift
summary: The stretching of photon wavelengths due to expansion of space, relating observed redshift to the scale factor.
prerequisites: [cosmology/homogeneous-universe/flrw-metric]
tags: [cosmology, redshift, scale-factor, expansion, time-dilation]
aliases: [redshift cosmologico, spostamento verso il rosso cosmologico]
references:
  - title: Redshift
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Redshift
    license: CC-BY-SA-4.0
    note: Checked the definition of z, the three kinds of redshift, Slipher from 1912 and Hubble 1929, MoM-z14 at z = 14.44, supernova time stretch as evidence against tired light, and z = 1089 for the CMB.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The light of distant galaxies reaches us with all its spectral lines moved to longer wavelengths, and the farther the galaxy, the larger the shift. The reason is that the light has been travelling through a universe that grew on the way. A wave that sets out when all distances were half of today's arrives with twice its original wavelength. That is the whole content of **cosmological redshift**: it is a direct reading of how much the universe has expanded since the light left. It says nothing, by itself, about how long ago that was or how far away the source is. Those need the history of the expansion.

This makes redshift the most useful label in cosmology. It is measured straight from a spectrum, often to better than one part in a thousand, while distances and times must be inferred.

## Definition and result

If a spectral line has wavelength $\lambda_e$ where it is emitted and $\lambda_0$ where it is received, its **redshift** is the dimensionless number

$$
z = \frac{\lambda_0 - \lambda_e}{\lambda_e},\qquad\text{so that}\qquad 1 + z = \frac{\lambda_0}{\lambda_e}.
$$

The emitted wavelength is known because atoms are assumed to be the same everywhere: the pattern of lines identifies the element, and laboratory measurements give $\lambda_e$.

For a source and an observer both at rest in comoving coordinates of the [FLRW metric](flrw-metric.md), with scale factor $a(t)$, light emitted at cosmic time $t_e$ and received at $t_0$ has

$$
1 + z = \frac{a(t_0)}{a(t_e)} = \frac{1}{a(t_e)},
$$

where the last form uses the normalisation $a(t_0) = 1$. The curvature of space does not appear, nor does the way $a$ changed in between: only its two end values matter.

## Derivation from two wave crests

Place the observer at the origin and the source at the fixed comoving distance $\chi$. A radial light ray obeys $c\,\dd t = a(t)\,\dd\chi$ (in magnitude), so a crest emitted at $t_e$ and received at $t_0$ satisfies

$$
\int_{t_e}^{t_0}\frac{c\,\dd t}{a(t)} = \chi .
$$

The next crest leaves one period later, at $t_e + \delta t_e$, and arrives at $t_0 + \delta t_0$. Source and observer have not changed their comoving positions, so it covers the same $\chi$:

$$
\int_{t_e + \delta t_e}^{t_0 + \delta t_0}\frac{c\,\dd t}{a(t)} = \chi .
$$

Subtract the first equation from the second. The stretch from $t_e + \delta t_e$ to $t_0$ is common to both and cancels, which leaves

$$
\int_{t_0}^{t_0 + \delta t_0}\frac{c\,\dd t}{a(t)} = \int_{t_e}^{t_e + \delta t_e}\frac{c\,\dd t}{a(t)} .
$$

One period of light is about $10^{-15}\unit{s}$, during which $a$ does not change noticeably. Each integral is then the integrand times the interval:

$$
\frac{\delta t_0}{a(t_0)} = \frac{\delta t_e}{a(t_e)}\quad\Longrightarrow\quad \frac{\delta t_0}{\delta t_e} = \frac{a(t_0)}{a(t_e)} .
$$

The wavelength is $\lambda = c\,\delta t$, measured by comoving observers at each end, so $\lambda_0/\lambda_e$ has the same value, which is the result stated above.

Nothing in the argument required the two signals to be wave crests. They can be the start and the end of any process that is short compared with the expansion time. **Everything seen at redshift $z$ appears slowed down by the factor $1 + z$.** This is cosmological time dilation. It is observed in type Ia supernovae, whose brightening and fading take longer at higher redshift. A theory in which light merely lost energy on the way, in a static universe, would not predict it.

## The same result as a chain of small Doppler shifts

Imagine comoving observers lined up along the path of the light. Two neighbours are separated by $\delta d = c\,\delta t$, where $\delta t$ is the time light takes to pass from one to the other. By Hubble's law they recede from each other at $\delta v = H\,\delta d = Hc\,\delta t$, a tiny speed, so the ordinary first-order [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md) applies:

$$
\frac{\delta\lambda}{\lambda} = \frac{\delta v}{c} = H\,\delta t = \frac{\dot a}{a}\,\delta t = \frac{\delta a}{a} .
$$

Adding the steps gives $\ln\lambda = \ln a + \text{constant}$, that is $\lambda \propto a$. "Stretching of space" and "accumulated Doppler shifts" are thus two descriptions of one effect. What fails is treating the whole journey as a *single* Doppler shift in flat spacetime.

The chain also works for a particle with mass. If it passes an observer at speed $v$, it reaches the neighbour after $\delta d = v\,\delta t$, and that neighbour recedes at $Hv\,\delta t$. For $v \ll c$ the new observer measures a speed lower by $\delta v = Hv\,\delta t$, so $v \propto 1/a$. With the relativistic addition of velocities, the quantity that falls as $1/a$ is the momentum, for every particle. For photons, $p = h/\lambda$, with $h$ the Planck constant, and we are back to redshift.

![(a) A wave train and a row of galaxies at three values of the scale factor a. The galaxies keep their places on the comoving grid, and the wavelength grows by the same factor as the spacing. (b) Recession speed today of a galaxy seen at redshift z. In a matter-only expanding universe (solid) it passes the speed of light at z = 3. The linear law (dashed) holds only at small z. The special-relativistic Doppler formula (dotted) happens to lie close to this model up to about z = 2, but it never reaches c.](../../../figures/cosmology/homogeneous-universe/redshift-stretching-and-recession.svg)

## Worked examples

**A galaxy at redshift 1.** The red hydrogen line, $\lambda_e = 656.3\unit{nm}$, is found at $1312.6\unit{nm}$, in the infrared. Then $1 + z = 2$ and $a(t_e) = 0.5$. Without any further assumption we know that when the light left:

- all intergalactic distances were half of today's, so two galaxies now $100\unit{Mpc}$ apart were $50\unit{Mpc}$ apart;
- the mean density of matter was $2^3 = 8$ times higher;
- a supernova there that takes $20$ days to fade is seen to take $40$.

To say *when* it left we need $a(t)$. In a universe containing only matter, $a = (t/t_0)^{2/3}$, the emission time is $t_e = 0.5^{3/2}t_0 = 0.354\,t_0$.

**What was its speed?** In the same matter-only universe, $H = 2/(3t)$ and $\chi = 3ct_0(1 - \sqrt{a(t_e)}) = (2c/H_0)(1 - 1/\sqrt{1 + z})$. Today the galaxy recedes at $H_0\chi = 2(1 - 0.7071)\,c = 0.586\,c$. At emission its distance was half as large but $H$ was $2^{3/2}$ times larger, so the speed was $0.586 \times 2.828/2 = 0.828\,c$. The Doppler formula of special relativity would read $z = 1$ as $v = 0.6\,c$, and the linear law as $v = c$. The four numbers differ, so quoting "the speed" of a high-redshift galaxy means little unless one says which. The redshift is unambiguous.

**A nearby galaxy.** At $d = 100\unit{Mpc}$ with $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$, the linear law below gives $z \approx H_0d/c = 7000/299\,792 = 0.0233$, and the hydrogen line sits at $656.3 \times 1.0233 = 671.6\unit{nm}$.

**The far end.** The galaxy MoM-z14 was found at $z = 14.44$: its light left when distances were $1/15.44 = 0.065$ of today's. The ultraviolet hydrogen line at $121.6\unit{nm}$ is received at $1877\unit{nm}$. The cosmic microwave background comes from $z \approx 1090$.

## Small redshifts: Hubble's law

For a nearby source the travel time $\tau = t_0 - t_e$ is short compared with $1/H_0$. Expanding the scale factor, $a(t_e) \approx 1 - H_0\tau$, so

$$
z = \frac{1}{a(t_e)} - 1 \approx H_0\tau \approx \frac{H_0d}{c},
$$

because the distance is $d \approx c\tau$ at this order. A plot of redshift against distance is a straight line of slope $H_0/c$, as Edwin Hubble reported in 1929 using redshifts measured mostly by Vesto Slipher. The correction is of relative order $z$. At $z = 0.1$ the linear law can be off by several per cent, depending on the expansion history.

**Peculiar velocities.** Real galaxies also move with respect to the comoving grid, typically at a few hundred $\mathrm{km/s}$. If the source has a small radial velocity $v_\text{pec}$ (positive when receding), its light is first Doppler shifted and then stretched, and the factors multiply:

$$
1 + z_\text{obs} = (1 + z)\left(1 + \frac{v_\text{pec}}{c}\right).
$$

With $v_\text{pec} = 300\unit{km/s}$ the extra term is $0.001$. For the galaxy at $100\unit{Mpc}$ this is an error of $4\%$ in the inferred distance; at $1000\unit{Mpc}$ it is about $0.4\%$. In our immediate neighbourhood it can win: the Andromeda galaxy shows a *blue*shift.

## Checks

- **Dimensions.** $z$ is a ratio of lengths, and $H_0d/c$ is $\mathrm{s^{-1}\,m/(m\,s^{-1})}$, a pure number.
- **No expansion.** If $a$ is constant, $z = 0$ at any distance.
- **Contraction.** If $a$ decreased while the light travelled, $z < 0$: a blueshift.
- **Combination.** Light passing an intermediate comoving observer with scale factor $a_1$ is shifted by $a_1/a_e$ and then by $1/a_1$. The product is $1/a_e$, so relaying the light changes nothing.

## Common mistakes

- **Reading $z$ as a speed.** $v = cz$ is only the small-$z$ limit. Redshifts above 1 are routine and break no law.
- **Adding redshifts.** Factors $1 + z$ multiply; the $z$ themselves add only when they are small.
- **Thinking the size of the shift depends on wavelength.** The factor $1 + z$ is the same for radio waves and X-rays. That is how it is told apart from absorption by dust, which reddens light without moving spectral lines.
- **Asking where the photon's energy went.** Energies measured by different observers differ, and an expanding spacetime has no time-translation symmetry, so there is no conserved total for which an account must balance.
- **Believing atoms and rulers stretch too.** Bound objects do not expand, which is why the change of $\lambda$ can be measured at all.

The result assumes an exactly homogeneous universe. Real light also crosses gravitational wells, which add a small gravitational redshift or blueshift.

## Connections

The page used only the light-ray equation of the [FLRW metric](flrw-metric.md) and comoving observers from the [cosmological principle](cosmological-principle.md). The *Friedmann equations* give $a(t)$, turning a redshift into a time. *Cosmological distances* turns it into comoving, luminosity and angular diameter distances, where the two factors of $1 + z$ found here, in energy and in arrival rate, both appear. The same law $p \propto 1/a$ cools the *cosmic microwave background* and relic neutrinos.
