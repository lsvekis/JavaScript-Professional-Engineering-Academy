# Survey Results Analyzer: requirements

## Problem

A product team ran a short survey. They want the average satisfaction and how the 1–5 ratings are spread, which features people use most, the Net Promoter Score from the 0–10 'would you recommend' question, the words that come up most in comments, and a comparison between teams.

## User stories

- As a product manager, I want the NPS without a spreadsheet.
- As a designer, I want to know which feature is used most.
- As a team lead, I want to compare satisfaction between teams.

## Functional requirements

1. Average any numeric answer (one decimal).
2. Count ratings 1 to 5.
3. Count feature mentions across multi-select answers and rank them.
4. Calculate the Net Promoter Score: % promoters (9–10) minus % detractors (0–6), rounded.
5. Count comment words, ignoring capitals, punctuation, stop words and words shorter than 3 letters.
6. Average an answer per team.

## Acceptance criteria

- [ ] Average satisfaction is 3.5; ratings 1–5 are 1, 1, 1, 3, 2.
- [ ] Features: reports 5, search 4, export 2.
- [ ] NPS is 13.
- [ ] Top words: reports 4, search 4, help 2, slow 2.
