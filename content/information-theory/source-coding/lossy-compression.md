---
id: information-theory/source-coding/lossy-compression
title: Lossy compression
summary: Discarding what matters least, from rate-distortion theory to transform coding of images and sound.
prerequisites: [information-theory/source-coding/source-coding-theorem, analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [information-theory, data-compression, signal-processing]
aliases: [compressione con perdita, teoria tasso-distorsione, rate-distortion theory]
references:
  - title: "Computer Networks: A Systems Approach, Multimedia Data"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/data/multimedia.rst
    license: CC-BY-4.0
    note: Checked the stages of JPEG, chrominance subsampling, quantisation tables, zigzag order, CD bit rate and the outline of MP3.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A photograph contains far more detail than anyone notices. Change the brightness of every pixel by one unit in 256 and no viewer will complain, but a lossless compressor must preserve all of that noise and pay for each bit of it. Lossy compression gives up the exact original in exchange for a much shorter file. Two questions then arise. How few bits are enough if a given amount of error is allowed? And which errors should be chosen? The first has an exact answer in information theory. The second depends on the signal and on who receives it, and is where most of the engineering lies.

## Rate and distortion

Let $x$ be a source symbol and $\hat x$ its reconstruction. A **distortion measure** $d(x, \hat x) \ge 0$ says how bad the substitution is. Two common choices are the squared error $(x - \hat x)^2$ for numbers, and $0$ or $1$ according to whether $\hat x = x$ for symbols. A lossy code has two figures of merit: its **rate** $R$, in bits per source symbol, and its **distortion** $D$, the average of $d$ per symbol.

For independent symbols with a common distribution $p(x)$, Shannon's **rate-distortion function** is

$$
R(D) = \min_{p(\hat x\mid x)\,:\;\mathbb E[d(X,\hat X)] \le D} I(X; \hat X)
$$

where $I$ is the [mutual information](../information-and-entropy/mutual-information.md): the reconstruction should tell as little as possible about the source while still being good enough. Under mild conditions, satisfied in particular by finite alphabets with finite distortions, every rate above $R(D)$ can be reached with distortion as close to $D$ as desired by coding long enough blocks, and no code of rate below $R(D)$ has distortion $D$ or less. With the $0$ or $1$ measure and $D = 0$ the reconstruction must equal the source, $I(X;X) = H(X)$, and we are back at the [source coding theorem](source-coding-theorem.md).

## Fair coin tosses

Let the source be a fair bit and $D$ the fraction of wrong bits allowed, with $D \le \tfrac12$. Write $H(D)$ for the entropy of a coin with probability $D$, and let $Z = X \oplus \hat X$ be the error, which is $1$ with probability at most $D$. Given $\hat X$, knowing $X$ is the same as knowing $Z$. Therefore

$$
I(X;\hat X) = H(X) - H(X\mid\hat X) = 1 - H(Z\mid\hat X) \ge 1 - H(Z) \ge 1 - H(D)
$$

because conditioning cannot increase entropy and the entropy of a coin grows up to probability $\tfrac12$. The bound is reached if $\hat X$ is a fair bit and $X = \hat X \oplus Z$ with $Z$ independent of $\hat X$ and equal to $1$ with probability exactly $D$; then $X$ is indeed fair. So

$$
R(D) = 1 - H(D), \qquad 0 \le D \le \tfrac12
$$

At $D = 0$ this gives one bit per toss. At $D = \tfrac12$ it gives zero, as it should: guessing "heads" every time is wrong half the time and needs no message.

Now compare real schemes at rate $\tfrac13$. The obvious one keeps one bit in three and lets the receiver guess the rest, which gives $D = \tfrac23\cdot\tfrac12 = \tfrac13$. A better one takes three bits and sends their majority, which the receiver writes three times. Of the eight triples, two are reproduced exactly and six have one wrong bit, so $D = \tfrac68\cdot\tfrac13 = \tfrac14$. The rate is the same and the errors are fewer, simply because blocks were coded together. The limit at rate $\tfrac13$ is the solution of $1 - H(D) = \tfrac13$, about $D = 0.174$. Put the other way round, distortion $\tfrac14$ would need only $1 - H(\tfrac14) = 0.189$ bits per toss instead of $0.333$.

![Rate against distortion for fair coin tosses. The solid curve is the rate-distortion function and nothing can operate in the shaded region below it. The dashed line is reached by dropping some bits and guessing them; sending majority votes of 3, 5 or 7 bits does better, but stays above the curve.](../../../figures/information-theory/source-coding/rate-distortion-fair-bits.svg)

## Quantisation

For signals with real values the basic lossy step is **quantisation**: divide by a step $\Delta$, round to the nearest integer $q$, and send $q$. The receiver puts back $q\Delta$. The error lies between $-\Delta/2$ and $\Delta/2$. If the values are spread smoothly over many steps, the error is nearly uniform in that interval and its mean square is

$$
\frac1\Delta\int_{-\Delta/2}^{\Delta/2} e^2\,\dd e = \frac{\Delta^2}{12}
$$

Halving $\Delta$ divides this by 4 and doubles the number of integers in use, which costs about one more bit per sample. Theory gives the same exchange rate. For independent Gaussian values of variance $\sigma^2$ with squared error, $R(D) = \tfrac12\log_2(\sigma^2/D)$ for $D \le \sigma^2$, so dividing $D$ by 4 costs exactly one bit. We quote this formula without proof. For $D \ge \sigma^2$ the rate is zero, since sending nothing and reconstructing the mean already has distortion $\sigma^2$.

## Transform coding, worked by hand

Neighbouring samples of an image or a sound are far from independent. Quantising each on its own spends bits on repeating what the neighbours said. The remedy is to change coordinates first, so that most of the signal falls into a few numbers.

The usual choice is the **discrete cosine transform** (DCT). For $N$ samples $x_0,\dots,x_{N-1}$,

$$
X_k = c_k\sum_{n=0}^{N-1} x_n\cos\frac{\pi(2n+1)k}{2N}, \qquad c_0 = \sqrt{\tfrac1N}, \quad c_k = \sqrt{\tfrac2N} \text{ for } k \ge 1
$$

Like the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) it measures how much of each frequency is present. Cosines alone suffice because the block is treated as if it continued in its own mirror image, and an even signal has no sine part. The mirror also avoids the jump that would appear at the edge if the block were simply repeated. With these factors the $N$ patterns are orthogonal and have unit length, so the transform is a rotation, possibly with a reflection. It loses nothing by itself, and squared error is the same measured on coefficients or on samples.

Take four neighbouring pixels, $101, 104, 112, 117$ (invented values). The four patterns have entries $\tfrac12$ for $k=0$ and $k=2$, up to sign, and $0.6533$ or $0.2706$ for $k=1$ and $k=3$:

$$
\begin{aligned}
X_0 &= \tfrac12(101 + 104 + 112 + 117) = 217\\
X_1 &= 0.6533\,(101 - 117) + 0.2706\,(104 - 112) = -12.62\\
X_2 &= \tfrac12(101 - 104 - 112 + 117) = 1\\
X_3 &= 0.2706\,(101 - 117) - 0.6533\,(104 - 112) = 0.90
\end{aligned}
$$

Quantise with $\Delta = 8$. The quotients $27.1, -1.58, 0.13, 0.11$ round to $27, -2, 0, 0$. The receiver uses the coefficients $216, -16, 0, 0$ and obtains $108 \pm 0.6533\cdot16$ and $108 \pm 0.2706\cdot16$, that is

$$
97.5,\quad 103.7,\quad 112.3,\quad 118.5
$$

The total squared error is $14.2$ and can be checked on the coefficients: $1^2 + 3.38^2 + 1^2 + 0.90^2$. Rounding the pixels directly with the same step would send four large integers, $13, 13, 14, 15$, for a squared error of $18$. The transform leaves one large integer, one small one and two zeros, and small numbers and runs of zeros are cheap to encode.

![Left: the four cosine patterns, the coefficient of each for the example and its value after division by 8 and rounding; only the two slowest survive. Right: the original pixels as dots and the reconstruction from the two surviving coefficients as squares.](../../../figures/information-theory/source-coding/transform-coding-four-samples.svg)

## Images and sound

JPEG applies this in two dimensions. The picture is separated into brightness and two colour components. The eye resolves colour less finely, so the colour components are often averaged over squares of $2\times2$ pixels, which already halves the data. Each component is cut into blocks of $8\times8$, and a DCT along rows and columns gives 64 coefficients per block. Each has its own step, generally larger for high frequencies, where errors are less visible. The integers are read along a zigzag path from low to high frequency, so that the zeros collect into long runs, and are finally compressed without loss, usually with [Huffman codes](huffman-coding.md).

Audio coders such as MP3 follow the same plan of transform, quantisation and lossless coding. Here the steps follow a model of hearing: a loud tone hides weaker sounds at nearby frequencies, so noise can be placed where it will be masked. Stereo sound on a CD takes $2 \times 44\,100 \times 16 \approx 1.41$ million bits per second; MP3 at $128\,000$ bits per second is 11 times smaller.

## Common mistakes

**Blaming the transform for the loss.** Apart from numerical rounding, the DCT is invertible. Information disappears in the quantiser, and in the averaging of colour.

**Equating small squared error with good quality.** Squared error treats all frequencies alike and the senses do not. A coder tuned to the eye may have a larger squared error and look better.

**Editing and saving repeatedly in a lossy format.** After changes such as cropping, the blocks no longer line up with the old ones and a new quantisation adds new error. Keep an original without loss.

**Applying it where every bit matters.** A program or a bank record with "small errors" is useless. For these there are the lossless methods, such as [dictionary compression](dictionary-compression.md).

**Reading $R(D)$ as a property of pictures.** It belongs to a probability model and a distortion measure. For photographs neither is known exactly, so the theory shows the shape of the trade-off rather than a limit in bytes.
