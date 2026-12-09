---
id: geometry/differential-geometry/lie-derivative
title: Lie derivative
summary: The rate of change of a tensor field along the flow of a vector field.
prerequisites: [geometry/differential-geometry/vector-fields-on-manifolds]
tags: [lie-derivative, symmetry, killing-vectors]
aliases: [derivata di Lie]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Lie derivative measures how a tensor field changes when it is dragged along the [flow of a vector field](vector-fields-on-manifolds.md). Unlike the covariant derivative, it needs no extra structure on the manifold: only the vector field $V$ that generates the flow. It is the natural tool to express symmetries, because a field is invariant under a transformation exactly when its Lie derivative along the generator vanishes.

## Definition

Let $\phi_t$ be the flow of $V$. For a tensor field $T$, one pulls $T$ back from the point $\phi_t(p)$ to $p$ by the flow and compares it with the value at $p$:

$$
\mathcal L_VT=\lim_{t\to0}\frac{\phi_t^*T-T}{t}.
$$

For a function $f$ this is $\mathcal L_Vf=V(f)=V^\mu\partial_\mu f$. For another vector field $W$,

$$
\mathcal L_VW=[V,W],\qquad (\mathcal L_VW)^\mu=V^\nu\partial_\nu W^\mu-W^\nu\partial_\nu V^\mu .
$$

For a one-form $\omega_\mu$ one has $(\mathcal L_V\omega)_\mu=V^\nu\partial_\nu\omega_\mu+\omega_\nu\partial_\mu V^\nu$, and for a rank-two covariant tensor such as a metric,

$$
(\mathcal L_Vg)_{\mu\nu}=V^\lambda\partial_\lambda g_{\mu\nu}+g_{\lambda\nu}\partial_\mu V^\lambda+g_{\mu\lambda}\partial_\nu V^\lambda .
$$

The Lie derivative obeys the Leibniz rule and commutes with contractions. On [differential forms](differential-forms.md) it is given by Cartan's formula

$$
\mathcal L_V\omega=\iota_V\dd\omega+\dd(\iota_V\omega),
$$

where $\iota_V\omega$ inserts $V$ in the first slot of $\omega$.

## Worked examples

1. Take $V=x\,\partial_x$ and $W=\partial_x$ on $\mathbb R$. Then $\mathcal L_VW=V(W^x)-W(V^x)=0-1=-1$, so $\mathcal L_VW=-\partial_x$. Check by the flow: $\phi_t(x)=xe^t$, and carrying the field $\partial_x$ back from $\phi_t(p)$ to $p$ multiplies it by $e^{-t}$, whose derivative at $t=0$ is $-1$. For the one-form $\omega=\dd x$, Cartan's formula gives $\mathcal L_V\dd x=\dd(\iota_V\dd x)=\dd(x)=\dd x$, which has the opposite sign from the vector case, as it should for a dual object.
2. A Killing vector field $\xi$ of a metric $g$ satisfies $\mathcal L_\xi g=0$, the Killing equation, and generates a symmetry (an isometry). On the Euclidean plane with $g_{\mu\nu}=\delta_{\mu\nu}$ the rotation field $\xi=(-y,x)$ gives $\partial_\mu\xi_\nu+\partial_\nu\xi_\mu$: the $xy$ component is $\partial_x\xi_y+\partial_y\xi_x=1-1=0$, and the diagonal terms vanish since $\xi_x$ does not depend on $x$ and $\xi_y$ does not depend on $y$. Hence rotations are isometries. By contrast, the dilation $\xi=(x,y)$ gives $\mathcal L_\xi g=2g$, a conformal Killing vector: lengths scale by a constant factor and angles are preserved.

## Use in physics

Killing vectors correspond to conserved quantities: if $\xi$ is a Killing field and $u^\mu$ is the four-velocity along a geodesic, then $\xi_\mu u^\mu$ is constant along it. The time translation and rotation Killing fields of the Schwarzschild metric give the conserved energy and angular momentum of a test particle. Symmetry of other fields, such as an electromagnetic field, is expressed by $\mathcal L_\xi F=0$. Diffeomorphism invariance of general relativity means that the change of any field under an infinitesimal coordinate change $x^\mu\to x^\mu+\xi^\mu$ is, up to sign, its Lie derivative $\mathcal L_\xi$.
