# Stage 9 · Browser persistence

Save the cart so it is still there after a reload, and survive corrupted data.

**Runs in:** browser page (open complete/index.html)  
**Builds on lessons:** lesson-068, lesson-069  
**Concepts:** localStorage, JSON, defensive loading

## Steps

1. Implement saveState with JSON.stringify.
2. Implement loadState with JSON.parse inside try/catch, keeping only valid items.
3. Add items, press Reload Preview and check the cart is restored.
4. Run Tests.

## Files

- `starter/`: where you begin this stage (TODO comments mark the work).
- `complete/`: the finished stage. It is also the starting point of the next stage.
- `tests.json`: the checks the website runs for this stage.

Open `complete/index.html` directly in a browser to run this stage without the website.
