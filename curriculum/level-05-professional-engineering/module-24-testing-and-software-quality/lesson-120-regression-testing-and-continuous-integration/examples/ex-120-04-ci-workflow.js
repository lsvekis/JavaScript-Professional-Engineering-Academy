const workflow = `name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node: [20, 22]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: \${{ matrix.node }}
          cache: npm
      - run: npm ci
      - run: npm test
      - run: npm run build`;
const required = ["actions/checkout", "actions/setup-node", "npm ci", "npm run lint", "npm test", "npm run build"];
for (const step of required) console.log((workflow.includes(step) ? "✓ " : "✗ missing ") + step);
console.log("runs on pull requests:", /pull_request/.test(workflow), "| node versions:", workflow.match(/node: \[(.*)\]/)[1]);
