---
id: computer-graphics/images/image-filtering
title: Image filtering
summary: Blurring, sharpening and removing noise by replacing each pixel with a combination of its neighbours, with linear kernels and the nonlinear median.
prerequisites: [computer-graphics/images/digital-images-and-colour, analysis/fourier-analysis-and-transforms/convolution]
tags: [computer-graphics, images, filtering]
aliases: [filtraggio di immagini, filtri spaziali, image convolution]
references:
  - title: "Dive into Deep Learning: Convolutions for Images"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_convolutional-neural-networks/conv-layer.md
    license: CC-BY-SA-4.0
    note: Checked the sliding window sum, its distinction from convolution and the size of the output without padding.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Neighbouring pixels in a photograph tend to resemble each other, because most of them show the same surface. Noise from the sensor does not share this property: it varies from one pixel to the next. A filter uses the difference. It replaces each pixel by a value computed from a small window around it, so averaging the window suppresses what changes quickly and keeps what changes slowly. Other rules for combining the window do the opposite and exaggerate rapid changes, which makes a picture look sharper. The same small rule is applied at each position, and the choice of rule is the whole design.

## Linear filters

Let $I(x, y)$ be a grey image and $K(i, j)$ a small table of weights, the **kernel**, with $i$ and $j$ running from $-r$ to $r$. The filtered image is the discrete [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md)

$$
(I * K)(x, y) = \sum_{j=-r}^{r} \sum_{i=-r}^{r} K(i, j)\, I(x - i, y - j).
$$

The minus signs flip the kernel in both directions before it is laid over the image. Writing plus signs instead gives **cross-correlation**, which is what many image libraries and neural network layers compute. The two agree when the kernel is unchanged by a half turn, as the smoothing kernels below are. They differ by a sign for a kernel such as $(-1, 0, 1)$.

These filters are linear, so filtering a sum of images gives the sum of the filtered images, and they treat each position alike. The sum of the weights is the factor by which a constant region is multiplied: if $I = c$ throughout the window, the output is $c \sum K(i, j)$. A blur must keep flat areas unchanged, so its weights add up to 1. A kernel that detects changes should give zero on flat areas, so its weights add up to 0.

For a colour image each channel is filtered separately. When the filter is meant to imitate mixing of light, as in a defocus blur, the values should first be decoded to linear light, as explained in [digital images and colour](digital-images-and-colour.md).

## Blurring

The **box filter** gives equal weight to each pixel of the window. With $r = 1$ that is nine weights of $1/9$. The **Gaussian filter** gives more weight to the centre, with weights proportional to

$$
G(i, j) = e^{-(i^2 + j^2)/(2\sigma^2)},
$$

divided by their sum. The parameter $\sigma$, in pixels, sets the amount of blur. Weights beyond about $3\sigma$ are so small that the kernel is usually cut off there. A common small approximation is

$$
\frac{1}{16}\begin{pmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 1 \end{pmatrix}.
$$

Averaging reduces noise by an amount that can be calculated. If each pixel carries independent noise of variance $s^2$, the variance of the weighted sum is $s^2 \sum K(i, j)^2$. For the $3 \times 3$ box this is $9 \cdot (1/9)^2 s^2 = s^2/9$, so the standard deviation falls by a factor of 3. For the kernel above, the squares of the integers add up to $4 \cdot 1 + 4 \cdot 4 + 16 = 36$ and $36/256 \approx 0.141$, so the factor is $\sqrt{0.141} = 0.375$. The box removes more noise for its size, but it can leave visible horizontal and vertical structure.

The price of either is that edges become ramps. A linear blur cannot tell a noise spike from a real boundary.

## Separable kernels

The small kernel above is the product of a column $(1, 2, 1)/4$ and a row $(1, 2, 1)/4$. Such a kernel is **separable**: $K(i, j) = a(i)\,b(j)$. Substituting this into the sum lets the inner sum be done first:

$$
\sum_j b(j) \Bigl( \sum_i a(i)\, I(x - i, y - j) \Bigr).
$$

The bracket is a horizontal filter of row $y - j$, and the outer sum is a vertical filter of the result. An $n \times n$ kernel then costs $2n$ multiplications per pixel instead of $n^2$. For $n = 15$ that is 30 instead of 225. The Gaussian is separable because $e^{-(i^2+j^2)/(2\sigma^2)}$ is a product of a function of $i$ and a function of $j$. The box is separable too.

## Worked example: a noise spike beside an edge

The image has columns of value 10, 10, 10, 50, 50, so there is a vertical edge after the third column. One pixel in the second column has been corrupted to 100. The figure shows three filters applied to the nine interior pixels.

![A 5 by 5 image with an edge and one corrupted pixel, and the results of three 3 by 3 filters on its interior. The box spreads the spike over its neighbours and softens the edge. The Gaussian kernel does the same with more weight at the centre. The median removes the spike and leaves the edge where it was.](../../../figures/computer-graphics/images/box-gaussian-median.svg)

Take the corrupted pixel. Its window holds eight tens and one hundred. The box gives $(8 \cdot 10 + 100)/9 = 20$. The Gaussian kernel gives $(12 \cdot 10 + 4 \cdot 100)/16 = 32.5$, since the outer weights add up to 12. The spike is reduced but its remains are spread out: with the box, all three pixels in the left column of the result are 20 instead of 10. The edge has suffered as well. In the top right output pixel the window contains three tens and six fifties, so the box returns $330/9 \approx 36.7$ where the image had 50.

## The median filter

The **median filter** sorts the values in the window and outputs the middle one. For the corrupted pixel the sorted window is $10, 10, 10, 10, 10, 10, 10, 10, 100$, and the fifth value is 10. The spike has vanished, and its size does not matter: 100 or 255 would give the same answer.

The edge survives too. At a pixel beside a straight vertical edge the window has six values from the pixel's own side and three from the other, so the majority wins and the pixel keeps its side's value. This is the reason the median suits **impulse noise**, where a few pixels are completely wrong.

```python
def median3(img):
    h, w = len(img), len(img[0])
    return [[sorted(img[y + j][x + i] for j in (-1, 0, 1) for i in (-1, 0, 1))[4]
             for x in range(1, w - 1)] for y in range(1, h - 1)]

image = [[10, 10, 10, 50, 50] for _ in range(5)]
image[2][1] = 100
print(median3(image))
```

```output
[[10, 10, 50], [10, 10, 50], [10, 10, 50]]
```

The median is not linear, so it is not a convolution and has no kernel. It also has a weakness. A line one pixel wide occupies only three of the nine window positions, so the $3 \times 3$ median erases it.

## Sharpening

Subtracting a blurred copy from an image leaves the fine detail, and adding some of that detail back exaggerates it:

$$
S = I + \alpha\,(I - I * B),
$$

with $B$ a blur kernel and $\alpha > 0$ the strength. This is **unsharp masking**. As a single kernel it is $(1 + \alpha)\,\delta - \alpha B$, where $\delta$ is 1 at the centre and 0 elsewhere, and its weights add up to $1 + \alpha - \alpha = 1$, so flat areas are unchanged.

Apply it in one dimension to an edge $10, 10, 50, 50$ with $B = (1, 2, 1)/4$ and $\alpha = 1$. The blurred values at the two middle pixels are $(10 + 20 + 50)/4 = 20$ and $(10 + 100 + 50)/4 = 40$. The sharpened values are $10 + (10 - 20) = 0$ and $50 + (50 - 40) = 60$. The step has grown from 40 to 60, with an undershoot and an overshoot that appear as halos when $\alpha$ is large. Results outside the range 0 to 255 must be clamped. Sharpening also amplifies noise, and it cannot recover detail that the image does not contain.

## Borders and other traps

At the border the window hangs over the edge of the image. Computing only the positions where it fits shrinks an $H \times W$ image to $(H - 2r) \times (W - 2r)$, as in the figure. To keep the size, missing pixels must be invented: repeating the nearest pixel or reflecting the image are common choices, while filling with zeros darkens the rim.

Filtering in place is a frequent bug. The output must go to a separate array, or later windows will read pixels that have already been changed. Rounding between the two passes of a separable filter also loses accuracy, so intermediate results are better kept with extra precision.

## Frequencies, and what comes next

By the convolution theorem, filtering multiplies the image's spectrum by the transform of the kernel. A blur reduces high frequencies, which is why it is called a low-pass filter, and unsharp masking raises them. This view is needed for image resampling, where a blur has to come before shrinking. Edge detection uses kernels with weights adding up to zero. Convolutional neural networks use the same sliding window sum but learn the weights from data.
