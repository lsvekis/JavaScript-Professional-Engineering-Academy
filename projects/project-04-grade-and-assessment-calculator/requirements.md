# Grade and Assessment Calculator: requirements

## Problem

A learner has three assessments with different weights (assignments, a midterm, a final). They want to see their course percentage so far, the letter grade, and the score they need on the final exam to reach a target. Typos such as a score above the maximum must be caught.

## User stories

- As a learner, I want my course grade so far from the work already marked.
- As a learner, I want to know what I need on the final to get a B.
- As a developer, I want the grade boundaries tested.

## Functional requirements

1. Convert a score out of a maximum into a percentage with one decimal.
2. Weight each percentage and add the weights into a course grade.
3. Give a letter grade: A (90+), B (80+), C (70+), D (60+) or F, and its grade points.
4. Calculate the score needed on the remaining weight to reach a target, or say it is not possible.
5. Reject empty, non-numeric, negative scores and scores above the maximum.

## Acceptance criteria

- [ ] Scores 45/50 (30%) and 70/100 (30%) give 80% so far over 60% of the course, letter B.
- [ ] To reach 80% overall, the final (40%) needs 80%; to reach 95% is not possible.
- [ ] A score of 55 out of 50 shows 'The score cannot be more than the maximum.'
