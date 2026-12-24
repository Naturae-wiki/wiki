---
id: calculus/integrals/riemann-integral
title: "Riemann integral"
summary: "Area under a graph as the common limit of upper and lower sums, and which functions have one."
prerequisites: [calculus/limits-and-continuity/continuity]
tags: [calculus, integration]
aliases: ["Integrale di Riemann", "Integrale definito"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Chapter on the Riemann integral: Darboux sums, refinements, integrability of continuous and monotone functions; volume II for the measure-zero criterion"
---

The area of a rectangle is base times height. The region under a curve has no such formula, but it can be trapped: fill it from inside with thin rectangles, cover it from outside with others, and compare the two totals. If the inner and outer totals can be brought as close together as we please, there is exactly one number between them, and that number deserves to be called the area. This squeeze is the Riemann integral. It defines the area and at the same time tells us which functions have one.

## Upper and lower sums

Let $a<b$ and let $f:[a,b]\to\mathbb{R}$ be **bounded**. A *partition* $P$ of $[a,b]$ is a finite list of points

$$
a=x_0<x_1<\dots<x_n=b ,\qquad \Delta x_i = x_i-x_{i-1}.
$$

On each piece, let $m_i$ be the infimum of $f$ on $[x_{i-1},x_i]$ and $M_i$ its supremum; both are finite because $f$ is bounded. The **lower sum** and **upper sum** are

$$
L(P,f)=\sum_{i=1}^n m_i\,\Delta x_i ,\qquad U(P,f)=\sum_{i=1}^n M_i\,\Delta x_i .
$$

Since $m_i\le M_i$, we have $L(P,f)\le U(P,f)$ for the same partition. We need more: *every* lower sum is at most *every* upper sum, even when the partitions differ.

**Adding points helps.** Insert one new point $z$ between $x_{i-1}$ and $x_i$. The infima $m'$ and $m''$ on the two halves are at least $m_i$, because an infimum over a smaller set cannot be smaller. Hence

$$
m'(z-x_{i-1})+m''(x_i-z)\ \ge\ m_i(z-x_{i-1})+m_i(x_i-z)=m_i\,\Delta x_i ,
$$

so the lower sum does not decrease. In the same way the suprema on the halves are at most $M_i$, and the upper sum does not increase. Repeating this for finitely many points covers any refinement.

**Comparing two partitions.** Given $P$ and $Q$, the union $P\cup Q$ refines both, so

$$
L(P,f)\le L(P\cup Q,f)\le U(P\cup Q,f)\le U(Q,f).
$$

![Lower sum (filled) and upper sum (outline) of $f(x)=x^2$ on the unit interval with 5 and with 20 equal pieces. The gap between them is $1/n$.](../../../figures/calculus/integrals/upper-and-lower-sums.svg)

## Definition of the integral

By the last inequality the lower sums are bounded above by any upper sum, so the following numbers exist and satisfy

$$
\sup_P L(P,f)\ \le\ \inf_P U(P,f).
$$

The function $f$ is **Riemann integrable** on $[a,b]$ when the two are equal. Their common value is the integral, written

$$
\int_a^b f(x)\,\dd x .
$$

One also sets $\int_a^a f=0$ and $\int_b^a f=-\int_a^b f$. Where $f$ is negative the integral counts area with a minus sign.

**Criterion.** A bounded $f$ is integrable if and only if for every $\varepsilon>0$ there is a partition $P$ with $U(P,f)-L(P,f)<\varepsilon$.

*Proof.* Suppose such partitions exist. The difference $\inf U-\sup L$ is non-negative and at most $U(P,f)-L(P,f)<\varepsilon$ for every $\varepsilon>0$, so it is zero. Conversely, suppose the two numbers agree and call them $I$. By the definition of supremum and infimum there are partitions $P_1$ and $P_2$ with $L(P_1,f)>I-\varepsilon/2$ and $U(P_2,f)<I+\varepsilon/2$. For the common refinement $P=P_1\cup P_2$ we get $U(P,f)-L(P,f)\le U(P_2,f)-L(P_1,f)<\varepsilon$. $\blacksquare$

## Which functions are integrable

**Every continuous function on $[a,b]$ is integrable.** A [continuous](../limits-and-continuity/continuity.md) function on a closed bounded interval is bounded, and it is uniformly continuous (a standard theorem, used here without proof): given $\varepsilon>0$ there is one $\delta>0$, valid on the whole interval, such that $|x-y|<\delta$ implies $|f(x)-f(y)|<\varepsilon/(b-a)$. Take any partition whose pieces are all shorter than $\delta$. On each closed piece $f$ attains its maximum and minimum, by the [extreme value theorem](../limits-and-continuity/intermediate-and-extreme-value-theorems.md), at two points closer than $\delta$. So $M_i-m_i<\varepsilon/(b-a)$, and

$$
U(P,f)-L(P,f)=\sum_{i=1}^n (M_i-m_i)\,\Delta x_i<\frac{\varepsilon}{b-a}\sum_{i=1}^n\Delta x_i=\varepsilon .
$$

**Every monotone function on $[a,b]$ is integrable**, even with infinitely many jumps. Let $f$ be increasing; it is bounded, since its values lie between $f(a)$ and $f(b)$. Use $n$ equal pieces. Then $m_i=f(x_{i-1})$ and $M_i=f(x_i)$, and the sum telescopes:

$$
U(P,f)-L(P,f)=\frac{b-a}{n}\sum_{i=1}^n\bigl(f(x_i)-f(x_{i-1})\bigr)=\frac{(b-a)\bigl(f(b)-f(a)\bigr)}{n}.
$$

This is below $\varepsilon$ for $n$ large. The decreasing case is the same with the signs exchanged.

**A bounded function that fails.** Let $f(x)=1$ for rational $x$ and $f(x)=0$ for irrational $x$, on $[0,1]$. Every piece of every partition contains both kinds of number, so $m_i=0$ and $M_i=1$. All lower sums are $0$, all upper sums are $1$, and the integral does not exist.

The exact boundary is known: a bounded function is Riemann integrable if and only if its set of discontinuities has [Lebesgue measure](../../real-analysis/measure-theory/lebesgue-measure.md) zero. We state this without proof. It includes both results above, and in particular allows finitely many discontinuities.

## Worked example: the parabola

Take $f(x)=x^2$ on $[0,1]$ with $n$ equal pieces, so $x_i=i/n$. The function increases, hence $M_i=i^2/n^2$ and $m_i=(i-1)^2/n^2$. With $\sum_{i=1}^n i^2=n(n+1)(2n+1)/6$,

$$
U_n=\frac{(n+1)(2n+1)}{6n^2},\qquad L_n=\frac{(n-1)(2n-1)}{6n^2}.
$$

For $n=10$ this gives $L_{10}=0.285$ and $U_{10}=0.385$; for $n=100$, $L_{100}=0.32835$ and $U_{100}=0.33835$. The gap is $U_n-L_n=1/n$, as the monotone formula predicts, and both sums tend to $1/3$. Therefore

$$
\int_0^1 x^2\,\dd x=\frac13 .
$$

The check is independent of any rule for antiderivatives: $1/3$ lies between $L_n$ and $U_n$ for each $n$, and no other number does.

## Riemann sums and basic properties

In practice one picks a point $t_i$ in each piece and computes the *Riemann sum* $S=\sum f(t_i)\,\Delta x_i$. As $m_i\le f(t_i)\le M_i$, it lies between $L(P,f)$ and $U(P,f)$, and so does the integral. For continuous $f$ the estimate above then gives $|S-\int_a^b f|<\varepsilon$ whenever all pieces are shorter than $\delta$, whatever the choice of $t_i$. With midpoints and $n=10$ the parabola gives $0.3325$, already within $0.001$ of the limit.

For integrable $f$ and $g$ on $[a,b]$ the following hold; the proofs manipulate the sums and are omitted here.

- **Linearity:** $\int_a^b(\alpha f+\beta g)=\alpha\int_a^b f+\beta\int_a^b g$ for real $\alpha,\beta$.
- **Additivity:** $\int_a^b f=\int_a^c f+\int_c^b f$ for $a<c<b$.
- **Monotonicity:** if $f\le g$ on $[a,b]$, then $\int_a^b f\le\int_a^b g$. In particular $m\le f\le M$ implies $m(b-a)\le\int_a^b f\le M(b-a)$.

## Common mistakes and what comes next

- **Forgetting boundedness.** If $f$ is unbounded, some supremum or infimum is infinite and the definition does not apply. The function $1/\sqrt{x}$ near $0$ needs an [improper integral](improper-integrals.md), which is a further limit.
- **Reading the integral as geometric area.** On $[-1,1]$ the integral of $x$ is $0$, while the area enclosed with the axis is $1$, the integral of $|x|$.
- **Testing one convenient sequence of points.** For the function that is $1$ on the rationals, equal pieces with rational sample points give Riemann sums equal to $1$ for every $n$, yet the function is not integrable.
- **Thinking that discontinuous means not integrable.** Changing a function at finitely many points alters neither its integrability nor its integral.

Computing sums by hand is laborious. The [fundamental theorem of calculus](fundamental-theorem-of-calculus.md) replaces it by a search for antiderivatives, and [numerical quadrature](../../numerical-analysis/core-algorithms/numerical-quadrature.md) refines the sums when no antiderivative is at hand. The [Lebesgue integral](../../real-analysis/measure-theory/lebesgue-integral.md) extends the idea to functions such as the failed example above.
