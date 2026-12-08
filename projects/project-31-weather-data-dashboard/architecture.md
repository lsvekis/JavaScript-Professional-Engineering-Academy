# Weather Data Dashboard: architecture

| Layer | File | Responsibility |
| --- | --- | --- |
| Page | `index.html + style.css` | Form, request preview, cards, summary. |
| Data | `practice-api.js` | API_BASE and apiFetch (an offline copy of the practice API for downloads). Provided. |
| Requests | `weather.js` | URLs, fetching, error handling, summaries. Your work. |
| View and events | `app.js` | Cards, summary, form, units, storage. Your work. |

## Data flow

```text
Load → getMany(cities, units) → Promise.allSettled(getWeather…) → renderCards(results) + summary · Add → getWeather(city) → ok? add card + save : show error
```

## Testing strategy

- Logic: `tests/weather.test.js` runs the pure functions in Node.js (`node --test`).
- Interface: each stage's `tests.json` runs in the browser studio (checkpoints/stage-*/tests.json).
