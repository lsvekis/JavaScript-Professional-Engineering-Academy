# Flashcard Learning Application: requirements

## Problem

Reading notes again is a slow way to learn. Flashcards with spaced repetition are faster: you test yourself, and the cards you get wrong come back sooner. The app needs a clear front/back flip, keyboard shortcuts, a score for the session and cards that keep their box between visits.

## User stories

- As a learner, I want the cards I keep missing to come first.
- As a learner, I want to study without touching the mouse.
- As a learner, I want my progress kept for next time.

## Functional requirements

1. Each card has id, front, back and box (1 to 3).
2. Study cards in box order (lowest first), then by id.
3. Flip with a button that reports its state with aria-pressed; show the answer buttons only after flipping.
4. A right answer moves the card up one box (at most 3); a wrong one sends it back to box 1.
5. Show progress ('Card 2 of 4'), the cards per box and the session score.
6. Keyboard: F flips, Y marks right, N marks wrong (ignored while typing in the form).
7. Add new cards (both sides required) and save every change.

## Acceptance criteria

- [ ] The session starts on 'What does const prevent?' with 'Card 1 of 4'.
- [ ] Flipping shows the back and the answer buttons.
- [ ] After 3 right and 1 wrong the session shows 'Session complete' and '3 of 4 right (75%)'.
- [ ] An empty side is refused with 'Enter both sides of the card.'
