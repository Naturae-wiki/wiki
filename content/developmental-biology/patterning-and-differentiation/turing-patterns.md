---
id: developmental-biology/patterning-and-differentiation/turing-patterns
title: "Turing patterns"
summary: "How two diffusing substances can turn a uniform state into spots or stripes: the instability condition and examples in animals."
prerequisites: [developmental-biology/patterning-and-differentiation/morphogen-gradients, differential-equations/ordinary-differential-equations/linear-systems-of-odes]
tags: [developmental-biology, turing-pattern, reaction-diffusion, activator-inhibitor, self-organisation, instability]
aliases: [strutture di Turing, instabilità di Turing, sistemi di reazione-diffusione]
references:
  - title: "Studies of Turing pattern formation in zebrafish skin"
    author: "S. Kondo, M. Watanabe, S. Miyazawa"
    url: "https://doi.org/10.1098/rsta.2020.0274"
    license: "CC-BY-4.0"
    note: "Turing 1952 and later history, angelfish, zebrafish regeneration and laser experiments, pigment-cell interactions through protrusions, mouse digits, hybrid salmonids, limits of the model."
  - title: "Morphogenesis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Morphogenesis"
    license: "CC-BY-SA-4.0"
    note: "Turing's 1952 paper on the chemical basis of morphogenesis, with one signal that activates and one that inhibits growth."
  - title: "The fin-to-limb transition as the re-organization of a Turing pattern"
    author: "K. Onimaru, L. Marcon, M. Musy, M. Tanaka, J. Sharpe"
    url: "https://doi.org/10.1038/ncomms11582"
    license: "CC-BY-4.0"
    note: "Digits of the mouse as a Turing pattern of Sox9; distal Hox genes and Fgf signalling modulate it, and Fgf influences the local wavelength."
  - title: "Morphogene adsorption as a Turing instability regulator: Theoretical analysis and possible applications in multicellular embryonic systems"
    author: "A. M. Nesterenko, M. B. Kuznetsov, D. D. Korotkova, A. G. Zaraisky"
    url: "https://doi.org/10.1371/journal.pone.0171212"
    license: "CC-BY-4.0"
    note: "Morphogens of similar size diffuse at similar speeds; binding to the matrix can supply the difference needed for the instability."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Diffusion makes things uniform: a drop of ink spreads until no trace of the drop is left. In 1952 Alan Turing showed that diffusion can also do the opposite. If two substances react with each other and spread at different speeds, a uniform mixture can become unstable and break up by itself into regular spots or stripes. No source marks the places in advance. This is what separates a **Turing pattern** from a [morphogen gradient](morphogen-gradients.md), where the source already tells one end from the other.

## The idea: local activation, long-range inhibition

Imagine an **activator** that promotes its own production and also that of an **inhibitor**, which slows the activator down. The inhibitor spreads much farther than the activator. Now let the activator rise slightly at one point, by chance.

1. It makes more of itself there, so the bump grows.
2. It also makes more inhibitor, but most of this leaks away to the sides.
3. At the centre, activation wins. In the surroundings, inhibitor arrives without activator, and the activator is suppressed.
4. Far enough away the inhibitor has faded, and another bump can grow.

The result is a set of peaks at roughly regular distances. A picture often used is that of a dry forest with fires (activator) and firefighters (inhibitor) who travel faster than the flames: each fire burns a patch and is stopped by a wetted ring around it.

## The equations

Let $u(x,t)$ and $v(x,t)$ be the concentrations of two substances in a tissue. Each reacts and diffuses:

$$
\frac{\partial u}{\partial t} = f(u,v) + D_u\frac{\partial^2 u}{\partial x^2},
\qquad
\frac{\partial v}{\partial t} = g(u,v) + D_v\frac{\partial^2 v}{\partial x^2}.
$$

Suppose there is a uniform steady state $(u_0,v_0)$, with $f = g = 0$. Add a small disturbance and keep only first-order terms. The reactions enter through four slopes at the steady state, $f_u = \partial f/\partial u$ and so on. A disturbance of wavelength $\ell$ has the shape $\cos kx$ with $k = 2\pi/\ell$, and its second derivative is $-k^2$ times itself. The amplitudes $(U,V)$ then obey a [linear system of ODEs](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md):

$$
\frac{\dd}{\dd t}\begin{pmatrix}U\\V\end{pmatrix} =
\begin{pmatrix} f_u - D_uk^2 & f_v\\ g_u & g_v - D_vk^2\end{pmatrix}
\begin{pmatrix}U\\V\end{pmatrix}.
$$

A two-by-two system decays to zero exactly when the trace of its matrix is negative and its determinant positive.

## The instability condition

**Without diffusion the state must be stable.** With $k = 0$:

$$
f_u + g_v < 0, \qquad \Delta = f_ug_v - f_vg_u > 0 .
$$

**With diffusion it must be unstable for some $k$.** Diffusion only lowers the trace, so the determinant has to become negative. Put $q = k^2$:

$$
h(q) = D_uD_v\,q^2 - (D_vf_u + D_ug_v)\,q + \Delta .
$$

This is a parabola that opens upwards and starts at $\Delta > 0$. It can go below zero at a positive $q$ only if the middle bracket is positive. Its minimum lies at $q_\text{m} = (D_vf_u + D_ug_v)/(2D_uD_v)$, and there $h = \Delta - (D_vf_u + D_ug_v)^2/(4D_uD_v)$. This is negative when

$$
D_vf_u + D_ug_v > 2\sqrt{D_uD_v\,\Delta} .
$$

**What it demands.** Since $f_u + g_v < 0$, the bracket cannot be positive if $D_u = D_v$: *equal diffusion gives no Turing pattern with two substances*. One slope must be positive, say $f_u > 0$ (the activator), and the other negative, $g_v < 0$. Then $f_u < |g_v|$, while the bracket needs $D_vf_u > D_u|g_v|$. Together they give $D_v > D_u$: the inhibitor must spread faster.

## Worked example

Take a model of the type introduced by Gierer and Meinhardt, with time measured in lifetimes of the inhibitor and concentrations in suitable units:

$$
f = \frac{u^2}{v} - bu, \qquad g = u^2 - v .
$$

The activator increases its own production, the inhibitor divides it, and $b$ is the decay rate of the activator relative to that of the inhibitor.

1. **Steady state.** $g = 0$ gives $v_0 = u_0^2$; then $f = 0$ gives $1 = bu_0$. So $u_0 = 1/b$ and $v_0 = 1/b^2$.
2. **Slopes.** $f_u = 2u_0/v_0 - b = b$, $f_v = -u_0^2/v_0^2 = -b^2$, $g_u = 2u_0 = 2/b$, $g_v = -1$.
3. **Stable without diffusion.** The trace $b - 1$ is negative if $b < 1$, and $\Delta = -b + 2b = b > 0$.
4. **Unstable with diffusion.** With $d = D_v/D_u$ the condition is $db - 1 > 2\sqrt{db}$. Setting $y = \sqrt{db}$, this is $y^2 - 2y - 1 > 0$, so $y > 1 + \sqrt2$ and

$$
d > \frac{(1+\sqrt2)^2}{b} = \frac{5.83}{b} .
$$

For $b = 0.5$ the inhibitor must diffuse at least $11.7$ times faster than the activator.

**Numbers with units.** Choose, for illustration, an inhibitor lifetime of $1000\unit{s}$, $D_u = 0.1\unit{\mu m^2/s}$ and $D_v = 2\unit{\mu m^2/s}$, so $d = 20$. The unit of length is $\sqrt{0.1\times1000} = 10\unit{\mu m}$. In these units $h(q) = 20q^2 - 9q + 0.5$, which is negative between $q = 0.065$ and $q = 0.385$. Since $\ell = 2\pi/\sqrt q$, waves between about $101$ and $247\unit{\mu m}$ grow. The eigenvalues show that the fastest has $\ell = 153\unit{\mu m}$ and grows by a factor $e$ in about $2.6$ hours.

**Check by simulation.** Starting from random noise of 1 per cent on a strip of $400\unit{\mu m}$, the full equations settle into peaks $160\unit{\mu m}$ apart, close to the prediction. The strip holds a whole number of half-waves, so the spacing adjusts to fit: usually five, and six from some other random starts.

![Left, computed growth rate of a disturbance against its wavelength for three ratios of the diffusion coefficients. At ratio 9 every wave decays; at 11.7 the curve just touches zero; at 20 waves between about 100 and 250 micrometres grow, fastest at the dot, 153. Right, a simulation at ratio 20: small noise (dotted) becomes a wave after 16 hours (dashed) and regular peaks after 100 hours (solid), about 160 micrometres apart](../../../figures/developmental-biology/patterning-and-differentiation/turing-growth-rate-and-pattern.svg)

## What the theory predicts

- **The spacing is built in.** It depends on diffusion coefficients and reaction rates, not on the size of the tissue. In the same model a strip of $800\unit{\mu m}$ carries 4.5 to 5.5 waves, depending on the initial noise, instead of 2.5 or 3. A larger animal should therefore have *more* stripes, not wider ones, unless the rates change.
- **The pattern repairs itself.** If part of it is erased, the rest fills the gap with the normal spacing, not necessarily in the old arrangement.
- **Phase and direction are free.** Chance or the edges decide where the peaks fall. A gradient can align stripes, so the two mechanisms can work together.
- **Spots, stripes and mazes are relatives.** In two dimensions a small change of parameters can turn one into another.

The linear analysis tells which waves *start*. What they become, spots or stripes, depends on the nonlinear terms.

## Examples in animals

**Fish skin.** Observations of the emperor angelfish, whose stripes rearrange as it lives, first drew the attention of experimental biologists. In the zebrafish (*Danio rerio*) the pattern was tested directly. When pigment cells were destroyed and allowed to return, stripes of the usual spacing came back, but in the tail fin their directions were disordered. When a laser erased part of the stripes, the neighbouring ones slid into the gap, as in simulations.

The mechanism, however, is not two diffusing molecules. The players are pigment *cells*. Black and yellow ones harm each other at short range, while black cells need yellow ones at a distance to survive. The signals travel along cell protrusions, short and long, rather than by diffusion. What survives of the theory is its logic: opposite effects at short and long range.

**Digits.** Experiments on mice indicate that a Turing-type mechanism spaces the digits of the paw, with other signals, such as the growth factor Fgf, adjusting the wavelength from place to place.

**A prediction about hybrids.** In simulations, parameters halfway between white spots on dark and dark spots on white give a maze. Hybrids of a white-spotted charr and a dark-spotted salmon do have maze-like skin.

## Common mistakes and limits

- **"It looks like a Turing pattern, so it is one."** Different mechanisms make similar stripes. The first stripes of genes in the fly embryo were once proposed as an example, but they are built from combinations of gradients. Tests need a disturbance: erase, enlarge, change a rate.
- **"The inhibitor must always diffuse faster."** This holds for two substances. With three or more, including some that do not move, patterns are possible with other ratios.
- **"The activator makes the pattern alone."** Without inhibition that reaches farther, self-activation spreads everywhere or dies out.
- **Matching a picture proves little.** Models with different reactions give the same patterns, so the molecules must be found by experiment.
- **The large ratio is a real difficulty.** Proteins of similar size diffuse at similar speeds in water. Binding to cells and matrix, or signalling by contact, can create the difference.

## Connections

This page adds a second reacting substance to the equation of [morphogen gradients](morphogen-gradients.md) and decides stability with the eigenvalues of [linear systems of ODEs](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md). *Segmentation in Drosophila* shows the contrasting strategy, stripes placed one by one by earlier signals. *Limb development* returns to the digits, and *Morphogenesis* explains how cells turn a chemical pattern into shape.
