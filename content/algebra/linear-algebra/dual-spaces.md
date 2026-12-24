---
id: algebra/linear-algebra/dual-spaces
title: Dual spaces
summary: The space of linear functionals on a vector space, underlying bras, covectors and one-forms.
prerequisites: [algebra/linear-algebra/linear-operators]
tags: [linear-algebra, dual-space, covectors]
aliases: [spazi duali, spazio duale]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Every vector space $V$ comes with a companion: the space of all linear maps from $V$ to its scalars. These maps, the covectors, behave differently from vectors under a change of basis, and the distinction is essential in tensor calculus and in the bra-ket notation.

## Definition

A linear functional on a vector space $V$ over $\mathbb{F}$ is a [linear map](linear-operators.md) $\varphi:V\to\mathbb{F}$. Functionals can be added and scaled pointwise, $(a\varphi+b\psi)(\vec v)=a\varphi(\vec v)+b\psi(\vec v)$, so they form a vector space $V^*$, the dual space. If $V$ has finite dimension $n$, then $\dim V^*=n$.

## The dual basis

Given a basis $\{\vec e_j\}$ of $V$, the dual basis $\{\varepsilon^i\}$ of $V^*$ is defined by
$$
\varepsilon^i(\vec e_j)=\delta^i_j ,
$$
so that $\varepsilon^i$ extracts the $i$-th component: $\varepsilon^i(\vec v)=v^i$. Any functional is $\varphi=\sum_i\varphi_i\varepsilon^i$ with components $\varphi_i=\varphi(\vec e_i)$, and $\varphi(\vec v)=\sum_i\varphi_iv^i$. If the basis of $V$ is changed by $\vec e'_j=\sum_iS_{ij}\vec e_i$, the components of vectors change with $S^{-1}$ while the components $\varphi_i$ change with $S$: covector components transform oppositely to vector components, which keeps $\varphi(\vec v)$ invariant.

**Example.** In $\mathbb{R}^2$ take the basis $\vec e_1=(1,1)$, $\vec e_2=(1,-1)$. The dual basis is $\varepsilon^1(x,y)=(x+y)/2$ and $\varepsilon^2(x,y)=(x-y)/2$: indeed $\varepsilon^1(\vec e_1)=1$, $\varepsilon^1(\vec e_2)=0$, $\varepsilon^2(\vec e_1)=0$, $\varepsilon^2(\vec e_2)=1$. The functional $\varphi(x,y)=3x+y$ has $\varphi(\vec e_1)=4$ and $\varphi(\vec e_2)=2$, so $\varphi=4\varepsilon^1+2\varepsilon^2$. Check: $\tfrac{4(x+y)+2(x-y)}{2}=3x+y$.

## Inner products and bras

An [inner product](inner-product.md) identifies $V$ with $V^*$: to each $\vec u\in V$ corresponds the functional $\varphi_{\vec u}(\vec v)=\langle\vec u,\vec v\rangle$, and in finite dimension every functional arises from exactly one $\vec u$ (the Riesz representation theorem). In Dirac notation a ket $|\psi\rangle$ is a vector, the bra $\langle\phi|$ is the functional $|\psi\rangle\mapsto\langle\phi|\psi\rangle$, and $\langle\phi|\psi\rangle$ is a number. Without an inner product there is no canonical identification of $V$ with $V^*$, only the pairing given by the evaluation $\varphi(\vec v)$.

## Use in physics

Vector components carry upper indices and covector components lower indices; the gradient of a scalar function $f$ is naturally a covector, since $\dd f(\vec v)$ gives the change of $f$ along $\vec v$. In special and general relativity, the metric, which is not positive definite, plays the role of the inner product and converts between the two kinds. Bras in quantum mechanics are elements of the dual space of the state space. In infinite dimensions the dual can be larger than the space itself, which leads to distributions such as the Dirac delta.
