# Stage 10 · Automated testing

Protect the finished cart with unit tests for the logic and acceptance tests for the interface.

**Runs in:** browser page (open complete/index.html)  
**Builds on lessons:** lesson-116, lesson-120  
**Concepts:** unit tests, boundary tests, acceptance tests, regression

## Steps

1. Read cart.js: it now validates quantities and throws clear errors.
2. Run the logic tests (they run in a worker against cart.js only).
3. Run the acceptance tests against the whole page.
4. Break a rule on purpose (for example remove the 99 cap) and watch a test fail: that is a regression test doing its job.

## Files

- `starter/`: where you begin this stage (TODO comments mark the work).
- `complete/`: the finished stage. It is also the starting point of the next stage.
- `tests.json`: the checks the website runs for this stage.

Open `complete/index.html` directly in a browser to run this stage without the website.
