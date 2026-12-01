# Unit Conversion Toolkit: requirements

## Problem

A maker following plans from different countries needs quick conversions between millimetres, inches, feet, kilometres, miles, grams, kilograms, pounds and ounces. Converting a length into a weight makes no sense and must be refused, and typing '5 km' should just work.

## User stories

- As a maker, I want to convert 3 ft to cm.
- As a cook, I want to type '8 oz' and see grams.
- As a developer, I want each unit factor tested.

## Functional requirements

1. Convert any length unit (mm, cm, m, km, in, ft, mi) through metres.
2. Convert any weight unit (g, kg, oz, lb) through kilograms.
3. Refuse conversions between a length and a weight.
4. Show results with up to four decimals and no trailing zeros.
5. Read a quantity typed as '5 km' or '12.5 lb'.

## Acceptance criteria

- [ ] 1 mi converts to 1.6093 km.
- [ ] 8 oz converts to 226.7962 g.
- [ ] Converting kg to km shows 'These units measure different things.'
- [ ] Typing '5 km' in the quick box converts 5 kilometres.
