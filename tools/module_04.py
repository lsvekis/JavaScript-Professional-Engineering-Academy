"""Module 4 · Repetition and Problem Solving (Lessons 16–20)."""
from authoring import write_lesson, write_debug
from lessons_1_2 import P
from module_02 import Q, EX

# ------------------------------------------------------------------ Lesson 16
L16 = {
 "number": 16,
 "openingQuestion": "A receipt prints one line for each of 40 items. Would you write console.log 40 times?",
 "objective": "Write for loops with a start, condition and update, count up and down, step by more than one, and loop over the indexes of a string or array.",
 "prerequisites": ["lesson-013", "lesson-015"], "estimatedMinutes": 45, "skills": ["loops", "for-loop"],
 "starter": {"code": "for (let i = 1; i <= 3; i++) {\n  console.log(\"Item\", i);\n}\nconsole.log(\"Done\");\n", "note": "Change 3 to 5 and run again. The loop body is written once and runs as many times as the condition allows."},
 "beginner": [
  "A **loop** repeats a block of code. A `for` loop has three parts inside its brackets, separated by semicolons: a **start** (`let i = 1`), a **condition** (`i <= 3`) and an **update** (`i++`).",
  "Before every pass JavaScript checks the condition. If it is true the body runs, then the update runs. When the condition becomes false the loop ends and the program continues after the closing brace.",
  "`i` is the **loop counter**. It is a normal variable, so the body can use it: print it, multiply it, or use it as an index such as `items[i]`.",
  "Arrays and strings start at index 0, so a loop over them usually reads `for (let i = 0; i < items.length; i++)`. Use `<`, not `<=`, or you will read one position past the end."
 ],
 "professional": [
  "Each pass of a `for` loop with `let` gets a fresh binding of the counter, which is why closures created inside the loop capture the value of that pass. With `var` all closures share one variable.",
  "The three clauses are all optional: `for (;;)` is an infinite loop. Keep the counter's update in the header rather than the body so the loop's shape is visible at a glance.",
  "For reading every element, `for...of` (`for (const item of items)`) is clearer and avoids index errors. Use an index loop when you need the position, a custom step, or to walk backwards.",
  "Cache nothing manually for performance: modern engines optimise `i < arr.length`. Readability and correct boundaries matter far more than micro-optimisation."
 ],
 "definitions": [
  {"term": "Loop", "definition": "Code that repeats a block while a condition stays true."},
  {"term": "Iteration", "definition": "One pass through the body of a loop."},
  {"term": "Loop counter", "definition": "The variable, often i, that changes each iteration and controls when the loop stops."},
  {"term": "Increment (i++)", "definition": "Adds one to a variable."},
  {"term": "for...of", "definition": "A loop that gives each element of an array or string in turn."}
 ],
 "visual": {"object": "object-011", "title": "For-loop explorer", "caption": "Set the start, condition and step, then watch each check of the condition and each value of the counter."},
 "examples": [
  EX("count-up", "Counting up", "The counter starts at 1 and increases until the condition is false.", """
    for (let i = 1; i <= 5; i++) {
      console.log(i);
    }
   """, ["1", "2", "3", "4", "5"], ["Writing commas instead of semicolons between the three parts."], "Print the numbers 1 to 10.", ["for loop"], "for loop", "console program"),
  EX("count-down-step", "Counting down and stepping", "The update can subtract, or add more than one.", """
    for (let i = 3; i >= 1; i--) {
      console.log("T-minus", i);
    }
    for (let n = 0; n <= 20; n += 5) {
      console.log(n);
    }
   """, ["T-minus 3", "T-minus 2", "T-minus 1", "0", "5", "10", "15", "20"], ["Counting down with i++, which never makes i >= 1 false."], "Print the even numbers from 10 down to 0.", ["for loop", "step"], "loop update", "timer"),
  EX("loop-array", "Looping over an array by index", "Indexes run from 0 to length - 1.", """
    const items = ["Pen", "Notebook", "Bag"];
    for (let i = 0; i < items.length; i++) {
      console.log(`${i + 1}. ${items[i]}`);
    }
   """, ["1. Pen", "2. Notebook", "3. Bag"], ["Using i <= items.length, which reads items[3] as undefined."], "Add a fourth item and check that the loop still works without changes.", ["arrays", "index"], "array iteration", "shopping list"),
  EX("for-of", "for...of for each value", "When you need values rather than positions, for...of is shorter.", """
    const prices = [4.5, 12, 3.25];
    let total = 0;
    for (const price of prices) {
      total += price;
    }
    console.log("Total:", total);
    for (const letter of "JS") {
      console.log(letter);
    }
   """, ["Total: 19.75", "J", "S"], ["Using for...in on arrays, which gives index strings, not values."], "Count how many prices are above 4.", ["for...of", "accumulator"], "for...of", "checkout", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-receipt-loop", "title": "Fix the receipt loop", "objective": "Correct a loop boundary so every item prints exactly once.",
   "starter": """
    const items = ["Apples", "Bread", "Milk"];
    for (let i = 0; i <= items.length; i++) {
      console.log("-", items[i]);
    }
   """,
   "prediction": {"question": "What is the last line the starter prints?", "options": ["- Milk", "- undefined", "An error", "- Apples"], "answer": 1, "explanation": "With <= the loop runs for i = 3, and items[3] does not exist."},
   "instructions": ["Predict, then run.", "Change the condition so the loop prints exactly three lines.", "Press **Run Tests**."],
   "sampleInput": "three items", "expectedOutput": "- Apples\n- Bread\n- Milk",
   "hints": ["The last valid index is length - 1.", "The loop must stop before i reaches items.length.", "for (let i = 0; i < items.length; i++)"],
   "solution": """
    const items = ["Apples", "Bread", "Milk"];
    for (let i = 0; i < items.length; i++) {
      console.log("-", items[i]);
    }
   """,
   "tests": [{"name": "Prints three items", "kind": "output", "expect": ["- Apples", "- Bread", "- Milk"]}, {"name": "Uses < length", "kind": "check", "code": r"return /i\s*<\s*items\.length/.test(__jspa.source)", "expectText": "i < items.length"}]},
  {"type": "B", "slug": "times-table", "title": "Times table", "objective": "Use the counter in a calculation.",
   "starter": """
    const n = 7;
    // TODO: print "7 x 1 = 7" up to "7 x 5 = 35" with a for loop
   """,
   "instructions": ["Write a `for` loop from 1 to 5.", "Each line reads `7 x i = result`, using a template literal.", "Press **Run Tests**."],
   "sampleInput": "n = 7", "expectedOutput": "7 x 1 = 7 … 7 x 5 = 35",
   "hints": ["Start at 1 and stop after 5.", "The result is n * i.", "console.log(`${n} x ${i} = ${n * i}`);"],
   "solution": """
    const n = 7;
    for (let i = 1; i <= 5; i++) {
      console.log(`${n} x ${i} = ${n * i}`);
    }
   """,
   "tests": [{"name": "Prints five lines", "kind": "output", "expect": ["7 x 1 = 7", "7 x 2 = 14", "7 x 3 = 21", "7 x 4 = 28", "7 x 5 = 35"]}, {"name": "Uses a for loop", "kind": "check", "code": r"return /for\s*\(/.test(__jspa.source) && (__jspa.source.match(/console\.log/g) || []).length === 1", "expectText": "one console.log inside a for loop"}]},
  {"type": "C", "slug": "order-total", "title": "Order total", "objective": "Accumulate a total with a loop.",
   "starter": """
    const quantities = [2, 1, 3];
    const unitPrices = [4, 10, 2.5];
   """,
   "instructions": ["Loop over the indexes and add `quantities[i] * unitPrices[i]` to a variable `total`.", "Print `Order total: $25.50` using toFixed(2).", "Press **Run Tests**."],
   "sampleInput": "three lines", "expectedOutput": "Order total: $25.50",
   "hints": ["Start total at 0 with let.", "Both arrays share the same index i.", "total += quantities[i] * unitPrices[i];"],
   "solution": """
    const quantities = [2, 1, 3];
    const unitPrices = [4, 10, 2.5];
    let total = 0;
    for (let i = 0; i < quantities.length; i++) {
      total += quantities[i] * unitPrices[i];
    }
    console.log(`Order total: $${total.toFixed(2)}`);
   """,
   "tests": [{"name": "Prints the total", "kind": "output", "expect": ["Order total: $25.50"]}, {"name": "total is 25.5", "kind": "value", "expr": "total", "expect": 25.5}, {"name": "Uses a loop", "kind": "check", "code": r"return /for\s*\(/.test(__jspa.source)", "expectText": "a for loop"}]}
 ],
 "prediction": {"code": "let out = \"\";\nfor (let i = 0; i < 4; i += 2) {\n  out += i;\n}\nconsole.log(out);\n", "question": "What is printed?", "options": ["02", "0246", "024", "6"], "answer": 0, "explanation": "i is 0, then 2; at 4 the condition is false. out is a string, so the digits join: \"02\"."},
 "debugging": "debug-016",
 "scenario": {"title": "Printing a receipt", "text": "A point-of-sale screen prints one line per cart item and a total. The number of items changes with every customer, so the code must loop over the array instead of printing fixed lines.", "code": "const cart = [\"Tea\", \"Scone\"];\nfor (let i = 0; i < cart.length; i++) {\n  console.log(`${i + 1}. ${cart[i]}`);\n}\n"},
 "quiz": [
  Q("q-016-1", "Predict the output", "How many lines are printed?", ["2", "3", "4", "0"], 1, ["i takes three values.", "Correct: 0, 1 and 2.", "The condition is < 3.", "The condition starts true."], 'for (let i = 0; i < 3; i++) {\n  console.log(i);\n}'),
  Q("q-016-2", "Concept", "Which part of a for loop runs after every iteration?", ["The start", "The condition", "The update", "None of them"], 2, ["The start runs once.", "The condition runs before each iteration.", "Correct.", "The update runs after each pass."]),
  Q("q-016-3", "Identify the bug", "Why does this print undefined at the end?", ["for loops cannot read arrays", "<= reads one index past the end", "i should start at 1", "The array is empty"], 1, ["They can.", "Correct.", "Starting at 1 would skip the first item.", "It has two items."], 'const a = ["x", "y"];\nfor (let i = 0; i <= a.length; i++) console.log(a[i]);'),
  Q("q-016-4", "Predict the output", "What is printed last?", ["10", "8", "6", "12"], 1, ["10 is not < 10.", "Correct: 0, 2, 4, 6, 8.", "The loop continues past 6.", "The loop stops before 10."], 'for (let i = 0; i < 10; i += 2) console.log(i);'),
  Q("q-016-5", "Concept", "Which loop gives each value of an array directly?", ["for...in", "for...of", "do...while", "if"], 1, ["for...in gives keys.", "Correct.", "That is a different loop.", "if is not a loop."]),
  Q("q-016-6", "Compare two solutions", "To print five items, which is better?", ["Five console.log lines", "One console.log inside a loop", "They are identical in every way", "Neither"], 1, ["That breaks when the list changes.", "Correct: it adapts to any length.", "The loop adapts to the data.", "The loop is the right tool."])
 ],
 "summary": ["A for loop has start; condition; update.", "The condition is checked before every iteration.", "Arrays run from index 0 to length - 1, so use <.", "for...of gives each value when the index is not needed."],
 "relatedProject": "project-09", "next": "lesson-017",
 "prompts": [
  P("Concept explanation", "for loops", "I am learning for loops.", "Explain start, condition and update with a step-by-step trace of a loop from 1 to 3.", "Beginner level.", "I can trace a loop on paper.", "Give me three loops to trace."),
  P("Code prediction", "Loop tracing drill", "I know the three parts of a for loop.", "Show me six short loops and ask how many times each runs and what it prints.", "Wait for my answers.", "Include counting down and steps of 2 or 5.", "Explain any I miss with a trace table."),
  P("Debugging", "Undefined at the end", "My loop prints undefined after the last item.", "Help me find the boundary mistake with questions.", "No direct answer at first.", "I fix it myself.", "Suggest a console.log that reveals the index."),
  P("Exercise generation", "Loop practice", "I finished the order total exercise.", "Create three loop exercises with shopping data.", "Fictional data, exact output.", "One counts down, one steps by 5, one totals an array.", "Include solutions in a hidden section."),
  P("Code review", "Repeated lines", "My program repeats console.log ten times with small changes.", "Show me how to replace them with a loop.", "Keep output identical.", "Only one console.log remains.", "Explain the counter values.")
 ]
}
D16 = {"id": "debug-016", "slug": "receipt-skips-first-item", "lesson": "lesson-016", "level": 1, "category": "Off-by-one error", "title": "The receipt skips the first item",
 "problem": "A three-item receipt only shows two items and the total is too low.",
 "reproduce": ["Press **Run Code**.", "Count the item lines.", "Log i at the start of each iteration."],
 "expected": "Total: $9", "actual": "Total: $7",
 "broken": """
  const prices = [2, 3, 4];
  let total = 0;
  for (let i = 1; i < prices.length; i++) {
    total += prices[i];
  }
  console.log(`Total: $${total}`);
 """,
 "fixed": """
  const prices = [2, 3, 4];
  let total = 0;
  for (let i = 0; i < prices.length; i++) {
    total += prices[i];
  }
  console.log(`Total: $${total}`);
 """,
 "hints": ["Which index holds the first price?", "The loop starts at 1.", "Start the counter at 0."],
 "tests": [{"name": "Prints Total: $9", "kind": "output", "expect": ["Total: $9"]}, {"name": "total is 9", "kind": "value", "expr": "total", "expect": 9}],
 "rootCause": "Array indexes start at 0. Starting the counter at 1 skips the first element.",
 "prevention": ["Start index loops at 0 unless there is a reason not to.", "Prefer for...of when you need every value.", "Test with a list where the first item is distinctive."]}

# ------------------------------------------------------------------ Lesson 17
L17 = {
 "number": 17,
 "openingQuestion": "A savings app asks: how many months until I reach $1,000? You do not know the number of repetitions in advance. How can a loop handle that?",
 "objective": "Use while loops when the number of iterations is unknown, use do...while when the body must run at least once, and prevent infinite loops.",
 "prerequisites": ["lesson-016"], "estimatedMinutes": 40, "skills": ["loops", "while-loop"],
 "starter": {"code": "let balance = 100;\nlet months = 0;\nwhile (balance < 150) {\n  balance += 20;\n  months++;\n}\nconsole.log(months, balance);\n", "note": "The loop keeps going while the condition is true. Something in the body must eventually make it false."},
 "beginner": [
  "A `while` loop has only a condition: `while (condition) { ... }`. It checks the condition, runs the body if it is true, and checks again.",
  "Use `while` when you do not know how many times to repeat, only when to stop: until a balance reaches a goal, until a user types \"quit\", until there is no more data.",
  "The body must change something the condition depends on. If nothing changes, the condition stays true forever: an **infinite loop**. The academy stops runaway loops for you; a real browser tab would freeze.",
  "`do { ... } while (condition);` runs the body first and checks afterwards, so the body always runs at least once. It suits menus and \"ask again\" prompts."
 ],
 "professional": [
  "Any `for` loop can be written as a `while` loop and vice versa. Choose `for` when a counter controls the loop and `while` when a state condition does; the choice communicates intent.",
  "Guard loops that depend on external data with a maximum iteration count, for example `while (!done && attempts < MAX_ATTEMPTS)`, so bad data cannot hang the program.",
  "Floating-point conditions such as `while (x !== 1)` with `x += 0.1` may never become false. Compare with `<` or `>=`, or work in integers (cents).",
  "In async code, polling with a `while` loop blocks the thread. Use timers, events or `await` inside an async loop instead."
 ],
 "definitions": [
  {"term": "while loop", "definition": "A loop that repeats while its condition is true, checking before each pass."},
  {"term": "do...while loop", "definition": "A loop that runs its body once, then repeats while its condition is true."},
  {"term": "Infinite loop", "definition": "A loop whose condition never becomes false."},
  {"term": "Sentinel value", "definition": "A special value, such as \"quit\" or -1, that signals a loop to stop."},
  {"term": "Loop guard", "definition": "An extra condition, such as a maximum number of attempts, that stops a loop safely."}
 ],
 "visual": {"object": "object-012", "title": "While-loop condition tracker", "caption": "Step through a while loop and watch the condition being checked before every pass."},
 "examples": [
  EX("savings-goal", "Until a goal is reached", "The number of months is the result, not the input.", """
    let balance = 400;
    let months = 0;
    while (balance < 1000) {
      balance += 150;
      months++;
    }
    console.log(`Goal reached in ${months} months with $${balance}`);
   """, ["Goal reached in 4 months with $1000"], ["Forgetting months++ and always printing 0."], "Change the deposit to 120 and predict the months.", ["while loop"], "while loop", "savings app"),
  EX("halving", "Halving until small", "Each pass changes the value the condition checks.", """
    let size = 64;
    let steps = 0;
    while (size > 1) {
      size = size / 2;
      steps++;
    }
    console.log(steps);
   """, ["6"], ["Writing size / 2 without assigning it, so size never changes."], "Start at 1000 and use Math.floor when halving.", ["while loop", "state change"], "loop condition", "image resizing", difficulty="intermediate"),
  EX("do-while-menu", "do...while runs at least once", "Even when the condition is false at the start, the body runs one time.", """
    let attempts = 0;
    do {
      attempts++;
      console.log("Showing menu, attempt", attempts);
    } while (attempts < 0);
    console.log("attempts:", attempts);
   """, ["Showing menu, attempt 1", "attempts: 1"], ["Expecting do...while to skip the body when the condition is false."], "Change the condition to attempts < 3 and predict the output.", ["do...while"], "do...while", "menu"),
  EX("sentinel", "Stopping at a sentinel", "The loop reads values until it finds the stop marker.", """
    const inputs = ["add", "add", "quit", "add"];
    let i = 0;
    let added = 0;
    while (inputs[i] !== "quit") {
      added++;
      i++;
    }
    console.log("Commands before quit:", added);
   """, ["Commands before quit: 2"], ["Forgetting i++ so the loop reads the same input forever."], "Add a guard so the loop also stops at the end of the array.", ["sentinel"], "sentinel value", "command line", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "countdown-stops", "title": "Make the countdown stop", "objective": "Change the state a while condition depends on.",
   "starter": """
    let seconds = 3;
    while (seconds > 0) {
      console.log(seconds);
      seconds - 1;
    }
    console.log("Go!");
   """,
   "prediction": {"question": "What happens when the starter runs?", "options": ["3 2 1 Go!", "It never stops and the academy halts it", "It prints Go! only", "An error"], "answer": 1, "explanation": "seconds - 1 calculates a value but never stores it, so seconds stays 3."},
   "instructions": ["Predict, then run. The academy stops the runaway loop.", "Fix the line so seconds actually decreases.", "Output: 3, 2, 1, Go!", "Press **Run Tests**."],
   "sampleInput": "seconds = 3", "expectedOutput": "3\n2\n1\nGo!",
   "hints": ["Is seconds ever assigned a new value?", "An expression on its own does not change a variable.", "seconds--; or seconds = seconds - 1;"],
   "solution": """
    let seconds = 3;
    while (seconds > 0) {
      console.log(seconds);
      seconds--;
    }
    console.log("Go!");
   """,
   "tests": [{"name": "Counts down then Go!", "kind": "output", "expect": ["3", "2", "1", "Go!"]}, {"name": "Uses while", "kind": "check", "code": r"return /while\s*\(/.test(__jspa.source)", "expectText": "a while loop"}]},
  {"type": "B", "slug": "doubling-days", "title": "Doubling followers", "objective": "Count iterations until a condition is met.",
   "starter": """
    let followers = 50;
    let days = 0;
    // TODO: double followers each day until it is at least 1000
    console.log(`${days} days, ${followers} followers`);
   """,
   "instructions": ["Write a `while` loop that doubles `followers` and adds 1 to `days` each pass.", "Stop when followers is at least 1000.", "Expected: `5 days, 1600 followers`.", "Press **Run Tests**."],
   "sampleInput": "50 followers", "expectedOutput": "5 days, 1600 followers",
   "hints": ["Loop while followers < 1000.", "Two changes per pass: followers and days.", "followers *= 2; days++;"],
   "solution": """
    let followers = 50;
    let days = 0;
    while (followers < 1000) {
      followers *= 2;
      days++;
    }
    console.log(`${days} days, ${followers} followers`);
   """,
   "tests": [{"name": "Prints the result", "kind": "output", "expect": ["5 days, 1600 followers"]}, {"name": "days is 5", "kind": "value", "expr": "days", "expect": 5}, {"name": "Uses while", "kind": "check", "code": r"return /while\s*\(/.test(__jspa.source)", "expectText": "a while loop"}]},
  {"type": "C", "slug": "pin-attempts", "title": "PIN attempts with a guard", "objective": "Combine a sentinel condition with a maximum attempt guard.",
   "starter": """
    const correctPin = "2580";
    const typed = ["1111", "0000", "2580", "9999"];
    const MAX_ATTEMPTS = 3;
   """,
   "instructions": ["Loop through `typed` with a counter `attempts` until the PIN is correct or `MAX_ATTEMPTS` is reached.", "Set `unlocked` to true when the correct PIN is found.", "Print `Unlocked after 3 attempts`.", "Press **Run Tests**."],
   "sampleInput": "three attempts", "expectedOutput": "Unlocked after 3 attempts",
   "hints": ["Two conditions: not unlocked AND attempts below the maximum.", "Inside the loop compare typed[attempts] with correctPin, then add 1 to attempts.", "while (!unlocked && attempts < MAX_ATTEMPTS) { unlocked = typed[attempts] === correctPin; attempts++; }"],
   "solution": """
    const correctPin = "2580";
    const typed = ["1111", "0000", "2580", "9999"];
    const MAX_ATTEMPTS = 3;
    let attempts = 0;
    let unlocked = false;
    while (!unlocked && attempts < MAX_ATTEMPTS) {
      unlocked = typed[attempts] === correctPin;
      attempts++;
    }
    console.log(unlocked ? `Unlocked after ${attempts} attempts` : "Locked");
   """,
   "tests": [{"name": "Unlocks on attempt 3", "kind": "output", "expect": ["Unlocked after 3 attempts"]}, {"name": "unlocked is true", "kind": "value", "expr": "unlocked", "expect": True}, {"name": "Uses the guard", "kind": "check", "code": r"return /MAX_ATTEMPTS/.test(__jspa.source.split('const MAX_ATTEMPTS')[1] || '')", "expectText": "the loop condition uses MAX_ATTEMPTS"}]}
 ],
 "prediction": {"code": "let n = 10;\ndo {\n  n += 5;\n} while (n < 10);\nconsole.log(n);\n", "question": "What is printed?", "options": ["10", "15", "20", "Nothing"], "answer": 1, "explanation": "do...while runs once (n becomes 15) before checking the condition, which is then false."},
 "debugging": "debug-017",
 "scenario": {"title": "Retrying a download", "text": "An app retries a failed download until it succeeds, but never more than three times. A while loop with a success flag and an attempt guard expresses both rules.", "code": "const results = [false, false, true];\nlet attempt = 0;\nlet ok = false;\nwhile (!ok && attempt < 3) {\n  ok = results[attempt];\n  attempt++;\n}\nconsole.log(ok, attempt);\n"},
 "quiz": [
  Q("q-017-1", "Predict the output", "What is printed?", ["3", "4", "0", "It never ends"], 0, ["Correct: 0 → 1 → 2 → 3 and then the condition fails.", "The loop stops when n is 3.", "n changes in the body.", "n increases each pass."], 'let n = 0;\nwhile (n < 3) n++;\nconsole.log(n);'),
  Q("q-017-2", "Concept", "When does do...while check its condition?", ["Before the first pass", "After each pass", "Never", "Only once"], 1, ["That is while.", "Correct.", "It checks after every pass.", "It checks after every pass."]),
  Q("q-017-3", "Identify the bug", "Why does this never stop?", ["while needs a counter", "total is never changed", "100 is too large", "while cannot use <"], 1, ["It needs state that changes.", "Correct: total + 10 is not stored.", "Any number would loop forever.", "It can."], 'let total = 0;\nwhile (total < 100) {\n  total + 10;\n}'),
  Q("q-017-4", "Concept", "Which loop fits \"repeat until the user types quit\"?", ["for with a fixed count", "while", "if", "switch"], 1, ["The count is unknown.", "Correct.", "if does not repeat.", "switch does not repeat."]),
  Q("q-017-5", "Predict the output", "What is printed?", ["0", "1", "Nothing", "An error"], 1, ["The body runs before the check.", "Correct: the body runs once.", "do...while always runs once.", "This is valid."], 'let x = 0;\ndo { x++; } while (false);\nconsole.log(x);'),
  Q("q-017-6", "Compare two solutions", "A loop reads server data. What makes it safer?", ["No condition", "A maximum attempts guard", "Using == instead of ===", "Removing the update"], 1, ["That loops forever.", "Correct.", "Equality style is unrelated.", "Then it never stops."])
 ],
 "summary": ["while repeats while a condition is true, checking first.", "do...while runs at least once.", "The body must change what the condition depends on.", "Add a maximum-attempts guard when data controls the loop."],
 "relatedProject": "project-09", "next": "lesson-018",
 "prompts": [
  P("Concept explanation", "while and do...while", "I know for loops.", "Explain when to use while and do...while instead, with three real situations each.", "Beginner level.", "I can choose the right loop.", "Ask me to pick a loop for five situations."),
  P("Code prediction", "Loop condition drill", "I know while loops.", "Give me six while and do...while loops and ask what each prints.", "Include one infinite loop.", "Each has one answer.", "Explain the state change each time."),
  P("Debugging", "Frozen program", "My while loop never ends.", "Ask me questions that lead me to the variable that never changes.", "No direct answer.", "I fix it myself.", "Suggest a loop guard."),
  P("Exercise generation", "Unknown repetitions", "I finished the doubling followers exercise.", "Create three exercises where the number of repetitions must be calculated.", "Fictional data, exact output.", "Use money, time and growth.", "Include expected output."),
  P("Code review", "Loop safety", "My loop retries until a request succeeds.", "Review it for infinite-loop risks.", "Suggest guards and clear names.", "The loop always terminates.", "List the changes.")
 ]
}
D17 = {"id": "debug-017", "slug": "savings-one-month-short", "lesson": "lesson-017", "level": 1, "category": "Logic error", "title": "The savings plan stops one month early",
 "problem": "The app says the $500 goal is reached, but the balance it prints is below $500.",
 "reproduce": ["Press **Run Code**.", "Compare the balance with the goal.", "Trace the condition for each month."],
 "expected": "Month 5: $500", "actual": "Month 4: $400",
 "broken": """
  const GOAL = 500;
  let balance = 0;
  let month = 0;
  while (balance < GOAL - 100) {
    balance += 100;
    month++;
  }
  console.log(`Month ${month}: $${balance}`);
 """,
 "fixed": """
  const GOAL = 500;
  let balance = 0;
  let month = 0;
  while (balance < GOAL) {
    balance += 100;
    month++;
  }
  console.log(`Month ${month}: $${balance}`);
 """,
 "hints": ["The loop should stop when the goal is reached, not before.", "What is GOAL - 100?", "Loop while balance < GOAL."],
 "tests": [{"name": "Prints Month 5: $500", "kind": "output", "expect": ["Month 5: $500"]}, {"name": "balance reaches the goal", "kind": "value", "expr": "balance >= GOAL", "expect": True}],
 "rootCause": "The condition subtracted a deposit from the goal, so the loop stopped one deposit early.",
 "prevention": ["Write the condition from the stop rule: keep going while the goal is not reached.", "Check the final state after the loop.", "Avoid adjusting conditions by hand to fix output."]}

# ------------------------------------------------------------------ Lesson 18
L18 = {
 "number": 18,
 "openingQuestion": "You are searching 10,000 orders for one order number. Once you find it, should the loop keep checking the rest?",
 "objective": "Use break to leave a loop early and continue to skip one iteration, and decide when a flag or condition is clearer.",
 "prerequisites": ["lesson-016", "lesson-017"], "estimatedMinutes": 35, "skills": ["loops", "control-flow"],
 "starter": {"code": "const orders = [\"A10\", \"B22\", \"C31\", \"D45\"];\nfor (const id of orders) {\n  console.log(\"Checking\", id);\n  if (id === \"B22\") {\n    console.log(\"Found it\");\n    break;\n  }\n}\n", "note": "Remove break and run again. Count how many orders are checked."},
 "beginner": [
  "`break` stops the loop immediately. The program continues with the first line after the loop.",
  "`continue` skips the rest of the current iteration and jumps to the next one. In a `for` loop the update still runs.",
  "Use `break` when you have found what you need (a search) or when continuing would be wrong (an error). Use `continue` to skip items that do not apply, such as empty lines or cancelled orders.",
  "Both only affect the innermost loop they are in."
 ],
 "professional": [
  "Labels (`outer: for (...)`) let `break outer` or `continue outer` target an enclosing loop. They are legal but rare; extracting a function and using `return` is usually clearer.",
  "With `while`, a `continue` placed before the counter update creates an infinite loop. Update the counter first, or use `for`.",
  "Array methods such as `find`, `some` and `findIndex` stop early on their own and often replace a loop with break. `forEach` cannot be stopped with break.",
  "Too many break/continue statements make control flow hard to follow. A guard-clause `continue` at the top of the body is a readable pattern; scattered breaks are not."
 ],
 "definitions": [
  {"term": "break", "definition": "Leaves the current loop immediately."},
  {"term": "continue", "definition": "Skips the rest of the current iteration and moves to the next."},
  {"term": "Early exit", "definition": "Stopping a loop as soon as the answer is known."},
  {"term": "Flag", "definition": "A boolean variable that records whether something happened."},
  {"term": "Guard clause", "definition": "A check at the start of a block that skips or exits when the input does not apply."}
 ],
 "visual": {"object": "object-012", "title": "Loop control tracker", "caption": "Step through break and continue and see which lines are skipped."},
 "examples": [
  EX("break-search", "break ends a search", "Once the item is found there is no need to look further.", """
    const stock = [12, 0, 7, 0, 3];
    let firstEmpty = -1;
    for (let i = 0; i < stock.length; i++) {
      if (stock[i] === 0) {
        firstEmpty = i;
        break;
      }
    }
    console.log("First empty shelf:", firstEmpty);
   """, ["First empty shelf: 1"], ["Forgetting break, which reports the last empty shelf (3) instead."], "Find the first shelf with fewer than 5 items.", ["break"], "break", "inventory"),
  EX("continue-skip", "continue skips items", "Cancelled orders are skipped without nesting the rest of the body.", """
    const orders = [
      { id: 1, status: "paid", total: 20 },
      { id: 2, status: "cancelled", total: 50 },
      { id: 3, status: "paid", total: 15 }
    ];
    let revenue = 0;
    for (const order of orders) {
      if (order.status === "cancelled") continue;
      revenue += order.total;
    }
    console.log("Revenue:", revenue);
   """, ["Revenue: 35"], ["Using break instead of continue and stopping at the first cancelled order."], "Also skip orders with a total under 16.", ["continue", "guard clause"], "continue", "sales report", difficulty="intermediate"),
  EX("odd-numbers", "continue in a counting loop", "The update i++ still runs after continue.", """
    let line = "";
    for (let i = 1; i <= 9; i++) {
      if (i % 2 === 0) continue;
      line += i + " ";
    }
    console.log(line.trim());
   """, ["1 3 5 7 9"], ["Thinking continue restarts the loop from the beginning."], "Skip multiples of 3 instead.", ["continue", "%"], "loop control", "console program"),
  EX("flag-alternative", "A flag instead of break", "A condition in the loop header can replace break.", """
    const temps = [18, 21, 26, 30];
    let i = 0;
    let found = false;
    while (i < temps.length && !found) {
      found = temps[i] > 25;
      i++;
    }
    console.log(found, "at index", i - 1);
   """, ["true at index 2"], ["Forgetting that i was incremented after the match."], "Rewrite with a for loop and break, then compare readability.", ["flag"], "flag", "weather", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "stop-at-first-match", "title": "Stop at the first match", "objective": "Add break so a search reports the first match.",
   "starter": """
    const names = ["Ana", "Ben", "Bea", "Cal"];
    let match = "";
    for (const name of names) {
      if (name.startsWith("B")) {
        match = name;
      }
    }
    console.log("First B name:", match);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["First B name: Ben", "First B name: Bea", "First B name: Cal", "First B name: "], "answer": 1, "explanation": "Without break the later match Bea overwrites Ben."},
   "instructions": ["Predict, then run.", "Add `break` so the loop stops at the first match.", "Press **Run Tests**."],
   "sampleInput": "four names", "expectedOutput": "First B name: Ben",
   "hints": ["The loop keeps going after Ben.", "Leave the loop as soon as match is set.", "Add break; after match = name;"],
   "solution": """
    const names = ["Ana", "Ben", "Bea", "Cal"];
    let match = "";
    for (const name of names) {
      if (name.startsWith("B")) {
        match = name;
        break;
      }
    }
    console.log("First B name:", match);
   """,
   "tests": [{"name": "Prints Ben", "kind": "output", "expect": ["First B name: Ben"]}, {"name": "Uses break", "kind": "check", "code": r"return /\bbreak\b/.test(__jspa.source)", "expectText": "break"}]},
  {"type": "B", "slug": "skip-blank-lines", "title": "Skip blank lines", "objective": "Use continue as a guard clause.",
   "starter": """
    const lines = ["milk", "", "eggs", "   ", "bread"];
    let count = 0;
    for (const line of lines) {
      // TODO: skip blank lines with continue
      count++;
      console.log(count + ". " + line.trim());
    }
   """,
   "instructions": ["At the top of the loop body, `continue` when the trimmed line is empty.", "The output is three numbered lines.", "Press **Run Tests**."],
   "sampleInput": "five lines, two blank", "expectedOutput": "1. milk\n2. eggs\n3. bread",
   "hints": ["A line of spaces becomes \"\" after trim().", "if (line.trim() === \"\") ...", "if (line.trim() === \"\") continue;"],
   "solution": """
    const lines = ["milk", "", "eggs", "   ", "bread"];
    let count = 0;
    for (const line of lines) {
      if (line.trim() === "") continue;
      count++;
      console.log(count + ". " + line.trim());
    }
   """,
   "tests": [{"name": "Three numbered lines", "kind": "output", "expect": ["1. milk", "2. eggs", "3. bread"]}, {"name": "Uses continue", "kind": "check", "code": r"return /\bcontinue\b/.test(__jspa.source)", "expectText": "continue"}]},
  {"type": "C", "slug": "budget-cart", "title": "Fill the cart within budget", "objective": "Combine continue and break in one loop.",
   "starter": """
    const items = [
      { name: "Lamp", price: 30, inStock: true },
      { name: "Rug", price: 45, inStock: false },
      { name: "Chair", price: 40, inStock: true },
      { name: "Desk", price: 90, inStock: true },
      { name: "Plant", price: 10, inStock: true }
    ];
    const BUDGET = 100;
   """,
   "instructions": ["Loop over items in order. Skip items that are not in stock (`continue`).", "Stop the whole loop (`break`) at the first item that would take the total over BUDGET.", "Collect the names you add in an array `added` and print `Added: Lamp, Chair (total 70)`.", "Press **Run Tests**."],
   "sampleInput": "five items, budget 100", "expectedOutput": "Added: Lamp, Chair (total 70)",
   "hints": ["Start with let total = 0 and const added = [].", "Check stock first, then check total + price > BUDGET.", "if (!item.inStock) continue; if (total + item.price > BUDGET) break; added.push(item.name); total += item.price;"],
   "solution": """
    const items = [
      { name: "Lamp", price: 30, inStock: true },
      { name: "Rug", price: 45, inStock: false },
      { name: "Chair", price: 40, inStock: true },
      { name: "Desk", price: 90, inStock: true },
      { name: "Plant", price: 10, inStock: true }
    ];
    const BUDGET = 100;
    const added = [];
    let total = 0;
    for (const item of items) {
      if (!item.inStock) continue;
      if (total + item.price > BUDGET) break;
      added.push(item.name);
      total += item.price;
    }
    console.log(`Added: ${added.join(", ")} (total ${total})`);
   """,
   "tests": [{"name": "Prints the cart", "kind": "output", "expect": ["Added: Lamp, Chair (total 70)"]}, {"name": "total is 70", "kind": "value", "expr": "total", "expect": 70}, {"name": "Uses continue and break", "kind": "check", "code": r"return /\bcontinue\b/.test(__jspa.source) && /\bbreak\b/.test(__jspa.source)", "expectText": "continue and break"}]}
 ],
 "prediction": {"code": "let s = \"\";\nfor (let i = 1; i <= 6; i++) {\n  if (i === 2) continue;\n  if (i === 5) break;\n  s += i;\n}\nconsole.log(s);\n", "question": "What is printed?", "options": ["134", "1346", "13456", "12345"], "answer": 0, "explanation": "2 is skipped, the loop stops at 5, so only 1, 3 and 4 are added."},
 "debugging": "debug-018",
 "scenario": {"title": "Finding a booking", "text": "A help-desk tool searches today's bookings for a reference number. It stops at the match instead of scanning thousands of rows, and it skips cancelled bookings.", "code": "const bookings = [\"R1\", \"R2\", \"R3\"];\nfor (const ref of bookings) {\n  if (ref === \"R2\") {\n    console.log(\"Found\", ref);\n    break;\n  }\n}\n"},
 "quiz": [
  Q("q-018-1", "Predict the output", "What is printed?", ["0 1 2", "0 1", "0 1 2 3", "Nothing"], 1, ["The loop stops when i is 2.", "Correct: break happens before 2 is printed.", "break stops at 2.", "0 and 1 print first."], 'for (let i = 0; i < 4; i++) {\n  if (i === 2) break;\n  console.log(i);\n}'),
  Q("q-018-2", "Concept", "What does continue do?", ["Ends the loop", "Skips to the next iteration", "Restarts from the first iteration", "Ends the program"], 1, ["That is break.", "Correct.", "The counter is not reset.", "Only the iteration is skipped."]),
  Q("q-018-3", "Predict the output", "How many lines are printed?", ["4", "2", "3", "0"], 1, ["Odd numbers are skipped.", "Correct: 0 and 2.", "Only even numbers print.", "Evens print."], 'for (let i = 0; i < 4; i++) {\n  if (i % 2 === 1) continue;\n  console.log(i);\n}'),
  Q("q-018-4", "Identify the bug", "Why does this while loop never end?", ["continue is not allowed in while", "continue skips i++", "The array is empty", "while needs break"], 1, ["It is allowed.", "Correct: i never increases after the skip.", "The array has values.", "A correct update is enough."], 'let i = 0;\nwhile (i < 3) {\n  if (i === 1) continue;\n  i++;\n}'),
  Q("q-018-5", "Concept", "Which loop does break leave when loops are nested?", ["All loops", "The innermost loop", "The outermost loop", "None"], 1, ["Only one loop.", "Correct.", "Only with a label.", "It leaves one loop."]),
  Q("q-018-6", "Compare two solutions", "To skip invalid items, which is most readable?", ["Wrap the whole body in a big if", "A continue guard clause at the top", "Use break", "Copy the loop"], 1, ["Possible, but deeper nesting.", "Correct.", "break stops everything.", "Duplication is worse."])
 ],
 "summary": ["break leaves the loop.", "continue skips to the next iteration.", "Use break when the answer is found; continue for items that do not apply.", "Make sure a while loop still updates its counter before a continue."],
 "relatedProject": "project-09", "next": "lesson-019",
 "prompts": [
  P("Concept explanation", "break and continue", "I am learning loop control.", "Explain break and continue with a search and a filter example.", "Beginner level.", "I can say which to use.", "Give me three situations to choose for."),
  P("Code prediction", "Loop control drill", "I know break and continue.", "Ask me to predict five loops that use them.", "Wait for answers.", "Include one nested loop.", "Explain any I miss with a trace."),
  P("Debugging", "Wrong match reported", "My search loop reports the last match instead of the first.", "Help me see why with questions.", "No direct answer.", "I fix it myself.", "Suggest a log that shows each check."),
  P("Exercise generation", "Budget loops", "I finished the budget cart exercise.", "Create two exercises that need both continue and break.", "Fictional data, exact output.", "Real shopping or booking contexts.", "Include expected output."),
  P("Code review", "Control flow", "My loop has four break statements.", "Suggest a clearer structure.", "Keep behaviour identical.", "At most one exit point.", "Explain the trade-offs.")
 ]
}
D18 = {"id": "debug-018", "slug": "report-stops-at-cancelled", "lesson": "lesson-018", "level": 1, "category": "Logic error", "title": "The sales report stops at a cancelled order",
 "problem": "The daily revenue is far too low. Orders after the first cancelled one are never counted.",
 "reproduce": ["Press **Run Code**.", "Log each order as it is processed.", "Find where the loop ends."],
 "expected": "Revenue: 95", "actual": "Revenue: 40",
 "broken": """
  const orders = [
    { total: 40, cancelled: false },
    { total: 25, cancelled: true },
    { total: 30, cancelled: false },
    { total: 25, cancelled: false }
  ];
  let revenue = 0;
  for (const order of orders) {
    if (order.cancelled) break;
    revenue += order.total;
  }
  console.log("Revenue:", revenue);
 """,
 "fixed": """
  const orders = [
    { total: 40, cancelled: false },
    { total: 25, cancelled: true },
    { total: 30, cancelled: false },
    { total: 25, cancelled: false }
  ];
  let revenue = 0;
  for (const order of orders) {
    if (order.cancelled) continue;
    revenue += order.total;
  }
  console.log("Revenue:", revenue);
 """,
 "hints": ["How many orders does the loop process?", "break leaves the whole loop.", "Skip just this order with continue."],
 "tests": [{"name": "Prints Revenue: 95", "kind": "output", "expect": ["Revenue: 95"]}, {"name": "revenue is 95", "kind": "value", "expr": "revenue", "expect": 95}],
 "rootCause": "`break` was used where `continue` was meant: the first cancelled order ended the loop instead of being skipped.",
 "prevention": ["Ask: should the loop stop, or skip this item?", "Test with a skipped item in the middle of the data.", "Log the count of processed items."]}

# ------------------------------------------------------------------ Lesson 19
L19 = {
 "number": 19,
 "openingQuestion": "A cinema has 3 rows of 4 seats. How would a program label every seat A1 to C4 without 12 separate lines?",
 "objective": "Write nested loops, predict how many times the inner body runs, build text patterns and grids, and recognise when nesting becomes slow.",
 "prerequisites": ["lesson-016", "lesson-018"], "estimatedMinutes": 45, "skills": ["loops", "nested-loops"],
 "starter": {"code": "const rows = [\"A\", \"B\"];\nfor (const row of rows) {\n  let line = \"\";\n  for (let seat = 1; seat <= 3; seat++) {\n    line += row + seat + \" \";\n  }\n  console.log(line.trim());\n}\n", "note": "The inner loop runs completely for every pass of the outer loop."},
 "beginner": [
  "A **nested loop** is a loop inside another loop. For every iteration of the outer loop, the inner loop runs from start to finish.",
  "If the outer loop runs 3 times and the inner loop runs 4 times, the inner body runs 3 × 4 = 12 times.",
  "Use different counter names (`row` and `col`, or `i` and `j`) so you can tell the loops apart.",
  "Build each row as a string in the outer loop, add to it in the inner loop, and print it after the inner loop ends. This is how grids and star patterns are made."
 ],
 "professional": [
  "Nested loops over the same data are O(n²): 1,000 items means 1,000,000 inner iterations. For lookups, a Set or Map built once usually replaces the inner loop.",
  "An inner loop that starts at the outer index (`for (let j = i + 1; ...)`) visits each pair once, halving the work for pair comparisons and avoiding comparing an item with itself.",
  "Deep nesting hurts readability. Extract the inner loop into a well-named function such as `buildRow(row)` once a pattern is understood.",
  "Two-dimensional data is commonly stored as arrays of arrays: `grid[row][col]`. Keep the row/column order consistent across your code."
 ],
 "definitions": [
  {"term": "Nested loop", "definition": "A loop placed inside the body of another loop."},
  {"term": "Outer loop", "definition": "The loop that contains another loop."},
  {"term": "Inner loop", "definition": "The loop inside; it runs fully for each outer iteration."},
  {"term": "Grid (2D array)", "definition": "An array of arrays, read with grid[row][col]."},
  {"term": "Quadratic time", "definition": "Work that grows with the square of the input size, typical of nested loops over the same list."}
 ],
 "visual": {"object": "object-013", "title": "Nested-loop pattern builder", "caption": "Choose rows, columns and a pattern and watch the outer and inner counters build it."},
 "examples": [
  EX("seat-labels", "Labelling seats", "The outer loop picks the row; the inner loop picks the seat number.", """
    const rows = ["A", "B", "C"];
    for (const row of rows) {
      let line = "";
      for (let n = 1; n <= 4; n++) {
        line += `${row}${n} `;
      }
      console.log(line.trim());
    }
   """, ["A1 A2 A3 A4", "B1 B2 B3 B4", "C1 C2 C3 C4"], ["Printing inside the inner loop, which gives one seat per line."], "Add a fourth row D.", ["nested loop"], "nested loops", "cinema booking"),
  EX("triangle", "A star triangle", "The inner loop's length depends on the outer counter.", """
    for (let row = 1; row <= 4; row++) {
      let stars = "";
      for (let s = 0; s < row; s++) {
        stars += "*";
      }
      console.log(stars);
    }
   """, ["*", "**", "***", "****"], ["Using a fixed inner limit, which prints a rectangle."], "Turn the triangle upside down.", ["nested loop", "pattern"], "patterns", "console program"),
  EX("count-iterations", "Counting inner iterations", "The inner body runs outer × inner times.", """
    let runs = 0;
    for (let i = 0; i < 3; i++) {
      for (let j = 0; j < 5; j++) {
        runs++;
      }
    }
    console.log("Inner body ran", runs, "times");
   """, ["Inner body ran 15 times"], ["Adding the counts (3 + 5) instead of multiplying."], "Predict the count for 10 by 10, then run it.", ["complexity"], "iteration count", "performance", difficulty="intermediate"),
  EX("grid-sum", "Reading a grid", "grid[row][col] reaches each cell of an array of arrays.", """
    const sales = [
      [5, 3, 0],
      [2, 8, 4]
    ];
    for (let r = 0; r < sales.length; r++) {
      let rowTotal = 0;
      for (let c = 0; c < sales[r].length; c++) {
        rowTotal += sales[r][c];
      }
      console.log(`Store ${r + 1}: ${rowTotal}`);
    }
   """, ["Store 1: 8", "Store 2: 14"], ["Using sales.length for the inner loop, which counts rows instead of columns."], "Also print the grand total of all stores.", ["2D array"], "2D arrays", "sales report", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "grid-not-column", "title": "Rows, not a column", "objective": "Move a console.log so a grid prints row by row.",
   "starter": """
    for (let r = 1; r <= 2; r++) {
      let line = "";
      for (let c = 1; c <= 3; c++) {
        line += "#";
        console.log(line);
      }
    }
   """,
   "prediction": {"question": "How many lines does the starter print?", "options": ["2", "3", "6", "1"], "answer": 2, "explanation": "console.log is inside the inner loop, so it runs 2 × 3 = 6 times."},
   "instructions": ["Predict, then run.", "Move the console.log so the program prints two lines of `###`.", "Press **Run Tests**."],
   "sampleInput": "2 rows, 3 columns", "expectedOutput": "###\n###",
   "hints": ["How many times does the inner body run?", "Print once per row, after the row is built.", "Move console.log(line) below the inner loop's closing brace."],
   "solution": """
    for (let r = 1; r <= 2; r++) {
      let line = "";
      for (let c = 1; c <= 3; c++) {
        line += "#";
      }
      console.log(line);
    }
   """,
   "tests": [{"name": "Two rows", "kind": "output", "expect": ["###", "###"]}]},
  {"type": "B", "slug": "multiplication-grid", "title": "Multiplication grid", "objective": "Combine two counters in a calculation.",
   "starter": """
    const SIZE = 3;
    // TODO: print a 3 by 3 multiplication grid, numbers separated by one space
   """,
   "instructions": ["Use an outer loop for rows and an inner loop for columns, both from 1 to SIZE.", "Each cell is row × column.", "Expected lines: `1 2 3`, `2 4 6`, `3 6 9`.", "Press **Run Tests**."],
   "sampleInput": "SIZE = 3", "expectedOutput": "1 2 3\n2 4 6\n3 6 9",
   "hints": ["Build a row string or array in the outer loop.", "Push or add row * col in the inner loop.", "const cells = []; for (let c = 1; c <= SIZE; c++) cells.push(r * c); console.log(cells.join(\" \"));"],
   "solution": """
    const SIZE = 3;
    for (let r = 1; r <= SIZE; r++) {
      const cells = [];
      for (let c = 1; c <= SIZE; c++) {
        cells.push(r * c);
      }
      console.log(cells.join(" "));
    }
   """,
   "tests": [{"name": "Prints the grid", "kind": "output", "expect": ["1 2 3", "2 4 6", "3 6 9"]}, {"name": "Uses nested loops", "kind": "check", "code": r"return (__jspa.source.match(/for\s*\(/g) || []).length >= 2", "expectText": "two for loops"}]},
  {"type": "C", "slug": "matching-pairs", "title": "Find matching pairs", "objective": "Compare every pair once with an inner loop that starts after the outer index.",
   "starter": """
    const prices = [12, 5, 8, 7, 3];
    const TARGET = 15;
   """,
   "instructions": ["Find every pair of different items whose prices add up to TARGET.", "Start the inner loop at `i + 1` so each pair is checked once.", "Print each pair as `12 + 3`, then `8 + 7`, and count them in `pairs`.", "Press **Run Tests**."],
   "sampleInput": "five prices, target 15", "expectedOutput": "12 + 3\n8 + 7",
   "hints": ["Outer index i, inner index j.", "j starts at i + 1 so you never pair an item with itself or repeat a pair.", "if (prices[i] + prices[j] === TARGET) { console.log(`${prices[i]} + ${prices[j]}`); pairs++; }"],
   "solution": """
    const prices = [12, 5, 8, 7, 3];
    const TARGET = 15;
    let pairs = 0;
    for (let i = 0; i < prices.length; i++) {
      for (let j = i + 1; j < prices.length; j++) {
        if (prices[i] + prices[j] === TARGET) {
          console.log(`${prices[i]} + ${prices[j]}`);
          pairs++;
        }
      }
    }
   """,
   "tests": [{"name": "Prints both pairs", "kind": "output", "expect": ["12 + 3", "8 + 7"]}, {"name": "pairs is 2", "kind": "value", "expr": "pairs", "expect": 2}, {"name": "Inner loop starts after i", "kind": "check", "code": r"return /=\s*i\s*\+\s*1/.test(__jspa.source)", "expectText": "j = i + 1"}]}
 ],
 "prediction": {"code": "let out = \"\";\nfor (let i = 1; i <= 2; i++) {\n  for (let j = 1; j <= 2; j++) {\n    out += i * j;\n  }\n}\nconsole.log(out);\n", "question": "What is printed?", "options": ["1224", "1234", "9", "12"], "answer": 0, "explanation": "The products are 1, 2, 2, 4 in that order, joined as text."},
 "debugging": "debug-019",
 "scenario": {"title": "Seat map", "text": "A booking page draws a seat map from a number of rows and seats per row. Nested loops produce every label, and changing the hall size needs no new code.", "code": "for (const r of [\"A\", \"B\"]) {\n  const seats = [];\n  for (let n = 1; n <= 3; n++) seats.push(r + n);\n  console.log(seats.join(\" \"));\n}\n"},
 "quiz": [
  Q("q-019-1", "Predict the output", "How many times does the inner body run?", ["7", "12", "4", "3"], 1, ["Multiply, do not add.", "Correct: 4 × 3.", "That is the outer count.", "That is the inner count."], 'for (let i = 0; i < 4; i++) {\n  for (let j = 0; j < 3; j++) {\n    // body\n  }\n}'),
  Q("q-019-2", "Concept", "When does the inner loop restart from its first value?", ["Never", "On every outer iteration", "Only once", "When break runs"], 1, ["It restarts each outer pass.", "Correct.", "It runs fully each outer pass.", "Not required."]),
  Q("q-019-3", "Predict the output", "What is the last line?", ["***", "**", "*", "****"], 0, ["Correct: row 3 has three stars.", "That is row 2.", "That is row 1.", "There are only 3 rows."], 'for (let r = 1; r <= 3; r++) console.log("*".repeat(r));'),
  Q("q-019-4", "Identify the bug", "Why is each row's total too high?", ["rowTotal is declared outside the outer loop", "The inner loop is wrong", "+= cannot add numbers", "The grid is empty"], 0, ["Correct: it is never reset for the next row.", "The inner loop is fine.", "It can.", "It has values."], 'let rowTotal = 0;\nfor (const row of grid) {\n  for (const v of row) rowTotal += v;\n  console.log(rowTotal);\n}'),
  Q("q-019-5", "Concept", "Why start the inner loop at j = i + 1 when comparing pairs?", ["It is faster and avoids self- and duplicate pairs", "It is required syntax", "It sorts the data", "It prevents errors"], 0, ["Correct.", "It is a choice.", "It does not sort.", "It changes which pairs are checked."]),
  Q("q-019-6", "Compare two solutions", "Checking 10,000 emails against 10,000 others: which scales better?", ["Nested loops", "Build a Set once, then one loop", "They are equal", "Neither works"], 1, ["That is 100 million checks.", "Correct.", "The Set approach is about 20,000 operations.", "Both work; one is far faster."])
 ],
 "summary": ["The inner loop runs fully for each outer iteration.", "Total inner runs = outer × inner.", "Build a row in the outer loop, print it after the inner loop.", "Nested loops over the same data grow quadratically."],
 "relatedProject": "project-09", "next": "lesson-020",
 "prompts": [
  P("Concept explanation", "Nested loops", "I know single loops.", "Explain nested loops with a seat map and a trace table of both counters.", "Beginner level.", "I can predict how many times the inner body runs.", "Ask me three counting questions."),
  P("Code prediction", "Pattern drill", "I understand nested loops.", "Show me five pattern programs and ask what each prints.", "Wait for answers.", "Include triangles and grids.", "Explain the inner limit each time."),
  P("Debugging", "Pattern looks wrong", "My triangle prints as a rectangle.", "Help me find why with questions about the inner limit.", "No direct answer.", "I fix it myself.", "Suggest logging both counters."),
  P("Exercise generation", "Grid problems", "I finished the multiplication grid.", "Create three grid exercises with arrays of arrays.", "Fictional data, exact output.", "Include row and column totals.", "Include expected output."),
  P("Code review", "Slow nested loops", "My code compares two lists with nested loops.", "Show me a faster approach and explain why.", "Keep the result identical.", "Explain the number of operations before and after.", "Compare readability.")
 ]
}
D19 = {"id": "debug-019", "slug": "row-totals-keep-growing", "lesson": "lesson-019", "level": 1, "category": "State error", "title": "Each store's total includes the stores before it",
 "problem": "The weekly report shows the right total for Store 1, but every later store is far too high.",
 "reproduce": ["Press **Run Code**.", "Add Store 2's numbers by hand.", "Check where rowTotal starts for each row."],
 "expected": "Store 1: 10 / Store 2: 6", "actual": "Store 1: 10 / Store 2: 16",
 "broken": """
  const sales = [[4, 6], [1, 5]];
  let rowTotal = 0;
  for (let r = 0; r < sales.length; r++) {
    for (let c = 0; c < sales[r].length; c++) {
      rowTotal += sales[r][c];
    }
    console.log(`Store ${r + 1}: ${rowTotal}`);
  }
 """,
 "fixed": """
  const sales = [[4, 6], [1, 5]];
  for (let r = 0; r < sales.length; r++) {
    let rowTotal = 0;
    for (let c = 0; c < sales[r].length; c++) {
      rowTotal += sales[r][c];
    }
    console.log(`Store ${r + 1}: ${rowTotal}`);
  }
 """,
 "hints": ["Store 2's total is Store 1's total plus its own.", "rowTotal is never reset.", "Declare `let rowTotal = 0` inside the outer loop."],
 "tests": [{"name": "Correct totals", "kind": "output", "expect": ["Store 1: 10", "Store 2: 6"]}],
 "rootCause": "A per-row accumulator was declared outside the outer loop, so it carried values from earlier rows.",
 "prevention": ["Declare accumulators in the scope where they should restart.", "Test with at least two rows.", "Name accumulators for their scope (rowTotal vs grandTotal)."]}

# ------------------------------------------------------------------ Lesson 20
L20 = {
 "number": 20,
 "openingQuestion": "Given a month of daily sales, how would you find the best day, the average and how many days beat a target, using only loops?",
 "objective": "Solve problems with the accumulator, counter, maximum/minimum and search patterns, plan a loop before writing it, and test it with edge cases.",
 "prerequisites": ["lesson-016", "lesson-017", "lesson-018", "lesson-019"], "estimatedMinutes": 50, "skills": ["problem-solving", "loops", "algorithms"],
 "starter": {"code": "const sales = [120, 340, 90, 410, 260];\nlet best = sales[0];\nfor (const value of sales) {\n  if (value > best) best = value;\n}\nconsole.log(\"Best day:\", best);\n", "note": "This is the maximum pattern: start with the first value and replace it whenever a bigger one appears."},
 "beginner": [
  "Most loop problems use a small set of **patterns**. Learn them and you can combine them for new problems.",
  "**Accumulator**: start at 0 (or \"\" or []) and add to it each pass, e.g. a total. **Counter**: start at 0 and add 1 when a condition is true, e.g. days over target.",
  "**Maximum/minimum**: start with the first value and replace it when a bigger (or smaller) one appears. **Search**: loop until you find a match, then stop with break.",
  "Plan before coding: write the input, the output, the variables you need before the loop, what changes inside it, and what you print after it. Then test with normal data, an empty list and a single item."
 ],
 "professional": [
  "Starting a maximum at 0 is a classic bug when all values can be negative. Start at the first element, or `-Infinity`, and decide explicitly what an empty input returns.",
  "Several statistics can be computed in a single pass (sum, count, min and max together), which matters for large data or streams.",
  "Array methods encode these patterns: `reduce` (accumulator), `filter(...).length` (counter), `Math.max(...arr)` (maximum, limited by argument count), `find`/`some` (search). Knowing the loop version helps you understand and debug them.",
  "Write the edge cases as tests first: empty array, one element, all equal, negative numbers, ties. Problem solving is as much about defining behaviour at the edges as about the main loop."
 ],
 "definitions": [
  {"term": "Accumulator pattern", "definition": "A variable that collects a result, such as a sum, across iterations."},
  {"term": "Counter pattern", "definition": "A variable that counts how many items meet a condition."},
  {"term": "Maximum pattern", "definition": "Keeping the largest value seen so far and replacing it when a larger one appears."},
  {"term": "Linear search", "definition": "Checking items one by one until a match is found."},
  {"term": "Edge case", "definition": "An unusual input, such as an empty list, that a solution must still handle."}
 ],
 "visual": {"object": "object-012", "title": "Algorithm state tracker", "caption": "Step through an accumulator, counter and maximum in one loop and watch each variable change."},
 "examples": [
  EX("accumulator-average", "Total and average", "An accumulator gives the total; dividing by the count gives the average.", """
    const scores = [72, 85, 90, 64];
    let sum = 0;
    for (const s of scores) {
      sum += s;
    }
    const average = sum / scores.length;
    console.log("Sum:", sum, "Average:", average);
   """, ["Sum: 311 Average: 77.75"], ["Dividing inside the loop instead of after it."], "Round the average to one decimal place with toFixed.", ["accumulator"], "accumulator", "grade book"),
  EX("counter", "Counting matches", "A counter only increases when the condition is true.", """
    const temps = [18, 24, 27, 22, 30, 19];
    let warmDays = 0;
    for (const t of temps) {
      if (t >= 25) warmDays++;
    }
    console.log(`${warmDays} warm days out of ${temps.length}`);
   """, ["2 warm days out of 6"], ["Counting with warmDays = 1 instead of adding one."], "Also count cold days below 20.", ["counter"], "counter", "weather"),
  EX("min-max", "Minimum and maximum together", "Start from the first value so negative data works.", """
    const changes = [-4, -12, -1, -7];
    let lowest = changes[0];
    let highest = changes[0];
    for (const c of changes) {
      if (c < lowest) lowest = c;
      if (c > highest) highest = c;
    }
    console.log("Lowest:", lowest, "Highest:", highest);
   """, ["Lowest: -12 Highest: -1"], ["Starting highest at 0, which reports 0 though no value is 0."], "Track the index of the lowest value too.", ["min", "max"], "maximum pattern", "stock prices", difficulty="intermediate"),
  EX("digit-sum", "A number problem", "A while loop takes digits off a number one at a time.", """
    let n = 4096;
    let digitSum = 0;
    while (n > 0) {
      digitSum += n % 10;
      n = Math.floor(n / 10);
    }
    console.log("Digit sum:", digitSum);
   """, ["Digit sum: 19"], ["Forgetting Math.floor, which leaves decimals and never reaches 0 cleanly."], "Count the digits instead of adding them.", ["%", "while loop"], "digit processing", "checksum", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-maximum", "title": "Fix the maximum", "objective": "Start a maximum from real data instead of 0.",
   "starter": """
    const lossesPerDay = [-30, -5, -12];
    let smallestLoss = 0;
    for (const v of lossesPerDay) {
      if (v > smallestLoss) smallestLoss = v;
    }
    console.log("Smallest loss:", smallestLoss);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Smallest loss: -5", "Smallest loss: 0", "Smallest loss: -30", "An error"], "answer": 1, "explanation": "No value is greater than 0, so the starting value is never replaced."},
   "instructions": ["Predict, then run.", "Start `smallestLoss` from the first element so the answer is -5.", "Press **Run Tests**."],
   "sampleInput": "three negative values", "expectedOutput": "Smallest loss: -5",
   "hints": ["0 is not in the data.", "Start with a value that is in the array.", "let smallestLoss = lossesPerDay[0];"],
   "solution": """
    const lossesPerDay = [-30, -5, -12];
    let smallestLoss = lossesPerDay[0];
    for (const v of lossesPerDay) {
      if (v > smallestLoss) smallestLoss = v;
    }
    console.log("Smallest loss:", smallestLoss);
   """,
   "tests": [{"name": "Prints -5", "kind": "output", "expect": ["Smallest loss: -5"]}, {"name": "Starts from the data", "kind": "check", "code": r"return /smallestLoss\s*=\s*lossesPerDay\[0\]/.test(__jspa.source) || /-Infinity/.test(__jspa.source)", "expectText": "starts from lossesPerDay[0] or -Infinity"}]},
  {"type": "B", "slug": "sales-summary", "title": "Sales summary", "objective": "Combine accumulator, counter and maximum in one loop.",
   "starter": """
    const sales = [220, 480, 150, 510, 300];
    const TARGET = 250;
    // TODO: one loop that finds total, daysOverTarget and bestDay
   """,
   "instructions": ["Before the loop create `total`, `daysOverTarget` and `bestDay`.", "In one loop update all three. A day counts when its sales are above TARGET.", "Print `Total 1660, 3 days over target, best 510`.", "Press **Run Tests**."],
   "sampleInput": "five days", "expectedOutput": "Total 1660, 3 days over target, best 510",
   "hints": ["total starts at 0, daysOverTarget at 0, bestDay at sales[0].", "Three separate statements inside the loop.", "total += s; if (s > TARGET) daysOverTarget++; if (s > bestDay) bestDay = s;"],
   "solution": """
    const sales = [220, 480, 150, 510, 300];
    const TARGET = 250;
    let total = 0;
    let daysOverTarget = 0;
    let bestDay = sales[0];
    for (const s of sales) {
      total += s;
      if (s > TARGET) daysOverTarget++;
      if (s > bestDay) bestDay = s;
    }
    console.log(`Total ${total}, ${daysOverTarget} days over target, best ${bestDay}`);
   """,
   "tests": [{"name": "Prints the summary", "kind": "output", "expect": ["Total 1660, 3 days over target, best 510"]}, {"name": "Values are correct", "kind": "value", "expr": "[total, daysOverTarget, bestDay]", "expect": [1660, 3, 510]}, {"name": "One loop only", "kind": "check", "code": r"return (__jspa.source.match(/\b(for|while)\s*\(/g) || []).length === 1", "expectText": "exactly one loop"}]},
  {"type": "C", "slug": "first-repeat", "title": "First repeated ticket", "objective": "Plan and write a search with nested loops and an early exit.",
   "starter": """
    const tickets = ["T4", "T9", "T2", "T9", "T4"];
   """,
   "instructions": ["Find the first ticket that appears again later in the list (the earliest second occurrence).", "Store it in `repeated` (or \"none\") and print `First repeat: T9`.", "Stop searching as soon as the answer is known.", "Press **Run Tests**."],
   "sampleInput": "five tickets", "expectedOutput": "First repeat: T9",
   "hints": ["For each position j, check whether the same ticket appeared at an earlier position i.", "Outer loop j from 1, inner loop i from 0 to j - 1. The first j with a match is the answer.", "When tickets[i] === tickets[j], set repeated and leave both loops (a flag or a label)."],
   "solution": """
    const tickets = ["T4", "T9", "T2", "T9", "T4"];
    let repeated = "none";
    for (let j = 1; j < tickets.length && repeated === "none"; j++) {
      for (let i = 0; i < j; i++) {
        if (tickets[i] === tickets[j]) {
          repeated = tickets[j];
          break;
        }
      }
    }
    console.log("First repeat:", repeated);
   """,
   "tests": [{"name": "Prints T9", "kind": "output", "expect": ["First repeat: T9"]}, {"name": "repeated is T9", "kind": "value", "expr": "repeated", "expect": "T9"}]}
 ],
 "prediction": {"code": "const nums = [3, 8, 2, 8];\nlet count = 0;\nlet max = nums[0];\nfor (const n of nums) {\n  if (n > max) { max = n; count = 1; }\n  else if (n === max) count++;\n}\nconsole.log(max, count);\n", "question": "What is printed?", "options": ["8 2", "8 1", "3 1", "8 3"], "answer": 0, "explanation": "The first 3 sets count to 1 (equal to the start), 8 resets count to 1, the second 8 makes it 2."},
 "debugging": "debug-020",
 "scenario": {"title": "Fitness summary", "text": "A step-counter app shows weekly total, average, best day and how many days hit 10,000 steps. Every figure comes from the same loop patterns.", "code": "const steps = [8000, 12000, 9500];\nlet total = 0;\nlet goalDays = 0;\nfor (const s of steps) {\n  total += s;\n  if (s >= 10000) goalDays++;\n}\nconsole.log(total, goalDays);\n"},
 "quiz": [
  Q("q-020-1", "Concept", "Which pattern finds how many items meet a condition?", ["Accumulator", "Counter", "Maximum", "Search"], 1, ["That collects a total.", "Correct.", "That keeps the largest.", "That finds one item."]),
  Q("q-020-2", "Predict the output", "What is printed?", ["0", "-2", "-9", "undefined"], 0, ["Correct: no value beats the starting 0, which is the bug.", "max started at 0.", "That is the minimum.", "max is defined."], 'const a = [-9, -2];\nlet max = 0;\nfor (const v of a) if (v > max) max = v;\nconsole.log(max);'),
  Q("q-020-3", "Identify the bug", "Why is the average wrong?", ["sum should start at 1", "It divides inside the loop", "length is wrong", "for...of cannot add"], 1, ["0 is correct.", "Correct: divide once after the loop.", "length is fine.", "It can."], 'let sum = 0;\nfor (const v of [2, 4]) {\n  sum += v;\n  sum = sum / 2;\n}'),
  Q("q-020-4", "Concept", "Which is an important edge case for an average?", ["A list of 100 items", "An empty list", "A list of positive numbers", "Sorted numbers"], 1, ["Normal case.", "Correct: dividing by 0 gives NaN.", "Normal case.", "Order does not matter."]),
  Q("q-020-5", "Predict the output", "What is printed?", ["6", "123", "321", "0"], 0, ["Correct: 3 + 2 + 1.", "It adds digits.", "It adds, not reverses.", "n starts at 123."], 'let n = 123, s = 0;\nwhile (n > 0) { s += n % 10; n = Math.floor(n / 10); }\nconsole.log(s);'),
  Q("q-020-6", "Compare two solutions", "Total, count and max are needed. Which is better for large data?", ["Three separate loops", "One loop updating all three", "They are identical", "Nested loops"], 1, ["It reads the data three times.", "Correct: one pass.", "One pass does less work.", "Not needed."])
 ],
 "summary": ["Accumulator, counter, maximum/minimum and search are the core loop patterns.", "Start a maximum from the data, not from 0.", "Plan input, variables, loop body and output first.", "Test empty, single and negative inputs."],
 "relatedProject": "project-09", "next": "lesson-021",
 "prompts": [
  P("Concept explanation", "Loop patterns", "I can write loops.", "Explain the accumulator, counter, maximum and search patterns with one example each.", "Beginner level.", "I can name the pattern a problem needs.", "Give me five problems to classify."),
  P("Code prediction", "Pattern tracing", "I know the four patterns.", "Give me five short programs combining them and ask what each prints.", "Wait for my answers.", "Include negative numbers.", "Explain with a trace table."),
  P("Debugging", "Wrong maximum", "My maximum is 0 when all values are negative.", "Help me find the starting value problem with questions.", "No direct answer.", "I fix it myself.", "Suggest edge-case tests."),
  P("Exercise generation", "Data problems", "I finished the sales summary.", "Create three problems that need two or more loop patterns.", "Fictional data, exact output.", "Include an empty-list edge case.", "Include expected output."),
  P("Code review", "Planning", "Here is my plan and my loop for a weekly report.", "Check that my plan and code match and that edge cases are handled.", "Do not rewrite everything.", "Every edge case has a defined result.", "List missing tests.")
 ]
}
D20 = {"id": "debug-020", "slug": "average-is-nan", "lesson": "lesson-020", "level": 1, "category": "Edge case", "title": "The average shows NaN for a new user",
 "problem": "A new user with no workouts sees `Average: NaN minutes` on their dashboard.",
 "reproduce": ["Press **Run Code** with an empty list.", "Log sum and the length.", "Work out what 0 / 0 is."],
 "expected": "Average: 0 minutes", "actual": "Average: NaN minutes",
 "broken": """
  const workouts = [];
  let sum = 0;
  for (const minutes of workouts) {
    sum += minutes;
  }
  const average = sum / workouts.length;
  console.log(`Average: ${average} minutes`);
 """,
 "fixed": """
  const workouts = [];
  let sum = 0;
  for (const minutes of workouts) {
    sum += minutes;
  }
  const average = workouts.length > 0 ? sum / workouts.length : 0;
  console.log(`Average: ${average} minutes`);
 """,
 "hints": ["How many workouts are there?", "0 / 0 is NaN in JavaScript.", "Only divide when the list has items; otherwise use 0."],
 "tests": [{"name": "Prints Average: 0 minutes", "kind": "output", "expect": ["Average: 0 minutes"]}, {"name": "average is 0", "kind": "value", "expr": "average", "expect": 0}],
 "rootCause": "The average divided by the list length without handling the empty list, and 0 / 0 is NaN.",
 "prevention": ["Decide what an empty input should return.", "Test every summary with an empty list.", "Guard divisions by a length or count."]}

if __name__ == "__main__":
    for L in (L16, L17, L18, L19, L20): write_lesson(L)
    for D in (D16, D17, D18, D19, D20): write_debug(D)
    print("module 4 written")
