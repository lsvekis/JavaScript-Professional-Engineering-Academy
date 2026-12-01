# Number Guessing Game: requirements

## Problem

A teacher wants a quick number game for a class: the computer picks a number from 1 to 100, players get seven attempts, each guess says higher or lower and how close it was, and a faster win earns more points. Invalid guesses must not cost an attempt.

## User stories

- As a player, I want hints so I can find the number with strategy.
- As a player, I want my score to reward fewer guesses.
- As a developer, I want the rules tested with a known secret.

## Functional requirements

1. Pick a secret whole number in a range (provided).
2. Say whether a guess is too low, too high or correct.
3. Give a closeness hint: Very close (within 3), Close (within 10) or Far.
4. Narrow the shown range after each guess.
5. Allow seven attempts; report won, lost or playing.
6. Score (attempts left + 1) × 10 for a win.
7. Reject guesses that are not whole numbers in the range without using an attempt.

## Acceptance criteria

- [ ] With secret 42, guessing 50 says 'Too high' and the range becomes 1–49.
- [ ] Guessing 42 says 'Correct!' and the game is won.
- [ ] Guessing 'abc' or 101 shows an error and does not use an attempt.
