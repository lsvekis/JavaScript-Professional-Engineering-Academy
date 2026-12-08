# Personal Learning Management System: requirements

## Problem

Learning platforms look like lists of lessons, but the interesting part is the rules: a course is complete only when every lesson is done and the quiz is passed, progress and time left must always agree, and many parts of the page (cards, notifications, certificate, storage) must react to the same change. An event bus lets the service announce changes once and every part of the page subscribe.

## User stories

- As a learner, I want to see how much is left in each course.
- As a learner, I want a certificate when I finish.
- As a developer, I want new features to subscribe to events instead of changing the service.

## Functional requirements

1. Two fictional courses with lessons (minutes) and a quiz.
2. Progress per course: lessons done, percent and minutes left, shown as an accessible progress bar.
3. Lessons can only be completed after enrolling; completing twice changes nothing.
4. Quizzes are graded with the wrong questions listed; 70% passes; the best score is kept.
5. A course is complete when every lesson is done and the quiz is passed; course:completed is emitted exactly once.
6. Notifications, the overview line, the certificate and storage all react to the LMS's events.

## Acceptance criteria

- [ ] Completing Variables shows 'Completed Variables (33%)' and '1 of 3 lessons · 35 min left'.
- [ ] A quiz with one right answer shows 'Quiz: 1 of 3 (33%). Not passed yet. Review q2, q3.'
- [ ] Finishing every lesson and passing the quiz shows the certificate for Dana Lee.
