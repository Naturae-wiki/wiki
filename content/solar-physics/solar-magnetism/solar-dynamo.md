---
id: solar-physics/solar-magnetism/solar-dynamo
title: The solar dynamo
summary: How differential rotation and helical convection regenerate the Sun's magnetic field, including flux-transport models.
prerequisites: [solar-physics/solar-magnetism/solar-cycle, solar-physics/solar-interior/differential-rotation-and-the-tachocline, plasma-physics/magnetohydrodynamics/dynamo-theory]
tags: [solar-physics, dynamo, magnetic-field, solar-cycle, magnetohydrodynamics]
aliases: [dinamo solare, dinamo di Babcock-Leighton, effetto omega]
references:
  - title: "Observationally guided models for the solar dynamo and the role of the surface field"
    author: Robert H. Cameron and Manfred Schüssler
    url: https://arxiv.org/abs/2305.02253
    license: CC-BY-4.0
    note: Checked the Babcock-Leighton loop, the flux theorem and 5 to 8e23 Mx per cycle, the return flow and diffusivity, and the arguments about the tachocline.
  - title: "Magnetism, dynamo action and the solar-stellar connection"
    author: Allan Sacha Brun and Matthew K. Browning
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6956918/
    license: CC-BY-4.0
    note: Checked the alpha-omega models, the Parker-Yoshimura rule, interface dynamos, flux transport and the lack of an accepted model.
  - title: "Long-term modulation of solar cycles"
    author: Akash Biswas, Bidya Binay Karak, Ilya Usoskin and Eckhard Weisshaar
    url: https://arxiv.org/abs/2302.14845
    license: CC-BY-4.0
    note: Checked the mean-field equations, quenching of the alpha effect, saturation mechanisms and the limits of global simulations.
  - title: "The solar dynamo begins near the surface"
    author: Geoffrey M. Vasil et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11111411/
    license: CC-BY-4.0
    note: Checked the proposal of a near-surface magnetorotational dynamo and the criticism of tachocline models.
  - title: "Dynamics of the Tachocline"
    author: Antoine Strugarek et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10721702/
    license: CC-BY-4.0
    note: Checked the strength of a few gauss for the Sun's surface dipole field.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Sun's magnetic field turns over every eleven years or so. A magnet left over from the Sun's birth could not do that: it would fade slowly and keep its sign. The field must be made again in every cycle by the motion of the gas, which is a good conductor. That is a dynamo, as explained in [dynamo theory](../../plasma-physics/magnetohydrodynamics/dynamo-theory.md), and the solar one has to explain the facts gathered in [the solar cycle](solar-cycle.md): the period, the drift of the spots towards the equator, the polarity laws, and polar fields that peak when spots are rare.

The idea common to most models is a loop with two halves. Field lying in planes through the axis, called **poloidal**, is wound by the Sun's uneven rotation into field that circles the axis, called **toroidal**. Toroidal field makes the spots. Then some motion that is not symmetric about the axis turns part of the toroidal field back into poloidal field, with the opposite sign. Most of the debate is about the second half and about where it all takes place.

![The loop in four steps. 1: at minimum the field is mainly poloidal. 2: one internal field line, wound for eight months by the observed surface rotation; the arrows show the field direction, opposite in the two hemispheres, and hidden parts are dashed. 3: tilted pairs of spots emerge, their leading polarities cancel across the equator, and the following ones drift to the poles, where they replace the old field. 4: a schematic meridional circulation in one quarter of the Sun, with the base of the convection zone dashed.](../../../figures/solar-physics/solar-magnetism/solar-dynamo-loop.svg)

## Winding: the omega effect

The gas and the field move together, so a field line is carried round by the rotation. Take two points on a poloidal line, a small vector $\dd\vec l$ apart, at distance $\varpi$ from the axis. If their rotation rates differ by $\dd\Omega=\dd\vec l\cdot\nabla\Omega$, then after a time $\dd t$ they are shifted relative to each other by $\varpi\,\dd\Omega\,\dd t$ around the axis. The line has gained a toroidal part, and because the field points along the line,

$$
\frac{\dd B_\varphi}{B_p}=\frac{\varpi\,\dd\Omega\,\dd t}{\dd l}
\quad\Rightarrow\quad
\frac{\partial B_\varphi}{\partial t}=\varpi\,\vec B_p\cdot\nabla\Omega .
$$

This is the **omega effect**. Since the equator leads in both hemispheres while the poloidal field runs from one pole to the other, the toroidal field has opposite directions north and south. That is Hale's law.

**Counting turns.** The total can be found without knowing anything about the deep interior. A line that leaves the Sun at latitude $\lambda$ turns at the rate $\nu(\lambda)=\Omega/2\pi$ there, and its other end passes through the equatorial plane, which turns at close to $\nu_\text{eq}$ at all depths in the convection zone. Every time one end gains a full lap on the other, the line crosses a fixed meridional half-plane once more. So each lap adds the line's own flux to the toroidal flux of the hemisphere:

$$
\frac{\dd\Phi_\text{tor}}{\dd t}=\int\left[\nu(\lambda)-\nu_\text{eq}\right]\dd\Phi_\text{pol}.
$$

The sum is dominated by the polar caps, where the lag is greatest and the field is concentrated. This explains why the polar field at minimum foretells the strength of the next cycle.

## Worked example: how much field does the winding make?

Take a polar cap above latitude 60° with a field of 5 gauss, $5\times10^{-4}\unit T$, at its strongest. (The Sun's large-scale surface field is a few gauss; the uniform cap is a simplification.)

- **Poloidal flux.** The cap has area $2\pi R^2(1-\sin60^\circ)=4.1\times10^{17}\unit{m^2}$, so $\Phi_\text{pol}=2.0\times10^{14}\unit{Wb}$.
- **Laps.** With the rotation law of the [differential rotation](../solar-interior/differential-rotation-and-the-tachocline.md) page, $\nu-\nu_\text{eq}=-59\sin^2\lambda-77\sin^4\lambda$ in nanohertz. Its mean over the cap is $-110\unit{nHz}$. In 11 years, $3.47\times10^8\unit s$, this is 38 laps.
- **Average field.** Between two reversals the polar field rises and falls. For half a sine wave the mean is $2/\pi$ of the peak, which leaves the equivalent of 24 laps at full strength.

$$
\Phi_\text{tor}\approx24\times2.0\times10^{14}\unit{Wb}=5\times10^{15}\unit{Wb}.
$$

In the older unit this is $5\times10^{23}$ maxwell, inside the range of 5 to $8\times10^{23}$ that Cameron and Schüssler obtained from maps of the measured surface field. Spread over the convection zone in one hemisphere, a quarter ring of area $1.9\times10^{17}\unit{m^2}$, it gives a mean of only $0.03\unit T$. Sunspots hold ten times as much, so the flux must be gathered into strong ropes before or while it rises.

## Closing the loop

Winding alone is not a dynamo. It feeds on poloidal field and never makes any, and Cowling's theorem says that flows symmetric about the axis cannot sustain a field with the same symmetry. Two mechanisms are proposed for the return.

**Helical convection.** Rising gas expands, and the Coriolis force makes it turn, so convection in the Sun has a preferred handedness, opposite in the two hemispheres. A parcel that lifts a loop of toroidal field also twists it, and many small twisted loops add up to a poloidal field. This is the *alpha effect*: a mean electromotive force $\alpha\vec B$ along the field. Its weakness is that a strong field resists being twisted, so the effect may be suppressed just where it is needed.

**Decay of tilted regions.** Horace Babcock in 1961 and Robert Leighton later in that decade pointed to something visible. Pairs of spots emerge with the leading polarity closer to the equator (Joy's law). As they break up, leading flux from the two hemispheres meets at the equator and cancels, and the surplus of following flux is carried to the poles. The follower has the sign opposite to that of its polar cap, so the cap is first erased and then reversed. The **Babcock–Leighton mechanism** can be followed on magnetic maps, and the measured amounts agree with it.

The tilts scatter widely. A few large regions with unusual tilt near the equator can change the polar field noticeably, which is one reason why cycles differ in strength.

## A wave of field

Can such a loop oscillate by itself? Take a small box in the northern hemisphere, with $x$ pointing towards the equator, $y$ along the rotation and $z$ outwards. Let the poloidal field have vertical component $\partial A/\partial x$, the toroidal field be $B$, and the shear be $S=\varpi\,\partial\Omega/\partial r$. With turbulent diffusivity $\eta$,

$$
\frac{\partial A}{\partial t}=\alpha B+\eta\frac{\partial^2A}{\partial x^2},\qquad
\frac{\partial B}{\partial t}=S\frac{\partial A}{\partial x}+\eta\frac{\partial^2B}{\partial x^2}.
$$

Insert solutions proportional to $e^{\gamma t+ikx}$. The equations become $(\gamma+\eta k^2)A=\alpha B$ and $(\gamma+\eta k^2)B=ikSA$, and multiplying them gives $(\gamma+\eta k^2)^2=i\alpha Sk$. For $\alpha S<0$ the growing root is

$$
\gamma=-\eta k^2+(1-i)\,q,\qquad q=\sqrt{\tfrac12|\alpha S|k}.
$$

The real part shows that the field grows if $q>\eta k^2$, when induction beats diffusion. The imaginary part makes it a wave, $e^{i(kx-qt)}$, moving towards $+x$, the equator. If $\alpha S>0$ it moves towards the pole. This is the **Parker–Yoshimura rule**.

**Check.** At the threshold $q=\eta k^2$, so the period is $2\pi/\eta k^2$. For 22 years and $\eta=80\unit{km^2/s}$, a value fitted to the solar cycle, $k=1.06\times10^{-8}\unit{m^{-1}}$ and the wavelength is $5.9\times10^8\unit m$, or $0.85R$, which fits inside the Sun. With the diffusivity of gas at rest, of order $1\unit{m^2/s}$, the same wave would take over a billion years. In this model the cycle needs turbulence to mix the field.

**The difficulty.** If $\alpha$ is positive in the north, as simple arguments suggest, the wave goes the right way only where rotation speeds up *inwards*. Helioseismology finds almost no radial change in the bulk of the convection zone, and at low latitudes in the tachocline the change has the wrong sign. The right sign is found there only in a shallow layer just below the surface.

## Flux-transport models

A way out is to let a flow do the carrying. Gas drifts from equator to pole at the surface at 10 to 20 m/s, and it must return somewhere below. In a **flux-transport dynamo** the surface branch takes following polarity to the pole, and the deep branch sweeps toroidal field towards the equator, whatever the sign of the shear.

The timing works. From latitude 55° to 10° at radius $0.8R$ is $\tfrac{\pi}{4}\times0.8R=4.4\times10^8\unit m$. At $2\unit{m/s}$ this takes 7 years, comparable to a sunspot cycle. The return flow is slower than the surface flow because the deep gas is much denser and the same mass must pass. In many of these models the circulation sets the period: a slower flow gives a longer cycle. The deep flow is hard to measure, though.

## What is not settled

Where the toroidal field is made remains open. The strong shear of the tachocline made it the favourite for decades. Against it, most of the winding above comes from latitudinal shear in the convection zone itself, and stars that convect all the way to the centre, with no tachocline, follow the same relation between rotation and activity. A study of 2024 proposed instead that the dynamo begins in the shear layer just below the surface.

Growth must also stop somewhere. A strong field may slow the flows, reduce the tilt of spot pairs, or lose flux by rising faster, and it is not known which matters most. Global simulations produce cycles, but far from solar conditions, and they do not yet reproduce the Sun. There is no generally accepted model.

## Common misconceptions

**"Differential rotation alone creates the field."** It only converts poloidal field into toroidal field. Without a way back, the field decays.

**"Winding continues until the lines snap."** Nothing winds for ever: the poloidal field reverses, and the later winding undoes the earlier one, and flux also escapes through the surface.

## Connections

The loop gives meaning to the laws of the [solar cycle](solar-cycle.md), and its occasional failures are the [grand minima](grand-minima-and-long-term-solar-activity.md). The field it makes emerges in [active regions](active-regions-and-faculae.md) and feeds flares and the solar wind.
