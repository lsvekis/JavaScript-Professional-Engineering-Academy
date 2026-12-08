# Project 37: Image Processing Playground

Level 4 (Advanced JavaScript) · Browser application · version 1.0.0

Online with a guided build studio: https://discoveryvip.com/javascript-professional-academy/projects/project-37-image-processing-playground/

Apply grayscale, invert, brightness and threshold filters to an image on a canvas, chain them into a pipeline, inspect single pixels and see a brightness histogram. Works on a generated test image or a picture you choose.


## Quick start

1. Open `solution/index.html` in a browser to see the finished application.
2. Start from `starter/`, or from any stage in `checkpoints/`, and follow the steps below.
3. Run the logic tests with Node.js 20 or later: `node --test` in this folder.

## Stages

| Stage | Title | Goal | Runs in |
| --- | --- | --- | --- |
| 1 | Pixels and the pipeline | Paint the image and apply chained filters. | browser page |
| 2 | Brightness, threshold and the inspector | Add two filters and inspect single pixels. | browser page |
| 3 | Histogram | Summarize the image's brightness and try your own picture. | browser page |

Every stage folder holds `starter/`, `complete/` and `tests.json`. Stages are preserved separately.

## Folder structure

```text
project-37-image-processing-playground/
  README.md            this file
  requirements.md      problem, user stories, requirements, acceptance criteria
  architecture.md      layers, files and data flow
  prompts.md           AI development prompts
  project.json         canonical metadata (the website is built from it)
  starter/             where you begin
  checkpoints/         stage-NN-*/starter, complete, tests.json
  solution/            the finished application
  tests/               Node.js unit tests (node --test)
  sample-data/         fictional data used by the project
```

## Troubleshooting

- **The output is blank.** putImageData needs an ImageData of exactly 64 × 48 pixels; check W and H.
- **Brightness wraps from 255 to 4.** Use Uint8ClampedArray, which clamps, not Uint8Array, which wraps.
- **The original changes too.** Copy first: new Uint8ClampedArray(data).

## Extension challenges

1. Add a 3 × 3 blur filter (each pixel becomes the average of its neighbours).
2. Let the user reorder the pipeline steps.
3. Download the filtered image with canvas.toBlob.

## Author

Created by Laurence Svekis for the JavaScript Professional Engineering Academy on DiscoveryVIP. All data is fictional.
