---
id: abstract-algebra/modules-and-categories/exact-sequences
title: "Exact sequences"
summary: "Chains of maps where each image is the next kernel, split sequences, and the five and snake lemmas."
prerequisites: [abstract-algebra/modules-and-categories/modules]
tags: [algebra, modules, homological-algebra]
aliases: [Successioni esatte, Lemma del serpente, Lemma dei cinque]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/cats/abelian.tex (exactness, short five, four, five and snake lemmas) and tex/homology/long-exact.tex (splitting lemma, the non-split sequence with Z/4)"
---

Suppose we know a submodule $A$ of an unknown module $B$, and we also know the quotient $B/A$. How much do we know about $B$? Exact sequences are the bookkeeping for such questions. They record a chain of maps in which whatever arrives from the left is precisely what the next map kills. Once information is written this way, a few general lemmas let us deduce properties of an unknown module from its known neighbours.

## Exactness

Throughout, modules are over a fixed commutative ring $R$ and maps are [module homomorphisms](modules.md). A sequence

$$
\cdots\to M_{i-1}\xrightarrow{f_{i-1}}M_i\xrightarrow{f_i}M_{i+1}\to\cdots
$$

is **exact at $M_i$** if $\operatorname{im}f_{i-1}=\ker f_i$, and **exact** if this holds at every module that has a map on both sides. Equality contains two statements: $f_i\circ f_{i-1}=0$ (image inside kernel), and every element killed by $f_i$ comes from $M_{i-1}$ (kernel inside image).

Write $0$ for the zero module. Then $0\to A\xrightarrow fB$ is exact when $\ker f=0$, so when $f$ is injective, and $B\xrightarrow gC\to0$ is exact when $g$ is surjective. A **short exact sequence**

$$
0\to A\xrightarrow{f}B\xrightarrow{g}C\to0
$$

therefore says that $f$ is injective, $g$ is surjective and $\operatorname{im}f=\ker g$. By the first isomorphism theorem, $C\cong B/f(A)$. For example $0\to\mathbb Z\xrightarrow{\cdot5}\mathbb Z\to\mathbb Z/5\to0$ is exact. The maps are part of the data: with $\cdot3$ in place of $\cdot5$ the first two modules are unchanged, but the third becomes $\mathbb Z/3$.

The **cokernel** of $h\colon M\to N$ is $\operatorname{coker}h=N/\operatorname{im}h$. It is zero exactly when $h$ is surjective, just as the kernel is zero exactly when $h$ is injective.

## Split sequences

The simplest way to build $B$ from $A$ and $C$ is the direct sum, with $f(a)=(a,0)$ and $g(a,c)=c$. The next result recognises this case.

**Splitting lemma.** For a short exact sequence as above, the following are equivalent:

1. there is $s\colon C\to B$ with $g\circ s=\mathrm{id}_C$;
2. there is $p\colon B\to A$ with $p\circ f=\mathrm{id}_A$;
3. there is an isomorphism $\theta\colon A\oplus C\to B$ with $\theta(a,0)=f(a)$ and $g(\theta(a,c))=c$.

*Proof.* (1 ⇒ 3) Put $\theta(a,c)=f(a)+s(c)$. Then $\theta(a,0)=f(a)$ and $g\theta(a,c)=0+c$. If $\theta(a,c)=0$, applying $g$ gives $c=0$, then $f(a)=0$ and $a=0$. Given $b\in B$, the element $b-s(g(b))$ is killed by $g$, so it equals $f(a)$ for some $a$, and $b=\theta(a,g(b))$.

(2 ⇒ 3) Consider $\psi\colon B\to A\oplus C$, $\psi(b)=(p(b),g(b))$. If $\psi(b)=0$, then $g(b)=0$ gives $b=f(a)$, and $a=p(f(a))=p(b)=0$, so $b=0$. Given $(a,c)$, choose $b$ with $g(b)=c$; then $b'=b+f(a-p(b))$ has $g(b')=c$ and $p(b')=p(b)+a-p(b)=a$. So $\psi$ is an isomorphism, and $\theta=\psi^{-1}$ works because $\psi(f(a))=(a,0)$.

(3 ⇒ 1, 2) Take $s(c)=\theta(0,c)$ and let $p$ be $\theta^{-1}$ followed by the projection to $A$. $\blacksquare$

Such a sequence is called **split**. If $C$ is free it always splits: choose for each basis element $e_i$ of $C$ some $b_i$ with $g(b_i)=e_i$, and let $s(e_i)=b_i$.

Freeness cannot simply be dropped. The sequence $0\to\mathbb Z/2\xrightarrow{\cdot2}\mathbb Z/4\to\mathbb Z/2\to0$ is exact, but $\mathbb Z/4\not\cong\mathbb Z/2\oplus\mathbb Z/2$, since $1\in\mathbb Z/4$ has order 4. So $A$ and $C$ do not determine $B$. Condition 1 fails visibly here: a map $s$ would have to send the class $1$ to $1$ or $3$, but both have order 4, while the image of an element of order 2 has order at most 2.

Over a field every module is free, so every short exact sequence splits, and for finite-dimensional spaces $\dim B=\dim A+\dim C$. With $A=\ker g$ this is the [rank-nullity theorem](../../algebra/linear-algebra/rank-and-nullity.md). For finite modules over any ring the corresponding count survives without splitting: $B/f(A)\cong C$ gives $|B|=|A|\cdot|C|$, as in $4=2\cdot2$ above.

## The snake lemma

**Theorem.** Let the following diagram commute (that is, $\beta f=f'\alpha$ and $\gamma g=g'\beta$) with exact rows:

$$
\begin{array}{ccccccccc}
&&A&\xrightarrow{f}&B&\xrightarrow{g}&C&\to&0\\
&&{\scriptstyle\alpha}\downarrow&&{\scriptstyle\beta}\downarrow&&{\scriptstyle\gamma}\downarrow&&\\
0&\to&A'&\xrightarrow{f'}&B'&\xrightarrow{g'}&C'&&
\end{array}
$$

Then there is a homomorphism $\delta$ making this sequence exact, the other maps being induced by $f,g,f',g'$:

$$
\ker\alpha\to\ker\beta\to\ker\gamma\xrightarrow{\ \delta\ }\operatorname{coker}\alpha\to\operatorname{coker}\beta\to\operatorname{coker}\gamma.
$$

![The snake lemma. Rows through $A,B,C$ and $A',B',C'$ are exact; the connecting map $\delta$ (red) goes from the last kernel to the first cokernel.](../../../figures/abstract-algebra/modules-and-categories/snake-lemma.svg)

The path of $\delta$ in the picture winds like a snake. The proof is a *diagram chase*: we follow one element, and at each step exactness or commutativity tells us where it can go.

*Construction of $\delta$.* Let $c\in\ker\gamma$. Choose $b\in B$ with $g(b)=c$. Then $g'(\beta b)=\gamma(g b)=0$, so $\beta b=f'(a')$ for a unique $a'\in A'$. Put $\delta(c)=[a']\in\operatorname{coker}\alpha$. Another choice of $b$ has the form $b+f(a)$; since $\beta f(a)=f'(\alpha a)$, it replaces $a'$ by $a'+\alpha a$, which has the same class. Sums and multiples of valid choices are valid choices, so $\delta$ is a homomorphism.

*Exactness.* The induced maps are well defined by commutativity. We check the four inner places.

- **At $\ker\beta$.** We have $gf=0$. If $\beta b=0$ and $g(b)=0$, then $b=f(a)$ and $f'(\alpha a)=\beta b=0$, so $\alpha a=0$ and $b$ comes from $\ker\alpha$.
- **At $\ker\gamma$.** If $c=g(b)$ with $\beta b=0$, then $a'=0$ and $\delta(c)=0$. Conversely, if $\delta(c)=0$, then $a'=\alpha a$ for some $a$. The element $b-f(a)$ still maps to $c$, and $\beta(b-f(a))=f'(a')-f'(\alpha a)=0$.
- **At $\operatorname{coker}\alpha$.** The class $\delta(c)=[a']$ goes to $[f'(a')]=[\beta b]=0$. Conversely, if $f'(a')=\beta b$ for some $b$, put $c=g(b)$. Then $\gamma c=g'f'(a')=0$ and $\delta(c)=[a']$.
- **At $\operatorname{coker}\beta$.** We have $g'f'=0$. If $g'(b')=\gamma c$, write $c=g(b)$. Then $g'(b'-\beta b)=0$, so $b'=\beta b+f'(a')$ and $[b']$ is the image of $[a']$. $\blacksquare$

### A snake with numbers

Take both rows equal to $0\to\mathbb Z\xrightarrow{\cdot2}\mathbb Z\to\mathbb Z/2\to0$ and let all three vertical maps be multiplication by 2. The kernels are $0$, $0$, $\mathbb Z/2$, because doubling is zero on $\mathbb Z/2$. The three cokernels are all $\mathbb Z/2$. The lemma gives

$$
0\to0\to\mathbb Z/2\xrightarrow{\delta}\mathbb Z/2\xrightarrow{0}\mathbb Z/2\xrightarrow{\cong}\mathbb Z/2 .
$$

Compute $\delta(1)$: lift $1$ to $b=1$, double it to get $\beta b=2$, and solve $2a'=2$, so $a'=1$. Hence $\delta(1)=[1]\neq0$, and $\delta$ is an isomorphism. This matches exactness: the map after $\delta$ is induced by $\cdot2$, so it is zero, and the last map is induced by the projection, so it is injective.

## The five lemma

**Theorem.** Consider two exact rows $A_1\to\dots\to A_5$ (maps $f_i$) and $B_1\to\dots\to B_5$ (maps $g_i$), joined by $h_i\colon A_i\to B_i$ with $h_{i+1}f_i=g_ih_i$. If $h_2,h_4$ are isomorphisms, $h_1$ is surjective and $h_5$ is injective, then $h_3$ is an isomorphism.

*Proof.* **Injective.** Let $h_3x=0$. Then $h_4f_3x=g_3h_3x=0$, so $f_3x=0$ and $x=f_2y$. Now $g_2h_2y=h_3f_2y=0$, so $h_2y=g_1z'$, and $z'=h_1z$ for some $z$. Then $h_2f_1z=g_1h_1z=h_2y$, so $y=f_1z$ and $x=f_2f_1z=0$.

**Surjective.** Let $x'\in B_3$ and write $g_3x'=h_4w$. Then $h_5f_4w=g_4h_4w=g_4g_3x'=0$, so $f_4w=0$ and $w=f_3x$. Now $g_3(x'-h_3x)=g_3x'-h_4f_3x=0$, so $x'-h_3x=g_2y'$ with $y'=h_2y$, and $x'=h_3(x+f_2y)$. $\blacksquare$

The lemma needs a map $h_3$ to exist beforehand. $\mathbb Z/4$ and $\mathbb Z/2\oplus\mathbb Z/2$ both sit between two copies of $\mathbb Z/2$, but no homomorphism between them is compatible with the identities on the outer terms: by the lemma, it would be an isomorphism.

## Common mistakes

- Reading $gf=0$ as exactness. In $0\to\mathbb Z\xrightarrow{\cdot4}\mathbb Z\to\mathbb Z/2\to0$ the composite is zero, but $2$ is in the kernel and not in the image. The quotient $\ker/\operatorname{im}$ measures the failure.
- Writing $B\cong A\oplus C$ without a splitting.
- Expecting an operation applied to an exact sequence to keep it exact. [Tensor products](tensor-products-of-modules.md) can destroy injectivity on the left.

## Where it leads

The quotient $\ker/\operatorname{im}$ of a sequence with $gf=0$ is its [homology](../../topology/algebraic-topology/homology.md). In topology the snake construction produces long exact sequences, among them the [Mayer-Vietoris sequence](../../topology/algebraic-topology/mayer-vietoris-sequence.md), and the five lemma then transfers known isomorphisms to unknown groups.
