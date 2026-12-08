# Interactive Data Visualization Studio: requirements

## Problem

Charts are maths plus drawing. Separating them makes both easier: the logic file turns rows into numbers (positions, heights, a rounded axis maximum) and the page turns those numbers into SVG elements. Bad input lines must be reported by line number without breaking the chart.

## User stories

- As an analyst, I want to paste numbers and see a chart at once.
- As a screen-reader user, I want the chart described in words.
- As a user, I want to know which line of my data is wrong.

## Functional requirements

1. Parse lines of 'label,value'; skip blank lines; report 'Line n: value must be a number' or 'Line n: label is missing'.
2. Round the axis maximum up to 1, 2 or 5 × a power of ten.
3. Lay out bars with a 20% gap, scaled to the nice maximum.
4. Draw a line chart through the centre of each slot.
5. The SVG has role='img' and an aria-label describing the data; each bar has a <title>.
6. Show total, average (one decimal) and the highest label.

## Acceptance criteria

- [ ] The sample week draws 5 bars; the axis top is 20.
- [ ] Tue's bar is 180 high in a 200-high chart.
- [ ] 'Sat,lots' shows 'Line 6: value must be a number' and still draws 5 bars.
- [ ] Switching to Line draws one polyline with 5 points.
