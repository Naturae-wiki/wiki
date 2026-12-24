---
id: optics/geometrical-optics/reflection-and-refraction
title: "Reflection and refraction"
summary: "The laws of reflection and Snell's law of refraction, including total internal reflection."
prerequisites: [optics/geometrical-optics/fermats-principle]
tags: [optics, geometrical-optics, reflection, refraction, snells-law, total-internal-reflection, critical-angle]
references:
  - title: "Snell's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Snell%27s_law"
    license: "CC-BY-SA-4.0"
    note: "History (Ibn Sahl 984, Harriot 1602, Snellius 1621, Descartes 1637, Huygens) and the translation-symmetry argument for the tangential direction."
  - title: "Total internal reflection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Total_internal_reflection"
    license: "CC-BY-SA-4.0"
    note: "Critical angles of water (48.6°) and glass (41.8°), evanescent wave, frustrated TIR, phase shift and applications."
  - title: "Fresnel equations"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fresnel_equations"
    license: "CC-BY-SA-4.0"
    note: "Normal-incidence reflectance of glass, about 4% per surface."
aliases: [riflessione e rifrazione, legge di Snell, riflessione totale]
  - title: "Periscope"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Periscope"
    license: "CC-BY-SA-4.0"
    note: "Mirrors at 45 degrees in a simple periscope; prisms with total internal reflection in modern submarine periscopes."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When light meets the boundary between two transparent media, such as air and glass, it splits in two. Part of it bounces back into the first medium: that is **reflection**, and it is why a window shows a faint image of the room at night. The rest crosses into the second medium and changes direction: that is **refraction**, and it is why a straw in a glass of water looks broken at the surface. Both directions are fixed by two simple laws, which the page on [Fermat's principle](fermats-principle.md) derived from the idea that light follows paths of stationary travel time. The picture to keep in mind is the normal to the surface at the point of impact, with three rays fanning out from it, incident, reflected and refracted, every angle measured from the normal. The most striking consequence of the laws is **total internal reflection**, where no light gets through at all.

## The laws

Let a ray travelling in a medium of refractive index $n_1$ strike a smooth interface with a medium of index $n_2$. The refractive index of a medium is $n = c/v$, the ratio of the speed of light in vacuum $c$ to its speed $v$ in the medium; it is a pure number, $1.00$ for air to within $3\times10^{-4}$, about $1.33$ for water and about $1.5$ for ordinary glass. Call $\theta_1$ the **angle of incidence**, between the incident ray and the normal; $\theta_r$ the **angle of reflection**; and $\theta_2$ the **angle of refraction**, between the transmitted ray and the normal. Then:

1. The incident ray, the normal and the reflected and refracted rays all lie in one plane, the **plane of incidence**.
2. **Law of reflection:** $\theta_r = \theta_1$.
3. **Snell's law of refraction:**

$$
n_1\sin\theta_1 = n_2\sin\theta_2 .
$$

A ray entering a medium of higher index ($n_2 > n_1$) bends toward the normal; a ray entering one of lower index bends away from it. The law is named after Willebrord Snellius, who found it in 1621 without publishing it, but Ibn Sahl had used it in Baghdad around 984, Thomas Harriot had found it in 1602, and René Descartes published it in 1637.

![Left: a ray in air strikes glass at 50 degrees from the normal; it is reflected at 50 degrees (dashed) and refracted into the glass at 30.7 degrees. Right: the angle of refraction against the angle of incidence for light going from air into glass (solid) and from glass into air (dashed). The dashed curve reaches 90 degrees at the critical angle of 41.8 degrees; beyond it, in the shaded region, the light is totally reflected.](../../../figures/optics/geometrical-optics/snell-refraction-angles.svg)

In the figure, the two curves on the right are the same law read in opposite directions: from air into glass every angle of incidence gives a refracted ray, while from glass into air the refracted angle reaches $90^\circ$ well before the incident angle does.

## Derivation from wave crests

Fermat's principle gives the two laws from the optical path length. A second derivation uses the wave picture. Take a plane wave of angular frequency $\omega$ arriving at the flat interface $z = 0$. In medium 1 its wave vector has magnitude $k_1 = n_1\omega/c$; in medium 2 the transmitted wave has $k_2 = n_2\omega/c$, and the reflected wave, back in medium 1, has $k_1$ again.

The fields on the two sides must match at every point of the interface and at every instant, since the boundary conditions of electromagnetism hold everywhere on it. Each wave varies along the interface as $e^{i(k_x x - \omega t)}$, where $k_x$ is the component of its wave vector along the surface. Matching at all times forces all three waves to share the same frequency $\omega$: **the frequency does not change at an interface**, only the wavelength does, from $\lambda_0/n_1$ to $\lambda_0/n_2$, with $\lambda_0$ the vacuum wavelength. Matching at all points $x$ forces them to share the same $k_x$. If any wave had a component along $y$, perpendicular to the plane of incidence, its phase would vary along $y$ while the incident phase does not; so all wave vectors lie in the plane of incidence, which is law 1. The tangential component of a wave vector at angle $\theta$ from the normal is $k\sin\theta$, so

$$
k_1\sin\theta_1 = k_1\sin\theta_r = k_2\sin\theta_2 .
$$

The first equality gives $\theta_r = \theta_1$ (the reflected wave travels away from the surface, so it is the other solution with the same sine). The second, multiplied by $c/\omega$, is Snell's law. Physically, the transmitted crests must keep pace with the incident crests sweeping along the surface, and with a shorter wavelength they can do so only if they are tilted closer to the surface. This is the content of Huygens's construction of 1678; in modern terms, a uniform flat surface cannot change the component of momentum along itself.

## Total internal reflection

Going from a denser to a less dense medium, $n_1 > n_2$, Snell's law gives $\sin\theta_2 = (n_1/n_2)\sin\theta_1$, which exceeds $1$ when $\theta_1$ is large enough. The boundary case $\theta_2 = 90^\circ$, with the refracted ray grazing along the surface, defines the **critical angle**

$$
\sin\theta_c = \frac{n_2}{n_1}, \qquad n_1 > n_2 .
$$

For $\theta_1 > \theta_c$ there is no refracted ray at all, and all the light is reflected: **total internal reflection**. No energy crosses the surface on average, which makes it a better mirror than any metal coating. The field does not stop abruptly at the boundary, though. On the far side there is an **evanescent wave**, whose amplitude decays exponentially away from the surface over a distance of the order of a wavelength and which carries no net energy. Bring a third medium within that distance and some light tunnels across: this *frustrated* total internal reflection is used in beam-splitter cubes and fingerprint scanners.

## Worked example: glass and water

**Into glass.** A ray in air strikes glass ($n_2 = 1.50$) at $\theta_1 = 30^\circ$. Then $\sin\theta_2 = \sin 30^\circ/1.50 = 0.500/1.50 = 0.333$, so $\theta_2 = 19.5^\circ$. Light of vacuum wavelength $600\unit{nm}$ has wavelength $600/1.50 = 400\unit{nm}$ inside, with the same frequency.

**Out of glass.** The critical angle for glass to air is $\theta_c = \arcsin(1/1.50) = 41.8^\circ$. A ray inside the glass meeting the surface at $30^\circ$ leaves at $\arcsin(1.50\times0.500) = \arcsin 0.750 = 48.6^\circ$; at $40^\circ$ it leaves at $\arcsin(1.50\times0.643) = \arcsin 0.964 = 74.6^\circ$, close to grazing; at $45^\circ$, beyond $\theta_c$, it does not leave at all. This is why a right-angle glass prism, with light meeting its long face at $45^\circ$, works as a mirror in a periscope.

**Through a window.** A ray hits a glass plate $10\unit{mm}$ thick at $45^\circ$. Inside, $\sin\theta_2 = 0.707/1.50 = 0.471$, so $\theta_2 = 28.1^\circ$. At the second face the same law applied in reverse returns it to $45^\circ$, parallel to the original direction but shifted sideways by $d = t\sin(\theta_1-\theta_2)/\cos\theta_2 = 10\times\sin 16.9^\circ/\cos 28.1^\circ = 3.3\unit{mm}$.

**Snell's window.** For water ($n = 1.333$), $\theta_c = \arcsin(1/1.333) = 48.6^\circ$. A diver looking up sees the whole sky above the water squeezed into a cone of half-angle $48.6^\circ$, a bright disc about $97^\circ$ across; outside it the surface looks like a mirror, reflecting the bottom.

## Checks

- **Equal media.** If $n_1 = n_2$ Snell's law gives $\theta_2 = \theta_1$ and the critical angle does not exist: there is no interface, optically, and nothing is reflected.
- **Normal incidence.** $\theta_1 = 0$ gives $\theta_2 = 0$: a ray along the normal goes straight through, whatever the indices.
- **Reversibility.** Swapping $1 \leftrightarrow 2$ and $\theta_1 \leftrightarrow \theta_2$ leaves Snell's law unchanged, so a ray can always retrace its path backwards, as the window example shows.

## Common mistakes

- **Measuring angles from the surface.** Every angle in these laws is measured from the normal; using the angle to the surface turns sines into cosines and gives wrong results.
- **Writing $n_1/n_2$ the wrong way up in the critical angle.** $\sin\theta_c = n_2/n_1$ is less than $1$ only when light starts in the denser medium. Total internal reflection never happens going from air into glass.
- **Thinking the frequency or colour changes.** The wavelength changes at the interface; the frequency, which sets the colour seen by the eye, does not.
- **Thinking that below the critical angle all light is transmitted.** The laws fix only directions. How much is reflected is given by the *Fresnel equations*; at normal incidence the reflected fraction of power is $R = \left[(n_1-n_2)/(n_1+n_2)\right]^2$, which is $(0.5/2.5)^2 = 4\,\%$ for air–glass and $2\,\%$ for air–water, and it grows toward $100\,\%$ at grazing incidence.
- **Forgetting that $n$ depends on wavelength.** Snell's law holds colour by colour; because $n$ is slightly larger for blue light than for red in glass, a prism spreads white light into a spectrum.

The laws assume a smooth surface, large compared with the wavelength, and isotropic media. A rough surface scatters light in many directions (diffuse reflection), and in birefringent crystals one of the two refracted rays does not obey Snell's law in its simple form.

## Connections

This page builds on [Fermat's principle](fermats-principle.md), which gives the same two laws as conditions of stationary optical path. The wave derivation is the optical version of the matching conditions for [reflection and transmission of waves](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md) on strings. Snell's law applied surface by surface is all that is needed to trace rays through *mirrors and lenses*. Its dependence on wavelength is the subject of *optical dispersion*. Total internal reflection, repeated at every bounce along a glass core, is the principle of *dielectric waveguides and optical fibers*, where the critical angle fixes which rays are guided and the evanescent wave explains how light leaks between closely spaced fibers.
