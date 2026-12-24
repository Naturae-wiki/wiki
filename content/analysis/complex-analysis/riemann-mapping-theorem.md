---
id: analysis/complex-analysis/riemann-mapping-theorem
title: "Riemann mapping theorem"
summary: "Every simply connected region other than the whole plane can be mapped conformally onto the disc."
prerequisites: [analysis/complex-analysis/conformal-mappings, analysis/complex-analysis/liouville-and-maximum-modulus-theorems, real-analysis/metric-spaces/arzela-ascoli-theorem]
tags: [complex-analysis, conformal-mappings, normal-families]
aliases: ["teorema della mappa di Riemann", "teorema della rappresentazione conforme"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Guide to Cultivating Complex Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "ca.tex, section Riemann mapping theorem: statement, extremal proof with the square root step, remarks on boundary behaviour"
---

Draw any region in the plane without holes: a square, a snowflake, the plane with a slit cut out. However ragged its edge, its interior can be deformed onto a round disc so that angles between curves are kept at every point. This is surprising, because keeping angles is a strict demand, and the edge may be so wild that no formula describes it. The one exception is the whole plane. The proof does not construct the map directly. It looks for the map that spreads the region out as fast as possible at a chosen point, and shows that such a map must fill the disc.

## Statement

Let $\mathbb{D}=\{w\in\mathbb{C}:|w|<1\}$. A *domain* is a nonempty connected open subset of $\mathbb{C}$. A domain is *simply connected* if every closed curve in it can be shrunk to a point inside it. A *biholomorphic* map is a holomorphic bijection; its inverse is then holomorphic too, and it is [conformal](conformal-mappings.md) at every point.

**Theorem.** Let $U\subset\mathbb{C}$ be a simply connected domain with $U\ne\mathbb{C}$, and let $p\in U$. There is exactly one biholomorphic map $f:U\to\mathbb{D}$ with $f(p)=0$ and $f'(p)$ real and positive.

*Uniqueness.* Let $f,g$ be two such maps. Then $h=g\circ f^{-1}$ is a biholomorphic map of $\mathbb{D}$ to itself with $h(0)=0$. The Schwarz lemma, applied to $h$ and to $h^{-1}$, gives $|h(w)|\le|w|$ and $|w|\le|h(w)|$. Equality in the Schwarz lemma means $h(w)=cw$ with $|c|=1$. Since $c=g'(p)/f'(p)$ is positive, $c=1$ and $f=g$.

## Tools for the existence proof

Simple connectedness enters through one fact: a holomorphic function without zeros on a simply connected domain has a holomorphic square root. Indeed, if $F$ has no zeros, [Cauchy's theorem](cauchy-integral-theorem-and-formula.md) gives $F'/F$ a primitive $G$. The derivative of $Fe^{-G}$ is zero, so after adding a constant to $G$ we have $F=e^{G}$, and $e^{G/2}$ is a square root.

We also use the disc automorphisms
$$
\varphi_a(w)=\frac{w-a}{1-\bar a w},\qquad |a|<1,\qquad \varphi_a^{-1}=\varphi_{-a},
$$
with derivatives $\varphi_a'(0)=1-|a|^2$ and $\varphi_a'(a)=1/(1-|a|^2)$.

**Montel's theorem.** A sequence of holomorphic functions $f_n:U\to\mathbb{D}$ has a subsequence converging uniformly on compact subsets of $U$ to a holomorphic function.

*Proof.* Suppose the closed disc of radius $2r$ about $z_0$ lies in $U$. For $z$ in the disc of radius $r$ about $z_0$, Cauchy's estimate on a circle of radius $r$ about $z$ gives $|f_n'(z)|\le1/r$. So $|f_n(z)-f_n(z')|\le|z-z'|/r$ for two points of the smaller disc, with a constant independent of $n$. The sequence is bounded and equicontinuous there, and the [Arzelà-Ascoli theorem](../../real-analysis/metric-spaces/arzela-ascoli-theorem.md) gives a uniformly convergent subsequence. Countably many such small discs cover $U$. Choosing successive subsequences and taking the diagonal one gives convergence on all of them. A compact set is covered by finitely many discs, and uniform limits of holomorphic functions are holomorphic. $\blacksquare$

Finally we quote *Hurwitz's theorem*, a consequence of [Rouché's theorem](argument-principle-and-rouches-theorem.md): the limit, uniform on compact sets, of injective holomorphic functions on a domain is either injective or constant.

## Existence

Let $\mathcal{F}$ be the set of injective holomorphic maps $f:U\to\mathbb{D}$ with $f(p)=0$.

**Step 1: the family is not empty.** Choose $q\notin U$, possible because $U\neq\mathbb{C}$. Let $g$ be a holomorphic square root of $z-q$ on $U$. If $g(z)=\pm g(\zeta)$, squaring gives $z=\zeta$. Hence $g$ is injective, and $g(U)$ never contains both $w$ and $-w$, as $g$ has no zeros. The set $g(U)$ is open, so it contains a disc about some point $-\xi$; the opposite closed disc $\{|w-\xi|\le r\}$, for small $r>0$, misses $g(U)$. Therefore $r/(g-\xi)$ is injective and maps $U$ into $\mathbb{D}$. Composing with a suitable $\varphi_a$ sends $p$ to $0$.

**Step 2: a map that is not onto can be improved.** Let $f\in\mathcal{F}$ miss a point $q\in\mathbb{D}$. Note $q\ne0$, since $f(p)=0$. The function $\varphi_q\circ f$ has no zeros, so it has a holomorphic square root $g:U\to\mathbb{D}$, which is injective because its square is. Put $b=g(p)$, so $b^2=\varphi_q(0)=-q$, and let $h=\varphi_b\circ g\in\mathcal{F}$. Differentiate $\varphi_q\circ f=g^2$ at $p$, using $g=\varphi_{-b}\circ h$:
$$
(1-|q|^2)f'(p)=2b\,g'(p)=2b\,(1-|b|^2)\,h'(p).
$$
As $|b|^2=|q|$, taking absolute values gives
$$
|f'(p)|=\frac{2\sqrt{|q|}}{1+|q|}\,|h'(p)|<|h'(p)| .
$$
The inequality is strict because $(1-\sqrt{|q|})^2>0$ and $h'(p)\ne0$ for an injective holomorphic map. If $|q|=\tfrac14$, for instance, the factor is $1/1.25=0.8$, so $h$ is faster at $p$ by one quarter.

**Step 3: a best map exists.** Let $s=\sup_{f\in\mathcal{F}}|f'(p)|>0$ and choose $f_n\in\mathcal{F}$ with $|f_n'(p)|\to s$. By Montel, a subsequence converges to a holomorphic $f$, uniformly on compact sets. Derivatives converge as well, so $|f'(p)|=s$. In particular $s$ is finite and $f$ is not constant, and by Hurwitz $f$ is injective. In the limit $|f|\le1$, and the [maximum modulus theorem](liouville-and-maximum-modulus-theorems.md) excludes $|f|=1$ inside $U$. So $f\in\mathcal{F}$ and it attains the supremum. By Step 2 it must be onto. Multiplying by a constant of modulus one makes $f'(p)$ positive. $\blacksquare$

## Two explicit maps

**Half-plane.** For the upper half-plane and $p=\uI$ the map is
$$
f(z)=\uI\,\frac{z-\uI}{z+\uI},\qquad f'(\uI)=\uI\cdot\frac{1}{2\uI}=\frac12 .
$$
A point above the real axis is closer to $\uI$ than to $-\uI$, hence $|f(z)|<1$.

**Slit plane.** Let $U=\mathbb{C}\setminus(-\infty,0]$ and $p=1$. The principal square root maps $U$ onto the right half-plane, and a Möbius map takes that to the disc:
$$
f(z)=\frac{\sqrt z-1}{\sqrt z+1},\qquad f^{-1}(w)=\Bigl(\frac{1+w}{1-w}\Bigr)^2 .
$$
At $z=4$ we get $f(4)=\tfrac13$, and back: $\bigl(\tfrac43/\tfrac23\bigr)^2=4$. The derivative at $1$ is $\tfrac12\cdot\tfrac12=\tfrac14$, which is positive, so this is the map of the theorem. The complement of $U$ has no interior here, exactly the case in which Step 1 needs its square root.

![A polar grid in the unit disc (left) and its image in the plane slit along the negative axis (right), under $w\mapsto((1+w)/(1-w))^2$. Circles and radii still cross at right angles.](../../../figures/analysis/complex-analysis/riemann-map-slit-plane.svg)

## Limits of the theorem

- **The whole plane is excluded.** A holomorphic map $\mathbb{C}\to\mathbb{D}$ is bounded, so it is constant by Liouville's theorem. Yet the plane and the disc are homeomorphic, through $z\mapsto z/(1+|z|)$. The topology is the same, and the obstruction is analytic.
- **Holes matter.** The punctured disc is not simply connected, and a homeomorphism preserves simple connectedness, so no biholomorphic map onto $\mathbb{D}$ exists.
- **The boundary is another question.** The theorem speaks about the open region. For a region bounded by a Jordan curve the map extends continuously to the closure, but that is a further theorem, not proved here.
- **Forgetting the normalisation.** Without conditions at $p$ the map is not unique, since any disc automorphism can be composed with it.
- **Expecting a formula.** Existence came from a limit of an unknown sequence. Polygons have the *Schwarz-Christoffel formula*, but a general region needs numerical methods.

The theorem lets one move [harmonic functions](harmonic-functions.md) from an awkward region to the disc, where the Poisson kernel is available. Its extension to abstract surfaces is the *uniformisation theorem*.
