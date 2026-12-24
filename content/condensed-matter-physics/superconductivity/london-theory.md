---
id: condensed-matter-physics/superconductivity/london-theory
title: London theory
summary: Phenomenological equations explaining the Meissner effect and magnetic field penetration depth in a superconductor.
prerequisites:
  - condensed-matter-physics/superconductivity/superconductivity-phenomenology
tags: [condensed-matter, superconductivity, london-equations, penetration-depth, meissner-effect]
aliases: [teoria di London, equazioni di London, lunghezza di penetrazione di London]
references:
  - title: London equations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/London_equations
    license: CC-BY-SA-4.0
    note: Checked the 1935 origin, the route from the first to the second equation, the contrast with a perfect conductor, the London gauge, and the typical range 50 to 500 nm.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A superconductor pushes a weak magnetic field out of its interior. The [phenomenology page](superconductivity-phenomenology.md) treats this as an observed fact and assumes that $\vec B=0$ right up to the surface. That cannot be exactly true. The field is cancelled by currents, and a current of finite density needs a layer of finite thickness to flow in. In 1935 the brothers Fritz and Heinz London wrote down a relation between the current and the field that explains the expulsion and gives the thickness of the layer. It is not derived from the behaviour of individual electrons. It is a law proposed for the superconducting state, in the way Ohm's law is a law for ordinary metals.

## The idea in words

In a normal metal an electric field drives a current. In a superconductor a current flows without any electric field, so something else must determine it. The Londons proposed that it is the magnetic field: wherever there is a field inside a superconductor, there is a circulating current tied to it, and the current runs in the sense that opposes the field.

Follow the field inwards from the surface. The first layer of current reduces it a little. The next layer meets a smaller field, carries a smaller current, and reduces it a little more. A quantity that decreases at a rate proportional to itself falls exponentially. The distance over which it falls by a factor $e$ is the **penetration depth** $\lambda$, a few tens or hundreds of nanometres. Deep inside there is neither field nor current.

![Left: field against depth, in units of the penetration depth, for a sample cooled in a field. The superconductor, solid, keeps only a surface layer of field; a perfect conductor, dashed, would keep all of it. Right: field across superconducting slabs of half-width d in a parallel field; a slab with d smaller than the penetration depth, dotted, hardly screens at all](../../../figures/condensed-matter-physics/superconductivity/london-field-penetration.svg)

## Precise statement

Suppose that a density $n_s$ of electrons, in $\mathrm{m^{-3}}$, carries current without resistance. Each has charge $-e$ and mass $m_e$. With $\vec v_s$ their common velocity, the **supercurrent density** is $\vec J=-n_se\vec v_s$, in $\mathrm{A/m^2}$. The two **London equations** are

$$
\frac{\partial\vec J}{\partial t}=\frac{n_se^2}{m_e}\vec E,\qquad
\nabla\times\vec J=-\frac{n_se^2}{m_e}\vec B .
$$

Here $\vec E$ is the electric field and $\vec B$ the magnetic field averaged over atomic distances. Combined with Ampère's law, the second equation gives

$$
\nabla^2\vec B=\frac{\vec B}{\lambda^2},\qquad\lambda=\sqrt{\frac{m_e}{\mu_0n_se^2}} ,
$$

where $\mu_0$ is the magnetic constant. The length $\lambda$ is the **London penetration depth**. The equations assume that $n_s$ is the same everywhere in the superconductor, that fields are weak, and that the current at a point depends only on the field at that point.

## Where the equations come from

**First equation.** With no friction, an electron obeys $m_e\,\dd\vec v_s/\dd t=-e\vec E$. For small velocities we may replace $\dd/\dd t$ by $\partial/\partial t$. Multiplying by $-n_se/m_e$ gives the first equation. It describes a perfect conductor: a steady current needs no electric field.

**What it implies for the magnetic field.** Take the [curl](../../geometry/vector-and-tensor-calculus/curl.md) of the first equation and use Faraday's law, $\nabla\times\vec E=-\partial\vec B/\partial t$:

$$
\frac{\partial}{\partial t}\left(\nabla\times\vec J+\frac{n_se^2}{m_e}\vec B\right)=0 .
$$

The bracket keeps for ever the value it had at the start. In a perfect conductor cooled in a field, that value is $n_se^2\vec B/m_e$, not zero, and the field stays inside. This contradicts the Meissner effect.

**Second equation.** The experiment says that the final state does not depend on the history. The Londons therefore postulated that the bracket is not merely constant but zero. This is the new physical content, and it does not follow from the first equation.

**Screening.** For steady currents Ampère's law is $\nabla\times\vec B=\mu_0\vec J$. Take its curl and use the identity $\nabla\times(\nabla\times\vec B)=\nabla(\nabla\cdot\vec B)-\nabla^2\vec B$ with $\nabla\cdot\vec B=0$:

$$
-\nabla^2\vec B=\mu_0\nabla\times\vec J=-\frac{\mu_0n_se^2}{m_e}\vec B .
$$

This is the equation for $\vec B$ above. A uniform nonzero field does not satisfy it, because the left side would vanish and the right side would not.

**Half-space.** Let the superconductor fill $x>0$, with a field $B_0$ along $z$ outside. Then $\dd^2B/\dd x^2=B/\lambda^2$, whose solutions are $e^{-x/\lambda}$ and $e^{x/\lambda}$. The second grows without limit and is excluded. Ampère's law, $\mu_0J_y=-\dd B/\dd x$, then gives the current:

$$
B(x)=B_0\,e^{-x/\lambda},\qquad J_y(x)=\frac{B_0}{\mu_0\lambda}\,e^{-x/\lambda} .
$$

The total current per unit length along $z$ is $\int_0^\infty J_y\,\dd x=B_0/\mu_0$, exactly what is needed to cancel the outside field.

**Slab.** For a slab $-d<x<d$ with $B_0$ parallel to both faces, the symmetric solution is

$$
B(x)=B_0\,\frac{\cosh(x/\lambda)}{\cosh(d/\lambda)},\qquad
M=-\frac{B_0}{\mu_0}\left(1-\frac\lambda d\tanh\frac d\lambda\right).
$$

The magnetization $M$ follows from the average of $B$ over the slab, which is $B_0+\mu_0M$. It is smaller than the value $-B_0/\mu_0$ of complete expulsion.

## The equations as a statement about momentum

Write $\vec B=\nabla\times\vec A$, with $\vec A$ the vector potential. For a sample without holes, the second equation is satisfied by

$$
\vec J=-\frac{n_se^2}{m_e}\vec A ,
$$

if $\vec A$ is chosen so that $\nabla\cdot\vec A=0$ and its component perpendicular to an isolated surface vanishes. This choice is the **London gauge**. The first condition is needed because a steady current has no divergence, the second because no current leaves the sample.

The canonical momentum of a particle of charge $-e$ is $\vec p=m_e\vec v_s-e\vec A$. Putting $\vec v_s=-\vec J/(n_se)=e\vec A/m_e$ gives $\vec p=0$. So the London law says that the canonical momentum of the superconducting electrons remains zero when a field is applied. Fritz London read this as the sign of a single quantum state extending over the whole sample and rigid enough not to change in a weak field. *BCS theory* later explained this rigidity.

## Worked example: lead

Take lead with $\lambda=37\unit{nm}$ at low temperature, a textbook estimate of the London depth, and an applied field of $80\unit{mT}$, about its critical field.

- **Depth.** The field falls to $1\%$ at $x=\lambda\ln100=170\unit{nm}$. In a sample one millimetre thick it occupies a negligible fraction of the volume.
- **Current.** At the surface $J=B_0/(\mu_0\lambda)=0.080/(1.257\times10^{-6}\times3.7\times10^{-8})=1.7\times10^{12}\unit{A/m^2}$. The current per unit length is $B_0/\mu_0=6.4\times10^4\unit{A/m}$.
- **Density.** Inverting the formula for $\lambda$ gives $n_s=m_e/(\mu_0\lambda^2e^2)=2.1\times10^{28}\unit{m^{-3}}$. Lead has four outer electrons per atom, or $1.3\times10^{29}\unit{m^{-3}}$, which would give $\lambda=15\unit{nm}$.
- **Velocity.** With this $n_s$ the electrons at the surface move at $J/(n_se)=5.2\times10^2\unit{m/s}$, a tiny fraction of the speed of electrons in a metal.
- **Thin film.** For a film $74\unit{nm}$ thick, $d=\lambda$. The field at its centre is $B_0/\cosh1=0.65B_0$, and $|M|$ is only $24\%$ of the value for a thick plate.

The difference between $15$ and $37\unit{nm}$ shows the limits of the simple picture. Electrons in a crystal do not respond with the free mass $m_e$. Moreover, in pure lead the current at a point depends on the field over a neighbourhood wider than $\lambda$. This weakens the screening further, so the field enters somewhat deeper than the London depth and does not fall exactly exponentially. In practice $\lambda$ is found by fitting measurements, and the result depends on the purity of the sample and on the model used: experiments on lead films have given values above $50\unit{nm}$. The ratio $n_s/m_e$ is then treated as one parameter.

## Dependence on temperature

As $T$ approaches the critical temperature $T_c$, superconductivity fades and $n_s$ must go to zero. An empirical formula that fits many measurements is

$$
\lambda(T)=\frac{\lambda(0)}{\sqrt{1-(T/T_c)^4}} .
$$

It corresponds to $n_s\propto1-(T/T_c)^4$. For lead it gives $38\unit{nm}$ at $0.5\,T_c$, $63\unit{nm}$ at $0.9\,T_c$ and $186\unit{nm}$ at $0.99\,T_c$. The penetration depth diverges at $T_c$, and expulsion disappears continuously.

## Checks

**Dimensions.** Since $\mu_0$ has units $\mathrm{N/A^2}$, the product $\mu_0n_se^2$ has units $\mathrm{(N/A^2)\,m^{-3}\,(A\,s)^2}=\mathrm{kg/m^2}$. Dividing $m_e$ by it gives $\mathrm{m^2}$.

**Force on the surface.** The force per unit volume on the current is $J_yB$. Its integral over depth is $\int_0^\infty\frac{B_0^2}{\mu_0\lambda}e^{-2x/\lambda}\,\dd x=\frac{B_0^2}{2\mu_0}$. This is the magnetic pressure, equal to the energy per unit volume that expulsion costs on the phenomenology page. It does not depend on $\lambda$.

**Thick and thin slabs.** For $d\gg\lambda$, $M\to-B_0/\mu_0$. For $d\ll\lambda$, $\tanh u\approx u-u^3/3$ gives $M\approx-(B_0/\mu_0)\,d^2/3\lambda^2$. A thin film gains almost nothing by leaving the superconducting state, so it survives in parallel fields above the bulk critical field.

## Common mistakes and limits

- **Deriving the second equation from the first.** Faraday's law gives only its time derivative. The missing constant is the Meissner effect.
- **Applying $\vec J\propto\vec A$ in any gauge.** $\vec J$ is measurable and $\vec A$ is not unique, so the relation holds only in the London gauge.
- **Looking for the current in the bulk.** A current fed into a thick wire also flows within about $\lambda$ of the surface.
- **Using the theory where $n_s$ varies.** Near a boundary with a normal metal, near $T_c$ in strong fields, or in the core of a vortex, $n_s$ changes in space. The London equations cannot say how.

## Connections

London theory turns the perfect diamagnetism of the [phenomenology page](superconductivity-phenomenology.md) into a local law with a length. *Ginzburg-Landau theory* replaces the constant $n_s$ by a field that can vary, recovers $\lambda$, and adds a second length. Outside the cores of *vortices* the London equation still describes the field. *BCS theory* explains the origin of $n_s$ and the correct relation between current and field in pure metals.
