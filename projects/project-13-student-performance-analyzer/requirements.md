# Student Performance Analyzer: requirements

## Problem

A teacher has every student's scores in three subjects and wants answers quickly: each student's average and letter, a ranking, the average for each subject, how many As, Bs and Cs there are, and which students are below a support threshold.

## User stories

- As a teacher, I want the class ranking.
- As a teacher, I want to know which subject is weakest overall.
- As a teacher, I want a support list with each student's weakest subject.

## Functional requirements

1. Average a list of numbers (rounded to one decimal; 0 for none).
2. Give each student an average and a letter (A 90+, B 80+, C 70+, D 60+, F).
3. Rank students by average and take the top N.
4. Average each subject across the class.
5. Count students per letter.
6. List students below a threshold, with their weakest subject.

## Acceptance criteria

- [ ] Femi is ranked first with 94.3 (A).
- [ ] Subject averages are math 79, science 79.5, english 81.7.
- [ ] With a threshold of 70, the support list is Dara (weakest: math).
