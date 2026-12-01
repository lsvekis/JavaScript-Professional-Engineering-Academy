// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/todos.js")));
const { SAMPLE_TODOS, addTodo, filterTodos, remainingCount, removeTodo, toggleTodo } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Adding a task", () => {
  same(addTodo(SAMPLE_TODOS, '  Buy stamps ').at(-1), {"id": 4, "text": "Buy stamps", "done": false});
});
test("Stage 1: Empty text adds nothing", () => {
  same(addTodo(SAMPLE_TODOS, '   ') === SAMPLE_TODOS, true);
});
test("Stage 1: Toggle and remove return new lists", () => {
  same([toggleTodo(SAMPLE_TODOS, 1)[0].done, SAMPLE_TODOS[0].done, removeTodo(SAMPLE_TODOS, 2).map((t) => t.id)], [true, false, [1, 3]]);
});
test("Stage 1: Remaining count", () => {
  same([remainingCount(SAMPLE_TODOS), remainingCount([])], [2, 0]);
});
test("Stage 3: Filters", () => {
  same([filterTodos(SAMPLE_TODOS, 'active').map((t) => t.id), filterTodos(SAMPLE_TODOS, 'done').map((t) => t.id), filterTodos(SAMPLE_TODOS, 'all').length], [[1, 3], [2], 3]);
});
