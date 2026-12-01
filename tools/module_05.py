"""Module 5 · Functions and Reusable Logic (Lessons 21–25)."""
from authoring import write_lesson, write_debug
from lessons_1_2 import P
from module_02 import Q, EX

# ------------------------------------------------------------------ Lesson 21
L21 = {
 "number": 21,
 "openingQuestion": "The same tax calculation appears in five places in a shop's code. The tax rate changes. How many places must you edit?",
 "objective": "Declare and call functions, write function expressions, explain hoisting of declarations, and name functions for what they do.",
 "prerequisites": ["lesson-016", "lesson-020"], "estimatedMinutes": 40, "skills": ["functions", "declarations"],
 "starter": {"code": "function greet() {\n  console.log(\"Welcome to the shop!\");\n}\n\ngreet();\ngreet();\n", "note": "Defining a function does not run it. Each greet() call runs the body once."},
 "beginner": [
  "A **function** is a named block of code you can run whenever you need it. Write it once, **call** it many times.",
  "A **function declaration** starts with `function`, a name, brackets and a body: `function showMenu() { ... }`. Defining it does nothing visible; calling it with `showMenu()` runs the body.",
  "A **function expression** stores a function in a variable: `const showMenu = function () { ... };`. You call it the same way.",
  "Name functions with verbs that say what they do: `printReceipt`, `calculateTax`, `isValidEmail`. Good names let the code read like a list of steps."
 ],
 "professional": [
  "Function declarations are hoisted with their body, so they can be called before the line where they appear. Function expressions assigned to `const`/`let` are in the temporal dead zone until that line runs.",
  "Functions are values (first-class): they can be stored, passed as arguments and returned. This is the foundation of callbacks, array methods and event handlers.",
  "A named function expression (`const f = function inner() {}`) gives better stack traces and allows recursion through the inner name.",
  "Keep functions small and focused on one task. If you need \"and\" to describe a function, it may be two functions."
 ],
 "definitions": [
  {"term": "Function", "definition": "A reusable block of code that runs when it is called."},
  {"term": "Function declaration", "definition": "A statement that defines a named function: function name() {}."},
  {"term": "Function expression", "definition": "A function created as a value, often stored in a variable."},
  {"term": "Call (invoke)", "definition": "Running a function by writing its name followed by brackets."},
  {"term": "Hoisting", "definition": "Function declarations are available before their line in the code."}
 ],
 "visual": {"object": "object-015", "title": "Function call stack and return-value tracer", "caption": "Step into and out of function calls and watch the call stack grow and shrink."},
 "examples": [
  EX("declare-and-call", "Declare once, call many times", "The body runs each time the function is called.", """
    function printDivider() {
      console.log("----------");
    }
    console.log("Receipt");
    printDivider();
    console.log("Tea  $3");
    printDivider();
   """, ["Receipt", "----------", "Tea  $3", "----------"], ["Writing printDivider without brackets, which does not call it."], "Change the divider to 20 = signs and see every place update.", ["function declaration", "call"], "functions", "receipt"),
  EX("function-expression", "A function expression", "A function can be stored in a const like any other value.", """
    const showStatus = function () {
      console.log("Store open");
    };
    showStatus();
    console.log(typeof showStatus);
   """, ["Store open", "function"], ["Forgetting the semicolon is usually fine, but forgetting () means the function never runs."], "Store a second function and call both.", ["function expression"], "function expression", "status page"),
  EX("hoisting", "Declarations are hoisted", "A declaration can be called before the line that defines it.", """
    welcome();
    function welcome() {
      console.log("Hello from a hoisted function");
    }
   """, ["Hello from a hoisted function"], ["Expecting the same with a const function expression, which throws a ReferenceError."], "Change it to a const expression and read the error.", ["hoisting"], "hoisting", "console program", difficulty="intermediate"),
  EX("function-as-value", "Functions are values", "Printing a function shows the function, not its result.", """
    function today() {
      return "Monday";
    }
    console.log(today);
    console.log(today());
   """, ["[Function today]", "Monday"], ["Logging the function instead of calling it."], "Store today in another variable and call that.", ["first-class functions"], "function values", "calendar", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "call-the-function", "title": "Call the function", "objective": "Recognise the difference between referencing and calling a function.",
   "starter": """
    function openStore() {
      console.log("Doors open");
    }
    openStore;
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Doors open", "Nothing", "[Function openStore]", "An error"], "answer": 1, "explanation": "openStore without () only refers to the function; it never runs."},
   "instructions": ["Predict, then run.", "Fix the last line so the function runs.", "Press **Run Tests**."],
   "sampleInput": "none", "expectedOutput": "Doors open",
   "hints": ["A function runs only when it is called.", "Calling needs brackets.", "openStore();"],
   "solution": """
    function openStore() {
      console.log("Doors open");
    }
    openStore();
   """,
   "tests": [{"name": "Prints Doors open", "kind": "output", "expect": ["Doors open"]}]},
  {"type": "B", "slug": "receipt-header", "title": "Receipt header function", "objective": "Move repeated code into a function.",
   "starter": """
    console.log("==========");
    console.log("CORNER CAFE");
    console.log("==========");
    console.log("Order 1: Latte");
    console.log("==========");
    console.log("CORNER CAFE");
    console.log("==========");
    console.log("Order 2: Mocha");
   """,
   "instructions": ["Create a function declaration `printHeader` that prints the three header lines.", "Call it before each order line. The output must stay the same.", "Press **Run Tests**."],
   "sampleInput": "two orders", "expectedOutput": "header, Order 1, header, Order 2",
   "hints": ["Which three lines repeat?", "Put them in function printHeader() { ... }.", "printHeader(); console.log(\"Order 1: Latte\"); printHeader(); console.log(\"Order 2: Mocha\");"],
   "solution": """
    function printHeader() {
      console.log("==========");
      console.log("CORNER CAFE");
      console.log("==========");
    }
    printHeader();
    console.log("Order 1: Latte");
    printHeader();
    console.log("Order 2: Mocha");
   """,
   "tests": [{"name": "Output unchanged", "kind": "output", "expect": ["==========", "CORNER CAFE", "==========", "Order 1: Latte", "==========", "CORNER CAFE", "==========", "Order 2: Mocha"]}, {"name": "printHeader is a function", "kind": "value", "expr": "typeof printHeader", "expect": "function"}, {"name": "Header text written once", "kind": "check", "code": r"return (__jspa.source.match(/CORNER CAFE/g) || []).length === 1", "expectText": "CORNER CAFE appears once in the code"}]},
  {"type": "C", "slug": "store-hours", "title": "Store hours helpers", "objective": "Write a declaration and an expression and use both.",
   "starter": """
    const OPEN = "9:00";
    const CLOSE = "17:00";
   """,
   "instructions": ["Write a function declaration `showOpening` that prints `Opens at 9:00`.", "Write a function expression in `const showClosing` that prints `Closes at 17:00`.", "Call showOpening then showClosing.", "Press **Run Tests**."],
   "sampleInput": "OPEN and CLOSE", "expectedOutput": "Opens at 9:00\nCloses at 17:00",
   "hints": ["Use the constants inside template literals.", "The expression form is const showClosing = function () { ... };", "Call both: showOpening(); showClosing();"],
   "solution": """
    const OPEN = "9:00";
    const CLOSE = "17:00";
    function showOpening() {
      console.log(`Opens at ${OPEN}`);
    }
    const showClosing = function () {
      console.log(`Closes at ${CLOSE}`);
    };
    showOpening();
    showClosing();
   """,
   "tests": [{"name": "Prints both lines", "kind": "output", "expect": ["Opens at 9:00", "Closes at 17:00"]}, {"name": "One declaration and one expression", "kind": "check", "code": r"return /function\s+showOpening\s*\(/.test(__jspa.source) && /const\s+showClosing\s*=\s*function/.test(__jspa.source)", "expectText": "function showOpening and const showClosing = function"}]}
 ],
 "prediction": {"code": "function ping() {\n  console.log(\"ping\");\n}\nconsole.log(\"start\");\nping();\nping();\n", "question": "What is printed, in order?", "options": ["start, ping, ping", "ping, start, ping", "ping, ping, start", "start"], "answer": 0, "explanation": "Defining ping prints nothing. The lines run top to bottom, and each call prints ping."},
 "debugging": "debug-021",
 "scenario": {"title": "One place to change", "text": "A shop prints the same footer on receipts, emails and invoices. Moving it into one function means a new phone number is changed once and appears everywhere.", "code": "function printFooter() {\n  console.log(\"Thanks for shopping!\");\n}\nprintFooter();\n"},
 "quiz": [
  Q("q-021-1", "Predict the output", "How many times is Hi printed?", ["0", "1", "2", "3"], 2, ["The function is called.", "There are two calls.", "Correct.", "Defining does not print."], 'function hi() { console.log("Hi"); }\nhi();\nhi();'),
  Q("q-021-2", "Concept", "What does defining a function do?", ["Runs it immediately", "Stores it so it can be called later", "Prints it", "Deletes old code"], 1, ["Only a call runs it.", "Correct.", "Nothing is printed.", "No."]),
  Q("q-021-3", "Identify the bug", "Why is nothing printed?", ["The function has no name", "It is never called", "console.log is wrong", "Functions cannot print"], 1, ["It has a name.", "Correct: add show().", "It is fine.", "They can."], 'function show() {\n  console.log("Shown");\n}'),
  Q("q-021-4", "Concept", "Which can be called before its line in the code?", ["A function declaration", "A const function expression", "Both", "Neither"], 0, ["Correct: declarations are hoisted.", "That throws a ReferenceError.", "Only declarations.", "Declarations can."]),
  Q("q-021-5", "Predict the output", "What is printed?", ["function", "string", "undefined", "object"], 0, ["Correct.", "It is a function.", "It is defined.", "Functions report function."], 'const f = function () {};\nconsole.log(typeof f);'),
  Q("q-021-6", "Compare two solutions", "Which function name is best?", ["doStuff", "calculateTax", "x", "function1"], 1, ["Too vague.", "Correct: a verb and a clear task.", "Meaningless.", "Says nothing."])
 ],
 "summary": ["A function is defined once and called many times.", "Declarations: function name() {}. Expressions: const name = function () {}.", "Calling needs brackets.", "Declarations are hoisted; const expressions are not."],
 "relatedProject": "project-01", "next": "lesson-022",
 "prompts": [
  P("Concept explanation", "Functions", "I am new to functions.", "Explain defining versus calling with a receipt example.", "Beginner level.", "I can explain why functions reduce repetition.", "Give me three programs to refactor."),
  P("Code prediction", "Call order", "I know how to declare and call functions.", "Give me five programs and ask the order of their output lines.", "Wait for answers.", "Include hoisting.", "Explain any I miss."),
  P("Debugging", "Function does nothing", "My function prints nothing.", "Ask questions that lead me to the problem.", "No direct answer.", "I fix it myself.", "List the three most common causes."),
  P("Exercise generation", "Refactoring practice", "I finished the receipt header exercise.", "Create two programs with repeated code for me to turn into functions.", "Exact output must stay the same.", "Each has at least two repeated blocks.", "Include the expected output."),
  P("Code review", "Function names", "Here are my function names.", "Review them and suggest clearer verb-based names.", "Explain each suggestion.", "Every name says what the function does.", "Give me a naming checklist.")
 ]
}
D21 = {"id": "debug-021", "slug": "footer-printed-too-early", "lesson": "lesson-021", "level": 1, "category": "Logic error", "title": "The footer appears before the items",
 "problem": "Receipts show the thank-you footer at the top instead of after the items.",
 "reproduce": ["Press **Run Code**.", "Find where printFooter is called.", "Compare with the order the lines should appear."],
 "expected": "Tea / Cake / Thank you!", "actual": "Thank you! / Tea / Cake",
 "broken": """
  function printFooter() {
    console.log("Thank you!");
  }
  function printItems() {
    printFooter();
    console.log("Tea");
    console.log("Cake");
  }
  printItems();
 """,
 "fixed": """
  function printFooter() {
    console.log("Thank you!");
  }
  function printItems() {
    console.log("Tea");
    console.log("Cake");
  }
  printItems();
  printFooter();
 """,
 "hints": ["Defining printFooter first is fine. When is it called?", "printItems calls printFooter before printing any item.", "Remove the call from printItems and call printFooter after printItems()."],
 "tests": [{"name": "Footer is last", "kind": "output", "expect": ["Tea", "Cake", "Thank you!"]}],
 "rootCause": "Output order follows the order of calls, not the order of definitions. printItems called printFooter first, and it also mixed two responsibilities.",
 "prevention": ["Keep each function to one job.", "Call functions in the order the output needs.", "Read the top-level calls as the program's outline."]}

# ------------------------------------------------------------------ Lesson 22
L22 = {
 "number": 22,
 "openingQuestion": "A greeting function always says \"Hello, Ada\". How can the same function greet any customer?",
 "objective": "Define parameters, pass arguments, use default parameters, handle missing arguments, and explain that primitives are passed by value.",
 "prerequisites": ["lesson-021"], "estimatedMinutes": 40, "skills": ["functions", "parameters"],
 "starter": {"code": "function greet(name) {\n  console.log(`Hello, ${name}!`);\n}\ngreet(\"Ada\");\ngreet(\"Grace\");\n", "note": "name is a parameter: a placeholder filled by the argument in each call."},
 "beginner": [
  "**Parameters** are names in the function's brackets: `function greet(name)`. They act like variables inside the function.",
  "**Arguments** are the actual values you pass when calling: `greet(\"Ada\")`. The first argument goes to the first parameter, the second to the second, and so on.",
  "If you pass fewer arguments than parameters, the missing ones are `undefined`. A **default parameter** gives a fallback: `function greet(name = \"guest\")`.",
  "Extra arguments are ignored unless the function asks for them. Order matters: `price(qty, unit)` and `price(unit, qty)` give different meanings."
 ],
 "professional": [
  "Primitives are passed by value: reassigning a parameter does not change the caller's variable. Objects are passed by sharing: the function receives a reference, so mutating the object is visible outside.",
  "Defaults apply only when the argument is `undefined`, not when it is `null` or `0`. Defaults are evaluated at call time and can refer to earlier parameters.",
  "Rest parameters (`...items`) collect any number of arguments into a real array; prefer them over the legacy `arguments` object.",
  "When a function needs more than three parameters, accept one options object with destructuring: `createOrder({ id, qty, gift = false })`. Calls become self-describing and order-independent."
 ],
 "definitions": [
  {"term": "Parameter", "definition": "A named input listed in a function definition."},
  {"term": "Argument", "definition": "The actual value passed to a function when it is called."},
  {"term": "Default parameter", "definition": "A value used when an argument is missing (undefined)."},
  {"term": "Rest parameter", "definition": "...name collects remaining arguments into an array."},
  {"term": "Pass by value", "definition": "The function receives a copy of a primitive value."}
 ],
 "visual": {"object": "object-014", "title": "Argument and parameter explorer", "caption": "Type arguments for a call and see which parameter each one fills, including defaults and missing values."},
 "examples": [
  EX("one-parameter", "One parameter, many calls", "Each call fills name with a different argument.", """
    function welcome(name) {
      console.log(`Welcome back, ${name}`);
    }
    welcome("Ada");
    welcome("Linus");
   """, ["Welcome back, Ada", "Welcome back, Linus"], ["Putting quotes around the parameter name in the template: \"${'name'}\"."], "Call welcome with your own name.", ["parameter", "argument"], "parameters", "customer greeting"),
  EX("two-parameters", "Order matters", "Arguments fill parameters by position.", """
    function lineTotal(quantity, unitPrice) {
      console.log(`${quantity} x $${unitPrice} = $${quantity * unitPrice}`);
    }
    lineTotal(3, 4);
    lineTotal(4, 3);
   """, ["3 x $4 = $12", "4 x $3 = $12"], ["Swapping arguments: the result matches here, but the label is wrong."], "Add a third parameter for the item name.", ["parameters", "order"], "argument order", "checkout"),
  EX("defaults", "Default and missing values", "A default replaces undefined, and only undefined.", """
    function label(name, currency = "USD") {
      console.log(name, currency);
    }
    label("Price");
    label("Price", "EUR");
    function noDefault(a, b) {
      console.log(a, b);
    }
    noDefault(1);
   """, ["Price USD", "Price EUR", "1 undefined"], ["Expecting null to trigger a default; only undefined does."], "Call label(\"Price\", undefined) and predict.", ["default parameter"], "default parameters", "settings", difficulty="intermediate"),
  EX("rest-parameter", "Any number of arguments", "...prices collects all arguments into an array.", """
    function sum(...prices) {
      let total = 0;
      for (const p of prices) total += p;
      return total;
    }
    console.log(sum(2, 3));
    console.log(sum(1, 2, 3, 4));
    console.log(sum());
   """, ["5", "10", "0"], ["Placing ...rest before other parameters, which is a syntax error."], "Add a first parameter label before ...prices.", ["rest parameter"], "rest parameters", "calculator", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-argument-order", "title": "Fix the argument order", "objective": "Match arguments to parameters by position.",
   "starter": """
    function describe(product, price) {
      console.log(`${product} costs $${price}`);
    }
    describe(25, "Scarf");
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Scarf costs $25", "25 costs $Scarf", "An error", "undefined costs $undefined"], "answer": 1, "explanation": "25 goes to product and \"Scarf\" goes to price."},
   "instructions": ["Predict, then run.", "Fix the call so it prints `Scarf costs $25`.", "Press **Run Tests**."],
   "sampleInput": "Scarf, 25", "expectedOutput": "Scarf costs $25",
   "hints": ["Which parameter comes first?", "The first argument becomes product.", "describe(\"Scarf\", 25);"],
   "solution": """
    function describe(product, price) {
      console.log(`${product} costs $${price}`);
    }
    describe("Scarf", 25);
   """,
   "tests": [{"name": "Prints correctly", "kind": "output", "expect": ["Scarf costs $25"]}]},
  {"type": "B", "slug": "shipping-label", "title": "Shipping label with a default", "objective": "Use a default parameter.",
   "starter": """
    function shippingLabel(name, country) {
      console.log(`${name}, ${country}`);
    }
    shippingLabel("Ada Lovelace", "UK");
    shippingLabel("Grace Hopper");
   """,
   "instructions": ["Give `country` the default value \"Canada\".", "The output must be `Ada Lovelace, UK` then `Grace Hopper, Canada`.", "Press **Run Tests**."],
   "sampleInput": "two calls", "expectedOutput": "Ada Lovelace, UK\nGrace Hopper, Canada",
   "hints": ["The second call has no country, so it is undefined.", "Defaults go in the parameter list.", "function shippingLabel(name, country = \"Canada\")"],
   "solution": """
    function shippingLabel(name, country = "Canada") {
      console.log(`${name}, ${country}`);
    }
    shippingLabel("Ada Lovelace", "UK");
    shippingLabel("Grace Hopper");
   """,
   "tests": [{"name": "Prints both labels", "kind": "output", "expect": ["Ada Lovelace, UK", "Grace Hopper, Canada"]}, {"name": "Uses a default parameter", "kind": "check", "code": r"return /country\s*=\s*[\"']Canada[\"']/.test(__jspa.source)", "expectText": "country = \"Canada\""}]},
  {"type": "C", "slug": "price-with-tax", "title": "Price with tax", "objective": "Design a function with three parameters and a default.",
   "starter": """
    // A shop needs one function that prints a line like:
    // "Mug: 2 x $8.00 + tax = $17.60"
   """,
   "instructions": ["Write `printPrice(name, quantity, unitPrice, taxRate = 0.1)`.", "It prints `name: quantity x $unit + tax = $total` with money to 2 decimals, where total = quantity × unitPrice × (1 + taxRate).", "Call `printPrice(\"Mug\", 2, 8)` and `printPrice(\"Book\", 1, 20, 0)`.", "Press **Run Tests**."],
   "sampleInput": "two calls", "expectedOutput": "Mug: 2 x $8.00 + tax = $17.60\nBook: 1 x $20.00 + tax = $20.00",
   "hints": ["Calculate total inside the function first.", "Use toFixed(2) for unitPrice and total.", "const total = quantity * unitPrice * (1 + taxRate);"],
   "solution": """
    function printPrice(name, quantity, unitPrice, taxRate = 0.1) {
      const total = quantity * unitPrice * (1 + taxRate);
      console.log(`${name}: ${quantity} x $${unitPrice.toFixed(2)} + tax = $${total.toFixed(2)}`);
    }
    printPrice("Mug", 2, 8);
    printPrice("Book", 1, 20, 0);
   """,
   "tests": [{"name": "Prints both lines", "kind": "output", "expect": ["Mug: 2 x $8.00 + tax = $17.60", "Book: 1 x $20.00 + tax = $20.00"]}, {"name": "taxRate has a default", "kind": "check", "code": r"return /taxRate\s*=\s*0?\.1/.test(__jspa.source)", "expectText": "taxRate = 0.1"}]}
 ],
 "prediction": {"code": "function f(a, b = 2) {\n  console.log(a + b);\n}\nf(1);\nf(1, 5);\nf(1, undefined);\n", "question": "What three numbers are printed?", "options": ["3, 6, 3", "3, 6, NaN", "1, 6, 1", "3, 3, 3"], "answer": 0, "explanation": "The default applies when b is missing or undefined."},
 "debugging": "debug-022",
 "scenario": {"title": "Personalised emails", "text": "A newsletter tool sends the same email to thousands of customers with their own name and plan. One function with parameters produces every version.", "code": "function emailLine(name, plan = \"Free\") {\n  return `Hi ${name}, you are on the ${plan} plan.`;\n}\nconsole.log(emailLine(\"Ada\"));\n"},
 "quiz": [
  Q("q-022-1", "Predict the output", "What is printed?", ["Hi undefined", "Hi", "An error", "Hi null"], 0, ["Correct: the missing argument is undefined.", "The template still includes the value.", "Missing arguments are allowed.", "It is undefined, not null."], 'function hi(name) { console.log("Hi " + name); }\nhi();'),
  Q("q-022-2", "Concept", "In greet(\"Ada\"), what is \"Ada\"?", ["A parameter", "An argument", "A return value", "A default"], 1, ["The parameter is in the definition.", "Correct.", "Nothing is returned.", "Not a default."]),
  Q("q-022-3", "Predict the output", "What is printed?", ["10", "5", "null", "0"], 2, ["The default is not used for null.", "null is passed.", "Correct: null is a value, not undefined.", "null is printed as null."], 'function f(x = 10) { console.log(x); }\nf(null);'),
  Q("q-022-4", "Identify the bug", "Why is the result 2 x $5 for 5 items at $2?", ["The template is wrong", "The arguments are swapped", "Multiplication is wrong", "A default is missing"], 1, ["It matches the parameters.", "Correct: price(qty, unit) was called as price(2, 5).", "It is fine.", "Not needed."], 'function price(qty, unit) { console.log(`${qty} x $${unit}`); }\nprice(2, 5);'),
  Q("q-022-5", "Concept", "What does ...items collect?", ["The first argument", "All remaining arguments as an array", "Only numbers", "Nothing"], 1, ["It collects the rest.", "Correct.", "Any type.", "It collects arguments."]),
  Q("q-022-6", "Compare two solutions", "A function needs six settings. Which call is clearest?", ["createUser(\"Ada\", 36, true, false, \"UK\", 2)", "createUser({ name: \"Ada\", age: 36, admin: true })", "Six separate functions", "Global variables"], 1, ["Hard to read and easy to mix up.", "Correct: named options.", "Over-split.", "Hidden dependencies."])
 ],
 "summary": ["Parameters are placeholders; arguments are the values passed.", "Arguments match parameters by position.", "Missing arguments are undefined; defaults replace undefined only.", "Rest parameters collect any number of arguments."],
 "relatedProject": "project-01", "next": "lesson-023",
 "prompts": [
  P("Concept explanation", "Parameters and arguments", "I know how to call functions.", "Explain parameters, arguments and defaults with a shipping label example.", "Beginner level.", "I can tell parameters from arguments.", "Ask me five quick questions."),
  P("Code prediction", "Argument drill", "I know parameters and defaults.", "Give me six calls with missing, extra and null arguments and ask what is printed.", "Wait for my answers.", "Each has one answer.", "Explain default rules for any I miss."),
  P("Debugging", "Wrong values", "My function shows the price where the name should be.", "Help me find the argument-order bug with questions.", "No direct answer.", "I fix it myself.", "Suggest an options-object version."),
  P("Exercise generation", "Function inputs", "I finished the price with tax exercise.", "Create two functions to write with three parameters and one default.", "Fictional data, exact output.", "Include a call that uses the default.", "Include expected output."),
  P("Code review", "Long parameter lists", "My function has five parameters.", "Show me how to switch to an options object.", "Keep behaviour identical.", "Calls are self-describing.", "Show before and after calls.")
 ]
}
D22 = {"id": "debug-022", "slug": "discount-ignored", "lesson": "lesson-022", "level": 1, "category": "Logic error", "title": "The discount argument is ignored",
 "problem": "Calling `finalPrice(80, 0.25)` still charges the default 10% discount.",
 "reproduce": ["Press **Run Code**.", "Log the discount parameter inside the function.", "Compare it with the argument passed."],
 "expected": "Final: $60", "actual": "Final: $72",
 "broken": """
  function finalPrice(price, rate = 0.1) {
    const discount = 0.1;
    const final = price * (1 - discount);
    console.log(`Final: $${final}`);
    return final;
  }
  const result = finalPrice(80, 0.25);
 """,
 "fixed": """
  function finalPrice(price, rate = 0.1) {
    const final = price * (1 - rate);
    console.log(`Final: $${final}`);
    return final;
  }
  const result = finalPrice(80, 0.25);
 """,
 "hints": ["Is the parameter rate used anywhere in the body?", "A hard-coded 0.1 replaces whatever was passed.", "Use rate in the calculation and remove the fixed discount."],
 "tests": [{"name": "Prints Final: $60", "kind": "output", "expect": ["Final: $60"]}, {"name": "result is 60", "kind": "value", "expr": "result", "expect": 60}],
 "rootCause": "The function ignored its parameter and used a hard-coded value, so every caller got the default.",
 "prevention": ["Every parameter should be used; linters flag unused ones.", "Test a function with a non-default argument.", "Keep constants out of reusable functions; pass them in."]}

# ------------------------------------------------------------------ Lesson 23
L23 = {
 "number": 23,
 "openingQuestion": "A function prints a total, but the checkout needs that total to add shipping. How does a function hand a value back?",
 "objective": "Return values from functions, use the result in expressions, explain that return ends the function, and choose between printing and returning.",
 "prerequisites": ["lesson-022"], "estimatedMinutes": 40, "skills": ["functions", "return-values"],
 "starter": {"code": "function addTax(amount) {\n  return amount * 1.2;\n}\nconst withTax = addTax(50);\nconsole.log(withTax + 5);\n", "note": "return sends a value back to the place the function was called. The call addTax(50) becomes 60."},
 "beginner": [
  "`return value;` sends a value back to the caller. The call expression, such as `addTax(50)`, is replaced by that value, so you can store it, print it or use it in a calculation.",
  "`return` also stops the function. Lines after a `return` in the same path never run.",
  "A function without `return` (or with `return;` alone) gives back `undefined`.",
  "Printing and returning are different. `console.log` shows a value to a person; `return` gives a value to the program. Reusable calculation functions should return, and let the caller decide whether to print."
 ],
 "professional": [
  "Pure functions return a result based only on their inputs and have no side effects. They are easy to test, cache and reason about; push printing and DOM updates to the edges of the program.",
  "Early returns (guard clauses) handle invalid input first and keep the main path unindented: `if (!items.length) return 0;`.",
  "Return one consistent type. A function that sometimes returns a number and sometimes a string forces every caller to check. Return an object for multiple values: `return { subtotal, tax, total };`.",
  "Automatic semicolon insertion means `return` followed by a line break returns undefined. Keep the returned expression on the same line as return, or wrap it in parentheses that start on that line."
 ],
 "definitions": [
  {"term": "Return value", "definition": "The value a function sends back to its caller."},
  {"term": "return statement", "definition": "Ends the function and gives back a value."},
  {"term": "Side effect", "definition": "A change outside the function, such as printing or modifying a global."},
  {"term": "Pure function", "definition": "A function whose result depends only on its inputs and that has no side effects."},
  {"term": "Early return", "definition": "Returning at the start of a function when input is invalid or a simple case applies."}
 ],
 "visual": {"object": "object-015", "title": "Function call stack and return-value tracer", "caption": "Watch each call push a frame, and each return replace the call with its value."},
 "examples": [
  EX("return-and-use", "Use the returned value", "The call becomes its return value.", """
    function subtotal(qty, price) {
      return qty * price;
    }
    const a = subtotal(2, 6);
    const b = subtotal(1, 9);
    console.log(a, b, a + b);
   """, ["12 9 21"], ["Printing inside the function, then getting undefined when using the call in a sum."], "Add a third line and a grand total.", ["return"], "return values", "checkout"),
  EX("print-vs-return", "Printing is not returning", "A function that only logs gives back undefined.", """
    function logDouble(n) {
      console.log(n * 2);
    }
    function double(n) {
      return n * 2;
    }
    const x = logDouble(4);
    const y = double(4);
    console.log(x, y);
   """, ["8", "undefined 8"], ["Expecting x to be 8 because 8 was printed."], "Use double(double(3)) and predict the result.", ["return", "side effect"], "print vs return", "calculator", difficulty="intermediate"),
  EX("early-return", "Early return", "return stops the function, so later lines do not run.", """
    function shippingFor(total) {
      if (total >= 50) return 0;
      if (total >= 20) return 4.99;
      return 9.99;
    }
    console.log(shippingFor(75), shippingFor(30), shippingFor(10));
   """, ["0 4.99 9.99"], ["Adding else after each return, which is unnecessary."], "Add a rule: totals of 0 return 0.", ["early return"], "guard clauses", "shipping", difficulty="intermediate"),
  EX("return-object", "Returning several values", "An object groups related results into one return value.", """
    function orderSummary(subtotal, taxRate) {
      const tax = subtotal * taxRate;
      return { subtotal, tax, total: subtotal + tax };
    }
    const s = orderSummary(40, 0.05);
    console.log(s.subtotal, s.tax, s.total);
   """, ["40 2 42"], ["Writing two return statements and expecting both values."], "Add a shipping property to the returned object.", ["objects", "return"], "returning objects", "invoice", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "return-not-log", "title": "Return, do not log", "objective": "Change a printing function into a returning one.",
   "starter": """
    function areaOf(width, height) {
      console.log(width * height);
    }
    const total = areaOf(3, 4) + areaOf(2, 5);
    console.log("Total area:", total);
   """,
   "prediction": {"question": "What does the last line print?", "options": ["Total area: 22", "Total area: NaN", "Total area: undefined", "An error"], "answer": 1, "explanation": "areaOf returns undefined, and undefined + undefined is NaN."},
   "instructions": ["Predict, then run.", "Make areaOf return the area instead of printing it.", "Only `Total area: 22` should print.", "Press **Run Tests**."],
   "sampleInput": "3×4 and 2×5", "expectedOutput": "Total area: 22",
   "hints": ["What does a function without return give back?", "Replace console.log with return.", "return width * height;"],
   "solution": """
    function areaOf(width, height) {
      return width * height;
    }
    const total = areaOf(3, 4) + areaOf(2, 5);
    console.log("Total area:", total);
   """,
   "tests": [{"name": "Prints only the total", "kind": "output", "expect": ["Total area: 22"]}, {"name": "areaOf returns", "kind": "value", "expr": "areaOf(5, 5)", "expect": 25}]},
  {"type": "B", "slug": "grade-letter", "title": "Grade letter", "objective": "Write a function with early returns.",
   "starter": """
    function gradeFor(score) {
      // TODO: return "A" for 90+, "B" for 80+, "C" for 70+, otherwise "F"
    }
    console.log(gradeFor(95), gradeFor(84), gradeFor(70), gradeFor(52));
   """,
   "instructions": ["Use `if` statements with `return` from the highest band down.", "Expected: `A B C F`.", "Press **Run Tests**."],
   "sampleInput": "95, 84, 70, 52", "expectedOutput": "A B C F",
   "hints": ["Check 90 first.", "Each band returns immediately, so no else is needed.", "if (score >= 90) return \"A\"; if (score >= 80) return \"B\"; ..."],
   "solution": """
    function gradeFor(score) {
      if (score >= 90) return "A";
      if (score >= 80) return "B";
      if (score >= 70) return "C";
      return "F";
    }
    console.log(gradeFor(95), gradeFor(84), gradeFor(70), gradeFor(52));
   """,
   "tests": [{"name": "Prints A B C F", "kind": "output", "expect": ["A B C F"]}, {"name": "Boundaries", "kind": "value", "expr": "[gradeFor(90), gradeFor(89), gradeFor(80), gradeFor(69)]", "expect": ["A", "B", "B", "F"]}]},
  {"type": "C", "slug": "invoice-summary", "title": "Invoice summary", "objective": "Return an object from a pure function and print it outside.",
   "starter": """
    const lines = [
      { qty: 2, price: 15 },
      { qty: 1, price: 30 },
      { qty: 4, price: 2.5 }
    ];
   """,
   "instructions": ["Write a pure function `summarise(lines, taxRate)` that returns `{ subtotal, tax, total }` and does not print.", "Call it with taxRate 0.1 and print `Subtotal 70.00, tax 7.00, total 77.00` outside the function.", "Press **Run Tests**."],
   "sampleInput": "three lines, 10% tax", "expectedOutput": "Subtotal 70.00, tax 7.00, total 77.00",
   "hints": ["Loop over lines inside the function to build subtotal.", "tax = subtotal * taxRate; total = subtotal + tax.", "return { subtotal, tax, total }; then use toFixed(2) when printing."],
   "solution": """
    const lines = [
      { qty: 2, price: 15 },
      { qty: 1, price: 30 },
      { qty: 4, price: 2.5 }
    ];
    function summarise(lines, taxRate) {
      let subtotal = 0;
      for (const line of lines) subtotal += line.qty * line.price;
      const tax = subtotal * taxRate;
      return { subtotal, tax, total: subtotal + tax };
    }
    const s = summarise(lines, 0.1);
    console.log(`Subtotal ${s.subtotal.toFixed(2)}, tax ${s.tax.toFixed(2)}, total ${s.total.toFixed(2)}`);
   """,
   "tests": [{"name": "Prints the summary", "kind": "output", "expect": ["Subtotal 70.00, tax 7.00, total 77.00"]}, {"name": "Returns the totals", "kind": "value", "expr": "summarise([{ qty: 1, price: 10 }], 0.5).total", "expect": 15}, {"name": "No console.log inside summarise", "kind": "check", "code": r"const m = __jspa.source.match(/function summarise[\s\S]*?\n\}/); return !!m && !/console\.log/.test(m[0])", "expectText": "summarise does not print"}]}
 ],
 "prediction": {"code": "function f(n) {\n  if (n > 5) return \"big\";\n  console.log(\"checking\");\n  return \"small\";\n}\nconsole.log(f(9));\nconsole.log(f(2));\n", "question": "What lines are printed?", "options": ["big, checking, small", "checking, big, checking, small", "big, small", "big, checking"], "answer": 0, "explanation": "f(9) returns early without logging; f(2) logs checking and returns small."},
 "debugging": "debug-023",
 "scenario": {"title": "Reusable price logic", "text": "The same total function feeds the cart page, the receipt and the analytics report. Because it returns a number instead of printing, each part of the app can use the value its own way.", "code": "function cartTotal(prices) {\n  let t = 0;\n  for (const p of prices) t += p;\n  return t;\n}\nconsole.log(`Pay $${cartTotal([3, 4])}`);\n"},
 "quiz": [
  Q("q-023-1", "Predict the output", "What is printed?", ["5", "undefined", "NaN", "An error"], 1, ["The function returns nothing.", "Correct.", "Nothing is added.", "It runs fine."], 'function f() { 2 + 3; }\nconsole.log(f());'),
  Q("q-023-2", "Concept", "What happens to code after return in the same path?", ["It runs last", "It never runs", "It runs first", "It causes an error"], 1, ["return stops the function.", "Correct.", "No.", "It is just unreachable."]),
  Q("q-023-3", "Predict the output", "What is printed?", ["8", "16", "4", "undefined"], 1, ["double is applied twice.", "Correct: double(8).", "That is the input.", "Both calls return."], 'const double = function (n) { return n * 2; };\nconsole.log(double(double(4)));'),
  Q("q-023-4", "Identify the bug", "Why does this return undefined?", ["return cannot return numbers", "A line break after return", "total is not defined", "The function is not called"], 1, ["It can.", "Correct: automatic semicolon insertion ends the return.", "It is defined.", "It is called."], 'function total() {\n  return\n    10 + 5;\n}'),
  Q("q-023-5", "Concept", "Which is a pure function?", ["One that prints a receipt", "One that returns a + b and changes nothing else", "One that edits a global", "One that reads the clock"], 1, ["Printing is a side effect.", "Correct.", "That is a side effect.", "Its output changes over time."]),
  Q("q-023-6", "Compare two solutions", "A tax function will be used by several pages. What should it do?", ["Print the tax", "Return the tax", "Store it in a global", "Show an alert"], 1, ["Callers cannot use a printed value.", "Correct.", "Hidden coupling.", "Not reusable."])
 ],
 "summary": ["return gives a value back to the caller and ends the function.", "No return means undefined.", "Print for people; return for programs.", "Return objects for several values and use early returns for simple cases."],
 "relatedProject": "project-01", "next": "lesson-024",
 "prompts": [
  P("Concept explanation", "Return values", "I know parameters.", "Explain return versus console.log with a checkout example.", "Beginner level.", "I can say when to return.", "Give me three functions to convert."),
  P("Code prediction", "Return drill", "I understand return.", "Give me six programs with early returns and missing returns and ask what is printed.", "Wait for answers.", "Each has one answer.", "Explain with the call stack."),
  P("Debugging", "NaN totals", "My total is NaN when I add two function results.", "Help me find why with questions.", "No direct answer.", "I fix it myself.", "Suggest a quick check of the return value."),
  P("Exercise generation", "Pure functions", "I finished the invoice summary.", "Create three pure-function exercises with exact tests.", "Fictional data.", "Each returns a value or object.", "Include expected outputs."),
  P("Code review", "Side effects", "My calculation functions print and update globals.", "Show me how to make them pure.", "Keep behaviour identical.", "Printing happens in one place.", "Explain the benefits.")
 ]
}
D23 = {"id": "debug-023", "slug": "total-is-nan", "lesson": "lesson-023", "level": 1, "category": "Logic error", "title": "The checkout total is NaN",
 "problem": "The checkout prints the subtotal correctly, then shows `Pay: $NaN`.",
 "reproduce": ["Press **Run Code**.", "Log what subtotal() gives back.", "Check the function for return."],
 "expected": "Pay: $25", "actual": "Pay: $NaN",
 "broken": """
  function subtotal(prices) {
    let sum = 0;
    for (const p of prices) sum += p;
    console.log("Subtotal:", sum);
  }
  const SHIPPING = 5;
  const pay = subtotal([12, 8]) + SHIPPING;
  console.log(`Pay: $${pay}`);
 """,
 "fixed": """
  function subtotal(prices) {
    let sum = 0;
    for (const p of prices) sum += p;
    console.log("Subtotal:", sum);
    return sum;
  }
  const SHIPPING = 5;
  const pay = subtotal([12, 8]) + SHIPPING;
  console.log(`Pay: $${pay}`);
 """,
 "hints": ["The subtotal line is right. What does the function give back?", "Without return the call is undefined, and undefined + 5 is NaN.", "Add return sum; at the end of subtotal."],
 "tests": [{"name": "Prints both lines", "kind": "output", "expect": ["Subtotal: 20", "Pay: $25"]}, {"name": "pay is 25", "kind": "value", "expr": "pay", "expect": 25}],
 "rootCause": "The function printed its result but did not return it, so the caller received undefined.",
 "prevention": ["Calculation functions should return their result.", "Test the return value, not the console.", "Treat NaN as a sign of a missing or undefined value."]}

# ------------------------------------------------------------------ Lesson 24
L24 = {
 "number": 24,
 "openingQuestion": "Modern code is full of lines like `prices.map(p => p * 1.2)`. What is that arrow, and when is it the right tool?",
 "objective": "Write arrow functions with block and concise bodies, return object literals correctly, pass arrow functions as callbacks, and know when a regular function is better.",
 "prerequisites": ["lesson-021", "lesson-023"], "estimatedMinutes": 40, "skills": ["functions", "arrow-functions"],
 "starter": {"code": "const addTax = (amount) => amount * 1.2;\nconst greet = name => `Hi, ${name}`;\nconsole.log(addTax(10));\nconsole.log(greet(\"Ada\"));\n", "note": "An arrow function with no braces returns its expression automatically."},
 "beginner": [
  "An **arrow function** is a shorter way to write a function expression: `const square = (n) => n * n;`.",
  "With a **concise body** (no braces) the expression after `=>` is returned automatically. With a **block body** (`=> { ... }`) you must write `return` yourself.",
  "Brackets around a single parameter are optional (`n => n * 2`). With zero or several parameters they are required: `() => 42`, `(a, b) => a + b`.",
  "Arrow functions shine as short **callbacks**, functions you pass to other functions: `[1, 2, 3].map(n => n * 10)`."
 ],
 "professional": [
  "Arrow functions do not have their own `this`, `arguments`, `super` or `new.target`; they use the surrounding ones. This makes them ideal inside methods for callbacks, and wrong as object methods that need `this`.",
  "Arrow functions cannot be used as constructors (`new` throws) and are not hoisted, because they are expressions.",
  "To return an object literal from a concise body, wrap it in parentheses: `id => ({ id })`. Without them the braces are read as a block.",
  "Prefer concise bodies for one-expression transformations and named functions (declarations or named consts) for anything that needs several steps or clear stack traces."
 ],
 "definitions": [
  {"term": "Arrow function", "definition": "A compact function expression written with =>."},
  {"term": "Concise body", "definition": "An arrow function body without braces; its expression is returned."},
  {"term": "Block body", "definition": "An arrow function body in braces; it needs an explicit return."},
  {"term": "Callback", "definition": "A function passed to another function to be called later."},
  {"term": "Lexical this", "definition": "Arrow functions use the this of the code around them."}
 ],
 "visual": {"object": "object-014", "title": "Argument and parameter explorer", "caption": "Compare a regular function and its arrow form with the same arguments."},
 "examples": [
  EX("three-forms", "Three ways to write one function", "Declaration, expression and arrow give the same result.", """
    function areaA(w, h) {
      return w * h;
    }
    const areaB = function (w, h) {
      return w * h;
    };
    const areaC = (w, h) => w * h;
    console.log(areaA(2, 3), areaB(2, 3), areaC(2, 3));
   """, ["6 6 6"], ["Forgetting brackets around two parameters: w, h => w * h."], "Write a fourth version with a block body.", ["arrow function"], "arrow functions", "geometry"),
  EX("block-needs-return", "Block bodies need return", "Braces turn off the automatic return.", """
    const withBraces = (n) => {
      n * 2;
    };
    const concise = (n) => n * 2;
    console.log(withBraces(5), concise(5));
   """, ["undefined 10"], ["Adding braces to an arrow and forgetting return."], "Fix withBraces by adding return.", ["concise body", "block body"], "implicit return", "calculator", difficulty="intermediate"),
  EX("callbacks", "Arrows as callbacks", "Short arrows are passed straight into array methods.", """
    const prices = [10, 25, 4];
    const withTax = prices.map((p) => p * 1.1);
    const big = prices.filter((p) => p > 5);
    console.log(withTax.map((p) => p.toFixed(2)).join(", "));
    console.log(big.length);
   """, ["11.00, 27.50, 4.40", "2"], ["Writing p > 5 in map, which gives true/false instead of filtering."], "Use map to make labels like \"$10\".", ["callbacks", "map", "filter"], "callbacks", "price list", difficulty="intermediate"),
  EX("return-object", "Returning an object", "Wrap an object literal in parentheses after =>.", """
    const makeItem = (name, qty) => ({ name, qty });
    const item = makeItem("Pen", 3);
    console.log(item.name, item.qty);
   """, ["Pen 3"], ["Writing => { name, qty }, which is a block and returns undefined."], "Add a price property with a default of 1.", ["object literal"], "returning objects", "inventory", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "missing-return", "title": "Find the missing return", "objective": "Fix an arrow function with a block body.",
   "starter": """
    const discounted = (price) => {
      price * 0.8;
    };
    console.log(discounted(50));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["40", "undefined", "50", "An error"], "answer": 1, "explanation": "A block body needs return; without it the function returns undefined."},
   "instructions": ["Predict, then run.", "Make the function return the discounted price (40). Use either a concise body or return.", "Press **Run Tests**."],
   "sampleInput": "50", "expectedOutput": "40",
   "hints": ["Braces turn off automatic return.", "Either add return or remove the braces.", "const discounted = (price) => price * 0.8;"],
   "solution": """
    const discounted = (price) => price * 0.8;
    console.log(discounted(50));
   """,
   "tests": [{"name": "Prints 40", "kind": "output", "expect": ["40"]}, {"name": "Returns a value", "kind": "value", "expr": "discounted(100)", "expect": 80}]},
  {"type": "B", "slug": "convert-to-arrows", "title": "Convert to arrow functions", "objective": "Rewrite function expressions as concise arrows.",
   "starter": """
    const toCents = function (dollars) {
      return Math.round(dollars * 100);
    };
    const formatCents = function (cents) {
      return "$" + (cents / 100).toFixed(2);
    };
    console.log(formatCents(toCents(12.5)));
   """,
   "instructions": ["Rewrite both functions as arrow functions with concise bodies.", "The output must still be `$12.50`.", "Press **Run Tests**."],
   "sampleInput": "12.5", "expectedOutput": "$12.50",
   "hints": ["Remove the word function and add => after the parameters.", "A concise body has no braces and no return.", "const toCents = (dollars) => Math.round(dollars * 100);"],
   "solution": """
    const toCents = (dollars) => Math.round(dollars * 100);
    const formatCents = (cents) => "$" + (cents / 100).toFixed(2);
    console.log(formatCents(toCents(12.5)));
   """,
   "tests": [{"name": "Prints $12.50", "kind": "output", "expect": ["$12.50"]}, {"name": "No function keyword", "kind": "check", "code": r"return !/\bfunction\b/.test(__jspa.source) && (__jspa.source.match(/=>/g) || []).length >= 2", "expectText": "two arrow functions and no function keyword"}]},
  {"type": "C", "slug": "label-maker", "title": "Product label maker", "objective": "Combine arrow functions and callbacks.",
   "starter": """
    const products = [
      { name: "Tea", price: 3.5 },
      { name: "Coffee", price: 4 },
      { name: "Juice", price: 2.75 }
    ];
   """,
   "instructions": ["Write an arrow function `toLabel` that takes a product and returns `\"Tea: $3.50\"`.", "Use `products.map(toLabel)` and print the labels joined with ` | `.", "Expected: `Tea: $3.50 | Coffee: $4.00 | Juice: $2.75`.", "Press **Run Tests**."],
   "sampleInput": "three products", "expectedOutput": "Tea: $3.50 | Coffee: $4.00 | Juice: $2.75",
   "hints": ["toLabel receives one product object.", "Use a template literal with product.price.toFixed(2).", "const toLabel = (p) => `${p.name}: $${p.price.toFixed(2)}`;"],
   "solution": """
    const products = [
      { name: "Tea", price: 3.5 },
      { name: "Coffee", price: 4 },
      { name: "Juice", price: 2.75 }
    ];
    const toLabel = (p) => `${p.name}: $${p.price.toFixed(2)}`;
    console.log(products.map(toLabel).join(" | "));
   """,
   "tests": [{"name": "Prints the labels", "kind": "output", "expect": ["Tea: $3.50 | Coffee: $4.00 | Juice: $2.75"]}, {"name": "toLabel works alone", "kind": "value", "expr": "toLabel({ name: \"Cake\", price: 5 })", "expect": "Cake: $5.00"}, {"name": "Uses map", "kind": "check", "code": r"return /\.map\(\s*toLabel\s*\)/.test(__jspa.source)", "expectText": "products.map(toLabel)"}]}
 ],
 "prediction": {"code": "const a = () => 1;\nconst b = () => { 1; };\nconst c = () => ({ v: 1 });\nconsole.log(a(), b(), c().v);\n", "question": "What is printed?", "options": ["1 undefined 1", "1 1 1", "1 undefined undefined", "An error"], "answer": 0, "explanation": "a returns 1, b's block has no return, c returns an object whose v is 1."},
 "debugging": "debug-024",
 "scenario": {"title": "Formatting a price list", "text": "A menu screen turns raw prices into labels. Short arrow callbacks keep the transformation on one readable line.", "code": "const prices = [2, 3.5];\nconsole.log(prices.map(p => `$${p.toFixed(2)}`).join(\" \"));\n"},
 "quiz": [
  Q("q-024-1", "Predict the output", "What is printed?", ["9", "undefined", "An error", "3"], 0, ["Correct: concise bodies return.", "The body has no braces.", "Valid syntax.", "It squares."], 'const sq = n => n * n;\nconsole.log(sq(3));'),
  Q("q-024-2", "Predict the output", "What is printed?", ["9", "undefined"], 1, ["Braces need return.", "Correct."], 'const sq = n => { n * n; };\nconsole.log(sq(3));'),
  Q("q-024-3", "Concept", "When are brackets around arrow parameters required?", ["Always", "With zero or two or more parameters", "Never", "Only with strings"], 1, ["One parameter can skip them.", "Correct.", "Sometimes they are required.", "Types do not matter."]),
  Q("q-024-4", "Identify the bug", "Why does make() return undefined?", ["Arrows cannot return objects", "The braces are read as a block", "id is not defined", "It should use function"], 1, ["They can, with parentheses.", "Correct: write => ({ id }).", "It is a parameter.", "Not required."], 'const make = (id) => { id };\nconsole.log(make(1));'),
  Q("q-024-5", "Concept", "What is a callback?", ["A function that calls itself", "A function passed to another function", "A loop", "A return value"], 1, ["That is recursion.", "Correct.", "No.", "No."]),
  Q("q-024-6", "Compare two solutions", "An object method uses this.name. Which form fits?", ["An arrow function", "A regular method", "Either", "Neither"], 1, ["Arrows do not get their own this.", "Correct.", "They behave differently.", "A method works."])
 ],
 "summary": ["Arrows are compact function expressions.", "Concise bodies return automatically; block bodies need return.", "Wrap returned object literals in parentheses.", "Use arrows for short callbacks, regular functions for methods that need this."],
 "relatedProject": "project-01", "next": "lesson-025",
 "prompts": [
  P("Concept explanation", "Arrow functions", "I know function expressions.", "Explain arrow syntax, concise and block bodies with five examples.", "Beginner level.", "I can convert a function to an arrow.", "Give me four to convert."),
  P("Code prediction", "Arrow drill", "I know arrow functions.", "Give me six arrows, some returning undefined by mistake, and ask what each returns.", "Wait for answers.", "Include an object return.", "Explain any I miss."),
  P("Debugging", "Undefined from an arrow", "My arrow function returns undefined.", "Help me find why with questions.", "No direct answer.", "I fix it myself.", "List the two common causes."),
  P("Exercise generation", "Callbacks", "I finished the label maker.", "Create three exercises using arrow callbacks with map and filter.", "Fictional data, exact output.", "Each needs a named arrow function.", "Include expected outputs."),
  P("Code review", "Arrow style", "My code mixes arrows and declarations randomly.", "Suggest a consistent style and explain it.", "Keep behaviour identical.", "Each choice has a reason.", "Give me a short style guide.")
 ]
}
D24 = {"id": "debug-024", "slug": "items-become-undefined", "lesson": "lesson-024", "level": 1, "category": "Syntax trap", "title": "New cart items are undefined",
 "problem": "A helper that creates cart items returns undefined, so the cart shows `Item: undefined`.",
 "reproduce": ["Press **Run Code**.", "Log the value returned by createItem.", "Look closely at the braces after =>."],
 "expected": "Item: Mug", "actual": "Item: undefined",
 "broken": """
  const createItem = (name) => { name: name };
  const item = createItem("Mug");
  console.log(`Item: ${item?.name}`);
 """,
 "fixed": """
  const createItem = (name) => ({ name: name });
  const item = createItem("Mug");
  console.log(`Item: ${item?.name}`);
 """,
 "hints": ["After =>, does { start an object or a block?", "JavaScript reads the braces as a block where name: is a label, so nothing is returned.", "Wrap the object in parentheses: => ({ ... })."],
 "tests": [{"name": "Prints Item: Mug", "kind": "output", "expect": ["Item: Mug"]}, {"name": "item is an object", "kind": "value", "expr": "typeof item", "expect": "object"}],
 "rootCause": "Braces directly after => start a block body, not an object literal. The block had no return, so the function returned undefined.",
 "prevention": ["Always wrap returned object literals: => ({ ... }).", "Check return values in tests.", "Let a linter flag labels inside arrow blocks."]}

# ------------------------------------------------------------------ Lesson 25
L25 = {
 "number": 25,
 "openingQuestion": "A tip calculator needs to read inputs, validate them, calculate, round and format. Should that be one long block of code or several small functions?",
 "objective": "Break a problem into small single-purpose functions, compose them so one function's output feeds the next, test each function, and assemble a small application.",
 "prerequisites": ["lesson-022", "lesson-023", "lesson-024"], "estimatedMinutes": 55, "skills": ["functions", "decomposition", "application-design"],
 "starter": {"code": "const toNumber = (text) => Number(text);\nconst tipFor = (bill, percent) => bill * percent / 100;\nconst money = (n) => `$${n.toFixed(2)}`;\n\nconst bill = toNumber(\"48\");\nconsole.log(money(tipFor(bill, 15)));\n", "note": "Three tiny functions, each with one job, combine into a complete calculation."},
 "beginner": [
  "**Decomposition** means splitting a problem into small steps and giving each step its own function: parse input, validate, calculate, format, display.",
  "Small functions are easier to name, test and reuse. If a function's description needs the word \"and\", consider splitting it.",
  "**Composition** means feeding one function's return value into the next: `money(tipFor(toNumber(text), 15))`. Store intermediate results in well-named variables when a chain gets long.",
  "Test each function on its own with a few inputs before connecting them. When the full program misbehaves, you can then trust the pieces and look at how they are joined."
 ],
 "professional": [
  "Separate pure core logic (calculations, validation) from the shell that touches the outside world (DOM, console, storage). The core can be unit tested without a browser.",
  "Return result objects such as `{ ok: false, error: \"...\" }` from validation so callers can decide how to display problems instead of throwing for expected user errors.",
  "Keep constants such as tax rates in one configuration object passed to functions rather than read from globals; this makes testing different configurations trivial.",
  "A `pipe` helper (`const pipe = (...fns) => (x) => fns.reduce((v, f) => f(v), x)`) composes functions left to right; use it when a chain of single-argument transformations becomes common."
 ],
 "definitions": [
  {"term": "Decomposition", "definition": "Breaking a problem into smaller parts, each solved by its own function."},
  {"term": "Composition", "definition": "Combining functions so the output of one becomes the input of the next."},
  {"term": "Single responsibility", "definition": "A function should have one clear job."},
  {"term": "Helper function", "definition": "A small function that supports a larger task."},
  {"term": "Unit test", "definition": "A check that one function returns the expected value for a given input."}
 ],
 "visual": {"object": "object-015", "title": "Function call stack and return-value tracer", "caption": "Trace a composed calculation and see each helper return its value to the next."},
 "examples": [
  EX("pipeline", "A small pipeline", "Each helper does one job; the main function connects them.", """
    const parseAmount = (text) => Number(text.trim());
    const addTip = (bill, percent) => bill + bill * percent / 100;
    const formatMoney = (n) => `$${n.toFixed(2)}`;
    function checkout(text, percent) {
      const bill = parseAmount(text);
      const total = addTip(bill, percent);
      return formatMoney(total);
    }
    console.log(checkout(" 40 ", 20));
   """, ["$48.00"], ["Doing parsing, maths and formatting in one long line that is hard to test."], "Add a helper that rounds up to the next dollar.", ["decomposition", "composition"], "function composition", "tip calculator"),
  EX("validate", "Validation returns a result", "A validator returns an object instead of printing.", """
    function validateBill(value) {
      if (Number.isNaN(value)) return { ok: false, error: "Enter a number" };
      if (value <= 0) return { ok: false, error: "Bill must be above 0" };
      return { ok: true, value };
    }
    console.log(validateBill(25).ok);
    console.log(validateBill(-3).error);
    console.log(validateBill(NaN).error);
   """, ["true", "Bill must be above 0", "Enter a number"], ["Printing errors inside the validator so callers cannot reuse the message."], "Add a rule for bills above 10000.", ["validation", "result objects"], "validation", "form handling", difficulty="intermediate"),
  EX("unit-tests", "Testing each piece", "A tiny check function tests helpers one by one.", """
    const splitBill = (total, people) => Math.ceil((total / people) * 100) / 100;
    function check(label, actual, expected) {
      console.log(actual === expected ? "PASS" : "FAIL", label);
    }
    check("even split", splitBill(30, 3), 10);
    check("rounds up", splitBill(10, 3), 3.34);
    check("one person", splitBill(12.5, 1), 12.5);
   """, ["PASS even split", "PASS rounds up", "PASS one person"], ["Testing only through the final output, so a failure could come from any step."], "Add a test for 0 people and decide what should happen.", ["unit test"], "testing", "bill splitter", difficulty="intermediate"),
  EX("config", "Configuration as a parameter", "Passing settings in makes functions reusable for other shops.", """
    const config = { taxRate: 0.08, currency: "$" };
    const withTax = (amount, cfg) => amount * (1 + cfg.taxRate);
    const show = (amount, cfg) => `${cfg.currency}${amount.toFixed(2)}`;
    console.log(show(withTax(50, config), config));
    console.log(show(withTax(50, { taxRate: 0.2, currency: "€" }), { currency: "€" }));
   """, ["$54.00", "€60.00"], ["Reading a global TAX constant inside every function."], "Add a rounding setting to the config.", ["configuration"], "configuration", "multi-store app", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-pipeline", "title": "Fix the pipeline order", "objective": "Compose functions in the right order.",
   "starter": """
    const parse = (text) => Number(text);
    const double = (n) => n * 2;
    const format = (n) => `$${n.toFixed(2)}`;
    console.log(double(format(parse("7.5"))));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["$15.00", "NaN", "An error", "$7.50"], "answer": 1, "explanation": "format runs before double, so double receives the string \"$7.50\" and * 2 gives NaN."},
   "instructions": ["Predict, then run.", "Reorder the calls so the program prints `$15.00`.", "Press **Run Tests**."],
   "sampleInput": "\"7.5\"", "expectedOutput": "$15.00",
   "hints": ["The innermost call runs first.", "Formatting should be the last step.", "format(double(parse(\"7.5\")))"],
   "solution": """
    const parse = (text) => Number(text);
    const double = (n) => n * 2;
    const format = (n) => `$${n.toFixed(2)}`;
    console.log(format(double(parse("7.5"))));
   """,
   "tests": [{"name": "Prints $15.00", "kind": "output", "expect": ["$15.00"]}]},
  {"type": "B", "slug": "split-the-bill", "title": "Split the bill", "objective": "Write and connect two helpers.",
   "starter": """
    // TODO: tipAmount(bill, percent) returns the tip
    // TODO: perPerson(bill, percent, people) uses tipAmount and returns each share
    console.log(perPerson(60, 15, 3).toFixed(2));
   """,
   "instructions": ["Write `tipAmount(bill, percent)` returning bill × percent / 100.", "Write `perPerson(bill, percent, people)` that calls tipAmount and returns (bill + tip) / people.", "Expected: `23.00`.", "Press **Run Tests**."],
   "sampleInput": "bill 60, 15%, 3 people", "expectedOutput": "23.00",
   "hints": ["tipAmount(60, 15) is 9.", "perPerson adds the tip to the bill and divides.", "const perPerson = (bill, percent, people) => (bill + tipAmount(bill, percent)) / people;"],
   "solution": """
    const tipAmount = (bill, percent) => bill * percent / 100;
    const perPerson = (bill, percent, people) => (bill + tipAmount(bill, percent)) / people;
    console.log(perPerson(60, 15, 3).toFixed(2));
   """,
   "tests": [{"name": "Prints 23.00", "kind": "output", "expect": ["23.00"]}, {"name": "tipAmount works", "kind": "value", "expr": "tipAmount(100, 20)", "expect": 20}, {"name": "perPerson uses tipAmount", "kind": "check", "code": r"const i = __jspa.source.indexOf('perPerson'); return /tipAmount\s*\(/.test(__jspa.source.slice(i))", "expectText": "perPerson calls tipAmount"}]},
  {"type": "C", "slug": "mini-tip-app", "title": "Mini tip calculator", "objective": "Assemble an application from validated, tested functions.",
   "starter": """
    const inputs = [
      { bill: "84", percent: "18", people: "4" },
      { bill: "abc", percent: "15", people: "2" },
      { bill: "50", percent: "20", people: "0" }
    ];
   """,
   "instructions": ["Write `parseInputs(raw)` returning numbers for bill, percent and people.", "Write `validate(values)` returning `{ ok: true }` or `{ ok: false, error }` with errors `Bill must be a number` and `People must be at least 1`.", "Write `calculate(values)` returning `{ tip, total, each }` and `formatResult(result)` returning `Tip $15.12, total $99.12, each $24.78`.", "Loop over `inputs` and print either the formatted result or `Error: <message>`.", "Press **Run Tests**."],
   "sampleInput": "three sets of inputs", "expectedOutput": "Tip $15.12, total $99.12, each $24.78\nError: Bill must be a number\nError: People must be at least 1",
   "hints": ["Keep each function to one job and return values; only the loop prints.", "Use Number.isNaN(values.bill) and values.people < 1 in validate.", "tip = bill * percent / 100; total = bill + tip; each = total / people; format each with toFixed(2)."],
   "solution": """
    const inputs = [
      { bill: "84", percent: "18", people: "4" },
      { bill: "abc", percent: "15", people: "2" },
      { bill: "50", percent: "20", people: "0" }
    ];
    const parseInputs = (raw) => ({ bill: Number(raw.bill), percent: Number(raw.percent), people: Number(raw.people) });
    function validate(values) {
      if (Number.isNaN(values.bill)) return { ok: false, error: "Bill must be a number" };
      if (values.people < 1) return { ok: false, error: "People must be at least 1" };
      return { ok: true };
    }
    function calculate(values) {
      const tip = values.bill * values.percent / 100;
      const total = values.bill + tip;
      return { tip, total, each: total / values.people };
    }
    const formatResult = (r) => `Tip $${r.tip.toFixed(2)}, total $${r.total.toFixed(2)}, each $${r.each.toFixed(2)}`;
    for (const raw of inputs) {
      const values = parseInputs(raw);
      const check = validate(values);
      console.log(check.ok ? formatResult(calculate(values)) : `Error: ${check.error}`);
    }
   """,
   "tests": [{"name": "Prints all three results", "kind": "output", "expect": ["Tip $15.12, total $99.12, each $24.78", "Error: Bill must be a number", "Error: People must be at least 1"]}, {"name": "calculate is pure and correct", "kind": "value", "expr": "calculate({ bill: 100, percent: 10, people: 2 }).each", "expect": 55}, {"name": "validate rejects zero people", "kind": "value", "expr": "validate({ bill: 10, percent: 10, people: 0 }).ok", "expect": False}, {"name": "Four helper functions", "kind": "check", "code": r"return ['parseInputs', 'validate', 'calculate', 'formatResult'].every((n) => new RegExp('(function\\s+' + n + '|const\\s+' + n + '\\s*=)').test(__jspa.source))", "expectText": "parseInputs, validate, calculate and formatResult"}]}
 ],
 "prediction": {"code": "const inc = (n) => n + 1;\nconst dbl = (n) => n * 2;\nconsole.log(dbl(inc(3)), inc(dbl(3)));\n", "question": "What is printed?", "options": ["8 7", "7 8", "8 8", "7 7"], "answer": 0, "explanation": "dbl(inc(3)) is dbl(4) = 8; inc(dbl(3)) is inc(6) = 7. Order matters."},
 "debugging": "debug-025",
 "scenario": {"title": "From script to application", "text": "The Interactive Tip Calculator project uses exactly this structure: parse the form, validate, calculate, format and render. Each function is tested separately, so the interface code stays small.", "code": "const calc = (bill, pct) => ({ tip: bill * pct / 100 });\nconst fmt = (r) => `Tip $${r.tip.toFixed(2)}`;\nconsole.log(fmt(calc(40, 15)));\n"},
 "quiz": [
  Q("q-025-1", "Predict the output", "What is printed?", ["11", "12", "10", "22"], 0, ["Correct: half(20) is 10, then add1 gives 11.", "half runs first.", "add1 runs after half.", "No doubling."], 'const half = n => n / 2;\nconst add1 = n => n + 1;\nconsole.log(add1(half(20)));'),
  Q("q-025-2", "Concept", "What is decomposition?", ["Deleting code", "Splitting a problem into smaller functions", "Running code faster", "Combining files"], 1, ["No.", "Correct.", "Not the goal.", "Not exactly."]),
  Q("q-025-3", "Identify the bug", "Why is the result NaN?", ["format returns a string that is then multiplied", "Number is wrong", "Arrow functions cannot chain", "toFixed is missing"], 0, ["Correct: format must be last.", "It works.", "They can.", "toFixed is there."], 'const format = n => "$" + n.toFixed(2);\nconst triple = n => n * 3;\nconsole.log(triple(format(2)));'),
  Q("q-025-4", "Concept", "Why test helper functions separately?", ["It is required by JavaScript", "A failure points to one small piece", "It makes code longer on purpose", "It hides bugs"], 1, ["It is a practice.", "Correct.", "Not the purpose.", "It reveals them."]),
  Q("q-025-5", "Concept", "Which function has a single responsibility?", ["readFormCalculateAndShow", "calculateTip", "doEverything", "handleAllTheThings"], 1, ["Three jobs.", "Correct.", "Too broad.", "Too broad."]),
  Q("q-025-6", "Compare two solutions", "Where should console.log live in a well-structured program?", ["Inside every helper", "At the edge, after the core functions return values", "Nowhere", "In validation only"], 1, ["Helpers become hard to reuse.", "Correct.", "Users need output.", "Only at the edge."])
 ],
 "summary": ["Decompose: one small function per step.", "Compose: pass return values from one function to the next.", "Validate with result objects; print only at the edges.", "Test each helper before connecting them."],
 "relatedProject": "project-01", "next": "lesson-026",
 "prompts": [
  P("Concept explanation", "Decomposition", "I can write functions.", "Show me how to split a tip calculator into five small functions and explain each.", "Beginner level.", "I can name the functions myself next time.", "Give me another app to decompose."),
  P("Code prediction", "Composition drill", "I know how to combine functions.", "Give me five nested function calls and ask for the result.", "Wait for answers.", "Include one where order changes the result.", "Explain inside-out evaluation."),
  P("Debugging", "Pipeline bug", "My composed functions return NaN.", "Help me test each step to find where it breaks.", "No direct answer.", "I find the step myself.", "Suggest a test for each helper."),
  P("Exercise generation", "Mini applications", "I finished the mini tip calculator.", "Create one more mini application specification that needs parse, validate, calculate and format functions.", "Fictional data, exact output.", "Include three inputs, one invalid.", "Include expected output."),
  P("Code review", "Function design", "Here is my mini application.", "Review function names, responsibilities and where printing happens.", "Do not rewrite everything.", "Each function has one job.", "List the top three improvements.")
 ]
}
D25 = {"id": "debug-025", "slug": "tip-added-twice", "lesson": "lesson-025", "level": 1, "category": "Integration error", "title": "The tip is added twice",
 "problem": "Each helper works on its own, but the combined calculator charges $60 on a $40 bill with a 25% tip.",
 "reproduce": ["Press **Run Code**.", "Test totalWithTip(40, 25) on its own.", "Check what each function expects as input."],
 "expected": "Total: $50.00", "actual": "Total: $60.00",
 "broken": """
  const tipFor = (bill, percent) => bill * percent / 100;
  const totalWithTip = (bill, percent) => bill + tipFor(bill, percent);
  function checkout(bill, percent) {
    const tip = tipFor(bill, percent);
    const total = totalWithTip(bill, percent) + tip;
    return `Total: $${total.toFixed(2)}`;
  }
  const output = checkout(40, 25);
  console.log(output);
 """,
 "fixed": """
  const tipFor = (bill, percent) => bill * percent / 100;
  const totalWithTip = (bill, percent) => bill + tipFor(bill, percent);
  function checkout(bill, percent) {
    const total = totalWithTip(bill, percent);
    return `Total: $${total.toFixed(2)}`;
  }
  const output = checkout(40, 25);
  console.log(output);
 """,
 "hints": ["totalWithTip(40, 25) is already 50.", "checkout adds the tip again on top.", "Use totalWithTip's result directly."],
 "tests": [{"name": "Prints Total: $50.00", "kind": "output", "expect": ["Total: $50.00"]}, {"name": "output is correct", "kind": "value", "expr": "output", "expect": "Total: $50.00"}],
 "rootCause": "Each function was correct, but the caller did not know totalWithTip already included the tip, so the combination double-counted it.",
 "prevention": ["Name functions for exactly what they return.", "Test the composed function, not only the helpers.", "Document whether a value already includes tax or tips."]}

if __name__ == "__main__":
    for L in (L21, L22, L23, L24, L25): write_lesson(L)
    for D in (D21, D22, D23, D24, D25): write_debug(D)
    print("module 5 written")
