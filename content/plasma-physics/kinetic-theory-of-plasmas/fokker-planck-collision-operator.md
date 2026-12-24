---
id: plasma-physics/kinetic-theory-of-plasmas/fokker-planck-collision-operator
title: Fokker-Planck collision operator
summary: "The kinetic equation describing collisional diffusion and drag in velocity space."
prerequisites: [plasma-physics/kinetic-theory-of-plasmas/plasma-collisions]
tags: [plasma-physics, kinetic-theory, collisions, fokker-planck, diffusion, pitch-angle-scattering]
aliases: [operatore di collisione di Fokker-Planck, equazione di Fokker-Planck per un plasma, operatore di Landau]
references:
  - title: "Energy-momentum-conserving stochastic differential equations and algorithms for nonlinear Landau-Fokker-Planck equation"
    author: "Yichen Fu, Justin R. Angus, Hong Qin, Vasily I. Geyko"
    url: "https://arxiv.org/abs/2410.12079"
    license: "CC-BY-4.0"
    note: "Sections I-II, eqs. 1-3: drag and diffusion form with the factor 1/2, Landau coefficients and tensor, conservation of energy and momentum."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Put a drop of ink in still water and it spreads, because each molecule of dye receives countless small random kicks. Add a gentle current and the drop also drifts. The velocity of a charged particle in a plasma does just this, not in ordinary space but in **velocity space**. Each distant passage of another charge moves the velocity by a tiny step. Many steps produce a systematic slowing down, the *drag*, and a random spreading, the *diffusion*.

The page on [Coulomb collisions](plasma-collisions.md) followed one electron and found these two averages. Here we ask what they do to a whole population: how the distribution function $f(\vec v,t)$ changes. The answer is a term to add to the right side of the [Vlasov equation](vlasov-equation.md),

$$
\frac{\partial f}{\partial t}+\vec v\cdot\nabla f+\frac qm(\vec E+\vec v\times\vec B)\cdot\nabla_vf=C(f),
$$

and the **Fokker-Planck operator** is the form of $C$ that suits a plasma, where weak encounters dominate.

## The operator

Let $\Delta\vec v$ be the change of velocity of a particle in a short time $\Delta t$, long enough to contain many weak encounters but short enough for $\vec v$ to change little. Define the **friction** (or drift) vector and the **diffusion** tensor

$$
A_i=\frac{\langle\Delta v_i\rangle}{\Delta t}\quad(\mathrm{m/s^2}),\qquad D_{ij}=\frac{\langle\Delta v_i\Delta v_j\rangle}{\Delta t}\quad(\mathrm{m^2/s^3}).
$$

Then, summing over repeated indices,

$$
C(f)=-\frac{\partial}{\partial v_i}(A_if)+\frac12\frac{\partial^2}{\partial v_i\partial v_j}(D_{ij}f).
$$

It has the form $-\partial S_i/\partial v_i$, the divergence of a flux in velocity space, so collisions move particles about without creating or destroying any.

## Derivation

Let $W(\vec v,\Delta\vec v)$ be the probability density that a particle of velocity $\vec v$ changes it by $\Delta\vec v$ in the time $\Delta t$. We assume that this probability depends only on the present velocity, not on earlier history. The particles that have velocity $\vec v$ at $t+\Delta t$ had $\vec v-\Delta\vec v$ before:

$$
f(\vec v,t+\Delta t)=\int f(\vec v-\Delta\vec v,t)\,W(\vec v-\Delta\vec v,\Delta\vec v)\,\dd^3\Delta v .
$$

The steps are small, so expand the product $fW$ in its first argument about $\vec v$, up to second order:

$$
fW\Big|_{\vec v-\Delta\vec v}\approx fW-\Delta v_i\frac{\partial(fW)}{\partial v_i}+\frac12\Delta v_i\Delta v_j\frac{\partial^2(fW)}{\partial v_i\partial v_j}.
$$

Integrate over $\Delta\vec v$. Since $\int W\,\dd^3\Delta v=1$, the first term gives $f(\vec v,t)$. In the others the derivatives come out of the integral, leaving the averages $\int\Delta v_iW\,\dd^3\Delta v=\langle\Delta v_i\rangle$ and $\langle\Delta v_i\Delta v_j\rangle$. Move $f(\vec v,t)$ to the left and divide by $\Delta t$: the operator above follows.

**Why stop at second order?** The second-order averages contain $\int\dd b/b=\ln\Lambda$, with $b$ the impact parameter: every distance contributes. In the third and higher orders the integrand falls at least one power of $b$ faster. The logarithm is missing, and these terms are smaller by about $1/\ln\Lambda$, which is $5$ to $10\,\%$ in most plasmas.

## Electrons among fixed ions

Take electrons colliding with infinitely heavy ions at rest. The averages come from the page on Coulomb collisions, with

$$
\nu(v)=\frac{n_iZ^2e^4\ln\Lambda}{4\pi\varepsilon_0^2m^2v^3},\qquad\frac{\dd\langle v_\parallel\rangle}{\dd t}=-\nu v,\qquad\frac{\dd\langle\Delta v_\perp^2\rangle}{\dd t}=2\nu v^2 .
$$

The diffusion is equally shared between the two directions across $\vec v$, and is negligible along it, so

$$
A_i=-\nu v_i,\qquad D_{ij}=\nu\left(v^2\delta_{ij}-v_iv_j\right).
$$

Using $\nu\propto v^{-3}$ and differentiating, $\partial D_{ij}/\partial v_j=-2\nu v_i=2A_i$. Then

$$
C(f)=\frac{\partial}{\partial v_i}\left[-A_if+\frac12\frac{\partial D_{ij}}{\partial v_j}f+\frac12D_{ij}\frac{\partial f}{\partial v_j}\right]=\frac12\frac{\partial}{\partial v_i}\left(D_{ij}\frac{\partial f}{\partial v_j}\right).
$$

The friction has been absorbed. For fixed scatterers the loss of directed motion is nothing but the consequence of diffusion in *direction*. Since $D_{ij}v_j=0$ there is no flux along $\vec v$, and each electron keeps its speed. In spherical coordinates, for $f$ symmetric about an axis and with $\xi=\cos\theta$, this becomes the **Lorentz operator**

$$
C(f)=\frac{\nu(v)}{2}\frac{\partial}{\partial\xi}\left[(1-\xi^2)\frac{\partial f}{\partial\xi}\right],
$$

which is $\nu/2$ times the angular part of the Laplacian: diffusion on the surface of a sphere, or **pitch-angle scattering**.

**Solution.** The Legendre polynomials $P_l(\xi)$ are eigenfunctions of the bracketed operator with eigenvalue $-l(l+1)$. A distribution $\sum_la_lP_l(\xi)$ evolves as

$$
a_l(t)=a_l(0)\,e^{-l(l+1)\nu t/2}.
$$

The isotropic part, $l=0$, does not change. The mean direction, $l=1$, decays as $e^{-\nu t}$, in agreement with the definition of $\nu$. The elongation, $l=2$, decays three times faster, and fine angular detail faster still.

![Left: distribution of the direction of motion of an electron beam scattered by fixed ions, at four times. The beam, at first all at cos θ = 1, spreads and becomes nearly isotropic after a few collision times. Right: average direction and average elongation against time. Lines are the exponentials of the text; circles and crosses are averages over 20 000 random walks on the sphere made of small random steps](../../../figures/plasma-physics/kinetic-theory-of-plasmas/pitch-angle-diffusion.svg)

## Drag, diffusion and equilibrium

If the background particles move, drag and diffusion no longer combine into diffusion of direction alone, and the speed changes too. The simplest case is a heavy particle of mass $M$ in a background of light particles with a Maxwellian distribution at temperature $T$. If it is slow compared with them, the friction is $\vec A=-\nu_s\vec v$, with $\nu_s$ a constant, and the diffusion is isotropic, $D_{ij}=D\,\delta_{ij}$ with constant $D$:

$$
C(f)=\nabla_v\cdot\left(\nu_s\vec vf+\frac D2\nabla_vf\right).
$$

In equilibrium with the background $f$ must be the Maxwellian $f\propto e^{-Mv^2/2k_BT}$, for which $\nabla_vf=-(M\vec v/k_BT)f$. The flux vanishes only if

$$
D=\frac{2\nu_sk_BT}{M}.
$$

This is an **Einstein relation**: drag and diffusion are two effects of the same kicks, and temperature fixes their ratio. Without diffusion, drag would bring every particle to rest. Without drag, diffusion would heat them without end.

Multiplying by $\vec v$ or $v^2$ and integrating by parts gives the decay towards equilibrium. The mean velocity obeys $\dd\langle\vec v\rangle/\dd t=-\nu_s\langle\vec v\rangle$. If the mean velocity is zero, $\frac{\dd}{\dd t}\langle v^2\rangle=-2\nu_s\langle v^2\rangle+3D$, so the temperature $T_h=M\langle v^2\rangle/3k_B$ of the heavy particles relaxes as

$$
\frac{\dd T_h}{\dd t}=-2\nu_s(T_h-T).
$$

## The general form

For any two species $a$ and $b$ the averages over the encounters can be written with the distribution of the partners. The result is the **Landau operator**. With $\vec g=\vec v-\vec v'$ the relative velocity and $q$ the charges,

$$
C_{ab}=\frac{q_a^2q_b^2\ln\Lambda}{8\pi\varepsilon_0^2m_a}\frac{\partial}{\partial v_i}\int U_{ij}\left[\frac{f_b(\vec v')}{m_a}\frac{\partial f_a}{\partial v_j}-\frac{f_a(\vec v)}{m_b}\frac{\partial f_b}{\partial v_j'}\right]\dd^3v',\qquad U_{ij}=\frac{g^2\delta_{ij}-g_ig_j}{g^3}.
$$

We quote it without deriving it, but its main properties can be read off.

- **Fixed ions.** For $f_b=n_i\delta(\vec v')$ and $m_b\to\infty$ the second term vanishes and the first is the Lorentz operator found above.
- **Equilibrium.** For two Maxwellians at the same temperature the bracket is $-f_af_b\,g_j/k_BT$, and $U_{ij}g_j=0$. So $C_{ab}=0$.
- **Conservation.** For collisions within one species, multiply by $m\vec v$ and integrate by parts. The integrand changes sign when $\vec v$ and $\vec v'$ are exchanged, so the total momentum is constant. With $\frac12mv^2$ the exchange produces the factor $g_iU_{ij}=0$, and the energy is constant too.

The operator is nonlinear, since $f_a$ and $f_b$ evolve together, and this is the main difficulty of its use.

## Worked example: a beam crossing a discharge

Electrons of speed $1.0\times10^7\unit{m/s}$ ($284\unit{eV}$) enter a plasma with $n_i=10^{16}\unit{m^{-3}}$, $Z=1$ and $T=3\times10^4\unit{K}$. Consider only the scattering by ions.

- **Collision frequency.** The distance for a $90^\circ$ deflection is $b_0=2.5\times10^{-12}\unit{m}$ and $\ln\Lambda=17.7$, so $\nu=1.4\times10^2\unit{s^{-1}}$ and $1/\nu=7.0\unit{ms}$. A thermal electron of $1.17\times10^6\unit{m/s}$ has $\nu=6.8\times10^4\unit{s^{-1}}$, nearly 500 times more.
- **Spread after one metre.** The crossing takes $t=0.10\unit{\mu s}$, so $\nu t=1.4\times10^{-5}$ and the root-mean-square angle is $\sqrt{2\nu t}=5.3\times10^{-3}\unit{rad}=0.3^\circ$.
- **Isotropy.** The mean direction falls to $1/e$ after $7\unit{ms}$, a path of $70\unit{km}$.

Collisions hardly touch the beam. In the laboratory such a beam is usually broken up much sooner by collective waves. Scattering by the plasma electrons, left out here, has a comparable rate and also slows the beam down.

## Checks

- **Dimensions.** $\partial(A_if)/\partial v_i$ is $f\times\mathrm{(m/s^2)/(m/s)}=f/\mathrm{s}$, and $D_{ij}/v^2$ is $\mathrm{(m^2/s^3)/(m^2/s^2)=s^{-1}}$.
- **Small times.** For a narrow beam $\langle1-\cos\theta\rangle\approx\langle\theta^2\rangle/2$. From $\langle\cos\theta\rangle=e^{-\nu t}$, $\langle\theta^2\rangle\approx2\nu t$, the diffusion rate we started from.
- **Simulation.** At $\nu t=1$ the random walks of the figure reproduce $e^{-1}=0.37$ and $e^{-3}=0.05$ to within about 0.01, the error expected from the finite sample and step.

## Common mistakes and limits

- **Dropping the factor $\frac12$, or absorbing it without saying so.** Some authors define the diffusion tensor as $\langle\Delta v_i\Delta v_j\rangle/2\Delta t$. Check the definition before comparing formulas.
- **Reading $A_i$ as the whole drag.** When $D_{ij}$ depends on velocity, part of the flux comes from its gradient. The Lorentz case shows how large that part can be.
- **Using a constant collision frequency for all speeds.** $\nu\propto v^{-3}$: the fast tail of the distribution relaxes far more slowly than the bulk.
- **Expecting collisions with fixed ions to make a Maxwellian.** They make $f$ isotropic but never change the speeds. Collisions between electrons are needed for that.
- **Applying it when $\ln\Lambda$ is not large,** or in weakly ionised gases, where a collision with a neutral atom can turn the velocity through a large angle in one step.

## Connections

The operator turns the averages of [Coulomb collisions](plasma-collisions.md) into an equation for $f$, and completes the collisionless [Vlasov equation](vlasov-equation.md). Its moments give the friction force between species in the *fluid description of plasmas*, and so the electrical resistivity. Pitch-angle scattering refills the loss cone of *magnetic mirrors*. Because it contains second derivatives in velocity, the operator is most effective on fine structure, and so it finally erases the ripples that *Landau damping* leaves in $f$.
