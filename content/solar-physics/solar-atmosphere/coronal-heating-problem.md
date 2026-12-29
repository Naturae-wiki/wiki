---
id: solar-physics/solar-atmosphere/coronal-heating-problem
title: The coronal heating problem
summary: Why the corona is hotter than the surface below it, and the competing wave-heating and nanoflare explanations.
prerequisites: [solar-physics/solar-atmosphere/solar-corona, plasma-physics/magnetohydrodynamics/alfven-waves]
tags: [solar-physics, sun, corona, coronal-heating, nanoflares, mhd-waves]
aliases: [problema del riscaldamento coronale, nanobrillamenti]
references:
  - title: "Key aspects of coronal heating"
    author: J. A. Klimchuk
    url: https://doi.org/10.1098/rsta.2014.0256
    license: CC-BY-4.0
    note: Checked energy losses, field strengths, the Poynting flux and tilt of 10 to 20 degrees, strands, nanoflare energy of 1e24 erg, repetition times, diagnostics.
  - title: "Coronal heating by MHD waves"
    author: T. Van Doorsselaere et al.
    url: https://arxiv.org/abs/2012.01371
    license: CC-BY-4.0
    note: Checked slow and fast driving, observed wave fluxes, transmission of 1 to 3 per cent, magnetic Reynolds number, phase mixing, state of the models.
  - title: "Solar UV and X-ray spectral diagnostics"
    author: G. Del Zanna, H. E. Mason
    url: https://doi.org/10.1007/s41116-018-0015-3
    license: CC-BY-4.0
    note: Checked quiet Sun and active region temperatures and densities, and the disputed slopes of the emission measure in active region cores.
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked surface and coronal temperatures and the speed of the gas in granules.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Walk away from a fire and the air gets cooler. Move outwards from the Sun's surface, at $5800\unit K$, and after a brief dip the gas gets hotter, until in the [corona](solar-corona.md) it is above a million kelvin. Heat flows by itself only from hot to cold, so neither conduction nor sunlight absorbed on the way out can produce this. The energy must arrive in an ordered form, as motion or as magnetic stress, and turn into heat only when it is up there.

That much is agreed. The energy comes from the convection below the surface, and the magnetic field carries it. The **coronal heating problem** is to explain how the energy is transported and, above all, how it is turned into heat in a gas that conducts electricity almost perfectly.

## How much power is needed

The corona loses energy by radiation, by conduction down to the [transition region](chromosphere-and-transition-region.md) and, where the field is open, in the solar wind. Standard estimates of the total are $300\unit{W/m^2}$ in the quiet Sun and about $10^4\unit{W/m^2}$ in active regions, although values down to $2000\unit{W/m^2}$ are also quoted for the latter. Sunlight carries $6.3\times10^7\unit{W/m^2}$, so the quiet corona takes only $5\times10^{-6}$ of the Sun's output. Energy is not scarce.

The supply cannot stop for long, though. A column of height $H$ holds the thermal energy $\frac32(2n_e)k_\text BT\,H=3n_ek_\text BTH$ per unit area. For the quiet corona, with $n_e=2\times10^{14}\unit{m^{-3}}$, $T=10^6\unit K$ and the scale height $H=5.05\times10^7\unit m$, this is $4.2\times10^5\unit{J/m^2}$. Divided by the loss,

$$
t_\text{cool}=\frac{4.2\times10^5}{300}=1.4\times10^3\unit s .
$$

Without heating the corona would cool in less than half an hour. An active region, with $n_e=10^{15}\unit{m^{-3}}$ and $T=3\times10^6\unit K$, gives a similar $1.9\times10^3\unit s$. Single strands may well cool and be reheated, but on average the heating must be renewed all the time.

## The magnetic energy supply

Field lines are frozen into the plasma, and in the photosphere the plasma is dense enough to push them about. Let a field of vertical component $B_z>0$ enter the corona from a surface that moves horizontally with velocity $\vec V$. In ideal MHD the electric field is $\vec E=-\vec V\times\vec B$, so the flux of electromagnetic energy is

$$
\vec S=\frac{\vec E\times\vec B}{\mu_0}=\frac{B^2\vec V-(\vec V\cdot\vec B)\vec B}{\mu_0},\qquad
S_z=-\frac{B_z\,(\vec V\cdot\vec B_\text h)}{\mu_0},
$$

because $\vec V$ has no vertical component; $\vec B_\text h$ is the horizontal field. If the line trails behind its moving foot at an angle $\theta$ from the vertical, then $\vec B_\text h$ points against $\vec V$, with size $B_z\tan\theta$, and

$$
S_z=\frac{B_z^2V}{\mu_0}\tan\theta .
$$

The units are right: $B^2/\mu_0$ is an energy density in $\mathrm{J/m^3}$, and multiplied by a speed it gives $\mathrm{W/m^2}$. A vertical field, $\theta=0$, takes up no energy, because it offers no resistance to being moved.

**Worked example.** In an active region take $B_z=0.01\unit T$ and $\theta=10^\circ$. Then $S_z=(10^{-4}/1.257\times10^{-6})\times0.176\times V=14.0\,V$ in SI units, and $10^4\unit{W/m^2}$ requires $V=710\unit{m/s}$. In the quiet Sun, with $B_z=10^{-3}\unit T$ and $\theta=20^\circ$, $S_z=0.29\,V$, and $300\unit{W/m^2}$ requires $V=1.0\unit{km/s}$. The gas in granules rises at $2$ to $3\unit{km/s}$ and then spreads sideways at comparable speeds, so such motions are available. Moderately tilted field lines, pushed at ordinary speeds, can power the corona.

But why should the tilt be $10^\circ$ or $20^\circ$? For a line of length $L$ with one moving foot, $\tan\theta=Vt/L$, so the input grows with time. If the stress is released at once, $\theta$ stays small and little energy enters. If the release waits, the same motion delivers much more. The heating rate depends on the mechanism that releases the energy, not only on the supply.

## Two ways to deliver it

What separates the two families of theories is a comparison of times. A disturbance crosses a loop of length $L$ in the Alfvén time $L/v_\text A$. For $L=5\times10^7\unit m$, $B=0.01\unit T$ and $n_e=10^{15}\unit{m^{-3}}$, the [Alfvén speed](../../plasma-physics/magnetohydrodynamics/alfven-waves.md) is $6.9\times10^6\unit{m/s}$ and the time is $7\unit s$.

- **Slow driving.** If the feet move over minutes, as in granules, the loop passes through a series of near equilibria and stores the work as magnetic energy. This is *stressing*, or DC heating.
- **Fast driving.** If the feet shake in a time comparable to $L/v_\text A$ or shorter, the energy travels as waves. This is *wave*, or AC heating.

![Left, two strands of a loop braided by slow motion of their feet, with thin current sheets where they press against each other. Centre, field lines shaken quickly, which carry waves upwards. Right, energy fluxes on a logarithmic scale: circles are single estimates and bars are ranges. The supply at the surface is far larger than the need, while the waves seen in the quiet corona are close to what it requires.](../../../figures/solar-physics/solar-atmosphere/coronal-heating-mechanisms.svg)

Both meet the same obstacle. Magnetic structures of size $\ell$ decay by resistance in a time $\ell^2/\eta_\text m$, with $\eta_\text m\approx1\unit{m^2/s}$ the magnetic diffusivity at a million kelvin. For $\ell=10^6\unit m$, a loop's width, this is $10^{12}\unit s$, some $30\,000$ years. To compete with cooling in $10^3\unit s$, the field must vary over $\ell\approx\sqrt{10^3}\approx30\unit m$. Every theory of coronal heating is therefore a theory of how small scales are made.

## Nanoflares: braiding and reconnection

Convection moves the feet of the strands around one another, and the strands above become twisted and braided. Where neighbouring strands with different directions press together, the field turns abruptly, and by Ampère's law a thin sheet of intense current lies between them. Eugene Parker argued that such sheets are unavoidable. When one becomes thin or tilted enough, [reconnection](../../plasma-physics/magnetohydrodynamics/magnetic-reconnection.md) sets in and releases energy in a burst.

Parker's **nanoflare** had about $10^{17}\unit J$, a billionth of a large flare. If all the quiet-Sun loss, $300\unit{W/m^2}\times4\pi R_\odot^2=1.8\times10^{21}\unit W$, came from events of this size, some $18\,000$ would be needed every second over the whole Sun. They would blend into a steady glow.

Can they be counted? The numbers of flares of different energy $E$ are well described by a power law, $\dd N/\dd E\propto E^{-\alpha}$, and the total power is, for $\alpha\neq2$, proportional to

$$
\int_{E_1}^{E_2}E\,E^{-\alpha}\,\dd E=\frac{E_2^{2-\alpha}-E_1^{2-\alpha}}{2-\alpha}.
$$

For $\alpha<2$ the largest events dominate, and small ones cannot matter much. For $\alpha>2$ the smallest dominate, and most of the heating could hide below the limit of detection. Extrapolating a measured distribution is thus very sensitive to its slope.

## Waves: carrying energy is easier than losing it

Transverse waves are seen throughout the corona, with velocity amplitudes of about $20\unit{km/s}$ in the best images and an estimated flux near $100\unit{W/m^2}$. This is roughly enough for the quiet Sun and open regions, but one or two orders of magnitude too little for active regions. The supply below is generous: some $10^6\unit{W/m^2}$ in the magnetic flux tubes of the photosphere, which becomes about $10^4\unit{W/m^2}$ entering the chromosphere as the tubes widen. Reflection and friction with neutral atoms let only $1$ to $3$ per cent through, which gives $100$ to $300\unit{W/m^2}$.

The harder part is to make the waves decay. One route is **phase mixing**. Let the Alfvén speed vary across the field, $v_\text A(x)$. After a distance $z$ a wave of angular frequency $\omega$ has the phase $\varphi=\omega z/v_\text A(x)$, so neighbouring lines drift out of step, and the wavenumber across the field grows:

$$
\left|\frac{\partial\varphi}{\partial x}\right|=\frac{\omega z}{v_\text A^2}\left|\frac{\dd v_\text A}{\dd x}\right| .
$$

The wave makes its own small scales as it travels. If $v_\text A$ is uniform, the expression vanishes and so does the effect. Turbulence between counter-propagating waves and shocks are other routes.

## What the observations say

No observation has yet settled the matter. Heating by rare, strong bursts leaves each strand time to cool, so gas should be found at many temperatures, and different filters should brighten one after the other. Such delays are common in active regions. Yet the hot cores of active regions often hold little gas below $3\times10^6\unit K$, which points to bursts that repeat faster than a strand cools; how little is disputed, and it differs between regions. A trace of much hotter gas would be a direct sign of strong bursts, but it is faint and hard to detect.

On the side of theory, wave models can sustain a corona like that of the quiet Sun, and so far fall short for active regions. Models with braiding cannot yet resolve the current sheets. Both processes may operate, in proportions that differ from place to place.

## Common misconceptions

- **"The corona breaks the second law."** It would if heat flowed up the temperature gradient. Work done on the gas can raise its temperature above that of the source of the work, as rubbing cold hands shows.
- **"There is not enough energy."** The surface motions supply far more than is needed. Transmission and dissipation are the open questions.
- **"Nanoflare means reconnection, so waves are the alternative."** Many authors now use the word for any small, sudden release of heat. Waves that dissipate in patches also heat in bursts.

## Connections

The page applies Alfvén waves and reconnection to the gas described in [the solar corona](solar-corona.md). The same stored energy, released on a large scale, gives *solar flares*, and heating along open field lines is part of the question of how the *fast and slow solar wind* are accelerated.
