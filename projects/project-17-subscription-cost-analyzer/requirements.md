# Subscription Cost Analyzer: requirements

## Problem

Subscriptions are billed on different cycles, so it is hard to see what they really cost. A user wants every subscription converted to a monthly cost, totals per category, the most expensive ones, the ones not used for a month or more, and the yearly saving if they cancel those.

## User stories

- As a subscriber, I want to know what I really spend each month.
- As a subscriber, I want to see what I have not used in 30 days.
- As a subscriber, I want to know how much cancelling those would save in a year.

## Functional requirements

1. Convert weekly (× 52 ÷ 12), monthly and yearly (÷ 12) prices to a monthly cost, rounded to cents.
2. Total the monthly and yearly cost.
3. Total monthly cost per category.
4. List the N most expensive subscriptions.
5. List subscriptions not used for more than a number of days.
6. Calculate the monthly and yearly saving for a set of cancelled names.
7. Validate a new subscription (name, positive price, known cycle).

## Acceptance criteria

- [ ] The total is $67.13 a month ($805.56 a year).
- [ ] Unused for more than 30 days: TuneBox, NewsDaily, FitTrack.
- [ ] Cancelling those saves $26.81 a month and $321.72 a year.
