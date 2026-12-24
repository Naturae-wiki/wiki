---
id: medical-physics/medical-physics/medical-image-processing
title: "Medical image processing"
summary: "Reconstruction, filtering, segmentation and registration techniques applied to medical images."
prerequisites: [medical-physics/medical-physics/x-ray-imaging-and-ct]
tags: [medical-physics, image-processing, reconstruction, segmentation, registration, mutual-information]
aliases: [elaborazione di immagini mediche, segmentazione di immagini, registrazione di immagini]
references:
  - title: "Metrics for evaluating 3D medical image segmentation: analysis, selection, and tool"
    author: "A. A. Taha, A. Hanbury"
    url: "https://doi.org/10.1186/s12880-015-0068-x"
    license: "CC-BY-4.0"
    note: "Definitions of the Dice and Jaccard indices, Hausdorff distance and volumetric similarity, and what each fails to see."
  - title: "A Review of Medical Image Registration for Different Modalities"
    author: "F. Darzi, T. Bocklitz"
    url: "https://doi.org/10.3390/bioengineering11080786"
    license: "CC-BY-4.0"
    note: "Rigid, affine and non-linear transformations, landmark and intensity methods, mutual information for different modalities."
  - title: "Technological Advances in SPECT and SPECT/CT Imaging"
    author: "Y. Bouchareb and others"
    url: "https://doi.org/10.3390/diagnostics14131431"
    license: "CC-BY-4.0"
    note: "Iterative reconstruction compared with filtered back-projection with respect to noise."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A scanner does not deliver a picture. It delivers numbers, which must be turned into an image, cleaned, divided into organs and lined up with other images before anyone can measure a tumour or plan a treatment. Each step answers a plain question. **Reconstruction**: which image would have produced these data? **Filtering**: what is signal and what is noise? **Segmentation**: which pixels belong to this organ? **Registration**: which point here is the same point there? The picture to keep in mind is map-making from survey notes. Every step improves the map for one purpose, and every step can also introduce an error that looks like a finding. This page takes the four steps in order, each with a small example that can be checked by hand.

A digital image is an array of values $f_{ij}$, one per **pixel** (or **voxel** in three dimensions), with a known spacing in millimetres. Forgetting the spacing is a classic mistake: ten voxels are not a length.

## Reconstruction

In CT each measurement is a sum along a ray. Writing the unknown image as a list of pixel values $f_j$, and $A_{ij}$ for the length of ray $i$ inside pixel $j$, all measurements together read

$$
p_i = \sum_j A_{ij} f_j .
$$

Filtered back-projection, derived in [X-ray imaging and CT](x-ray-imaging-and-ct.md), inverts the continuous version of this in one formula. **Iterative** methods instead start from a guess and correct it until the predicted data agree with the measured ones.

**Worked example 1.** An unknown $2\times2$ image has row sums $5$ and $9$ and column sums $4$ and $10$. Start from zero and share each error equally among the pixels of its ray.

1. Rows: $5/2$ in each pixel of the first, $9/2$ in the second, giving $\begin{pmatrix}2.5&2.5\\4.5&4.5\end{pmatrix}$.
2. Its column sums are $7$ and $7$. The errors are $4 - 7 = -3$ and $10 - 7 = +3$, so add $-1.5$ to the first column and $+1.5$ to the second: $\begin{pmatrix}1&4\\3&6\end{pmatrix}$.

All four sums now agree. **But is this the image?** Add $c\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ for any $c$: every row and column sum is unchanged. Two views cannot decide, and the method has simply returned one of infinitely many solutions. More angles remove the ambiguity. Where data are missing or noisy, iterative methods add *prior knowledge*, for example that neighbouring pixels are usually similar. The more the prior contributes, the more the image shows what was expected.

## Filtering

A linear filter replaces each pixel by a weighted mean of its neighbours, $g_{ij} = \sum_{kl} w_{kl} f_{i-k,\,j-l}$, a discrete [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md). With $\sum w_{kl} = 1$, uniform regions keep their value.

Suppose each pixel carries independent noise of standard deviation $\sigma$. Variances of independent terms add, so

$$
\sigma_g^2 = \sigma^2 \sum_{kl} w_{kl}^2 .
$$

For a Gaussian filter of width $s$ (in pixels, not much below $1$) the sum can be replaced by an integral:

$$
\sum w^2 \approx \iint \left(\frac{e^{-r^2/2s^2}}{2\pi s^2}\right)^2 \dd x\,\dd y = \frac{1}{4\pi^2 s^4}\,\pi s^2 = \frac{1}{4\pi s^2}
\quad\Longrightarrow\quad \sigma_g = \frac{\sigma}{2\sqrt{\pi}\,s} .
$$

For $s = 1$ the noise falls to $0.28\,\sigma$. **Limits:** as $s$ grows the noise falls as $1/s$, but blurs add in quadrature, so an edge already blurred by $s_0$ becomes $\sqrt{s_0^2 + s^2}$ wide. The formula gives nonsense for $s \to 0$, where a filter confined to one pixel leaves $\sigma_g = \sigma$; there the integral no longer represents the sum. The noise of a real CT image is correlated between pixels, so the actual gain differs.

Other filters make other bargains. A **median** filter replaces a pixel by the middle value of its neighbourhood. It removes isolated wrong pixels and keeps straight edges, but it deletes details smaller than half of its window. Sharpening filters do the opposite of smoothing and amplify noise.

## Segmentation

The simplest method is a **threshold**. Two tissues have true values $40$ and $100$, with noise $\sigma = 30$ and equally many pixels. By symmetry the best threshold is halfway, at $70$, one standard deviation from each. A normal variable exceeds its mean by more than one standard deviation with probability $0.16$, so $16\,\%$ of the pixels are assigned wrongly.

After the filter above, $\sigma_g = 8.5$, the threshold is $30/8.46 = 3.5$ standard deviations away, and the error is $0.02\,\%$.

![Left: two overlapping bell curves centred at 40 and 100 with noise 30, and below them the same two curves with noise 8.5 after smoothing, clearly separated by the dashed threshold at 70. Errors fall from 16 per cent to 0.02 per cent. Right: two overlapping regions on a pixel grid. 67 pixels belong to both, 22 only to the reference and 22 only to the computed region, giving a Dice index of 0.75 and a Jaccard index of 0.60.](../../../figures/medical-physics/medical-physics/smoothing-threshold-and-overlap.svg)

This holds deep inside each tissue. Near the boundary the filter mixes the two, which is the price.

**Choosing the threshold automatically.** *Otsu's method* tries every threshold. It splits the pixels into classes with fractions $w_0, w_1$, means $\mu_0, \mu_1$ and variances $\sigma_0^2, \sigma_1^2$. The overall mean is $\mu = w_0\mu_0 + w_1\mu_1$. Writing $f - \mu = (f - \mu_k) + (\mu_k - \mu)$ in class $k$ and averaging the square, the cross term vanishes and

$$
\sigma_\text{total}^2 = \underbrace{w_0\sigma_0^2 + w_1\sigma_1^2}_{\text{within classes}} + \underbrace{w_0w_1(\mu_0 - \mu_1)^2}_{\text{between classes}} ,
$$

where the last term uses $\mu_0 - \mu = w_1(\mu_0 - \mu_1)$ and $\mu_1 - \mu = -w_0(\mu_0 - \mu_1)$. The total does not depend on the threshold, so making the classes as uniform as possible is the same as making $w_0w_1(\mu_0 - \mu_1)^2$ as large as possible.

Thresholds ignore position. Other methods grow a region from a seed, fit a smooth contour, deform a labelled atlas, or use a neural network trained on images outlined by experts.

**Measuring the result.** Against a reference outline, count the pixels in both (TP), only in the computed region (FP) and only in the reference (FN):

$$
\text{Dice} = \frac{2\,\text{TP}}{2\,\text{TP} + \text{FP} + \text{FN}}, \qquad \text{Jaccard} = \frac{\text{TP}}{\text{TP} + \text{FP} + \text{FN}} .
$$

Dividing one by the other gives $\text{Dice} = 2J/(1 + J)$, so Dice is never the smaller. They rank results alike; quoting one without naming it misleads.

**Worked example 2: size matters.** An outline lies $1\unit{mm}$ inside the true surface of a sphere of radius $r$. The computed volume is a fraction $q = (1 - 1/r)^3$ of the true one, with no false positives, so $\text{Dice} = 2q/(1+q)$. For $r = 20\unit{mm}$ this is $0.92$, and for $r = 5\unit{mm}$ only $0.68$. The same error of $1\unit{mm}$ looks fine on a large organ and poor on a small lesion. A distance measure, such as the **Hausdorff distance**, the largest gap between the outlines, shows $1\unit{mm}$ in both cases.

## Registration

Registration finds the transformation that carries one image on to another. It may be **rigid** (rotation and shift, suitable for the head), **affine** (also scaling and shear) or **deformable** (for organs that change shape).

**With landmarks.** Given matching points $\mathbf p_i$ and $\mathbf q_i$, find the rotation $R$ and shift $\mathbf t$ that minimise $\sum|R\mathbf p_i + \mathbf t - \mathbf q_i|^2$. Setting the derivative with respect to $\mathbf t$ to zero gives $\mathbf t = \bar{\mathbf q} - R\bar{\mathbf p}$: the centroids must coincide. With $\mathbf p' = \mathbf p - \bar{\mathbf p}$ and $\mathbf q' = \mathbf q - \bar{\mathbf q}$, lengths do not change under rotation, so what remains is to maximise

$$
\sum (R\mathbf p'_i)\cdot\mathbf q'_i = \cos\theta\sum \mathbf p'_i\cdot\mathbf q'_i + \sin\theta\sum (p'_{x}q'_{y} - p'_{y}q'_{x})_i ,
$$

in two dimensions. The derivative vanishes when $\tan\theta$ is the second sum divided by the first.

**Worked example 3.** Points $(0,0)$, $(40,0)$, $(0,30)\unit{mm}$ are found at $(5.0,-3.0)$, $(44.4, 3.9)$, $(-0.2, 26.5)\unit{mm}$. The centroids are $(13.33, 10.00)$ and $(16.40, 9.13)$. The sums are $1641$ and $288.7\unit{mm^2}$, so $\theta = \arctan 0.1759 = 9.98°$ and $\mathbf t = (5.0, -3.0)\unit{mm}$. The points were made with $10°$ and $(5,-3)$, then rounded to $0.1\unit{mm}$, and the largest remaining distance is $0.03\unit{mm}$.

**With intensities.** For two images of the same kind, one can minimise the squared difference of the values. This fails between CT and MRI, where bone is bright in one and dark in the other. The **mutual information**

$$
\text{MI} = \sum_{a,b} P(a,b)\,\log_2\frac{P(a,b)}{P(a)\,P(b)}
$$

asks only whether the value in one image *predicts* the value in the other. Here $P(a,b)$ is the fraction of positions with value $a$ in the first and $b$ in the second.

**Check.** Take two-valued images, half and half, the second an exact negative of the first. Aligned, $P(0,1) = P(1,0) = \tfrac12$ and the others are zero, so $\text{MI} = 2\times\tfrac12\log_2\frac{1/2}{1/4} = 1$ bit, the maximum, although the squared difference is as large as it can be. If misaligned so that all four pairs are equally frequent, every logarithm is $\log_2 1 = 0$ and $\text{MI} = 0$.

## Common mistakes and limits

- **"A smoother image contains more information."** Filtering discards information; it can only make what remains easier to see. The raw data are kept.
- **"Interpolation raises resolution."** More pixels do not add detail that was not measured.
- **"A high Dice index means a correct outline."** It is an average over the volume and can hide a local error next to a critical organ. The reference is itself drawn by people who differ.
- **"Registered means identical."** A small landmark error does not guarantee a small error elsewhere. Deformable methods can produce smooth, plausible and wrong matches.
- **Validity.** A method tested on one scanner or population may fail on another. Results that affect care must be checked by qualified staff; this page is not medical advice.

## Connections

The page starts from the slices of [X-ray imaging and CT](x-ray-imaging-and-ct.md). The [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) shows filters as changes of frequency content, and the [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) sets the finest detail a pixel spacing can carry. *PET and SPECT* derives a reconstruction method for noisy counts. *Photon radiotherapy* and *Hadron therapy* depend on segmentation and registration for every treatment plan.
