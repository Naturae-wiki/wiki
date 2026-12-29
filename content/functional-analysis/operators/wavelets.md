---
id: functional-analysis/operators/wavelets
title: "Wavelets"
summary: "Bases of short oscillations at every scale and position, built from multiresolution analysis, with the Haar example."
prerequisites: [analysis/distributions-and-function-spaces/hilbert-spaces, analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [wavelets, orthonormal-bases, multiresolution-analysis]
aliases: ["ondine", "ondicelle", "wavelet di Haar"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/linalg/inner-form.tex and fourier.tex: orthonormal bases of Hilbert spaces only. The Haar statements are proved on this page; the wavelet theory is not in this source"
  - title: "Haar wavelet"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Haar_wavelet"
    license: "CC-BY-SA-4.0"
    note: "Supports, integral 0 and norm 1 of the Haar functions, nesting argument for orthogonality, orthonormal basis of L2 of the line. Read as text without formulas."
  - title: "Multiresolution analysis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Multiresolution_analysis"
    license: "CC-BY-SA-4.0"
    note: "Nested spaces, dense union, zero intersection, scaling function, W0 as complement of V0 in V1, resulting wavelet basis. Read as text without formulas."
---

A musical score says which note is played and when. The Fourier transform of a recording says only which frequencies occur in the whole piece: the timing is hidden in the phases. A wavelet expansion is closer to the score. It breaks a function into short oscillations, each with its own position and its own duration, so that a sudden click affects a few terms near the click rather than every term. All these building blocks are copies of a single function, shifted and squeezed.

## Dilations and translations

Work in the [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md) $L^2(\mathbb{R})$ with $\langle f,g\rangle=\int_{\mathbb{R}} f\,\overline{g}\,\dd x$. For a function $\psi\in L^2(\mathbb{R})$ and integers $j,k$ define
$$
\psi_{j,k}(x)=2^{j/2}\,\psi(2^jx-k).
$$
The integer $j$ sets the scale: increasing it by one halves the width. The integer $k$ sets the position, in steps of $2^{-j}$. The factor $2^{j/2}$ keeps the norm unchanged, since the substitution $y=2^jx-k$ gives $\|\psi_{j,k}\|=\|\psi\|$.

**Definition.** The function $\psi$ is an *orthonormal wavelet* if the family $\{\psi_{j,k}:j,k\in\mathbb{Z}\}$ is an orthonormal basis of $L^2(\mathbb{R})$.

Every $f\in L^2(\mathbb{R})$ then equals $\sum_{j,k}\langle f,\psi_{j,k}\rangle\psi_{j,k}$, with convergence in norm, and $\|f\|^2=\sum_{j,k}|\langle f,\psi_{j,k}\rangle|^2$.

The [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) shows what dilation does. With $\hat f(\omega)=\int f(x)e^{-i\omega x}\,\dd x$, the same substitution gives
$$
\hat\psi_{j,k}(\omega)=2^{-j/2}e^{-i\omega k2^{-j}}\,\hat\psi(2^{-j}\omega).
$$
Narrow wavelets therefore occupy wide frequency bands, placed at high frequency, while broad wavelets occupy narrow bands at low frequency.

## The Haar wavelet is a basis

The simplest example is the Haar function: $\psi=1$ on $[0,\tfrac12)$, $\psi=-1$ on $[\tfrac12,1)$, and $\psi=0$ elsewhere. The support of $\psi_{j,k}$ is the dyadic interval $I_{j,k}=[k2^{-j},(k+1)2^{-j})$.

**Theorem.** The Haar function is an orthonormal wavelet.

*Proof of orthonormality.* Clearly $\|\psi\|=1$, so each $\psi_{j,k}$ has norm one. Two members with the same $j$ and different $k$ have disjoint supports. If $j<j'$, the interval $I_{j',k'}$ either misses $I_{j,k}$ or lies inside one half of it, because the endpoints and the midpoint of $I_{j,k}$ are multiples of $2^{-j'}$, so none of them lies in the interior of $I_{j',k'}$. In the second case $\psi_{j,k}$ is constant on $I_{j',k'}$, and $\psi_{j',k'}$ has integral zero, so the inner product is zero.

*Proof of completeness.* Let $V_j$ be the set of functions in $L^2(\mathbb{R})$ that are constant on every $I_{j,k}$, $k\in\mathbb{Z}$. The orthogonal projection $P_jf$ of $f$ on $V_j$ replaces $f$ on each $I_{j,k}$ by its average there. Now $I_{j,k}$ is the union of two halves, and a function with values $a$ and $b$ on the halves equals
$$
\frac{a+b}{2}\ \text{ on } I_{j,k}\quad\text{plus}\quad \frac{a-b}{2}\,\bigl(\psi\text{-shaped step on } I_{j,k}\bigr).
$$
Applied to $P_{j+1}f$, this says
$$
P_{j+1}f=P_jf+\sum_k\langle f,\psi_{j,k}\rangle\psi_{j,k}.
$$
Adding these identities from $j=-J$ to $J-1$ leaves $P_Jf-P_{-J}f$ as a sum of Haar terms. Two limits finish the proof.

First, $P_Jf\to f$ as $J\to\infty$. If $f$ is continuous with compact support, it is uniformly continuous, so its averages over intervals of length $2^{-J}$ converge to it uniformly, on a fixed bounded set. Such functions are dense in $L^2(\mathbb{R})$ and $\|P_J\|\le1$, so the limit holds for every $f$.

Second, $P_{-J}f\to0$. Again take $f$ bounded by $C$ and supported in $[-R,R]$, with $2^J\ge R$. Only two intervals of length $2^J$ meet the support, apart from a possible endpoint, and on each the average is at most $CR2^{-J}$. Hence $\|P_{-J}f\|^2\le2\cdot2^J\cdot C^2R^22^{-2J}\to0$, and density extends this to every $f$. So $f$ is a limit of finite or norm-convergent Haar sums. $\blacksquare$

![Three members of the Haar basis: the function $\psi$, a copy half as wide, and a copy a quarter as wide. Each has norm one, so narrower copies are taller.](../../../figures/functional-analysis/operators/haar-wavelets.svg)

## Multiresolution analysis

The proof used a ladder of spaces, and the ladder can be separated from the Haar function. A *multiresolution analysis* is a sequence of closed subspaces $V_j\subset V_{j+1}$ of $L^2(\mathbb{R})$, $j\in\mathbb{Z}$, such that

1. the union of the $V_j$ is dense and their intersection is $\{0\}$;
2. $f(x)$ belongs to $V_j$ exactly when $f(2x)$ belongs to $V_{j+1}$;
3. there is a *scaling function* $\varphi\in V_0$ whose integer translates $\varphi(x-k)$ form an orthonormal basis of $V_0$.

For Haar, $\varphi$ is the indicator function of $[0,1)$. Since $\varphi\in V_0\subset V_1$, there are coefficients $h_k$ with
$$
\varphi(x)=\sqrt2\sum_kh_k\,\varphi(2x-k),\qquad \sum_k|h_k|^2=1 .
$$
Let $W_j$ be the orthogonal complement of $V_j$ in $V_{j+1}$. The space $V_j$ holds the picture at resolution $2^{-j}$, and $W_j$ holds the detail needed to reach the next resolution. A standard theorem, stated here without proof, says that
$$
\psi(x)=\sqrt2\sum_k(-1)^k\,\overline{h_{1-k}}\,\varphi(2x-k)
$$
has integer translates forming an orthonormal basis of $W_0$, so that $\psi$ is an orthonormal wavelet. For Haar, $h_0=h_1=1/\sqrt2$, and the formula gives $\varphi(2x)-\varphi(2x-1)$, which is the Haar function, as it should be.

## A worked example

Let $f$ be zero outside $[0,1)$ and take the values $9,7,3,5$ on the four successive quarters. Average in pairs: $8$ and $4$. Average again: $6$. The coefficients are
$$
\langle f,\varphi\rangle=6,\qquad \langle f,\psi_{0,0}\rangle=\frac{8-4}{2}=2,\qquad
\langle f,\psi_{1,0}\rangle=\frac{\sqrt2(9-7)}{4}=\frac{\sqrt2}{2},\qquad
\langle f,\psi_{1,1}\rangle=\frac{\sqrt2(3-5)}{4}=-\frac{\sqrt2}{2}.
$$
On the first quarter the reconstruction reads $6+2+\sqrt2\cdot\frac{\sqrt2}{2}=9$, as required. The energy also agrees: $\|f\|^2=(81+49+9+25)/4=41$, and $36+4+\tfrac12+\tfrac12=41$. Repeated averaging and differencing of this kind is the *fast wavelet transform*. For $N$ samples, with $N$ a power of two, it needs $N-1$ pair steps, since each step removes one average.

Small detail coefficients can be dropped. If $|f(x)-f(y)|\le K|x-y|$ on $I_{j,k}$, comparing the two halves point by point gives
$$
|\langle f,\psi_{j,k}\rangle|\le 2^{j/2}\cdot K2^{-j-1}\cdot2^{-j-1}=\tfrac14K\,2^{-3j/2}.
$$
Smooth stretches thus produce tiny coefficients at fine scales, and unusually large ones at fine scales point to a jump or a steep change nearby. This is the basis of compression.

## Common mistakes and where it leads

- **"Functions of zero mean cannot build a function of nonzero mean."** They can, in $L^2$. The indicator function of $[0,1)$ has coefficients $2^{-m/2}$ on $\psi_{-m,0}$, $m\ge1$, whose squares add up to $1$. After $M$ terms the error is $2^{-M}$ on $[0,2^M)$. Its $L^2$ norm is $2^{-M/2}\to0$, while its integral stays equal to $1$. Convergence in $L^2$ does not control the integral over an unbounded line.
- **Forgetting the scaling function.** If the sum starts at a coarsest scale, as in the example, the averages must be kept along with the details.
- **Expecting perfect localisation.** The Haar function is sharply localised in position, but it jumps, and its Fourier transform decays only like $1/|\omega|$. Smoother wavelets trade a wider support for better decay in frequency.
- **Reading $j$ backwards.** Some books use $2^{-j}$ in place of $2^j$, so check which direction is fine.

Compare this with [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md), whose basis functions are spread over the whole period, and with the [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md), where the spaces are cut out by frequency. Further steps are the *Daubechies wavelets*, which are compactly supported and smoother than Haar, and the *continuous wavelet transform*.
