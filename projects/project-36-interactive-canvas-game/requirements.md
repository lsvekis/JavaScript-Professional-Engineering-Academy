# Interactive Canvas Game: requirements

## Problem

Games look like drawing problems but are mostly state problems. Keeping the rules (movement, spawning, collisions, scoring) in pure functions makes them testable and lets the page do one job: draw the current state and turn keys into actions. A seeded random generator makes every game reproducible.

## User stories

- As a player, I want the basket to respond instantly to the keys.
- As a player, I want the game to get faster as I score.
- As a developer, I want to replay the same game from a seed to find a bug.

## Functional requirements

1. The state holds the player, falling items, score, lives, tick, a random seed and an over flag.
2. Arrow keys (or A/D) move the basket 12 px, never off the 320 px world.
3. Every 20 ticks a new item appears: a rock one time in four, otherwise a star, at a seeded random x.
4. Items fall 2 px per tick plus the level; a caught star scores 1, a caught rock costs a life; at 0 lives the game is over.
5. The level is 1 + score ÷ 5 (rounded down).
6. Start/Pause runs the loop with requestAnimationFrame; game over shows the score and keeps the top 3 scores.

## Acceptance criteria

- [ ] ArrowRight moves the basket from x 140 to 152.
- [ ] A star landing in the basket shows 'Score 1 · Lives 3 · Level 1'.
- [ ] A rock on the last life shows 'Game over. Score 1.' and saves the score.
