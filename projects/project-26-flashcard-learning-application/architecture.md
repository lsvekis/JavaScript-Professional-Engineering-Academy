# Flashcard Learning Application: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Card, flip and answer buttons, stats, add form. |
| State | `flashcards.js` | Study order, boxes, scores, adding cards. Your work. |
| View and events | `app.js` | showCard, answers, keyboard, storage. Your work. |

## Data flow

```text
Flip → flipped = !flipped → showCard() · Answer → cards = answerCard(cards, id, correct) → save → next card → showCard() + renderStats()
```

## Testing strategy

- Logic: `tests/flashcards.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
