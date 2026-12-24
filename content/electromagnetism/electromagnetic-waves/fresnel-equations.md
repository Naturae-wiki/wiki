---
id: electromagnetism/electromagnetic-waves/fresnel-equations
title: 'Reflection and refraction: Fresnel equations'
summary: Amplitudes of reflected and transmitted waves at a dielectric interface, including Brewster's angle and total internal reflection.
prerequisites:
- electromagnetism/electromagnetic-waves/wave-polarization
- electromagnetism/fields-in-matter/boundary-conditions-at-interfaces
tags: [electromagnetism, electromagnetic-waves, reflection, refraction, brewster-angle, total-internal-reflection]
aliases: [equazioni di Fresnel, formule di Fresnel, coefficienti di Fresnel]
references:
  - title: "Fresnel equations"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fresnel_equations"
    license: "CC-BY-SA-4.0"
    note: "s and p convention for r, about 4% per glass face, Brewster angle about 56 degrees and critical angle about 42 degrees for n = 1.5, total reflection, Fresnel's derivation in 1821-1823."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look out of a window at night from a lit room and you see yourself. During the day the same pane seems perfectly clear. It reflects the same small fraction of the light in both cases; what changes is how much light comes from the other side. Look along the pane at a grazing angle, and it becomes almost a mirror.

How large is the reflected fraction, and how does it depend on angle and on [polarization](wave-polarization.md)? The directions of the rays do not say. The answer comes from the fields. An incoming wave alone cannot satisfy the conditions that Maxwell's equations impose at the surface. A reflected and a transmitted wave are needed too, and the conditions fix their amplitudes completely. The formulas that result bear the name of Augustin Fresnel, who found them from an elastic theory of light, decades before Maxwell's equations existed.

## Setting and sign conventions

Medium 1 fills $z < 0$ and medium 2 fills $z > 0$. Both are uniform, isotropic, linear, lossless and non-magnetic ($\mu = \mu_0$), with refractive indices $n_1$ and $n_2$. The surface is flat, sharp and carries no free charge or current. A [plane wave](plane-waves.md) arrives from medium 1 at the angle $\theta_1$ from the normal. The plane that contains its wave vector and the normal is the **plane of incidence**; let it be the $xz$ plane.

Any polarization is a sum of two cases, which do not mix because of the mirror symmetry of the setting in the $xz$ plane:

- **s polarization:** $\vec E$ perpendicular to the plane of incidence, along $y$;
- **p polarization:** $\vec E$ in the plane of incidence, so $\vec H$ is along $y$.

Let $E_\text{i}$, $E_\text{r}$, $E_\text{t}$ be the complex amplitudes of the incident, reflected and transmitted waves, in $\mathrm{V/m}$. The amplitude coefficients are the pure numbers $r = E_\text{r}/E_\text{i}$ and $t = E_\text{t}/E_\text{i}$. Signs need a convention. For s, $E > 0$ means along $+y$ in all three waves. For p, $E > 0$ means that $\vec H$ is along $+y$ in all three. Books that choose otherwise have $r_p$ with the opposite sign.

## Directions: matching the phases

The three waves vary as $e^{i(\vec k\cdot\vec r - \omega t)}$. The conditions must hold at every $x$ and every $t$ on the surface $z = 0$, so the exponentials must agree there: all three have the same $\omega$ and the same $k_x$. With $k_0 = \omega/c$ and $k = nk_0$ in each medium, $k_x = n_1k_0\sin\theta$ for the incident and reflected waves, so they make the same angle $\theta_1$ with the normal, and

$$
n_1\sin\theta_1 = n_2\sin\theta_2
$$

These are the laws of [reflection and refraction](../../optics/geometrical-optics/reflection-and-refraction.md). The normal components are $k_z = \pm n_1k_0\cos\theta_1$ and $n_2k_0\cos\theta_2$, with the minus sign for the reflected wave.

## Amplitudes: matching the fields

By the [boundary conditions](../fields-in-matter/boundary-conditions-at-interfaces.md) the tangential components of $\vec E$ and $\vec H$ are continuous.

**s polarization.** $\vec E$ is entirely tangential:

$$
E_\text{i} + E_\text{r} = E_\text{t}
$$

From $\vec k\times\vec E = \omega\mu_0\vec H$ with $\vec E = E\,\uJ$, the tangential magnetic component is $H_x = -k_zE/\omega\mu_0$. The reflected wave has the opposite $k_z$, so continuity of $H_x$ gives, after cancelling $k_0/\omega\mu_0$,

$$
n_1\cos\theta_1\,(E_\text{i} - E_\text{r}) = n_2\cos\theta_2\,E_\text{t}
$$

Divide both equations by $E_\text{i}$: $1 + r = t$ and $n_1\cos\theta_1(1 - r) = n_2\cos\theta_2\,t$. Eliminating $t$ and solving,

$$
r_s = \frac{n_1\cos\theta_1 - n_2\cos\theta_2}{n_1\cos\theta_1 + n_2\cos\theta_2},\qquad t_s = \frac{2n_1\cos\theta_1}{n_1\cos\theta_1 + n_2\cos\theta_2}
$$

**p polarization.** Now $\vec H$ is tangential, with size $H = nE/\mu_0c$ in each wave. Its continuity gives

$$
n_1(E_\text{i} + E_\text{r}) = n_2E_\text{t}
$$

The tangential part of $\vec E$ has size $E\cos\theta$. With $\vec H$ the same way in the incident and reflected waves and $k_z$ reversed, it has opposite signs in the two:

$$
\cos\theta_1\,(E_\text{i} - E_\text{r}) = \cos\theta_2\,E_\text{t}
$$

So $n_1(1 + r) = n_2t$ and $\cos\theta_1(1 - r) = \cos\theta_2\,t$, and

$$
r_p = \frac{n_2\cos\theta_1 - n_1\cos\theta_2}{n_2\cos\theta_1 + n_1\cos\theta_2},\qquad t_p = \frac{2n_1\cos\theta_1}{n_2\cos\theta_1 + n_1\cos\theta_2}
$$

These four results are the **Fresnel equations**.

## Power: reflectance and transmittance

What a detector measures is power. A wave of amplitude $E$ in a medium of index $n$ has intensity $\tfrac12n\varepsilon_0c|E|^2$. A beam that covers an area $A$ of the surface has cross-section $A\cos\theta$. The fractions of power reflected and transmitted are therefore

$$
R = |r|^2,\qquad T = \frac{n_2\cos\theta_2}{n_1\cos\theta_1}\,|t|^2
$$

for real $\theta_2$. Energy conservation can be checked at once. For s, multiply the two matching equations together: $n_1\cos\theta_1(1 + r)(1 - r) = n_2\cos\theta_2\,t^2$. For p the product is $n_1\cos\theta_1(1 - r^2) = n_2\cos\theta_2\,t^2$ again. In both cases $1 - R = T$.

At **normal incidence** the difference between s and p loses its meaning, and both give

$$
R = \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^2
$$

although $r_s = -r_p$. The two signs describe the same physical fact. If $n_2 > n_1$ the electric field of the reflected wave is reversed. For p our convention keeps $\vec H$ fixed instead, so a reversed $\vec E$ counts as positive.

![Left: the three waves and their angles, with the two directions of the electric field, s (dots, out of the page) and p (short double arrows). Right: reflectance against angle of incidence for air to glass with index 1.50 (thick) and glass to air (thin). In both cases p (dashed) falls to zero at a Brewster angle, while s (solid) only grows. From glass to air both reach 1 at the critical angle of 41.8 degrees and stay there](../../../figures/electromagnetism/electromagnetic-waves/fresnel-reflectance.svg)

## Brewster's angle

$R_s$ never vanishes for $n_1 \ne n_2$, but $R_p$ does. Setting $r_p = 0$ gives $n_2\cos\theta_1 = n_1\cos\theta_2$. Multiply the left side by $n_1\sin\theta_1$ and the right side by the equal quantity $n_2\sin\theta_2$: then $\sin\theta_1\cos\theta_1 = \sin\theta_2\cos\theta_2$, or $\sin2\theta_1 = \sin2\theta_2$. Since the angles differ, $2\theta_1 + 2\theta_2 = 180^\circ$: the refracted ray is at right angles to the reflected one. Then $\sin\theta_2 = \cos\theta_1$, and Snell's law gives

$$
\tan\theta_\text{B} = \frac{n_2}{n_1}
$$

There is a physical picture, for light that arrives from vacuum or air. The reflected wave is produced by the electrons of medium 2, which oscillate along the electric field there. At $\theta_\text{B}$, for p polarization, that direction coincides with the direction in which the reflected ray would leave, and an oscillating charge does not radiate along its own line of motion.

## Total internal reflection

If $n_1 > n_2$ and $\theta_1$ exceeds the **critical angle** $\theta_\text{c} = \arcsin(n_2/n_1)$, Snell's law asks for $\sin\theta_2 > 1$. The derivation still works, with a complex $\cos\theta_2$. Take

$$
\cos\theta_2 = i\beta,\qquad \beta = \sqrt{\left(\frac{n_1\sin\theta_1}{n_2}\right)^2 - 1}
$$

where the sign is chosen so that the field $e^{in_2k_0z\cos\theta_2} = e^{-n_2k_0\beta z}$ decays into medium 2 rather than growing. Then $r_s = (a - ib)/(a + ib)$ with real $a = n_1\cos\theta_1$ and $b = n_2\beta$. Numerator and denominator have the same modulus, so $R_s = 1$, and the same holds for $r_p$. All the power returns, with phases that differ between s and p.

Beyond the surface there is still an **evanescent wave**, whose amplitude falls by $1/e$ over the depth

$$
d = \frac{1}{n_2k_0\beta} = \frac{\lambda_0}{2\pi\sqrt{n_1^2\sin^2\theta_1 - n_2^2}}
$$

with $\lambda_0$ the wavelength in vacuum. On average it carries no energy away from the surface, since the tangential parts of $\vec E$ and $\vec H$ are a quarter period out of step.

## Worked examples

**A window pane.** From air to glass with $n = 1.50$ at normal incidence, $r_s = -0.20$ and $R = 0.040$. The second face, glass to air, reflects the same fraction. Adding the intensities of all the bounces between the faces (right for a thick pane and ordinary light, whose phases average out), the pane reflects $2R/(1 + R) = 7.7\%$ and transmits $92.3\%$.

**Air to glass at $45^\circ$.** Snell's law gives $\theta_2 = 28.1^\circ$. Then $r_s = -0.303$ and $r_p = +0.092$, so $R_s = 9.2\%$ and $R_p = 0.85\%$. Unpolarized light reflects the mean, $5.0\%$, and the reflected beam is mostly s-polarized.

**At Brewster's angle.** $\theta_\text{B} = \arctan1.50 = 56.3^\circ$. Here $R_p = 0$ and $R_s = 14.8\%$: the reflected light is completely polarized, but most of the s light goes through. For water with $n = 1.33$ the angle is $53.1^\circ$. Polarizing sunglasses use this to dim the glare from lakes and roads.

**A $45^\circ$ glass prism.** Inside glass at $45^\circ$, beyond $\theta_\text{c} = 41.8^\circ$, $R = 1$ for both polarizations, better than an ordinary metal mirror. For $\lambda_0 = 500\unit{nm}$ the evanescent field has depth $d = 225\unit{nm}$. A second prism brought within such a distance picks up some of the light.

## Checks and limiting cases

- **Equal indices.** $n_1 = n_2$ gives $r = 0$, $t = 1$: no surface, no reflection.
- **Grazing incidence.** As $\theta_1 \to 90^\circ$, $\cos\theta_1 \to 0$ and $r_s, r_p \to -1$. Every smooth dielectric surface becomes a mirror; at $85^\circ$ glass already reflects $73\%$ of s and $49\%$ of p.
- **At the critical angle** $\cos\theta_2 = 0$, so $r_s = r_p = 1$, joining smoothly to $R = 1$ beyond it.

## Common mistakes and limits

- **Writing $T = |t|^2$.** The factor $n_2\cos\theta_2/n_1\cos\theta_1$ is needed. Going from glass to air at $30^\circ$, $t_s = 1.33$, yet $T_s = 89\%$.
- **Thinking that Brewster's angle and the critical angle are related effects.** The first exists on both sides of the surface and concerns only p; the second exists only from the denser side and concerns both.
- **Applying the formulas to a thin film directly.** Waves from the two faces then interfere, and amplitudes must be added.
- **Forgetting the assumptions.** Magnetic media need $\mu$ in the formulas. Rough surfaces scatter. A gradual transition over a distance comparable to $\lambda$ reflects less.
- **Metals.** An absorbing medium 2 has a complex index, $\tilde n = n + i\kappa$. The expressions for $r$ remain valid with it, and at normal incidence from vacuum $R = [(n - 1)^2 + \kappa^2]/[(n + 1)^2 + \kappa^2]$, close to 1 when $\kappa$ is large.

## Connections

The page puts together [plane waves](plane-waves.md), their [polarization](wave-polarization.md) and the [boundary conditions](../fields-in-matter/boundary-conditions-at-interfaces.md). The mechanical counterpart is a wave at the join of two strings. The practical use of Brewster's angle is discussed in [polarization of light](../../optics/wave-optics/polarization-of-light.md). Adding the reflections from two surfaces leads to *thin-film interference* and to the *Fabry-Perot interferometer*, and total internal reflection guides light in *optical fibers*.
