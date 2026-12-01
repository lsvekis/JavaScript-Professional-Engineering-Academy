"""Module 10 · Scope and JavaScript Behavior (Lessons 46–50)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

# ------------------------------------------------------------------ Lesson 46
L46 = {
 "number": 46,
 "openingQuestion": "Two functions both use a variable called total. Why don't they overwrite each other?",
 "objective": "Explain global, function and block scope, predict which variable a name refers to, and keep variables in the smallest scope that needs them.",
 "prerequisites": ["lesson-016", "lesson-021"], "estimatedMinutes": 40, "skills": ["scope"],
 "starter": {"code": "const appName = \"Shop\";\nfunction checkout() {\n  const total = 40;\n  if (total > 30) {\n    const message = \"Free delivery\";\n    console.log(appName, total, message);\n  }\n}\ncheckout();\n", "note": "appName is global, total belongs to the function, and message exists only inside the if block."},
 "beginner": [
  "**Scope** is the part of a program where a variable can be used.",
  "**Global scope**: variables declared outside every function and block can be read anywhere.",
  "**Function scope**: variables declared inside a function exist only while that function runs and cannot be seen outside it.",
  "**Block scope**: `let` and `const` declared inside `{ }` (an if, a loop, or a bare block) exist only inside that block. Using them outside gives a ReferenceError."
 ],
 "professional": [
  "`var` ignores blocks and is scoped to the whole function (or the global scope), which is why modern code uses `let` and `const`.",
  "An inner variable with the same name as an outer one **shadows** it: inside the block, the name refers to the inner variable only.",
  "Assigning to an undeclared name throws a ReferenceError in strict mode (and in modules and classes). In old sloppy-mode scripts it silently created a global.",
  "Keep variables in the narrowest scope: fewer names are visible at each line, which reduces accidental reuse and makes code easier to move."
 ],
 "definitions": [
  {"term": "Scope", "definition": "The region of code where a variable is visible."},
  {"term": "Global scope", "definition": "The outermost scope, visible to all code."},
  {"term": "Function scope", "definition": "Variables visible only inside the function that declares them."},
  {"term": "Block scope", "definition": "let and const visible only inside the { } block that declares them."},
  {"term": "Shadowing", "definition": "An inner variable hiding an outer variable with the same name."}
 ],
 "visual": {"object": "object-033", "title": "Scope chain explorer", "caption": "Step through nested functions and blocks and see which scope each name is found in."},
 "examples": [
  EX("function-scope", "Function scope", "Each call has its own local variables.", """
    function addTax(price) {
      const rate = 0.2;
      return price + price * rate;
    }
    console.log(addTax(10));
    console.log(typeof rate);
   """, ["12", "undefined"], ["Expecting to read rate outside the function."], "Add a second function that also declares rate = 0.1 and call both.", ["function scope"], "local variables", "tax calculator"),
  EX("block-scope", "Block scope", "let and const stay inside their block.", """
    const scores = [72, 95];
    for (const s of scores) {
      const grade = s >= 90 ? "A" : "B";
      console.log(s, grade);
    }
    try {
      console.log(grade);
    } catch (e) {
      console.log(e.name);
    }
   """, ["72 B", "95 A", "ReferenceError"], ["Declaring a variable inside a loop and expecting it after the loop."], "Collect the grades in an array declared before the loop.", ["block scope"], "block scope", "grade report"),
  EX("shadowing", "Shadowing", "The inner name hides the outer one inside its block.", """
    const status = "global";
    function show() {
      const status = "function";
      {
        const status = "block";
        console.log(status);
      }
      console.log(status);
    }
    show();
    console.log(status);
   """, ["block", "function", "global"], ["Reusing a name and then being surprised which value is read."], "Rename the inner variables so nothing is shadowed.", ["shadowing"], "shadowing", "status banner", difficulty="intermediate"),
  EX("var-vs-let", "var ignores blocks", "var is function-scoped; let is block-scoped.", """
    function demo() {
      if (true) {
        var a = "var";
        let b = "let";
      }
      console.log(a);
      console.log(typeof b);
    }
    demo();
   """, ["var", "undefined"], ["Using var in loops and blocks and leaking values out of them."], "Change var to let and run again.", ["var", "let"], "var and let", "legacy code", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-out-of-scope", "title": "Fix the out-of-scope variable", "objective": "Declare a variable in the scope where it is needed.",
   "starter": """
    const prices = [4, 6, 10];
    for (const p of prices) {
      let total = 0;
      total += p;
    }
    console.log(typeof total === "undefined" ? "no total" : total);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["20", "10", "no total", "An error"], "answer": 2, "explanation": "total is declared inside the loop block, so it does not exist after the loop."},
   "instructions": ["Predict, then run.", "Move the declaration so the program prints `20`.", "Press **Run Tests**."],
   "sampleInput": "[4, 6, 10]", "expectedOutput": "20",
   "hints": ["Where does total exist?", "It is also reset to 0 on every pass.", "Declare let total = 0 before the loop."],
   "solution": """
    const prices = [4, 6, 10];
    let total = 0;
    for (const p of prices) {
      total += p;
    }
    console.log(typeof total === "undefined" ? "no total" : total);
   """,
   "tests": [{"name": "Prints 20", "kind": "output", "expect": ["20"]}]},
  {"type": "B", "slug": "predict-shadowing", "title": "Untangle shadowing", "objective": "Rename shadowed variables so each value is clear.",
   "starter": """
    const discount = 5;
    function price(base) {
      const discount = 10;
      return base - discount;
    }
    console.log(price(50), discount);
   """,
   "instructions": ["The function should use the outer discount of 5, plus an extra member discount of 10.", "Rename the inner variable to `memberDiscount` and subtract both, so it prints `35 5`.", "Press **Run Tests**."],
   "sampleInput": "base 50", "expectedOutput": "35 5",
   "hints": ["Inside price, discount means the inner one.", "Rename it so the outer one is visible.", "return base - discount - memberDiscount;"],
   "solution": """
    const discount = 5;
    function price(base) {
      const memberDiscount = 10;
      return base - discount - memberDiscount;
    }
    console.log(price(50), discount);
   """,
   "tests": [{"name": "Prints 35 5", "kind": "output", "expect": ["35 5"]}, {"name": "price(100)", "kind": "value", "expr": "price(100)", "expect": 85}]},
  {"type": "C", "slug": "scoped-report", "title": "Scoped report", "objective": "Write a function that keeps all working variables local.",
   "starter": """
    // Write summarize(scores)
   """,
   "instructions": ["`summarize(scores)` returns `\"N scores, best B, average A\"` with the average rounded to one decimal.", "Declare every working variable inside the function, with `const` or `let` in the smallest block that needs it. Return `\"No scores\"` for an empty array.", "Print `summarize([70, 85, 92])` and `summarize([])`.", "Press **Run Tests**."],
   "sampleInput": "two arrays", "expectedOutput": "3 scores, best 92, average 82.3\nNo scores",
   "hints": ["Handle the empty case first.", "Math.max(...scores) gives the best.", "(sum / scores.length).toFixed(1)"],
   "solution": """
    function summarize(scores) {
      if (scores.length === 0) return "No scores";
      let sum = 0;
      for (const s of scores) sum += s;
      const best = Math.max(...scores);
      const average = (sum / scores.length).toFixed(1);
      return `${scores.length} scores, best ${best}, average ${average}`;
    }
    console.log(summarize([70, 85, 92]));
    console.log(summarize([]));
   """,
   "tests": [{"name": "Prints both", "kind": "output", "expect": ["3 scores, best 92, average 82.3", "No scores"]}, {"name": "No var", "kind": "check", "code": r"return !/\bvar\s/.test(__jspa.source)", "expectText": "no var declarations"}, {"name": "No leaked sum", "kind": "value", "expr": "typeof sum", "expect": "undefined"}]}
 ],
 "prediction": {"code": "let x = 1;\n{\n  let x = 2;\n  x++;\n}\nconsole.log(x);\n", "question": "What is printed?", "options": ["1", "2", "3", "A ReferenceError"], "answer": 0, "explanation": "The block has its own x; the outer x is never changed."},
 "debugging": "debug-046",
 "scenario": {"title": "Large scripts", "text": "In a large page script, every global name is shared with every other script. Keeping helpers inside functions and blocks prevents two features from silently overwriting each other's variables.", "code": "function cartFeature() {\n  const count = 3;\n  return `cart ${count}`;\n}\nfunction inboxFeature() {\n  const count = 12;\n  return `inbox ${count}`;\n}\nconsole.log(cartFeature(), inboxFeature());\n"},
 "quiz": [
  Q("q-046-1", "Predict the output", "What is printed?", ["inside", "undefined", "A ReferenceError is thrown", "null"], 2, ["msg is not visible outside the block.", "It throws rather than printing.", "Correct.", "It throws."], 'if (true) { const msg = "inside"; }\nconsole.log(msg);'),
  Q("q-046-2", "Predict the output", "What is printed?", ["10", "20", "undefined", "An error"], 0, ["Correct: the function's n is separate.", "That is the local n.", "n is defined.", "Valid."], 'const n = 10;\nfunction f() { const n = 20; return n; }\nf();\nconsole.log(n);'),
  Q("q-046-3", "Concept", "Which declarations are block-scoped?", ["var only", "let and const", "function declarations only", "All of them"], 1, ["var is function-scoped.", "Correct.", "Not the answer here.", "var is not."]),
  Q("q-046-4", "Identify the bug", "Why does this print 3 instead of throwing a ReferenceError?", ["var is function-scoped, so i exists after the loop", "i++ runs twice", "console.log is wrong", "The loop has no body"], 0, ["Correct: use let.", "It runs once per pass.", "Not the cause.", "The body is console.log."], 'for (var i = 0; i < 3; i++) {}\nconsole.log(i);'),
  Q("q-046-5", "Predict the output", "What is printed?", ["a b", "b b", "a a", "b a"], 3, ["The inner name is read first.", "The outer one is printed second.", "The inner one is printed first.", "Correct."], 'const v = "a";\n{ const v = "b"; console.log(v); }\nconsole.log(v);'),
  Q("q-046-6", "Compare two solutions", "Where should a loop's running total be declared?", ["As a global at the top of the file", "Just before the loop, inside the function that needs it", "Inside the loop body", "With var anywhere"], 1, ["Visible to everything.", "Correct: the smallest scope that works.", "It resets every pass.", "var leaks."])
 ],
 "summary": ["Scope decides where a variable is visible.", "let and const are block-scoped; var is function-scoped.", "Inner names shadow outer names.", "Declare variables in the smallest scope that needs them."],
 "relatedProject": "project-09", "next": "lesson-047",
 "prompts": PR("scope", "Explain global, function and block scope with a shopping app example, including shadowing.", "Give me six snippets with nested scopes and shadowed names and ask what each prints.", "My variable is not defined outside a loop, or has a value I did not expect.", "Create three exercises that fix scope mistakes.", "Review my code for variables declared in a wider scope than they need.")
}
D46 = {"id": "debug-046", "slug": "count-reset-each-click", "lesson": "lesson-046", "level": 2, "category": "Scope", "title": "The counter shows 1 every time",
 "problem": "A like button should count up, but after three clicks the counter still shows 1.",
 "reproduce": ["Press **Run Code**.", "Notice the counter after three clicks.", "Find where count is declared."],
 "expected": "Likes: 3", "actual": "Likes: 1",
 "broken": """
  function like() {
    let count = 0;
    count += 1;
    return count;
  }
  like();
  like();
  const shown = like();
  console.log(`Likes: ${shown}`);
 """,
 "fixed": """
  let count = 0;
  function like() {
    count += 1;
    return count;
  }
  like();
  like();
  const shown = like();
  console.log(`Likes: ${shown}`);
 """,
 "hints": ["How long does a variable declared inside like() live?", "Each call creates a fresh count starting at 0.", "Declare count outside the function (or in a closure, Lesson 48)."],
 "tests": [{"name": "Prints Likes: 3", "kind": "output", "expect": ["Likes: 3"]}, {"name": "shown is 3", "kind": "value", "expr": "shown", "expect": 3}],
 "rootCause": "count was declared inside the function, so every call created a new variable starting at 0.",
 "prevention": ["Ask how long a value must live, then choose its scope.", "Keep state that must persist outside the function, or in a closure.", "Log inside the function to see the starting value on each call."]}

# ------------------------------------------------------------------ Lesson 47
L47 = {
 "number": 47,
 "openingQuestion": "A function is defined in one place and called from somewhere else. When it reads a variable, does it look where it was written or where it was called?",
 "objective": "Describe lexical scope and the scope chain, and predict variable lookup by reading where functions are defined, not where they are called.",
 "prerequisites": ["lesson-046"], "estimatedMinutes": 35, "skills": ["lexical-scope"],
 "starter": {"code": "const label = \"outer\";\nfunction show() {\n  console.log(label);\n}\nfunction run() {\n  const label = \"inside run\";\n  show();\n}\nrun();\n", "note": "show prints \"outer\": it looks up label where show was written, not where it was called."},
 "beginner": [
  "JavaScript uses **lexical scope**: what a name refers to is decided by where the code is written.",
  "Every scope has a link to the scope around it. Looking up a name walks outward along these links: this path is the **scope chain**.",
  "The lookup stops at the first scope that has the name. If no scope has it, you get a ReferenceError.",
  "Inner functions can read outer variables, but outer code cannot read variables inside inner functions."
 ],
 "professional": [
  "The engine records scopes as **lexical environments**: a record of the names declared in a scope plus a reference to the outer environment.",
  "Each function call creates a new environment for that call, linked to the environment where the function was defined.",
  "Because lookup depends only on the code's structure, tools (and you) can tell which variable a name refers to without running the program.",
  "Dynamic lookup does exist for `this`, which depends on how a function is called; arrow functions take `this` lexically instead."
 ],
 "definitions": [
  {"term": "Lexical scope", "definition": "Scope decided by where code is written in the source."},
  {"term": "Scope chain", "definition": "The sequence of outer scopes searched when a name is looked up."},
  {"term": "Lexical environment", "definition": "The engine's record of a scope's names plus a link to its outer environment."},
  {"term": "Outer environment", "definition": "The scope that surrounds the current one in the source code."}
 ],
 "visual": {"object": "object-033", "title": "Scope chain explorer", "caption": "Step through a lookup and watch the search move outward one environment at a time."},
 "examples": [
  EX("chain", "Walking the chain", "Each lookup starts in the current scope and moves outward.", """
    const company = "Acme";
    function team() {
      const teamName = "Web";
      function member() {
        const person = "Ada";
        return `${person} / ${teamName} / ${company}`;
      }
      return member();
    }
    console.log(team());
   """, ["Ada / Web / Acme"], ["Thinking member needs teamName passed in as an argument."], "Add a shadowing company inside team and predict the output.", ["scope chain"], "scope chain", "org chart"),
  EX("defined-not-called", "Where it was written", "A function sees the variables around its definition.", """
    const currency = "USD";
    function format(n) {
      return `${n} ${currency}`;
    }
    function europeanCheckout() {
      const currency = "EUR";
      return format(20);
    }
    console.log(europeanCheckout());
   """, ["20 USD"], ["Expecting format to see the caller's currency."], "Pass currency as a parameter so the caller controls it.", ["lexical scope"], "lexical lookup", "checkout"),
  EX("outer-cannot-see", "Outer cannot see inner", "Lookup only moves outward, never inward.", """
    function outer() {
      function inner() {
        const secret = 42;
        return secret;
      }
      console.log(inner());
      console.log(typeof secret);
    }
    outer();
   """, ["42", "undefined"], ["Trying to read a helper's variable from the caller instead of returning it."], "Return the secret from outer as well.", ["scope chain"], "scope direction", "vault", difficulty="intermediate"),
  EX("each-call", "A new environment per call", "Every call gets fresh local variables linked to the same outer scope.", """
    let calls = 0;
    function makeId(prefix) {
      calls += 1;
      const id = `${prefix}-${calls}`;
      return id;
    }
    console.log(makeId("user"), makeId("order"));
    console.log(calls);
   """, ["user-1 order-2", "2"], ["Assuming id keeps its value between calls."], "Add a third call and predict all values.", ["lexical environment"], "per-call environments", "id generator", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "pass-the-value", "title": "Pass the value in", "objective": "Use a parameter instead of relying on the caller's scope.",
   "starter": """
    function greet() {
      return `Hello, ${name}`;
    }
    function welcome() {
      const name = "Grace";
      return greet();
    }
    console.log(welcome());
   """,
   "prediction": {"question": "What happens with the starter?", "options": ["Hello, Grace", "Hello, undefined", "A ReferenceError", "Hello, name"], "answer": 2, "explanation": "greet looks up name where it was written; there is no name there, so it throws."},
   "instructions": ["Predict, then run.", "Give `greet` a `name` parameter and pass it from `welcome`, so it prints `Hello, Grace`.", "Press **Run Tests**."],
   "sampleInput": "Grace", "expectedOutput": "Hello, Grace",
   "hints": ["greet cannot see welcome's variables.", "Parameters carry values into a function.", "function greet(name) ... return greet(name);"],
   "solution": """
    function greet(name) {
      return `Hello, ${name}`;
    }
    function welcome() {
      const name = "Grace";
      return greet(name);
    }
    console.log(welcome());
   """,
   "tests": [{"name": "Prints Hello, Grace", "kind": "output", "expect": ["Hello, Grace"]}, {"name": "greet works alone", "kind": "value", "expr": "greet(\"Ada\")", "expect": "Hello, Ada"}]},
  {"type": "B", "slug": "trace-lookup", "title": "Trace the lookup", "objective": "Predict which variable each name refers to.",
   "starter": """
    const level = "global";
    function a() {
      const level = "a";
      return b();
    }
    function b() {
      return level;
    }
    const result = "TODO";
    console.log(result);
   """,
   "instructions": ["Without changing a or b, set `result` to the value `a()` returns by calling it.", "Before running, write down what you expect. Expected output: `global`.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "global",
   "hints": ["Where is b written?", "b's outer scope is the global scope.", "const result = a();"],
   "solution": """
    const level = "global";
    function a() {
      const level = "a";
      return b();
    }
    function b() {
      return level;
    }
    const result = a();
    console.log(result);
   """,
   "tests": [{"name": "Prints global", "kind": "output", "expect": ["global"]}, {"name": "Calls a()", "kind": "check", "code": r"return /result\s*=\s*a\(\)/.test(__jspa.source)", "expectText": "result = a()"}]},
  {"type": "C", "slug": "config-reader", "title": "Configuration reader", "objective": "Nest helper functions so they share outer variables safely.",
   "starter": """
    // Write createReader(config)
   """,
   "instructions": ["`createReader(config)` returns an object with `get(key)` and `describe()`.", "`get(key)` returns `config[key]`, or throws an Error `\"Unknown setting: KEY\"` for missing keys. `describe()` returns the keys joined with \", \".", "Both methods should read `config` from the outer function's scope (no globals).", "Print `createReader({ theme: \"dark\", lang: \"en\" }).describe()` and `createReader({ lang: \"fr\" }).get(\"lang\")`.", "Press **Run Tests**."],
   "sampleInput": "two configs", "expectedOutput": "theme, lang\nfr",
   "hints": ["Define the methods inside createReader.", "They can read config through the scope chain.", "if (!(key in config)) throw new Error(`Unknown setting: ${key}`);"],
   "solution": """
    function createReader(config) {
      return {
        get(key) {
          if (!(key in config)) throw new Error(`Unknown setting: ${key}`);
          return config[key];
        },
        describe() {
          return Object.keys(config).join(", ");
        }
      };
    }
    console.log(createReader({ theme: "dark", lang: "en" }).describe());
    console.log(createReader({ lang: "fr" }).get("lang"));
   """,
   "tests": [{"name": "Prints both", "kind": "output", "expect": ["theme, lang", "fr"]}, {"name": "Unknown key throws", "kind": "throws", "expr": "createReader({}).get(\"x\")"}, {"name": "Readers are independent", "kind": "value", "expr": "[createReader({ a: 1 }).describe(), createReader({ b: 2 }).describe()]", "expect": ["a", "b"]}]}
 ],
 "prediction": {"code": "const x = \"global\";\nfunction outer() {\n  const x = \"outer\";\n  return function () { return x; };\n}\nconst fn = outer();\nconsole.log(fn());\n", "question": "What is printed?", "options": ["global", "outer", "undefined", "An error"], "answer": 1, "explanation": "The inner function was written inside outer, so it finds outer's x first."},
 "debugging": "debug-047",
 "scenario": {"title": "Reading code without running it", "text": "Code reviewers and editors resolve every name by reading the nesting of functions and blocks. Because JavaScript scope is lexical, \"go to definition\" in an editor always finds the same variable the program will use.", "code": "const taxRate = 0.2;\nfunction invoice(amount) {\n  const fee = 1;\n  return amount * (1 + taxRate) + fee;\n}\nconsole.log(invoice(10));\n"},
 "quiz": [
  Q("q-047-1", "Predict the output", "What is printed?", ["outer", "local", "undefined", "An error"], 0, ["Correct: show was written at the top level.", "show cannot see run's variable.", "label is found.", "Valid."], 'const label = "outer";\nfunction show() { return label; }\nfunction run() { const label = "local"; return show(); }\nconsole.log(run());'),
  Q("q-047-2", "Concept", "What decides which variable a name refers to?", ["Where the function is called", "Where the code is written", "The order functions run in", "The variable's type"], 1, ["That would be dynamic scope.", "Correct: lexical scope.", "Not for lookup.", "Not related."]),
  Q("q-047-3", "Concept", "Which way does the scope chain search?", ["Inward to inner functions", "Outward to enclosing scopes", "Both ways", "Only the global scope"], 1, ["Never inward.", "Correct.", "Only outward.", "It starts locally."]),
  Q("q-047-4", "Identify the bug", "Why does helper throw a ReferenceError?", ["rate is declared inside main, which helper cannot see", "helper is called too early", "rate is const", "Missing return"], 0, ["Correct: pass it as a parameter.", "It is defined before the call.", "const is fine.", "There is a return."], 'function helper() { return rate * 2; }\nfunction main() { const rate = 3; return helper(); }\nmain();'),
  Q("q-047-5", "Predict the output", "What is printed?", ["1 2", "2 2", "1 1", "An error"], 0, ["Correct: each call gets its own environment.", "count is local to each call.", "Each call returns its own argument.", "Valid."], 'function tick(n) { const count = n; return count; }\nconsole.log(tick(1), tick(2));'),
  Q("q-047-6", "Compare two solutions", "A helper needs the current user's name. Which is clearer?", ["Read a global currentUser", "Accept the name as a parameter", "Read it from the caller's local variable", "Use var so it leaks"], 1, ["Hidden dependency.", "Correct: explicit input.", "Not possible lexically.", "Leaks state."])
 ],
 "summary": ["Scope is lexical: decided by where code is written.", "Lookup walks outward along the scope chain.", "Each call creates a new environment linked to its definition's scope.", "Pass values in as parameters rather than relying on the caller."],
 "relatedProject": "project-09", "next": "lesson-048",
 "prompts": PR("lexical scope and the scope chain", "Explain lexical scope and the scope chain with nested functions, and how the engine looks up a name.", "Give me six snippets where a function is defined in one place and called in another, and ask what each prints.", "My function cannot see a variable that exists where I call it.", "Create three exercises that trace scope chain lookups.", "Review my code for functions that depend on hidden outer variables instead of parameters.")
}
D47 = {"id": "debug-047", "slug": "helper-reads-wrong-rate", "lesson": "lesson-047", "level": 2, "category": "Lexical scope", "title": "The helper uses the wrong exchange rate",
 "problem": "The conversion for euros should use the euro rate set in convertToEuro, but the result uses the default rate of 1.",
 "reproduce": ["Press **Run Code**.", "Note which rate the helper uses.", "Check where applyRate is written and where rate is declared."],
 "expected": "100 -> 92", "actual": "100 -> 100",
 "broken": """
  const rate = 1;
  function applyRate(amount) {
    return Math.round(amount * rate);
  }
  function convertToEuro(amount) {
    const rate = 0.92;
    return `${amount} -> ${applyRate(amount)}`;
  }
  const line = convertToEuro(100);
  console.log(line);
 """,
 "fixed": """
  const rate = 1;
  function applyRate(amount, rateToUse) {
    return Math.round(amount * rateToUse);
  }
  function convertToEuro(amount) {
    const rate = 0.92;
    return `${amount} -> ${applyRate(amount, rate)}`;
  }
  const line = convertToEuro(100);
  console.log(line);
 """,
 "hints": ["Which rate does applyRate see from where it is written?", "Scope is lexical: the caller's local rate is invisible to applyRate.", "Pass the rate in as a parameter."],
 "tests": [{"name": "Prints 100 -> 92", "kind": "output", "expect": ["100 -> 92"]}, {"name": "line is correct", "kind": "value", "expr": "line", "expect": "100 -> 92"}],
 "rootCause": "applyRate looked up rate from where it was written (the global scope), not from convertToEuro, which called it.",
 "prevention": ["Pass values a helper needs as parameters.", "Avoid reusing the same name at different levels.", "Remember lookup depends on where code is written."]}

# ------------------------------------------------------------------ Lesson 48
L48 = {
 "number": 48,
 "openingQuestion": "A counter function returns a number that keeps going up between calls, but nothing outside can change it directly. Where is that number stored?",
 "objective": "Create closures that remember variables after their outer function returns, use them for private state and function factories, and avoid the loop closure trap.",
 "prerequisites": ["lesson-047", "lesson-019"], "estimatedMinutes": 45, "skills": ["closures"],
 "starter": {"code": "function makeCounter() {\n  let count = 0;\n  return function () {\n    count += 1;\n    return count;\n  };\n}\nconst next = makeCounter();\nconsole.log(next(), next(), next());\n", "note": "The returned function still reaches count after makeCounter has finished."},
 "beginner": [
  "A **closure** is a function together with the variables it can reach from where it was written.",
  "When an inner function is returned or stored, it keeps those outer variables alive, even after the outer function has finished.",
  "Each call of the outer function creates a separate set of variables, so two counters made by `makeCounter()` count independently.",
  "Closures give **private state**: code outside can use the returned functions but cannot read or change the variable directly."
 ],
 "professional": [
  "Closures capture variables, not values: if the variable changes later, the closure sees the new value.",
  "With `var` in a loop, every callback shares one variable, so all see its final value. `let` creates a fresh binding per iteration, fixing this.",
  "Function factories (`makeMultiplier(3)`) and configured callbacks are everyday closures; so is every event handler that reads a variable from its surroundings.",
  "A closure keeps everything it references alive. Holding large data in long-lived closures (for example in listeners never removed) can leak memory."
 ],
 "definitions": [
  {"term": "Closure", "definition": "A function plus the outer variables it keeps access to from where it was defined."},
  {"term": "Private state", "definition": "Data reachable only through the functions that close over it."},
  {"term": "Function factory", "definition": "A function that creates and returns configured functions."},
  {"term": "Captured variable", "definition": "An outer variable that a closure keeps alive and can read or change."}
 ],
 "visual": {"object": "object-034", "title": "Closure visualizer", "caption": "Step through creating two counters and watch each keep its own count in a separate environment."},
 "examples": [
  EX("counter", "Independent counters", "Each factory call creates its own count.", """
    function makeCounter() {
      let count = 0;
      return () => ++count;
    }
    const likes = makeCounter();
    const views = makeCounter();
    likes();
    likes();
    views();
    console.log(likes(), views());
   """, ["3 2"], ["Expecting both counters to share one count."], "Add a reset function by returning an object with increment and reset.", ["closure", "private state"], "counters", "social post"),
  EX("factory", "Function factory", "The returned function remembers the rate it was made with.", """
    function makeDiscount(percent) {
      return (price) => price - (price * percent) / 100;
    }
    const tenOff = makeDiscount(10);
    const halfOff = makeDiscount(50);
    console.log(tenOff(80), halfOff(80));
   """, ["72 40"], ["Calling makeDiscount(10, 80) and expecting a price."], "Make a makeTax(rate) factory too.", ["function factory"], "factories", "promotions"),
  EX("private-wallet", "Private state", "Only the returned methods can change the balance.", """
    function createWallet(start) {
      let balance = start;
      return {
        spend(amount) {
          if (amount > balance) return "Insufficient funds";
          balance -= amount;
          return `Spent ${amount}`;
        },
        getBalance: () => balance
      };
    }
    const wallet = createWallet(20);
    console.log(wallet.spend(15));
    console.log(wallet.spend(10));
    console.log(wallet.getBalance(), wallet.balance);
   """, ["Spent 15", "Insufficient funds", "5 undefined"], ["Expecting wallet.balance to exist; balance is a variable, not a property."], "Add a deposit method.", ["closure", "encapsulation"], "private state", "wallet", difficulty="intermediate"),
  EX("loop-trap", "The loop closure trap", "var shares one variable; let gives each iteration its own.", """
    const withVar = [];
    for (var i = 0; i < 3; i++) withVar.push(() => i);
    const withLet = [];
    for (let j = 0; j < 3; j++) withLet.push(() => j);
    console.log(withVar.map((f) => f()));
    console.log(withLet.map((f) => f()));
   """, ["[3, 3, 3]", "[0, 1, 2]"], ["Using var in loops that create callbacks."], "Rewrite the var version with forEach instead.", ["closure", "loops"], "closures in loops", "button setup", difficulty="advanced"),
  EX("captures-variable", "Variables, not snapshots", "A closure reads the variable's current value when it runs.", """
    let greeting = "Hello";
    const greet = (name) => `${greeting}, ${name}`;
    console.log(greet("Ada"));
    greeting = "Welcome back";
    console.log(greet("Ada"));
   """, ["Hello, Ada", "Welcome back, Ada"], ["Assuming the closure froze the value at creation time."], "Capture a fixed copy by passing greeting into a factory.", ["closure"], "live variables", "greeting banner", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-shared-counter", "title": "Fix the shared counter", "objective": "Move state into the factory so each counter is separate.",
   "starter": """
    let count = 0;
    function makeCounter() {
      return () => ++count;
    }
    const a = makeCounter();
    const b = makeCounter();
    a(); a();
    console.log(a(), b());
   """,
   "prediction": {"question": "What does the starter print?", "options": ["3 1", "3 4", "1 1", "2 3"], "answer": 1, "explanation": "Both counters share the single global count."},
   "instructions": ["Predict, then run.", "Make each counter keep its own count so it prints `3 1`.", "Press **Run Tests**."],
   "sampleInput": "two counters", "expectedOutput": "3 1",
   "hints": ["How many count variables are there?", "Each factory call should create one.", "Move let count = 0 inside makeCounter."],
   "solution": """
    function makeCounter() {
      let count = 0;
      return () => ++count;
    }
    const a = makeCounter();
    const b = makeCounter();
    a(); a();
    console.log(a(), b());
   """,
   "tests": [{"name": "Prints 3 1", "kind": "output", "expect": ["3 1"]}, {"name": "Fresh counter starts at 1", "kind": "value", "expr": "makeCounter()()", "expect": 1}]},
  {"type": "B", "slug": "greeter-factory", "title": "Greeter factory", "objective": "Write a function that returns a configured function.",
   "starter": """
    function makeGreeter(greeting) {
      // TODO: return a function that takes a name
    }
    const hi = makeGreeter("Hi");
    console.log(hi("Ada"));
   """,
   "instructions": ["`makeGreeter(greeting)` returns a function `(name) => \"GREETING, NAME!\"`.", "Expected output: `Hi, Ada!`.", "Press **Run Tests**."],
   "sampleInput": "Hi, Ada", "expectedOutput": "Hi, Ada!",
   "hints": ["Return a function.", "It can read greeting from the outer scope.", "return (name) => `${greeting}, ${name}!`;"],
   "solution": """
    function makeGreeter(greeting) {
      return (name) => `${greeting}, ${name}!`;
    }
    const hi = makeGreeter("Hi");
    console.log(hi("Ada"));
   """,
   "tests": [{"name": "Prints Hi, Ada!", "kind": "output", "expect": ["Hi, Ada!"]}, {"name": "Another greeting", "kind": "value", "expr": "makeGreeter(\"Hej\")(\"Linus\")", "expect": "Hej, Linus!"}]},
  {"type": "C", "slug": "rate-limiter", "title": "Attempt limiter", "objective": "Keep private state in a closure.",
   "starter": """
    // Write createLimiter(max)
   """,
   "instructions": ["`createLimiter(max)` returns an object with `try()` and `remaining()`.", "`try()` returns `\"ok\"` and uses one attempt while attempts remain, then returns `\"locked\"`. `remaining()` returns attempts left.", "The attempt count must not be a property of the returned object.", "Print three calls of `try()` on `createLimiter(2)`, then `remaining()`.", "Press **Run Tests**."],
   "sampleInput": "max 2", "expectedOutput": "ok\nok\nlocked\n0",
   "hints": ["Store used attempts in a let inside createLimiter.", "try compares used with max.", "remaining: () => max - used"],
   "solution": """
    function createLimiter(max) {
      let used = 0;
      return {
        try() {
          if (used >= max) return "locked";
          used += 1;
          return "ok";
        },
        remaining: () => max - used
      };
    }
    const limiter = createLimiter(2);
    console.log(limiter.try());
    console.log(limiter.try());
    console.log(limiter.try());
    console.log(limiter.remaining());
   """,
   "tests": [{"name": "Prints the attempts", "kind": "output", "expect": ["ok", "ok", "locked", "0"]}, {"name": "State is private", "kind": "value", "expr": "Object.keys(createLimiter(3)).sort()", "expect": ["remaining", "try"]}, {"name": "Limiters are independent", "kind": "value", "expr": "(() => { const a = createLimiter(1); const b = createLimiter(1); a.try(); return b.try(); })()", "expect": "ok"}]}
 ],
 "prediction": {"code": "function make() {\n  let n = 0;\n  return { inc: () => ++n, get: () => n };\n}\nconst c = make();\nc.inc();\nc.inc();\nconsole.log(c.get(), make().get());\n", "question": "What is printed?", "options": ["2 2", "2 0", "0 0", "1 0"], "answer": 1, "explanation": "c's n was incremented twice; make() creates a brand new n starting at 0."},
 "debugging": "debug-048",
 "scenario": {"title": "Configured event handlers", "text": "A page creates a click handler for each product button. Each handler is a closure over its product's id, so the same handler code knows which product it belongs to without reading the page again.", "code": "const handlers = [\"p1\", \"p2\"].map((id) => () => `add ${id} to cart`);\nconsole.log(handlers[1]());\n"},
 "quiz": [
  Q("q-048-1", "Predict the output", "What is printed?", ["1 2", "1 1", "2 2", "0 1"], 0, ["Correct: the same counter remembers n.", "It keeps counting.", "First call gives 1.", "++n gives 1 first."], 'function counter() { let n = 0; return () => ++n; }\nconst c = counter();\nconsole.log(c(), c());'),
  Q("q-048-2", "Concept", "What does a closure keep access to?", ["Only global variables", "The variables in scope where the function was defined", "A copy of the caller's variables", "Nothing after the outer function returns"], 1, ["More than globals.", "Correct.", "Not the caller's.", "It keeps them alive."]),
  Q("q-048-3", "Predict the output", "What is printed?", ["[0, 1, 2]", "[3, 3, 3]", "[undefined, undefined, undefined]", "An error"], 1, ["That is the let version.", "Correct: one shared var.", "i has a value.", "Valid."], 'const fns = [];\nfor (var i = 0; i < 3; i++) fns.push(() => i);\nconsole.log(fns.map((f) => f()));'),
  Q("q-048-4", "Identify the bug", "Why is wallet.balance undefined?", ["balance is a captured variable, not a property", "balance was never set", "Arrow functions cannot return", "The wallet is frozen"], 0, ["Correct: read it through a method.", "It is set to 10.", "They can.", "Not frozen."], 'function createWallet() { let balance = 10; return { get: () => balance }; }\nconst wallet = createWallet();\nconsole.log(wallet.balance);'),
  Q("q-048-5", "Predict the output", "What is printed?", ["6 8", "6 6", "3 4", "NaN NaN"], 0, ["Correct.", "Each factory has its own factor.", "They multiply by 2.", "Numbers are passed."], 'const times = (f) => (n) => n * f;\nconst double = times(2);\nconsole.log(double(3), double(4));'),
  Q("q-048-6", "Compare two solutions", "How should a module keep a login attempt count that other code must not change directly?", ["A global variable", "A let inside a factory, exposed only through functions", "A property on window", "A var in a loop"], 1, ["Anyone can change it.", "Correct: a closure.", "Global again.", "Not relevant."])
 ],
 "summary": ["A closure is a function plus the outer variables it can reach.", "Captured variables stay alive after the outer function returns.", "Each factory call creates separate state.", "Use let in loops that create callbacks."],
 "relatedProject": "project-09", "next": "lesson-049",
 "prompts": PR("closures", "Explain closures with a counter and a discount factory, and why each counter has its own state.", "Give me six closure snippets, including the var loop trap, and ask what each prints.", "My callbacks all use the last value from a loop.", "Create three exercises that use closures for private state and factories.", "Review my code for global state that could be a closure and for closures that hold large data unnecessarily.")
}
D48 = {"id": "debug-048", "slug": "all-buttons-same-index", "lesson": "lesson-048", "level": 2, "category": "Closures", "title": "Every tab opens the last panel",
 "problem": "Three tab handlers are created in a loop. Clicking the first tab should open panel 0, but every handler opens panel 3, which does not exist.",
 "reproduce": ["Press **Run Code**.", "Run each handler and compare the panel numbers.", "Check how the loop variable is declared."],
 "expected": "open 0, open 1, open 2", "actual": "open 3, open 3, open 3",
 "broken": """
  const handlers = [];
  for (var i = 0; i < 3; i++) {
    handlers.push(() => `open ${i}`);
  }
  const results = handlers.map((h) => h());
  console.log(results.join(", "));
 """,
 "fixed": """
  const handlers = [];
  for (let i = 0; i < 3; i++) {
    handlers.push(() => `open ${i}`);
  }
  const results = handlers.map((h) => h());
  console.log(results.join(", "));
 """,
 "hints": ["How many i variables exist with var?", "All three closures capture the same i, which ends at 3.", "Use let so each iteration has its own i."],
 "tests": [{"name": "Each handler opens its panel", "kind": "output", "expect": ["open 0, open 1, open 2"]}, {"name": "results", "kind": "value", "expr": "results", "expect": ["open 0", "open 1", "open 2"]}],
 "rootCause": "var created a single function-scoped i shared by every closure; by the time the handlers ran, the loop had set it to 3.",
 "prevention": ["Use let in for loops.", "Prefer forEach or map, which pass each value as a parameter.", "Test handlers individually, not just the first."]}

# ------------------------------------------------------------------ Lesson 49
L49 = {
 "number": 49,
 "openingQuestion": "You can call a function declared at the bottom of a file from the top, but using a const before its line throws. Why the difference?",
 "objective": "Explain hoisting for function declarations, var, let, const and function expressions, and recognise the temporal dead zone.",
 "prerequisites": ["lesson-046", "lesson-016"], "estimatedMinutes": 40, "skills": ["hoisting"],
 "starter": {"code": "console.log(add(2, 3));\nfunction add(a, b) {\n  return a + b;\n}\ntry {\n  console.log(total);\n} catch (e) {\n  console.log(e.message);\n}\nconst total = 10;\n", "note": "Function declarations are ready before any code runs; const and let are not usable until their line."},
 "beginner": [
  "Before running a scope, JavaScript first registers every declaration in it. This is called **hoisting**.",
  "**Function declarations** are hoisted completely, so you can call them before the line where they are written.",
  "`var` variables are hoisted but start as `undefined`, so reading one early gives undefined instead of an error.",
  "`let` and `const` are hoisted too, but cannot be used before their declaration line. The time between the start of the scope and that line is the **temporal dead zone** (TDZ); touching the variable there throws a ReferenceError."
 ],
 "professional": [
  "Function expressions and arrow functions assigned to variables follow the variable's rules: with const they are in the TDZ; with var they are undefined, so calling early gives \"is not a function\".",
  "The TDZ is about time, not position: a function declared above a const can read it, as long as the function is called after the const line has run.",
  "`typeof` on a variable in its TDZ still throws, unlike `typeof` on an undeclared name, which returns \"undefined\".",
  "Class declarations are also in a TDZ until their line. Clear code declares things before using them, even when hoisting would allow otherwise."
 ],
 "definitions": [
  {"term": "Hoisting", "definition": "Declarations being registered at the start of their scope before code runs."},
  {"term": "Temporal dead zone", "definition": "The period before a let, const or class declaration runs, when accessing it throws a ReferenceError."},
  {"term": "Function declaration", "definition": "A statement starting with function name(...) { }, hoisted with its body."},
  {"term": "Function expression", "definition": "A function created as a value, e.g. const f = function () {}, which follows the variable's hoisting rules."}
 ],
 "visual": {"object": "object-035", "title": "Hoisting and temporal dead zone explorer", "caption": "Step through a script and see each name's state: ready, undefined, or in the temporal dead zone."},
 "examples": [
  EX("function-hoisting", "Function declarations are hoisted", "You can call them before their line.", """
    console.log(formatPrice(4.5));
    function formatPrice(n) {
      return `$${n.toFixed(2)}`;
    }
   """, ["$4.50"], ["Assuming every function can be called early; only declarations can."], "Change it to a const arrow function and run again.", ["hoisting"], "function hoisting", "price display"),
  EX("var-undefined", "var starts as undefined", "The declaration is hoisted; the assignment is not.", """
    console.log(stock);
    var stock = 12;
    console.log(stock);
   """, ["undefined", "12"], ["Relying on this behaviour; it hides ordering mistakes."], "Replace var with let and observe the error.", ["var", "hoisting"], "var hoisting", "inventory"),
  EX("tdz", "The temporal dead zone", "let and const throw if used before their line.", """
    try {
      console.log(discount);
    } catch (e) {
      console.log(e.name + ": " + e.message);
    }
    const discount = 0.1;
    console.log(discount);
   """, ["ReferenceError: Cannot access 'discount' before initialization", "0.1"], ["Moving code around and accidentally reading a const before it is declared."], "Use typeof discount inside the try and see that it still throws.", ["TDZ"], "temporal dead zone", "checkout"),
  EX("expression-early", "Function expressions are not hoisted as functions", "With var, the name exists but is undefined.", """
    try {
      greet();
    } catch (e) {
      console.log(e.name + ": " + e.message);
    }
    var greet = function () {
      return "hi";
    };
    console.log(greet());
   """, ["TypeError: greet is not a function", "hi"], ["Expecting a function assigned to var to be callable early."], "Change var to const and compare the error.", ["function expression"], "expressions and hoisting", "greeting", difficulty="intermediate"),
  EX("tdz-is-time", "The TDZ is about time", "A function may mention a const declared later, as long as it is called after.", """
    function showLimit() {
      return `Limit: ${limit}`;
    }
    const limit = 5;
    console.log(showLimit());
   """, ["Limit: 5"], ["Calling showLimit() above the const line, which throws."], "Move the console.log above the const and predict the result.", ["TDZ"], "TDZ timing", "rate limits", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-early-arrow", "title": "Fix the early call", "objective": "Order code so a const function is defined before use.",
   "starter": """
    console.log(double(21));
    const double = (n) => n * 2;
   """,
   "prediction": {"question": "What happens with the starter?", "options": ["42", "undefined", "ReferenceError (TDZ)", "TypeError: double is not a function"], "answer": 2, "explanation": "double is a const, so it is in the temporal dead zone until its line runs."},
   "instructions": ["Predict, then run.", "Keep `double` as a const arrow function and reorder the lines so it prints `42`.", "Press **Run Tests**."],
   "sampleInput": "21", "expectedOutput": "42",
   "hints": ["Which line runs first?", "const values cannot be used before their line.", "Put the const line first."],
   "solution": """
    const double = (n) => n * 2;
    console.log(double(21));
   """,
   "tests": [{"name": "Prints 42", "kind": "output", "expect": ["42"]}, {"name": "Still an arrow const", "kind": "check", "code": r"return /const\s+double\s*=\s*\(?n\)?\s*=>/.test(__jspa.source)", "expectText": "const double = (n) =>"}]},
  {"type": "B", "slug": "predict-hoisting", "title": "Predict the hoisting", "objective": "Record what each early access produces.",
   "starter": """
    function early() { return "declaration"; }
    var v = "var";
    let l = "let";
    // TODO: set answers to what these early accesses would produce:
    // console.log(early())  before its line -> ?
    // console.log(v)        before its line -> ?
    // console.log(l)        before its line -> ?
    const answers = ["?", "?", "?"];
    console.log(answers.join(" | "));
   """,
   "instructions": ["Fill `answers` with the result of each early access: the printed value, or the error name.", "Expected: `declaration | undefined | ReferenceError`.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "declaration | undefined | ReferenceError",
   "hints": ["Function declarations are fully hoisted.", "var is hoisted as undefined.", "let is in the TDZ."],
   "solution": """
    function early() { return "declaration"; }
    var v = "var";
    let l = "let";
    const answers = ["declaration", "undefined", "ReferenceError"];
    console.log(answers.join(" | "));
   """,
   "tests": [{"name": "Prints the answers", "kind": "output", "expect": ["declaration | undefined | ReferenceError"]}]},
  {"type": "C", "slug": "safe-config-order", "title": "Safe initialisation order", "objective": "Structure code so nothing is used in its TDZ.",
   "starter": """
    // Write the program described in the instructions
   """,
   "instructions": ["Declare `const DEFAULTS = { currency: \"GBP\", decimals: 2 }`.", "Write a function declaration `formatMoney(amount, options = DEFAULTS)` that returns e.g. `\"12.50 GBP\"` using options.decimals and options.currency.", "Declare constants and functions before the code that calls them. Print `formatMoney(12.5)` and `formatMoney(3, { currency: \"JPY\", decimals: 0 })`.", "Press **Run Tests**."],
   "sampleInput": "two amounts", "expectedOutput": "12.50 GBP\n3 JPY",
   "hints": ["Default parameters are evaluated at call time, after DEFAULTS exists.", "amount.toFixed(options.decimals)", "Put the console.log lines at the bottom."],
   "solution": """
    const DEFAULTS = { currency: "GBP", decimals: 2 };
    function formatMoney(amount, options = DEFAULTS) {
      return `${amount.toFixed(options.decimals)} ${options.currency}`;
    }
    console.log(formatMoney(12.5));
    console.log(formatMoney(3, { currency: "JPY", decimals: 0 }));
   """,
   "tests": [{"name": "Prints both", "kind": "output", "expect": ["12.50 GBP", "3 JPY"]}, {"name": "Uses DEFAULTS", "kind": "value", "expr": "formatMoney(1)", "expect": "1.00 GBP"}, {"name": "Function declaration", "kind": "check", "code": r"return /function\s+formatMoney\s*\(/.test(__jspa.source)", "expectText": "function formatMoney("}]}
 ],
 "prediction": {"code": "console.log(typeof a, typeof b);\nvar a = 1;\nfunction b() {}\n", "question": "What is printed?", "options": ["undefined function", "number function", "undefined undefined", "A ReferenceError"], "answer": 0, "explanation": "var a is hoisted as undefined; the function declaration b is hoisted with its body."},
 "debugging": "debug-049",
 "scenario": {"title": "Reordering a file", "text": "During a refactor, a developer moves a block of start-up code to the top of a file. Function declarations still work, but a const helper is now used inside its temporal dead zone and the page fails to load. Declaring before use keeps refactors safe.", "code": "function start() {\n  return render(\"Home\");\n}\nconst render = (page) => `<h1>${page}</h1>`;\nconsole.log(start());\n"},
 "quiz": [
  Q("q-049-1", "Predict the output", "What is printed?", ["ok", "undefined", "A ReferenceError", "A TypeError"], 0, ["Correct: declarations are hoisted.", "It returns ok.", "It is hoisted.", "It is a function."], 'console.log(f());\nfunction f() { return "ok"; }'),
  Q("q-049-2", "Predict the output", "What is printed?", ["5", "undefined", "A ReferenceError", "null"], 1, ["The assignment has not run yet.", "Correct.", "var does not throw.", "It is undefined."], 'console.log(x);\nvar x = 5;'),
  Q("q-049-3", "Concept", "What is the temporal dead zone?", ["Code after a return", "The time before a let/const/class declaration runs", "A scope with no variables", "Variables that were deleted"], 1, ["Not related.", "Correct.", "Not related.", "Not related."]),
  Q("q-049-4", "Identify the bug", "Why does this throw TypeError: init is not a function?", ["init is a var holding undefined until its line", "init is misspelled", "Functions cannot be called at the top", "Arrow functions need return"], 0, ["Correct.", "It is spelled the same.", "Declarations can.", "It returns implicitly."], 'init();\nvar init = () => "ready";'),
  Q("q-049-5", "Predict the output", "What is printed?", ["Limit 3", "A ReferenceError", "Limit undefined", "undefined"], 0, ["Correct: show runs after the const line.", "The const exists by then.", "It has a value.", "It returns a string."], 'function show() { return "Limit " + max; }\nconst max = 3;\nconsole.log(show());'),
  Q("q-049-6", "Compare two solutions", "Which habit avoids hoisting surprises?", ["Use var everywhere", "Declare variables and functions before using them", "Call every function before declaring it", "Wrap everything in try/catch"], 1, ["var hides mistakes.", "Correct.", "Works only for declarations.", "Hides errors."])
 ],
 "summary": ["Declarations are registered before code runs.", "Function declarations are fully hoisted.", "var is hoisted as undefined.", "let, const and class throw in their temporal dead zone."],
 "relatedProject": "project-09", "next": "lesson-050",
 "prompts": PR("hoisting and the temporal dead zone", "Explain hoisting for function declarations, var, let and const, and the temporal dead zone, with short examples.", "Give me six snippets that use names before their declarations and ask what each prints or throws.", "I get ReferenceError: Cannot access before initialization after moving code.", "Create three exercises about declaration order.", "Review my file for code that depends on hoisting and suggest a clearer order.")
}
D49 = {"id": "debug-049", "slug": "startup-uses-tdz", "lesson": "lesson-049", "level": 2, "category": "Temporal dead zone", "title": "The page fails after moving start-up code",
 "problem": "After moving start() to the top of the file, loading fails with \"Cannot access 'TITLE' before initialization\".",
 "reproduce": ["Press **Run Code**.", "Read the error.", "Find when start() runs compared with the const line."],
 "expected": "Welcome to Shop", "actual": "ReferenceError: Cannot access 'TITLE' before initialization",
 "broken": """
  const message = start();
  function start() {
    return `Welcome to ${TITLE}`;
  }
  const TITLE = "Shop";
  console.log(message);
 """,
 "fixed": """
  const TITLE = "Shop";
  function start() {
    return `Welcome to ${TITLE}`;
  }
  const message = start();
  console.log(message);
 """,
 "hints": ["start is hoisted, so calling it early is allowed.", "But it reads TITLE, which is still in its temporal dead zone.", "Declare TITLE before start() is called."],
 "tests": [{"name": "Prints the welcome", "kind": "output", "expect": ["Welcome to Shop"]}, {"name": "message", "kind": "value", "expr": "message", "expect": "Welcome to Shop"}],
 "rootCause": "start() ran before the const TITLE line, so reading TITLE inside it hit the temporal dead zone.",
 "prevention": ["Declare constants at the top of a file.", "Run start-up code at the bottom, after all declarations.", "Read TDZ errors as 'used too early', not 'missing'."]}

# ------------------------------------------------------------------ Lesson 50
L50 = {
 "number": 50,
 "openingQuestion": "When an error says \"at total (line 3) at checkout (line 8)\", what is that list, and why is it in that order?",
 "objective": "Describe execution contexts and the call stack, read a stack trace, trace nested calls, and explain how `this` is set for regular and arrow functions.",
 "prerequisites": ["lesson-047", "lesson-049", "lesson-037"], "estimatedMinutes": 45, "skills": ["execution-context"],
 "starter": {"code": "function inner() {\n  console.log(\"3. inner runs\");\n}\nfunction outer() {\n  console.log(\"2. outer starts\");\n  inner();\n  console.log(\"4. outer ends\");\n}\nconsole.log(\"1. start\");\nouter();\nconsole.log(\"5. done\");\n", "note": "Each call pauses the caller until the called function returns."},
 "beginner": [
  "An **execution context** is the environment for running one piece of code: the global code, or one function call. It holds that call's variables, its link to outer scopes and its value of `this`.",
  "The **call stack** keeps track of running contexts. Calling a function pushes a new context on top; returning pops it off and the caller continues.",
  "Only the context at the top of the stack runs. That is why the outer function waits while the inner one runs.",
  "A **stack trace** in an error message lists the contexts on the stack when the error happened, newest first."
 ],
 "professional": [
  "Creating a context has two phases: first declarations are registered (hoisting), then code runs line by line.",
  "Recursion without a stopping case keeps pushing contexts until the engine throws `RangeError: Maximum call stack size exceeded`.",
  "`this` is part of the context: for `obj.method()` it is obj; for a plain call in strict mode it is undefined. Arrow functions do not get their own `this`; they use the surrounding one.",
  "Asynchronous callbacks (timers, events, promises) run later, in a new context, after the current stack has emptied; Level 4 covers the event loop."
 ],
 "definitions": [
  {"term": "Execution context", "definition": "The environment in which one piece of code runs: its variables, scope link and this."},
  {"term": "Call stack", "definition": "The stack of execution contexts for functions that are currently running."},
  {"term": "Stack trace", "definition": "The list of calls active when an error occurred, newest first."},
  {"term": "Stack overflow", "definition": "A RangeError when too many nested calls fill the call stack."},
  {"term": "this", "definition": "A value set per call: the object before the dot for methods, undefined for plain strict calls, inherited by arrow functions."}
 ],
 "visual": {"object": "object-033", "title": "Call stack and scope explorer", "caption": "Step through nested calls and watch contexts push onto and pop off the stack."},
 "examples": [
  EX("stack-order", "Call stack order", "The caller waits until the called function returns.", """
    const log = [];
    function c() { log.push("c"); }
    function b() { log.push("b start"); c(); log.push("b end"); }
    function a() { log.push("a start"); b(); log.push("a end"); }
    a();
    console.log(log.join(" > "));
   """, ["a start > b start > c > b end > a end"], ["Expecting a end to happen before b finishes."], "Add a function d called from c and predict the new order.", ["call stack"], "call order", "workflow engine"),
  EX("depth", "Measure the stack depth", "Each nested call adds one context.", """
    let depth = 0;
    let maxDepth = 0;
    function enter(levels) {
      depth++;
      maxDepth = Math.max(maxDepth, depth);
      if (levels > 0) enter(levels - 1);
      depth--;
    }
    enter(4);
    console.log(maxDepth, depth);
   """, ["5 0"], ["Forgetting the stopping case, which overflows the stack."], "Call enter(10) and predict maxDepth.", ["call stack", "recursion"], "stack depth", "folder browser", difficulty="intermediate"),
  EX("stack-overflow", "Stack overflow", "Calls without a stopping case fill the stack.", """
    function forever(n) {
      return forever(n + 1);
    }
    try {
      forever(0);
    } catch (e) {
      console.log(e.name);
    }
   """, ["RangeError"], ["Writing recursion without a base case."], "Add a stopping case at n === 100 and return n.", ["stack overflow"], "stack overflow", "menu builder", difficulty="intermediate"),
  EX("this-binding", "How this is set", "The call decides this for regular functions; arrows inherit it.", """
    const timer = {
      label: "Tea",
      regular() { return this.label; },
      nested() {
        const arrow = () => this.label;
        return arrow();
      }
    };
    const loose = timer.regular;
    console.log(timer.regular());
    console.log(timer.nested());
    try {
      loose();
    } catch (e) {
      console.log(e.name);
    }
   """, ["Tea", "Tea", "TypeError"], ["Taking a method off its object and expecting this to stay attached."], "Use loose.call(timer) and predict the output.", ["this", "execution context"], "this binding", "kitchen timer", difficulty="advanced"),
  EX("context-variables", "Each context has its own variables", "Recursive calls do not share locals.", """
    function countdown(n) {
      const label = `T-${n}`;
      if (n === 0) return [label];
      return [label, ...countdown(n - 1)];
    }
    console.log(countdown(3));
   """, ["[\"T-3\", \"T-2\", \"T-1\", \"T-0\"]"], ["Expecting label to be overwritten by the deeper calls."], "Return the labels in increasing order.", ["execution context", "recursion"], "per-call locals", "launch timer", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "add-base-case", "title": "Add the stopping case", "objective": "Stop recursion before it overflows the stack.",
   "starter": """
    function sumTo(n) {
      return n + sumTo(n - 1);
    }
    let result;
    try { result = sumTo(4); } catch (e) { result = e.name; }
    console.log(result);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["10", "RangeError", "undefined", "NaN"], "answer": 1, "explanation": "There is no stopping case, so the calls never end and the stack overflows."},
   "instructions": ["Predict, then run.", "Add a stopping case so `sumTo(0)` returns 0 and the program prints `10`.", "Press **Run Tests**."],
   "sampleInput": "4", "expectedOutput": "10",
   "hints": ["When should the calls stop?", "At n === 0 there is nothing left to add.", "if (n <= 0) return 0;"],
   "solution": """
    function sumTo(n) {
      if (n <= 0) return 0;
      return n + sumTo(n - 1);
    }
    let result;
    try { result = sumTo(4); } catch (e) { result = e.name; }
    console.log(result);
   """,
   "tests": [{"name": "Prints 10", "kind": "output", "expect": ["10"]}, {"name": "sumTo(100)", "kind": "value", "expr": "sumTo(100)", "expect": 5050}]},
  {"type": "B", "slug": "record-call-order", "title": "Record the call order", "objective": "Trace pushes and pops on the call stack.",
   "starter": """
    const trace = [];
    function load() {
      trace.push("load in");
      parse();
      trace.push("load out");
    }
    function parse() {
      trace.push("parse");
    }
    // TODO: call load, then set order to the array you expect trace to equal
    const order = [];
    console.log(order.join(", "));
   """,
   "instructions": ["Call `load()` and set `order` to the expected order as an array literal (not by copying trace).", "Expected output: `load in, parse, load out`.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "load in, parse, load out",
   "hints": ["load runs first, then pauses for parse.", "After parse returns, load continues.", "[\"load in\", \"parse\", \"load out\"]"],
   "solution": """
    const trace = [];
    function load() {
      trace.push("load in");
      parse();
      trace.push("load out");
    }
    function parse() {
      trace.push("parse");
    }
    load();
    const order = ["load in", "parse", "load out"];
    console.log(order.join(", "));
   """,
   "tests": [{"name": "Prints the order", "kind": "output", "expect": ["load in, parse, load out"]}, {"name": "Matches the real trace", "kind": "value", "expr": "trace.join() === order.join()", "expect": True}]},
  {"type": "C", "slug": "call-logger", "title": "Call logger", "objective": "Wrap functions to show nesting depth like a call stack.",
   "starter": """
    // Write traced(name, fn) and a shared log array
   """,
   "instructions": ["Create `const log = []` and `traced(name, fn)`, which returns a new function that pushes `\"  \".repeat(depth) + \"> \" + name` before calling fn and `\"  \".repeat(depth) + \"< \" + name` after it, increasing depth during the call.", "The wrapper returns fn's result and passes all arguments through.", "Wrap `const double = traced(\"double\", (n) => n * 2)` and `const quad = traced(\"quad\", (n) => double(double(n)))`, print `quad(3)` and then `log.join(\"|\")`.", "Press **Run Tests**."],
   "sampleInput": "quad(3)", "expectedOutput": "12\n> quad|  > double|  < double|  > double|  < double|< quad",
   "hints": ["Keep let depth = 0 next to log.", "Push the enter line, depth++, call, depth--, push the leave line.", "Use ...args to pass arguments through."],
   "solution": """
    const log = [];
    let depth = 0;
    function traced(name, fn) {
      return (...args) => {
        log.push("  ".repeat(depth) + "> " + name);
        depth++;
        const result = fn(...args);
        depth--;
        log.push("  ".repeat(depth) + "< " + name);
        return result;
      };
    }
    const double = traced("double", (n) => n * 2);
    const quad = traced("quad", (n) => double(double(n)));
    console.log(quad(3));
    console.log(log.join("|"));
   """,
   "tests": [{"name": "Prints result and log", "kind": "output", "expect": ["12", "> quad|  > double|  < double|  > double|  < double|< quad"]}, {"name": "Passes arguments", "kind": "value", "expr": "traced(\"add\", (a, b) => a + b)(2, 5)", "expect": 7}]}
 ],
 "prediction": {"code": "function a() { return b() + 1; }\nfunction b() { return c() * 2; }\nfunction c() { return 3; }\nconsole.log(a());\n", "question": "What is printed?", "options": ["7", "8", "6", "9"], "answer": 0, "explanation": "c returns 3, b returns 6, a returns 7: the innermost call finishes first."},
 "debugging": "debug-050",
 "scenario": {"title": "Reading a stack trace", "text": "A bug report includes an error with a stack trace: the top line is where the error happened, and each line below is the function that called it. Reading it from top to bottom walks back through the call stack to the user action that started it.", "code": "function parsePrice(text) {\n  if (Number.isNaN(Number(text))) throw new Error(`Bad price: ${text}`);\n  return Number(text);\n}\nfunction addItem(text) { return parsePrice(text); }\ntry { addItem(\"ten\"); } catch (e) { console.log(e.message); }\n"},
 "quiz": [
  Q("q-050-1", "Concept", "What happens to the call stack when a function returns?", ["A context is pushed", "Its context is popped and the caller continues", "The stack is cleared", "Nothing"], 1, ["Calling pushes.", "Correct.", "Only that context is removed.", "It changes."]),
  Q("q-050-2", "Predict the output", "What is printed?", ["1 2 3", "1 3 2", "2 1 3", "3 2 1"], 1, ["g runs before f returns.", "Correct: g runs inside f before f's last log.", "f starts first.", "Not reversed."], 'function g() { console.log(3); }\nfunction f() { console.log(1); g(); }\nf();\nconsole.log(2);'),
  Q("q-050-3", "Concept", "In a stack trace, which line shows where the error happened?", ["The bottom line", "The top line", "The middle", "It is not shown"], 1, ["The bottom is the oldest caller.", "Correct.", "No.", "It is the first line."]),
  Q("q-050-4", "Identify the bug", "Why does this throw RangeError: Maximum call stack size exceeded?", ["There is no stopping case", "n is const", "Recursion is not allowed", "The return is missing a semicolon"], 0, ["Correct.", "Not the cause.", "It is allowed.", "Not the cause."], 'function down(n) { return down(n - 1); }\ndown(5);'),
  Q("q-050-5", "Predict the output", "What is printed?", ["Box", "undefined", "An error", "label"], 0, ["Correct: arrow uses the method's this.", "The arrow inherits this.", "Valid.", "The value is printed."], 'const o = { label: "Box", show() { const f = () => this.label; return f(); } };\nconsole.log(o.show());'),
  Q("q-050-6", "Compare two solutions", "A deeply nested category tree has unknown depth. Which is safer for very deep trees?", ["Recursion with no limit", "A loop with an explicit stack array", "Copying the tree with JSON", "Using var"], 1, ["May overflow on deep data.", "Correct: no call stack limit.", "Does not process it.", "Not relevant."])
 ],
 "summary": ["An execution context holds one call's variables, scope link and this.", "The call stack pushes on call and pops on return.", "Stack traces list active calls, newest first.", "Recursion needs a stopping case; arrows inherit this."],
 "relatedProject": "project-09", "next": "lesson-051",
 "prompts": PR("execution contexts and the call stack", "Explain execution contexts, the call stack and stack traces with a three-function example, and how this is set.", "Give me six snippets with nested calls, recursion and this, and ask what each prints.", "My recursive function throws Maximum call stack size exceeded.", "Create three exercises that trace call order and fix recursion.", "Review my recursive and method-heavy code for stack and this problems.")
}
D50 = {"id": "debug-050", "slug": "folder-size-overflows", "lesson": "lesson-050", "level": 2, "category": "Recursion", "title": "Folder size calculation overflows the stack",
 "problem": "Calculating the size of a folder tree throws RangeError: Maximum call stack size exceeded instead of returning 60.",
 "reproduce": ["Press **Run Code**.", "Read the error name.", "Look at what totalSize calls itself with."],
 "expected": "Total: 60", "actual": "RangeError: Maximum call stack size exceeded",
 "broken": """
  const root = { size: 10, children: [{ size: 20, children: [] }, { size: 30, children: [] }] };
  function totalSize(folder) {
    let sum = folder.size;
    for (const child of folder.children) sum += totalSize(folder);
    return sum;
  }
  let total;
  try { total = totalSize(root); } catch (e) { total = e.name; }
  console.log(`Total: ${total}`);
 """,
 "fixed": """
  const root = { size: 10, children: [{ size: 20, children: [] }, { size: 30, children: [] }] };
  function totalSize(folder) {
    let sum = folder.size;
    for (const child of folder.children) sum += totalSize(child);
    return sum;
  }
  let total;
  try { total = totalSize(root); } catch (e) { total = e.name; }
  console.log(`Total: ${total}`);
 """,
 "hints": ["Does each recursive call move closer to the leaves?", "It calls totalSize with the same folder again, forever.", "Recurse into child, not folder."],
 "tests": [{"name": "Prints Total: 60", "kind": "output", "expect": ["Total: 60"]}, {"name": "total is 60", "kind": "value", "expr": "total", "expect": 60}],
 "rootCause": "The recursive call passed the same folder instead of the child, so it never reached a folder without children and the stack overflowed.",
 "prevention": ["Check that every recursive call works on a smaller part of the data.", "Write the stopping case first.", "Test with a tiny tree before large ones."]}

if __name__ == "__main__":
    for L in (L46, L47, L48, L49, L50): write_lesson(L)
    for D in (D46, D47, D48, D49, D50): write_debug(D)
    print("module 10 written")
