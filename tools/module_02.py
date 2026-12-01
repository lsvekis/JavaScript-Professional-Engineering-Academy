"""Module 2 · Variables, Values and Types (Lessons 6–10)."""
from authoring import write_lesson, write_debug
from lessons_1_2 import P

def Q(id, typeLabel, question, options, answer, explanations, code=None):
    q = {"id": id, "typeLabel": typeLabel, "question": question, "options": options, "answer": answer, "explanations": explanations}
    if code: q["code"] = code
    return q

def EX(slug, title, explanation, code, out, mistakes, challenge, concepts, feature, app, difficulty="beginner", **kw):
    e = {"slug": slug, "title": title, "explanation": explanation, "code": code, "sampleInput": "None", "expectedOutput": out, "mistakes": mistakes, "challenge": challenge, "concepts": concepts, "difficulty": difficulty, "feature": feature, "appType": app}
    e.update(kw); return e

# ------------------------------------------------------------------ Lesson 6
L6 = {
 "number": 6,
 "openingQuestion": "A shopping cart remembers how many items you chose while you keep browsing. Where does a program keep a value it needs later?",
 "objective": "Declare variables with `let` and `const`, choose between them, reassign `let` variables safely and name variables so code explains itself.",
 "prerequisites": ["lesson-005"], "estimatedMinutes": 40, "skills": ["values", "variables"],
 "starter": {"code": "const productName = \"Desk lamp\";\nlet quantity = 1;\nquantity = quantity + 2;\nconsole.log(productName, quantity);\n", "note": "Run it. `productName` never changes, so it is a const. `quantity` changes from 1 to 3, so it is a let."},
 "beginner": [
  "A **variable** is a named place that stores a value so you can use it later. You create one with a **declaration**: `let score = 10;` creates a variable called score and puts 10 in it.",
  "Use `const` for values that will not be replaced, such as a price or a product name. Use `let` for values that change, such as a running total or a counter. Start with const and switch to let only when you need to reassign.",
  "To change a let variable, **assign** a new value without the keyword: `score = score + 5;`. Writing `let score` a second time in the same place is an error, and assigning to a const is an error too.",
  "Good names say what the value means: `itemCount` is better than `x`. JavaScript names are case-sensitive (`total` and `Total` are different), cannot start with a digit and cannot contain spaces. The usual style is camelCase."
 ],
 "professional": [
  "`let` and `const` create block-scoped bindings. They are hoisted to the top of their block but stay uninitialised until the declaration runs (the temporal dead zone), so reading them earlier throws a ReferenceError.",
  "`const` makes the *binding* immutable, not the value: a const that holds an object or array can still have its contents changed. Immutability of data needs other techniques (copying, `Object.freeze`).",
  "`var` is the legacy declaration: function-scoped, hoisted with the value `undefined`, and allowed to be redeclared. Modern code uses const by default and let where reassignment is required; linters commonly enforce `prefer-const` and `no-var`.",
  "Names are identifiers: Unicode letters, `$`, `_` and digits (not first). Reserved words such as `class` or `return` cannot be used. Clear names reduce the need for comments and make reviews faster."
 ],
 "definitions": [
  {"term": "Variable", "definition": "A named storage place for a value."},
  {"term": "Declaration", "definition": "The statement that creates a variable, such as `let count = 0;`."},
  {"term": "Assignment", "definition": "Putting a new value into an existing variable with `=`."},
  {"term": "let", "definition": "Declares a variable that can be reassigned."},
  {"term": "const", "definition": "Declares a variable that cannot be reassigned."},
  {"term": "camelCase", "definition": "A naming style that joins words and capitalises each word after the first: `cartTotal`."}
 ],
 "visual": {"object": "object-001", "title": "Variable value explorer", "caption": "Step through declarations and assignments and watch each variable's box change."},
 "examples": [
  EX("let-and-const", "let changes, const stays", "The price is fixed, so it is a const. The quantity changes, so it is a let and is reassigned without the keyword.", """
    const price = 12;
    let quantity = 2;
    console.log("Quantity:", quantity, "Total:", price * quantity);
    quantity = 5;
    console.log("Quantity:", quantity, "Total:", price * quantity);
   """, ["Quantity: 2 Total: 24", "Quantity: 5 Total: 60"], ["Writing `let quantity = 5;` again instead of `quantity = 5;`."], "Add a third change that sets quantity to 10 and prints the new total.", ["let", "const", "assignment"], "variables", "shopping"),
  EX("running-total", "A running total", "A let variable can grow step by step. Each assignment reads the old value and stores a new one.", """
    let total = 0;
    total = total + 25;
    total = total + 40;
    total += 15;            // shorthand for total = total + 15
    console.log("Cart total:", total);
   """, ["Cart total: 80"], ["Forgetting to start total at 0, which gives NaN (undefined + 25)."], "Add a line that removes 25 with -=.", ["let", "compound assignment"], "compound assignment", "running total"),
  EX("const-cannot-change", "Assigning to a const", "Assigning to a const stops the program with a TypeError. Everything before that line has already run.", """
    const taxRate = 0.1;
    console.log("Tax rate:", taxRate);
    taxRate = 0.2;
    console.log("This line never runs");
   """, ["Tax rate: 0.1", "Uncaught TypeError: Assignment to constant variable."], ["Using const for a value that must change. Choose let instead."], "Change the declaration so the program runs to the end.", ["const", "TypeError"], "const", "configuration", expectedError={"name": "TypeError", "line": 3}),
  EX("good-names", "Names that explain themselves", "Both programs compute the same thing. The second one can be read without any comments.", """
    const a = 3;
    const b = 4.5;
    console.log(a * b);

    const notebookCount = 3;
    const notebookPrice = 4.5;
    const notebookTotal = notebookCount * notebookPrice;
    console.log("Notebook total:", notebookTotal);
   """, ["13.5", "Notebook total: 13.5"], ["Using one-letter names everywhere, which makes later changes risky."], "Rename the first two variables to meaningful names.", ["naming", "camelCase"], "naming", "console program")
 ],
 "exercises": [
  {"type": "A", "slug": "choose-let-or-const", "title": "Choose let or const", "objective": "Decide which variables must be let and which can be const.",
   "starter": """
    let storeName = "Corner Shop";
    let visitors = 0;
    visitors = visitors + 1;
    visitors = visitors + 1;
    console.log(storeName, "visitors:", visitors);
   """,
   "prediction": {"question": "What does the program print?", "options": ["Corner Shop visitors: 0", "Corner Shop visitors: 2", "Corner Shop visitors: 1", "An error"], "answer": 1, "explanation": "visitors starts at 0 and is increased twice."},
   "instructions": ["Predict, then press **Run Code**.", "Change the declaration of `storeName` to `const`, because it never changes.", "Keep `visitors` as `let`: it is reassigned.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "Corner Shop visitors: 2",
   "hints": ["A value that is never reassigned should be a const.", "Only the first line needs to change.", "const storeName = \"Corner Shop\";"],
   "solution": """
    const storeName = "Corner Shop";
    let visitors = 0;
    visitors = visitors + 1;
    visitors = visitors + 1;
    console.log(storeName, "visitors:", visitors);
   """,
   "tests": [{"name": "Prints the visitor count", "kind": "output", "expect": ["Corner Shop visitors: 2"]}, {"name": "storeName is declared with const", "kind": "check", "code": r"return /const\s+storeName\s*=/.test(__jspa.source)", "expectText": "const storeName = ..."}, {"name": "visitors is still a let", "kind": "check", "code": r"return /let\s+visitors\s*=/.test(__jspa.source)", "expectText": "let visitors = ..."}]},
  {"type": "B", "slug": "track-the-score", "title": "Track the score", "objective": "Reassign a let variable with compound assignment.",
   "starter": """
    let score = 0;
    // TODO: add 10 points for a correct answer
    // TODO: add 10 points for another correct answer
    // TODO: subtract 5 points for a hint
    console.log("Score:", score);
   """,
   "instructions": ["Replace each TODO with an assignment that changes `score`.", "Use `+=` and `-=`.", "The program must print `Score: 15`.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "Score: 15",
   "hints": ["Each TODO becomes one line that changes score.", "`score += 10;` adds 10 to whatever score already holds.", "score += 10;\nscore += 10;\nscore -= 5;"],
   "solution": """
    let score = 0;
    score += 10;
    score += 10;
    score -= 5;
    console.log("Score:", score);
   """,
   "tests": [{"name": "Prints Score: 15", "kind": "output", "expect": ["Score: 15"]}, {"name": "score holds 15", "kind": "value", "expr": "score", "expect": 15}, {"name": "Uses += and -=", "kind": "check", "code": r"return /\+=/.test(__jspa.source) && /-=/.test(__jspa.source)", "expectText": "both shorthand operators appear"}]},
  {"type": "C", "slug": "parking-meter", "title": "Parking meter", "objective": "Design variables for a small calculation from a description.",
   "starter": """
    // A parking meter charges 2.5 per hour.
    // A driver parks for 3 hours, then extends by 2 more hours.
   """,
   "instructions": ["Create a const `ratePerHour` (2.5) and a let `hours` (3).", "Extend the stay by reassigning `hours` (add 2).", "Print `Hours: 5` and `Cost: 12.5`, calculated from the variables.", "Press **Run Tests**."],
   "sampleInput": "rate 2.5, 3 hours + 2 hours", "expectedOutput": "Hours: 5\nCost: 12.5",
   "hints": ["The rate never changes; the hours do.", "Use `hours += 2;` to extend the stay, then multiply.", "const ratePerHour = 2.5;\nlet hours = 3;\nhours += 2;\nconsole.log(\"Cost:\", hours * ratePerHour);"],
   "solution": """
    const ratePerHour = 2.5;
    let hours = 3;
    hours += 2;
    console.log("Hours:", hours);
    console.log("Cost:", hours * ratePerHour);
   """,
   "tests": [{"name": "Prints hours and cost", "kind": "output", "expect": ["Hours: 5", "Cost: 12.5"]}, {"name": "ratePerHour is a const of 2.5", "kind": "check", "code": r"return /const\s+ratePerHour\s*=\s*2\.5/.test(__jspa.source)", "expectText": "const ratePerHour = 2.5"}, {"name": "hours ends at 5", "kind": "value", "expr": "hours", "expect": 5}, {"name": "The cost is calculated", "kind": "check", "code": r"return !/12\.5/.test(__jspa.source)", "expectText": "12.5 is not typed directly"}]}
 ],
 "prediction": {"code": "let level = 1;\nconst bonus = 2;\nlevel = level + bonus;\nlevel = level * bonus;\nconsole.log(level);\n", "question": "What does this print?", "options": ["3", "6", "4", "An error, because level changes"], "answer": 1, "explanation": "level becomes 1 + 2 = 3, then 3 * 2 = 6. let allows reassignment."},
 "debugging": "debug-006",
 "scenario": {"title": "A cart that remembers", "text": "The Shopping Cart keeps product prices in constants and the quantities in variables that change as the shopper clicks. Stage 1 of the project uses exactly this split.", "code": "const priceA = 25;\nlet qtyA = 0;\nqtyA += 2;\nconsole.log(\"A:\", qtyA, \"line total:\", priceA * qtyA);\n"},
 "quiz": [
  Q("q-006-1", "Predict the output", "What does this print?", ["5", "8", "3", "An error"], 1, ["The second line adds 3.", "Correct: 5 + 3 is stored back in x.", "That is only the added amount.", "let allows reassignment."], "let x = 5;\nx = x + 3;\nconsole.log(x);"),
  Q("q-006-2", "Identify the bug", "Why does this stop with an error?", ["const values cannot be printed", "A const cannot be reassigned", "rate must be a string", "The semicolon is missing"], 1, ["const values can be printed.", "Correct: TypeError: Assignment to constant variable.", "Numbers are fine.", "Semicolons are optional here."], "const rate = 3;\nrate = 4;"),
  Q("q-006-3", "Concept", "Which declaration fits a counter that goes up each time a button is clicked?", ["const clicks = 0;", "let clicks = 0;", "clicks = 0;", "var const clicks = 0;"], 1, ["A const cannot be increased.", "Correct: the value changes, so use let.", "Assigning without a declaration is a mistake (an error in strict mode).", "Not valid syntax."]),
  Q("q-006-4", "Concept", "Which is a valid variable name?", ["2ndPlace", "cart total", "cartTotal", "let"], 2, ["Names cannot start with a digit.", "Names cannot contain spaces.", "Correct: camelCase, letters only.", "let is a reserved word."]),
  Q("q-006-5", "Predict the output", "What does this print?", ["10", "12", "2", "NaN"], 1, ["total was increased by 2.", "Correct: total += 2 makes 12.", "That is the increase only.", "Both values are numbers."], "let total = 10;\ntotal += 2;\nconsole.log(total);"),
  Q("q-006-6", "Compare two solutions", "Both versions print 30. Which is easier to maintain?", ["A: const a = 10; const b = 3; console.log(a * b);", "B: const unitPrice = 10; const units = 3; console.log(unitPrice * units);", "They are equally clear", "Neither works"], 1, ["Short names hide meaning.", "Correct: the names explain the calculation.", "B explains what the numbers mean.", "Both print 30."])
 ],
 "summary": ["A variable stores a value under a name.", "Use const by default and let when the value must change.", "Reassign with = (or +=, -=) and without the keyword.", "Choose names that explain the value; JavaScript is case-sensitive."],
 "relatedProject": "project-09", "next": "lesson-007",
 "prompts": [
  P("Concept explanation", "let versus const", "I am learning let and const in JavaScript.", "Explain when to use each with three examples from a shopping cart.", "Beginner level, no var, no objects.", "I can choose the right keyword for any simple variable.", "End with four declarations for me to classify, answers hidden at the bottom."),
  P("Code review", "Review my variable names", "I wrote a 10-line parking cost program.", "Suggest clearer names for my variables and explain why each is better.", "Do not change the logic. Keep camelCase.", "Every name says what its value means.", "List old name → new name so I can rename and rerun."),
  P("Debugging", "Assignment to constant", "My program stops with TypeError: Assignment to constant variable.", "Help me find which line causes it by asking questions.", "Do not rewrite the program.", "I can explain why the error happens and fix it myself.", "Ask me to run it again after each change."),
  P("Exercise generation", "Variable drills", "I finished the parking meter exercise.", "Create two more small calculation exercises that need both let and const.", "Give exact expected output for each.", "Each exercise has one value that changes.", "Include the expected output to compare with mine."),
  P("Code prediction", "Reassignment chain", "I can follow simple assignments.", "Give me five short programs that reassign let variables and ask what they print.", "Integers only, at most four lines each.", "Each has one exact answer.", "Reveal the answers only after I reply.")
 ]
}
D6 = {"id": "debug-006", "slug": "points-never-increase", "lesson": "lesson-006", "level": 1, "category": "Logic error", "title": "The loyalty points never increase",
 "problem": "A loyalty program should add 50 points per purchase. After three purchases the balance still shows 100.",
 "reproduce": ["Press **Run Code** and read the final balance.", "Compare it with the expected 250.", "Look at each line that should change the balance."],
 "expected": "Points: 250", "actual": "Points: 100",
 "broken": """
  let points = 100;
  points + 50;
  points + 50;
  points + 50;
  console.log("Points:", points);
 """,
 "fixed": """
  let points = 100;
  points += 50;
  points += 50;
  points += 50;
  console.log("Points:", points);
 """,
 "hints": ["The value of points is printed correctly; it simply never changes. Which lines should change it?", "`points + 50` calculates a new number but does not store it anywhere.", "Store the result: `points = points + 50;` or `points += 50;`."],
 "tests": [{"name": "Prints Points: 250", "kind": "output", "expect": ["Points: 250"]}, {"name": "points holds 250", "kind": "value", "expr": "points", "expect": 250}],
 "rootCause": "An expression statement such as `points + 50;` evaluates to 150 and discards the result. Only an assignment changes a variable.",
 "prevention": ["Every line meant to change a variable must contain = (or +=, -=).", "Log the variable after each step when a value does not change.", "Linters flag unused expressions (no-unused-expressions)."]}

# ------------------------------------------------------------------ Lesson 7
L7 = {
 "number": 7,
 "openingQuestion": "How does a website turn a first name and an order number into a message like \"Thanks, Ada! Order 1042 is on its way\"?",
 "objective": "Create strings, join them with + and template literals, use common string properties and methods (length, toUpperCase, trim, includes, slice) and escape special characters.",
 "prerequisites": ["lesson-006"], "estimatedMinutes": 45, "skills": ["values", "strings"],
 "starter": {"code": "const name = \"Ada\";\nconst order = 1042;\nconsole.log(`Thanks, ${name}! Order ${order} is on its way.`);\n", "note": "The backticks make a template literal. Each `${ }` inserts a value into the text."},
 "beginner": [
  "A **string** is text. Write it between double quotes, single quotes or backticks: `\"hello\"`, `'hello'` or `` `hello` ``. The quotes are not part of the text; they only mark where it starts and ends.",
  "You can join strings with `+`: `\"Hello, \" + name`. You add the spaces yourself. A **template literal** (backticks) is easier: write the text and drop values in with `${ }`, as in `` `Hello, ${name}` ``.",
  "Strings know things about themselves. `text.length` is the number of characters. **Methods** do work: `text.toUpperCase()`, `text.trim()` (removes spaces at both ends), `text.includes(\"cart\")` and `text.slice(0, 3)` (the first three characters).",
  "Methods return a *new* string; the original never changes. To keep the result, store it: `const shout = text.toUpperCase();`."
 ],
 "professional": [
  "Strings are immutable primitive values. Property access such as `str.length` or `str.toUpperCase()` temporarily wraps the primitive in a String object; methods always return new strings.",
  "`length` counts UTF-16 code units, not visible characters: many emoji have length 2. Use `[...str].length` or `Intl.Segmenter` when you need user-perceived characters.",
  "Template literals support multi-line text, embedded expressions and tagged templates (a function processes the parts), which libraries use for HTML escaping, SQL and styling.",
  "Index positions start at 0. `slice(start, end)` excludes end and accepts negative indices; `at(-1)` reads the last character. Comparing strings with `<` uses code-unit order; use `localeCompare` for human sorting."
 ],
 "definitions": [
  {"term": "String", "definition": "A text value written between quotes or backticks."},
  {"term": "Template literal", "definition": "A string in backticks that can insert values with `${ }` and span several lines."},
  {"term": "Concatenation", "definition": "Joining strings with `+`."},
  {"term": "Method", "definition": "A function that belongs to a value, called with a dot: `text.trim()`."},
  {"term": "Index", "definition": "The position of a character, starting at 0."},
  {"term": "Escape sequence", "definition": "A backslash code for a special character, such as `\\n` (new line) or `\\\"` (a quote)."}
 ],
 "visual": {"object": "object-003", "title": "String manipulation laboratory", "caption": "Type a string, apply methods one at a time and see the new string each method returns."},
 "examples": [
  EX("three-ways", "Three ways to build a message", "+ needs explicit spaces; a template literal reads like the final text.", """
    const item = "Backpack";
    const price = 39.99;
    console.log("Item: " + item + ", price: " + price);
    console.log(`Item: ${item}, price: ${price}`);
    console.log(`Two of them cost ${price * 2}`);
   """, ["Item: Backpack, price: 39.99", "Item: Backpack, price: 39.99", "Two of them cost 79.98"], ["Forgetting the spaces inside the quotes when joining with +."], "Add a line that prints the item name in capital letters inside a template literal.", ["strings", "template literals", "concatenation"], "template literals", "shopping"),
  EX("string-methods", "Useful string methods", "Each method returns a new string or a value about the string. The original stays the same.", """
    const raw = "  Blue T-Shirt  ";
    const clean = raw.trim();
    console.log(clean);
    console.log(clean.length);
    console.log(clean.toUpperCase());
    console.log(clean.includes("Shirt"));
    console.log(clean.slice(0, 4));
    console.log(raw.length);
   """, ["Blue T-Shirt", "12", "BLUE T-SHIRT", "true", "Blue", "16"], ["Expecting `raw.trim()` to change raw. Store the result in a new variable."], "Print the last five characters with slice(-5).", ["string methods", "length", "immutability"], "string methods", "product catalogue"),
  EX("escapes-and-lines", "Quotes, new lines and multi-line text", "A backslash lets you put special characters inside a string. Template literals can also span lines.", """
    console.log("She said \\"hello\\"");
    console.log('It\\'s ready');
    console.log("Line one\\nLine two");
    const receipt = `Receipt
    Total: 12`;
    console.log(receipt);
   """, ["She said \"hello\"", "It's ready", "Line one\nLine two", "Receipt\nTotal: 12"], ["Closing the string early by using the same quote inside it without a backslash."], "Rewrite the first line with single quotes so no backslashes are needed.", ["escape sequences", "multi-line strings"], "escape sequences", "receipt"),
  EX("numbers-and-strings", "When + joins instead of adds", "If either side of + is a string, JavaScript joins text. This is the source of many \"123\" bugs.", """
    console.log(2 + 3);
    console.log("2" + 3);
    console.log("Total: " + 2 + 3);
    console.log("Total: " + (2 + 3));
    console.log(`Total: ${2 + 3}`);
   """, ["5", "23", "Total: 23", "Total: 5", "Total: 5"], ["Adding numbers inside a + chain that already started with a string."], "Predict what `1 + 2 + \"3\"` prints, then run it.", ["concatenation", "type coercion"], "concatenation", "console program", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-greeting", "title": "Fix the greeting", "objective": "Turn a + chain into a template literal and fix the missing spaces.",
   "starter": """
    const firstName = "Sam";
    const points = 120;
    console.log("Welcome back," + firstName + "you have" + points + "points");
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Welcome back, Sam you have 120 points", "Welcome back,Samyou have120points", "An error", "Welcome back, firstName"], "answer": 1, "explanation": "+ joins exactly what it is given; there are no spaces between the parts."},
   "instructions": ["Predict, then run.", "Rewrite the message as a template literal.", "It must print exactly `Welcome back, Sam! You have 120 points.`", "Press **Run Tests**."],
   "sampleInput": "firstName Sam, points 120", "expectedOutput": "Welcome back, Sam! You have 120 points.",
   "hints": ["A template literal uses backticks and `${ }` for each value.", "Write the whole sentence once, with ${firstName} and ${points} where the values go.", "console.log(`Welcome back, ${firstName}! You have ...`);"],
   "solution": """
    const firstName = "Sam";
    const points = 120;
    console.log(`Welcome back, ${firstName}! You have ${points} points.`);
   """,
   "tests": [{"name": "Prints the greeting", "kind": "output", "expect": ["Welcome back, Sam! You have 120 points."]}, {"name": "Uses a template literal", "kind": "check", "code": "return /`[^`]*\\$\\{\\s*firstName\\s*\\}[^`]*`/.test(__jspa.source)", "expectText": "a backtick string containing ${firstName}"}]},
  {"type": "B", "slug": "product-code", "title": "Build a product code", "objective": "Use slice, toUpperCase and length to transform text.",
   "starter": """
    const productName = "  wireless mouse ";
    // TODO 1: clean = productName without the spaces at the ends
    const clean = productName;
    // TODO 2: code = the first 3 letters of clean, in capitals
    const code = clean;
    console.log(`Code: ${code}`);
    console.log(`Name length: ${clean.length}`);
   """,
   "instructions": ["Complete TODO 1 with `trim()`.", "Complete TODO 2 with `slice(0, 3)` and `toUpperCase()`.", "The output must be `Code: WIR` and `Name length: 14`.", "Press **Run Tests**."],
   "sampleInput": "\"  wireless mouse \"", "expectedOutput": "Code: WIR\nName length: 14",
   "hints": ["trim removes spaces at the start and end only.", "Methods can be chained: the result of one is the input of the next.", "const code = clean.slice(0, 3).toUpperCase();"],
   "solution": """
    const productName = "  wireless mouse ";
    const clean = productName.trim();
    const code = clean.slice(0, 3).toUpperCase();
    console.log(`Code: ${code}`);
    console.log(`Name length: ${clean.length}`);
   """,
   "tests": [{"name": "Prints the code and length", "kind": "output", "expect": ["Code: WIR", "Name length: 14"]}, {"name": "clean is trimmed", "kind": "value", "expr": "clean", "expect": "wireless mouse"}, {"name": "Works for another name", "kind": "check", "hidden": True, "code": "const n = '  keyboard '.trim(); return n.slice(0, 3).toUpperCase() === 'KEY' && /slice\\(/.test(__jspa.source) && /toUpperCase\\(/.test(__jspa.source)", "expectText": "slice and toUpperCase are used"}]},
  {"type": "C", "slug": "shipping-label", "title": "Shipping label", "objective": "Combine values into a multi-line label with a template literal.",
   "starter": """
    const customer = "Lee Wong";
    const street = "12 Harbour Road";
    const city = "Port Elm";
    const parcels = 2;
   """,
   "instructions": ["Build one template literal called `label` that spans three lines.", "Line 1: the customer name in capitals. Line 2: `12 Harbour Road, Port Elm`. Line 3: `Parcels: 2`.", "Print label with one console.log.", "Press **Run Tests**."],
   "sampleInput": "Given constants", "expectedOutput": "LEE WONG\n12 Harbour Road, Port Elm\nParcels: 2",
   "hints": ["A template literal can contain real line breaks.", "You can call methods inside ${ }: ${customer.toUpperCase()}.", "const label = `${customer.toUpperCase()}\n${street}, ${city}\nParcels: ${parcels}`;"],
   "solution": """
    const customer = "Lee Wong";
    const street = "12 Harbour Road";
    const city = "Port Elm";
    const parcels = 2;
    const label = `${customer.toUpperCase()}
    ${street}, ${city}
    Parcels: ${parcels}`;
    console.log(label);
   """,
   "tests": [{"name": "Prints the three-line label", "kind": "output", "expect": ["LEE WONG\n12 Harbour Road, Port Elm\nParcels: 2"]}, {"name": "label is a string", "kind": "value", "expr": "typeof label", "expect": "string"}, {"name": "Uses the variables", "kind": "check", "code": "return !/LEE WONG/.test(__jspa.source)", "expectText": "the capitals come from toUpperCase()"}]}
 ],
 "prediction": {"code": "const word = \"Cart\";\nconsole.log(word.length);\nconsole.log(word.toUpperCase());\nconsole.log(word);\nconsole.log(\"1\" + 1);\n", "question": "What four lines are printed?", "options": ["4, CART, Cart, 11", "4, CART, CART, 2", "3, CART, Cart, 11", "4, Cart, Cart, 2"], "answer": 0, "explanation": "length is 4; toUpperCase returns a new string without changing word; \"1\" + 1 joins to \"11\"."},
 "debugging": "debug-007",
 "scenario": {"title": "Order confirmation", "text": "Every online order confirmation is built from strings: the customer's name, the items and the total. A missing space or an unescaped quote shows up in front of every customer, so it pays to build messages with template literals.", "code": "const name = \"Ada\";\nconst items = 3;\nconsole.log(`Thanks, ${name}! ${items} items are on their way.`);\n"},
 "quiz": [
  Q("q-007-1", "Predict the output", "What does this print?", ["JS", "js", "Js", "An error"], 0, ["Correct: toUpperCase returns capitals.", "That is the original.", "Only the first letter would need a different method.", "Strings have this method."], 'console.log("js".toUpperCase());'),
  Q("q-007-2", "Predict the output", "What does this print?", ["5", "6", "4", "7"], 1, ["Count every character, including the space.", "Correct: h, i, space, y, o, u.", "Spaces count.", "There are six characters."], 'console.log("hi you".length);'),
  Q("q-007-3", "Concept", "What does `` `Total: ${2 * 3}` `` produce?", ["Total: ${2 * 3}", "Total: 6", "Total: 2 * 3", "Total:6"], 1, ["The ${ } part is evaluated in backticks.", "Correct.", "The expression is calculated.", "The space before ${ } is kept."]),
  Q("q-007-4", "Identify the bug", "Why does this not change name?", ["trim only works on numbers", "trim returns a new string that is not stored", "name must be let", "trim removes all spaces"], 1, ["trim works on strings.", "Correct: store the result.", "Even with let, the result must be assigned.", "Only spaces at the ends are removed."], 'let name = "  Ada ";\nname.trim();\nconsole.log(name.length);'),
  Q("q-007-5", "Predict the output", "What does this print?", ["Shop", "Shopp", "hop", "Sho"], 3, ["slice(0, 3) stops before index 3.", "Too many characters.", "Index 0 is S.", "Correct: indices 0, 1 and 2."], 'console.log("Shopping".slice(0, 3));'),
  Q("q-007-6", "Compare two solutions", "Both lines print the same text. Which is less error-prone for longer messages?", ['"Hi " + name + ", you have " + n + " items"', "`Hi ${name}, you have ${n} items`", "Both are equal", "Neither works"], 1, ["Every space must be managed by hand.", "Correct: the template reads like the final text.", "The template avoids spacing mistakes.", "Both work."])
 ],
 "summary": ["Strings are text in quotes or backticks.", "Template literals insert values with ${ } and can span lines.", "length, trim, toUpperCase, includes and slice return new values; strings never change.", "If either side of + is a string, + joins text."],
 "relatedProject": "project-09", "next": "lesson-008",
 "prompts": [
  P("Concept explanation", "Template literals", "I know how to join strings with +.", "Explain template literals by converting four + expressions into template literals.", "Beginner level; include one multi-line example.", "I can rewrite any + chain as a template literal.", "Give me two + chains to convert, with answers hidden."),
  P("Code prediction", "String method drill", "I know length, trim, toUpperCase, includes and slice.", "Ask me eight short questions about what each call returns.", "Use product names as data; wait for my answers.", "Each question has one exact answer.", "Explain any I get wrong with the index positions."),
  P("Debugging", "Text joined wrong", "My total prints as \"Total: 105\" instead of \"Total: 15\".", "Help me understand why + joined the numbers.", "Ask questions; do not give the fix straight away.", "I can explain left-to-right evaluation of + with strings.", "Suggest a console.log that shows the type of each part."),
  P("Exercise generation", "Formatting challenges", "I finished the shipping label exercise.", "Create two exercises that format receipts or labels with template literals and string methods.", "Exact expected output, fictional data.", "Each needs at least two string methods.", "Include the expected output."),
  P("Code review", "Message builder review", "I wrote a function-free script that builds five customer messages.", "Review it for missing spaces, inconsistent quotes and repeated code.", "Keep it beginner level, no functions yet.", "The messages are consistent and readable.", "Point to line numbers.")
 ]
}
D7 = {"id": "debug-007", "slug": "order-summary-missing-spaces", "lesson": "lesson-007", "level": 1, "category": "Formatting error", "title": "The order summary runs words together",
 "problem": "The checkout summary should read `Ada ordered 3 items for 45 dollars`. Customers see `Adaordered3itemsfor45dollars`.",
 "reproduce": ["Press **Run Code** and read the summary line.", "Compare it word by word with the expected sentence.", "Look at what sits between each pair of + signs."],
 "expected": "Ada ordered 3 items for 45 dollars", "actual": "Adaordered3itemsfor45dollars",
 "broken": """
  const customer = "Ada";
  const count = 3;
  const total = 45;
  const summary = customer + "ordered" + count + "items" + "for" + total + "dollars";
  console.log(summary);
 """,
 "fixed": """
  const customer = "Ada";
  const count = 3;
  const total = 45;
  const summary = `${customer} ordered ${count} items for ${total} dollars`;
  console.log(summary);
 """,
 "hints": ["+ joins strings exactly as they are. Where would the spaces come from?", "None of the string pieces contains a space at its start or end.", "Use a template literal so the sentence is written once with its spaces: `${customer} ordered ${count} ...`."],
 "tests": [{"name": "Prints the readable summary", "kind": "output", "expect": ["Ada ordered 3 items for 45 dollars"]}, {"name": "summary has the right text", "kind": "value", "expr": "summary", "expect": "Ada ordered 3 items for 45 dollars"}],
 "rootCause": "String concatenation adds nothing between its operands. The pieces had no surrounding spaces, so the words ran together.",
 "prevention": ["Prefer template literals for sentences.", "Print the finished string while developing and read it as a customer would.", "Write a test that compares the exact text."]}

# ------------------------------------------------------------------ Lesson 8
L8 = {
 "number": 8,
 "openingQuestion": "Why might a shop's checkout show $0.30000000000000004 instead of $0.30, and how do professionals avoid it?",
 "objective": "Calculate with numbers using arithmetic operators, Math methods and rounding; recognise floating-point surprises, NaN and Infinity; and format money with toFixed.",
 "prerequisites": ["lesson-003", "lesson-006"], "estimatedMinutes": 45, "skills": ["values", "numbers"],
 "starter": {"code": "const price = 19.99;\nconst quantity = 3;\nconst total = price * quantity;\nconsole.log(total);\nconsole.log(total.toFixed(2));\n", "note": "The raw total has many decimals. `toFixed(2)` turns it into a string with exactly two decimals for display."},
 "beginner": [
  "JavaScript has one main number type for whole numbers and decimals. The operators are `+ - * /`, `%` (remainder) and `**` (power): `2 ** 3` is 8.",
  "Decimals are stored in binary, so some results are slightly off: `0.1 + 0.2` is `0.30000000000000004`. For money, round when you show the result, or calculate in cents (whole numbers).",
  "`Math` is a built-in toolbox: `Math.round`, `Math.floor` (down), `Math.ceil` (up), `Math.max`, `Math.min`, `Math.abs` and `Math.random()` (a random decimal from 0 up to, but not including, 1).",
  "Some calculations do not give a normal number. `NaN` means \"not a number\", for example `\"abc\" * 2`. Dividing by zero gives `Infinity`. Check results before you show them."
 ],
 "professional": [
  "Numbers are IEEE 754 double-precision floats: integers are exact up to `Number.MAX_SAFE_INTEGER` (2^53 − 1); beyond that use BigInt. Decimal fractions such as 0.1 have no exact binary representation.",
  "For currency, store integer minor units (cents) and convert for display, or use a decimal library. `toFixed` returns a string and uses round-half-to-even-like behaviour on binary values, so 1.005.toFixed(2) is \"1.00\".",
  "`NaN` is the only value not equal to itself; test with `Number.isNaN`. `Number.isInteger`, `Number.parseFloat` and `Intl.NumberFormat` (locale-aware currency formatting) are the professional tools.",
  "Operator precedence: `**` binds tighter than unary minus is not allowed (`-2 ** 2` is a SyntaxError); `* / %` before `+ -`. Increment operators `++`/`--` exist but are often avoided outside loops for clarity."
 ],
 "definitions": [
  {"term": "Number", "definition": "JavaScript's numeric type for whole numbers and decimals."},
  {"term": "Floating point", "definition": "The binary way decimals are stored, which makes some results slightly inexact."},
  {"term": "NaN", "definition": "\"Not a Number\": the result of a calculation that has no numeric answer."},
  {"term": "Math", "definition": "A built-in object with mathematical functions such as Math.round and Math.max."},
  {"term": "toFixed", "definition": "Formats a number as a string with a fixed number of decimals."},
  {"term": "Exponent operator (**)", "definition": "Raises a number to a power: `3 ** 2` is 9."}
 ],
 "visual": {"object": "object-005", "title": "Mathematical expression evaluator", "caption": "Try expressions with *, /, % and ** and see the grouping and each sub-result."},
 "examples": [
  EX("arithmetic", "Arithmetic operators", "The six operators cover most calculations. % gives the remainder, ** the power.", """
    console.log(7 + 2, 7 - 2, 7 * 2, 7 / 2);
    console.log(7 % 2);
    console.log(2 ** 10);
    console.log((7 + 3) / 2);
   """, ["9 5 14 3.5", "1", "1024", "5"], ["Using ^ for powers. In JavaScript ^ is bitwise XOR; use **."], "Use % to test whether 15 is divisible by 5 (the remainder is 0).", ["arithmetic", "remainder", "exponent"], "operators", "calculator"),
  EX("floating-point", "Floating-point surprises", "Binary decimals cause tiny errors. Round for display, or work in whole cents.", """
    console.log(0.1 + 0.2);
    console.log((0.1 + 0.2).toFixed(2));
    const priceCents = 1999;
    const totalCents = priceCents * 3;
    console.log(totalCents / 100);
   """, ["0.30000000000000004", "0.30", "59.97"], ["Comparing money with === after decimal arithmetic."], "Calculate 3 × 0.1 in cents and print the result in dollars.", ["floating point", "toFixed", "cents"], "floating point", "checkout", difficulty="intermediate"),
  EX("math-toolbox", "The Math toolbox", "Math methods round, compare and pick numbers.", """
    console.log(Math.round(4.5), Math.floor(4.9), Math.ceil(4.1));
    console.log(Math.max(12, 40, 7), Math.min(12, 40, 7));
    console.log(Math.abs(-15));
    const dice = Math.floor(Math.random() * 6) + 1;
    console.log(dice >= 1 && dice <= 6);
   """, ["5 4 5", "40 7", "15", "true"], ["Forgetting + 1, which gives dice values from 0 to 5."], "Simulate a coin flip: print 0 or 1 using Math.random and Math.floor.", ["Math", "rounding", "random"], "Math", "game"),
  EX("nan-and-infinity", "NaN and Infinity", "Some operations have no normal numeric result. Check with Number.isNaN before showing a value.", """
    const bad = "abc" * 2;
    console.log(bad);
    console.log(Number.isNaN(bad));
    console.log(10 / 0);
    console.log(NaN === NaN);
   """, ["NaN", "true", "Infinity", "false"], ["Testing `value === NaN`, which is always false."], "Print the result of `Math.sqrt(-1)` and check it with Number.isNaN.", ["NaN", "Infinity"], "NaN", "validation", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-price-display", "title": "Fix the price display", "objective": "Format a floating-point result for display.",
   "starter": """
    const price = 0.1;
    const quantity = 3;
    const total = price * quantity;
    console.log("Total: $" + total);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Total: $0.3", "Total: $0.30000000000000004", "Total: $0.30", "Total: $NaN"], "answer": 1, "explanation": "0.1 × 3 is not exact in binary floating point."},
   "instructions": ["Predict, then run.", "Use `toFixed(2)` so the output is `Total: $0.30`.", "Do not change price or quantity.", "Press **Run Tests**."],
   "sampleInput": "price 0.1, quantity 3", "expectedOutput": "Total: $0.30",
   "hints": ["Rounding should happen when the value is shown.", "toFixed(2) returns a string with two decimals.", "console.log(\"Total: $\" + total.toFixed(2));"],
   "solution": """
    const price = 0.1;
    const quantity = 3;
    const total = price * quantity;
    console.log("Total: $" + total.toFixed(2));
   """,
   "tests": [{"name": "Prints Total: $0.30", "kind": "output", "expect": ["Total: $0.30"]}, {"name": "Uses toFixed(2)", "kind": "check", "code": r"return /toFixed\(\s*2\s*\)/.test(__jspa.source)", "expectText": "toFixed(2) appears"}]},
  {"type": "B", "slug": "split-the-bill", "title": "Split the bill", "objective": "Use Math.ceil to split a bill fairly into cents.",
   "starter": """
    const bill = 100;
    const people = 3;
    // TODO: each person's share, rounded UP to the next cent
    const share = bill / people;
    console.log("Each pays:", share);
   """,
   "instructions": ["Work in cents: `bill * 100 / people`, round up with `Math.ceil`, then divide by 100.", "The output must be `Each pays: 33.34`.", "Press **Run Tests**."],
   "sampleInput": "bill 100, people 3", "expectedOutput": "Each pays: 33.34",
   "hints": ["33.333... rounded up to the next cent is 33.34.", "Math.ceil only rounds to whole numbers, so scale to cents first.", "const share = Math.ceil(bill * 100 / people) / 100;"],
   "solution": """
    const bill = 100;
    const people = 3;
    const share = Math.ceil(bill * 100 / people) / 100;
    console.log("Each pays:", share);
   """,
   "tests": [{"name": "Prints Each pays: 33.34", "kind": "output", "expect": ["Each pays: 33.34"]}, {"name": "share is 33.34", "kind": "value", "expr": "share", "expect": 33.34}, {"name": "Uses Math.ceil", "kind": "check", "code": r"return /Math\.ceil\(/.test(__jspa.source)", "expectText": "Math.ceil is used"}]},
  {"type": "C", "slug": "unit-converter", "title": "Temperature and distance converter", "objective": "Write formulas with the right precedence and round the results.",
   "starter": """
    // Convert 30 °C to Fahrenheit: F = C × 9 / 5 + 32
    // Convert 10 km to miles: miles = km × 0.621371, rounded to one decimal
   """,
   "instructions": ["Create `celsius` (30) and `km` (10).", "Print `86 °F` and `6.2 miles`, both calculated.", "Round the miles to one decimal with `Math.round(x * 10) / 10` or `toFixed(1)`.", "Press **Run Tests**."],
   "sampleInput": "celsius 30, km 10", "expectedOutput": "86 °F\n6.2 miles",
   "hints": ["Multiplication and division happen before + 32, which is what the formula needs.", "To round to one decimal: multiply by 10, round, divide by 10.", "const miles = Math.round(km * 0.621371 * 10) / 10;\nconsole.log(`${miles} miles`);"],
   "solution": """
    const celsius = 30;
    const km = 10;
    const fahrenheit = celsius * 9 / 5 + 32;
    const miles = Math.round(km * 0.621371 * 10) / 10;
    console.log(`${fahrenheit} °F`);
    console.log(`${miles} miles`);
   """,
   "tests": [{"name": "Prints both conversions", "kind": "output", "expect": ["86 °F", "6.2 miles"]}, {"name": "Inputs are the given values", "kind": "value", "expr": "[celsius, km]", "expect": [30, 10]}, {"name": "Results are calculated", "kind": "check", "code": r"return !/\b86\b/.test(__jspa.source) && !/6\.2\b/.test(__jspa.source)", "expectText": "86 and 6.2 are not typed directly"}]}
 ],
 "prediction": {"code": "console.log(10 % 3);\nconsole.log(Math.round(2.5));\nconsole.log(Math.floor(-2.5));\nconsole.log((1.25).toFixed(1));\n", "question": "What are the four lines?", "options": ["1, 3, -3, 1.3", "1, 2, -2, 1.2", "3, 3, -3, 1.3", "1, 3, -2, 1.3"], "answer": 0, "explanation": "10 % 3 is 1; Math.round rounds .5 up to 3; floor moves down to -3; 1.25 is exactly representable and toFixed(1) gives \"1.3\"."},
 "debugging": "debug-008",
 "scenario": {"title": "Splitting a restaurant bill", "text": "The Tip Calculator project divides a bill with a tip between friends. Rounding each share up to the next cent makes sure the restaurant is never short, and the tests check exactly this rule.", "code": "const total = 115;\nconst people = 3;\nconst share = Math.ceil(total * 100 / people) / 100;\nconsole.log(share);\n"},
 "quiz": [
  Q("q-008-1", "Predict the output", "What does this print?", ["8", "6", "9", "5"], 0, ["Correct: 2 × 2 × 2.", "That is 2 × 3.", "That is 3 ** 2.", "That is 2 + 3."], "console.log(2 ** 3);"),
  Q("q-008-2", "Concept", "Why is `0.1 + 0.2` not exactly 0.3?", ["A bug in the browser", "Decimals are stored in binary and some cannot be represented exactly", "The + operator rounds", "Numbers are strings"], 1, ["Every IEEE 754 language behaves the same way.", "Correct.", "+ does not round.", "They are numbers."]),
  Q("q-008-3", "Predict the output", "What does this print?", ["4", "5", "4.7", "5.0"], 0, ["Correct: floor always goes down.", "That would be Math.round or Math.ceil.", "floor removes the decimals.", "Not a string."], "console.log(Math.floor(4.7));"),
  Q("q-008-4", "Identify the bug", "This should check for an invalid result but never does. Why?", ["NaN cannot be stored", "NaN is never equal to anything, even itself", "=== only works with strings", "isNaN must be in capitals"], 1, ["NaN can be stored.", "Correct: use Number.isNaN(result).", "=== works with any values.", "The comparison is the problem."], 'const result = "x" * 2;\nif (result === NaN) console.log("invalid");'),
  Q("q-008-5", "Predict the output", "What type does toFixed return?", ["number", "string", "boolean", "undefined"], 1, ["It returns text for display.", "Correct: \"3.14\" is a string.", "Not a boolean.", "It always returns a value."], "console.log(typeof (3.14159).toFixed(2));"),
  Q("q-008-6", "Compare two solutions", "Which is safer for adding many prices?", ["Add the decimal prices and round at the end", "Convert to whole cents, add, then convert back", "Both are identical", "Use strings"], 1, ["Errors can accumulate, though rounding at display often hides them.", "Correct: integers are exact.", "Integer cents avoid binary decimal errors.", "Strings cannot be added numerically."])
 ],
 "summary": ["+ - * / % ** cover arithmetic; precedence follows maths.", "Decimal results can be slightly inexact: round for display or use cents.", "Math provides rounding, max/min, abs and random.", "NaN and Infinity signal impossible results; test NaN with Number.isNaN."],
 "relatedProject": "project-01", "next": "lesson-009",
 "prompts": [
  P("Concept explanation", "Floating point for beginners", "I saw 0.1 + 0.2 = 0.30000000000000004.", "Explain why with a simple analogy (like writing 1/3 in decimal).", "No binary maths beyond one example.", "I can explain why money uses cents.", "Give me two calculations to try in the playground that show the effect."),
  P("Code prediction", "Math method quiz", "I know round, floor, ceil, max, min and abs.", "Ask me eight questions, including negative numbers.", "Wait for my answers before explaining.", "Each has one exact answer.", "Explain floor versus round for negatives."),
  P("Debugging", "Wrong rounding", "My bill split gives 33.33 each, so the total is 99.99 instead of 100.", "Help me design a rounding rule that never undercharges.", "Hints only; I write the code.", "Shares add up to at least the bill.", "Suggest three bills and party sizes to test."),
  P("Exercise generation", "Number exercises", "I completed the converter exercise.", "Create two exercises using Math methods and toFixed with real-world contexts.", "Exact expected output, no functions yet.", "Each uses at least two Math methods.", "Include the expected output."),
  P("Code review", "Money handling review", "I wrote a script that totals five decimal prices with tax.", "Review where rounding happens and whether it is consistent.", "Do not rewrite; list problems with line numbers.", "Rounding happens once, at a clear point.", "Suggest a test case that would expose any problem.")
 ]
}
D8 = {"id": "debug-008", "slug": "discount-gives-nan", "lesson": "lesson-008", "level": 1, "category": "Type error", "title": "The discounted price shows NaN",
 "problem": "A sale page should show the price after a 20% discount: 80. It shows NaN.",
 "reproduce": ["Press **Run Code** and read the output.", "Log each variable used in the calculation.", "Find the first value that is not a number."],
 "expected": "Sale price: 80", "actual": "Sale price: NaN",
 "broken": """
  const price = 100;
  const discountPercent = "twenty";
  const salePrice = price - price * discountPercent / 100;
  console.log("Sale price:", salePrice);
 """,
 "fixed": """
  const price = 100;
  const discountPercent = 20;
  const salePrice = price - price * discountPercent / 100;
  console.log("Sale price:", salePrice);
 """,
 "hints": ["NaN spreads: one NaN anywhere in a calculation makes the whole result NaN.", "Log `price * discountPercent`. Which input is not a number?", "discountPercent holds the word \"twenty\". Store the number 20 instead."],
 "tests": [{"name": "Prints Sale price: 80", "kind": "output", "expect": ["Sale price: 80"]}, {"name": "salePrice is 80", "kind": "value", "expr": "salePrice", "expect": 80}],
 "rootCause": "Multiplying a number by a non-numeric string produces NaN, and every later operation that uses NaN also gives NaN.",
 "prevention": ["Store numbers as numbers, not words.", "Check inputs with Number.isNaN before calculating.", "Log intermediate results to find where NaN first appears."]}

# ------------------------------------------------------------------ Lesson 9
L9 = {
 "number": 9,
 "openingQuestion": "A form asks for an optional phone number. How should a program say \"no value\" without confusing it with an empty phone number or zero?",
 "objective": "Use booleans, understand truthy and falsy values, and tell undefined (not assigned) from null (deliberately empty).",
 "prerequisites": ["lesson-006"], "estimatedMinutes": 40, "skills": ["values", "booleans"],
 "starter": {"code": "const isLoggedIn = true;\nlet coupon;\nconst middleName = null;\nconsole.log(isLoggedIn, coupon, middleName);\n", "note": "A declared variable without a value is undefined. null is a value you choose on purpose to mean \"nothing\"."},
 "beginner": [
  "A **boolean** has only two values: `true` and `false`. Comparisons produce booleans: `5 > 3` is true, `cartTotal === 0` is true or false.",
  "`undefined` means a value was never given: a variable declared without a value, or a missing property. `null` means \"empty on purpose\": the program decided there is no value.",
  "Every value is either **truthy** or **falsy** when JavaScript needs a yes/no answer. The falsy values are `false`, `0`, `\"\"` (empty string), `null`, `undefined` and `NaN`. Everything else, including `\"0\"` and `\"false\"`, is truthy.",
  "`Boolean(value)` shows whether a value is truthy, and `!value` flips it. This matters for checks such as \"did the user type anything?\""
 ],
 "professional": [
  "`typeof undefined` is \"undefined\" but `typeof null` is \"object\" for historical reasons. Check for null with `value === null`, and for either with `value == null` (one of the few accepted uses of loose equality).",
  "Truthiness is a convenience with traps: `0` and `\"\"` are often valid data. Prefer explicit checks (`count === 0`, `text.length === 0`) or the nullish coalescing operator `??`, which only falls back on null or undefined.",
  "APIs differ: missing object properties read as undefined, DOM lookups return null, JSON has null but no undefined (undefined properties are dropped by JSON.stringify).",
  "Name booleans as yes/no questions: `isValid`, `hasStock`, `canCheckout`. Avoid double negatives such as `isNotDisabled`."
 ],
 "definitions": [
  {"term": "Boolean", "definition": "A value that is either true or false."},
  {"term": "undefined", "definition": "The value of something that has not been given a value."},
  {"term": "null", "definition": "A value that means \"intentionally empty\"."},
  {"term": "Truthy", "definition": "A value that counts as true in a condition."},
  {"term": "Falsy", "definition": "A value that counts as false: false, 0, \"\", null, undefined and NaN."},
  {"term": "Logical NOT (!)", "definition": "Flips a value's truthiness: `!true` is false."}
 ],
 "visual": {"object": "object-002", "title": "Data type inspector", "caption": "Inspect true, null, undefined, 0 and \"\" and compare their types and truthiness."},
 "examples": [
  EX("booleans-from-comparisons", "Booleans from comparisons", "Comparisons answer yes/no questions with true or false.", """
    const stock = 4;
    const ordered = 6;
    const hasEnough = stock >= ordered;
    console.log(hasEnough);
    console.log(stock > 0);
    console.log(typeof hasEnough);
   """, ["false", "true", "boolean"], ["Storing \"true\" in quotes, which is a string, not a boolean."], "Create isFreeShipping that is true when a total of 60 is at least 50.", ["booleans", "comparison"], "booleans", "inventory"),
  EX("undefined-vs-null", "undefined versus null", "undefined appears when nothing was assigned; null is assigned on purpose.", """
    let nickname;
    const fax = null;
    console.log(nickname);
    console.log(fax);
    console.log(typeof nickname, typeof fax);
    const user = { name: "Ada" };
    console.log(user.email);
   """, ["undefined", "null", "undefined object", "undefined"], ["Assuming typeof null is \"null\"; it is \"object\"."], "Set fax to \"555-0100\" and run again.", ["undefined", "null", "typeof"], "null and undefined", "user profile"),
  EX("truthy-falsy", "Truthy and falsy", "Boolean(x) shows how a value behaves in a condition. Only six values are falsy.", """
    console.log(Boolean(0), Boolean(""), Boolean(null), Boolean(undefined), Boolean(NaN));
    console.log(Boolean(42), Boolean("0"), Boolean("false"), Boolean(" "));
    console.log(!0, !"hello");
   """, ["false false false false false", "true true true true", "true false"], ["Believing \"0\" or \"false\" are falsy; non-empty strings are truthy."], "Check Boolean([]) and Boolean({}). Are empty lists truthy?", ["truthy", "falsy", "Boolean"], "truthiness", "validation", difficulty="intermediate"),
  EX("zero-is-data", "When 0 is a real value", "A quantity of 0 is valid data, but a truthiness check treats it as missing. ?? only replaces null and undefined.", """
    const quantity = 0;
    console.log(quantity || "not set");
    console.log(quantity ?? "not set");
    let note;
    console.log(note ?? "no note");
   """, ["not set", "0", "no note"], ["Using || for defaults when 0 or an empty string is allowed."], "Try quantity = null with both lines.", ["nullish coalescing", "falsy"], "??", "shopping", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "is-it-truthy", "title": "Predict truthiness", "objective": "Explore which values are truthy and falsy.",
   "starter": """
    const values = [0, "0", "", "hello", null, 7];
    console.log(Boolean(values[0]));
    console.log(Boolean(values[1]));
   """,
   "prediction": {"question": "What do the two lines print?", "options": ["false false", "false true", "true true", "true false"], "answer": 1, "explanation": "0 is falsy; \"0\" is a non-empty string, so it is truthy."},
   "instructions": ["Predict, then run.", "Add four more console.log lines so all six values are checked, in order.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "false\ntrue\nfalse\ntrue\nfalse\ntrue",
   "hints": ["Index 2 is the empty string, index 4 is null.", "Copy the pattern: Boolean(values[2]) and so on up to index 5.", "console.log(Boolean(values[5]));"],
   "solution": """
    const values = [0, "0", "", "hello", null, 7];
    console.log(Boolean(values[0]));
    console.log(Boolean(values[1]));
    console.log(Boolean(values[2]));
    console.log(Boolean(values[3]));
    console.log(Boolean(values[4]));
    console.log(Boolean(values[5]));
   """,
   "tests": [{"name": "Six truthiness results", "kind": "output", "expect": ["false", "true", "false", "true", "false", "true"]}]},
  {"type": "B", "slug": "checkout-flags", "title": "Checkout flags", "objective": "Create well-named boolean variables from comparisons.",
   "starter": """
    const cartTotal = 72;
    const itemsInCart = 3;
    // TODO: isEmpty is true when there are no items
    const isEmpty = false;
    // TODO: hasFreeShipping is true when the total is at least 50
    const hasFreeShipping = false;
    console.log("Empty:", isEmpty, "Free shipping:", hasFreeShipping);
   """,
   "instructions": ["Replace each `false` with a comparison.", "The output must be `Empty: false Free shipping: true`.", "Press **Run Tests**."],
   "sampleInput": "cartTotal 72, itemsInCart 3", "expectedOutput": "Empty: false Free shipping: true",
   "hints": ["A comparison such as `itemsInCart === 0` already gives true or false.", "Free shipping uses `>=` with 50.", "const hasFreeShipping = cartTotal >= 50;"],
   "solution": """
    const cartTotal = 72;
    const itemsInCart = 3;
    const isEmpty = itemsInCart === 0;
    const hasFreeShipping = cartTotal >= 50;
    console.log("Empty:", isEmpty, "Free shipping:", hasFreeShipping);
   """,
   "tests": [{"name": "Prints the two flags", "kind": "output", "expect": ["Empty: false Free shipping: true"]}, {"name": "Flags come from comparisons", "kind": "check", "code": r"return /isEmpty\s*=\s*itemsInCart\s*===?\s*0/.test(__jspa.source) && /hasFreeShipping\s*=\s*cartTotal\s*>=\s*50/.test(__jspa.source)", "expectText": "isEmpty = itemsInCart === 0; hasFreeShipping = cartTotal >= 50"}]},
  {"type": "C", "slug": "profile-defaults", "title": "Profile defaults", "objective": "Use ?? to supply defaults without losing valid zero values.",
   "starter": """
    const savedTheme = null;
    const savedFontSize = 0;      // 0 means "use the smallest size": a real choice
    let savedLanguage;            // never set
   """,
   "instructions": ["Create `theme` (default \"light\"), `fontSize` (default 16) and `language` (default \"en\") from the saved values using `??`.", "Print `light 0 en`.", "Press **Run Tests**."],
   "sampleInput": "savedTheme null, savedFontSize 0, savedLanguage undefined", "expectedOutput": "light 0 en",
   "hints": ["?? keeps the left value unless it is null or undefined.", "|| would wrongly replace 0 with 16.", "const fontSize = savedFontSize ?? 16;"],
   "solution": """
    const savedTheme = null;
    const savedFontSize = 0;
    let savedLanguage;
    const theme = savedTheme ?? "light";
    const fontSize = savedFontSize ?? 16;
    const language = savedLanguage ?? "en";
    console.log(theme, fontSize, language);
   """,
   "tests": [{"name": "Prints light 0 en", "kind": "output", "expect": ["light 0 en"]}, {"name": "fontSize keeps 0", "kind": "value", "expr": "fontSize", "expect": 0}, {"name": "Uses ??", "kind": "check", "code": r"return (__jspa.source.match(/\?\?/g) || []).length >= 3", "expectText": "three ?? defaults"}]}
 ],
 "prediction": {"code": "let a;\nconst b = null;\nconsole.log(a);\nconsole.log(b ?? \"empty\");\nconsole.log(Boolean(\"false\"));\n", "question": "What three lines are printed?", "options": ["undefined, empty, true", "null, empty, false", "undefined, null, false", "An error, a is not defined"], "answer": 0, "explanation": "a is declared but not assigned; ?? replaces null; \"false\" is a non-empty string, so truthy."},
 "debugging": "debug-009",
 "scenario": {"title": "Optional form fields", "text": "Sign-up forms are full of optional values. Treating \"not answered\" (null), \"not asked\" (undefined) and \"answered zero\" (0) the same way leads to wrong defaults, which is why careful code uses ?? and explicit checks.", "code": "const age = 0;\nconsole.log(age || \"not given\");\nconsole.log(age ?? \"not given\");\n"},
 "quiz": [
  Q("q-009-1", "Concept", "Which value is falsy?", ['"0"', '" "', "0", '"false"'], 2, ["A non-empty string is truthy.", "A space is a character, so truthy.", "Correct.", "A non-empty string is truthy."]),
  Q("q-009-2", "Predict the output", "What does this print?", ["null", "undefined", "0", "An error"], 1, ["Nothing was assigned.", "Correct: declared but not assigned.", "Not 0.", "Declared variables can be read."], "let total;\nconsole.log(total);"),
  Q("q-009-3", "Predict the output", "What does this print?", ["\"null\"", "\"object\"", "\"undefined\"", "\"empty\""], 1, ["A historical quirk makes it \"object\".", "Correct.", "That is typeof undefined.", "No such type."], "console.log(typeof null);"),
  Q("q-009-4", "Identify the bug", "A quantity of 0 shows as 1. Why?", ["0 is not a number", "|| treats 0 as falsy and uses the default", "1 is the minimum quantity", "quantity must be let"], 1, ["0 is a number.", "Correct: use ?? to keep 0.", "That is not what the code says.", "The declaration is fine."], "const quantity = 0;\nconsole.log(quantity || 1);"),
  Q("q-009-5", "Predict the output", "What does this print?", ["true", "false", "undefined", "NaN"], 0, ["Correct: !0 is true because 0 is falsy.", "! flips the truthiness of 0.", "! always gives a boolean.", "! gives a boolean."], "console.log(!0);"),
  Q("q-009-6", "Concept", "Which name is best for a boolean?", ["stock", "hasStock", "stockFlagValue", "notOutOfStock"], 1, ["Sounds like a number.", "Correct: reads as a yes/no question.", "Wordy and unclear.", "Double negatives are hard to read."])
 ],
 "summary": ["Booleans are true or false; comparisons produce them.", "undefined means not assigned; null means empty on purpose.", "Six values are falsy: false, 0, \"\", null, undefined, NaN.", "Use ?? for defaults when 0 or \"\" are valid values."],
 "relatedProject": "project-09", "next": "lesson-010",
 "prompts": [
  P("Concept explanation", "null versus undefined", "I mix up null and undefined.", "Explain the difference with a form-filling analogy and three code examples.", "Beginner level.", "I can say which one a program will produce in common cases.", "Give me four snippets to classify."),
  P("Code prediction", "Truthiness drill", "I know the six falsy values.", "Ask me ten Boolean(...) questions including tricky strings.", "Wait for my answers.", "Each has one answer.", "Explain each one I miss."),
  P("Debugging", "Default replaced my zero", "A setting of 0 keeps turning into the default value.", "Help me find the operator that causes it.", "Questions first, then a hint.", "I can explain || versus ??.", "Suggest a test with 0, \"\" and null."),
  P("Exercise generation", "Boolean flags", "I finished the checkout flags exercise.", "Create two exercises that build well-named booleans from comparisons.", "Fictional shop or library data, exact expected output.", "Each needs at least three flags.", "Include expected output."),
  P("Code review", "Boolean naming review", "I have six boolean variables in my script.", "Review their names and suggest yes/no question names.", "Keep the logic; rename only.", "Every boolean reads as a question.", "List old → new names.")
 ]
}
D9 = {"id": "debug-009", "slug": "free-items-become-one", "lesson": "lesson-009", "level": 1, "category": "Logic error", "title": "Free samples turn into one item",
 "problem": "A sample order has a quantity of 0 (the customer removed it). The packing list should say `Quantity: 0`, but it shows `Quantity: 1`.",
 "reproduce": ["Press **Run Code**.", "Log `quantity` before the default is applied.", "Ask which values the default operator replaces."],
 "expected": "Quantity: 0", "actual": "Quantity: 1",
 "broken": """
  const quantity = 0;
  const shown = quantity || 1;
  console.log("Quantity:", shown);
 """,
 "fixed": """
  const quantity = 0;
  const shown = quantity ?? 1;
  console.log("Quantity:", shown);
 """,
 "hints": ["quantity really is 0; the change happens on line 2.", "|| uses the right side whenever the left side is falsy. Is 0 falsy?", "Use ?? which only replaces null and undefined."],
 "tests": [{"name": "Prints Quantity: 0", "kind": "output", "expect": ["Quantity: 0"]}, {"name": "shown keeps 0", "kind": "value", "expr": "shown", "expect": 0}],
 "rootCause": "The logical OR operator returns its right operand when the left is falsy. 0 is falsy, so a valid quantity was replaced by the default.",
 "prevention": ["Use ?? for defaults when 0, \"\" or false are valid.", "Test default logic with 0 and the empty string.", "Name the rule: \"default only when missing\"."]}

# ------------------------------------------------------------------ Lesson 10
L10 = {
 "number": 10,
 "openingQuestion": "Everything a user types into a web form arrives as text. How does \"25\" become the number 25 you can calculate with?",
 "objective": "Check types with typeof, convert explicitly with Number, String and Boolean, parse with parseInt and parseFloat, and predict implicit conversions.",
 "prerequisites": ["lesson-007", "lesson-008", "lesson-009"], "estimatedMinutes": 45, "skills": ["values", "types"],
 "starter": {"code": "const typed = \"25\";\nconsole.log(typed + 5);\nconsole.log(Number(typed) + 5);\nconsole.log(typeof typed, typeof Number(typed));\n", "note": "Text plus a number joins text. Convert first with Number() to calculate."},
 "beginner": [
  "`typeof` tells you a value's type: \"number\", \"string\", \"boolean\", \"undefined\", \"object\" (also for null and arrays) or \"function\".",
  "Convert on purpose: `Number(\"25\")` is 25, `String(25)` is \"25\", `Boolean(\"\")` is false. When text is not a valid number, Number gives `NaN`.",
  "`parseInt(\"42px\")` reads digits from the start and stops at the first non-digit, giving 42. `parseFloat(\"3.5kg\")` gives 3.5. Number(\"42px\") would be NaN, because Number needs the whole text to be a number.",
  "JavaScript also converts **implicitly**: `\"5\" * 2` is 10, but `\"5\" + 2` is \"52\" because + prefers joining text. Explicit conversion makes your intention clear and avoids surprises."
 ],
 "professional": [
  "Implicit coercion follows the abstract operations ToNumber, ToString, ToPrimitive and ToBoolean. `+` performs string concatenation if either operand becomes a string after ToPrimitive; other arithmetic operators use ToNumber.",
  "`Number(\"\")` and `Number(\" \")` are 0, `Number(null)` is 0 and `Number(undefined)` is NaN: empty form fields therefore need explicit checks before conversion.",
  "Always pass a radix to parseInt (`parseInt(x, 10)`) in code that may see leading zeros or hex prefixes. Unary plus (`+x`) is a terse Number conversion, common in codebases but less readable to beginners.",
  "For type checks use `typeof` for primitives, `Array.isArray` for arrays and `value === null` for null. Validation libraries and TypeScript move many of these checks to the boundary of the program."
 ],
 "definitions": [
  {"term": "typeof", "definition": "An operator that returns the type name of a value as a string."},
  {"term": "Type conversion", "definition": "Changing a value from one type to another, such as text to number."},
  {"term": "Implicit coercion", "definition": "A conversion JavaScript performs automatically, such as \"5\" * 2 → 10."},
  {"term": "parseInt / parseFloat", "definition": "Read a whole number / decimal from the start of a string."},
  {"term": "Number()", "definition": "Converts a value to a number, or NaN if the whole value is not numeric."}
 ],
 "visual": {"object": "object-006", "title": "Type conversion explorer", "caption": "Type any value and compare Number, parseInt, parseFloat, String, Boolean and unary + side by side."},
 "examples": [
  EX("typeof-everything", "typeof every kind of value", "typeof returns a string naming the type. Note the two quirks: null and arrays are \"object\".", """
    console.log(typeof 42);
    console.log(typeof "42");
    console.log(typeof true);
    console.log(typeof undefined);
    console.log(typeof null);
    console.log(typeof [1, 2]);
    console.log(Array.isArray([1, 2]));
   """, ["number", "string", "boolean", "undefined", "object", "object", "true"], ["Using typeof to detect arrays."], "Print typeof for a template literal and for NaN.", ["typeof", "Array.isArray"], "typeof", "console program"),
  EX("explicit-conversion", "Explicit conversion", "Number, String and Boolean convert on purpose.", """
    console.log(Number("25") + 5);
    console.log(Number("12.5"));
    console.log(Number("abc"));
    console.log(Number(""));
    console.log(String(99) + "!");
    console.log(Boolean("yes"), Boolean(0));
   """, ["30", "12.5", "NaN", "0", "99!", "true false"], ["Forgetting that Number(\"\") is 0, so an empty field looks like a valid number."], "Convert \"  7 \" with Number. Are spaces allowed?", ["Number", "String", "Boolean"], "conversion", "form input"),
  EX("parse-functions", "parseInt and parseFloat", "The parse functions read a number from the start of text and stop at the first character that does not fit.", """
    console.log(parseInt("42px", 10));
    console.log(parseFloat("3.75kg"));
    console.log(parseInt("3.75", 10));
    console.log(Number("42px"));
    console.log(parseInt("px42", 10));
   """, ["42", "3.75", "3", "NaN", "NaN"], ["Using parseInt for prices and losing the cents."], "Read the number from \"Size: 10\". Why does parseInt fail?", ["parseInt", "parseFloat"], "parsing", "measurements", difficulty="intermediate"),
  EX("implicit-coercion", "Implicit coercion", "Arithmetic operators other than + convert text to numbers; + joins if either side is text.", """
    console.log("6" * "2");
    console.log("6" - 2);
    console.log("6" + 2);
    console.log(true + 1);
    console.log("3" * "abc");
   """, ["12", "4", "62", "2", "NaN"], ["Relying on implicit conversion where a reader cannot tell what was intended."], "Rewrite line 3 so it prints 8.", ["coercion"], "coercion", "console program", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-form-total", "title": "Fix the form total", "objective": "Convert text input before calculating.",
   "starter": """
    // Values from two form fields always arrive as strings.
    const adults = "2";
    const children = "3";
    const tickets = adults + children;
    console.log("Tickets:", tickets);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Tickets: 5", "Tickets: 23", "Tickets: NaN", "An error"], "answer": 1, "explanation": "Two strings joined with + give \"23\"."},
   "instructions": ["Predict, then run.", "Convert both values with `Number()` so the program prints `Tickets: 5`.", "Leave the two string constants unchanged.", "Press **Run Tests**."],
   "sampleInput": "\"2\" and \"3\"", "expectedOutput": "Tickets: 5",
   "hints": ["+ joins strings. Make both sides numbers first.", "Number(adults) gives 2.", "const tickets = Number(adults) + Number(children);"],
   "solution": """
    const adults = "2";
    const children = "3";
    const tickets = Number(adults) + Number(children);
    console.log("Tickets:", tickets);
   """,
   "tests": [{"name": "Prints Tickets: 5", "kind": "output", "expect": ["Tickets: 5"]}, {"name": "tickets is the number 5", "kind": "value", "expr": "tickets", "expect": 5}, {"name": "Inputs stay strings", "kind": "value", "expr": "[typeof adults, typeof children]", "expect": ["string", "string"]}]},
  {"type": "B", "slug": "read-the-measurements", "title": "Read the measurements", "objective": "Choose parseInt or parseFloat for text with units.",
   "starter": """
    const widthText = "120cm";
    const weightText = "2.5kg";
    // TODO: width = the whole number from widthText
    const width = widthText;
    // TODO: weight = the decimal number from weightText
    const weight = weightText;
    console.log(`Width ${width}, weight ${weight}`);
    console.log(typeof width, typeof weight);
   """,
   "instructions": ["Complete both TODOs.", "Use `parseInt(..., 10)` for the width and `parseFloat` for the weight.", "The output must be `Width 120, weight 2.5` and `number number`.", "Press **Run Tests**."],
   "sampleInput": "\"120cm\", \"2.5kg\"", "expectedOutput": "Width 120, weight 2.5\nnumber number",
   "hints": ["Number(\"120cm\") is NaN because of the letters.", "parseInt stops at the first letter; parseFloat keeps the decimals.", "const weight = parseFloat(weightText);"],
   "solution": """
    const widthText = "120cm";
    const weightText = "2.5kg";
    const width = parseInt(widthText, 10);
    const weight = parseFloat(weightText);
    console.log(`Width ${width}, weight ${weight}`);
    console.log(typeof width, typeof weight);
   """,
   "tests": [{"name": "Prints the values and types", "kind": "output", "expect": ["Width 120, weight 2.5", "number number"]}, {"name": "width and weight are numbers", "kind": "value", "expr": "[width, weight]", "expect": [120, 2.5]}]},
  {"type": "C", "slug": "validate-age-field", "title": "Validate an age field", "objective": "Convert, then check for NaN and empty input.",
   "starter": """
    const inputs = ["34", "", "abc", "17"];
    // For each input, print one line as described in the instructions.
   """,
   "instructions": ["For each of the four inputs (index 0 to 3), print one line.", "Empty text → `empty`. Not a number → `not a number`. Otherwise → `age N`.", "Expected: `age 34`, `empty`, `not a number`, `age 17`.", "Use Number() and Number.isNaN. (You can repeat the check four times; loops come in Lesson 16.)", "Press **Run Tests**."],
   "sampleInput": "\"34\", \"\", \"abc\", \"17\"", "expectedOutput": "age 34\nempty\nnot a number\nage 17",
   "hints": ["Check for the empty string first: Number(\"\") is 0, not NaN.", "Use a conditional expression: `text === \"\" ? \"empty\" : ...` (preview of Lesson 14) or if/else (Lesson 13).", "const t = inputs[0];\nconsole.log(t === \"\" ? \"empty\" : Number.isNaN(Number(t)) ? \"not a number\" : `age ${Number(t)}`);"],
   "solution": """
    const inputs = ["34", "", "abc", "17"];
    function describe(text) {
      if (text === "") return "empty";
      const age = Number(text);
      if (Number.isNaN(age)) return "not a number";
      return `age ${age}`;
    }
    console.log(describe(inputs[0]));
    console.log(describe(inputs[1]));
    console.log(describe(inputs[2]));
    console.log(describe(inputs[3]));
   """,
   "tests": [{"name": "Prints four validation results", "kind": "output", "expect": ["age 34", "empty", "not a number", "age 17"]}, {"name": "Uses Number.isNaN", "kind": "check", "code": r"return /Number\.isNaN\(|isNaN\(/.test(__jspa.source)", "expectText": "a NaN check is present"}]}
 ],
 "prediction": {"code": "console.log(\"10\" - 4);\nconsole.log(\"10\" + 4);\nconsole.log(Number(\"10px\"));\nconsole.log(parseInt(\"10px\", 10));\n", "question": "What four lines are printed?", "options": ["6, 104, NaN, 10", "6, 14, 10, 10", "104, 104, NaN, 10", "6, 104, 10, NaN"], "answer": 0, "explanation": "- converts to numbers; + joins text; Number needs the whole string to be numeric; parseInt stops at p."},
 "debugging": "debug-010",
 "scenario": {"title": "Form fields are text", "text": "The Tip Calculator reads the bill, tip percentage and number of people from input fields. Their values are strings, so the project converts them with Number() and checks for NaN before any calculation.", "code": "const billText = \"80\";\nconst bill = Number(billText);\nconsole.log(Number.isNaN(bill) ? \"invalid\" : bill * 1.15);\n"},
 "quiz": [
  Q("q-010-1", "Predict the output", "What does this print?", ["8", "53", "NaN", "\"53\""], 1, ["+ with a string joins.", "Correct.", "Joining does not give NaN.", "The console shows strings without quotes."], 'console.log("5" + 3);'),
  Q("q-010-2", "Predict the output", "What does this print?", ["NaN", "0", "undefined", "An error"], 1, ["Surprisingly, empty text converts to 0.", "Correct: Number(\"\") is 0.", "Number always returns a number.", "No error."], 'console.log(Number(""));'),
  Q("q-010-3", "Concept", "Which converts \"19.99\" to a number without losing the cents?", ['parseInt("19.99", 10)', 'parseFloat("19.99")', 'String("19.99")', 'Boolean("19.99")'], 1, ["parseInt stops at the dot: 19.", "Correct.", "That keeps it a string.", "That gives true."]),
  Q("q-010-4", "Predict the output", "What does this print?", ["array", "object", "list", "undefined"], 1, ["There is no \"array\" type name.", "Correct: use Array.isArray to detect arrays.", "No such type.", "Arrays are values."], "console.log(typeof [1, 2, 3]);"),
  Q("q-010-5", "Identify the bug", "Why does this print 1050 instead of 60?", ["The numbers are too big", "price is a string, so + joins the text", "Math is needed for addition", "The variable names are wrong"], 1, ["Size is not the issue.", "Correct: convert with Number(price).", "+ adds numbers.", "Names are fine."], 'const price = "10";\nconsole.log(price + 50);'),
  Q("q-010-6", "Compare two solutions", "Both read a quantity from text. Which is clearer to a reader?", ["const q = +text;", "const q = Number(text);", "Both are equally clear to beginners", "Neither converts"], 1, ["Works, but the unary + is easy to miss.", "Correct: the intent is explicit.", "Number() states the intent.", "Both convert."])
 ],
 "summary": ["typeof names a value's type; arrays and null report \"object\".", "Convert on purpose with Number, String and Boolean.", "parseInt and parseFloat read numbers from the start of text.", "+ joins text; other arithmetic converts to numbers. Check for NaN and empty input."],
 "relatedProject": "project-01", "next": "lesson-011",
 "prompts": [
  P("Concept explanation", "Explicit versus implicit conversion", "I am learning type conversion.", "Explain explicit and implicit conversion with six short examples.", "Beginner level, no objects.", "I can predict + and - with mixed types.", "End with four snippets to predict."),
  P("Code prediction", "Coercion puzzles", "I know Number, parseInt and parseFloat.", "Give me eight conversion expressions to evaluate.", "Include empty strings and units like px. Wait for answers.", "Each has one answer.", "Explain any I miss."),
  P("Debugging", "Text instead of numbers", "My form total prints 2050 instead of 70.", "Help me trace which values are strings.", "Ask me to log typeof for each value.", "I find and convert the strings myself.", "Suggest one test for empty input."),
  P("Exercise generation", "Input validation drills", "I finished the age validation exercise.", "Create two validation exercises for text inputs (price, quantity).", "Exact expected output for each input.", "Each handles empty, invalid and valid input.", "Include expected output."),
  P("Code review", "Conversion review", "My script reads five form values and calculates a total.", "Review where conversions happen and suggest converting once at input.", "No rewrites; list issues.", "Each value is converted exactly once.", "Point out any missing NaN check.")
 ]
}
D10 = {"id": "debug-010", "slug": "ticket-count-2010", "lesson": "lesson-010", "level": 1, "category": "Type error", "title": "The booking shows 2010 tickets",
 "problem": "A booking form adds adult and child tickets. A family of 20 adults and 10 children should see 30 tickets, but the summary says 2010.",
 "reproduce": ["Press **Run Code**.", "Log `typeof adults` and `typeof children`.", "Think about what + does with text."],
 "expected": "Total tickets: 30", "actual": "Total tickets: 2010",
 "broken": """
  const adults = "20";    // from an input field
  const children = "10";  // from an input field
  const total = adults + children;
  console.log("Total tickets:", total);
 """,
 "fixed": """
  const adults = "20";
  const children = "10";
  const total = Number(adults) + Number(children);
  console.log("Total tickets:", total);
 """,
 "hints": ["2010 is the two inputs written next to each other.", "Both values are strings, and + joins strings.", "Convert both with Number() before adding."],
 "tests": [{"name": "Prints Total tickets: 30", "kind": "output", "expect": ["Total tickets: 30"]}, {"name": "total is the number 30", "kind": "value", "expr": "total", "expect": 30}],
 "rootCause": "Form values are strings. The + operator concatenates when either operand is a string, so \"20\" + \"10\" is \"2010\".",
 "prevention": ["Convert input values once, right after reading them.", "Log typeof when a total looks like two numbers glued together.", "Test the calculation with values read as strings."]}

if __name__ == "__main__":
    for L in (L6, L7, L8, L9, L10): write_lesson(L)
    for D in (D6, D7, D8, D9, D10): write_debug(D)
    print("module 2 written")
