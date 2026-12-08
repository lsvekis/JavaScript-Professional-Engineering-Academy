# exercise-099-c: Stale while revalidate

Type C (build independently) · Lesson 99: Service workers and offline applications

## Objective

Answer from the cache instantly and refresh it in the background.

## Instructions

1. Write `staleWhileRevalidate(url)` using the cache stand-in.
2. The second call must answer from the cache with the old title, then the refresh brings the new title.
3. Press **Run Tests**.

## Sample input

todo 2

## Expected output

```text
network: Build the weather widget
cache: Build the weather widget
refreshed: Build the weather app
```

## Hints

1. const hit = await cache.match(url);
2. const refresh = fetch(url).then(async (res) => { await cache.put(url, res.clone()); return res.json(); });
3. On a hit return { from: "cache", data: await hit.json(), refresh }.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
