"""Module 6 · Arrays and Collections (Lessons 26–30)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

# ------------------------------------------------------------------ Lesson 26
L26 = {
 "number": 26,
 "openingQuestion": "A playlist holds 300 songs. Would you create 300 variables, or is there a way to keep them all in one place and still reach any single song?",
 "objective": "Create arrays with literals, read and change elements by index, use length and at(), and explain why arrays start at index 0.",
 "prerequisites": ["lesson-016", "lesson-025"], "estimatedMinutes": 40, "skills": ["arrays", "collections"],
 "starter": {"code": "const songs = [\"Intro\", \"Sunrise\", \"Drive\"];\nconsole.log(songs[0]);\nconsole.log(songs.length);\nconsole.log(songs[songs.length - 1]);\n", "note": "Square brackets create the array and square brackets read from it. The first position is 0."},
 "beginner": [
  "An **array** is an ordered list of values written in square brackets: `[\"Tea\", \"Cake\", \"Juice\"]`. One variable holds the whole list.",
  "Each value is an **element** and has a numbered position called an **index**. Indexes start at 0, so the first element is `list[0]` and the second is `list[1]`.",
  "`list.length` tells you how many elements there are. The last element is at `list.length - 1`, or you can write `list.at(-1)`.",
  "You can change an element by assigning to its index: `list[1] = \"Scone\";`. This works even when the array is declared with `const`, because the variable still points to the same array."
 ],
 "professional": [
  "Arrays are objects whose keys are the strings \"0\", \"1\", …; `length` is always one more than the highest index. Assigning `arr[10]` on a three-element array creates holes (a sparse array), which most methods treat inconsistently.",
  "Reading an index that does not exist returns `undefined`, not an error. Validate indexes from user input with `Number.isInteger(i) && i >= 0 && i < arr.length`.",
  "`const` prevents reassigning the variable, not mutating the array. Use `Object.freeze(arr)` (shallow) when a list must not change, or prefer non-mutating methods.",
  "Arrays can hold mixed types, but production code keeps one kind of element per array (all numbers, or all objects of the same shape) so that every function can treat elements the same way."
 ],
 "definitions": [
  {"term": "Array", "definition": "An ordered list of values stored in one variable."},
  {"term": "Element", "definition": "One value stored in an array."},
  {"term": "Index", "definition": "The numbered position of an element, starting at 0."},
  {"term": "length", "definition": "The number of elements in an array."},
  {"term": "at()", "definition": "Reads an element by index; negative numbers count from the end."}
 ],
 "visual": {"object": "object-017", "title": "Array indexing visualizer", "caption": "Type an array and an index and see which cell is read, with positive and negative indexes."},
 "examples": [
  EX("create-and-read", "Create and read an array", "Indexes start at 0; length counts the elements.", """
    const menu = ["Tea", "Coffee", "Juice"];
    console.log(menu);
    console.log(menu[0], menu[2]);
    console.log("Items:", menu.length);
   """, ["[\"Tea\", \"Coffee\", \"Juice\"]", "Tea Juice", "Items: 3"], ["Expecting menu[1] to be the first item."], "Print the second item.", ["array literal", "index"], "arrays", "menu board"),
  EX("last-element", "The last element", "length - 1 and at(-1) both reach the end.", """
    const queue = ["Ada", "Grace", "Linus", "Margaret"];
    console.log(queue[queue.length - 1]);
    console.log(queue.at(-1));
    console.log(queue.at(-2));
    console.log(queue[queue.length]);
   """, ["Margaret", "Margaret", "Linus", "undefined"], ["Writing queue[queue.length], which is one past the end."], "Print the first person with at().", ["length", "at()"], "last element", "waiting list"),
  EX("change-element", "Changing an element", "Assigning to an index replaces that element, even in a const array.", """
    const seats = ["free", "free", "free"];
    seats[1] = "taken";
    console.log(seats);
    console.log(seats.length);
   """, ["[\"free\", \"taken\", \"free\"]", "3"], ["Thinking const stops the array from changing."], "Mark the last seat taken using length.", ["mutation", "const"], "updating elements", "seat booking"),
  EX("numbers-array", "Calculating with elements", "Elements are ordinary values, so you can calculate with them.", """
    const temps = [18, 22, 25];
    const first = temps[0];
    const last = temps[temps.length - 1];
    console.log("Rise:", last - first);
    console.log("Average of ends:", (first + last) / 2);
   """, ["Rise: 7", "Average of ends: 21.5"], ["Forgetting parentheses around the sum before dividing."], "Add a fourth temperature and check the code still works.", ["index", "arithmetic"], "array values", "weather", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-last-item", "title": "Fix the last item", "objective": "Read the last element correctly.",
   "starter": """
    const tasks = ["Plan", "Build", "Test", "Ship"];
    const lastTask = tasks[tasks.length];
    console.log("Last task:", lastTask);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Last task: Ship", "Last task: undefined", "An error", "Last task: 4"], "answer": 1, "explanation": "tasks[4] does not exist: the last index is 3."},
   "instructions": ["Predict, then run.", "Fix the index so the program prints `Last task: Ship`.", "Press **Run Tests**."],
   "sampleInput": "four tasks", "expectedOutput": "Last task: Ship",
   "hints": ["How many elements are there, and what is the highest index?", "The last index is always length - 1.", "tasks[tasks.length - 1] or tasks.at(-1)"],
   "solution": """
    const tasks = ["Plan", "Build", "Test", "Ship"];
    const lastTask = tasks[tasks.length - 1];
    console.log("Last task:", lastTask);
   """,
   "tests": [{"name": "Prints Ship", "kind": "output", "expect": ["Last task: Ship"]}, {"name": "Not hard-coded", "kind": "check", "code": r"return /length\s*-\s*1|at\(\s*-1\s*\)/.test(__jspa.source)", "expectText": "length - 1 or at(-1)"}]},
  {"type": "B", "slug": "update-the-scores", "title": "Update the scoreboard", "objective": "Change elements by index.",
   "starter": """
    const scores = [10, 14, 9];
    // TODO: add 5 to the second score and set the last score to 12
    console.log(scores);
   """,
   "instructions": ["Add 5 to the element at index 1.", "Set the last element to 12 using length.", "The program prints `[10, 19, 12]`.", "Press **Run Tests**."],
   "sampleInput": "[10, 14, 9]", "expectedOutput": "[10, 19, 12]",
   "hints": ["Index 1 is the second element.", "scores[1] += 5 changes it in place.", "scores[scores.length - 1] = 12;"],
   "solution": """
    const scores = [10, 14, 9];
    scores[1] += 5;
    scores[scores.length - 1] = 12;
    console.log(scores);
   """,
   "tests": [{"name": "Prints the updated array", "kind": "output", "expect": ["[10, 19, 12]"]}, {"name": "scores is updated", "kind": "value", "expr": "scores", "expect": [10, 19, 12]}]},
  {"type": "C", "slug": "safe-index", "title": "Safe element lookup", "objective": "Validate an index before reading.",
   "starter": """
    const products = ["Lamp", "Rug", "Chair"];
   """,
   "instructions": ["Write `itemAt(list, index)` that returns the element, or `\"No item\"` when the index is not a whole number from 0 to length - 1.", "Print `itemAt(products, 1)`, `itemAt(products, 3)` and `itemAt(products, -1)`.", "Expected: `Rug`, `No item`, `No item`.", "Press **Run Tests**."],
   "sampleInput": "indexes 1, 3, -1", "expectedOutput": "Rug\nNo item\nNo item",
   "hints": ["Three conditions: whole number, at least 0, below length.", "Number.isInteger(index) checks for a whole number.", "if (!Number.isInteger(index) || index < 0 || index >= list.length) return \"No item\";"],
   "solution": """
    const products = ["Lamp", "Rug", "Chair"];
    function itemAt(list, index) {
      if (!Number.isInteger(index) || index < 0 || index >= list.length) return "No item";
      return list[index];
    }
    console.log(itemAt(products, 1));
    console.log(itemAt(products, 3));
    console.log(itemAt(products, -1));
   """,
   "tests": [{"name": "Prints three results", "kind": "output", "expect": ["Rug", "No item", "No item"]}, {"name": "Rejects 1.5", "kind": "value", "expr": "itemAt(products, 1.5)", "expect": "No item"}, {"name": "Reads index 0", "kind": "value", "expr": "itemAt(products, 0)", "expect": "Lamp"}]}
 ],
 "prediction": {"code": "const a = [5, 10, 15];\na[0] = a[1] + a[2];\nconsole.log(a[0], a.length, a.at(-1));\n", "question": "What is printed?", "options": ["25 3 15", "5 3 15", "25 4 15", "25 3 5"], "answer": 0, "explanation": "a[0] becomes 10 + 15 = 25; the length is still 3; the last element is 15."},
 "debugging": "debug-026",
 "scenario": {"title": "Today's specials board", "text": "A café screen shows today's specials from an array. Staff add and change items, and the screen always shows the first special as the headline and the count underneath.", "code": "const specials = [\"Soup\", \"Pie\", \"Salad\"];\nconsole.log(`Headline: ${specials[0]}`);\nconsole.log(`${specials.length} specials today`);\n"},
 "quiz": [
  Q("q-026-1", "Predict the output", "What is printed?", ["a", "b", "c", "undefined"], 1, ["Index 0 is a.", "Correct: index 1 is the second element.", "That is index 2.", "Index 1 exists."], 'const x = ["a", "b", "c"];\nconsole.log(x[1]);'),
  Q("q-026-2", "Concept", "What is the index of the last element in an array of 8 items?", ["8", "7", "0", "-1"], 1, ["Indexes start at 0.", "Correct: length - 1.", "That is the first.", "-1 only works with at()."]),
  Q("q-026-3", "Predict the output", "What is printed?", ["An error", "undefined", "null", "0"], 1, ["Missing indexes are not errors.", "Correct.", "It is undefined.", "There is no value."], 'const x = [1, 2];\nconsole.log(x[5]);'),
  Q("q-026-4", "Identify the bug", "Why does this throw TypeError: Assignment to constant variable?", ["Arrays cannot change", "The whole variable is reassigned", "Index 0 does not exist", "const arrays are frozen"], 1, ["Elements can change.", "Correct: list = [...] reassigns the const variable.", "It exists.", "Only Object.freeze freezes."], 'const list = [1, 2];\nlist = [3, 4];'),
  Q("q-026-5", "Predict the output", "What is printed?", ["3", "c", "b", "undefined"], 2, ["at returns the element.", "That is at(-1).", "Correct: -2 is the second from the end.", "It exists."], 'console.log(["a", "b", "c"].at(-2));'),
  Q("q-026-6", "Compare two solutions", "Which reads the last element and keeps working when the list grows?", ["list[2]", "list[list.length - 1]", "list[list.length]", "list[-1]"], 1, ["Hard-coded.", "Correct.", "One past the end.", "Bracket notation does not count from the end."])
 ],
 "summary": ["Arrays hold ordered values in square brackets.", "Indexes start at 0; the last is length - 1 or at(-1).", "Missing indexes give undefined.", "const stops reassignment, not changes to elements."],
 "relatedProject": "project-09", "next": "lesson-027",
 "prompts": PR("arrays", "Explain arrays, indexes and length with a playlist example and a drawing of the index positions.", "Ask me eight questions about reading elements by index, including negative at() indexes.", "My program prints undefined when I read the last element of my array.", "Create three exercises that read and change elements of shopping and score arrays.", "Review how I read and update elements and point out any off-by-one risks.")
}
D26 = {"id": "debug-026", "slug": "leaderboard-shows-second-place", "lesson": "lesson-026", "level": 2, "category": "Off-by-one error", "title": "The leaderboard shows second place as the winner",
 "problem": "The scores are already sorted from highest to lowest, but the banner names the second-place player as the winner.",
 "reproduce": ["Press **Run Code**.", "Log the whole players array.", "Check which index the banner reads."],
 "expected": "Winner: Ada", "actual": "Winner: Grace",
 "broken": """
  const players = ["Ada", "Grace", "Linus"];
  const winner = players[1];
  console.log(`Winner: ${winner}`);
 """,
 "fixed": """
  const players = ["Ada", "Grace", "Linus"];
  const winner = players[0];
  console.log(`Winner: ${winner}`);
 """,
 "hints": ["Which position holds the first player?", "Arrays count from 0, not 1.", "Read players[0]."],
 "tests": [{"name": "Prints Winner: Ada", "kind": "output", "expect": ["Winner: Ada"]}, {"name": "winner is Ada", "kind": "value", "expr": "winner", "expect": "Ada"}],
 "rootCause": "The code counted positions from 1, as people do, but array indexes start at 0.",
 "prevention": ["Remember: first is [0], last is [length - 1].", "Use at(0) and at(-1) when you mean first and last.", "Test with data where each position is easy to recognise."]}

# ------------------------------------------------------------------ Lesson 27
L27 = {
 "number": 27,
 "openingQuestion": "When you add a product to a cart or remove one, the list changes size. Which tools change an array, and which ones leave it alone?",
 "objective": "Add and remove elements with push, pop, unshift, shift and splice, copy parts with slice and concat, and tell mutating methods from non-mutating ones.",
 "prerequisites": ["lesson-026"], "estimatedMinutes": 45, "skills": ["arrays", "array-methods"],
 "starter": {"code": "const cart = [\"Pen\"];\ncart.push(\"Notebook\");\ncart.unshift(\"Bag\");\nconsole.log(cart);\nconst removed = cart.pop();\nconsole.log(removed, cart);\n", "note": "push and pop work at the end; unshift and shift work at the start."},
 "beginner": [
  "`push(x)` adds to the end and `pop()` removes the last element and returns it. `unshift(x)` adds to the start and `shift()` removes the first element.",
  "`splice(start, deleteCount, ...items)` removes or inserts elements anywhere: `list.splice(1, 1)` removes one element at index 1.",
  "These five methods **mutate** (change) the original array. `slice(start, end)` and `concat()` do not: they return a new array and leave the original as it was.",
  "Read a method's return value: `push` returns the new length, `pop` and `shift` return the removed element, `splice` returns an array of removed elements."
 ],
 "professional": [
  "Mutation is visible through every reference to the same array. Shared state mutated in one function causes bugs elsewhere; return new arrays when data is shared, and mutate only local arrays you own.",
  "ES2023 added non-mutating counterparts: `toSpliced`, `toSorted`, `toReversed` and `with(index, value)`. Spread (`[...a, x]`) is the common way to append without mutating.",
  "`shift` and `unshift` move every element, so they are O(n); `push` and `pop` are amortised O(1). For large queues, track a start index or use a different structure.",
  "`slice()` with no arguments makes a shallow copy: the new array holds the same object references as the original."
 ],
 "definitions": [
  {"term": "push / pop", "definition": "Add to or remove from the end of an array."},
  {"term": "unshift / shift", "definition": "Add to or remove from the start of an array."},
  {"term": "splice", "definition": "Removes or inserts elements at any index, changing the array."},
  {"term": "slice", "definition": "Returns a copy of part of an array without changing it."},
  {"term": "Mutation", "definition": "Changing an existing value in place instead of creating a new one."}
 ],
 "visual": {"object": "object-016", "title": "Array operation explorer", "caption": "Apply push, pop, splice, slice and more to an array and compare the original afterwards with the value returned."},
 "examples": [
  EX("end-operations", "Working at the end", "push adds, pop removes and returns the removed element.", """
    const stack = ["A", "B"];
    const newLength = stack.push("C");
    console.log(stack, newLength);
    const top = stack.pop();
    console.log(top, stack);
   """, ["[\"A\", \"B\", \"C\"] 3", "C [\"A\", \"B\"]"], ["Expecting push to return the array."], "Push two items in one call: push(\"D\", \"E\").", ["push", "pop"], "push and pop", "undo history"),
  EX("start-operations", "Working at the start", "unshift adds to the front; shift serves the front of a queue.", """
    const queue = ["Ada", "Grace"];
    queue.unshift("Linus");
    console.log(queue);
    const served = queue.shift();
    console.log("Serving", served, "next:", queue[0]);
   """, ["[\"Linus\", \"Ada\", \"Grace\"]", "Serving Linus next: Ada"], ["Mixing up shift (remove) and unshift (add)."], "Add a VIP to the front, then serve two people.", ["shift", "unshift"], "queues", "help desk"),
  EX("splice-middle", "Removing from the middle", "splice changes the array and returns what it removed.", """
    const items = ["Lamp", "Rug", "Chair", "Desk"];
    const removed = items.splice(1, 2);
    console.log(removed);
    console.log(items);
    items.splice(1, 0, "Plant");
    console.log(items);
   """, ["[\"Rug\", \"Chair\"]", "[\"Lamp\", \"Desk\"]", "[\"Lamp\", \"Plant\", \"Desk\"]"], ["Reading the second number as an end index; it is a count."], "Replace Desk with Sofa using one splice call.", ["splice"], "splice", "inventory", difficulty="intermediate"),
  EX("slice-copies", "slice and concat do not mutate", "The original stays the same; a new array is returned.", """
    const week = ["Mon", "Tue", "Wed", "Thu", "Fri"];
    const midweek = week.slice(1, 4);
    const all = week.concat(["Sat", "Sun"]);
    console.log(midweek);
    console.log(week.length, all.length);
   """, ["[\"Tue\", \"Wed\", \"Thu\"]", "5 7"], ["Expecting slice's end index to be included."], "Use slice(-2) to get the last two days.", ["slice", "concat", "immutability"], "copying arrays", "calendar", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "remove-the-right-item", "title": "Remove the right item", "objective": "Use splice with an index and a count.",
   "starter": """
    const playlist = ["Intro", "Sunrise", "Drive", "Outro"];
    playlist.splice(2);
    console.log(playlist);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["[\"Intro\", \"Sunrise\", \"Outro\"]", "[\"Intro\", \"Sunrise\"]", "[\"Drive\", \"Outro\"]", "An error"], "answer": 1, "explanation": "splice(2) with no count removes everything from index 2 to the end."},
   "instructions": ["Predict, then run.", "Change the call so only \"Drive\" is removed.", "Press **Run Tests**."],
   "sampleInput": "four songs", "expectedOutput": "[\"Intro\", \"Sunrise\", \"Outro\"]",
   "hints": ["The second argument of splice is how many to remove.", "Without it, splice removes to the end.", "playlist.splice(2, 1);"],
   "solution": """
    const playlist = ["Intro", "Sunrise", "Drive", "Outro"];
    playlist.splice(2, 1);
    console.log(playlist);
   """,
   "tests": [{"name": "Only Drive removed", "kind": "output", "expect": ["[\"Intro\", \"Sunrise\", \"Outro\"]"]}]},
  {"type": "B", "slug": "manage-the-queue", "title": "Manage the queue", "objective": "Combine push and shift.",
   "starter": """
    const queue = ["T1", "T2"];
    // TODO: T3 and T4 join the end; then serve (remove) the first two tickets
    console.log("Served:", served.join(", "));
    console.log("Waiting:", queue.join(", "));
   """,
   "instructions": ["Add \"T3\" and \"T4\" with push.", "Create `const served = []` and move the first two tickets into it with shift and push.", "Expected: `Served: T1, T2` and `Waiting: T3, T4`.", "Press **Run Tests**."],
   "sampleInput": "two tickets", "expectedOutput": "Served: T1, T2\nWaiting: T3, T4",
   "hints": ["push can take several values.", "shift returns the removed ticket.", "served.push(queue.shift());"],
   "solution": """
    const queue = ["T1", "T2"];
    queue.push("T3", "T4");
    const served = [];
    served.push(queue.shift());
    served.push(queue.shift());
    console.log("Served:", served.join(", "));
    console.log("Waiting:", queue.join(", "));
   """,
   "tests": [{"name": "Prints both lines", "kind": "output", "expect": ["Served: T1, T2", "Waiting: T3, T4"]}, {"name": "Uses shift", "kind": "check", "code": r"return /\.shift\(\)/.test(__jspa.source)", "expectText": "shift()"}]},
  {"type": "C", "slug": "page-of-results", "title": "One page of results", "objective": "Use slice to read a page without changing the data.",
   "starter": """
    const results = ["r1", "r2", "r3", "r4", "r5", "r6", "r7"];
    const PAGE_SIZE = 3;
   """,
   "instructions": ["Write `getPage(list, page, size)` that returns the elements for a page number starting at 1, using slice.", "Print pages 1, 2 and 3 joined with commas: `r1,r2,r3`, `r4,r5,r6`, `r7`.", "`results` must still have 7 elements afterwards.", "Press **Run Tests**."],
   "sampleInput": "7 results, 3 per page", "expectedOutput": "r1,r2,r3\nr4,r5,r6\nr7",
   "hints": ["Page 1 starts at index 0, page 2 at index 3.", "start = (page - 1) * size, end = start + size.", "return list.slice((page - 1) * size, page * size);"],
   "solution": """
    const results = ["r1", "r2", "r3", "r4", "r5", "r6", "r7"];
    const PAGE_SIZE = 3;
    function getPage(list, page, size) {
      const start = (page - 1) * size;
      return list.slice(start, start + size);
    }
    for (let p = 1; p <= 3; p++) console.log(getPage(results, p, PAGE_SIZE).join(","));
   """,
   "tests": [{"name": "Prints three pages", "kind": "output", "expect": ["r1,r2,r3", "r4,r5,r6", "r7"]}, {"name": "Original unchanged", "kind": "value", "expr": "results.length", "expect": 7}, {"name": "Page 4 is empty", "kind": "value", "expr": "getPage(results, 4, 3)", "expect": []}]}
 ],
 "prediction": {"code": "const a = [1, 2, 3];\nconst b = a.slice(1);\nconst c = a.splice(1, 1);\nconsole.log(a, b, c);\n", "question": "What is printed?", "options": ["[1, 3] [2, 3] [2]", "[1, 2, 3] [2, 3] [2]", "[1, 3] [2] [2, 3]", "[2, 3] [2, 3] [2]"], "answer": 0, "explanation": "slice copies [2, 3] without changing a; splice then removes 2 from a and returns [2]."},
 "debugging": "debug-027",
 "scenario": {"title": "Shopping cart actions", "text": "A cart adds items with push, removes a chosen line with splice, and shows a preview of the first three items with slice so the cart itself never changes while it is displayed.", "code": "const cart = [\"Tea\", \"Mug\", \"Cake\", \"Jam\"];\ncart.splice(1, 1);\nconsole.log(cart.slice(0, 2));\nconsole.log(cart.length);\n"},
 "quiz": [
  Q("q-027-1", "Predict the output", "What is printed?", ["3", "[1, 2, 3]", "undefined", "2"], 0, ["Correct: push returns the new length.", "push does not return the array.", "It returns a number.", "One element was added to two."], 'const a = [1, 2];\nconsole.log(a.push(3));'),
  Q("q-027-2", "Concept", "Which method does NOT change the original array?", ["push", "splice", "slice", "shift"], 2, ["push mutates.", "splice mutates.", "Correct.", "shift mutates."]),
  Q("q-027-3", "Predict the output", "What is printed?", ["[\"b\", \"c\"]", "[\"a\", \"b\"]", "[\"b\"]", "[\"a\"]"], 0, ["Correct: from index 1 up to, not including, 3.", "Starts at index 1.", "The end index 3 is excluded, but index 2 is included.", "Index 0 is not included."], 'console.log(["a", "b", "c", "d"].slice(1, 3));'),
  Q("q-027-4", "Identify the bug", "Why is the wrong item removed?", ["splice needs a count", "indexOf is used correctly but splice(i) removes to the end", "pop should be used", "Arrays cannot remove from the middle"], 1, ["Close: it is the missing count.", "Correct: add 1 as the count.", "pop removes the last.", "splice can."], 'const i = list.indexOf("Rug");\nlist.splice(i);'),
  Q("q-027-5", "Concept", "What does shift return?", ["The new length", "The removed first element", "A new array", "Nothing"], 1, ["unshift returns the length.", "Correct.", "It returns the element.", "It returns the element."]),
  Q("q-027-6", "Compare two solutions", "A function receives a shared list and must add an item without affecting other code. Which is safer?", ["list.push(item); return list;", "return [...list, item];", "Both are the same", "list.unshift(item)"], 1, ["That mutates the shared list.", "Correct: a new array.", "One mutates.", "Also mutates."])
 ],
 "summary": ["push/pop work at the end, unshift/shift at the start.", "splice removes or inserts anywhere and mutates.", "slice and concat return new arrays.", "Check what each method returns."],
 "relatedProject": "project-09", "next": "lesson-028",
 "prompts": PR("array mutation methods", "Explain push, pop, shift, unshift, splice and slice with a cart example, marking which ones change the array.", "Give me eight short programs using these methods and ask what each prints.", "My splice call removes more items than I wanted.", "Create three exercises using push, splice and slice with exact expected output.", "Review where my code mutates shared arrays and suggest non-mutating alternatives.")
}
D27 = {"id": "debug-027", "slug": "preview-empties-the-cart", "lesson": "lesson-027", "level": 2, "category": "Mutation bug", "title": "Showing a preview empties the cart",
 "problem": "After the cart preview shows the first two items, the cart total only counts the last item.",
 "reproduce": ["Press **Run Code**.", "Log cart before and after the preview line.", "Check which method the preview uses."],
 "expected": "Preview: Tea, Mug / Items in cart: 3", "actual": "Preview: Tea, Mug / Items in cart: 1",
 "broken": """
  const cart = ["Tea", "Mug", "Cake"];
  const preview = cart.splice(0, 2);
  console.log("Preview:", preview.join(", "));
  console.log("Items in cart:", cart.length);
 """,
 "fixed": """
  const cart = ["Tea", "Mug", "Cake"];
  const preview = cart.slice(0, 2);
  console.log("Preview:", preview.join(", "));
  console.log("Items in cart:", cart.length);
 """,
 "hints": ["The preview should only read the cart.", "splice removes the elements it returns.", "Use slice(0, 2), which copies without changing the cart."],
 "tests": [{"name": "Cart keeps 3 items", "kind": "output", "expect": ["Preview: Tea, Mug", "Items in cart: 3"]}, {"name": "cart unchanged", "kind": "value", "expr": "cart", "expect": ["Tea", "Mug", "Cake"]}],
 "rootCause": "splice was used to read part of the array, but splice removes those elements. slice is the non-mutating method for reading a range.",
 "prevention": ["Use slice to read, splice to change.", "Log the original array after any method you are unsure about.", "Prefer non-mutating methods for display code."]}

# ------------------------------------------------------------------ Lesson 28
L28 = {
 "number": 28,
 "openingQuestion": "A product list shows prices 5, 25 and 100. After sorting, it shows 100, 25, 5 in ascending order. How can sorting numbers go wrong?",
 "objective": "Search arrays with includes, indexOf, find and findIndex, sort strings and numbers correctly with compare functions, and avoid sorting shared data in place.",
 "prerequisites": ["lesson-027", "lesson-024"], "estimatedMinutes": 45, "skills": ["arrays", "searching", "sorting"],
 "starter": {"code": "const prices = [25, 5, 100];\nconsole.log([...prices].sort());\nconsole.log([...prices].sort((a, b) => a - b));\nconsole.log(prices.includes(5), prices.indexOf(100));\n", "note": "Default sort compares values as text. A compare function sorts numbers correctly."},
 "beginner": [
  "`includes(x)` answers yes or no. `indexOf(x)` gives the position of the first match, or -1 when there is none.",
  "`find(fn)` returns the first element for which the function returns true, or undefined. `findIndex(fn)` returns its index, or -1. Use them when you search by a rule, such as \"first price above 50\".",
  "`sort()` without arguments converts elements to strings and sorts them alphabetically, so `[25, 5, 100]` becomes `[100, 25, 5]`.",
  "To sort numbers, pass a compare function: `(a, b) => a - b` for ascending, `(a, b) => b - a` for descending. `sort` changes the array, so copy it first with `[...list]` when the original order matters."
 ],
 "professional": [
  "The compare function returns a negative number (a first), positive (b first) or 0 (keep order). Since ES2019 `sort` is stable, so equal elements keep their relative order, which lets you sort by several keys in sequence.",
  "For human-readable text use `a.localeCompare(b)` or an `Intl.Collator`, which handle accents and case properly; for objects, sort by a property: `(a, b) => a.price - b.price`.",
  "`toSorted()` (ES2023) returns a sorted copy. `includes` uses SameValueZero, so it finds NaN; `indexOf` uses strict equality and does not.",
  "Linear searches are O(n). For repeated lookups by key build a Map once; for sorted data binary search is O(log n)."
 ],
 "definitions": [
  {"term": "includes", "definition": "Returns true when an array contains a value."},
  {"term": "indexOf", "definition": "Returns the index of the first matching value, or -1."},
  {"term": "find / findIndex", "definition": "Return the first element (or its index) that passes a test function."},
  {"term": "Compare function", "definition": "A function given to sort that decides which of two elements comes first."},
  {"term": "Stable sort", "definition": "A sort that keeps equal elements in their original order."}
 ],
 "visual": {"object": "object-018", "title": "Array sorting laboratory", "caption": "Sort the same array with the default sort and with compare functions and see why numbers need a - b."},
 "examples": [
  EX("search-by-value", "Searching by value", "includes answers yes/no; indexOf gives a position.", """
    const tags = ["sale", "new", "eco", "new"];
    console.log(tags.includes("eco"));
    console.log(tags.indexOf("new"));
    console.log(tags.lastIndexOf("new"));
    console.log(tags.indexOf("vip"));
   """, ["true", "1", "3", "-1"], ["Treating indexOf's -1 as true in an if."], "Check whether \"Sale\" (capital S) is included.", ["includes", "indexOf"], "searching", "product tags"),
  EX("find-by-rule", "Searching by a rule", "find returns the element; findIndex returns its position.", """
    const prices = [12, 48, 75, 30];
    const firstBig = prices.find((p) => p > 40);
    const where = prices.findIndex((p) => p > 40);
    const none = prices.find((p) => p > 100);
    console.log(firstBig, where, none);
   """, ["48 1 undefined"], ["Expecting find to return every match; it returns the first only."], "Find the first price below 20.", ["find", "findIndex"], "find", "price filter", difficulty="intermediate"),
  EX("number-sort", "Sorting numbers correctly", "Default sort compares text; a - b compares numbers.", """
    const scores = [40, 100, 9, 25];
    console.log([...scores].sort());
    console.log([...scores].sort((a, b) => a - b));
    console.log([...scores].sort((a, b) => b - a));
    console.log(scores);
   """, ["[100, 25, 40, 9]", "[9, 25, 40, 100]", "[100, 40, 25, 9]", "[40, 100, 9, 25]"], ["Calling sort() on numbers without a compare function."], "Sort the scores and print only the top two.", ["sort", "compare function"], "sorting", "leaderboard", difficulty="intermediate"),
  EX("sort-objects", "Sorting objects by a property", "The compare function reads the property to compare.", """
    const products = [
      { name: "Lamp", price: 30 },
      { name: "Rug", price: 12 },
      { name: "Desk", price: 90 }
    ];
    const cheapest = [...products].sort((a, b) => a.price - b.price);
    console.log(cheapest.map((p) => p.name).join(" < "));
    const byName = [...products].sort((a, b) => a.name.localeCompare(b.name));
    console.log(byName[0].name);
   """, ["Rug < Lamp < Desk", "Desk"], ["Subtracting strings in a compare function, which gives NaN."], "Sort by price from most to least expensive.", ["sort", "localeCompare"], "sorting objects", "product catalogue", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-number-sort", "title": "Fix the number sort", "objective": "Add a compare function for numbers.",
   "starter": """
    const times = [120, 15, 9, 45];
    times.sort();
    console.log("Fastest first:", times.join(", "));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Fastest first: 9, 15, 45, 120", "Fastest first: 120, 15, 45, 9", "Fastest first: 120, 45, 15, 9", "An error"], "answer": 1, "explanation": "As text, \"120\" < \"15\" < \"45\" < \"9\"."},
   "instructions": ["Predict, then run.", "Add a compare function so the times sort from smallest to largest.", "Press **Run Tests**."],
   "sampleInput": "[120, 15, 9, 45]", "expectedOutput": "Fastest first: 9, 15, 45, 120",
   "hints": ["Default sort compares strings.", "Pass a function that returns a - b.", "times.sort((a, b) => a - b);"],
   "solution": """
    const times = [120, 15, 9, 45];
    times.sort((a, b) => a - b);
    console.log("Fastest first:", times.join(", "));
   """,
   "tests": [{"name": "Sorted numerically", "kind": "output", "expect": ["Fastest first: 9, 15, 45, 120"]}, {"name": "times is sorted", "kind": "value", "expr": "times", "expect": [9, 15, 45, 120]}]},
  {"type": "B", "slug": "find-the-order", "title": "Find the order", "objective": "Use find with an object property.",
   "starter": """
    const orders = [
      { id: "A1", total: 20 },
      { id: "B7", total: 55 },
      { id: "C3", total: 12 }
    ];
    // TODO: find the order with id "B7" and print its total
   """,
   "instructions": ["Use `find` to get the order whose id is \"B7\" and store it in `order`.", "Print `B7 total: 55`.", "Press **Run Tests**."],
   "sampleInput": "three orders", "expectedOutput": "B7 total: 55",
   "hints": ["find takes a function that receives one order.", "Return true when order.id is \"B7\".", "const order = orders.find((o) => o.id === \"B7\");"],
   "solution": """
    const orders = [
      { id: "A1", total: 20 },
      { id: "B7", total: 55 },
      { id: "C3", total: 12 }
    ];
    const order = orders.find((o) => o.id === "B7");
    console.log(`${order.id} total: ${order.total}`);
   """,
   "tests": [{"name": "Prints the total", "kind": "output", "expect": ["B7 total: 55"]}, {"name": "Uses find", "kind": "check", "code": r"return /\.find\(/.test(__jspa.source)", "expectText": "find()"}]},
  {"type": "C", "slug": "top-three", "title": "Top three without changing the data", "objective": "Sort a copy by a property and take the first elements.",
   "starter": """
    const players = [
      { name: "Ada", score: 82 },
      { name: "Grace", score: 95 },
      { name: "Linus", score: 70 },
      { name: "Margaret", score: 88 }
    ];
   """,
   "instructions": ["Write `topThree(list)` that returns the names of the three highest scores, highest first.", "It must not change `players` (sort a copy).", "Print `Grace, Margaret, Ada`.", "Press **Run Tests**."],
   "sampleInput": "four players", "expectedOutput": "Grace, Margaret, Ada",
   "hints": ["Copy with [...list] before sorting.", "Sort with (a, b) => b.score - a.score, then slice(0, 3).", "return [...list].sort((a, b) => b.score - a.score).slice(0, 3).map((p) => p.name);"],
   "solution": """
    const players = [
      { name: "Ada", score: 82 },
      { name: "Grace", score: 95 },
      { name: "Linus", score: 70 },
      { name: "Margaret", score: 88 }
    ];
    function topThree(list) {
      const sorted = [...list].sort((a, b) => b.score - a.score);
      return sorted.slice(0, 3).map((p) => p.name);
    }
    console.log(topThree(players).join(", "));
   """,
   "tests": [{"name": "Prints the top three", "kind": "output", "expect": ["Grace, Margaret, Ada"]}, {"name": "players keeps its order", "kind": "value", "expr": "players[0].name", "expect": "Ada"}, {"name": "Works for two players", "kind": "value", "expr": "topThree([{ name: \"X\", score: 1 }, { name: \"Y\", score: 2 }])", "expect": ["Y", "X"]}]}
 ],
 "prediction": {"code": "const a = [3, 20, 100];\nconsole.log(a.sort().join(\" \"));\nconsole.log(a.indexOf(3));\n", "question": "What two lines are printed?", "options": ["100 20 3 and 2", "3 20 100 and 0", "100 20 3 and 0", "3 100 20 and 0"], "answer": 0, "explanation": "As strings, \"100\" < \"20\" < \"3\"; sort changed a, so 3 is now at index 2."},
 "debugging": "debug-028",
 "scenario": {"title": "Sorting a product grid", "text": "A shop lets customers sort by price or name. Each sort works on a copy so the original order (the shop's featured order) can be restored when the filter is cleared.", "code": "const items = [{ n: \"Mug\", p: 8 }, { n: \"Bag\", p: 30 }];\nconst byPrice = [...items].sort((a, b) => b.p - a.p);\nconsole.log(byPrice[0].n, items[0].n);\n"},
 "quiz": [
  Q("q-028-1", "Predict the output", "What is printed?", ["-1", "0", "false", "undefined"], 0, ["Correct: not found.", "\"x\" is not at index 0.", "indexOf returns a number.", "It returns -1."], 'console.log(["a", "b"].indexOf("x"));'),
  Q("q-028-2", "Predict the output", "What is printed?", ["[1, 2, 10]", "[1, 10, 2]", "[10, 2, 1]", "[2, 1, 10]"], 1, ["That needs (a, b) => a - b.", "Correct: \"10\" comes before \"2\" as text.", "That is descending.", "Not sorted."], 'console.log([10, 1, 2].sort());'),
  Q("q-028-3", "Concept", "What does find return when nothing matches?", ["-1", "null", "undefined", "false"], 2, ["That is findIndex.", "It returns undefined.", "Correct.", "It returns undefined."]),
  Q("q-028-4", "Identify the bug", "Why does this always run the if body, even when \"Ada\" is first?", ["indexOf returns 0 which is falsy", "includes would fail too", "Strings cannot be searched", "The array is empty"], 0, ["Correct: 0 is falsy; compare with !== -1, or use includes.", "includes returns a boolean and works.", "They can.", "It has items."], 'if (!names.indexOf("Ada")) {\n  console.log("Ada not found");\n}'),
  Q("q-028-5", "Concept", "Which compare function sorts prices from highest to lowest?", ["(a, b) => a - b", "(a, b) => b - a", "(a, b) => a > b", "() => 0"], 1, ["Ascending.", "Correct.", "Booleans are not reliable compare results.", "Keeps the order."]),
  Q("q-028-6", "Compare two solutions", "A page needs a sorted view but the original list is used elsewhere. Which is better?", ["list.sort(cmp)", "[...list].sort(cmp)", "Both are the same", "list.reverse()"], 1, ["That reorders the shared list.", "Correct: sort a copy (or use toSorted).", "One mutates the shared data.", "Not a sort."])
 ],
 "summary": ["includes and indexOf search by value; find and findIndex search by rule.", "indexOf and findIndex return -1 when nothing is found.", "sort() compares text; pass (a, b) => a - b for numbers.", "sort mutates: copy first when the order matters elsewhere."],
 "relatedProject": "project-09", "next": "lesson-029",
 "prompts": PR("searching and sorting arrays", "Explain includes, indexOf, find, findIndex and sort with compare functions, using a product list.", "Ask me eight questions about search results and sort orders, including the default text sort of numbers.", "My numbers sort in a strange order like 100, 25, 5.", "Create three exercises that search and sort arrays of objects.", "Review my sorting code for mutation of shared data and incorrect compare functions.")
}
D28 = {"id": "debug-028", "slug": "cheapest-is-most-expensive", "lesson": "lesson-028", "level": 2, "category": "Logic error", "title": "\"Cheapest first\" shows the most expensive item",
 "problem": "Prices of 8, 75 and 120 are sorted \"cheapest first\", but the first card shows $120.",
 "reproduce": ["Press **Run Code**.", "Log the sorted prices.", "Look at what sort() compares by default."],
 "expected": "Cheapest: $8", "actual": "Cheapest: $120",
 "broken": """
  const prices = [75, 8, 120];
  const sorted = [...prices].sort();
  console.log(`Cheapest: $${sorted[0]}`);
 """,
 "fixed": """
  const prices = [75, 8, 120];
  const sorted = [...prices].sort((a, b) => a - b);
  console.log(`Cheapest: $${sorted[0]}`);
 """,
 "hints": ["Log sorted. Is it in numeric order?", "Default sort compares the values as text: \"120\" < \"75\" < \"8\".", "Pass (a, b) => a - b."],
 "tests": [{"name": "Prints Cheapest: $8", "kind": "output", "expect": ["Cheapest: $8"]}, {"name": "sorted ascending", "kind": "value", "expr": "sorted", "expect": [8, 75, 120]}],
 "rootCause": "Array.prototype.sort without a compare function converts elements to strings and orders them by character codes.",
 "prevention": ["Always pass a compare function when sorting numbers.", "Test with numbers of different lengths (8, 75, 120).", "Name compare functions, e.g. byPriceAscending."]}

# ------------------------------------------------------------------ Lesson 29
L29 = {
 "number": 29,
 "openingQuestion": "You have used for loops with indexes. JavaScript also offers for...of, forEach, entries() and keys(). Which loop should you reach for, and why?",
 "objective": "Iterate arrays with for, for...of, entries() and forEach, choose the right loop for the task, and iterate strings and arrays of objects.",
 "prerequisites": ["lesson-016", "lesson-028"], "estimatedMinutes": 40, "skills": ["arrays", "iteration"],
 "starter": {"code": "const fruits = [\"apple\", \"pear\", \"plum\"];\nfor (const fruit of fruits) console.log(fruit);\nfor (const [i, fruit] of fruits.entries()) console.log(i, fruit);\n", "note": "for...of gives values; entries() gives index and value pairs."},
 "beginner": [
  "`for (const item of list)` visits every element in order. It is the clearest loop when you need each value.",
  "When you also need the position, use `for (const [i, item] of list.entries())` or a classic `for (let i = 0; i < list.length; i++)`.",
  "`list.forEach((item, i) => { ... })` calls a function for each element. Lesson 31 explores it in depth.",
  "Arrays of objects are the most common data in real applications. Inside the loop, read properties of each object: `for (const order of orders) total += order.total;`."
 ],
 "professional": [
  "for...of uses the iteration protocol, so it also works on strings, Sets, Maps, NodeLists and generators. for...in iterates enumerable property keys (as strings, including inherited ones) and should not be used for arrays.",
  "`break`, `continue` and `return` work in for and for...of, but not inside a forEach callback. Use for...of when the loop may stop early.",
  "Mutating an array while iterating it (push or splice inside the loop) changes which elements are visited. Build a new array, or iterate a copy.",
  "`Object.entries(obj)` turns an object into [key, value] pairs, so the same for...of pattern iterates object data."
 ],
 "definitions": [
  {"term": "for...of", "definition": "A loop that visits each value of an iterable such as an array or string."},
  {"term": "entries()", "definition": "Returns [index, value] pairs for an array."},
  {"term": "Iterable", "definition": "A value that for...of can loop over, such as an array, string, Set or Map."},
  {"term": "for...in", "definition": "A loop over an object's property names; not intended for arrays."},
  {"term": "Array of objects", "definition": "A list where each element is an object with the same properties."}
 ],
 "visual": {"object": "object-019", "title": "Array search explorer", "caption": "Watch a loop compare each element in turn until it finds a match, and compare the result with includes, indexOf and find."},
 "examples": [
  EX("three-loops", "Three loops, one result", "Classic for, for...of and forEach can produce the same output.", """
    const colours = ["red", "green"];
    for (let i = 0; i < colours.length; i++) console.log("for:", colours[i]);
    for (const c of colours) console.log("of:", c);
    colours.forEach((c) => console.log("forEach:", c));
   """, ["for: red", "for: green", "of: red", "of: green", "forEach: red", "forEach: green"], ["Using for...in, which gives \"0\" and \"1\"."], "Print each colour in capitals with for...of.", ["for...of", "forEach"], "iteration", "theme picker"),
  EX("entries", "Index and value together", "entries() with destructuring gives both.", """
    const steps = ["Add to cart", "Checkout", "Pay"];
    for (const [i, step] of steps.entries()) {
      console.log(`Step ${i + 1}: ${step}`);
    }
   """, ["Step 1: Add to cart", "Step 2: Checkout", "Step 3: Pay"], ["Forgetting that i starts at 0."], "Mark the last step with \"(final)\".", ["entries()", "destructuring"], "entries", "checkout steps"),
  EX("objects-loop", "Looping over objects", "Each element is an object; read its properties.", """
    const orders = [
      { id: 1, total: 20, paid: true },
      { id: 2, total: 35, paid: false },
      { id: 3, total: 15, paid: true }
    ];
    let paidTotal = 0;
    for (const order of orders) {
      if (order.paid) paidTotal += order.total;
    }
    console.log("Paid:", paidTotal);
   """, ["Paid: 35"], ["Adding order instead of order.total."], "Count the unpaid orders too.", ["array of objects"], "objects in arrays", "sales report", difficulty="intermediate"),
  EX("string-iteration", "Strings are iterable", "for...of visits each character.", """
    const code = "A1B2C3";
    let letters = "";
    let digits = 0;
    for (const ch of code) {
      if (ch >= "0" && ch <= "9") digits++;
      else letters += ch;
    }
    console.log(letters, digits);
   """, ["ABC 3"], ["Using code.length with for...of; it is not needed."], "Count vowels in a word.", ["for...of", "strings"], "string iteration", "code validator", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "for-in-to-for-of", "title": "Values, not keys", "objective": "Replace for...in with for...of.",
   "starter": """
    const prices = [4, 6, 10];
    let total = 0;
    for (const p in prices) {
      total += p;
    }
    console.log("Total:", total);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Total: 20", "Total: 0012", "Total: 3", "An error"], "answer": 1, "explanation": "for...in gives the keys \"0\", \"1\", \"2\" as strings, so + joins text onto 0."},
   "instructions": ["Predict, then run.", "Change the loop so it adds the prices and prints `Total: 20`.", "Press **Run Tests**."],
   "sampleInput": "[4, 6, 10]", "expectedOutput": "Total: 20",
   "hints": ["What does for...in give for an array?", "for...of gives the values.", "for (const p of prices)"],
   "solution": """
    const prices = [4, 6, 10];
    let total = 0;
    for (const p of prices) {
      total += p;
    }
    console.log("Total:", total);
   """,
   "tests": [{"name": "Prints Total: 20", "kind": "output", "expect": ["Total: 20"]}, {"name": "Uses for...of", "kind": "check", "code": r"return /for\s*\(\s*const\s+\w+\s+of\s/.test(__jspa.source)", "expectText": "for (const … of …)"}]},
  {"type": "B", "slug": "numbered-list", "title": "Numbered list", "objective": "Use entries() for index and value.",
   "starter": """
    const guests = ["Ada", "Grace", "Linus"];
    // TODO: print "1. Ada", "2. Grace", "3. Linus" with for...of and entries()
   """,
   "instructions": ["Loop with `for (const [i, name] of guests.entries())`.", "Print each guest with a number starting at 1.", "Press **Run Tests**."],
   "sampleInput": "three guests", "expectedOutput": "1. Ada\n2. Grace\n3. Linus",
   "hints": ["entries() gives [index, value].", "The index starts at 0, so add 1.", "console.log(`${i + 1}. ${name}`);"],
   "solution": """
    const guests = ["Ada", "Grace", "Linus"];
    for (const [i, name] of guests.entries()) {
      console.log(`${i + 1}. ${name}`);
    }
   """,
   "tests": [{"name": "Prints the list", "kind": "output", "expect": ["1. Ada", "2. Grace", "3. Linus"]}, {"name": "Uses entries()", "kind": "check", "code": r"return /\.entries\(\)/.test(__jspa.source)", "expectText": "entries()"}]},
  {"type": "C", "slug": "stock-report", "title": "Low-stock report", "objective": "Iterate an array of objects and build a report.",
   "starter": """
    const stock = [
      { item: "Pens", qty: 40, min: 20 },
      { item: "Paper", qty: 5, min: 10 },
      { item: "Tape", qty: 2, min: 5 },
      { item: "Glue", qty: 12, min: 5 }
    ];
   """,
   "instructions": ["Loop over `stock` and collect the names of items below their `min` into `low`.", "Stop early if more than 5 low items are found (use for...of so break works).", "Print `Reorder: Paper, Tape`.", "Press **Run Tests**."],
   "sampleInput": "four items", "expectedOutput": "Reorder: Paper, Tape",
   "hints": ["Compare s.qty with s.min.", "push the item name into low.", "if (s.qty < s.min) low.push(s.item); if (low.length > 5) break;"],
   "solution": """
    const stock = [
      { item: "Pens", qty: 40, min: 20 },
      { item: "Paper", qty: 5, min: 10 },
      { item: "Tape", qty: 2, min: 5 },
      { item: "Glue", qty: 12, min: 5 }
    ];
    const low = [];
    for (const s of stock) {
      if (s.qty < s.min) low.push(s.item);
      if (low.length > 5) break;
    }
    console.log("Reorder:", low.join(", "));
   """,
   "tests": [{"name": "Prints the report", "kind": "output", "expect": ["Reorder: Paper, Tape"]}, {"name": "low is correct", "kind": "value", "expr": "low", "expect": ["Paper", "Tape"]}]}
 ],
 "prediction": {"code": "let out = \"\";\nfor (const k in [\"x\", \"y\"]) out += k;\nfor (const v of [\"x\", \"y\"]) out += v;\nconsole.log(out);\n", "question": "What is printed?", "options": ["01xy", "xyxy", "0101", "xy01"], "answer": 0, "explanation": "for...in gives the keys \"0\" and \"1\"; for...of gives the values."},
 "debugging": "debug-029",
 "scenario": {"title": "Daily orders dashboard", "text": "A dashboard loops over today's orders (an array of objects) to show the count, the paid total and a numbered list of orders that still need attention.", "code": "const orders = [{ id: 7, ok: true }, { id: 8, ok: false }];\nfor (const [i, o] of orders.entries()) {\n  if (!o.ok) console.log(`${i + 1}. order ${o.id} needs attention`);\n}\n"},
 "quiz": [
  Q("q-029-1", "Predict the output", "What is printed?", ["a b", "0 1", "undefined", "a"], 0, ["Correct: for...of gives values.", "That is for...in.", "Values are defined.", "Both are printed."], 'let s = "";\nfor (const x of ["a", "b"]) s += x + " ";\nconsole.log(s.trim());'),
  Q("q-029-2", "Concept", "Which loop should not be used to read array values?", ["for", "for...of", "for...in", "forEach"], 2, ["Fine.", "Fine.", "Correct: it gives keys as strings.", "Fine."]),
  Q("q-029-3", "Concept", "Where does break NOT work?", ["for", "for...of", "while", "inside a forEach callback"], 3, ["It works.", "It works.", "It works.", "Correct: it is a SyntaxError there."]),
  Q("q-029-4", "Predict the output", "What is printed?", ["[0, \"a\"]", "0 a", "a 0", "[\"a\", 0]"], 1, ["Destructuring splits the pair.", "Correct.", "Index comes first.", "Index comes first."], 'for (const [i, v] of ["a"].entries()) console.log(i, v);'),
  Q("q-029-5", "Identify the bug", "Why is total NaN?", ["for...of is wrong", "It adds the object, not its price", "total should start at 1", "objects cannot be looped"], 1, ["The loop is fine.", "Correct: use item.price.", "0 is right.", "They can."], 'let total = 0;\nfor (const item of cart) total += item;'),
  Q("q-029-6", "Compare two solutions", "You need each value and might stop early. Which loop?", ["forEach", "for...of", "for...in", "Both forEach and for...of"], 1, ["Cannot break.", "Correct.", "Gives keys.", "Only for...of can break."])
 ],
 "summary": ["for...of is the clearest loop for values.", "entries() gives index and value.", "forEach calls a function per element but cannot break.", "Avoid for...in for arrays."],
 "relatedProject": "project-09", "next": "lesson-030",
 "prompts": PR("iterating arrays", "Compare for, for...of, entries(), forEach and for...in with one shared example and say when each is the right choice.", "Show me six loops and ask what each prints, including one for...in trap.", "My loop adds up to a strange string like 0012 instead of a number.", "Create three exercises looping over arrays of objects with exact output.", "Review my loops and suggest the clearest loop type for each.")
}
D29 = {"id": "debug-029", "slug": "removing-skips-items", "lesson": "lesson-029", "level": 2, "category": "Mutation during iteration", "title": "Removing expired coupons skips some",
 "problem": "Two expired coupons are next to each other, and only one of them is removed.",
 "reproduce": ["Press **Run Code**.", "Log i and coupons[i] at the start of each pass.", "Watch what happens after splice."],
 "expected": "Active: SAVE5, FREESHIP", "actual": "Active: SAVE5, OLD2, FREESHIP",
 "broken": """
  const coupons = [
    { code: "SAVE5", expired: false },
    { code: "OLD1", expired: true },
    { code: "OLD2", expired: true },
    { code: "FREESHIP", expired: false }
  ];
  for (let i = 0; i < coupons.length; i++) {
    if (coupons[i].expired) coupons.splice(i, 1);
  }
  const active = [];
  for (const c of coupons) active.push(c.code);
  console.log("Active:", active.join(", "));
 """,
 "fixed": """
  const coupons = [
    { code: "SAVE5", expired: false },
    { code: "OLD1", expired: true },
    { code: "OLD2", expired: true },
    { code: "FREESHIP", expired: false }
  ];
  const active = [];
  for (const c of coupons) {
    if (!c.expired) active.push(c.code);
  }
  console.log("Active:", active.join(", "));
 """,
 "hints": ["After splice(i, 1), which element moves into position i?", "The loop then moves on to i + 1 and never checks the element that slid into i.", "Build a new list of active coupons instead of removing while looping."],
 "tests": [{"name": "Only active coupons", "kind": "output", "expect": ["Active: SAVE5, FREESHIP"]}, {"name": "active is correct", "kind": "value", "expr": "active", "expect": ["SAVE5", "FREESHIP"]}],
 "rootCause": "Removing elements while iterating forward shifts later elements left, so the element after each removed one is skipped.",
 "prevention": ["Do not mutate an array while looping over it.", "Build a new array of the items to keep (Lesson 33 shows filter).", "If you must splice, loop backwards."]}

# ------------------------------------------------------------------ Lesson 30
L30 = {
 "number": 30,
 "openingQuestion": "A to-do app adds tasks, completes them, removes them and counts what is left. How do you structure a small application around one array?",
 "objective": "Build a collection-based application: keep state in an array of objects, write functions that add, update, remove and summarise items, and test each operation.",
 "prerequisites": ["lesson-026", "lesson-027", "lesson-028", "lesson-029"], "estimatedMinutes": 55, "skills": ["arrays", "collections", "application-design"],
 "starter": {"code": "const tasks = [];\nfunction addTask(title) {\n  tasks.push({ id: tasks.length + 1, title, done: false });\n}\naddTask(\"Buy milk\");\naddTask(\"Call Ada\");\nconsole.log(tasks.length, tasks[1].title);\n", "note": "One array holds the state. Small functions change it in one well-defined way each."},
 "beginner": [
  "Many applications are a **collection** (an array of objects) plus operations on it: add, find, update, remove, list and count.",
  "Give each item a unique `id` so you can find it reliably, even when titles repeat or the order changes.",
  "Write one function per operation: `addTask`, `completeTask(id)`, `removeTask(id)`, `summary()`. Each function does one job and can be tested on its own.",
  "Keep display separate from data. A `render()` or `printList()` function reads the array and prints it; the other functions only change data."
 ],
 "professional": [
  "Generate ids from a counter (`nextId++`) rather than `length + 1`, which repeats ids after a removal.",
  "Two common styles: mutate a module-private array through a small API, or treat state as immutable and return a new array from every operation (`[...tasks, task]`, `tasks.map(...)`). The immutable style makes undo, history and change detection simple.",
  "Validate inputs at the boundary (empty titles, unknown ids) and return clear results or throw meaningful errors, instead of silently doing nothing.",
  "Test operations in sequence: add, update, remove, then check the summary. Sequences catch bugs, such as reused ids, that single calls do not."
 ],
 "definitions": [
  {"term": "Collection", "definition": "A group of similar items, usually stored as an array of objects."},
  {"term": "State", "definition": "The data an application holds at a moment in time."},
  {"term": "Unique id", "definition": "A value that identifies exactly one item in a collection."},
  {"term": "CRUD", "definition": "Create, Read, Update, Delete: the basic operations on a collection."},
  {"term": "Render", "definition": "Turning data into output that a person sees."}
 ],
 "visual": {"object": "object-016", "title": "Array operation explorer", "caption": "Try each collection operation on a sample array and compare the returned value with the array afterwards."},
 "examples": [
  EX("add-and-list", "Add and list", "A counter makes ids unique; printList only reads.", """
    const tasks = [];
    let nextId = 1;
    function addTask(title) {
      const task = { id: nextId++, title, done: false };
      tasks.push(task);
      return task;
    }
    function printList() {
      for (const t of tasks) console.log(`${t.done ? "[x]" : "[ ]"} ${t.id} ${t.title}`);
    }
    addTask("Buy milk");
    addTask("Call Ada");
    printList();
   """, ["[ ] 1 Buy milk", "[ ] 2 Call Ada"], ["Using tasks.length + 1 for ids, which repeats after a removal."], "Add a third task.", ["collections", "ids"], "collection state", "to-do list"),
  EX("update-by-id", "Update by id", "find returns the object itself, so changing it updates the collection.", """
    const tasks = [
      { id: 1, title: "Buy milk", done: false },
      { id: 2, title: "Call Ada", done: false }
    ];
    function completeTask(id) {
      const task = tasks.find((t) => t.id === id);
      if (!task) return false;
      task.done = true;
      return true;
    }
    console.log(completeTask(2), completeTask(9));
    console.log(tasks[1].done);
   """, ["true false", "true"], ["Updating a copy and wondering why the list did not change."], "Write a renameTask(id, title) function.", ["find", "update"], "updating items", "to-do list", difficulty="intermediate"),
  EX("remove-by-id", "Remove by id", "findIndex locates the item; splice removes it.", """
    const tasks = [
      { id: 1, title: "A" },
      { id: 2, title: "B" },
      { id: 3, title: "C" }
    ];
    function removeTask(id) {
      const i = tasks.findIndex((t) => t.id === id);
      if (i === -1) return null;
      return tasks.splice(i, 1)[0];
    }
    console.log(removeTask(2).title);
    console.log(tasks.map((t) => t.id).join(","));
    console.log(removeTask(2));
   """, ["B", "1,3", "null"], ["Calling splice(-1, 1) when the id is missing, which removes the last item."], "Return a clear message instead of null.", ["findIndex", "splice"], "removing items", "to-do list", difficulty="intermediate"),
  EX("summary", "Summarise the collection", "A summary function reads the state and returns numbers.", """
    const tasks = [
      { id: 1, done: true },
      { id: 2, done: false },
      { id: 3, done: true }
    ];
    function summary(list) {
      let done = 0;
      for (const t of list) if (t.done) done++;
      return { total: list.length, done, left: list.length - done };
    }
    const s = summary(tasks);
    console.log(`${s.done} of ${s.total} done, ${s.left} left`);
   """, ["2 of 3 done, 1 left"], ["Printing inside summary, which makes it hard to reuse."], "Add a percentage to the summary.", ["summary"], "summaries", "dashboard", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "unique-ids", "title": "Unique ids", "objective": "Generate ids that stay unique after removals.",
   "starter": """
    const notes = [];
    function addNote(text) {
      notes.push({ id: notes.length + 1, text });
    }
    addNote("one");
    addNote("two");
    notes.splice(0, 1);
    addNote("three");
    console.log(notes.map((n) => n.id).join(","));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["2,3", "2,2", "1,2", "1,3"], "answer": 1, "explanation": "After removing one note, length is 1, so the new note also gets id 2."},
   "instructions": ["Predict, then run.", "Use a `let nextId = 1` counter so ids never repeat.", "The output must be `2,3`.", "Press **Run Tests**."],
   "sampleInput": "add, add, remove, add", "expectedOutput": "2,3",
   "hints": ["length changes when items are removed.", "Keep a separate counter that only goes up.", "id: nextId++"],
   "solution": """
    const notes = [];
    let nextId = 1;
    function addNote(text) {
      notes.push({ id: nextId++, text });
    }
    addNote("one");
    addNote("two");
    notes.splice(0, 1);
    addNote("three");
    console.log(notes.map((n) => n.id).join(","));
   """,
   "tests": [{"name": "Ids stay unique", "kind": "output", "expect": ["2,3"]}, {"name": "Uses a counter", "kind": "check", "code": r"return /nextId\s*\+\+|\+\+\s*nextId/.test(__jspa.source)", "expectText": "nextId++"}]},
  {"type": "B", "slug": "toggle-task", "title": "Toggle a task", "objective": "Update an item found by id.",
   "starter": """
    const tasks = [
      { id: 1, title: "Plan", done: false },
      { id: 2, title: "Build", done: true }
    ];
    function toggleTask(id) {
      // TODO: flip done for the task with this id and return the new value, or null if not found
    }
    console.log(toggleTask(1), toggleTask(2), toggleTask(5));
   """,
   "instructions": ["Use find to get the task.", "Flip `done` with `!` and return the new value; return null when the id is unknown.", "Expected: `true false null`.", "Press **Run Tests**."],
   "sampleInput": "ids 1, 2, 5", "expectedOutput": "true false null",
   "hints": ["const task = tasks.find(...)", "Check for undefined before changing it.", "task.done = !task.done; return task.done;"],
   "solution": """
    const tasks = [
      { id: 1, title: "Plan", done: false },
      { id: 2, title: "Build", done: true }
    ];
    function toggleTask(id) {
      const task = tasks.find((t) => t.id === id);
      if (!task) return null;
      task.done = !task.done;
      return task.done;
    }
    console.log(toggleTask(1), toggleTask(2), toggleTask(5));
   """,
   "tests": [{"name": "Prints the results", "kind": "output", "expect": ["true false null"]}, {"name": "State updated", "kind": "value", "expr": "tasks.map((t) => t.done)", "expect": [True, False]}]},
  {"type": "C", "slug": "reading-list", "title": "Reading list application", "objective": "Build add, finish, remove and summary operations on one collection.",
   "starter": """
    const books = [];
    let nextId = 1;
    // Write addBook(title, pages), finishBook(id), removeBook(id) and stats()
    // stats() returns { count, finished, pagesRead } where pagesRead counts finished books only
   """,
   "instructions": ["`addBook` adds `{ id, title, pages, finished: false }` and returns the id.", "`finishBook(id)` marks a book finished; `removeBook(id)` removes it. Both return true, or false for an unknown id.", "Add \"Dune\" (412 pages), \"Emma\" (320) and \"Ulysses\" (730); finish Dune and Emma; remove Ulysses.", "Print `2 books, 2 finished, 732 pages read`.", "Press **Run Tests**."],
   "sampleInput": "three books", "expectedOutput": "2 books, 2 finished, 732 pages read",
   "hints": ["finishBook uses find; removeBook uses findIndex and splice.", "stats loops over books and adds pages only when finished.", "const s = stats(); console.log(`${s.count} books, ${s.finished} finished, ${s.pagesRead} pages read`);"],
   "solution": """
    const books = [];
    let nextId = 1;
    function addBook(title, pages) {
      const id = nextId++;
      books.push({ id, title, pages, finished: false });
      return id;
    }
    function finishBook(id) {
      const book = books.find((b) => b.id === id);
      if (!book) return false;
      book.finished = true;
      return true;
    }
    function removeBook(id) {
      const i = books.findIndex((b) => b.id === id);
      if (i === -1) return false;
      books.splice(i, 1);
      return true;
    }
    function stats() {
      let finished = 0, pagesRead = 0;
      for (const b of books) if (b.finished) { finished++; pagesRead += b.pages; }
      return { count: books.length, finished, pagesRead };
    }
    const dune = addBook("Dune", 412);
    const emma = addBook("Emma", 320);
    const ulysses = addBook("Ulysses", 730);
    finishBook(dune);
    finishBook(emma);
    removeBook(ulysses);
    const s = stats();
    console.log(`${s.count} books, ${s.finished} finished, ${s.pagesRead} pages read`);
   """,
   "tests": [{"name": "Prints the stats", "kind": "output", "expect": ["2 books, 2 finished, 732 pages read"]}, {"name": "Unknown id is rejected", "kind": "value", "expr": "[finishBook(99), removeBook(99)]", "expect": [False, False]}, {"name": "stats returns an object", "kind": "value", "expr": "stats()", "expect": {"count": 2, "finished": 2, "pagesRead": 732}}]}
 ],
 "prediction": {"code": "const list = [{ id: 1 }, { id: 2 }];\nconst i = list.findIndex((x) => x.id === 3);\nlist.splice(i, 1);\nconsole.log(list.map((x) => x.id));\n", "question": "What is printed?", "options": ["[1, 2]", "[1]", "[2]", "[]"], "answer": 1, "explanation": "findIndex returns -1, and splice(-1, 1) removes the last element. Always check for -1 first."},
 "debugging": "debug-030",
 "scenario": {"title": "Event sign-up list", "text": "A community event keeps attendees in an array of objects. Organisers add people, mark check-ins by id, remove cancellations and see live counts, all through small, tested functions.", "code": "const people = [{ id: 1, in: false }, { id: 2, in: true }];\nconst checkedIn = people.filter((p) => p.in).length;\nconsole.log(`${checkedIn} of ${people.length} checked in`);\n"},
 "quiz": [
  Q("q-030-1", "Concept", "Why give each item an id?", ["Arrays require it", "To find the exact item even if titles repeat or order changes", "To sort faster", "To save memory"], 1, ["They do not.", "Correct.", "Not the reason.", "Not the reason."]),
  Q("q-030-2", "Identify the bug", "What goes wrong when id 9 does not exist?", ["Nothing", "splice(-1, 1) removes the last item", "An error is thrown", "The array is cleared"], 1, ["It removes something.", "Correct: check for -1.", "No error.", "Only one item."], 'const i = items.findIndex((x) => x.id === 9);\nitems.splice(i, 1);'),
  Q("q-030-3", "Predict the output", "What is printed?", ["true", "false", "undefined", "An error"], 0, ["Correct: find returns the object in the array, so the change is visible.", "The object was changed.", "done was set.", "No error."], 'const a = [{ id: 1, done: false }];\na.find((t) => t.id === 1).done = true;\nconsole.log(a[0].done);'),
  Q("q-030-4", "Concept", "What does CRUD stand for?", ["Create, Read, Update, Delete", "Copy, Run, Undo, Debug", "Count, Remove, Use, Display", "None"], 0, ["Correct.", "No.", "No.", "It is a standard term."]),
  Q("q-030-5", "Concept", "Why separate render() from data functions?", ["It is required", "Data logic can be tested without output, and display can change independently", "It is faster", "It uses less code"], 1, ["Not required.", "Correct.", "Not the reason.", "Not the reason."]),
  Q("q-030-6", "Compare two solutions", "Which id strategy is safest?", ["length + 1", "A counter that only increases", "The item title", "Math.random()"], 1, ["Repeats after removals.", "Correct.", "Titles repeat.", "Can collide and is hard to test."])
 ],
 "summary": ["Applications often manage an array of objects.", "Give items unique ids from a counter.", "One small function per operation; check for not-found cases.", "Keep rendering separate from data changes."],
 "relatedProject": "project-09", "next": "lesson-031",
 "prompts": PR("collection-based applications", "Show me how to design a small to-do application around one array of objects with add, complete, remove and summary functions.", "Give me five sequences of collection operations and ask what the final state is.", "Removing an item from my list sometimes removes the wrong one.", "Specify two small collection applications (contacts, inventory) with operations and expected output.", "Review my collection functions for id handling, not-found cases and separation of display from data.")
}
D30 = {"id": "debug-030", "slug": "unknown-id-deletes-last", "lesson": "lesson-030", "level": 2, "category": "Edge case", "title": "Deleting an unknown contact deletes the last one",
 "problem": "A stale button tries to delete contact 7, which no longer exists, and the last contact in the list disappears.",
 "reproduce": ["Press **Run Code**.", "Log the index findIndex returns.", "Look up what splice does with a negative start."],
 "expected": "Contacts: Ada, Grace, Linus", "actual": "Contacts: Ada, Grace",
 "broken": """
  const contacts = [
    { id: 1, name: "Ada" },
    { id: 2, name: "Grace" },
    { id: 3, name: "Linus" }
  ];
  function removeContact(id) {
    const i = contacts.findIndex((c) => c.id === id);
    contacts.splice(i, 1);
  }
  removeContact(7);
  console.log("Contacts:", contacts.map((c) => c.name).join(", "));
 """,
 "fixed": """
  const contacts = [
    { id: 1, name: "Ada" },
    { id: 2, name: "Grace" },
    { id: 3, name: "Linus" }
  ];
  function removeContact(id) {
    const i = contacts.findIndex((c) => c.id === id);
    if (i === -1) return false;
    contacts.splice(i, 1);
    return true;
  }
  removeContact(7);
  console.log("Contacts:", contacts.map((c) => c.name).join(", "));
 """,
 "hints": ["What does findIndex return when nothing matches?", "splice(-1, 1) starts one from the end.", "Return early when i is -1."],
 "tests": [{"name": "Nothing deleted", "kind": "output", "expect": ["Contacts: Ada, Grace, Linus"]}, {"name": "Reports failure", "kind": "value", "expr": "removeContact(42)", "expect": False}],
 "rootCause": "findIndex returns -1 for a missing item, and splice treats a negative start as counting from the end, so the last element was removed.",
 "prevention": ["Always handle the not-found case (-1, undefined) before using a search result.", "Return a success value from update and delete functions.", "Test operations with ids that do not exist."]}

if __name__ == "__main__":
    for L in (L26, L27, L28, L29, L30): write_lesson(L)
    for D in (D26, D27, D28, D29, D30): write_debug(D)
    print("module 6 written")
