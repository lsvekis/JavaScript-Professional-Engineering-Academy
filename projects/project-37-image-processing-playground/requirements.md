# Image Processing Playground: requirements

## Problem

Every photo filter is a loop over pixels. Canvas gives you the pixels as a flat array of red, green, blue and alpha bytes. Writing the filters as pure functions over that array makes them easy to test, easy to chain and safe to run on any image size.

## User stories

- As a learner, I want to see how a filter changes the numbers, not only the picture.
- As a user, I want to combine filters.
- As a user, I want to try my own photo.

## Functional requirements

1. Pixels are RGBA bytes in a Uint8ClampedArray; filters return a new array and never change their input.
2. Grayscale uses luminance 0.299 R + 0.587 G + 0.114 B (rounded); invert flips R, G and B; alpha is kept.
3. Brightness adds an amount to R, G and B (clamped 0–255); threshold turns each pixel black or white at a level.
4. A pipeline applies a list of steps in order; an unknown filter throws 'Unknown filter: <name>'.
5. Clicking the output shows the pixel before and after.
6. A histogram counts pixels in four brightness bands (dark, mid-dark, mid-light, light) as percentages.

## Acceptance criteria

- [ ] Grayscale turns the top-right pixel (255, 0, 128) into 91, 91, 91.
- [ ] Brightness +20 shows 'Pixel (0, 0): 0, 0, 128 → 20, 20, 148'.
- [ ] An unknown filter name throws 'Unknown filter: blur'.
