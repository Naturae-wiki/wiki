---
id: optics/optics-of-media/optical-dispersion
title: Optical dispersion
summary: Dependence of the refractive index on wavelength, normal and anomalous dispersion.
prerequisites: [optics/geometrical-optics/reflection-and-refraction]
tags: [optics, dispersion, refractive-index, sellmeier-equation, group-velocity, prism]
aliases: [dispersione ottica, dispersione della luce, dispersione cromatica]
references:
  - title: Dispersion (optics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dispersion_(optics)
    license: CC-BY-SA-4.0
    note: Checked normal and anomalous dispersion, prism and rainbow, group velocity, definition and units of the dispersion parameter, low dispersion of silica fibres at 1.3 to 1.5 micrometres, achromats.
  - title: Sellmeier equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sellmeier_equation
    license: CC-BY-SA-4.0
    note: Source of the BK7 and fused silica coefficients used for all numbers and the figure; checked the year 1872, the accuracy, the failure near absorption and the link with Cauchy's equation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

White light entering a glass prism comes out as a fan of colours, red bent the least and violet the most. The prism does not create the colours. They were all present in the white light, travelling together, and in vacuum they would have gone on together for ever, since every wavelength has the same speed there. Inside glass, each colour travels at a slightly different speed. This is **optical dispersion**: the refractive index $n$ of a material depends on the wavelength.

The picture to keep in mind is a row of runners who keep in line on a road and enter a muddy field. The mud slows some more than others, and the line breaks up. In matter light sets the electrons swinging, and the electrons respond more strongly as the frequency of the light approaches one of their natural frequencies. For ordinary glass, those frequencies are in the ultraviolet. Violet light is closer to them than red light, so it is slowed more. The effect is small, about one per cent across the visible range, but it separates the colours of a spectrum, blurs the images of simple lenses and stretches short pulses in optical fibres.

## Definitions

Let $\lambda$ be the wavelength *in vacuum*, in metres, and $\omega = 2\pi c/\lambda$ the angular frequency. The refractive index $n(\lambda) = c/v$ is a pure number, and $v$ is the speed of the crests.

- **Normal dispersion:** $\dd n/\dd\lambda < 0$. The index falls as the wavelength grows, or equivalently rises with frequency. This is the behaviour of transparent materials for visible light.
- **Anomalous dispersion:** $\dd n/\dd\lambda > 0$. It occurs in a narrow band around each absorption line of the material.

The derivative $\dd n/\dd\lambda$, in $\mathrm{m^{-1}}$, is the dispersion of the material at that wavelength. For glasses it is common to quote a single number, the **Abbe number**

$$
V_d = \frac{n_d - 1}{n_F - n_C} ,
$$

with the indices at three standard wavelengths, $\lambda_F = 486.1\unit{nm}$ (blue), $\lambda_d = 587.6\unit{nm}$ (yellow) and $\lambda_C = 656.3\unit{nm}$ (red). It compares how much the glass bends light on average with how much it spreads the colours, so a *large* $V_d$ means *weak* dispersion.

## Formulas for the index

![Left: phase index (solid) and group index (dashed) of BK7 glass and of fused silica against wavelength, computed from their Sellmeier equations; the visible range is shaded, and there both indices fall as the wavelength grows. Right: a model material with a single absorption line. Its index (solid) rises with frequency on both sides of the line, but falls inside the shaded band, where the absorption (dashed) is strong: this is anomalous dispersion.](../../../figures/optics/optics-of-media/dispersion-curves.svg)

In regions without absorption, the index of a glass is described very well by the equation proposed by Wolfgang Sellmeier in 1872:

$$
n^2(\lambda) = 1 + \sum_i\frac{B_i\lambda^2}{\lambda^2 - C_i} .
$$

Each term represents an absorption line at the wavelength $\sqrt{C_i}$, with strength $B_i$, a pure number. The coefficients are fitted to measurements, and three terms are enough for common optical glasses. That each line must contribute a term of this form is explained by the *Lorentz oscillator model*.

**From Sellmeier to Cauchy.** When $\lambda$ is much longer than an ultraviolet resonance, $C/\lambda^2 \ll 1$. Take a single term and expand it as a geometric series:

$$
\frac{B\lambda^2}{\lambda^2 - C} = \frac{B}{1 - C/\lambda^2} = B\left(1 + \frac{C}{\lambda^2} + \dots\right) .
$$

So $n^2 \approx n_0^2 + BC/\lambda^2$ with $n_0^2 = 1 + B$. Taking the square root, with $\sqrt{1+x} \approx 1 + x/2$,

$$
n(\lambda) \approx n_0 + \frac{BC}{2n_0}\,\frac{1}{\lambda^2} = a + \frac{b}{\lambda^2} .
$$

This is **Cauchy's equation**. With $b > 0$, its derivative $-2b/\lambda^3$ is negative, so the dispersion is normal, and it grows rapidly toward the blue. That is why the violet end of a prism spectrum is more spread out than the red end.

**Near a line.** The Sellmeier term diverges at $\lambda^2 = C_i$, which no real material does. Close to a resonance the electrons also absorb, and the index stays finite. It reaches a maximum just below the line frequency, falls steeply through it, and rises again beyond a minimum, as in the right panel of the figure. The falling part is anomalous dispersion. It is always accompanied by strong absorption, which is why it is seldom seen in everyday transparent materials.

## How a prism separates colours

A ray crosses a prism with apex angle $A$. It enters at an angle of incidence $i_1$ and is refracted to $r_1$; it meets the second face at $r_2$ and leaves at $i_2$, all measured from the normals. The two normals make an angle $A$ with each other, so $r_1 + r_2 = A$. The ray turns by $i_1 - r_1$ at the first face and by $i_2 - r_2$ at the second. The total deviation is

$$
\Theta = i_1 + i_2 - A .
$$

It has a minimum as $i_1$ varies. Setting $\dd\Theta/\dd i_1 = 0$ gives $\dd i_2 = -\dd i_1$, while $r_1 + r_2 = A$ gives $\dd r_2 = -\dd r_1$. Differentiating Snell's law at each face, $\cos i\,\dd i = n\cos r\,\dd r$. Dividing the two equations,

$$
\frac{\cos i_1}{\cos i_2} = \frac{\cos r_1}{\cos r_2} .
$$

Square this and use $\cos^2 r = 1 - \sin^2 i/n^2$:

$$
\frac{1 - \sin^2 i_1}{1 - \sin^2 i_2} = \frac{n^2 - \sin^2 i_1}{n^2 - \sin^2 i_2} .
$$

Cross-multiplying and simplifying leaves $(n^2 - 1)(\sin^2 i_1 - \sin^2 i_2) = 0$, so for $n \ne 1$ the condition is $i_1 = i_2$: the ray crosses the prism symmetrically. Then $r_1 = r_2 = A/2$, $i_1 = (A + \Theta_\text{min})/2$, and Snell's law gives

$$
n = \frac{\sin\frac{A + \Theta_\text{min}}{2}}{\sin\frac A2} .
$$

Measuring two angles for each colour gives the curve $n(\lambda)$. This is the classical way of measuring dispersion.

## Pulses: the group index

A short pulse contains many wavelengths. Its crests move at $v = c/n$, but its envelope moves at the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md) $v_g = \dd\omega/\dd k$, where $k = n\omega/c$ is the wavenumber in the medium. Differentiating,

$$
\frac1{v_g} = \frac{\dd k}{\dd\omega} = \frac1c\left(n + \omega\frac{\dd n}{\dd\omega}\right) .
$$

Since $\omega = 2\pi c/\lambda$, a relative change of $\omega$ is the opposite of a relative change of $\lambda$: $\dd\omega/\omega = -\dd\lambda/\lambda$. So $\omega\,\dd n/\dd\omega = -\lambda\,\dd n/\dd\lambda$, and

$$
v_g = \frac{c}{n_g}, \qquad n_g = n - \lambda\frac{\dd n}{\dd\lambda} .
$$

The number $n_g$ is the **group index**. In normal dispersion $n_g > n$: pulses are slower than crests.

If $n_g$ itself depends on wavelength, the parts of the pulse separate and it becomes longer. The arrival time after a length $L$ is $t = Ln_g/c$. Its change per unit wavelength and unit length defines the **dispersion parameter**

$$
D = \frac1c\frac{\dd n_g}{\dd\lambda} = \frac1c\left(\frac{\dd n}{\dd\lambda} - \frac{\dd n}{\dd\lambda} - \lambda\frac{\dd^2n}{\dd\lambda^2}\right) = -\frac\lambda c\frac{\dd^2n}{\dd\lambda^2} ,
$$

usually given in $\mathrm{ps/(nm\,km)}$. A signal of spectral width $\Delta\lambda$ spreads by about $\Delta t = |D|L\,\Delta\lambda$. What stretches a pulse is therefore the *second* derivative of $n$.

## Worked examples

All the values come from the Sellmeier coefficients in the reference.

**BK7 glass.** The equation gives $n_F = 1.5224$, $n_d = 1.5168$ and $n_C = 1.5143$. The Abbe number is $V_d = 0.5168/0.008054 = 64.2$.

**A prism.** With $A = 60^\circ$, the minimum deviation is $\Theta_\text{min} = 2\arcsin(n\sin30^\circ) - 60^\circ$. It is $39.14^\circ$ for the blue line and $38.43^\circ$ for the red. The difference, $0.71^\circ$, separates the two colours by about $12\unit{mm}$ on a screen one metre away.

**White light through a window.** In BK7 the group index is $1.584$ at $400\unit{nm}$ and $1.532$ at $700\unit{nm}$. In a plate $1\unit{cm}$ thick, violet falls behind red by $0.0524\times0.01/c = 1.7\unit{ps}$. This is nothing to the eye, but it is many times longer than a femtosecond laser pulse.

**An optical fibre.** For fused silica, $D$ vanishes near $1.27\unit{\mu m}$ and is $+22\unit{ps/(nm\,km)}$ at $1.55\unit{\mu m}$. A signal $0.1\unit{nm}$ wide spreads by $22\times10\times0.1 = 22\unit{ps}$ over $10\unit{km}$. Neighbouring bits must be farther apart than this. In a real fibre the geometry of the core adds a contribution and moves the zero.

## Checks and limiting cases

- **Vacuum.** With every $B_i = 0$, $n = n_g = 1$ and $D = 0$: no separation, over any distance.
- **No dispersion.** If $n$ is constant, $n_g = n$ and the prism deviates all colours equally.
- **Thin prism.** For small $A$ the prism formula becomes $n = (A + \Theta_\text{min})/A$, so $\Theta_\text{min} = (n-1)A$. The spread of colours is then $(n_F - n_C)A = \Theta_\text{min}/V_d$, which shows the meaning of the Abbe number.
- **Dimensions.** $\lambda\,\dd n/\dd\lambda$ is a pure number. $D$ is a time divided by two lengths.

## Common mistakes and limits

- **Using the wavelength inside the glass.** In all these formulas, $\lambda$ is the vacuum wavelength.
- **Thinking that the frequency changes.** Colours separate because the speeds differ. Each keeps its frequency.
- **Mixing two meanings of "anomalous".** In fibre optics the word often refers to the sign of $D$: silica at $1.55\unit{\mu m}$, with $D > 0$, is said to have anomalous *group-velocity* dispersion, although $\dd n/\dd\lambda$ is still negative there.
- **Seeing a conflict with relativity.** Inside an absorption line $n$ can be less than 1, and even $n_g$ can be less than 1 or negative. The pulse is then strongly absorbed and deformed, and $v_g$ no longer describes the arrival of a signal, which never travels faster than $c$.
- **Extending fitted formulas.** Cauchy's equation is reliable only in the visible range. For BK7, a fit to the visible lines gives $1.5064$ at $1.5\unit{\mu m}$ instead of $1.5013$. The Sellmeier equation fails close to absorption lines.

## Connections

The page completes [reflection and refraction](../geometrical-optics/reflection-and-refraction.md), where $n$ was a constant. The *Lorentz oscillator model* derives the curves shown here from the motion of bound electrons. Among *optical aberrations*, the chromatic one is the effect of dispersion on lenses, and is corrected by combining glasses with different Abbe numbers. In *optical solitons* the spreading of a pulse is exactly compensated by a nonlinear effect.
