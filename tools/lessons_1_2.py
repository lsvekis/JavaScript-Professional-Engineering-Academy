from authoring import write_lesson, write_debug

def P(category, title, context, task, constraints, expected, testing):
    return {"category": category, "title": title, "prompt": "Context: " + context + "\nTask: " + task + "\nConstraints: " + constraints + "\nExpected behaviour: " + expected + "\nTesting: " + testing}

# ------------------------------------------------------------------ Lesson 1
L1 = {
 "number": 1,
 "openingQuestion": "When you change a quantity in an online shop and the total updates instantly, without the page reloading, what is doing that work?",
 "objective": "Explain what JavaScript is, name the places it runs (browsers, Node.js and other hosts) and run your first lines of JavaScript in a safe environment.",
 "prerequisites": ["None. A modern browser is all you need."],
 "estimatedMinutes": 35,
 "skills": ["javascript-basics", "console-output"],
 "starter": {"code": "console.log(\"Hello! JavaScript is running.\");\nconsole.log(2 + 3);\n", "note": "Press Run Code. Two lines appear in the console: the text, then the number 5."},
 "beginner": [
  "JavaScript is a programming language: a precise way to give a computer instructions. You write the instructions as text, and a program called a **JavaScript engine** reads them and carries them out, one after another.",
  "Every modern web browser contains a JavaScript engine. That is why JavaScript is the language of interactive websites: it reacts when you click, checks a form before it is sent, updates a shopping-cart total or draws a chart.",
  "JavaScript is not limited to browsers. **Node.js** runs JavaScript on servers and laptops, where it can read files and answer web requests. Level 5 of this academy uses Node.js, and those lessons come with projects you run on your own computer.",
  "When you press Run Code in a lesson, your code runs in a **sandbox**: a sealed-off area of your browser. Your code can calculate and print results, but it cannot see this page or your saved progress, so you can experiment freely."
 ],
 "professional": [
  "JavaScript is standardised as ECMAScript (ECMA-262). The language defines values, operators, functions, objects, modules and so on, but no way to show a window, read a file or make a network request. Those capabilities come from the **host environment**.",
  "A browser host adds Web APIs such as the DOM (`document`), `fetch`, timers and storage. Node.js adds modules such as `fs` and `http` instead. The language core is shared, so `2 + 3` behaves identically everywhere, while `document` only exists in a page.",
  "Engines (V8 in Chrome and Node.js, SpiderMonkey in Firefox, JavaScriptCore in Safari) parse the source text, compile it and execute it on one thread per agent, scheduling further work with an event loop.",
  "The academy runs plain-JavaScript lessons in a dedicated Web Worker created inside a sandboxed iframe with an opaque origin, and DOM lessons in a fresh sandboxed iframe. A worker has no `document`, which is why DOM examples show a separate preview."
 ],
 "definitions": [
  {"term": "JavaScript", "definition": "A programming language used to make web pages interactive and, with Node.js, to build servers and tools."},
  {"term": "JavaScript engine", "definition": "The program inside a browser or Node.js that reads JavaScript code and carries it out."},
  {"term": "Host environment", "definition": "The place JavaScript runs (a browser, Node.js, a worker). It adds extra capabilities such as `document` or file access."},
  {"term": "Node.js", "definition": "A program that runs JavaScript outside the browser, on servers and on your own computer."},
  {"term": "Console", "definition": "A text area where a program can print messages with `console.log`. Developers use it to see results and find problems."},
  {"term": "Sandbox", "definition": "An isolated area where code runs without access to the rest of the page or your data."}
 ],
 "visual": {"object": "lesson-hosts", "title": "Where does this code run?", "caption": "Sort each capability: does it belong to the JavaScript language (available everywhere), the browser host or the Node.js host?"},
 "examples": [
  {"slug": "first-output", "title": "Your first output", "explanation": "`console.log` prints whatever you put between its parentheses. Each call prints one line, in the order the lines appear.", "code": """
    // console.log prints a value to the console.
    console.log("JavaScript is running.");
    console.log("This line runs second.");
   """, "sampleInput": "None", "expectedOutput": ["JavaScript is running.", "This line runs second."], "mistakes": ["Forgetting the quotes around text: `console.log(Hello)` looks for something called Hello and fails."], "challenge": "Add a third line that prints your own message.", "concepts": ["console.log", "output"], "difficulty": "beginner", "feature": "console", "appType": "console program"},
  {"slug": "javascript-calculates", "title": "JavaScript calculates", "explanation": "Numbers and arithmetic operators outside quotes are calculated. Multiplication happens before addition, as in ordinary maths.", "code": """
    // JavaScript works out values for you.
    console.log(25 * 3);
    console.log(100 - 37);
    console.log(7 + 8 * 2);
   """, "sampleInput": "None", "expectedOutput": ["75", "63", "23"], "mistakes": ["Expecting `7 + 8 * 2` to be 30. Multiplication is done first, so it is 7 + 16."], "challenge": "Change the last line so it prints 30 by adding parentheses.", "concepts": ["arithmetic", "operator precedence"], "difficulty": "beginner", "feature": "operators", "appType": "calculator"},
  {"slug": "same-language-everywhere", "title": "One language, many hosts", "explanation": "These lines use only the JavaScript language itself, so they behave the same in a browser, a worker and Node.js.", "code": """
    // The language core is the same everywhere.
    console.log(typeof 42);
    console.log(typeof "text");
    console.log("Math works everywhere:", Math.max(4, 9, 2));
   """, "sampleInput": "None", "expectedOutput": ["number", "string", "Math works everywhere: 9"], "mistakes": ["Assuming `document` exists everywhere. It is part of the browser host, not the language."], "challenge": "Add `console.log(Math.min(4, 9, 2));` and predict the output first.", "concepts": ["host environment", "typeof", "Math"], "difficulty": "beginner", "feature": "typeof", "appType": "console program"},
  {"slug": "javascript-changes-a-page", "title": "JavaScript changes a page", "env": "dom", "explanation": "In a browser page, JavaScript can find an element and change its text. The preview below runs this code in a sandboxed page.", "html": """
    <h2 id="title">Welcome</h2>
    <p id="status">The page has loaded.</p>
   """, "code": """
    // In a browser page, JavaScript can change what you see.
    const status = document.querySelector("#status");
    status.textContent = "JavaScript changed this sentence.";
    console.log("Updated:", status.textContent);
   """, "sampleInput": "The HTML file contains a paragraph with id status.", "expectedOutput": ["Updated: JavaScript changed this sentence."], "expectedPreview": "The paragraph under Welcome reads: JavaScript changed this sentence.", "mistakes": ["Forgetting the # in `#status`: the # means 'the element whose id is status'."], "challenge": "Change the heading too: select `#title` and give it new text.", "concepts": ["DOM preview", "textContent"], "difficulty": "beginner", "feature": "DOM", "browserApi": "document.querySelector", "appType": "web page"}
 ],
 "exercises": [
  {"type": "A", "slug": "change-the-message", "title": "Change the message", "objective": "Edit working code and see your change in the output.",
   "starter": """
    console.log("Hello from the starter code");
    console.log(10 + 5);
   """,
   "prediction": {"question": "What will the second line print?", "options": ["10 + 5", "15", "105", "Nothing"], "answer": 1, "explanation": "10 + 5 is outside quotes, so JavaScript calculates it and console.log receives 15."},
   "instructions": ["Answer the prediction question, then press **Run Code** to check it.", "Change the first message so it prints exactly `I am learning JavaScript`.", "Change the calculation on line 2 so it prints `144`. Use a calculation (for example a multiplication), not the number typed directly.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "I am learning JavaScript\n144",
   "hints": ["Text inside quotes is printed exactly as written. Numbers and operators outside quotes are calculated.", "Edit the words between the quotes on line 1. On line 2, replace `10 + 5` with a multiplication that equals 144.", "console.log(\"I am learning ...\");\nconsole.log(12 * ...);"],
   "solution": """
    console.log("I am learning JavaScript");
    console.log(12 * 12);
   """,
   "tests": [
    {"name": "Prints the two expected lines", "kind": "output", "expect": ["I am learning JavaScript", "144"], "explain": "Check spelling, capital letters and spaces in the message."},
    {"name": "144 is calculated, not typed", "kind": "check", "code": "return !/console\\.log\\(\\s*144\\s*\\)/.test(__jspa.source)", "expectText": "Line 2 uses a calculation", "explain": "Use a calculation such as 12 * 12 instead of typing 144."}
   ]},
  {"type": "B", "slug": "ticket-total", "title": "Complete the ticket total", "objective": "Finish a program by printing a calculated total.",
   "starter": """
    const ticketPrice = 12;
    const tickets = 4;

    // TODO: print "Total:" followed by the cost of all the tickets.
    // Use the two values above instead of typing the answer.
   """,
   "instructions": ["Read the two lines that store the price and the number of tickets.", "Below the TODO comment, print `Total:` and the cost of all tickets with one `console.log` call.", "Calculate the cost with `ticketPrice` and `tickets`.", "Press **Run Tests**."],
   "sampleInput": "ticketPrice = 12, tickets = 4", "expectedOutput": "Total: 48",
   "hints": ["console.log can print several values: separate them with commas, and it puts a space between them.", "Inside console.log, put the text \"Total:\" first, then a comma, then ticketPrice multiplied by tickets.", "console.log(\"Total:\", ticketPrice * ...);"],
   "solution": """
    const ticketPrice = 12;
    const tickets = 4;

    console.log("Total:", ticketPrice * tickets);
   """,
   "tests": [
    {"name": "Prints Total: 48", "kind": "output", "expect": ["Total: 48"]},
    {"name": "Uses ticketPrice and tickets in the calculation", "kind": "check", "code": "return (__jspa.source.match(/ticketPrice/g) || []).length >= 2 && (__jspa.source.match(/\\btickets\\b/g) || []).length >= 2", "expectText": "Both names are used again after they are declared", "explain": "Use ticketPrice * tickets so the total stays right if the values change."}
   ]},
  {"type": "C", "slug": "cafe-receipt", "title": "Print a café receipt", "objective": "Write a complete small program from a description.",
   "starter": """
    // A coffee costs 4 and a muffin costs 3.
    // Write a program that prints a three-line receipt.
   """,
   "instructions": ["Print exactly three lines: `Coffee: 4`, `Muffin: 3` and `Total: 7`.", "The total must be worked out by JavaScript with `+`, not typed as 7.", "You may store the prices in constants first if you like.", "Press **Run Tests**. Any program that produces the right output and calculates the total passes."],
   "sampleInput": "Coffee 4, muffin 3", "expectedOutput": "Coffee: 4\nMuffin: 3\nTotal: 7",
   "hints": ["You need three console.log calls, one per line of the receipt.", "Print text and a number together with a comma: console.log(\"Coffee:\", 4).", "console.log(\"Coffee:\", 4);\nconsole.log(\"Muffin:\", 3);\nconsole.log(\"Total:\", ... + ...);"],
   "solution": """
    const coffee = 4;
    const muffin = 3;
    console.log("Coffee:", coffee);
    console.log("Muffin:", muffin);
    console.log("Total:", coffee + muffin);
   """,
   "tests": [
    {"name": "Prints the three receipt lines", "kind": "output", "expect": ["Coffee: 4", "Muffin: 3", "Total: 7"]},
    {"name": "The total uses addition", "kind": "check", "code": "return /\\+/.test(__jspa.source.replace(/\\/\\/.*$/gm, ''))", "expectText": "The code contains a + calculation", "explain": "Calculate the total with + instead of typing 7."},
    {"name": "Runs without errors", "kind": "noError"}
   ]}
 ],
 "prediction": {"code": "console.log(\"A\");\nconsole.log(2 * 5);\nconsole.log(\"2 * 5\");\n", "question": "What does this program print, line by line?", "options": ["A, 10, 10", "A, 10, 2 * 5", "A, 2 * 5, 2 * 5", "Nothing: it has an error"], "answer": 1, "explanation": "Text in quotes is a string and is printed exactly. Without quotes, `2 * 5` is an expression that JavaScript calculates to 10."},
 "debugging": "debug-001",
 "scenario": {"title": "A bakery order form", "text": "A small online bakery wants its order form to show the price as customers change quantities. JavaScript in the page can recalculate the total instantly, without reloading. Later, a Node.js server could store each order. You will build exactly this kind of calculator in the Shopping Cart project, starting with plain calculations in Stage 1.", "code": "const croissant = 3;\nconst quantity = 4;\nconsole.log(\"Order total:\", croissant * quantity);\n"},
 "quiz": [
  {"id": "q-001-1", "typeLabel": "Predict the output", "question": "What does this line print?", "code": "console.log(3 + 4);", "options": ["3 + 4", "7", "34", "undefined"], "answer": 1, "explanations": ["Without quotes, 3 + 4 is calculated, not printed as text.", "Correct: the expression is evaluated to 7 before console.log prints it.", "34 would need strings: \"3\" + \"4\".", "console.log prints the value it receives; here that is 7."]},
  {"id": "q-001-2", "typeLabel": "Concept", "question": "Which part of a browser reads and carries out JavaScript instructions?", "options": ["The JavaScript engine", "The HTML parser", "The operating system's file manager", "The CSS renderer"], "answer": 0, "explanations": ["Correct: engines such as V8 or SpiderMonkey execute JavaScript.", "The HTML parser builds the page structure; it hands scripts to the engine.", "The file manager does not run web code.", "The CSS renderer handles styles, not JavaScript."]},
  {"id": "q-001-3", "typeLabel": "Concept", "question": "Which of these comes from the browser host, not from the JavaScript language itself?", "options": ["Numbers like 42", "The + operator", "`document.querySelector`", "Strings like \"hi\""], "answer": 2, "explanations": ["Numbers are part of the language and exist in every host.", "Operators are part of the language.", "Correct: `document` is a Web API that only browser pages provide.", "Strings are part of the language."]},
  {"id": "q-001-4", "typeLabel": "Identify the bug", "question": "Why does this line fail?", "code": "console.log(\"Total: \" 25);", "options": ["console.log can only print text", "A comma (or +) is missing between the two values", "25 must be in quotes", "The line needs a semicolon"], "answer": 1, "explanations": ["console.log prints any value, including numbers.", "Correct: two values next to each other need a comma or an operator between them.", "Numbers do not need quotes.", "Semicolons are optional here; the missing comma is the problem."]},
  {"id": "q-001-5", "typeLabel": "Concept", "question": "Where can JavaScript run?", "options": ["Only in web browsers", "Only on servers", "In browsers, in Node.js and in other hosts", "Only inside HTML files"], "answer": 2, "explanations": ["Browsers are one host among several.", "Servers (with Node.js) are one host among several.", "Correct: the same language runs in many hosts, each adding its own capabilities.", "JavaScript can live in its own .js files and run outside HTML."]},
  {"id": "q-001-6", "typeLabel": "Choose an environment", "question": "You need a script, started from the terminal, that renames files on your computer. Which environment fits?", "options": ["A browser page", "Node.js", "CSS", "The sandbox in a lesson"], "answer": 1, "explanations": ["Browser pages cannot freely read or rename files on your disk, for security reasons.", "Correct: Node.js provides file-system access through its fs module.", "CSS styles pages; it cannot run scripts.", "The lesson sandbox deliberately has no file access."]}
 ],
 "summary": ["JavaScript is a language; an engine runs it.", "The host (browser, Node.js, worker) decides what extra features exist, such as `document` or file access.", "`console.log` prints values; text in quotes is printed as written, expressions are calculated first.", "Lesson code runs in a sandbox, so experimenting is safe."],
 "relatedProject": "project-09",
 "next": "lesson-002",
 "prompts": [
  P("Concept explanation", "Explain hosts with an analogy", "I am a complete beginner in Lesson 1 of a JavaScript course.", "Explain the difference between the JavaScript language and the browser or Node.js host, using one everyday analogy.", "Under 150 words. No code longer than two lines. Do not introduce frameworks.", "I can say which of console.log, document and fs belongs to which environment.", "Finish with three quick questions I can answer to check my understanding, with answers hidden at the end."),
  P("Code prediction", "Quiz me on output", "I can use console.log with strings and arithmetic.", "Give me five one-line console.log statements and ask me to predict each output.", "Use only strings, numbers, + - * / and parentheses. Wait for my answers before revealing results.", "Each item has one exact output.", "After I answer, show the real output and explain any I got wrong."),
  P("Guided learning", "Walk me through running code", "I have never run code before.", "Guide me step by step to run `console.log(\"Hello\")` in my browser's developer console.", "Assume Chrome or Firefox on a laptop. One step per message; wait for me to confirm.", "I see Hello printed in the console.", "Ask me to describe what I see after each step."),
  P("Exercise generation", "More practice like Exercise C", "I finished an exercise that prints a three-line café receipt with a calculated total.", "Create two similar exercises with different items and prices.", "Only console.log, strings, numbers and +. Provide expected output for each.", "Each exercise has exactly one correct output.", "Include the expected output so I can compare my result."),
  P("Debugging", "Help me read a syntax error", "My code shows `SyntaxError: Unterminated string constant`.", "Explain what the message means and how to find the problem without rewriting my code for me.", "Ask me to paste the line number reported. Give hints, not the corrected line, unless I ask twice.", "I can find and fix the missing quote myself.", "Ask me to rerun the code and tell you the new output.")
 ]
}

D1 = {"id": "debug-001", "slug": "welcome-banner-missing", "lesson": "lesson-001", "level": 1, "category": "Syntax error", "title": "The welcome banner never appears",
 "problem": "The store's start-up script should print a welcome banner and today's special. When it runs, the console shows only a red error and neither line appears, not even the second line, which looks correct.",
 "reproduce": ["Press **Run Code** without changing anything.", "Read the error name, message and line number.", "Notice that no lines were printed at all."],
 "expected": "Two lines: Welcome to the JavaScript store, then Today's special: 3 for 2.",
 "actual": "SyntaxError on line 1 and no output at all.",
 "broken": """
  console.log("Welcome to the JavaScript store);
  console.log("Today's special: 3 for 2");
 """,
 "fixed": """
  console.log("Welcome to the JavaScript store");
  console.log("Today's special: 3 for 2");
 """,
 "hints": ["When a SyntaxError appears, nothing in the program runs, not even the lines without mistakes. So look for a grammar problem, not a wrong value.", "Look at where each piece of text starts and ends on line 1. Do the quote marks come in pairs?", "Line 1 opens a string with `\"` but never closes it. Add the closing quote before the `)`."],
 "tests": [{"name": "Both banner lines are printed", "kind": "output", "expect": ["Welcome to the JavaScript store", "Today's special: 3 for 2"]}, {"name": "No syntax or runtime error", "kind": "noError"}],
 "rootCause": "A string literal must start and end with the same quote character. Line 1 opens a double-quoted string and never closes it, so the parser reaches the end of the line still inside the text and reports `Unterminated string constant`. JavaScript parses the whole script before running any of it, which is why the correct second line did not run either.",
 "prevention": ["Type the closing quote and bracket as soon as you type the opening ones.", "Fix the first reported syntax error, then run again: one missing character can cause several messages.", "Watch the editor colours: if the rest of a line is coloured like text, a quote is probably missing."]}

# ------------------------------------------------------------------ Lesson 2
L2 = {
 "number": 2,
 "openingQuestion": "If you give a computer five instructions, in what order does it carry them out?",
 "objective": "Write a short program of several statements, predict the order of its output, and combine strings, numbers and a stored value to produce a result.",
 "prerequisites": ["lesson-001"],
 "estimatedMinutes": 40,
 "skills": ["javascript-basics", "values"],
 "starter": {"code": "console.log(\"Step 1: boil water\");\nconsole.log(\"Step 2: add tea\");\nconsole.log(\"Step 3: enjoy\");\n", "note": "Run it, then swap two lines and run it again. The output follows the order of the lines."},
 "beginner": [
  "A **program** is a list of instructions. JavaScript carries them out from the top of the file to the bottom, one at a time, unless you tell it otherwise (you will learn how in later lessons).",
  "Text in quotes is called a **string**. A number without quotes is a **number**. The two behave differently: `2 + 3` adds to 5, but `\"2\" + \"3\"` joins the text into `23`.",
  "You can give a value a name so you can use it again. `let score = 10;` creates a box called score holding 10. Later you can put a new value in the box: `score = score + 5;`. Lesson 6 explores this in depth.",
  "Programs fail in two main ways: the computer cannot read them (a typo in the grammar), or it reads them but they do the wrong thing. Testing small steps often makes both easy to spot."
 ],
 "professional": [
  "A script is parsed completely before execution begins, so a syntax error anywhere prevents every statement from running. After parsing, statements run sequentially and synchronously in source order.",
  "The `+` operator is overloaded: after converting both operands to primitives, if either is a string it performs string concatenation, otherwise numeric addition. This is a common source of bugs when values come from user input, which is always text.",
  "`let` and `const` create block-scoped bindings. `const` prevents reassignment of the binding (not mutation of an object it refers to). Prefer `const` and use `let` only for values that change.",
  "The academy wraps your code in an async function running in strict mode, so top-level `await` works in later lessons. For the code in this level the behaviour matches an ordinary strict-mode script."
 ],
 "definitions": [
  {"term": "Program", "definition": "A sequence of instructions that a computer carries out."},
  {"term": "String", "definition": "A piece of text in quotes, such as \"Hello\"."},
  {"term": "Number", "definition": "A numeric value such as 42 or 4.5, written without quotes."},
  {"term": "Concatenation", "definition": "Joining strings together, for example \"Java\" + \"Script\" gives \"JavaScript\"."},
  {"term": "Variable", "definition": "A named box that stores a value so you can use or change it later."}
 ],
 "visual": {"object": "object-001", "title": "Variable value explorer", "caption": "Step through a short program and watch each named value change."},
 "examples": [
  {"slug": "order-matters", "title": "Order matters", "explanation": "Statements run from top to bottom, so the output appears in the same order as the lines.", "code": """
    console.log("3");
    console.log("2");
    console.log("1");
    console.log("Liftoff!");
   """, "sampleInput": "None", "expectedOutput": ["3", "2", "1", "Liftoff!"], "mistakes": ["Thinking JavaScript sorts or rearranges output. It prints in execution order."], "challenge": "Move the Liftoff! line to the top and predict the new output.", "concepts": ["sequence"], "difficulty": "beginner", "feature": "statements", "appType": "console program"},
  {"slug": "strings-and-numbers", "title": "Strings and numbers with +", "explanation": "With two numbers, + adds. If either side is a string, + joins text instead.", "code": """
    console.log(2 + 3);
    console.log("2" + "3");
    console.log("Score: " + 10);
   """, "sampleInput": "None", "expectedOutput": ["5", "23", "Score: 10"], "mistakes": ["Expecting \"2\" + \"3\" to be 5. Quotes make them text, so they are joined."], "challenge": "What does `\"2\" + 3` print? Predict, then add it and run.", "concepts": ["string", "number", "concatenation"], "difficulty": "beginner", "feature": "+ operator", "appType": "console program"},
  {"slug": "remember-a-value", "title": "Remember a value", "explanation": "`let` creates a named value that can change. The right-hand side is worked out first, then stored.", "code": """
    let score = 10;
    console.log("Starting score:", score);
    score = score + 5;
    console.log("After a bonus:", score);
   """, "sampleInput": "None", "expectedOutput": ["Starting score: 10", "After a bonus: 15"], "mistakes": ["Writing `let score` twice. Declare once, then assign with `score = ...`."], "challenge": "Add a penalty line that subtracts 3 and prints the result.", "concepts": ["let", "assignment"], "difficulty": "beginner", "feature": "let", "appType": "game score"},
  {"slug": "greeting-program", "title": "A tiny greeting program", "explanation": "Constants hold values that do not change. Strings and numbers combine with + to build sentences.", "code": """
    const name = "Ada";
    const course = "JavaScript";
    console.log("Hello, " + name + "!");
    console.log("Welcome to " + course + ".");
    console.log(name + " has " + 3 + " lessons left today.");
   """, "sampleInput": "name = Ada", "expectedOutput": ["Hello, Ada!", "Welcome to JavaScript.", "Ada has 3 lessons left today."], "mistakes": ["Forgetting spaces inside the strings, which produces Hello,Ada!"], "challenge": "Change name to your own name and add a fourth line of your choice.", "concepts": ["const", "concatenation"], "difficulty": "beginner", "feature": "const", "appType": "console program"}
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-countdown", "title": "Fix the countdown order", "objective": "See that output follows the order of statements, then reorder them.",
   "starter": """
    console.log("Liftoff!");
    console.log("3");
    console.log("2");
    console.log("1");
   """,
   "prediction": {"question": "What is the first line of output?", "options": ["3", "1", "Liftoff!", "All four lines appear at once in a random order"], "answer": 2, "explanation": "Statements run top to bottom, so the first console.log prints first."},
   "instructions": ["Predict the first line, then press **Run Code**.", "Reorder the lines (do not change their text) so the output is 3, 2, 1, Liftoff!", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "3\n2\n1\nLiftoff!",
   "hints": ["The program runs from the top line to the bottom line.", "Move the Liftoff! line so it becomes the last line.", "console.log(\"3\");\nconsole.log(\"2\");\n// ... then the remaining two lines"],
   "solution": """
    console.log("3");
    console.log("2");
    console.log("1");
    console.log("Liftoff!");
   """,
   "tests": [{"name": "Counts down, then lifts off", "kind": "output", "expect": ["3", "2", "1", "Liftoff!"]}]},
  {"type": "B", "slug": "minutes-to-seconds", "title": "Minutes to seconds", "objective": "Store a calculated value in a constant and print a sentence built from values.",
   "starter": """
    const minutes = 7;
    // TODO: create a constant named seconds that holds minutes multiplied by 60.

    // TODO: print exactly: 7 minutes = 420 seconds
   """,
   "instructions": ["Create a constant called `seconds` that holds `minutes` multiplied by 60.", "Print the sentence `7 minutes = 420 seconds`, built from `minutes` and `seconds`.", "Press **Run Tests**. An extra case changes nothing in your code; it simply checks the value stored in `seconds`."],
   "sampleInput": "minutes = 7", "expectedOutput": "7 minutes = 420 seconds",
   "hints": ["A constant is created with `const name = value;`. The value can be a calculation.", "Create `const seconds = minutes * 60;` and then join the pieces of the sentence with +.", "const seconds = minutes * 60;\nconsole.log(minutes + \" minutes = \" + ... + \" seconds\");"],
   "solution": """
    const minutes = 7;
    const seconds = minutes * 60;
    console.log(minutes + " minutes = " + seconds + " seconds");
   """,
   "tests": [
    {"name": "Prints the sentence", "kind": "output", "expect": ["7 minutes = 420 seconds"], "explain": "Spaces matter: check the spaces around = and before seconds."},
    {"name": "seconds holds 420", "kind": "value", "expr": "seconds", "expect": 420, "hidden": True, "explain": "Create a constant named seconds (lower case) holding minutes * 60."}
   ]},
  {"type": "C", "slug": "rectangle-report", "title": "Rectangle report", "objective": "Write a program from requirements, using named values.",
   "starter": """
    // A rectangle is 8 wide and 5 high.
    // Print its area and perimeter.
   """,
   "instructions": ["Store the width (8) and height (5) in constants named `width` and `height`.", "Print `Area: 40` and `Perimeter: 26`, calculated from width and height.", "Press **Run Tests**."],
   "sampleInput": "width 8, height 5", "expectedOutput": "Area: 40\nPerimeter: 26",
   "hints": ["Area is width times height. Perimeter is the distance all the way round.", "Perimeter = width * 2 + height * 2, or (width + height) * 2.", "const width = 8;\nconst height = 5;\nconsole.log(\"Area:\", width * height);\nconsole.log(\"Perimeter:\", ...);"],
   "solution": """
    const width = 8;
    const height = 5;
    console.log("Area:", width * height);
    console.log("Perimeter:", (width + height) * 2);
   """,
   "tests": [
    {"name": "Prints area and perimeter", "kind": "output", "expect": ["Area: 40", "Perimeter: 26"]},
    {"name": "width is 8 and height is 5", "kind": "value", "expr": "[width, height]", "expect": [8, 5], "explain": "Declare constants named width and height."},
    {"name": "Values are calculated from width and height", "kind": "check", "code": "return !/Area:\"?,?\\s*\"?\\s*40|Perimeter:\"?,?\\s*\"?\\s*26/.test(__jspa.source)", "expectText": "40 and 26 are not typed directly", "explain": "Calculate the results from width and height."}
   ]}
 ],
 "prediction": {"code": "let total = 5;\nconsole.log(total);\ntotal = total + 10;\nconsole.log(total);\nconsole.log(\"total\");\n", "question": "What are the three lines of output?", "options": ["5, 15, 15", "5, 15, total", "5, 5, total", "15, 15, total"], "answer": 1, "explanation": "The first log runs before the change, so it prints 5. After `total = total + 10` it prints 15. The last line prints the string \"total\", not the variable."},
 "debugging": "debug-002",
 "scenario": {"title": "Reading a price from a form", "text": "Values typed into web forms always arrive as strings, even when they look like numbers. A checkout that adds a typed price to shipping with + will join the text instead of adding. Converting with Number() before calculating is a habit professional developers rely on, and the Shopping Cart project's validation stage builds on it.", "code": "const typedPrice = \"25\";\nconsole.log(typedPrice + 5);\nconsole.log(Number(typedPrice) + 5);\n"},
 "quiz": [
  {"id": "q-002-1", "typeLabel": "Predict the output", "question": "What does this print?", "code": "console.log(\"5\" + \"5\");", "options": ["10", "55", "\"5\" + \"5\"", "An error"], "answer": 1, "explanations": ["10 would need numbers without quotes.", "Correct: both are strings, so + joins them.", "The expression is evaluated; console.log prints the result.", "Joining strings is allowed."]},
  {"id": "q-002-2", "typeLabel": "Predict the output", "question": "What is the last line printed?", "code": "let points = 2;\npoints = points * 3;\npoints = points + 1;\nconsole.log(points);", "options": ["2", "6", "7", "9"], "answer": 2, "explanations": ["points changes after it is created.", "That is the value after the second line, but there is one more change.", "Correct: 2, then 6, then 7.", "Multiplication happens before the + 1 line, not after."]},
  {"id": "q-002-3", "typeLabel": "Concept", "question": "In what order do the statements of a simple program run?", "options": ["Alphabetical order", "Top to bottom, one after another", "All at the same time", "Bottom to top"], "answer": 1, "explanations": ["Order has nothing to do with the alphabet.", "Correct: sequential execution in source order.", "Statements in a simple program run one at a time.", "Execution starts at the top."]},
  {"id": "q-002-4", "typeLabel": "Identify the bug", "question": "This should print Hello, Sam! but prints Hello,Sam!. What is wrong?", "code": "const name = \"Sam\";\nconsole.log(\"Hello,\" + name + \"!\");", "options": ["name should be in quotes", "The string \"Hello,\" needs a space at the end", "+ cannot join strings", "console.log needs commas instead"], "answer": 1, "explanations": ["Quoting name would print the word name.", "Correct: + joins text exactly, so the space must be inside a string.", "+ joins strings; that part works.", "Commas would add a space, but the real cause is the missing space in the string."]},
  {"id": "q-002-5", "typeLabel": "Select the correct implementation", "question": "Which line prints Total: 30 using the values a = 10 and b = 20?", "options": ["console.log(\"Total: a + b\");", "console.log(\"Total:\", a + b);", "console.log(\"Total:\" + a + b);", "console.log(Total: a + b);"], "answer": 1, "explanations": ["Everything is inside quotes, so it prints the text a + b.", "Correct: the sum is calculated, and the comma adds a space.", "This prints Total:1020: the string is joined with 10, then with 20.", "Total: without quotes is not valid here."]},
  {"id": "q-002-6", "typeLabel": "Explain the code", "question": "What does `score = score + 5;` do?", "options": ["Checks whether score equals score + 5", "Reads score, adds 5, and stores the result back in score", "Creates a second variable named score", "Prints score + 5"], "answer": 1, "explanations": ["A single = assigns; it does not compare.", "Correct: the right side is worked out first, then stored.", "Without let or const no new variable is created.", "Nothing is printed without console.log."]}
 ],
 "summary": ["Programs run top to bottom, one statement at a time.", "+ adds numbers but joins strings; quotes change the meaning.", "let creates a value that can change; const creates one that cannot be reassigned.", "Build programs in small steps and run often."],
 "relatedProject": "project-01",
 "next": "lesson-003",
 "prompts": [
  P("Concept explanation", "Strings versus numbers", "I am learning that + behaves differently for strings and numbers.", "Explain why \"2\" + 3 gives \"23\" while 2 + 3 gives 5.", "Use at most four short code lines. Avoid the words coercion and primitive unless you define them.", "I can predict the result of + for any mix of strings and numbers.", "Give me four mixed examples to predict, with answers at the end."),
  P("Code prediction", "Sequence drill", "I know that statements run top to bottom.", "Write a six-line program using let, reassignment and console.log, and ask me to predict the full output.", "Only numbers, strings, let, const, + and *. Do not reveal the answer until I reply.", "The output has four lines.", "Show the correct output and trace each line after I answer."),
  P("Guided learning", "Build a greeting program", "I can use console.log and const.", "Guide me to write a program that prints a three-line greeting using two constants.", "Give one instruction at a time and wait for my code. Point out mistakes with questions, not corrections.", "My program prints three greeting lines built with +.", "Ask me to run my code and paste the output after each step."),
  P("Testing", "Check my output", "I wrote a program that should print `7 minutes = 420 seconds`.", "List what could make my output differ slightly from the expected text.", "Focus on spaces, capitals and quotes. Do not rewrite my code.", "I can check my own output character by character.", "Give me a checklist I can tick off."),
  P("Refactoring", "Replace repeated numbers", "My program repeats the number 60 and the number 7 in several places.", "Show me how storing them in named constants makes the program easier to change.", "Keep my program's output identical. Explain each change in one sentence.", "Changing one constant updates every result.", "Show the output before and after to prove it is unchanged.")
 ]
}

D2 = {"id": "debug-002", "slug": "order-total-2540", "lesson": "lesson-002", "level": 1, "category": "Type mix-up", "title": "The order total says 2540",
 "problem": "A checkout script copies the book price from a form field and adds the shipping cost. Customers see an order total of 2540 instead of 65.",
 "reproduce": ["Press **Run Code**.", "Compare the printed total with the expected 65.", "Look at how each value is written on lines 1 and 2."],
 "expected": "Order total: 65", "actual": "Order total: 2540",
 "broken": """
  const bookPrice = "25";   // copied from a form field
  const shipping = 40;
  const total = bookPrice + shipping;
  console.log("Order total:", total);
 """,
 "fixed": """
  const bookPrice = Number("25");   // convert form text to a number
  const shipping = 40;
  const total = bookPrice + shipping;
  console.log("Order total:", total);
 """,
 "hints": ["Look at how each value is written. Are both values the same kind of value?", "When either side of + is a string, JavaScript joins text instead of adding numbers.", "Convert the price to a number first: `Number(\"25\")`, or remove the quotes if the value is not really from a form."],
 "tests": [{"name": "Prints the correct total", "kind": "output", "expect": ["Order total: 65"]}, {"name": "total is a number", "kind": "value", "expr": "typeof total", "expect": "number"}],
 "rootCause": "`bookPrice` holds the string \"25\" because form fields always produce text. The + operator sees a string on one side, converts the other side (40) to the string \"40\" and concatenates them, producing \"2540\". Converting the input with `Number()` before calculating makes + perform numeric addition.",
 "prevention": ["Convert user input with Number() at the point where it enters your program.", "Log `typeof value` when a calculation looks wrong.", "Write a test that checks the total is a number, not just that it prints something."]}

if __name__ == "__main__":
    write_lesson(L1); write_lesson(L2); write_debug(D1); write_debug(D2)
print("lessons 1-2 written")
