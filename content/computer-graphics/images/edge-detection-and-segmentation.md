---
id: computer-graphics/images/edge-detection-and-segmentation
title: Edge detection and segmentation
summary: Finding boundaries and regions in an image from gradients, thresholds and connected components, with the Sobel operator, the Canny detector and Otsu's threshold.
prerequisites: [computer-graphics/images/image-filtering, geometry/vector-and-tensor-calculus/gradient]
tags: [computer-graphics, images, computer-vision]
aliases: [rilevamento dei contorni, segmentazione di immagini]
references:
  - title: "Canny edge detector"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Canny_edge_detector
    license: CC-BY-SA-4.0
    note: Checked the five steps of the Canny detector, the rounding of the direction and the rule for weak and strong edges.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program that receives an image sees brightness values, not objects. Two complementary questions bring it closer to objects. Where does the brightness change abruptly? Those places often mark the outline of something, and finding them is **edge detection**. Which pixels belong together? Dividing the image into regions is **segmentation**. An edge detector looks for differences between neighbours, and a segmentation method looks for similarity. Neither knows what an object is, so a shadow can produce a strong edge and a person in a striped shirt can fall into many regions.

## The gradient of an image

Treat the image as a function $I(x, y)$ of position, with $y$ growing downwards. Its [gradient](../../geometry/vector-and-tensor-calculus/gradient.md) $(\partial I/\partial x, \partial I/\partial y)$ points in the direction of fastest increase in brightness, and its length is the rate of that increase. At a boundary the gradient is long and perpendicular to the boundary.

On a grid the derivatives have to be estimated from differences, such as $\bigl(I(x+1, y) - I(x-1, y)\bigr)/2$. A difference amplifies noise, so it is usual to combine it with some averaging along the perpendicular direction. The **Sobel operator** does this with two kernels, applied here as sliding sums without flipping:

$$
S_x = \begin{pmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{pmatrix}, \qquad
S_y = \begin{pmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{pmatrix}.
$$

Each is a central difference in one direction multiplied by the blur $(1, 2, 1)$ in the other. The weights of each add up to zero, so flat areas give zero. On a ramp $I = m x$ the first kernel returns $(1 + 2 + 1) \cdot 2m = 8m$, so dividing by 8 would give the true slope. The factor is usually left in, and thresholds are chosen accordingly.

From the responses $G_x$ and $G_y$ one computes the magnitude and direction

$$
G = \sqrt{G_x^2 + G_y^2}, \qquad \theta = \operatorname{atan2}(G_y, G_x).
$$

**Example.** Take the neighbourhood

$$
\begin{pmatrix} 10 & 10 & 80 \\ 10 & 80 & 80 \\ 80 & 80 & 80 \end{pmatrix},
$$

a diagonal boundary with the bright side at the lower right. Then $G_x = (80 - 10) + 2(80 - 10) + (80 - 80) = 210$, and by symmetry $G_y = (80 + 160 + 80) - (10 + 20 + 80) = 210$. The magnitude is $210\sqrt 2 \approx 297$ and the direction is $45°$. With $y$ downwards this points to the lower right, towards the bright side and across the boundary.

## From gradient to thin edges

Marking the pixels where $G$ exceeds a threshold is the simplest detector. It has two faults. A blurred boundary has a large gradient over several pixels, so the marked edges are thick. And no single threshold suits a whole image: a high one breaks outlines into pieces, and a low one admits noise. The **Canny detector**, published by John Canny in 1986, addresses both.

1. Smooth with a Gaussian, because differences amplify noise.
2. Compute $G$ and $\theta$, for example with Sobel kernels.
3. **Non-maximum suppression.** Round $\theta$ to the nearest of the horizontal, vertical and two diagonal directions, and compare $G$ with the two neighbours along that direction. Keep the pixel if neither is larger, breaking a tie between equal neighbours in favour of one of them. This thins the edge, because the comparison is made across it.
4. **Two thresholds.** Values at or above a high threshold are strong, and values between the low and the high one are weak. The rest are dropped.
5. **Hysteresis.** Keep a weak pixel only if a chain of neighbouring weak pixels connects it to a strong one.

A row across a vertical edge shows step 3. Let every row of the image be $10, 10, 10, 20, 80, 100, 100$. At an interior pixel $G_x$ is four times the difference between the right and left neighbours, and $G_y = 0$. The five interior magnitudes are $0, 40, 280, 320, 80$. A threshold of 60 would mark three pixels. Suppression keeps one, the pixel with 320, since $280 < 320$ and $80 < 320$.

Step 5 rests on the observation that real outlines are continuous while noise is scattered. A faint stretch of outline survives if it continues a clear one, and an equally faint isolated speck does not.

![An invented image of a bright square with a fading right side and one faint speck, its Sobel magnitude, and the edge pixels. S marks strong pixels, w marks weak pixels kept because a chain of neighbours joins them to a strong one, and x marks weak pixels rejected as isolated.](../../../figures/computer-graphics/images/sobel-and-hysteresis.svg)

## Regions by thresholding

When an object is uniformly brighter or darker than its background, comparing each pixel with a threshold $t$ separates the two. The histogram, which counts how many pixels have each value, then shows two humps, and $t$ belongs between them.

**Otsu's method** picks $t$ automatically. Let the threshold split the pixels into a class with fraction $w_0$ of the pixels and mean $\mu_0$, and another with fraction $w_1$ and mean $\mu_1$. Choose $t$ to maximise the variance between the classes,

$$
\sigma_b^2(t) = w_0\, w_1\, (\mu_0 - \mu_1)^2 .
$$

This is a sensible goal because the total variance of the image is the sum of $\sigma_b^2$ and the average variance inside the classes. To see it, note that the variance inside a class plus the squared distance of its mean from the overall mean $\mu$ is the average squared distance of that class from $\mu$. Weighting by $w_0$ and $w_1$ gives the total variance on one side, and on the other the inner variance plus $w_0(\mu_0 - \mu)^2 + w_1(\mu_1 - \mu)^2$. Substituting $\mu = w_0\mu_0 + w_1\mu_1$, so that $\mu_0 - \mu = w_1(\mu_0 - \mu_1)$ and $\mu_1 - \mu = -w_0(\mu_0 - \mu_1)$, reduces the last sum to $w_0 w_1(w_1 + w_0)(\mu_0 - \mu_1)^2 = \sigma_b^2$. The total does not depend on $t$, so maximising the spread between classes also minimises the spread within them.

```python
def otsu(pixels):
    best = None
    for t in sorted(set(pixels))[:-1]:
        low = [p for p in pixels if p <= t]
        high = [p for p in pixels if p > t]
        gap = sum(low) / len(low) - sum(high) / len(high)
        spread = len(low) * len(high) / len(pixels) ** 2 * gap ** 2
        print(t, round(spread, 1))
        if best is None or spread > best[0]:
            best = (spread, t)
    return best[1]

print("threshold", otsu([10, 10, 10, 20, 20, 20, 60, 80, 80, 90]))
```

```output
10 385.7
20 937.5
60 804.8
80 277.8
threshold 20
```

For $t = 20$ the classes have 6 and 4 pixels with means 15 and 77.5, and $0.6 \cdot 0.4 \cdot 62.5^2 = 937.5$, the largest value. The pixels up to 20 become background and the rest object.

## From mask to separate objects

A threshold gives a yes or no for each pixel. To count objects, group the yes pixels into **connected components**: two pixels belong to the same component if a path of yes pixels joins them, each step going to a neighbour. The image is then a graph with one vertex per yes pixel, and a graph search from each unlabelled pixel labels its whole component in time proportional to the number of pixels.

The meaning of neighbour matters. With 4-connectivity a pixel touches those above, below, left and right. With 8-connectivity the diagonals count too. Two pixels that touch at a corner are two objects under the first rule and one under the second.

**Region growing** uses the same search without a global threshold. It starts at a seed pixel and adds neighbours whose value is close to the region's. It adapts to local brightness, but a single gap in a boundary lets the region leak through.

## Limits and common mistakes

**Uneven lighting.** If one side of a page lies in shadow, its paper may be darker than the ink on the lit side, and then no global threshold works. An adaptive threshold compares each pixel with the mean of its surroundings instead.

**Expecting closed curves.** Edge detectors return pixels, and the outlines can have gaps. Regions have closed boundaries by construction, but these may be in the wrong place.

**Overflow.** Sobel responses reach $4 \cdot 255 = 1020$ and can be negative, so storing them in unsigned bytes destroys them.

**Too much smoothing.** A large $\sigma$ removes noise but shifts edges, rounds corners and merges boundaries that are close together.

**Assuming two humps.** Otsu's method returns a threshold for any image with at least two values, even when there is only one kind of thing in it.

## Connections

The smoothing and difference kernels come from [image filtering](image-filtering.md). Convolutional neural networks often learn kernels resembling edge detectors in their first layer, and networks for semantic segmentation assign a class such as road or person to each pixel, which goes beyond what brightness and gradients can tell.
