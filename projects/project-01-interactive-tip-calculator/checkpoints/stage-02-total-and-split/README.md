# Stage 2 · Total and split

Add the total and each person's share, rounding the share up to the next cent.

**Builds on lessons:** lesson-022, lesson-023, lesson-025

## Steps

1. Implement totalWithTip using calculateTip.
2. Implement splitAmount so three people splitting $100 pay $33.34 each.
3. Connect behaviour: press Run App and Calculate, and check the three results.
4. Investigate a failure: splitAmount(89.1, 1) returns 89.11 if you skip Math.round. Find out why with console.log(89.1 * 100).

`starter/` is where this stage begins; `complete/` is the finished stage. Open `complete/index.html` in a browser to use it without the website.
