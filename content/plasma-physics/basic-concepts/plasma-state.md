---
id: plasma-physics/basic-concepts/plasma-state
title: "The plasma state"
summary: "An ionized gas of free charges that exhibits collective behavior and quasi-neutrality."
prerequisites: []
tags: [plasma-physics, plasma, quasi-neutrality, debye-length, plasma-frequency]
aliases: [stato di plasma]
references:
  - title: "Plasma (physics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Plasma_(physics)"
    license: "CC-BY-SA-4.0"
    note: "Three criteria (many particles per Debye sphere, Debye length below system size, plasma frequency above collision frequency); quasineutrality; Langmuir 1928; over 99% of visible matter."
  - title: "Debye length"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Debye_length"
    license: "CC-BY-SA-4.0"
    note: "Debye length in terms of permittivity, temperature, charge and density; typical plasmas from the solar core (about 1e-11 m) to intergalactic gas (about 1e5 m)."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Heat a gas enough, or pass a strong enough current through it, and its atoms start losing electrons. The result is a mixture of free electrons, positive ions and perhaps some neutral atoms: an ionized gas. When there are enough free charges, the mixture stops behaving like a gas of independent molecules. Each charge feels the electric fields of a great many others at once, and the whole cloud responds as a unit: it screens out stray charges, oscillates, carries currents and waves. Such a medium is called a **plasma**, a name Irving Langmuir gave in 1928 to the glowing, electrically balanced region of a gas discharge. Stars, the solar wind, the ionosphere, lightning, neon signs and fusion experiments are all plasmas; by most estimates more than $99\,\%$ of the visible matter in the universe is in this state. This page says what makes an ionized gas a plasma and introduces the two numbers that control its behaviour: the Debye length and the plasma frequency.

## What makes a plasma

Three properties define the plasma state.

1. **Quasi-neutrality.** Over any region much larger than a certain length, the densities of positive and negative charge are almost exactly equal: $n_i Z \approx n_e$, where $n_e$ is the electron density, $n_i$ the ion density and $Z$ the ion charge number. Imbalances exist only on short scales.
2. **Collective behaviour.** Particles interact mainly through the smoothed-out fields of many distant charges, not through close two-body collisions.
3. **Free charges.** A sizeable fraction of the particles is ionized, so the gas conducts electricity and responds to electric and magnetic fields.

These ideas become quantitative through the Debye length $\lambda_D$ and the electron plasma frequency $\omega_{pe}$. An ionized gas of size $L$ is a plasma when

$$
\lambda_D \ll L, \qquad N_D = \frac{4\pi}{3}\,n_e\lambda_D^3 \gg 1, \qquad \omega_{pe}\,\tau \gg 1,
$$

where $N_D$ is the number of electrons in a sphere of radius $\lambda_D$ and $\tau$ is the mean time between collisions of electrons with neutral atoms. The first condition says the plasma is large enough to be neutral on the whole; the second, that shielding is a collective effect of many particles; the third, that collective oscillations are not damped out by collisions before they can happen.

## The Debye length: how far charge imbalance can reach

Electrons move fast and are pulled back by any net charge, so a plasma resists being charged. How large a region can still show an imbalance? Suppose thermal motion separates electrons from ions over a slab of thickness $\ell$. The uncovered charge per unit area is $\sigma = e n_e \ell$, and by Gauss's law it makes a field $E = e n_e\ell/\varepsilon_0$. The work done against this field over the distance $\ell$ is $eE\ell = e^2 n_e\ell^2/\varepsilon_0$. Thermal motion can pay for it only if this does not exceed the typical thermal energy $k_B T_e$, where $k_B$ is Boltzmann's constant and $T_e$ the electron temperature. Setting the two equal gives the largest separation:

$$
\lambda_D = \sqrt{\frac{\varepsilon_0 k_B T_e}{n_e e^2}} \approx 69\unit{m}\times\sqrt{\frac{T_e/(1\unit{K})}{n_e/(1\unit{m^{-3}})}} .
$$

This is the *[Debye length](debye-length.md)*. A more careful calculation, done on the page on the *Debye length*, shows that the potential of a test charge $q$ placed in a plasma is not the bare Coulomb potential but is cut off at this distance, $\phi = \frac{q}{4\pi\varepsilon_0 r}\,e^{-r/\lambda_D}$: the surrounding electrons and ions rearrange themselves into a screening cloud. Beyond a few Debye lengths, the plasma looks neutral.

**Check of dimensions.** $\varepsilon_0$ has units $\mathrm{C^2/(J\,m)}$, $k_B T_e$ is in joules, $n_e$ in $\mathrm{m^{-3}}$ and $e^2$ in $\mathrm{C^2}$. Then $\varepsilon_0 k_B T_e/(n_e e^2)$ has units $\mathrm{C^2\,J\,m^3/(J\,m\,C^2)} = \mathrm{m^2}$, so $\lambda_D$ is a length. It grows with temperature, because hotter electrons can stray further, and shrinks with density, because more charges screen more strongly.

## The plasma frequency: how fast a plasma responds

Displace all the electrons in a slab by a small distance $x$ relative to the heavy ions, which stay put. As above, this uncovers a surface charge $e n_e x$ and a restoring field $E = e n_e x/\varepsilon_0$. Each electron obeys

$$
m_e\ddot x = -eE = -\frac{n_e e^2}{\varepsilon_0}\,x ,
$$

which is the equation of a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) with angular frequency

$$
\omega_{pe} = \sqrt{\frac{n_e e^2}{\varepsilon_0 m_e}}, \qquad f_{pe} = \frac{\omega_{pe}}{2\pi} \approx 8.98\unit{Hz}\times\sqrt{n_e/(1\unit{m^{-3}})} .
$$

This **electron plasma frequency** is the natural rate at which a plasma restores neutrality. Without a background magnetic field, electromagnetic waves below it cannot propagate through the plasma, because the electrons follow the wave's field and cancel it; waves above it pass through. The two scales are linked: $\lambda_D\,\omega_{pe} = \sqrt{k_B T_e/m_e}$, the thermal speed of the electrons, so the Debye length is the distance an electron travels in about one plasma period divided by $2\pi$.

![Electron density against electron temperature on logarithmic axes, with dashed lines of constant Debye length from 1 nm to 1 km and a solid line where one electron sits in each Debye sphere. Typical plasmas, from intergalactic gas through the solar wind, the ionosphere, glow discharges and tokamaks to the solar core, all lie on the side where the Debye sphere holds more than one electron, the solar core only just.](../../../figures/plasma-physics/basic-concepts/plasma-density-temperature.svg)

## Worked example: a glow discharge and the ionosphere

Take a laboratory glow discharge in a tube $1\unit{cm}$ across, with $n_e = 10^{16}\unit{m^{-3}}$ and $T_e = 3\times10^4\unit{K}$ (about $2.6\unit{eV}$, using $1\unit{eV} \leftrightarrow 11\,605\unit{K}$).

- Debye length: $\lambda_D = 69\sqrt{3\times10^4/10^{16}}\unit{m} = 69\times1.73\times10^{-6}\unit{m} \approx 1.2\times10^{-4}\unit{m} = 0.12\unit{mm}$, much smaller than the $1\unit{cm}$ tube.
- Electrons per Debye sphere: $N_D = \frac{4\pi}{3}\times10^{16}\times(1.2\times10^{-4})^3 \approx 7\times10^4 \gg 1$.
- Plasma frequency: $f_{pe} = 8.98\sqrt{10^{16}}\unit{Hz} \approx 0.9\unit{GHz}$.

How neutral is it? Remove just $1\,\%$ of the electrons from a sphere of radius $R = 1\unit{cm}$. The sphere holds $\frac{4\pi}{3}R^3 n_e = 4.19\times10^{-6}\unit{m^3}\times10^{16}\unit{m^{-3}} = 4.2\times10^{10}$ electrons, so the net charge is $Q = 4.2\times10^8\,e = 6.7\times10^{-11}\unit{C}$ and the potential at its surface is $Q/(4\pi\varepsilon_0 R) \approx 60\unit{V}$. Electrons with only $2.6\unit{eV}$ of thermal energy cannot climb such a hill; they rush back and neutrality is restored within about a plasma period. That is quasi-neutrality in numbers.

The same formulas explain long-distance radio. The ionosphere's upper layer has $n_e \sim 10^{12}\unit{m^{-3}}$, so $f_{pe} \approx 8.98\times10^6\unit{Hz} \approx 9\unit{MHz}$. Short-wave radio below this frequency, sent straight up, is reflected back to the ground, while FM radio at about $100\unit{MHz}$ and satellite signals at higher frequencies pass through.

## Checks

- **Limits.** As $T_e\to 0$, $\lambda_D\to 0$: cold charges shield perfectly. As $n_e\to 0$, $\lambda_D\to\infty$ and outgrows any container, even though $N_D\propto T_e^{3/2}n_e^{-1/2}$ grows too: a few stray ions in air fail the condition $\lambda_D\ll L$ and do not make a plasma.
- **The figure.** Every example in the figure but one has $N_D$ far above one, from about $4\times10^4$ for the ionosphere to about $10^{15}$ in intergalactic space. The dense solar core is the exception that nearly fails, with only a few electrons per Debye sphere.
- **Masses.** Ions, thousands of times heavier, oscillate far more slowly, with $\omega_{pi} = \omega_{pe}\sqrt{Z m_e/m_i}$; the electrons do the fast work.

## Common mistakes

- **"Any ionized gas is a plasma."** A slightly ionized gas in a small box, with $\lambda_D$ larger than the box or $N_D \lesssim 1$, is just a gas with some ions.
- **"A plasma is electrically neutral everywhere."** It is neutral on scales much larger than $\lambda_D$; near walls and probes, thin charged *sheaths* about a few Debye lengths thick form.
- **"A plasma must be hot."** Electrons must be free, not the whole gas hot: in a fluorescent lamp the electrons are at tens of thousands of kelvin while the ions and the glass stay near room temperature.
- **Using the ion temperature in $\lambda_D$.** The electron Debye length uses $T_e$; when ions also screen, both contribute, and the ions can dominate if they are much colder.

## Connections

This page needs no prerequisites; it uses the [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) for the plasma oscillation and the link between temperature and particle energy from [temperature and molecular kinetic energy](../../thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy.md). The next pages build on it: the *Debye length* derives the screened potential properly, and *single-particle motion in fields* follows one charge in the electric and magnetic fields that the plasma produces and responds to.
