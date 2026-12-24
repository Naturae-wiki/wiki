---
id: nuclear-physics/nuclear-properties/nuclear-size
title: "Nuclear size"
summary: "Nuclear radii scale with the cube root of mass number, measured by electron scattering and hadronic probes."
prerequisites: []
tags: [nuclear-physics, nuclear-radius, electron-scattering, form-factor, nuclear-density]
aliases: [dimensioni del nucleo, raggio nucleare]
references:
  - title: "Atomic nucleus"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atomic_nucleus"
    license: "CC-BY-SA-4.0"
    note: "R = r0 A^(1/3) with r0 about 1.25 fm varying by about 0.2 fm; nuclear diameters from about 1.7 fm to 11.7 fm; nucleus 27,000 to 60,000 times smaller than the atom."
  - title: "Charge radius"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Charge_radius"
    license: "CC-BY-SA-4.0"
    note: "Empirical charge radius r0 A^(1/3) for A above about 20, r0 from 1.2 to 1.5 fm; measurement by electron scattering and spectroscopy, including muonic atoms."
  - title: "Woods–Saxon potential"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Woods%E2%80%93Saxon_potential"
    license: "CC-BY-SA-4.0"
    note: "Logistic radial shape with R = 1.25 A^(1/3) fm and surface thickness a of about 0.5 fm."
  - title: "Robert Hofstadter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Robert_Hofstadter"
    license: "CC-BY-SA-4.0"
    note: "Electron scattering on nuclei at Stanford in the 1950s, including 188 MeV electrons; Nobel Prize in Physics 1961; coined the unit fermi."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An atom is mostly empty space: almost all of its mass sits in a nucleus tens of thousands of times smaller than the atom itself. How small, exactly, and how is a nucleus shaped? The answer turns out to be strikingly simple. Nuclei behave like tiny drops of a liquid of constant density: add nucleons and the drop grows in volume in proportion, so its radius grows as the **cube root of the mass number** $A$. This page states that rule, explains why it follows from a constant density, and shows how it is measured, chiefly by scattering high-energy electrons, which see the nucleus the way light sees a small obstacle: through a diffraction pattern.

## The radius rule

The natural length unit is the femtometre, $1\unit{fm} = 10^{-15}\unit{m}$, also called the fermi. To a good approximation the radius of a nucleus with $A$ nucleons is

$$
R = r_0\,A^{1/3}, \qquad r_0 \approx 1.2\unit{fm},
$$

where $r_0$ is an empirical constant. Its exact value depends on what is measured: fits to the charge distribution give about $1.2\unit{fm}$, while optical-model potentials for nucleons are often written with $r_0 = 1.25\unit{fm}$, and values up to about $1.5\unit{fm}$ appear for other definitions. Across stable nuclei $r_0$ varies by less than about $20\,\%$. The rule works best for $A$ above about $20$; the lightest nuclei are too few-bodied to be described as a uniform drop.

**Why the cube root.** Suppose nucleons pack at a fixed number density $n_0$, independent of how many there are. Then the volume of the nucleus is proportional to $A$:

$$
\frac{4}{3}\pi R^3 = \frac{A}{n_0} \quad\Longrightarrow\quad R = \left(\frac{3}{4\pi n_0}\right)^{1/3} A^{1/3}.
$$

So $R\propto A^{1/3}$ is exactly the statement that nuclear matter has the same density in every nucleus, and $r_0 = (3/4\pi n_0)^{1/3}$. This is a sign that the nuclear force is short-ranged and saturates: each nucleon interacts mainly with its neighbours, and nucleons cannot be squeezed closer together by adding more of them. Contrast an atom, whose size barely changes from lithium to uranium because extra electrons are pulled in closer by the larger nuclear charge.

## The density and the shape of the surface

Inverting the relation gives the density. With $r_0 = 1.2\unit{fm}$,

$$
n_0 = \frac{3}{4\pi r_0^3} = \frac{3}{4\pi\,(1.2\unit{fm})^3} \approx 0.14\unit{fm^{-3}}.
$$

Multiplying by the nucleon mass, $1.67\times10^{-27}\unit{kg}$, and using $1\unit{fm^{-3}} = 10^{45}\unit{m^{-3}}$, gives a mass density of about $2.3\times10^{17}\unit{kg/m^3}$: a teaspoon, $5\unit{cm^3}$, of nuclear matter would have a mass of about $10^{12}\unit{kg}$. This density is the same, within the accuracy of the rule, for oxygen and for lead.

A nucleus does not end at a sharp edge. Scattering data are well described by a **Fermi distribution**, the same logistic shape as the Woods–Saxon potential:

$$
\rho(r) = \frac{\rho_0}{1 + \exp\!\big((r - R)/a\big)},
$$

where $R$ is the radius at which the density has fallen to half its central value and $a \approx 0.5\unit{fm}$ sets the width of the surface. The surface thickness $t$ is usually defined as the distance over which $\rho$ falls from $90\,\%$ to $10\,\%$ of $\rho_0$. Setting $\rho/\rho_0 = 0.9$ gives $\exp((r-R)/a) = 1/9$, so $r = R - a\ln 9$; setting it to $0.1$ gives $r = R + a\ln 9$. Hence $t = 2a\ln 9 = 4a\ln 3 \approx 4.4\,a \approx 2.2\unit{fm}$, the same for all heavy nuclei. As the figure shows, a large nucleus is a flat plateau with a skin of fixed thickness; in a light nucleus the skin is a large part of the whole.

![Left: Fermi density profiles for oxygen-16, calcium-40 and lead-208 with $R = 1.2\,A^{1/3}\unit{fm}$ and $a = 0.5\unit{fm}$; the interior density is the same and only the radius grows. Right: squared form factor of a uniform sphere of radius $7.1\unit{fm}$ (lead-208 in this model) on a logarithmic scale, with diffraction minima at $qR = 4.49$ and $7.73$.](../../../figures/nuclear-physics/nuclear-properties/nuclear-density-and-form-factor.svg)

## Measuring it: electron scattering

The first hint of nuclear size came from alpha particles. As [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md) shows, a $5\unit{MeV}$ alpha particle cannot get closer than about $45\unit{fm}$ to a gold nucleus, so the nucleus must be smaller than that; when faster alphas did reach the nucleus, the scattering departed from the point-charge formula. Alpha particles feel the nuclear force, though, which muddles the picture.

Electrons are cleaner probes: they do not feel the nuclear force and interact almost entirely through the electromagnetic force, which is well understood, and they have no size of their own. To resolve a few femtometres, their de Broglie wavelength $\lambda = h/p$ must be comparable. With $hc \approx 1240\unit{MeV\,fm}$, an electron of $200\unit{MeV}$ has $\lambda \approx 6\unit{fm}$, and $\lambda/2\pi \approx 1\unit{fm}$. In the 1950s Robert Hofstadter and his group at Stanford scattered electrons of around $200\unit{MeV}$ off many nuclei and mapped their charge distributions, work recognised with the 1961 Nobel Prize in Physics.

**The form factor.** An electron that scatters through angle $\theta$ transfers momentum $\hbar q$, with $q = 2k\sin(\theta/2)$ when the nucleus is heavy and the electron ultra-relativistic, $k = p/\hbar$. Each part of the charge cloud scatters with a phase $e^{i\vec q\cdot\vec r}$, so the scattered amplitudes add up to the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the charge density, normalised to the total charge $Ze$:

$$
F(q) = \frac{1}{Ze}\int \rho_\text{ch}(\vec r)\, e^{i\vec q\cdot\vec r}\,\dd^3 r, \qquad
\frac{\dd\sigma}{\dd\Omega} = \left(\frac{\dd\sigma}{\dd\Omega}\right)_\text{point}|F(q)|^2.
$$

For a spherical density the angular integral can be done, leaving $F(q) = \frac{4\pi}{Zeq}\int_0^\infty \rho_\text{ch}(r)\,r\sin(qr)\,\dd r$. For a uniform sphere of radius $R$ this integral gives

$$
F(q) = \frac{3\,(\sin qR - qR\cos qR)}{(qR)^3},
$$

which vanishes first at $qR = 4.49$, then at $7.73$. The measured cross section therefore shows diffraction minima, just like light passing a small disc, and their positions fix $R$. These formulas are the Born approximation, good for light nuclei; in a heavy nucleus such as lead the strong Coulomb field distorts the electron waves, which shifts the minima and partly fills them. Expanding for small $q$, $F(q) \approx 1 - q^2\langle r^2\rangle/6$ for any spherical distribution, so the initial fall-off measures the **root-mean-square charge radius** without assuming any shape.

## Worked example: lead-208

Take $A = 208$. Then $A^{1/3} = 5.925$ and $R = 1.2\times5.925 \approx 7.1\unit{fm}$. A uniform sphere has $\langle r^2\rangle = \frac{3}{5}R^2$, so its rms radius is $\sqrt{3/5}\,R \approx 0.775\times7.1 \approx 5.5\unit{fm}$, in line with the measured rms charge radius of lead-208, about $5.5\unit{fm}$.

Where is the first diffraction minimum? It sits at $q = 4.49/R = 4.49/7.1\unit{fm} \approx 0.63\unit{fm^{-1}}$, a momentum transfer $\hbar q c = 197.3\unit{MeV\,fm}\times0.63\unit{fm^{-1}} \approx 125\unit{MeV}$. For electrons of $500\unit{MeV}$, $\sin(\theta/2) = 125/(2\times500) = 0.125$, so $\theta \approx 14^\circ$. A $50\unit{MeV}$ beam could never reach it, since then $\sin(\theta/2) = 125/100$ would have to exceed one: low-energy electrons see only the rms radius, not the shape.

## Other probes

- **Muonic atoms.** A negative muon, $207$ times heavier than an electron, orbits $207$ times closer. In lead its $1s$ Bohr radius is $52\,918\unit{fm}/(207\times82) \approx 3.1\unit{fm}$, smaller than the nucleus itself, so its energy levels shift strongly with the nuclear charge distribution and X-rays from muonic atoms give precise radii.
- **Isotope shifts.** In ordinary atoms, small shifts in spectral lines between isotopes give the change in mean-square charge radius from one isotope to the next.
- **Hadronic probes.** Protons, neutrons, alpha particles and pions feel the nuclear force and so probe the distribution of all nucleons, the matter radius, not just the protons. Their analysis needs a model of the strong interaction and is less precise. Such experiments find that in heavy, neutron-rich nuclei the neutrons extend slightly beyond the protons, a *neutron skin* a few tenths of a femtometre thick.

## Checks

- **Dimensions.** $r_0$ is a length and $A$ is a pure number, so $R$ is a length; $n_0 = 3/(4\pi r_0^3)$ has units of $\unit{fm^{-3}}$, as a number density should.
- **Limits.** As $a\to 0$ the Fermi distribution becomes a sharp-edged sphere; as $q\to 0$, $F\to 1$ because the electron then sees only the total charge.
- **Consistency.** The small-$q$ expansion of the uniform-sphere $F(q)$ is $1 - (qR)^2/10$; matching it to $1 - q^2\langle r^2\rangle/6$ gives $\langle r^2\rangle = 3R^2/5$, the value used in the example.

## Common mistakes

- **Treating $r_0$ as a universal constant.** Charge radii, matter radii, rms radii and half-density radii are different quantities, and each comes with its own $r_0$. Always say which one is meant.
- **Equating the rms radius with $R$.** For a uniform sphere the rms radius is only $0.775\,R$.
- **Expecting nuclei to be hard spheres.** The surface is diffuse, and some nuclei are deformed or, like lithium-11, have a *halo* of loosely bound neutrons that extends far beyond the $A^{1/3}$ rule.
- **Confusing the nuclear and atomic sizes.** Atomic radii are tens of thousands of times larger and nearly independent of $A$.

## Connections

This page needs no prerequisites; it uses ideas from [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md) and the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md). Later pages build on it: the *semi-empirical mass formula* uses the $A^{1/3}$ law for its surface and Coulomb terms, *nuclear forces* explains the saturation behind the constant density, and the *nuclear shell model* places nucleons in a potential with this radius.
