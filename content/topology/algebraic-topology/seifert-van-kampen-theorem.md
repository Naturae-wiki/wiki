---
id: topology/algebraic-topology/seifert-van-kampen-theorem
title: "Seifert-van Kampen theorem"
summary: "The fundamental group of a union from those of its parts, with surfaces and the figure eight as examples."
prerequisites: [topology/algebraic-topology/fundamental-group, abstract-algebra/groups/free-groups-and-presentations]
tags: [algebraic-topology, fundamental-group]
aliases: ["Teorema di Seifert-van Kampen", "Teorema di van Kampen"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Fundamental groups, problems: the simply connected case, the remark on the general theorem and why the circle escapes it."
  - title: "Seifert–Van Kampen theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Seifert%E2%80%93Van_Kampen_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: hypotheses (open, path-connected, overlap too), the pushout property, spheres, why the circle escapes. Presentation formula not compared."
---

Cut a space into two overlapping pieces. A loop in the whole space can be chopped into short stretches, each inside one of the pieces, so it is a word written with loops of the first piece and loops of the second. Two words can describe the same loop for one basic reason: a loop in the overlap may be read as belonging to either piece. The theorem says that this is the full story, and so it computes the [fundamental group](fundamental-group.md) of the union from the groups of the parts.

## Statement

Let $X=U\cup V$ with $U$, $V$ open and [path-connected](../general-topology/connectedness.md), let $U\cap V$ be path-connected, and let $x_0\in U\cap V$. All loops start at $x_0$. Write
$$
i_*:\pi_1(U\cap V)\to\pi_1(U),\qquad j_*:\pi_1(U\cap V)\to\pi_1(V)
$$
for the homomorphisms given by the inclusions.

**Theorem.** Let $G$ be a group and let $\varphi_U:\pi_1(U)\to G$, $\varphi_V:\pi_1(V)\to G$ be homomorphisms with $\varphi_U\circ i_*=\varphi_V\circ j_*$. There is exactly one homomorphism $\varphi:\pi_1(X)\to G$ that gives $\varphi_U$ on loops in $U$ and $\varphi_V$ on loops in $V$.

**In terms of presentations.** Suppose $\pi_1(U)=\langle S\mid R\rangle$ and $\pi_1(V)=\langle S'\mid R'\rangle$, with $S$ and $S'$ disjoint, and let the classes $w_k$ generate $\pi_1(U\cap V)$. Then
$$
\pi_1(X)\cong\langle S\cup S'\mid R\cup R'\cup\{\,i_*(w_k)\,j_*(w_k)^{-1}\,\}\rangle .
$$
To deduce this, call $P$ the group on the right. A homomorphism from $P$ to any $G$ is the same thing as a compatible pair $(\varphi_U,\varphi_V)$, by the property of [presentations](../../abstract-algebra/groups/free-groups-and-presentations.md). By the theorem $\pi_1(X)$ has the same property. Taking $G=P$ and $G=\pi_1(X)$ we get homomorphisms in both directions; their composites leave the images of $\pi_1(U)$ and $\pi_1(V)$ fixed, so by uniqueness they are identities.

## Proof

**Uniqueness.** We show that each loop $\gamma$ in $X$ is homotopic to a product of loops in $U$ or in $V$. For each $x\in X$ choose a path $h_x$ from $x_0$ to $x$: inside $U\cap V$ if $x\in U\cap V$, otherwise inside the one of $U$, $V$ that contains $x$; let $h_{x_0}$ be constant. This uses the path-connectedness of all three sets. By compactness of $[0,1]$ we can divide it at $0=t_0<\dots<t_n=1$ so that each piece $\gamma_k$ of $\gamma$, from $x_{k-1}$ to $x_k$, lies in $U$ or in $V$. Inserting $\bar h_{x_k}*h_{x_k}$ at each division point changes nothing up to homotopy, so
$$
[\gamma]=\prod_{k=1}^n[\,h_{x_{k-1}}*\gamma_k*\bar h_{x_k}\,],
$$
and each factor is a loop in $U$ or in $V$. Hence $\varphi[\gamma]$ is forced.

**Existence.** For a path $\sigma$ from $x$ to $y$ lying in $U$, put $\varphi(\sigma)=\varphi_U[h_x*\sigma*\bar h_y]$, and use $\varphi_V$ if it lies in $V$. If $\sigma$ lies in $U\cap V$, so do $h_x$ and $h_y$, and the two definitions agree because $\varphi_U i_*=\varphi_V j_*$. This function on short paths has two properties:

1. it is unchanged by a homotopy with fixed ends inside $U$, or inside $V$;
2. $\varphi(\sigma*\tau)=\varphi(\sigma)\varphi(\tau)$ when both paths lie in $U$, or both in $V$, since $\bar h_y*h_y$ cancels.

For a general path $\gamma$ in $X$, divide it into short pieces and let $\varphi(\gamma)=\prod_k\varphi(\gamma_k)$. By (2) an extra division point does not alter the product. Two divisions have a common refinement, so $\varphi(\gamma)$ is well defined, and it is multiplicative.

Now let $F:[0,1]^2\to X$ be a homotopy of loops from $\alpha$ to $\beta$. The square is [compact](../general-topology/compactness.md), so for large $N$ each of the $N^2$ small squares is sent by $F$ into $U$ or into $V$. In a small square, the path "bottom, then right side" can be deformed to "left side, then top" with fixed ends, because the square is convex. Applying $F$ and (1), (2),
$$
\varphi(\text{bottom})\,\varphi(\text{right})=\varphi(\text{left})\,\varphi(\text{top}).
$$
Consider one row, with bottom edges $b_1,\dots,b_N$, top edges $c_1,\dots,c_N$ and vertical edges $v_0,\dots,v_N$. We have $\varphi(b_k)=\varphi(v_{k-1})\varphi(c_k)\varphi(v_k)^{-1}$, and the product over $k$ telescopes to
$$
\varphi(b_1)\cdots\varphi(b_N)=\varphi(v_0)\,\varphi(c_1)\cdots\varphi(c_N)\,\varphi(v_N)^{-1}.
$$
The outer edges $v_0$ and $v_N$ are sent to the constant path at $x_0$, so their values are $1$. Each row therefore preserves the product, and $\varphi(\alpha)=\varphi(\beta)$. So $\varphi$ is defined on $\pi_1(X)$. It extends $\varphi_U$ and $\varphi_V$ because $h_{x_0}$ is constant. $\blacksquare$

## The figure eight and spheres

**Figure eight.** Let $X$ be two circles $a$, $b$ sharing one point. Let $U$ be the circle $a$ with a short open arc of $b$ around the junction, and $V$ the circle $b$ with a short open arc of $a$. The extra arcs shrink to the junction, so $\pi_1(U)=\langle a\rangle$ and $\pi_1(V)=\langle b\rangle$, both infinite cyclic. The overlap is a small cross, which is contractible, so there are no relations: $\pi_1(X)=\langle a,b\mid\ \rangle$, the free group on two letters. In particular $ab\neq ba$.

![Left: the figure eight, with $U$ in red and $V$ in blue; both contain the small cross at the centre. Right: a square with sides to be glued in pairs; $U$ is the square without the centre, $V$ the open disc, and $w$ a loop in the overlap.](../../../figures/topology/algebraic-topology/two-open-pieces.svg)

**Spheres.** For $n\ge2$ write $S^n=U\cup V$, where $U$ and $V$ are the complements of two opposite poles. Each is homeomorphic to $\mathbb R^n$, and the overlap is path-connected because $n\ge2$. Both groups are trivial, so $S^n$ is simply connected.

**A hypothesis dropped.** For $n=1$ the same recipe covers the circle by two open arcs, each with trivial group, and would give a trivial answer, although $\pi_1(S^1)\cong\mathbb Z$. What fails is that the overlap consists of two separate arcs. Openness matters too, since the subdivision in the proof relies on it.

## Worked example: closed surfaces

Glue the sides of a square according to the word $aba^{-1}b^{-1}$; the result is the torus. Let $V$ be an open disc in the interior and let $U$ be the torus minus the centre of the disc. Pushing outwards from the centre deforms $U$ onto the image of the boundary of the square. The four corners become one point and the sides become two circles, so $U$ has the group of the figure eight, free on $a,b$. The disc has trivial group. The overlap is a punctured disc, whose group is infinite cyclic, generated by a loop $w$ around the centre. In $V$ the loop $w$ is trivial. In $U$ it is pushed to the boundary and reads the whole word, up to a change of base point, which conjugates the relation and does not alter the quotient. So
$$
\pi_1(T^2)=\langle a,b\mid aba^{-1}b^{-1}\rangle\cong\mathbb Z^2 .
$$

The same argument works for each polygon word whose corners all become one point:

| surface | word | group made abelian |
|---|---|---|
| torus | $aba^{-1}b^{-1}$ | $\mathbb Z^2$ |
| projective plane | $aa$ | $\mathbb Z/2$ |
| Klein bottle | $aba^{-1}b$ | $\mathbb Z\oplus\mathbb Z/2$ |
| genus $g\ge2$ | $\prod_{k=1}^g a_kb_ka_k^{-1}b_k^{-1}$ | $\mathbb Z^{2g}$ |

For the third column let the letters commute: the Klein word becomes $b^2$, and the genus $g$ word becomes empty. Since the four types have different third entries, and $\mathbb Z^{2g}$ depends on $g$, no two of these surfaces are homeomorphic.

*A check by counting.* The number of homomorphisms from a group to a fixed finite group depends on the group alone. Into the symmetric group $S_3$ the free group on $a,b$ has $6^2=36$. The torus group has as many as there are commuting pairs: $6$ with $a=1$, $2$ for each of the three transpositions, $3$ for each of the two $3$-cycles, in total $6+6+6=18$. So gluing in the disc really changed the group.

## Common mistakes and where it leads

- *Forgetting the overlap relations.* The presentation $\langle S\cup S'\mid R\cup R'\rangle$ alone (the *free product*) is right when loops of the overlap die in both pieces, as for the figure eight.
- *Adding relations as if letters commuted.* In genus $2$ the group is not abelian: sending $a_1\mapsto a$, $a_2\mapsto b$ and $b_1,b_2\mapsto1$ respects the relation and maps it onto the free group on $a,b$. The table shows its abelian quotient, not the group.
- *Using closed pieces without care.* First enlarge them to open sets that deform back onto them.

The polygon words come from the [classification of surfaces](classification-of-surfaces.md). The abelian column is the first [homology](homology.md) group, which the [Mayer-Vietoris sequence](mayer-vietoris-sequence.md) computes by a similar cutting, this time with disconnected overlaps allowed. Applied to the complement of a [knot](knots.md), the theorem yields a presentation of the knot group.
