# Kanban Task Board: requirements

## Problem

A small team tracks work on sticky notes. They want a digital board with To do, Doing and Done columns, cards that move with buttons (so it works with a keyboard and on phones), a limit on how many cards can be in Doing at once, and a board that is still there tomorrow.

## User stories

- As a team member, I want to move a card to Doing.
- As a lead, I want no more than three things in progress.
- As a keyboard user, I want every action to be a button.

## Functional requirements

1. Keep the board as { todo: [], doing: [], done: [] } of { id, title } cards.
2. Render each column with a count and its cards; each card has ◀ and ▶ buttons (hidden at the ends) and Delete.
3. Add a card to To do, rejecting empty titles.
4. Move a card left or right; refuse to move into Doing when it already has 3 cards.
5. Announce moves and refusals in a live region.
6. Save and load the board.

## Acceptance criteria

- [ ] The board starts with 3 / 2 / 1 cards.
- [ ] Adding 'Write tests' gives To do 4 cards.
- [ ] Moving a fourth card into Doing is refused with 'Doing already has 3 cards.'
