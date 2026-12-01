# Temperature Conversion Studio: requirements

## Problem

A weather hobbyist reads forecasts from different countries and wants one tool that converts between Celsius, Fahrenheit and Kelvin, says in words how warm it is, and prints a quick reference table. Impossible readings such as text or values below absolute zero must be rejected.

## User stories

- As a traveller, I want to type 30 °C and see it in °F so I know what to pack.
- As a hobbyist, I want a table from −10 °C to 40 °C so I can learn the common values.
- As a developer, I want the conversions covered by tests so I can add units safely.

## Functional requirements

1. Convert Celsius to Fahrenheit and Kelvin, and back.
2. Convert between any two of the three units through one convert function.
3. Round results to two decimal places.
4. Describe a temperature as Freezing, Cold, Mild, Warm or Hot.
5. Reject empty or non-numeric input and temperatures below absolute zero (−273.15 °C).
6. Print a Celsius-to-Fahrenheit table for a start, end and step.

## Acceptance criteria

- [ ] 100 °C converts to 212 °F.
- [ ] −40 °F converts to −40 °C.
- [ ] Typing 'warm' shows 'Enter a number.' next to the value.
- [ ] −300 °C shows 'That is below absolute zero.'
- [ ] A table from 0 to 20 in steps of 10 shows three lines, starting '0 °C = 32 °F'.
