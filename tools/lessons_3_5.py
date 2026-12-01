from authoring import write_lesson, write_debug
from lessons_1_2 import P

# ------------------------------------------------------------------ Lesson 3
L3 = {
 "number": 3,
 "openingQuestion": "In `let total = price * 2;`, which part does something and which part produces a value?",
 "objective": "Tell statements from expressions, predict how operator precedence shapes a result, and use comments to explain code without changing what it does.",
 "prerequisites": ["lesson-002"], "estimatedMinutes": 40, "skills": ["javascript-basics", "expressions"],
 "starter": {"code": "const price = 12;\nlet total = price * 2;   // price * 2 is an expression\nconsole.log(total);\n", "note": "Run it. The expression `price * 2` is worked out to 24, then the statement stores it in total."},
 "beginner": [
  "An **expression** is any piece of code that produces a value: `5`, `\"hi\"`, `price * 2` and `(4 + 6) * 2` are all expressions.",
  "A **statement** is a complete instruction that does something: declare a variable, change it, print something. Statements are usually one line and often end with a semicolon.",
  "When an expression has several operators, JavaScript follows **precedence** rules, like maths: `*` and `/` happen before `+` and `-`. Parentheses `( )` let you choose the order.",
  "A **comment** is a note for humans. JavaScript skips it completely. `//` starts a comment that runs to the end of the line, and `/* ... */` can wrap several lines. Comments are also handy for switching off a line while you investigate."
 ],
 "professional": [
  "The ECMAScript grammar distinguishes Statements (declarations, control flow, expression statements) from Expressions, which evaluate to values. An expression statement evaluates its expression and discards the result unless it is used.",
  "Operator precedence and associativity determine how an expression is grouped before evaluation: `**` is right-associative, `* / %` bind tighter than `+ -`, comparison operators bind looser still. Operands are evaluated left to right after grouping.",
  "Semicolons are optional in many places because of Automatic Semicolon Insertion (ASI), but ASI has edge cases (a line starting with `(`, `[` or a template literal continues the previous line). Many teams therefore use semicolons consistently or rely on a formatter.",
  "Comments are stripped by the parser and have no runtime effect. Prefer comments that explain *why* code exists; well-named variables usually explain *what* it does."
 ],
 "definitions": [
  {"term": "Expression", "definition": "Code that produces a value, such as `3 + 4` or `price * quantity`."},
  {"term": "Statement", "definition": "A complete instruction, such as a declaration or an assignment."},
  {"term": "Operator", "definition": "A symbol that works on values, such as `+`, `*` or `%`."},
  {"term": "Operator precedence", "definition": "The rules that decide which operator in an expression is applied first."},
  {"term": "Comment", "definition": "A note in the code that JavaScript ignores: `// ...` or `/* ... */`."},
  {"term": "Remainder operator (%)", "definition": "Gives what is left over after division: `10 % 4` is 2."}
 ],
 "visual": {"object": "object-005", "title": "Mathematical expression evaluator", "caption": "Type an expression and see the order in which JavaScript evaluates each part."},
 "examples": [
  {"slug": "expressions-produce-values", "title": "Expressions produce values", "explanation": "Each console.log receives the value of an expression. Precedence and parentheses change the grouping.", "code": """
    console.log(4 + 6 * 2);
    console.log((4 + 6) * 2);
    console.log(10 / 4);
    console.log(10 % 4);
   """, "sampleInput": "None", "expectedOutput": ["16", "20", "2.5", "2"], "mistakes": ["Reading left to right like a calculator: 4 + 6 * 2 is 16, not 20."], "challenge": "Write an expression that uses all of + * and ( ) and equals 50.", "concepts": ["expressions", "precedence", "remainder"], "difficulty": "beginner", "feature": "arithmetic operators", "appType": "calculator"},
  {"slug": "statements-do-work", "title": "Statements do work", "explanation": "Declarations and assignments are statements. The final value of total depends on each statement running in order.", "code": """
    let total = 0;          // declaration statement
    total = total + 12;     // assignment statement
    total = total + 8;
    console.log(total);     // expression statement that calls console.log
   """, "sampleInput": "None", "expectedOutput": ["20"], "mistakes": ["Thinking `total + 8;` on its own changes total. Without `total =` the result is thrown away."], "challenge": "Add a line that doubles total before it is printed.", "concepts": ["statements", "assignment"], "difficulty": "beginner", "feature": "assignment", "appType": "running total"},
  {"slug": "comments-are-ignored", "title": "Comments are ignored", "explanation": "Comments never run. A commented-out console.log prints nothing.", "code": """
    // This whole line is a comment: JavaScript skips it.
    console.log("Visible line");
    // console.log("This line is switched off");
    /*
      A block comment can span
      several lines.
    */
    console.log("Another visible line"); // a comment can follow code
   """, "sampleInput": "None", "expectedOutput": ["Visible line", "Another visible line"], "mistakes": ["Starting a block comment with /* and forgetting the closing */, which comments out the rest of the file."], "challenge": "Switch the third line back on by removing the //.", "concepts": ["comments"], "difficulty": "beginner", "feature": "comments", "appType": "console program"},
  {"slug": "unused-values", "title": "A value nobody looks at", "explanation": "An expression statement is evaluated, but if its value is not printed or stored, nothing visible happens.", "code": """
    const word = "JavaScript";
    word.length;              // calculated, then thrown away
    console.log(word.length); // calculated and printed
    "Unused text";
    console.log("Done");
   """, "sampleInput": "None", "expectedOutput": ["10", "Done"], "mistakes": ["Expecting a value to appear just because a line computes it. Only console.log prints."], "challenge": "Store `word.length` in a constant named letters and print letters * 2.", "concepts": ["expression statements", "length"], "difficulty": "beginner", "feature": "string length", "appType": "console program"}
 ],
 "exercises": [
  {"type": "A", "slug": "average-with-parentheses", "title": "Fix the average with parentheses", "objective": "Use parentheses to change the order of evaluation.",
   "starter": """
    const average = 80 + 90 / 2;
    console.log("Average:", average);
   """,
   "prediction": {"question": "What will this print?", "options": ["Average: 85", "Average: 125", "Average: 170", "Average: 42.5"], "answer": 1, "explanation": "Division happens first: 90 / 2 is 45, then 80 + 45 is 125."},
   "instructions": ["Predict, then press **Run Code**.", "Add parentheses so the program prints the true average of 80 and 90: `Average: 85`.", "Keep the numbers 80, 90 and 2 in the calculation.", "Press **Run Tests**."],
   "sampleInput": "Scores 80 and 90", "expectedOutput": "Average: 85",
   "hints": ["The average adds the scores first, then divides by how many there are.", "Wrap the addition in parentheses so it happens before the division.", "const average = (80 + ...) / 2;"],
   "solution": """
    const average = (80 + 90) / 2;
    console.log("Average:", average);
   """,
   "tests": [{"name": "Prints Average: 85", "kind": "output", "expect": ["Average: 85"]}, {"name": "average holds 85", "kind": "value", "expr": "average", "expect": 85}, {"name": "Uses parentheses", "kind": "check", "code": "return /\\(\\s*80\\s*\\+\\s*90\\s*\\)/.test(__jspa.source)", "expectText": "The addition is inside parentheses", "explain": "Group 80 + 90 with parentheses."}]},
  {"type": "B", "slug": "comment-out-debug-lines", "title": "Switch off the debug lines", "objective": "Use comments to disable code without deleting it.",
   "starter": """
    console.log("Order received");
    console.log("DEBUG: raw quantity = 3");
    console.log("Order total: 75");
    console.log("DEBUG: discount skipped");
   """,
   "instructions": ["Turn the two lines that start with `DEBUG` into comments. Do not delete them.", "The output must be exactly `Order received` and `Order total: 75`.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "Order received\nOrder total: 75",
   "hints": ["JavaScript skips anything after // on a line.", "Put // at the very start of each DEBUG line.", "console.log(\"Order received\");\n// console.log(\"DEBUG: raw quantity = 3\");"],
   "solution": """
    console.log("Order received");
    // console.log("DEBUG: raw quantity = 3");
    console.log("Order total: 75");
    // console.log("DEBUG: discount skipped");
   """,
   "tests": [{"name": "Only the customer lines print", "kind": "output", "expect": ["Order received", "Order total: 75"]}, {"name": "The DEBUG lines are kept as comments", "kind": "check", "code": "return (__jspa.source.match(/DEBUG/g) || []).length === 2 && /\\/\\/|\\/\\*/.test(__jspa.source)", "expectText": "Both DEBUG lines are still in the file, commented out", "explain": "Comment the lines out instead of deleting them."}]},
  {"type": "C", "slug": "weekly-pay", "title": "Weekly pay calculator", "objective": "Combine several expressions to solve a practical calculation.",
   "starter": """
    // Hours worked: 38 at a rate of 22 per hour.
    // Overtime: 6 extra hours paid at 1.5 times the rate.
   """,
   "instructions": ["Create constants `hours` (38), `rate` (22) and `overtimeHours` (6).", "Print `Weekly pay: 836`, `Overtime pay: 198` and `Total pay: 1034`, each calculated from the constants.", "Add at least one comment that explains the overtime rule.", "Press **Run Tests**."],
   "sampleInput": "hours 38, rate 22, overtimeHours 6", "expectedOutput": "Weekly pay: 836\nOvertime pay: 198\nTotal pay: 1034",
   "hints": ["Weekly pay is hours times rate. Overtime pay is overtime hours times rate times 1.5.", "Store each result in its own constant so you can add them for the total.", "const weekly = hours * rate;\nconst overtime = overtimeHours * rate * 1.5;\nconsole.log(\"Total pay:\", weekly + ...);"],
   "solution": """
    const hours = 38;
    const rate = 22;
    const overtimeHours = 6;
    // Overtime hours are paid at one and a half times the normal rate.
    const weekly = hours * rate;
    const overtime = overtimeHours * rate * 1.5;
    console.log("Weekly pay:", weekly);
    console.log("Overtime pay:", overtime);
    console.log("Total pay:", weekly + overtime);
   """,
   "tests": [{"name": "Prints the three pay lines", "kind": "output", "expect": ["Weekly pay: 836", "Overtime pay: 198", "Total pay: 1034"]}, {"name": "Constants hold the given values", "kind": "value", "expr": "[hours, rate, overtimeHours]", "expect": [38, 22, 6]}, {"name": "Includes an explanatory comment", "kind": "check", "code": "return /\\/\\/|\\/\\*/.test(__jspa.source)", "expectText": "At least one comment"}]}
 ],
 "prediction": {"code": "let x = 3;\nx = x * 2 + 1;\n// x = 100;\nconsole.log(x);\nconsole.log(x + 1 * 2);\n", "question": "What two lines does this print?", "options": ["7, 9", "7, 16", "100, 102", "6, 8"], "answer": 0, "explanation": "x becomes 3 * 2 + 1 = 7. The commented-out line never runs. Then 1 * 2 is evaluated first, so 7 + 2 = 9."},
 "debugging": "debug-003",
 "scenario": {"title": "Shopping cart arithmetic", "text": "A cart total is a chain of expressions: line totals, a subtotal, a discount and tax. Get the grouping wrong and customers are charged the wrong amount. The Shopping Cart project's Stage 1 asks you to write exactly these expressions and check them.", "code": "const subtotal = 25 * 2 + 40;\nconst afterDiscount = subtotal - subtotal * 0.1;\nconsole.log(subtotal, afterDiscount);\n"},
 "quiz": [
  {"id": "q-003-1", "typeLabel": "Predict the output", "question": "What does this print?", "code": "console.log(2 + 3 * 4);", "options": ["20", "14", "24", "9"], "answer": 1, "explanations": ["That would be (2 + 3) * 4.", "Correct: 3 * 4 is 12, plus 2 is 14.", "There is no way to get 24 from this expression.", "That ignores the multiplication."]},
  {"id": "q-003-2", "typeLabel": "Concept", "question": "Which of these is an expression?", "options": ["`let count = 0;`", "`price * 3`", "`// total`", "`const x;`"], "answer": 1, "explanations": ["That is a declaration statement (it contains an expression, 0).", "Correct: it produces a value.", "A comment is ignored entirely.", "This is an invalid statement: const needs a value."]},
  {"id": "q-003-3", "typeLabel": "Predict the output", "question": "What does this print?", "code": "console.log(17 % 5);", "options": ["3.4", "2", "3", "5"], "answer": 1, "explanations": ["That is 17 / 5.", "Correct: 5 goes into 17 three times with 2 left over.", "3 is how many times 5 fits, not the remainder.", "Not related to the remainder."]},
  {"id": "q-003-4", "typeLabel": "Identify the bug", "question": "This should print 15 but prints 10. Why?", "code": "let total = 10;\ntotal + 5;\nconsole.log(total);", "options": ["+ does not work with let", "`total + 5;` calculates 15 but never stores it", "console.log prints the first value only", "The semicolons are wrong"], "answer": 1, "explanations": ["+ works with any number.", "Correct: the result must be assigned: total = total + 5.", "console.log prints the current value of total.", "The semicolons are fine."]},
  {"id": "q-003-5", "typeLabel": "Compare two solutions", "question": "Both lines compute an average. Which is correct for scores a = 60 and b = 80?", "code": "// A\nconst avgA = a + b / 2;\n// B\nconst avgB = (a + b) / 2;", "options": ["A only", "B only", "Both", "Neither"], "answer": 1, "explanations": ["A divides only b by 2, giving 100.", "Correct: B adds first, giving 70.", "They give different results, 100 and 70.", "B is correct."]},
  {"id": "q-003-6", "typeLabel": "Explain the code", "question": "What happens to a line that starts with `//`?", "options": ["It runs twice", "It is printed to the console", "JavaScript ignores it", "It causes an error"], "answer": 2, "explanations": ["Comments never run.", "Only console.log prints.", "Correct: it is a comment for humans.", "Comments are valid anywhere a line can start."]}
 ],
 "summary": ["Expressions produce values; statements do things.", "Precedence decides the order of operators; parentheses override it.", "An expression's value is lost unless it is stored or printed.", "Comments explain code and can switch lines off while you investigate."],
 "relatedProject": "project-09", "next": "lesson-004",
 "prompts": [
  P("Concept explanation", "Statements and expressions", "I am learning the difference between statements and expressions.", "Explain it with five labelled examples from a shopping-cart program.", "Use only let, const, numbers, strings and arithmetic.", "I can label any simple line as statement, expression or both.", "Give me five unlabeled lines to classify, with answers at the end."),
  P("Code prediction", "Precedence drill", "I know * and / come before + and -.", "Give me six arithmetic expressions mixing + - * / % and parentheses and ask for their values.", "Integers only, results under 200. Wait before revealing answers.", "Each expression has a single numeric answer.", "Explain the grouping for any I get wrong."),
  P("Documentation", "Review my comments", "I added comments to a 10-line pay calculator.", "Tell me which comments explain why and which only repeat what the code says.", "Do not change the code. Suggest at most three improved comments.", "My comments add information the code does not show.", "Quote each comment you discuss so I can find it."),
  P("Debugging", "Wrong average", "My average of three scores prints a number that is far too large.", "Help me find the problem by asking questions about my expression.", "Do not give me the corrected line until I have tried twice.", "I find the missing parentheses myself.", "Ask me to print the parts of the expression separately."),
  P("Exercise generation", "Expression puzzles", "I finished the weekly pay exercise.", "Create two practical calculation exercises (for example a recipe scaled for more people).", "Provide constants, expected output and one rule that needs parentheses.", "Each exercise has exact expected output.", "Include the expected output and a test I can run by comparing it.")
 ]
}
D3 = {"id": "debug-003", "slug": "average-score-180", "lesson": "lesson-003", "level": 1, "category": "Incorrect calculation", "title": "The average score is 180",
 "problem": "A grade report should show the average of three quiz scores (70, 80 and 90). It prints 180, which is higher than any single score.",
 "reproduce": ["Press **Run Code** and read the printed average.", "Ask: can an average be larger than every score? That tells you the formula is wrong.", "Use **Visualize** or add console.log lines to see each part."],
 "expected": "Average score: 80", "actual": "Average score: 180",
 "broken": """
  const quiz1 = 70;
  const quiz2 = 80;
  const quiz3 = 90;
  const average = quiz1 + quiz2 + quiz3 / 3;
  console.log("Average score:", average);
 """,
 "fixed": """
  const quiz1 = 70;
  const quiz2 = 80;
  const quiz3 = 90;
  const average = (quiz1 + quiz2 + quiz3) / 3;
  console.log("Average score:", average);
 """,
 "hints": ["An average can never be larger than the biggest value. Something is being added that should be divided.", "Division happens before addition. Which values does `/ 3` apply to here?", "Only quiz3 is divided by 3. Group the sum with parentheses: `(quiz1 + quiz2 + quiz3) / 3`."],
 "tests": [{"name": "Prints the correct average", "kind": "output", "expect": ["Average score: 80"]}, {"name": "average is 80", "kind": "value", "expr": "average", "expect": 80}],
 "rootCause": "Operator precedence: `/` binds more tightly than `+`, so the expression is evaluated as `70 + 80 + (90 / 3)` = 180. The intention, sum first and then divide, needs explicit parentheses.",
 "prevention": ["When a formula mixes + and /, add parentheses even when you think they are not needed.", "Sanity-check results: an average must lie between the smallest and largest value.", "Test with simple values, such as three equal scores, where you know the answer."]}

# ------------------------------------------------------------------ Lesson 4
L4 = {
 "number": 4,
 "openingQuestion": "When a program gives the wrong answer, how can you see what it is thinking?",
 "objective": "Use console.log, console.warn, console.error, console.table and console.group to inspect values, and read output accurately (strings, numbers, arrays and objects).",
 "prerequisites": ["lesson-003"], "estimatedMinutes": 40, "skills": ["console-output", "debugging"],
 "starter": {"code": "const price = 25;\nconst quantity = 3;\nconsole.log(\"price:\", price, \"quantity:\", quantity);\nconsole.log(\"line total:\", price * quantity);\n", "note": "Labels make output readable: each value is printed next to a word that says what it is."},
 "beginner": [
  "The console is your window into a running program. `console.log` can print several values at once: separate them with commas and they appear on one line with spaces between.",
  "Add a **label** to every value you print, such as `console.log(\"total:\", total)`. Without labels, a column of numbers quickly becomes impossible to read.",
  "`console.warn` and `console.error` print in yellow and red. Use them for messages that need attention. `console.table` shows a list of records as a table, and `console.group` indents related lines.",
  "Strings and numbers can look identical when printed on their own (`5` and `\"5\"`). Inside a list, strings are shown with quotes, so `[\"5\", 5]` reveals the difference."
 ],
 "professional": [
  "The Console API is defined by the WHATWG Console Standard and implemented by browsers and Node.js. Output formatting is implementation-specific; the academy's console uses its own deterministic format so that tests can compare output reliably.",
  "In browser developer tools, logged objects are live references that can show their *current* state when expanded, not the state at logging time. Log `JSON.stringify(obj)` or a copy when you need a snapshot.",
  "Log levels matter in production: errors and warnings are usually collected by monitoring tools, while debug logging is stripped or disabled. Logging is a diagnostic aid, not a substitute for tests or a debugger.",
  "Use labels, `console.table` for collections, `console.group` for nested steps, and remove temporary logs before committing, or guard them behind a debug flag."
 ],
 "definitions": [
  {"term": "console.log", "definition": "Prints values to the console, separated by spaces."},
  {"term": "console.warn / console.error", "definition": "Print a warning or an error message, shown in a different colour."},
  {"term": "console.table", "definition": "Prints a list of records as a table of rows and columns."},
  {"term": "Label", "definition": "A short piece of text printed next to a value so you know what the value is."},
  {"term": "Log level", "definition": "The importance of a console message: log, info, warn or error."}
 ],
 "visual": {"object": "object-004", "title": "Template literal builder", "caption": "Build a labelled output line from values and see the exact text JavaScript produces."},
 "examples": [
  {"slug": "several-values", "title": "Several values in one log", "explanation": "Commas separate values; console.log prints them with a space between.", "code": """
    const item = "Notebook";
    const price = 4.5;
    const quantity = 3;
    console.log(item, price, quantity);
    console.log("Subtotal:", price * quantity);
   """, "sampleInput": "None", "expectedOutput": ["Notebook 4.5 3", "Subtotal: 13.5"], "mistakes": ["Printing values without labels, which makes long output hard to read."], "challenge": "Add a label to the first line so it reads: Item: Notebook Price: 4.5 Quantity: 3", "concepts": ["console.log", "labels"], "difficulty": "beginner", "feature": "console.log", "appType": "shopping"},
  {"slug": "log-levels", "title": "Log levels", "explanation": "warn and error stand out from ordinary log lines. The academy console colours them, as browser tools do.", "code": """
    console.log("Checkout started");
    console.warn("Only 2 items left in stock");
    console.error("Payment failed: card declined");
    console.info("Checkout will retry when the card is updated");
   """, "sampleInput": "None", "expectedOutput": ["Checkout started", "Only 2 items left in stock", "Payment failed: card declined", "Checkout will retry when the card is updated"], "mistakes": ["Using console.error for ordinary messages, which hides real problems among noise."], "challenge": "Add a console.warn for a coupon that expires tomorrow.", "concepts": ["log levels"], "difficulty": "beginner", "feature": "console.warn", "appType": "checkout"},
  {"slug": "console-table", "title": "Tables for collections", "explanation": "console.table lays out a list of records as rows and columns. console.log shows the same data on one line. You will learn about lists (arrays) and records (objects) in Level 2.", "code": """
    const cart = [
      { product: "Product A", price: 25, quantity: 2 },
      { product: "Product B", price: 40, quantity: 1 },
    ];
    console.table(cart);
    console.log(cart);
   """, "sampleInput": "None", "expectedOutput": ["│ (index) │ product     │ price │ quantity │\n├─────────┼─────────────┼───────┼──────────┤\n│ 0       │ \"Product A\" │ 25    │ 2        │\n│ 1       │ \"Product B\" │ 40    │ 1        │", "[{product: \"Product A\", price: 25, quantity: 2}, {product: \"Product B\", price: 40, quantity: 1}]"], "mistakes": ["Expecting console.table to sort or total the data. It only displays it."], "challenge": "Add Product C (price 15, quantity 3) to the list and run again.", "concepts": ["console.table", "arrays preview"], "difficulty": "beginner", "feature": "console.table", "appType": "shopping"},
  {"slug": "groups-trace-a-calculation", "title": "Trace a calculation with groups", "explanation": "console.group indents the lines that follow until console.groupEnd, which keeps a step-by-step trace tidy.", "code": """
    const price = 25;
    const quantity = 3;
    const discount = 10;
    console.group("Price check");
    console.log("price:", price);
    console.log("quantity:", quantity);
    const subtotal = price * quantity;
    console.log("subtotal:", subtotal);
    console.log("after discount:", subtotal - discount);
    console.groupEnd();
    console.log("Done");
   """, "sampleInput": "price 25, quantity 3, discount 10", "expectedOutput": ["Price check", "  price: 25", "  quantity: 3", "  subtotal: 75", "  after discount: 65", "Done"], "mistakes": ["Forgetting console.groupEnd(), so every later line stays indented."], "challenge": "Change quantity to 4 and predict all four indented values before running.", "concepts": ["console.group", "tracing"], "difficulty": "beginner", "feature": "console.group", "appType": "shopping"}
 ],
 "exercises": [
  {"type": "A", "slug": "label-your-output", "title": "Label your output", "objective": "Make output self-explanatory with labels.",
   "starter": """
    const width = 12;
    const height = 7;
    console.log(width * height);
    console.log(width * 2 + height * 2);
   """,
   "prediction": {"question": "What does the first line print?", "options": ["width * height", "84", "127", "12 7"], "answer": 1, "explanation": "The expression is calculated: 12 * 7 = 84. Nothing tells the reader what 84 means, which is the problem you will fix."},
   "instructions": ["Predict, then press **Run Code**.", "Add labels so the output is `Area: 84` and `Perimeter: 38`.", "Keep the calculations: only add labels.", "Press **Run Tests**."],
   "sampleInput": "width 12, height 7", "expectedOutput": "Area: 84\nPerimeter: 38",
   "hints": ["console.log can take a label and a value separated by a comma.", "Put \"Area:\" before the first calculation and \"Perimeter:\" before the second.", "console.log(\"Area:\", width * height);"],
   "solution": """
    const width = 12;
    const height = 7;
    console.log("Area:", width * height);
    console.log("Perimeter:", width * 2 + height * 2);
   """,
   "tests": [{"name": "Labelled area and perimeter", "kind": "output", "expect": ["Area: 84", "Perimeter: 38"]}, {"name": "Still calculated from width and height", "kind": "check", "code": "return /width\\s*\\*\\s*height/.test(__jspa.source)", "expectText": "width * height is still in the code"}]},
  {"type": "B", "slug": "stock-warnings", "title": "Warn when stock is low", "objective": "Use the right log level for each message.",
   "starter": """
    const stock = 2;
    console.log("Stock level:", stock);
    // TODO: print the warning "Low stock: 2 left" with console.warn (use the stock value)
    // TODO: print the error "Reorder required" with console.error
   """,
   "instructions": ["Below the first log, print `Low stock: 2 left` with `console.warn`, building it from `stock`.", "Then print `Reorder required` with `console.error`.", "Press **Run Tests**. The tests check both the text and the log level."],
   "sampleInput": "stock = 2", "expectedOutput": "Stock level: 2\n[warn] Low stock: 2 left\n[error] Reorder required",
   "hints": ["console.warn and console.error work just like console.log.", "Use console.warn(\"Low stock:\", stock, \"left\") so the number comes from the variable.", "console.warn(\"Low stock:\", stock, \"left\");\nconsole.error(\"...\");"],
   "solution": """
    const stock = 2;
    console.log("Stock level:", stock);
    console.warn("Low stock:", stock, "left");
    console.error("Reorder required");
   """,
   "tests": [{"name": "Three lines at the right levels", "kind": "output", "expect": ["Stock level: 2", "Low stock: 2 left", "Reorder required"], "levels": ["log", "warn", "error"], "explain": "The second line must use console.warn and the third console.error."}, {"name": "Uses the stock value in the warning", "kind": "check", "code": "return /console\\.warn\\([^)]*stock/.test(__jspa.source)", "expectText": "console.warn(...) mentions stock"}]},
  {"type": "C", "slug": "cart-debug-log", "title": "A debug log for a cart", "objective": "Design readable diagnostic output for a calculation.",
   "starter": """
    // Prices: Product A 25, Product B 40, Product C 15
    // Quantities: A 2, B 1, C 3
   """,
   "instructions": ["Inside a `console.group(\"Cart\")`, print one line per product: `Product A: 50`, `Product B: 40`, `Product C: 45` (price × quantity).", "End the group, then print `Total: 135`.", "Every number must be calculated.", "Press **Run Tests**."],
   "sampleInput": "A 25×2, B 40×1, C 15×3", "expectedOutput": "Cart\n  Product A: 50\n  Product B: 40\n  Product C: 45\nTotal: 135",
   "hints": ["Store each price and quantity in a constant, then multiply.", "Call console.group(\"Cart\") before the product lines and console.groupEnd() after them.", "console.group(\"Cart\");\nconsole.log(\"Product A:\", priceA * qtyA);\n// ...\nconsole.groupEnd();"],
   "solution": """
    const priceA = 25, priceB = 40, priceC = 15;
    const qtyA = 2, qtyB = 1, qtyC = 3;
    console.group("Cart");
    console.log("Product A:", priceA * qtyA);
    console.log("Product B:", priceB * qtyB);
    console.log("Product C:", priceC * qtyC);
    console.groupEnd();
    console.log("Total:", priceA * qtyA + priceB * qtyB + priceC * qtyC);
   """,
   "tests": [{"name": "Prints the cart lines and total", "kind": "output", "expect": ["Cart", "Product A: 50", "Product B: 40", "Product C: 45", "Total: 135"], "explain": "Indentation from console.group is ignored by this test; the text must match."}, {"name": "Uses console.group and console.groupEnd", "kind": "check", "code": "return /console\\.group\\(/.test(__jspa.source) && /console\\.groupEnd\\(/.test(__jspa.source)", "expectText": "Both calls are present"}, {"name": "The total is calculated", "kind": "check", "code": "return !/Total:\"?,?\\s*\"?\\s*135/.test(__jspa.source)", "expectText": "135 is not typed directly"}]}
 ],
 "prediction": {"code": "console.log(\"1\" + 1);\nconsole.log(1 + 1);\nconsole.log(\"Total:\", 1 + 1);\nconsole.log([\"1\", 1]);\n", "question": "What are the four lines of output?", "options": ["2, 2, Total: 2, [1, 1]", "11, 2, Total: 2, [\"1\", 1]", "11, 11, Total: 11, [\"1\", 1]", "2, 2, Total: 1 + 1, [1, 1]"], "answer": 1, "explanation": "A string plus a number joins text (11). The comma version prints the label and the calculated 2. Inside a list, strings keep their quotes, which reveals that \"1\" is text."},
 "debugging": "debug-004",
 "scenario": {"title": "Diagnosing a wrong cart total", "text": "When a cart total is wrong, professional developers do not guess. They log each intermediate value with a label (line totals, subtotal, discount, tax) and find the first value that is wrong. Stage 2 of the Shopping Cart project asks you to do this when one of its functions returns the wrong amount.", "code": "const subtotal = 90;\nconst discount = subtotal * 0.1;\nconsole.log(\"subtotal:\", subtotal, \"discount:\", discount);\n"},
 "quiz": [
  {"id": "q-004-1", "typeLabel": "Predict the output", "question": "What does this print?", "code": "console.log(\"Total:\", 4 * 5);", "options": ["Total: 4 * 5", "Total:20", "Total: 20", "\"Total:\" 20"], "answer": 2, "explanations": ["The expression is calculated before printing.", "console.log adds a space between values.", "Correct: label, space, calculated value.", "Top-level strings are printed without quotes."]},
  {"id": "q-004-2", "typeLabel": "Select the correct implementation", "question": "Which line shows a warning in the console's warning style?", "options": ["console.log(\"warning: low\")", "console.warn(\"Low stock\")", "console.alert(\"Low stock\")", "warn(\"Low stock\")"], "answer": 1, "explanations": ["This is an ordinary log line that happens to contain the word warning.", "Correct.", "console.alert does not exist.", "warn is not defined on its own."]},
  {"id": "q-004-3", "typeLabel": "Interpret output", "question": "A log shows `[\"5\", 5]`. What does it tell you?", "options": ["Both values are numbers", "The first value is a string, the second a number", "Both are strings", "The list is broken"], "answer": 1, "explanations": ["Numbers are shown without quotes.", "Correct: inside a list, strings keep their quotes.", "Only the first has quotes.", "It is a normal two-item list."]},
  {"id": "q-004-4", "typeLabel": "Identify the bug", "question": "Why does this print `Cart: [object Object]`?", "code": "const cart = { items: 2 };\nconsole.log(\"Cart: \" + cart);", "options": ["The object is empty", "+ converts the object to the text [object Object]", "console.log cannot print objects", "items must be a string"], "answer": 1, "explanations": ["It has one property.", "Correct: pass it as a separate argument instead: console.log(\"Cart:\", cart).", "console.log prints objects well when they are separate arguments.", "The value type of items is not the cause."]},
  {"id": "q-004-5", "typeLabel": "Choose a tool", "question": "You want to see 20 product records as rows and columns. Which is the best choice?", "options": ["console.error", "console.table", "console.group", "console.count"], "answer": 1, "explanations": ["Errors are for problems.", "Correct.", "Groups indent lines; they do not make tables.", "count counts calls."]},
  {"id": "q-004-6", "typeLabel": "Explain the code", "question": "What does console.groupEnd() do?", "options": ["Deletes the grouped lines", "Stops the indentation started by console.group", "Ends the program", "Prints the word end"], "answer": 1, "explanations": ["Nothing is deleted.", "Correct.", "The program continues.", "It prints nothing by itself."]}
 ],
 "summary": ["Label every value you log.", "Use warn and error for messages that need attention.", "console.table shows records; console.group organises a trace.", "Pass objects as separate arguments; joining them to strings with + hides their contents."],
 "relatedProject": "project-09", "next": "lesson-005",
 "prompts": [
  P("Debugging", "Plan my logging", "My shopping-cart total is wrong and I do not know which step fails.", "Suggest where to place labelled console.log lines to find the first wrong value.", "Do not fix the code; suggest at most five log lines with labels.", "After running, I can point to the first incorrect value.", "Ask me to paste the output and help me interpret it."),
  P("Concept explanation", "Log levels in real teams", "I know console.log, warn and error.", "Explain how professional teams use log levels in production applications.", "Under 200 words, no specific vendor products.", "I can decide which level fits a message.", "Give me five messages to classify."),
  P("Code review", "Review my debug output", "I wrote a 15-line debug log for a calculation.", "Review whether the labels and grouping make it easy to read.", "Suggest improvements without changing the calculation.", "The output reads as a clear trace.", "Show the improved output, not only the code."),
  P("Code prediction", "Strings or numbers?", "I am learning to read console output.", "Give me six console.log lines mixing strings, numbers and small lists, and ask me what each prints.", "Wait for my answers before revealing.", "I can tell a string from a number in a list.", "Explain each answer in one sentence."),
  P("Testing", "Check log levels", "An exercise checks both the text and the level of my console messages.", "Explain why a test might check the log level as well as the text.", "Two short paragraphs.", "I understand why level matters for monitoring.", "Give one example of a production problem caused by the wrong level.")
 ]
}
D4 = {"id": "debug-004", "slug": "object-object-in-log", "lesson": "lesson-004", "level": 1, "category": "Unreadable output", "title": "The cart log shows [object Object]",
 "problem": "A developer logs the cart to check its contents, but the console only shows `Cart: [object Object]`, which hides the data needed to debug.",
 "reproduce": ["Press **Run Code**.", "Compare the first line with the second line: why does one show data and the other not?"],
 "expected": "Cart: {items: 3, total: 135} on the first line, then Total: 135.", "actual": "Cart: [object Object]",
 "broken": """
  const cart = { items: 3, total: 135 };
  console.log("Cart: " + cart);
  console.log("Total:", cart.total);
 """,
 "fixed": """
  const cart = { items: 3, total: 135 };
  console.log("Cart:", cart);
  console.log("Total:", cart.total);
 """,
 "hints": ["The second line works. What is different about how the first line passes its value to console.log?", "`+` joins the label and the object into one string before console.log sees it.", "Pass the object as its own argument: replace `+` with a comma."],
 "tests": [{"name": "The cart contents are visible", "kind": "output", "expect": ["Cart: {items: 3, total: 135}", "Total: 135"]}],
 "rootCause": "The `+` operator converts the object to a string before logging. An ordinary object's default string form is `[object Object]`. When the object is passed as a separate argument, the console formats it and shows its properties.",
 "prevention": ["Log objects as separate arguments: `console.log(\"label:\", obj)`.", "Use console.table for lists of records.", "Use JSON.stringify(obj) when you need a text snapshot (Lesson 69)."]}

# ------------------------------------------------------------------ Lesson 5
L5 = {
 "number": 5,
 "openingQuestion": "When red text appears in the console, is it a disaster, or the most useful clue you have?",
 "objective": "Read an error message (type, message and line), tell syntax errors from runtime errors, and fix bugs with a repeatable reproduce–locate–inspect–change–verify loop.",
 "prerequisites": ["lesson-004"], "estimatedMinutes": 45, "skills": ["debugging", "javascript-basics"],
 "starter": {"code": "const greeting = \"Hello\";\nconsole.log(greting);\n", "note": "Run it. Read the three parts of the error: its name (ReferenceError), its message and its line number. Then fix the typo."},
 "beginner": [
  "Errors are not failures: they are the computer telling you exactly where it got stuck. Every error message has three useful parts: the **type** (such as ReferenceError), the **message** and the **line number**.",
  "A **syntax error** means JavaScript could not even read your code, so nothing ran. A **runtime error** happens while the program is running: lines before the error have already run, lines after it have not.",
  "The most common beginner errors are typos in names (`ReferenceError: ... is not defined`), using a value as a function (`TypeError: ... is not a function`) and missing quotes or brackets (`SyntaxError`).",
  "Use the programmer's loop: **reproduce** the problem, **locate** the line, **inspect** the values with console.log, **change one thing**, and **verify** by running again. Changing many things at once makes it hard to know what helped."
 ],
 "professional": [
  "Errors are objects with `name`, `message` and (non-standard but universal) `stack` properties. Built-in types include SyntaxError, ReferenceError, TypeError, RangeError, URIError and EvalError, plus AggregateError; all inherit from Error.",
  "SyntaxErrors are early errors raised while parsing, before evaluation. ReferenceErrors arise when resolving an unbound identifier (or accessing a let/const binding in its temporal dead zone). TypeErrors arise when an operation is applied to a value of the wrong type.",
  "An uncaught exception unwinds the call stack and terminates the current job; in a browser, other event handlers still run later. Stack traces list the call chain from the innermost frame outwards, which is how you trace an error back to its cause.",
  "Effective debugging is hypothesis-driven: form a specific explanation, design an observation that would confirm or refute it, and keep a record. Lessons 102 and 116–120 extend this with developer tools and regression tests."
 ],
 "definitions": [
  {"term": "Error message", "definition": "Text that describes what went wrong, shown with the error type."},
  {"term": "SyntaxError", "definition": "The code breaks a grammar rule, so JavaScript cannot read it and nothing runs."},
  {"term": "ReferenceError", "definition": "The code uses a name that does not exist (often a typo)."},
  {"term": "TypeError", "definition": "A value was used in a way its type does not allow, such as calling a number like a function."},
  {"term": "RangeError", "definition": "A value is outside the allowed range, such as a negative repeat count."},
  {"term": "Runtime error", "definition": "An error that happens while the program is running, after earlier lines have already run."},
  {"term": "Bug", "definition": "A mistake in a program that makes it behave differently from what was intended."}
 ],
 "visual": {"object": "lesson-error-decoder", "title": "Error message decoder", "caption": "Pick or type an error message and see its parts, what it means and a plan for investigating it."},
 "examples": [
  {"slug": "reference-error", "title": "A ReferenceError", "explanation": "The first log runs. The second uses a misspelled name, so it stops with a ReferenceError and the last line never runs.", "code": """
    const total = 120;
    console.log("Before the error");
    console.log(totl);
    console.log("This line never runs");
   """, "sampleInput": "None", "expectedOutput": ["Before the error", "Uncaught ReferenceError: totl is not defined"], "mistakes": ["Fixing the line that the error mentions in a different way (for example declaring totl) instead of correcting the typo."], "challenge": "Fix the typo and predict the full output before running.", "concepts": ["ReferenceError", "runtime error"], "difficulty": "beginner", "feature": "errors", "appType": "console program"},
  {"slug": "type-error", "title": "A TypeError", "explanation": "price holds a number. Adding () tries to call it as a function, which numbers cannot do.", "code": """
    const price = 25;
    console.log("Price:", price);
    price();
   """, "sampleInput": "None", "expectedOutput": ["Price: 25", "Uncaught TypeError: price is not a function"], "mistakes": ["Adding () after a variable out of habit. Only functions are called with ()."], "challenge": "Remove the bad line and add a line that prints price * 2.", "concepts": ["TypeError"], "difficulty": "beginner", "feature": "errors", "appType": "console program"},
  {"slug": "syntax-error-stops-everything", "title": "A SyntaxError stops everything", "explanation": "Line 2 is missing its closing parenthesis. JavaScript cannot read the program, so not even line 1 runs.", "code": """
    console.log("Line 1 is fine");
    console.log("Line 2 is missing a bracket";
    console.log("Line 3 is fine");
   """, "sampleInput": "None", "expectedOutput": [], "expectedError": {"name": "SyntaxError", "line": 2}, "mistakes": ["Looking only at the line before the one reported. Check the reported line first, then the line above it."], "challenge": "Add the missing ) and run again.", "concepts": ["SyntaxError", "parsing"], "difficulty": "beginner", "feature": "errors", "appType": "console program"},
  {"slug": "investigate-with-logs", "title": "Investigate with logs", "explanation": "No error appears, yet the result is wrong. Logging each step reveals that only the discount was divided by 100.", "code": """
    // Goal: the price after a 20% discount should be 80.
    const price = 100;
    const discount = 20;
    const finalPrice = price - discount / 100;
    console.log("discount / 100 =", discount / 100);
    console.log("finalPrice =", finalPrice);
    const fixedPrice = price - price * (discount / 100);
    console.log("fixedPrice =", fixedPrice);
   """, "sampleInput": "price 100, discount 20%", "expectedOutput": ["discount / 100 = 0.2", "finalPrice = 99.8", "fixedPrice = 80"], "mistakes": ["Assuming no error message means the program is correct. Logic bugs are silent."], "challenge": "Change discount to 50 and predict fixedPrice.", "concepts": ["logic errors", "investigation"], "difficulty": "beginner", "feature": "debugging", "appType": "shopping"}
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-typo", "title": "Fix the typo", "objective": "Read a ReferenceError and use it to locate a typo.",
   "starter": """
    const message = "Errors are clues";
    console.log(mesage);
   """,
   "prediction": {"question": "What happens when this runs?", "options": ["It prints Errors are clues", "It prints mesage", "ReferenceError: mesage is not defined", "SyntaxError"], "answer": 2, "explanation": "The code is grammatically fine, so it runs, but `mesage` was never declared, so JavaScript cannot find it."},
   "instructions": ["Predict, then press **Run Code** and read the error's name, message and line.", "Fix the problem so the program prints `Errors are clues`.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "Errors are clues",
   "hints": ["The message names the exact word JavaScript could not find.", "Compare that word, letter by letter, with the name declared on line 1.", "console.log(mess...);"],
   "solution": """
    const message = "Errors are clues";
    console.log(message);
   """,
   "tests": [{"name": "Prints the message", "kind": "output", "expect": ["Errors are clues"]}, {"name": "Runs without errors", "kind": "noError"}]},
  {"type": "B", "slug": "make-it-run", "title": "Make the program run", "objective": "Fix a syntax error and a runtime error, one at a time.",
   "starter": """
    const itemPrice = 15;
    const quantity = 4;
    const total = itemPrice * quantity;
    console.log("Items: " quantity);
    console.log("Total:", Total);
   """,
   "instructions": ["Press **Run Code**. Fix the first error reported, then run again.", "Repeat until the program prints `Items: 4` and `Total: 60`.", "Change only what is needed: one fix per error.", "Press **Run Tests**."],
   "sampleInput": "itemPrice 15, quantity 4", "expectedOutput": "Items: 4\nTotal: 60",
   "hints": ["There are two separate problems. The first stops JavaScript from reading the code at all.", "Line 4 has two values next to each other with nothing between them. Line 5 uses a name with different capital letters from the one declared.", "console.log(\"Items:\", quantity);\nconsole.log(\"Total:\", t...);"],
   "solution": """
    const itemPrice = 15;
    const quantity = 4;
    const total = itemPrice * quantity;
    console.log("Items:", quantity);
    console.log("Total:", total);
   """,
   "tests": [{"name": "Prints items and total", "kind": "output", "expect": ["Items: 4", "Total: 60"]}, {"name": "Runs without errors", "kind": "noError"}, {"name": "total is still calculated", "kind": "value", "expr": "total", "expect": 60}]},
  {"type": "C", "slug": "score-report", "title": "An error-free score report", "objective": "Build a small program and verify it runs cleanly.",
   "starter": """
    // Test scores: 78, 85 and 89.
   """,
   "instructions": ["Print `Average: 84` (the average of the three scores, calculated).", "Print `Highest: 89` using `Math.max(...)`.", "Store the scores in three constants named `score1`, `score2` and `score3`.", "Run your code until there are no errors, then press **Run Tests**."],
   "sampleInput": "78, 85, 89", "expectedOutput": "Average: 84\nHighest: 89",
   "hints": ["Add the three scores together, then divide by 3. Remember precedence from Lesson 3.", "Math.max(a, b, c) returns the largest of the values you give it.", "const average = (score1 + score2 + score3) / 3;\nconsole.log(\"Highest:\", Math.max(...));"],
   "solution": """
    const score1 = 78;
    const score2 = 85;
    const score3 = 89;
    const average = (score1 + score2 + score3) / 3;
    console.log("Average:", average);
    console.log("Highest:", Math.max(score1, score2, score3));
   """,
   "tests": [{"name": "Prints average and highest", "kind": "output", "expect": ["Average: 84", "Highest: 89"]}, {"name": "Scores are stored in constants", "kind": "value", "expr": "[score1, score2, score3]", "expect": [78, 85, 89]}, {"name": "Uses Math.max", "kind": "check", "code": "return /Math\\.max\\(/.test(__jspa.source)", "expectText": "Math.max is used"}, {"name": "Runs without errors", "kind": "noError"}]}
 ],
 "prediction": {"code": "console.log(\"start\");\nconsole.log(5 + undefinedValue);\nconsole.log(\"end\");\n", "question": "What happens?", "options": ["start, NaN, end", "start, then ReferenceError: undefinedValue is not defined", "Nothing is printed: SyntaxError", "start, end"], "answer": 1, "explanation": "The code is valid syntax, so line 1 runs. Line 2 refers to a name that was never declared, which throws a ReferenceError and stops the program before line 3."},
 "debugging": "debug-005",
 "scenario": {"title": "A support ticket", "text": "A customer reports that the order page 'stopped working'. A professional does not start rewriting code: they reproduce the problem, read the error in the console, find the line, inspect the values and make one change at a time, then confirm the fix with a test so the bug cannot quietly return. The Debugging Detective Laboratory gives you cases to practise exactly this.", "code": "// 1 Reproduce  2 Locate  3 Inspect  4 Change one thing  5 Verify\nconsole.log(\"Investigation plan ready\");\n"},
 "quiz": [
  {"id": "q-005-1", "typeLabel": "Interpret an error", "question": "`ReferenceError: totl is not defined` most likely means:", "options": ["totl holds the wrong number", "A name is misspelled or was never declared", "The file is missing", "The browser is out of memory"], "answer": 1, "explanations": ["A wrong value would not produce an error.", "Correct.", "File problems produce other messages.", "Memory problems are rare and look different."]},
  {"id": "q-005-2", "typeLabel": "Concept", "question": "Why does a SyntaxError on line 10 stop line 1 from running?", "options": ["Line 1 also has an error", "JavaScript reads the whole program before running any of it", "Errors run backwards", "It does not; line 1 runs"], "answer": 1, "explanations": ["Line 1 may be perfectly fine.", "Correct: parsing happens first, and a grammar error stops everything.", "Errors do not run.", "With a syntax error, nothing runs."]},
  {"id": "q-005-3", "typeLabel": "Predict the output", "question": "What is printed before the program stops?", "code": "console.log(\"a\");\nconst n = 5;\nn();\nconsole.log(\"b\");", "options": ["Nothing", "a", "a and b", "b"], "answer": 1, "explanations": ["Line 1 runs before the error.", "Correct: a prints, then n() throws a TypeError.", "The error stops the program before b.", "b is after the error."]},
  {"id": "q-005-4", "typeLabel": "Choose an approach", "question": "Your total is wrong but no error appears. What is the best first step?", "options": ["Rewrite the whole program", "Log each intermediate value with a label", "Ask an AI to rewrite it without checking", "Add more features"], "answer": 1, "explanations": ["Rewriting hides the cause and can add new bugs.", "Correct: find the first value that is wrong.", "Generated rewrites still need verifying, and you learn nothing about the cause.", "New features add complexity, not answers."]},
  {"id": "q-005-5", "typeLabel": "Identify the bug", "question": "Which error does this produce?", "code": "const price = 10;\nprice = 12;", "options": ["SyntaxError", "ReferenceError", "TypeError: Assignment to constant variable", "No error"], "answer": 2, "explanations": ["The grammar is valid.", "price exists.", "Correct: const cannot be reassigned.", "Reassigning a const throws."]},
  {"id": "q-005-6", "typeLabel": "Concept", "question": "In the debugging loop, why change only one thing at a time?", "options": ["It is faster to type", "So you know which change fixed (or broke) the behaviour", "JavaScript only allows one change per run", "To keep the file short"], "answer": 1, "explanations": ["Speed of typing is not the reason.", "Correct: one change gives clear evidence.", "There is no such limit.", "File length is unrelated."]}
 ],
 "summary": ["Every error has a type, a message and a line: read all three.", "Syntax errors stop everything; runtime errors stop the program at the failing line.", "Silent logic bugs need investigation with labelled logs.", "Reproduce → locate → inspect → change one thing → verify."],
 "relatedProject": "project-01", "next": "lesson-006",
 "prompts": [
  P("Debugging", "Coach me through an error", "My JavaScript shows an error I do not understand.", "Ask me for the error name, message and line, then help me investigate without giving me the fix immediately.", "Use the loop: reproduce, locate, inspect, change one thing, verify. One question per message.", "I fix the bug myself and can explain the cause.", "At the end, ask me to describe the root cause in one sentence."),
  P("Concept explanation", "Syntax versus runtime errors", "I am learning about JavaScript errors.", "Explain the difference between syntax errors and runtime errors with two tiny examples of each.", "Examples must be three lines or fewer.", "I can predict which lines run before each error.", "Ask me what prints for each example before explaining."),
  P("Code review", "Is this AI fix safe?", "An AI suggested a fix for my ReferenceError.", "Help me check whether the suggestion fixes the cause or only hides the symptom.", "Ask to see the original code, the error and the suggested change.", "I can explain why the fix is correct, or why it is not.", "Suggest a test that would fail before the fix and pass after it."),
  P("Exercise generation", "Error-reading practice", "I can read ReferenceError, TypeError and SyntaxError messages.", "Create four tiny broken programs, each with a different error, for me to fix.", "Each under five lines; tell me the expected output after fixing.", "Each program has exactly one bug.", "List the expected output so I can verify my fixes."),
  P("Guided learning", "Build a debugging habit", "I tend to change lots of code when something breaks.", "Give me a short checklist and a practice routine to build a disciplined debugging habit.", "Practical, under 200 words.", "I follow the same steps every time.", "Give me one practice bug to try the checklist on.")
 ]
}
D5 = {"id": "debug-005", "slug": "total-is-not-defined", "lesson": "lesson-005", "level": 1, "category": "Reference error", "title": "total is not defined",
 "problem": "An order summary prints the item count and then crashes with `ReferenceError: total is not defined`, even though the developer is sure they created the total.",
 "reproduce": ["Press **Run Code**.", "Note which line ran before the error and which line failed.", "Compare the failing name with every name declared above it."],
 "expected": "Items: 6, then Total: 135", "actual": "Items: 6, then ReferenceError: total is not defined",
 "broken": """
  const Total = 135;
  const itemCount = 6;
  console.log("Items:", itemCount);
  console.log("Total:", total);
 """,
 "fixed": """
  const total = 135;
  const itemCount = 6;
  console.log("Items:", itemCount);
  console.log("Total:", total);
 """,
 "hints": ["The error says the name does not exist. Does a name that looks very similar exist?", "JavaScript is case-sensitive: `Total` and `total` are different names.", "Rename the declaration to `total` (lower case), the usual style for variables."],
 "tests": [{"name": "Prints both summary lines", "kind": "output", "expect": ["Items: 6", "Total: 135"]}, {"name": "Runs without errors", "kind": "noError"}],
 "rootCause": "Identifiers in JavaScript are case-sensitive. The program declares `Total` but reads `total`, which was never declared, so resolving it throws a ReferenceError. The first log line ran because runtime errors only stop the program when the failing line is reached.",
 "prevention": ["Follow one naming style: camelCase starting with a lower-case letter for variables.", "Copy names from their declaration instead of retyping them.", "Run often: the sooner you see a ReferenceError, the smaller the area to search."]}

for L in (L3, L4, L5): write_lesson(L)
for D in (D3, D4, D5): write_debug(D)
print("lessons 3-5 written")
