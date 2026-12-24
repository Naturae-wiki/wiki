---
id: acoustics/acoustics/acoustic-impedance
title: "Acoustic impedance"
summary: "The ratio of sound pressure to the velocity of the fluid it moves, a property of the medium that decides how much sound is reflected and how much is transmitted at a boundary."
prerequisites: [acoustics/acoustics/acoustic-wave-equation]
tags: [acoustics, impedance, reflection, transmission, impedance-matching]
aliases: [impedenza acustica, impedenza acustica specifica, impedenza caratteristica]
references:
  - title: "Acoustic impedance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acoustic_impedance"
    license: "CC-BY-SA-4.0"
    note: "Acoustic impedance p/U in acoustic ohms, specific impedance p/v in rayls, Z = z/A, resistance and reactance; air at 20 C: rho 1.2041 kg/m^3, c 343.21 m/s, z0 413.3 Pa s/m."
  - title: "Rayl"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rayl"
    license: "CC-BY-SA-4.0"
    note: "Unit named after Lord Rayleigh; the CGS rayl is ten times the MKS rayl."
  - title: "Speed of sound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Speed_of_sound"
    license: "CC-BY-SA-4.0"
    note: "1481 m/s in fresh water at 20 C; longitudinal speed 5912 m/s in 304 stainless steel."
  - title: "SAE 304 stainless steel"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/SAE_304_stainless_steel"
    license: "CC-BY-SA-4.0"
    note: "Density 7900 kg/m^3."
  - title: "Medical ultrasound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Medical_ultrasound"
    license: "CC-BY-SA-4.0"
    note: "Echo strength set by the impedance difference, total reflection by air, water-based coupling gel, matching layer on the transducer face."
  - title: "Quarter-wave impedance transformer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quarter-wave_impedance_transformer"
    license: "CC-BY-SA-4.0"
    note: "Quarter-wavelength section between two impedances; suitable only for narrow-band use."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A sound wave is a pressure that pushes the fluid back and forth. How fast the fluid moves for a given push depends on the medium: air is light and compliant, so a small pressure sets it moving quickly; water is dense and stiff, so the same pressure barely moves it. The **acoustic impedance** measures this: it is the pressure needed per unit of velocity. It plays the role that electrical impedance plays in a circuit, with pressure in place of voltage and flow in place of current. Its main use is at boundaries. When sound passes from one medium to another, the pressure and the motion must match on both sides, and if the two media have different impedances that is only possible if part of the wave is reflected. This is why you hear almost nothing of a conversation on the shore when your head is under water, and why an ultrasound probe needs gel on the skin.

## Three related quantities

The basic quantity is the **specific acoustic impedance**, the ratio of the acoustic pressure $p$ to the particle velocity $v$ at a point,

$$
z = \frac{p}{v},
$$

measured in $\mathrm{Pa\,s/m} = \mathrm{kg/(m^2\,s)}$, a unit called the **rayl** after Lord Rayleigh (the older CGS rayl is ten times larger, so always check which is meant). For harmonic waves $p$ and $v$ are complex amplitudes, and so is $z$: its real part is the **resistance**, its imaginary part the **reactance**.

For a plane wave travelling in the $+x$ direction, the [acoustic wave equation](acoustic-wave-equation.md) gives $v = p/(\rho_0 c)$ at every point and every instant. The ratio is real and fixed by the medium alone: it is the **characteristic impedance**

$$
z_0 = \rho_0 c,
$$

with $\rho_0$ the equilibrium density and $c$ the speed of sound. For air at $20^\circ\mathrm{C}$, $z_0 = 1.2041 \times 343.21 \approx 413.3\unit{Pa\,s/m}$; for fresh water at the same temperature, with $\rho_0 \approx 998\unit{kg/m^3}$ and $c = 1481\unit{m/s}$, $z_0 \approx 1.48\times10^{6}\unit{Pa\,s/m}$, written $1.48\unit{MRayl}$. Water's impedance is about $3600$ times that of air. Since $c^2 = K_s/\rho_0$, the characteristic impedance can also be written $z_0 = \sqrt{\rho_0 K_s}$: it grows with both the inertia and the stiffness of the medium.

In ducts and pipes it is more natural to work with the **volume velocity** $U = vS$, the volume of fluid crossing a section of area $S$ per second. The **acoustic impedance** proper is

$$
Z = \frac{p}{U} = \frac{z}{S},
$$

measured in $\mathrm{Pa\,s/m^3}$, the acoustic ohm. For a plane wave in a pipe, $Z = \rho_0 c/S$: a narrow pipe has a high impedance.

The impedance also fixes how much power a wave carries. The [intensity](../../mechanics/mechanical-waves/energy-transport-by-waves.md) is the time average of the product $p v$, and in a plane wave $v = p/z_0$, so

$$
I = \frac{p_\text{rms}^2}{z_0} = z_0\, v_\text{rms}^2 .
$$

The same rms pressure of $1\unit{Pa}$ carries $2.4\times10^{-3}\unit{W/m^2}$ in air but only $6.8\times10^{-7}\unit{W/m^2}$ in water: in water a given pressure corresponds to far less motion and far less power.

## Reflection and transmission at a boundary

Let a plane wave in medium 1 (impedance $z_1$) meet a flat boundary with medium 2 (impedance $z_2$) at normal incidence, at $x = 0$. There is an incident wave of pressure amplitude $p_i$, a reflected wave $p_r$ travelling back, and a transmitted wave $p_t$. Two conditions hold at the boundary:

- **Pressure is continuous.** The boundary has no mass, so any pressure difference across it would give it an infinite acceleration: $p_i + p_r = p_t$.
- **Normal velocity is continuous.** The media stay in contact, with no gap opening and no overlap: $v_i + v_r = v_t$.

In each travelling wave velocity and pressure are linked by the impedance, with a minus sign for the wave moving towards $-x$: $v_i = p_i/z_1$, $v_r = -p_r/z_1$, $v_t = p_t/z_2$. The second condition becomes $(p_i - p_r)/z_1 = p_t/z_2$. Substituting $p_t = p_i + p_r$ and solving gives the **pressure reflection and transmission coefficients**

$$
r = \frac{p_r}{p_i} = \frac{z_2 - z_1}{z_2 + z_1}, \qquad t = \frac{p_t}{p_i} = \frac{2 z_2}{z_2 + z_1}.
$$

The intensities follow from $I = p_\text{rms}^2/z$:

$$
R = \frac{I_r}{I_i} = \left(\frac{z_2 - z_1}{z_2 + z_1}\right)^2, \qquad T = \frac{I_t}{I_i} = \frac{z_1}{z_2}\,t^2 = \frac{4 z_1 z_2}{(z_1 + z_2)^2}.
$$

Only the ratio $z_2/z_1$ matters, and $T$ is unchanged when the two media are swapped, so a boundary is equally hard to cross in either direction. These are the same formulas as for a [wave on a string meeting a junction](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md); the left panel of the figure plots $T$.

![Left: fraction of the incident intensity transmitted through a boundary at normal incidence, against the impedance ratio $z_2/z_1$ on a logarithmic scale. All of it passes when the impedances match; air and water (circle, 0.11 %) and stainless steel and water (square, 12 %) are marked. Right: transmission from steel into water against frequency, straight across the boundary (dashed) and through a matching layer of impedance $\sqrt{z_1 z_3}$ a quarter wavelength thick at $f_0$ (solid), which transmits everything at $f_0$ and $3f_0$ but nothing extra at $2f_0$.](../../../figures/acoustics/acoustics/acoustic-impedance-transmission.svg)

## Worked examples

**Air and water.** With $z_1 = 413.3\unit{Pa\,s/m}$ and $z_2 = 1.478\times10^{6}\unit{Pa\,s/m}$,

$$
T = \frac{4 \times 413.3 \times 1.478\times10^{6}}{(413.3 + 1.478\times10^{6})^2} = 1.12\times10^{-3},
$$

so only $0.11\,\%$ of the sound intensity crosses the surface, a loss of $10\log_{10}T \approx -29.5\unit{dB}$, in either direction. Notice that $t = 2z_2/(z_1 + z_2) = 1.9994$: the pressure in the water is *twice* the incident pressure, yet almost no power gets through, because that pressure moves the heavy water very little.

**Steel and water, with a matching layer.** Stainless steel has $z = 7900 \times 5912 \approx 46.7\unit{MRayl}$. Straight into water, $T = 4 \times 46.7 \times 1.478/(48.2)^2 = 0.119$: $88\,\%$ of the intensity is reflected. Now insert a layer of impedance $z_m$ and thickness $L$ between medium 1 and medium 3. Inside it, $p(x) = A e^{ikx} + B e^{-ikx}$ and $z_m v(x) = A e^{ikx} - B e^{-ikx}$. If the layer is a quarter wavelength thick, $kL = \pi/2$ and $e^{\pm ikL} = \pm i$, so

$$
p(L) = i\,(A - B) = i\,z_m v(0), \qquad v(L) = \frac{i\,(A + B)}{z_m} = \frac{i\,p(0)}{z_m}.
$$

The impedance seen from medium 1 is therefore $z_\text{in} = p(0)/v(0) = z_m^2/z_3$, where $z_3 = p(L)/v(L)$ is the impedance of the medium behind the layer. Choosing $z_m = \sqrt{z_1 z_3}$ makes $z_\text{in} = z_1$: there is no reflection at all. For steel and water, $z_m = \sqrt{46.7 \times 1.478} \approx 8.3\unit{MRayl}$. The trick works only near the design frequency, as the right panel of the figure shows: at twice that frequency the layer is half a wavelength thick and does nothing. Ultrasound transducers carry impedance-matching layers on their faces for the same reason.

**A small source.** Close to a small source the wave is spherical, and the prerequisite page gives $v/p = (1 + i/kr)/(\rho_0 c)$ for the time dependence $e^{-i\omega t}$. Inverting,

$$
z = \rho_0 c\,\frac{(kr)^2 - i\,kr}{1 + (kr)^2}.
$$

The resistance, the part that carries power away, is a fraction $(kr)^2/(1 + (kr)^2)$ of $\rho_0 c$. For a source of radius $0.1\unit{m}$ in air at $100\unit{Hz}$, $k = 2\pi \times 100/343 = 1.83\unit{m^{-1}}$ and $kr = 0.18$, so the fraction is only $0.032$; at $1\unit{kHz}$ it is $0.77$. Most of the motion near a small, low-frequency source just sloshes air back and forth, a reactance like that of a mass, which is why a small loudspeaker radiates bass poorly.

## Checks

- **Matched media.** If $z_1 = z_2$, then $r = 0$ and $T = 1$: the boundary is invisible.
- **Rigid wall**, $z_2 \to \infty$: $r = +1$, the pressure doubles at the wall and the velocity there is zero, as it must be at an immovable surface.
- **Pressure-release surface**, $z_2 \to 0$ (water meeting air, seen from the water): $r \to -1$, the pressure at the surface vanishes.
- **Energy.** $R + T = [(z_2 - z_1)^2 + 4z_1 z_2]/(z_1 + z_2)^2 = 1$.
- **Units.** $\rho_0 c$ has units $\mathrm{kg/m^3} \times \mathrm{m/s} = \mathrm{kg/(m^2\,s)} = \mathrm{Pa\,s/m}$, the rayl.

## Common mistakes

- **Sign conventions.** The pressure reflection coefficient $(z_2 - z_1)/(z_2 + z_1)$ has the opposite sign to the velocity (or displacement) coefficient, $(z_1 - z_2)/(z_1 + z_2)$, the one used on the string page. Both are right; say which one is meant.
- **Reading a large $t$ as a large transmitted power.** A pressure transmission coefficient near $2$ goes with almost total reflection of energy.
- **Mixing the three impedances.** $z$ (per unit area, rayls), $z_0 = \rho_0 c$ (a property of the medium) and $Z = z/S$ (in ducts, acoustic ohms) differ by factors of area, and $z = z_0$ only in a plane travelling wave.
- **Forgetting the angle.** At oblique incidence the wave also refracts, and the effective impedance of each medium becomes $z_0/\cos\theta$, with $\theta$ the angle from the normal; the formulas above are for normal incidence.

## Connections

This page builds on the [acoustic wave equation](acoustic-wave-equation.md), which supplies $v = p/(\rho_0 c)$, and repeats for sound the junction formulas of [reflection and transmission of waves](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md). In a pipe whose cross-section changes from $S_1$ to $S_2$, $Z = \rho_0 c/S$ gives a pressure reflection $(S_1 - S_2)/(S_1 + S_2)$, and the limits of a closed end ($Z \to \infty$) and an ideal open end ($Z \to 0$) are the boundary conditions behind *acoustic resonators*. *Architectural acoustics* uses impedance to describe how walls absorb and reflect sound, and *ultrasound* imaging forms its pictures from the echoes at boundaries between tissues of different impedance, which is why air must be excluded with a coupling gel.
