---
id: extragalactic-astronomy/galaxy-types/surface-brightness-profiles
title: Surface brightness profiles of galaxies
summary: Exponential discs, de Vaucouleurs and Sersic profiles, bulge-disc decomposition and the Freeman law.
prerequisites: [extragalactic-astronomy/galaxy-types/hubble-sequence]
tags: [extragalactic-astronomy, galaxies, photometry, galaxy-structure]
aliases: [profili di brillanza superficiale, legge di Sersic, legge di de Vaucouleurs]
references:
  - title: "Sérsic profile"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/S%C3%A9rsic_profile
    license: CC-BY-SA-4.0
    note: Checked the form of the law, the condition that fixes b, its approximation, the range of n, the cases n = 1 and n = 4, the 1963 date and the cores of bright ellipticals.
  - title: "A closer look at the extended edge-on low-surface brightness galaxies"
    author: Saburova et al. (2024)
    url: https://arxiv.org/abs/2407.17548
    license: CC-BY-4.0
    note: Checked Freeman's 1970 proposal of a universal central surface brightness, the later discovery of low surface brightness discs and the size of giant ones.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A photograph of a galaxy has no sharp edge. The light is strongest in the middle and fades outwards until it sinks into the glow of the night sky, so the question "how big is it?" has no answer until we say how the light fades. The **surface brightness profile** is the graph that says so: the brightness of a small patch of the image against its distance from the centre. Remarkably few shapes are needed to describe most galaxies. Discs fade by the same factor with every step outwards. Ellipticals and many bulges have a sharper peak and a longer tail. Measuring which shape fits, and with what size, turns the eye's impression behind the [Hubble sequence](hubble-sequence.md) into numbers.

## Brightness per patch of sky

The **surface brightness** $I$ is the luminosity that leaves each unit area of the galaxy as projected on the sky, in solar luminosities per square parsec, $L_\odot\,\mathrm{pc^{-2}}$. Observers write it as $\mu$, the [magnitude](../../astrophysics/observational-foundations/magnitudes.md) of the light received from one square arcsecond, in $\mathrm{mag\,arcsec^{-2}}$. Larger $\mu$ means fainter.

The two are tied together without knowing the distance. At distance $d$, in parsecs, one arcsecond spans $d/206\,265$ parsecs, so a square arcsecond collects the luminosity $I\,(d/206\,265)^2$. If the Sun has absolute magnitude $M_\odot$ in the band used, that patch has absolute magnitude $M_\odot-2.5\log_{10}[I(d/206\,265)^2]$. Adding the distance modulus $5\log_{10}(d/10)$ gives

$$
\mu = M_\odot-2.5\log_{10}I+5\log_{10}\frac{206\,265}{10} = M_\odot+21.572-2.5\log_{10}I .
$$

The distance has cancelled: farther away each star is dimmer as $1/d^2$, but a square arcsecond takes in more stars as $d^2$. With $M_\odot = 4.83$ in the visual band, a patch of $1\,L_\odot\,\mathrm{pc^{-2}}$ has $\mu = 26.4$ whether it belongs to a neighbour or to a galaxy a hundred times farther. The cancellation is a property of ordinary geometry. At cosmological distances the redshift $z$ breaks it, and the surface brightness summed over all wavelengths drops as $(1+z)^{-4}$.

To obtain a profile, one subtracts the sky, masks foreground stars, fits ellipses to the lines of equal brightness (*isophotes*) and averages the light along each ellipse. The outer profile depends delicately on the sky level that was subtracted, and the inner one on the blurring by the telescope and the atmosphere, which flattens a sharp peak.

## The exponential disc

For most discs $\mu$ rises almost linearly with radius $R$. A straight line in magnitudes is an exponential in light:

$$
I(R) = I_0\,e^{-R/h},\qquad \mu(R) = \mu_0+\frac{2.5}{\ln10}\frac Rh = \mu_0+1.086\,\frac Rh .
$$

Here $\mu_0$ is the central surface brightness and $h$ the **scale length**, over which the disc fades by a factor $e$, or 1.086 magnitudes. For a disc seen face-on the light inside $R$ is a sum over rings of area $2\pi R'\,\dd R'$. Integrating by parts,

$$
L(<R) = 2\pi I_0\int_0^R R'e^{-R'/h}\,\dd R' = 2\pi I_0h^2\left[1-\left(1+\frac Rh\right)e^{-R/h}\right].
$$

The total is $L = 2\pi I_0h^2$. Half of it lies within $1.678\,h$, and 91 percent within $4h$. If a thin, transparent disc is tilted by an inclination $i$, the same light is squeezed into an area smaller by $\cos i$, so it looks brighter per square arcsecond. The face-on value is $\mu_0^\text{face} = \mu_0^\text{obs}-2.5\log_{10}\cos i$, which is $0.75$ magnitudes fainter for $i = 60^\circ$. Dust weakens this correction, because an opaque disc shows us only its near surface.

## One formula with a variable shape

Ellipticals do not give a straight line against $R$. Gérard de Vaucouleurs found that many of them come close to one against $R^{1/4}$. José Luis Sérsic generalised both cases in 1963 by letting the exponent vary:

$$
I(R) = I_e\exp\left\{-b_n\left[\left(\frac R{R_e}\right)^{1/n}-1\right]\right\}.
$$

The **effective radius** $R_e$ encloses half of the light, $I_e$ is the surface brightness there, and the **Sérsic index** $n$ sets the shape. The number $b_n$ is not free. It is whatever makes $R_e$ the half-light radius. To find it, substitute $x = b_n(R/R_e)^{1/n}$, so that $R = R_e(x/b_n)^n$ and

$$
L(<R) = 2\pi n\,I_eR_e^2\,\frac{e^{b_n}}{b_n^{2n}}\int_0^{x}t^{2n-1}e^{-t}\,\dd t .
$$

When $2n$ is a whole number the integral up to infinity is $(2n-1)!$, and repeated integration by parts gives the fraction of light beyond $x$ as $e^{-x}\sum_{k=0}^{2n-1}x^k/k!$. The half-light condition is therefore

$$
e^{-b_n}\sum_{k=0}^{2n-1}\frac{b_n^k}{k!} = \frac12 .
$$

For $n = 1$ it reads $(1+b)e^{-b} = \frac12$, with solution $b_1 = 1.678$: this is the exponential disc again, with $R_e = 1.678\,h$. For $n = 4$, the **de Vaucouleurs profile**, $b_4 = 7.669$. In general $b_n\approx2n-\frac13$ is good enough for quick estimates when $n\geq1$.

| $n$ | $b_n$ | centre brighter than $R_e$ by | light within $0.1\,R_e$ | light beyond $4\,R_e$ |
|---|---|---|---|---|
| 1 | 1.678 | 1.82 mag | 1.3 % | 0.9 % |
| 2 | 3.672 | 3.99 mag | 3.1 % | 6.5 % |
| 4 | 7.669 | 8.33 mag | 7.2 % | 15.3 % |

A high index means a brighter centre *and* more light far out, at the expense of the region in between. The third column is $1.086\,b_n$, which is what the formula gives for $\mu(R_e)-\mu(0)$.

![Left: Sérsic profiles with indices 1, 2 and 4 that agree at the half-light radius; brightness increases upwards, and the highest index is brighter both in the centre and far out. Here Re is the half-light radius. Right: the worked example, in which a small bulge (dotted) dominates inside about 1.5 kpc and an exponential disc (dashed) outside; their sum is the solid curve.](../../../figures/extragalactic-astronomy/galaxy-types/surface-brightness-profiles.svg)

Most galaxies are fitted with $n$ between $0.5$ and $10$. Discs lie near 1, ordinary ellipticals near 4, and the index tends to grow with luminosity. The law is a description, not a consequence of a simple theory, and it fails in known ways: the brightest ellipticals often have a core fainter than the inward continuation of their profile.

## Separating bulge and disc

A spiral usually shows a steep peak on top of a straight line. Since light adds, one fits $I = I_\text{bulge}+I_\text{disc}$, often on the whole two-dimensional image, with the model blurred in the same way as the data. The main result is the **bulge-to-total ratio** $B/T$, which on average falls from early to late spirals.

**Example.** Take an invented face-on galaxy, observed in the visual band. The disc has $\mu_0 = 21.0$ and $h = 4.0\,\mathrm{kpc}$; the bulge has $n = 4$, $R_e = 1.0\,\mathrm{kpc}$ and $\mu_e = 20.5$.

1. *Convert.* $I_0 = 10^{0.4(4.83+21.572-21.0)} = 145\,L_\odot\,\mathrm{pc^{-2}}$, and likewise $I_e = 230\,L_\odot\,\mathrm{pc^{-2}}$.
2. *Disc.* $L_\text{d} = 2\pi\times144.8\times4000^2 = 1.46\times10^{10}\,L_\odot$.
3. *Bulge.* The Sérsic total for $n = 4$ is $8\pi\,(7!)\,e^{7.669}/7.669^8 = 22.7$ times $I_eR_e^2$, so $L_\text{b} = 22.7\times229.5\times1000^2 = 5.2\times10^9\,L_\odot$.
4. *Ratio.* $B/T = 5.2/(5.2+14.6) = 0.26$, and the galaxy has $M_V = 4.83-2.5\log_{10}(1.98\times10^{10}) = -20.9$.
5. *Who wins where?* At $1\,\mathrm{kpc}$ the bulge gives $230$ and the disc $145\,e^{-0.25} = 113\,L_\odot\,\mathrm{pc^{-2}}$. At $4\,\mathrm{kpc}$ they give $9.6$ and $53$. The curves cross near $1.5\,\mathrm{kpc}$.

**A check on the model.** An $R^{1/4}$ tail falls more slowly than any exponential, so the bulge must overtake the disc again far out. Here that happens near $50\,\mathrm{kpc}$, where both are fainter than $34\,\mathrm{mag\,arcsec^{-2}}$ and out of reach. The formula there is an extrapolation, not a measurement. Parameters can also trade against each other in a fit: raising $n$ moves light from the "disc" into the wings of the "bulge", so $B/T$ is a model result with a real uncertainty.

## The Freeman law

In 1970 Kenneth Freeman collected disc photometry and noticed that 28 of his 36 disc galaxies, with very different scale lengths, shared nearly the same face-on central surface brightness, $\mu_0 = 21.65\pm0.30\,\mathrm{mag\,arcsec^{-2}}$ in blue light. If this were exact, $L = 2\pi I_0h^2$ would make the luminosity of a disc depend only on its size.

Much of the regularity comes from how galaxies were chosen. Suppose a catalogue lists objects by their diameter at the isophote $\mu = 25$. An exponential disc reaches it at $R_{25} = h\,(25-\mu_0)/1.086$. With $\mu_0 = 21.65$ this is $3.1\,h$; with $\mu_0 = 24$ it is only $0.92\,h$, and with $\mu_0 > 25$ the disc never appears at all. Faint discs were missed because they hide in the sky. From the 1980s deeper searches found many **low surface brightness galaxies**, with $\mu_0$ fainter than about 22 in blue light, among them giants whose discs reach radii of $130\,\mathrm{kpc}$. Large discs much brighter than Freeman's value would have been easy to see, so their scarcity is real. The Freeman value is best read as an upper limit to the brightness of ordinary large discs, not as a universal constant.

## Common mistakes

- **"A distant galaxy has lower surface brightness."** Its total flux is lower. Apart from redshift and absorption, its surface brightness is not.
- **"$\mu_0$ and $\mu_e$ are the brightness of the whole galaxy."** They refer to one square arcsecond. Total magnitudes need the area as well.
- **Reading $R_e$ as an edge.** Half of the light lies outside it.
- **Taking $n$ as a type label.** An index near 4 suggests an elliptical, but a disc galaxy with a bright bulge fitted by a single Sérsic law also gives a high $n$.
- **Equating light and mass.** The profile maps starlight in one band. Young stars, dust and dark matter all break the proportion.

## Where this leads

The scale length $h$ is the unit in which *spiral galaxies* are measured, and it enters their rotation curves. *Elliptical galaxies* are described by $R_e$ and $\mu_e$, which reappear, together with the spread of stellar velocities, in the *fundamental plane*.
