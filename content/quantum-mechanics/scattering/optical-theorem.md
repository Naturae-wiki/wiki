---
id: quantum-mechanics/scattering/optical-theorem
title: Optical theorem
summary: Relation between the total cross section and the imaginary part of the forward scattering amplitude, from unitarity.
prerequisites:
  - quantum-mechanics/scattering/s-matrix
tags: [quantum-mechanics, scattering, optical-theorem, unitarity, cross-section]
aliases: [teorema ottico]
references:
  - title: Optical theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Optical_theorem
    license: CC-BY-SA-4.0
    note: Checked in words the statement, its validity for elastic plus inelastic scattering, the 1871 origin in optics, the 1939 quantum version and the 1955 origin of the name.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Whatever a target scatters or absorbs must be missing from the beam. The optical theorem turns this remark into an exact formula. It says that the total cross section, which counts all the particles removed from the beam in any way, can be read from the scattering amplitude in one single direction: straight ahead.

## The idea in words

Behind a target there is a shadow. In wave language a shadow is destructive interference: the target sends a wave forward that partly cancels the incident one. The amount removed from the beam is therefore fixed by the wave scattered at zero angle, and by its phase relative to the incident wave.

The scattered wave is small, but its interference with the large incident wave is of first order in the amplitude. The number of scattered particles is of second order, the square of the amplitude. Conservation of probability demands that the two be equal. This links a quantity linear in the forward amplitude to a sum of squares over all angles.

The relation was found for light in 1871, by Wolfgang Sellmeier and by Lord Rayleigh independently. Its quantum version appeared in 1939 in a paper by Niels Bohr, Rudolf Peierls and George Placzek. The present name was first printed in 1955.

## Precise statement

A particle of mass $\mu$ and wave number $k$ hits a localized target. Far away the elastic part of the wave is $e^{\mathrm ikz}+f(\theta)\,e^{\mathrm ikr}/r$, where $f$ is the scattering amplitude, a length, as defined on the page [Scattering cross section](scattering-cross-section.md). Then

$$
\sigma_\text{tot}=\frac{4\pi}{k}\,\mathrm{Im}\,f(0)
$$

Here $f(0)$ is the elastic amplitude at $\theta=0$. The **total cross section** $\sigma_\text{tot}=\sigma_\text{el}+\sigma_\text{abs}$ is the sum of the elastic one, $\sigma_\text{el}=\int|f|^2\,\dd\Omega$, and of the cross section $\sigma_\text{abs}$ for every process that removes the particle from the elastic channel: capture, excitation of the target, production of other particles.

## Derivation from unitarity

For a central potential, use the partial waves. The [scattering matrix](s-matrix.md) has the elements $S_\ell$, and $f_\ell=(S_\ell-1)/2\mathrm ik$. The amplitude is $f(\theta)=\sum_\ell(2\ell+1)f_\ell P_\ell(\cos\theta)$, with $P_\ell$ the Legendre polynomials. Because $P_\ell(1)=1$,

$$
\mathrm{Im}\,f(0)=\sum_\ell(2\ell+1)\,\mathrm{Im}\,\frac{S_\ell-1}{2\mathrm ik}=\sum_\ell(2\ell+1)\,\frac{1-\mathrm{Re}\,S_\ell}{2k}
$$

The last step uses $\mathrm{Im}(w/\mathrm i)=-\mathrm{Re}\,w$. On the other hand, the total cross section of the wave $\ell$ is $\sigma_\ell=2\pi(2\ell+1)(1-\mathrm{Re}\,S_\ell)/k^2$, elastic plus absorption. Comparing the two expressions term by term gives $\sigma_\text{tot}=(4\pi/k)\,\mathrm{Im}\,f(0)$.

In the purely elastic case $|S_\ell|=1$ and $f_\ell=e^{\mathrm i\delta_\ell}\sin\delta_\ell/k$, with $\delta_\ell$ the phase shift. Then $\mathrm{Im}\,f_\ell=\sin^2\delta_\ell/k=k|f_\ell|^2$. This is unitarity written for the amplitude.

## Derivation from the flux

The second derivation needs no symmetry and shows the interference at work. Surround the target with a large sphere of radius $r$. The probability current is $\vec j=(\hbar/\mu)\,\mathrm{Im}(\psi^*\nabla\psi)$. In a stationary state the net flux through the sphere is minus the absorption rate, $-v\sigma_\text{abs}$, where $v=\hbar k/\mu$ is the speed and the beam has unit density.

The flux has three parts. The incident wave alone gives zero, since what enters the sphere leaves it. The scattered wave alone gives $+v\sigma_\text{el}$. The products of the two waves give an interference flux $\Phi$. So $v\sigma_\text{el}+\Phi=-v\sigma_\text{abs}$, that is

$$
\Phi=-v\,\sigma_\text{tot}
$$

To calculate $\Phi$, let $c=\cos\theta$. To leading order at large $r$, the radial derivative of $e^{\mathrm ikrc}$ brings a factor $\mathrm ikc$, and that of $e^{\mathrm ikr}/r$ a factor $\mathrm ik$. The mixed terms of the radial current add up to

$$
j_r=\frac{v}{r}\,(1+c)\,\mathrm{Re}\left[f\,e^{\mathrm ikr(1-c)}\right]
$$

If $f$ depends on the azimuth, replace it by its azimuthal average. Integrating over the sphere,

$$
\Phi=2\pi rv\;\mathrm{Re}\int_{-1}^{1}(1+c)\,f\,e^{\mathrm ikr(1-c)}\,\dd c
$$

Integrate by parts, integrating the exponential. The boundary term is $\mathrm i\,(1+c)f\,e^{\mathrm ikr(1-c)}/kr$ evaluated between $c=-1$ and $c=1$; the remaining integral is smaller by another factor $1/r$. The backward end does not contribute, because $1+c=0$ there. The forward end gives $2\mathrm if(0)/kr$. Hence

$$
\Phi=2\pi rv\;\mathrm{Re}\,\frac{2\mathrm i f(0)}{kr}=-\frac{4\pi v}{k}\,\mathrm{Im}\,f(0)
$$

The radius cancels, and $\Phi=-v\sigma_\text{tot}$ is the theorem. The calculation confirms that the loss takes place in the forward direction only.

## Worked example: an impenetrable sphere

Neutrons with $k=0.60\unit{fm^{-1}}$ meet a hard sphere of radius $R=5.0\unit{fm}$, so $kR=3$. This is the example of the page [Partial wave expansion](partial-wave-expansion.md), where adding the squares gave $\sigma=2.20\unit{b}$. Now add the amplitudes in the forward direction, with $f_\ell=(\mathrm i/k)\,j_\ell(kR)/h_\ell(kR)$, where $j_\ell$ and $h_\ell$ are the spherical Bessel and outgoing Hankel functions. In units of $R$, the partial sums up to $\ell=0,1,2,3$ are

$$
0.05+0.01\,\mathrm i,\quad 0.22+0.97\,\mathrm i,\quad-0.61+1.90\,\mathrm i,\quad-1.25+2.09\,\mathrm i
$$

and the series converges to $f(0)=(-1.458+2.104\,\mathrm i)R=(-7.29+10.52\,\mathrm i)\unit{fm}$. The theorem gives

$$
\sigma_\text{tot}=\frac{4\pi\times10.52\unit{fm}}{0.60\unit{fm^{-1}}}=220\unit{fm^2}=2.20\unit{b}
$$

which is the same number.

![Left: the forward amplitude of a hard sphere with kR = 3 as a chain of contributions from each ℓ in the complex plane; the height of its end is kσ/4π. Right: total cross section from the theorem, as a line, and from the integral of |f|² over all angles, as dots; they coincide and approach 2 in units of πR²](../../../figures/quantum-mechanics/scattering/optical-theorem-hard-sphere.svg)

**A bound on the forward peak.** Since $|f(0)|\ge\mathrm{Im}\,f(0)$,

$$
\frac{\dd\sigma}{\dd\Omega}(0)\ge\left(\frac{k\sigma_\text{tot}}{4\pi}\right)^2
$$

In the example the bound is $111\unit{fm^2/sr}$ and the actual value is $|f(0)|^2=164\unit{fm^2/sr}$. If $\sigma_\text{tot}$ stays roughly constant while $k$ grows, the forward intensity must grow at least as $k^2$. A narrow forward peak at high energy is thus unavoidable.

## Worked example: a black disc

Suppose that a target absorbs completely every partial wave with $\ell<kR$, and leaves the others unchanged, with $kR\gg1$. Then $S_\ell=0$ for $\ell<kR$, and $f_\ell=\mathrm i/2k$. The sum of $2\ell+1$ up to $kR$ is approximately $(kR)^2$, so $f(0)=\mathrm ikR^2/2$ and

$$
\sigma_\text{tot}=\frac{4\pi}{k}\cdot\frac{kR^2}{2}=2\pi R^2
$$

The absorbed part is $\pi R^2$, the geometrical area. The other $\pi R^2$ is elastic. An object that only absorbs must also scatter: this is the diffracted wave that forms the shadow.

## Checks

**Dimensions.** $f/k$ is a length times a length, an area.

**Slow neutrons.** For carbon-12 the amplitude is nearly $f=-b$, with $b=6.65\unit{fm}$. A real amplitude would give no cross section at all. The theorem requires a small imaginary part $k\sigma/4\pi=kb^2$. At a wavelength of $0.18\unit{nm}$, $k=3.5\times10^{-5}\unit{fm^{-1}}$ and $\mathrm{Im}\,f=1.5\times10^{-3}\unit{fm}$, four thousand times smaller than $b$. Absorption, neglected here, would add to it.

**Weak potentials.** The *Born approximation* gives a real $f(0)$ for a real potential, hence apparently $\sigma=0$. There is no contradiction. The cross section is of second order in the potential, and the imaginary part of $f(0)$ first appears in the second Born term.

## Common mistakes

- **Using $\mathrm{Im}\,f(0)$ to find the elastic cross section.** The theorem gives the total. The two agree only when nothing is absorbed or excited.
- **Using $|f(0)|$ in place of $\mathrm{Im}\,f(0)$.** In the example this would overestimate $\sigma$ by a factor $1.22$.
- **Thinking that a detector can sit at $\theta=0$.** The unscattered beam is there. Experiments measure at small angles and extrapolate to zero, which gives $|f(0)|^2$. The real part must then be known separately.
- **Forgetting the convention.** The factor $4\pi/k$ belongs to an amplitude normalized as above. Relativistic amplitudes have other factors.

## Limits and connections

The derivation assumes a target of finite range. For a pure Coulomb potential $f(0)$ and $\sigma_\text{tot}$ are both infinite, and the theorem in this form does not apply. For particles with spin, $f(0)$ is the amplitude in which the spin states are also unchanged.

The formula is one case of a more general consequence of $S^\dagger S=\mathbb 1$, which relates the amplitudes between any two directions. In optics the same relation connects the attenuation of light in a medium to the forward scattering by its molecules. Combined with the analytic properties of $f$ as a function of energy, it leads to dispersion relations of the type described in [Kramers-Kronig relations](../../analysis/complex-analysis/kramers-kronig-relations.md).
