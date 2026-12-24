---
id: computer-graphics/images/digital-images-and-colour
title: Digital images and colour
summary: Pictures as grids of samples, colours as three numbers, and why brightness is stored on a nonlinear scale that must be undone before doing arithmetic with light.
prerequisites: [computer-architecture/digital-logic/binary-and-hexadecimal-numbers]
tags: [computer-graphics, images, colour]
aliases: [immagini digitali, spazi di colore, correzione gamma]
references:
  - title: "sRGB"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/SRGB
    license: CC-BY-SA-4.0
    note: Checked the shape and breakpoint of the transfer function, the luminance weights and the closer spacing of codes near black.
  - title: "Ray Tracing in One Weekend"
    author: Peter Shirley, Trevor David Black, Steve Hollasch
    url: https://github.com/RayTracing/raytracing.github.io/blob/release/books/RayTracingInOneWeekend.html
    license: CC0-1.0
    note: Checked the difference between linear and gamma space and the square root approximation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A digital image is a table of numbers. Lay a grid over a scene, record how much light arrives at each grid position, round each measurement to one of a fixed set of values, and what remains is a finite list of integers that a computer can store, copy and change. Two questions decide what those integers mean. How do a few numbers describe a colour? And how does a stored number relate to an amount of light? The second has a surprising answer: in most image files the number is not proportional to the light, so doubling the number does not double the light.

## Pixels, resolution and memory

An image of width $W$ and height $H$ is a function that gives a value to each pair of integers $(x, y)$ with $0 \le x < W$ and $0 \le y < H$. Each position is a **pixel**. In many file formats and programs $x$ grows to the right and $y$ grows downwards from the top left corner, which is the convention on this page.

Two separate losses occur when a scene becomes an image. **Sampling** keeps the light at finitely many positions, so detail finer than the grid is lost. **Quantisation** rounds each value to finitely many levels. With $b$ bits there are $2^b$ levels, so the usual 8 bits give the integers from 0 to 255.

A colour pixel usually holds three such values, called **channels**. An uncompressed image therefore needs $W \cdot H \cdot c \cdot b$ bits for $c$ channels. A picture of $1920 \times 1080$ pixels with three 8-bit channels takes $1920 \cdot 1080 \cdot 3 = 6\,220\,800$ bytes, about 6.2 megabytes. Image files are often far smaller because they are compressed.

In memory the rows are commonly stored one after the other. If a row occupies exactly $3W$ bytes, channel $k$ of pixel $(x, y)$ is at offset $3(yW + x) + k$. Some formats add padding bytes at the end of each row, and then the true row length has to replace $3W$.

## Colour as three numbers

Light is a mixture of wavelengths, and describing it completely would need the power at each one. Three numbers are enough for display because, in daylight conditions, normal human colour vision relies on three types of cone cell. Two lights that excite the three types equally look the same under the same viewing conditions, even if their wavelengths differ. A screen exploits this by mixing red, green and blue light.

An **RGB colour** gives the amounts of the three primaries. Mixing is additive: red and green light together give yellow, and all three at full strength give white. Web pages write the three bytes in [hexadecimal](../../computer-architecture/digital-logic/binary-and-hexadecimal-numbers.md), two digits per channel, so `#FF8000` means red 255, green 128, blue 0, an orange.

The triple has a meaning only when the primaries and the white point are specified. A set of such specifications is a **colour space**. The common default for the web is sRGB. The same triple in a space with more saturated primaries is a different colour, and a real display cannot produce every visible colour with three fixed primaries.

Other spaces rearrange the same information. HSV describes a colour by hue, saturation and value, which suits a colour picker. Spaces such as YCbCr separate a brightness-like channel from two colour-difference channels, which suits compression, because the eye resolves fine detail less well in colour than in brightness.

## Why brightness is stored nonlinearly

Suppose the byte were proportional to light: code $k$ stands for the fraction $k/255$ of full intensity. The step from code 1 to code 2 would double the light, while the step from 200 to 201 would change it by half a per cent. Vision responds roughly to ratios of light over a wide range, so the dark steps would be visible as bands and many of the bright steps would be wasted.

The remedy is to space the codes closely near black and widely near white. Let $L$ be the linear intensity and $V$ the stored value, both scaled to run from 0 to 1. sRGB defines

$$
L = \begin{cases} V / 12.92 & V \le 0.04045 \\[4pt] \left(\dfrac{V + 0.055}{1.055}\right)^{2.4} & V > 0.04045 \end{cases}
$$

and the inverse, used when an image is written, is

$$
V = \begin{cases} 12.92\, L & L \le 0.0031308 \\[4pt] 1.055\, L^{1/2.4} - 0.055 & L > 0.0031308 \end{cases}
$$

The short straight piece avoids the infinite slope that a pure power $L^{1/2.4}$ has at zero. The whole curve is close to $L = V^{2.2}$, and rough programs use the square root as a still simpler encoding. The procedure is called **gamma encoding**.

The effect on precision can be counted. The intensity $L = 0.01$ encodes to $V \cdot 255 = 25.5$, so 26 codes, from 0 to 25, describe the darkest hundredth of the range. A linear byte would have three there: 0, 1 and 2.

![The sRGB curve from linear light to stored code. The darkest tenth of the light range takes up about a third of the 256 codes. Below, eight equally spaced codes are drawn with the fraction of full light that each one emits: equal steps in code are very unequal steps in light.](../../../figures/computer-graphics/images/srgb-transfer-curve.svg)

## Worked example: averaging black and white

A fine checkerboard of black and white pixels, seen from far away, sends half the light of a white area. Which uniform grey matches it? The tempting answer is the average of the bytes, $(0 + 255)/2 \approx 128$. Decoding 128 gives $V = 0.50196$ and

$$
L = \left(\frac{0.50196 + 0.055}{1.055}\right)^{2.4} \approx 0.216,
$$

only 22 per cent of full light. The correct procedure decodes first, giving 0 and 1, averages to $0.5$, and encodes: $1.055 \cdot 0.5^{1/2.4} - 0.055 \approx 0.735$, which is code 188.

```python
def decode(k):
    v = k / 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

def encode(light):
    v = 12.92 * light if light <= 0.0031308 else 1.055 * light ** (1 / 2.4) - 0.055
    return round(255 * v)

print(round(decode(128), 3), encode((decode(0) + decode(255)) / 2))
print(all(encode(decode(k)) == k for k in range(256)))
r, g, b = decode(255), decode(128), decode(0)
y = 0.2126 * r + 0.7152 * g + 0.0722 * b
print(round(y, 3), encode(y))
```

```output
0.216 188
True
0.367 163
```

The second line is a check: decoding and encoding returns each of the 256 codes unchanged.

## From colour to grey

The last two lines of the program turn the orange `#FF8000` into a grey of equal **luminance**, the measure of light weighted by the sensitivity of the eye. For sRGB primaries, with *linear* channel values,

$$
Y = 0.2126\,R + 0.7152\,G + 0.0722\,B .
$$

The weights add up to 1, so white has luminance 1 and any grey with $R = G = B$ keeps its value. Green counts most because the eye is most sensitive in the middle of the visible spectrum. The orange has $R = 1$, $G = 0.216$ and $B = 0$, so $Y = 0.2126 + 0.7152 \cdot 0.216 \approx 0.367$, stored as code 163. The plain mean of its bytes would be 128.

## Common mistakes

**Doing light arithmetic on encoded values.** Blurring, resizing, blending and adding lights are statements about light, so the values should be decoded first. Skipping this darkens fine detail and leaves dark fringes between bright colours. Many programs do skip it for speed, and the error is small where neighbouring pixels are similar.

**Encoding twice, or not at all.** An image that looks washed out has often been encoded twice. One that looks too dark was often written with linear values that the viewer decoded as sRGB.

**Storing linear light in 8 bits.** Decoded values need more precision, typically 16 bits or floating point, or the dark codes merge.

**Treating every channel as colour.** Transparency and other data stored as images are usually linear and must not be passed through the curve.

## Where this leads

The pages on image filtering, resampling and edge detection treat an image as a function on a grid and combine neighbouring values. Rasterisation and shading compute the values in the first place, in linear light, and encode them as the final step.
