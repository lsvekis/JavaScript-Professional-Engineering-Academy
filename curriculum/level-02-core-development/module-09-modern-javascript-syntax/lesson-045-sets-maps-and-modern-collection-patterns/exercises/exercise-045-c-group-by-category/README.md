# exercise-045-c: Group by category

Type C (build independently) · Lesson 45: Sets, Maps and modern collection patterns

## Objective

Build a Map of arrays and a Set of members.

## Instructions

1. `groupByCategory(items)` returns a Map from each category to an array of item names, in first-seen order.
2. `sharedTags(a, b)` returns an array of the tags that appear in both arrays, without duplicates, in the order of `a`.
3. Print `groupByCategory([{ name: "Tea", category: "drink" }, { name: "Cake", category: "food" }, { name: "Juice", category: "drink" }])` and `sharedTags(["js", "web", "js"], ["js", "css"])`.
4. Press **Run Tests**.

## Sample input

three items, two tag lists

## Expected output

```text
Map(2) {"drink" => ["Tea", "Juice"], "food" => ["Cake"]}
["js"]
```

## Hints

1. If the Map has no entry for a category yet, set it to [].
2. Then push the name onto map.get(category).
3. For sharedTags, build a Set from b and filter a Set of a.

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
