"""Module 3 · Decisions and Logic (Lessons 11–15)."""
from authoring import write_lesson, write_debug
from lessons_1_2 import P
from module_02 import Q, EX

# ------------------------------------------------------------------ Lesson 11
L11 = {
 "number": 11,
 "openingQuestion": "A login form compares the code you typed with the one that was sent to you. Should \"1042\" equal 1042?",
 "objective": "Compare values with ===, !==, <, >, <= and >=, explain why === is preferred over ==, and compare strings correctly.",
 "prerequisites": ["lesson-009", "lesson-010"], "estimatedMinutes": 40, "skills": ["logic", "comparison"],
 "starter": {"code": "const typedCode = \"1042\";\nconst sentCode = 1042;\nconsole.log(typedCode === sentCode);\nconsole.log(Number(typedCode) === sentCode);\n", "note": "=== compares value AND type. Convert the typed text first, then compare."},
 "beginner": [
  "Comparison operators ask a question and answer with a boolean: `>` greater than, `<` less than, `>=` at least, `<=` at most, `===` equal, `!==` not equal.",
  "`===` (strict equality) is true only when both the value and the type match: `5 === 5` is true, `\"5\" === 5` is false. Use `===` and `!==` by default.",
  "`==` (loose equality) converts types before comparing, so `\"5\" == 5` is true and `0 == \"\"` is true too. These surprises cause bugs, which is why professionals avoid `==`.",
  "Strings are compared character by character: `\"apple\" < \"banana\"` is true. Capital letters come before lowercase ones (`\"Zebra\" < \"apple\"` is true), so convert case first when comparing user input."
 ],
 "professional": [
  "Strict Equality Comparison never coerces; Abstract (loose) Equality applies a set of coercion rules (null == undefined, number vs string → ToNumber, boolean → ToNumber). The common exception in style guides is `x == null` to test for null or undefined.",
  "Relational operators coerce to primitives and then to numbers unless both operands are strings, which are compared by UTF-16 code units. For human-language ordering use `a.localeCompare(b)` or `Intl.Collator`.",
  "NaN is not equal to anything, including itself; `Object.is(NaN, NaN)` is true and `Object.is(0, -0)` is false, which matters for some algorithms.",
  "Objects and arrays compare by reference: `[1] === [1]` is false because they are two different objects. Comparing contents requires a deep comparison."
 ],
 "definitions": [
  {"term": "Comparison operator", "definition": "An operator that compares two values and gives true or false."},
  {"term": "Strict equality (===)", "definition": "True when two values have the same type and value."},
  {"term": "Loose equality (==)", "definition": "Converts types before comparing; can give surprising results."},
  {"term": "!==", "definition": "Strict not-equal."},
  {"term": "Lexicographic order", "definition": "Comparing text character by character, like a dictionary but by character code."}
 ],
 "visual": {"object": "object-007", "title": "Equality comparison laboratory", "caption": "Enter two values and compare ===, == and Object.is, with the type of each side."},
 "examples": [
  EX("comparison-operators", "The comparison operators", "Each comparison produces true or false.", """
    const total = 48;
    console.log(total > 50);
    console.log(total >= 48);
    console.log(total < 100);
    console.log(total === 48);
    console.log(total !== 50);
   """, ["false", "true", "true", "true", "true"], ["Writing => instead of >=."], "Check whether total is between 40 and 60 with two comparisons.", ["comparison"], "comparison operators", "checkout"),
  EX("strict-vs-loose", "Strict versus loose equality", "== converts types first; === never does.", """
    console.log("5" == 5);
    console.log("5" === 5);
    console.log(0 == "");
    console.log(0 === "");
    console.log(null == undefined);
    console.log(null === undefined);
   """, ["true", "false", "true", "false", "true", "false"], ["Using == and accepting \"\" as equal to 0."], "Compare true == 1 and true === 1.", ["equality", "coercion"], "===", "validation", difficulty="intermediate"),
  EX("string-comparison", "Comparing strings", "Strings compare by character codes. Capitals sort before lowercase letters.", """
    console.log("apple" < "banana");
    console.log("Zebra" < "apple");
    console.log("zebra" < "apple");
    console.log("ADA".toLowerCase() === "ada");
    console.log("10" < "9");
   """, ["true", "true", "false", "true", "true"], ["Comparing numbers stored as strings: \"10\" < \"9\" is true."], "Compare the numbers 10 and 9 instead of the strings.", ["string comparison"], "string comparison", "sorting", difficulty="intermediate"),
  EX("compare-references", "Arrays compare by reference", "Two arrays with the same contents are still two different arrays.", """
    const a = [1, 2];
    const b = [1, 2];
    const c = a;
    console.log(a === b);
    console.log(a === c);
    console.log(a.length === b.length);
   """, ["false", "true", "true"], ["Expecting === to compare list contents."], "Compare a[0] === b[0].", ["reference equality"], "references", "data", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "check-the-code", "title": "Check the verification code", "objective": "Convert typed text before a strict comparison.",
   "starter": """
    const sentCode = 4821;
    const typedCode = "4821";
    const isCorrect = typedCode === sentCode;
    console.log("Correct:", isCorrect);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Correct: true", "Correct: false", "An error", "Correct: 4821"], "answer": 1, "explanation": "A string never strictly equals a number."},
   "instructions": ["Predict, then run.", "Fix the comparison by converting `typedCode` with `Number()`. Keep `===`.", "The output must be `Correct: true`.", "Press **Run Tests**."],
   "sampleInput": "typed \"4821\"", "expectedOutput": "Correct: true",
   "hints": ["=== checks the type as well as the value.", "Make both sides numbers.", "const isCorrect = Number(typedCode) === sentCode;"],
   "solution": """
    const sentCode = 4821;
    const typedCode = "4821";
    const isCorrect = Number(typedCode) === sentCode;
    console.log("Correct:", isCorrect);
   """,
   "tests": [{"name": "Prints Correct: true", "kind": "output", "expect": ["Correct: true"]}, {"name": "Still uses ===", "kind": "check", "code": r"return /===/.test(__jspa.source) && !/[^=!]==[^=]/.test(__jspa.source)", "expectText": "=== and no =="}]},
  {"type": "B", "slug": "case-insensitive-match", "title": "Case-insensitive match", "objective": "Normalise strings before comparing them.",
   "starter": """
    const saved = "Ada.Lovelace@Example.com";
    const typed = "  ada.lovelace@example.com ";
    // TODO: compare the two emails ignoring case and surrounding spaces
    const same = saved === typed;
    console.log("Same email:", same);
   """,
   "instructions": ["Use `trim()` and `toLowerCase()` on both sides.", "The program must print `Same email: true`.", "Press **Run Tests**."],
   "sampleInput": "two spellings of one email", "expectedOutput": "Same email: true",
   "hints": ["The emails differ only in capitals and spaces.", "Clean both values the same way before ===.", "saved.trim().toLowerCase() === typed.trim().toLowerCase()"],
   "solution": """
    const saved = "Ada.Lovelace@Example.com";
    const typed = "  ada.lovelace@example.com ";
    const same = saved.trim().toLowerCase() === typed.trim().toLowerCase();
    console.log("Same email:", same);
   """,
   "tests": [{"name": "Prints Same email: true", "kind": "output", "expect": ["Same email: true"]}, {"name": "Normalises both sides", "kind": "check", "code": r"return (__jspa.source.match(/toLowerCase\(\)/g) || []).length >= 2 && /trim\(\)/.test(__jspa.source)", "expectText": "toLowerCase on both values and trim"}]},
  {"type": "C", "slug": "price-checks", "title": "Price rule checks", "objective": "Express business rules as comparisons.",
   "starter": """
    const price = 120;
    const budget = 150;
    const minimumOrder = 25;
   """,
   "instructions": ["Create three booleans: `withinBudget` (price at most budget), `meetsMinimum` (price at least minimumOrder) and `isRoundAmount` (price divisible by 10, using %).", "Print `true true true` with one console.log.", "Press **Run Tests**."],
   "sampleInput": "price 120, budget 150, minimum 25", "expectedOutput": "true true true",
   "hints": ["At most is <=, at least is >=.", "A number is divisible by 10 when the remainder is 0.", "const isRoundAmount = price % 10 === 0;"],
   "solution": """
    const price = 120;
    const budget = 150;
    const minimumOrder = 25;
    const withinBudget = price <= budget;
    const meetsMinimum = price >= minimumOrder;
    const isRoundAmount = price % 10 === 0;
    console.log(withinBudget, meetsMinimum, isRoundAmount);
   """,
   "tests": [{"name": "Prints three true values", "kind": "output", "expect": ["true true true"]}, {"name": "The booleans are correct", "kind": "value", "expr": "[withinBudget, meetsMinimum, isRoundAmount]", "expect": [True, True, True]}, {"name": "Uses comparisons, not literals", "kind": "check", "code": r"return /<=/.test(__jspa.source) && />=/.test(__jspa.source) && /%\s*10\s*===\s*0/.test(__jspa.source)", "expectText": "<=, >= and % 10 === 0"}]}
 ],
 "prediction": {"code": "console.log(3 === 3.0);\nconsole.log(\"3\" === 3);\nconsole.log(\"b\" > \"a\");\nconsole.log([3] === [3]);\n", "question": "What four lines are printed?", "options": ["true, false, true, false", "false, false, true, true", "true, true, true, true", "true, false, false, false"], "answer": 0, "explanation": "3 and 3.0 are the same number; types differ for \"3\"; \"b\" comes after \"a\"; two arrays are different objects."},
 "debugging": "debug-011",
 "scenario": {"title": "Promo code check", "text": "A checkout compares the promo code a shopper typed with the valid code. Shoppers type with spaces and in any case, so the comparison must normalise both values and use ===.", "code": "const valid = \"SAVE10\";\nconst typed = \" save10\";\nconsole.log(typed.trim().toUpperCase() === valid);\n"},
 "quiz": [
  Q("q-011-1", "Predict the output", "What does this print?", ["true", "false", "undefined", "An error"], 1, ["=== compares types too.", "Correct: string vs number.", "Comparisons give booleans.", "No error."], 'console.log("10" === 10);'),
  Q("q-011-2", "Predict the output", "What does this print?", ["true", "false"], 0, ["Correct: == converts \"\" to 0.", "Loose equality converts first."], 'console.log(0 == "");'),
  Q("q-011-3", "Concept", "Which operator means \"at least\"?", ["<=", ">=", "=>", "=="], 1, ["That is at most.", "Correct.", "=> is an arrow function, not a comparison.", "That is loose equality."]),
  Q("q-011-4", "Predict the output", "What does this print?", ["true", "false"], 0, ["Correct: \"1\" sorts before \"9\" as text.", "String comparison goes character by character."], 'console.log("100" < "9");'),
  Q("q-011-5", "Identify the bug", "The check is always false for a correct password. Why?", ["Passwords cannot be compared", "typed has a trailing space", "=== is case-insensitive", "Strings need =="], 1, ["They can.", "Correct: trim the input first.", "=== is case-sensitive.", "== would not remove the space."], 'const typed = "secret ";\nconsole.log(typed === "secret");'),
  Q("q-011-6", "Compare two solutions", "Which is the professional default for equality?", ["==", "===", "Both are equivalent", "Neither"], 1, ["== performs hidden conversions.", "Correct.", "They differ when types differ.", "=== is standard."])
 ],
 "summary": ["Comparisons give booleans.", "Use === and !==; == converts types and surprises.", "Strings compare by character codes: normalise case and spaces.", "Arrays and objects compare by reference."],
 "relatedProject": "project-09", "next": "lesson-012",
 "prompts": [
  P("Concept explanation", "=== versus ==", "I am learning equality in JavaScript.", "Explain === and == with six examples, three of them surprising.", "Beginner level.", "I can explain why === is preferred.", "Give me four comparisons to predict."),
  P("Code prediction", "Comparison drill", "I know <, >, <=, >=, === and !==.", "Ask me ten comparison questions with numbers and strings.", "Wait for answers.", "Each has one answer.", "Explain string ordering for any I miss."),
  P("Debugging", "Comparison always false", "My check of a typed code against a saved code is always false.", "Help me find out why with questions about types and spaces.", "No direct answer at first.", "I fix it myself.", "Suggest logs that reveal the problem."),
  P("Exercise generation", "Business rules", "I finished the price rules exercise.", "Create two exercises that turn business rules into comparisons.", "Fictional data, exact output.", "Each has three or more rules.", "Include expected output."),
  P("Code review", "Equality review", "My script uses several == comparisons.", "Review which ones could misbehave and suggest replacements.", "Explain each risk briefly.", "No == remains unless justified.", "List the lines to change.")
 ]
}
D11 = {"id": "debug-011", "slug": "promo-code-rejected", "lesson": "lesson-011", "level": 1, "category": "Logic error", "title": "A valid promo code is rejected",
 "problem": "Shoppers who type `save10` get \"Invalid code\" even though SAVE10 is a valid promotion.",
 "reproduce": ["Press **Run Code**.", "Log the typed code and the valid code side by side.", "Compare them character by character."],
 "expected": "Code accepted", "actual": "Invalid code",
 "broken": """
  const validCode = "SAVE10";
  const typed = " save10 ";
  const accepted = typed === validCode;
  console.log(accepted ? "Code accepted" : "Invalid code");
 """,
 "fixed": """
  const validCode = "SAVE10";
  const typed = " save10 ";
  const accepted = typed.trim().toUpperCase() === validCode;
  console.log(accepted ? "Code accepted" : "Invalid code");
 """,
 "hints": ["=== needs every character to match exactly.", "The typed value has spaces and lowercase letters.", "Normalise it first: `typed.trim().toUpperCase()`."],
 "tests": [{"name": "Accepts the code", "kind": "output", "expect": ["Code accepted"]}, {"name": "accepted is true", "kind": "value", "expr": "accepted", "expect": True}],
 "rootCause": "Strict string comparison is case- and whitespace-sensitive. User input must be normalised before it is compared with stored values.",
 "prevention": ["Normalise user input once (trim, case) before using it.", "Test with spaces and mixed case.", "Store codes in one canonical case."]}

# ------------------------------------------------------------------ Lesson 12
L12 = {
 "number": 12,
 "openingQuestion": "Free shipping applies to members OR orders over $50, but only AND when the item is in stock. How do programs combine conditions like these?",
 "objective": "Combine conditions with &&, || and !, predict short-circuit evaluation, and use logical operators to choose values.",
 "prerequisites": ["lesson-011"], "estimatedMinutes": 40, "skills": ["logic", "logical-operators"],
 "starter": {"code": "const isMember = false;\nconst total = 62;\nconst inStock = true;\nconst freeShipping = (isMember || total > 50) && inStock;\nconsole.log(freeShipping);\n", "note": "Parentheses make the rule read like the sentence: (member OR over 50) AND in stock."},
 "beginner": [
  "`&&` (AND) is true only when both sides are true. `||` (OR) is true when at least one side is true. `!` (NOT) flips true and false.",
  "Combine comparisons to express real rules: `age >= 18 && hasTicket`, `isAdmin || isOwner`, `!isBanned`.",
  "`&&` is evaluated before `||`, just as * comes before +. Add parentheses whenever you mix them so the rule is obvious to readers.",
  "JavaScript stops as soon as it knows the answer (**short-circuit**). With `false && anything`, the right side never runs; with `true || anything`, it never runs either."
 ],
 "professional": [
  "`&&` and `||` return one of their operands, not necessarily a boolean: `a || b` returns a if a is truthy, otherwise b; `a && b` returns a if a is falsy, otherwise b. This is why `name || \"Guest\"` works as a default.",
  "Short-circuiting enables guards such as `user && user.name`, though optional chaining (`user?.name`) is now clearer. `??` differs from `||` by only treating null and undefined as missing; mixing `??` with `&&`/`||` requires parentheses.",
  "De Morgan's laws help simplify conditions: `!(a && b)` equals `!a || !b`, and `!(a || b)` equals `!a && !b`.",
  "Logical assignment operators (`||=`, `&&=`, `??=`) assign only when the short-circuit condition allows it."
 ],
 "definitions": [
  {"term": "Logical AND (&&)", "definition": "True when both conditions are true."},
  {"term": "Logical OR (||)", "definition": "True when at least one condition is true."},
  {"term": "Logical NOT (!)", "definition": "Turns true into false and false into true."},
  {"term": "Short-circuit evaluation", "definition": "Stopping a logical expression as soon as its result is known."},
  {"term": "Truth table", "definition": "A table listing the result of a logical operator for every combination of inputs."}
 ],
 "visual": {"object": "object-008", "title": "Logical operator explorer", "caption": "Choose two values and see what &&, ||, ?? and ! return, and which side was used."},
 "examples": [
  EX("truth-table", "A truth table", "Every combination of two booleans with && and ||.", """
    console.log(true && true, true && false, false && false);
    console.log(true || false, false || false, false || true);
    console.log(!true, !false);
   """, ["true false false", "true false true", "false true"], ["Thinking || means \"exactly one\". It is true when both are true too."], "Add the line `console.log(!(true && false))` and predict it.", ["&&", "||", "!"], "logical operators", "console program"),
  EX("shipping-rule", "Combining real rules", "Parentheses make mixed && and || rules match the sentence.", """
    const isMember = false;
    const total = 45;
    const inStock = true;
    console.log((isMember || total >= 50) && inStock);
    const isWeekend = true;
    console.log(isWeekend && !isMember);
   """, ["false", "true"], ["Omitting parentheses: a || b && c is a || (b && c)."], "Change total to 55 and predict both lines.", ["conditions", "precedence"], "conditions", "shopping"),
  EX("short-circuit", "Short-circuit evaluation", "The right side runs only when needed. Here the log inside the function shows when it is called.", """
    function check(label, value) {
      console.log("checking", label);
      return value;
    }
    console.log(check("A", false) && check("B", true));
    console.log(check("C", true) || check("D", true));
   """, ["checking A", "false", "checking C", "true"], ["Putting important work on the right side of && and expecting it to always run."], "Swap the two calls on the first line and predict the output.", ["short-circuit"], "short-circuit", "console program", difficulty="intermediate"),
  EX("operands-returned", "&& and || return a value", "|| returns the first truthy operand; && returns the first falsy one (or the last).", """
    console.log("" || "Guest");
    console.log("Ada" || "Guest");
    console.log(0 && "never");
    console.log(5 && "five");
    console.log(null ?? "default");
   """, ["Guest", "Ada", "0", "five", "default"], ["Expecting || to always return true or false."], "What does `0 || null || \"x\"` print?", ["operands", "defaults"], "defaults", "user profile", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-discount-rule", "title": "Fix the discount rule", "objective": "Use parentheses to make a mixed rule correct.",
   "starter": """
    // Rule: students OR seniors get a discount, but only on weekdays.
    const isStudent = false;
    const isSenior = true;
    const isWeekday = false;
    const discount = isStudent || isSenior && isWeekday;
    console.log("Discount:", discount);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Discount: true", "Discount: false", "An error", "Discount: undefined"], "answer": 1, "explanation": "&& runs first: isSenior && isWeekday is false; false || false is false. It happens to be right here, but for the wrong reason."},
   "instructions": ["Predict, then run.", "Add parentheses so the code matches the rule: `(isStudent || isSenior) && isWeekday`.", "Then set `isStudent = true` and keep `isWeekday = false`: the output must still be `Discount: false`.", "Press **Run Tests**."],
   "sampleInput": "student true, senior true, weekday false", "expectedOutput": "Discount: false",
   "hints": ["Without parentheses, && is applied before ||.", "A student on a weekend must not get the discount.", "const discount = (isStudent || isSenior) && isWeekday;"],
   "solution": """
    const isStudent = true;
    const isSenior = true;
    const isWeekday = false;
    const discount = (isStudent || isSenior) && isWeekday;
    console.log("Discount:", discount);
   """,
   "tests": [{"name": "Prints Discount: false", "kind": "output", "expect": ["Discount: false"]}, {"name": "isStudent is true", "kind": "value", "expr": "isStudent", "expect": True}, {"name": "The OR is grouped", "kind": "check", "code": r"return /\(\s*isStudent\s*\|\|\s*isSenior\s*\)\s*&&\s*isWeekday/.test(__jspa.source)", "expectText": "(isStudent || isSenior) && isWeekday"}]},
  {"type": "B", "slug": "can-checkout", "title": "Can the shopper check out?", "objective": "Combine several conditions with && and !.",
   "starter": """
    const itemCount = 3;
    const hasAddress = true;
    const paymentDeclined = false;
    // TODO: canCheckout is true when there is at least one item,
    //       an address is set, and the payment was NOT declined
    const canCheckout = false;
    console.log("Can check out:", canCheckout);
   """,
   "instructions": ["Replace `false` with one expression using `>`, `&&` and `!`.", "The output must be `Can check out: true`.", "Press **Run Tests**."],
   "sampleInput": "3 items, address yes, declined no", "expectedOutput": "Can check out: true",
   "hints": ["Three conditions joined by &&.", "\"NOT declined\" is !paymentDeclined.", "itemCount > 0 && hasAddress && !paymentDeclined"],
   "solution": """
    const itemCount = 3;
    const hasAddress = true;
    const paymentDeclined = false;
    const canCheckout = itemCount > 0 && hasAddress && !paymentDeclined;
    console.log("Can check out:", canCheckout);
   """,
   "tests": [{"name": "Prints Can check out: true", "kind": "output", "expect": ["Can check out: true"]}, {"name": "Uses && and !", "kind": "check", "code": r"return /&&/.test(__jspa.source) && /!\s*paymentDeclined/.test(__jspa.source)", "expectText": "&& and !paymentDeclined"}]},
  {"type": "C", "slug": "access-rules", "title": "Library access rules", "objective": "Translate three sentences into logical expressions.",
   "starter": """
    const age = 15;
    const hasCard = true;
    const hasParent = false;
    const finesOwed = 0;
   """,
   "instructions": ["`canBorrow`: has a card AND owes no fines.", "`canEnterAlone`: age at least 16 OR accompanied by a parent.", "`mustPay`: NOT (fines equal 0).", "Print `true false false` in one console.log.", "Press **Run Tests**."],
   "sampleInput": "age 15, card yes, parent no, fines 0", "expectedOutput": "true false false",
   "hints": ["Each sentence becomes one const.", "OR is ||; at least is >=.", "const mustPay = !(finesOwed === 0);"],
   "solution": """
    const age = 15;
    const hasCard = true;
    const hasParent = false;
    const finesOwed = 0;
    const canBorrow = hasCard && finesOwed === 0;
    const canEnterAlone = age >= 16 || hasParent;
    const mustPay = !(finesOwed === 0);
    console.log(canBorrow, canEnterAlone, mustPay);
   """,
   "tests": [{"name": "Prints true false false", "kind": "output", "expect": ["true false false"]}, {"name": "Values are correct", "kind": "value", "expr": "[canBorrow, canEnterAlone, mustPay]", "expect": [True, False, False]}, {"name": "Uses ||, && and !", "kind": "check", "code": r"return /\|\|/.test(__jspa.source) && /&&/.test(__jspa.source) && /!/.test(__jspa.source)", "expectText": "all three logical operators"}]}
 ],
 "prediction": {"code": "const a = true, b = false;\nconsole.log(a && b);\nconsole.log(a || b);\nconsole.log(!a || b);\nconsole.log(\"\" || \"none\");\n", "question": "What four lines are printed?", "options": ["false, true, false, none", "false, true, true, none", "true, true, false, \"\"", "false, false, false, none"], "answer": 0, "explanation": "AND needs both; OR needs one; !a is false and b is false; \"\" is falsy so || returns \"none\"."},
 "debugging": "debug-012",
 "scenario": {"title": "Shipping eligibility", "text": "Shipping rules combine membership, totals, stock and destination. Teams write such rules with explicit parentheses and test every combination, because one misplaced || can give free shipping to everyone.", "code": "const ok = (true || false) && false;\nconsole.log(ok);\n"},
 "quiz": [
  Q("q-012-1", "Predict the output", "What does this print?", ["true", "false"], 1, ["Both sides must be true for &&.", "Correct."], "console.log(true && false);"),
  Q("q-012-2", "Predict the output", "What does this print?", ["true", "false"], 0, ["Correct: && runs first, giving false, then true || false.", "Remember && binds tighter."], "console.log(true || true && false);"),
  Q("q-012-3", "Concept", "When does the right side of `a && b` NOT run?", ["When a is truthy", "When a is falsy", "Always runs", "Never runs"], 1, ["Then b decides the result, so it runs.", "Correct: the result is already known.", "Short-circuit skips it sometimes.", "It runs when a is truthy."]),
  Q("q-012-4", "Predict the output", "What does this print?", ["true", "Guest", "\"\"", "false"], 1, ["|| returns an operand, not always a boolean.", "Correct.", "\"\" is falsy, so || moves on.", "Not a boolean here."], 'console.log("" || "Guest");'),
  Q("q-012-5", "Identify the bug", "Everyone gets free shipping. Why?", ["&& should be ||", "Missing parentheses make it isMember || (total > 50 && inStock)... and isMember is true", "total must be a string", "inStock is undefined"], 1, ["The operators are right; the grouping is not.", "Correct: group the OR.", "Types are fine.", "inStock is defined."], "const isMember = true, total = 10, inStock = false;\nconst free = isMember || total > 50 && inStock;"),
  Q("q-012-6", "Concept", "Which is equivalent to `!(a || b)`?", ["!a || !b", "!a && !b", "a && b", "!a && b"], 1, ["That is !(a && b).", "Correct: De Morgan's law.", "Not equivalent.", "Not equivalent."])
 ],
 "summary": ["&& needs both, || needs one, ! flips.", "&& binds tighter than ||; use parentheses for mixed rules.", "Evaluation short-circuits once the result is known.", "|| and && return an operand, which makes || useful for defaults (?? when 0 is valid)."],
 "relatedProject": "project-09", "next": "lesson-013",
 "prompts": [
  P("Concept explanation", "Logical operators with stories", "I am learning &&, || and !.", "Explain each with a real-world rule from shopping or travel.", "Beginner level; include a truth table.", "I can translate a sentence into a logical expression.", "Give me three sentences to translate."),
  P("Code prediction", "Short-circuit puzzles", "I know short-circuit evaluation.", "Give me six expressions with console.log calls on both sides and ask what prints.", "Wait for answers.", "Each has an exact output.", "Explain the order of evaluation."),
  P("Debugging", "Rule too generous", "My discount rule gives discounts on weekends too.", "Help me find the grouping problem.", "Ask me to print each part of the condition.", "I fix it myself.", "Suggest all combinations to test."),
  P("Exercise generation", "Rules to code", "I finished the library rules exercise.", "Create two exercises that turn policies into logical expressions.", "Exact expected output for given inputs.", "Each uses &&, || and !.", "Include expected output."),
  P("Code review", "Condition readability", "I have a long condition with five parts.", "Suggest how to split it into named booleans.", "Keep behaviour identical.", "Each part has a clear name.", "Provide test cases proving it still behaves the same.")
 ]
}
D12 = {"id": "debug-012", "slug": "free-shipping-for-everyone", "lesson": "lesson-012", "level": 1, "category": "Logic error", "title": "Out-of-stock items ship free",
 "problem": "Free shipping should apply only to in-stock items for members or orders of $50 or more. A member's out-of-stock order is getting free shipping.",
 "reproduce": ["Press **Run Code**.", "Read the rule in the comment and the expression below it.", "Work out which operator JavaScript applies first."],
 "expected": "Free shipping: false", "actual": "Free shipping: true",
 "broken": """
  // Rule: (member OR total at least 50) AND in stock
  const isMember = true;
  const total = 30;
  const inStock = false;
  const freeShipping = isMember || total >= 50 && inStock;
  console.log("Free shipping:", freeShipping);
 """,
 "fixed": """
  const isMember = true;
  const total = 30;
  const inStock = false;
  const freeShipping = (isMember || total >= 50) && inStock;
  console.log("Free shipping:", freeShipping);
 """,
 "hints": ["The comment and the code do not group the same way.", "&& is evaluated before ||, so the stock check only applies to the total.", "Add parentheses around the OR part."],
 "tests": [{"name": "Prints Free shipping: false", "kind": "output", "expect": ["Free shipping: false"]}, {"name": "freeShipping is false", "kind": "value", "expr": "freeShipping", "expect": False}],
 "rootCause": "Logical AND has higher precedence than OR, so `a || b && c` means `a || (b && c)`. A true first operand skipped the stock check entirely.",
 "prevention": ["Always parenthesise mixed && and ||.", "Name sub-conditions: const qualifies = isMember || total >= 50.", "Test every combination of the inputs."]}

# ------------------------------------------------------------------ Lesson 13
L13 = {
 "number": 13,
 "openingQuestion": "A grading app turns 87 into a B. How does a program choose one path out of several?",
 "objective": "Write if, else if and else statements, order conditions correctly, use blocks and guard clauses, and avoid assignment-instead-of-comparison mistakes.",
 "prerequisites": ["lesson-011", "lesson-012"], "estimatedMinutes": 45, "skills": ["logic", "conditionals"],
 "starter": {"code": "const score = 87;\nif (score >= 90) {\n  console.log(\"A\");\n} else if (score >= 80) {\n  console.log(\"B\");\n} else {\n  console.log(\"Keep practising\");\n}\n", "note": "Conditions are checked top to bottom. The first true one runs, and the rest are skipped."},
 "beginner": [
  "An `if` statement runs a block of code only when its condition is truthy: `if (stock === 0) { console.log(\"Sold out\"); }`.",
  "Add `else` for what happens otherwise, and `else if` for more choices. JavaScript checks the conditions in order and runs **only the first** block whose condition is true.",
  "Order matters: check the most specific or highest threshold first. If `score >= 50` came before `score >= 90`, everyone with 90 would get the 50 message.",
  "Use `===` inside conditions. A single `=` assigns a value instead of comparing, and `if (x = 5)` is always true."
 ],
 "professional": [
  "if evaluates its condition with ToBoolean, so truthiness rules apply. Being explicit (`if (items.length > 0)`) avoids misreading.",
  "Guard clauses (early returns) reduce nesting: handle invalid cases first and return, so the main path is not indented. In top-level scripts you can do the same with if/else chains.",
  "Braces are optional for single statements but leaving them out invites bugs when a second line is added; most style guides require them (`curly`).",
  "Blocks create scope for let and const: variables declared inside an if block do not exist after it."
 ],
 "definitions": [
  {"term": "if statement", "definition": "Runs a block only when its condition is true."},
  {"term": "else", "definition": "The block that runs when no earlier condition was true."},
  {"term": "else if", "definition": "An extra condition checked when the previous ones were false."},
  {"term": "Block", "definition": "Statements grouped in { } that run together."},
  {"term": "Guard clause", "definition": "An early check that handles an invalid case first so the main code stays simple."}
 ],
 "visual": {"object": "object-009", "title": "Conditional decision tree", "caption": "Step through an if / else if / else chain and watch which conditions are checked and which branch runs."},
 "examples": [
  EX("if-else", "if and else", "One of the two blocks always runs.", """
    const stock = 0;
    if (stock > 0) {
      console.log("In stock:", stock);
    } else {
      console.log("Sold out");
    }
   """, ["Sold out"], ["Putting a semicolon after if (...) which ends the if immediately."], "Set stock to 5 and run again.", ["if", "else"], "if statement", "inventory"),
  EX("grade-chain", "An else if chain", "Only the first matching branch runs, so the thresholds go from highest to lowest.", """
    const score = 74;
    let grade;
    if (score >= 90) {
      grade = "A";
    } else if (score >= 80) {
      grade = "B";
    } else if (score >= 70) {
      grade = "C";
    } else {
      grade = "Not yet";
    }
    console.log(`Score ${score}: ${grade}`);
   """, ["Score 74: C"], ["Ordering thresholds from lowest to highest, so everyone gets the first branch."], "Add a D band for scores of 60 or more.", ["else if", "ordering"], "else if", "grading"),
  EX("wrong-order", "When the order is wrong", "The first condition is too general, so the later ones can never run.", """
    const total = 120;
    if (total >= 50) {
      console.log("Free shipping");
    } else if (total >= 100) {
      console.log("Free shipping and a gift");
    }
   """, ["Free shipping"], ["Checking the broader condition first."], "Swap the two conditions so a total of 120 receives the gift.", ["ordering"], "else if", "shopping"),
  EX("guard-first", "Check the invalid cases first", "Handling bad input first keeps the main calculation simple.", """
    const quantityText = "abc";
    const quantity = Number(quantityText);
    if (quantityText.trim() === "") {
      console.log("Please enter a quantity");
    } else if (Number.isNaN(quantity) || quantity < 1) {
      console.log("Quantity must be a positive number");
    } else {
      console.log("Line total:", quantity * 25);
    }
   """, ["Quantity must be a positive number"], ["Calculating first and validating afterwards."], "Try \"3\", \"\" and \"-2\".", ["validation", "guard clauses"], "validation", "form input", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-assignment", "title": "Comparison, not assignment", "objective": "Spot = used instead of === in a condition.",
   "starter": """
    let status = "pending";
    if (status = "shipped") {
      console.log("Your parcel is on its way");
    } else {
      console.log("Your order is being prepared");
    }
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Your order is being prepared", "Your parcel is on its way", "An error", "Nothing"], "answer": 1, "explanation": "= assigns \"shipped\" to status; the non-empty string is truthy."},
   "instructions": ["Predict, then run.", "Fix the condition so it compares instead of assigning.", "The program must print `Your order is being prepared` and leave status as \"pending\".", "Press **Run Tests**."],
   "sampleInput": "status \"pending\"", "expectedOutput": "Your order is being prepared",
   "hints": ["One = stores a value.", "Use === to compare.", "if (status === \"shipped\") {"],
   "solution": """
    let status = "pending";
    if (status === "shipped") {
      console.log("Your parcel is on its way");
    } else {
      console.log("Your order is being prepared");
    }
   """,
   "tests": [{"name": "Prints the preparing message", "kind": "output", "expect": ["Your order is being prepared"]}, {"name": "status is unchanged", "kind": "value", "expr": "status", "expect": "pending"}]},
  {"type": "B", "slug": "shipping-bands", "title": "Shipping cost bands", "objective": "Complete an else if chain in the right order.",
   "starter": """
    const total = 65;
    let shipping;
    // TODO: total of 100 or more: 0
    //       total of 50 or more:  4.99
    //       anything else:        9.99
    console.log("Shipping:", shipping);
   """,
   "instructions": ["Write an if / else if / else chain that sets `shipping`.", "Start with the highest threshold.", "For a total of 65 the output must be `Shipping: 4.99`.", "Press **Run Tests**."],
   "sampleInput": "total 65", "expectedOutput": "Shipping: 4.99",
   "hints": ["Three bands means if, else if, else.", "Check >= 100 first, then >= 50.", "if (total >= 100) {\n  shipping = 0;\n} else if (total >= 50) {\n  shipping = 4.99;\n} else { ... }"],
   "solution": """
    const total = 65;
    let shipping;
    if (total >= 100) {
      shipping = 0;
    } else if (total >= 50) {
      shipping = 4.99;
    } else {
      shipping = 9.99;
    }
    console.log("Shipping:", shipping);
   """,
   "tests": [{"name": "Prints Shipping: 4.99", "kind": "output", "expect": ["Shipping: 4.99"]}, {"name": "Uses else if", "kind": "check", "code": r"return /else\s+if/.test(__jspa.source)", "expectText": "an else if branch"}, {"name": "Checks the 100 band before the 50 band", "kind": "check", "hidden": True, "code": r"return /total\s*>=?\s*100[\s\S]*total\s*>=?\s*50/.test(__jspa.source)", "expectText": "test total >= 100 first, then total >= 50"}]},
  {"type": "C", "slug": "ticket-pricing", "title": "Cinema ticket pricing", "objective": "Design a decision chain from a pricing table.",
   "starter": """
    const age = 67;
    const isTuesday = true;
    // Prices: under 12 → 6; 65 and over → 7; everyone else → 11.
    // On Tuesdays every ticket is 2 cheaper.
   """,
   "instructions": ["Compute `price` with an if / else if / else chain, then apply the Tuesday reduction with a separate if.", "Print `Ticket: 5` for the given values.", "Press **Run Tests**."],
   "sampleInput": "age 67, Tuesday", "expectedOutput": "Ticket: 5",
   "hints": ["First choose the base price by age, then adjust it.", "Use let price so the Tuesday rule can change it.", "if (isTuesday) {\n  price -= 2;\n}"],
   "solution": """
    const age = 67;
    const isTuesday = true;
    let price;
    if (age < 12) {
      price = 6;
    } else if (age >= 65) {
      price = 7;
    } else {
      price = 11;
    }
    if (isTuesday) {
      price -= 2;
    }
    console.log(`Ticket: ${price}`);
   """,
   "tests": [{"name": "Prints Ticket: 5", "kind": "output", "expect": ["Ticket: 5"]}, {"name": "price is 5", "kind": "value", "expr": "price", "expect": 5}, {"name": "Uses an if chain and a separate Tuesday check", "kind": "check", "code": r"return /else\s+if/.test(__jspa.source) && /if\s*\(\s*isTuesday/.test(__jspa.source)", "expectText": "else if chain plus if (isTuesday)"}]}
 ],
 "prediction": {"code": "const temp = 18;\nif (temp > 25) {\n  console.log(\"hot\");\n} else if (temp > 15) {\n  console.log(\"mild\");\n} else if (temp > 5) {\n  console.log(\"cool\");\n}\nconsole.log(\"done\");\n", "question": "What is printed?", "options": ["mild, done", "mild, cool, done", "hot, done", "done"], "answer": 0, "explanation": "18 > 15 is the first true condition; later branches are skipped; done always prints."},
 "debugging": "debug-013",
 "scenario": {"title": "Grading and pricing tables", "text": "Business rules often come as tables: price bands, grade boundaries, shipping zones. An else if chain mirrors the table, and the order of the rows decides correctness.", "code": "const kg = 3;\nlet cost;\nif (kg > 10) cost = 20; else if (kg > 2) cost = 8; else cost = 4;\nconsole.log(cost);\n"},
 "quiz": [
  Q("q-013-1", "Predict the output", "What does this print?", ["big", "small", "big and small", "nothing"], 1, ["5 > 10 is false.", "Correct: the else block runs.", "Only one block runs.", "else always runs when if is false."], 'const n = 5;\nif (n > 10) { console.log("big"); } else { console.log("small"); }'),
  Q("q-013-2", "Concept", "In an else if chain, how many blocks can run?", ["All true ones", "At most one", "Exactly two", "Always all"], 1, ["Only the first true one runs.", "Correct (none if there is no else and nothing matches).", "No.", "No."]),
  Q("q-013-3", "Identify the bug", "Why does every order print \"Large\"?", ["The numbers are wrong", "if (size = \"L\") assigns instead of comparing", "Strings cannot be compared", "else is missing"], 1, ["The values are fine.", "Correct: use ===.", "They can.", "Adding else would not fix the assignment."], 'let size = "S";\nif (size = "L") { console.log("Large"); }'),
  Q("q-013-4", "Predict the output", "What does this print?", ["A", "B", "C", "A then B"], 1, ["85 >= 90 is false.", "Correct.", "The B branch matches first.", "Only one branch runs."], 'const s = 85;\nif (s >= 90) console.log("A");\nelse if (s >= 80) console.log("B");\nelse console.log("C");'),
  Q("q-013-5", "Compare two solutions", "Which ordering is correct for discounts (>= 100 → 20%, >= 50 → 10%)?", ["Check >= 50 first", "Check >= 100 first", "Order does not matter", "Use two separate ifs without else"], 1, ["A total of 120 would get only 10%.", "Correct: most specific first.", "It matters in an else if chain.", "Both would apply."]),
  Q("q-013-6", "Concept", "What is a guard clause?", ["A loop", "An early check for an invalid case", "A kind of comment", "A security feature"], 1, ["Not a loop.", "Correct.", "It is code.", "It is a style of writing conditions."])
 ],
 "summary": ["if runs a block when its condition is true; else handles the rest.", "else if chains run only the first true branch, so order thresholds carefully.", "Use === in conditions; = assigns.", "Handle invalid input first to keep the main path simple."],
 "relatedProject": "project-01", "next": "lesson-014",
 "prompts": [
  P("Concept explanation", "if / else if / else", "I am learning conditionals.", "Explain if, else if and else using a parcel tracking example.", "Beginner level.", "I can predict which branch runs.", "Give me three inputs to trace."),
  P("Code prediction", "Branch tracing", "I can read else if chains.", "Give me five chains with an input and ask which branch runs.", "Wait for answers.", "Each has one answer.", "Explain ordering mistakes."),
  P("Debugging", "Wrong branch", "My grading program gives everyone the lowest grade.", "Help me find the ordering or comparison problem.", "Questions first.", "I fix the chain myself.", "Suggest boundary values to test (59, 60, 89, 90)."),
  P("Exercise generation", "Pricing tables", "I finished the cinema pricing exercise.", "Create two exercises from pricing tables.", "Exact expected output for given inputs.", "Each has at least three bands.", "Include expected outputs for three inputs."),
  P("Code review", "Nested if review", "My validation code has ifs nested four levels deep.", "Show me how guard clauses could flatten it.", "Keep behaviour identical.", "No more than two levels of nesting.", "Give tests that show the behaviour is unchanged.")
 ]
}
D13 = {"id": "debug-013", "slug": "everyone-gets-bronze", "lesson": "lesson-013", "level": 1, "category": "Logic error", "title": "Every customer is Bronze",
 "problem": "A loyalty program has Gold (1000+ points), Silver (500+) and Bronze (100+). A customer with 1,250 points is shown as Bronze.",
 "reproduce": ["Press **Run Code**.", "Trace the chain for 1250 points: which condition is checked first?", "Use **Visualize** to watch which branch runs."],
 "expected": "Tier: Gold", "actual": "Tier: Bronze",
 "broken": """
  const points = 1250;
  let tier = "None";
  if (points >= 100) {
    tier = "Bronze";
  } else if (points >= 500) {
    tier = "Silver";
  } else if (points >= 1000) {
    tier = "Gold";
  }
  console.log("Tier:", tier);
 """,
 "fixed": """
  const points = 1250;
  let tier = "None";
  if (points >= 1000) {
    tier = "Gold";
  } else if (points >= 500) {
    tier = "Silver";
  } else if (points >= 100) {
    tier = "Bronze";
  }
  console.log("Tier:", tier);
 """,
 "hints": ["Only the first true condition in a chain runs.", "1250 >= 100 is true, so the other checks never happen.", "Check the highest threshold first: Gold, then Silver, then Bronze."],
 "tests": [{"name": "Prints Tier: Gold", "kind": "output", "expect": ["Tier: Gold"]}, {"name": "tier is Gold", "kind": "value", "expr": "tier", "expect": "Gold"}],
 "rootCause": "The chain started with the broadest condition. Because else if stops at the first match, higher tiers were unreachable.",
 "prevention": ["Order threshold checks from most to least specific.", "Test values at each boundary.", "Read the chain aloud: could any branch be unreachable?"]}

# ------------------------------------------------------------------ Lesson 14
L14 = {
 "number": 14,
 "openingQuestion": "An order can be \"pending\", \"paid\", \"shipped\" or \"delivered\". Is a long else if chain the clearest way to handle each status?",
 "objective": "Use switch for one value compared against many cases, remember break, and use the conditional (ternary) operator for short two-way choices.",
 "prerequisites": ["lesson-013"], "estimatedMinutes": 40, "skills": ["logic", "conditionals"],
 "starter": {"code": "const status = \"shipped\";\nswitch (status) {\n  case \"paid\":\n    console.log(\"Preparing your order\");\n    break;\n  case \"shipped\":\n    console.log(\"On its way\");\n    break;\n  default:\n    console.log(\"Unknown status\");\n}\n", "note": "switch compares status with each case using ===. break stops it from running into the next case."},
 "beginner": [
  "`switch` compares one value against a list of `case` values and runs the matching case. It reads well when you have many exact values, such as statuses or menu choices.",
  "Each case usually ends with `break`. Without it, JavaScript keeps going into the next case (**fall-through**), which is occasionally useful but usually a bug.",
  "`default` runs when no case matches, like the final else.",
  "The **conditional operator** `condition ? valueIfTrue : valueIfFalse` chooses between two values in one expression: `const label = stock > 0 ? \"In stock\" : \"Sold out\";`."
 ],
 "professional": [
  "switch uses strict equality (===) to compare the discriminant with each case expression. Cases are evaluated in order and the first match wins.",
  "Intentional fall-through should be marked with a comment (`// falls through`), which linters recognise. Grouping several case labels on one block is the common legitimate use.",
  "Case blocks share one scope; wrap a case's statements in braces when declaring let/const inside it to avoid redeclaration errors.",
  "Many teams prefer an object lookup (`const labels = { paid: \"…\" }`) over switch for pure value mapping. Nested ternaries harm readability; keep the conditional operator for simple two-way choices."
 ],
 "definitions": [
  {"term": "switch", "definition": "Compares one value with several cases and runs the matching one."},
  {"term": "case", "definition": "A value in a switch to compare against."},
  {"term": "break", "definition": "Stops a switch (or loop) immediately."},
  {"term": "default", "definition": "The switch branch that runs when no case matches."},
  {"term": "Fall-through", "definition": "Running into the next case because break was left out."},
  {"term": "Conditional (ternary) operator", "definition": "`condition ? a : b`: chooses a value in one expression."}
 ],
 "visual": {"object": "object-010", "title": "Switch statement visualizer", "caption": "Step through a switch and see which case matches, and what happens when break is missing."},
 "examples": [
  EX("switch-basic", "switch with break", "Exactly one case runs because each ends with break.", """
    const day = "sat";
    switch (day) {
      case "sat":
        console.log("Open 10–16");
        break;
      case "sun":
        console.log("Closed");
        break;
      default:
        console.log("Open 9–18");
    }
   """, ["Open 10–16"], ["Forgetting break, so the next case's message prints too."], "Add a case for \"fri\" with late opening hours.", ["switch", "break", "default"], "switch", "store hours"),
  EX("fall-through", "Missing break: fall-through", "Without break, execution continues into the next cases.", """
    const level = 2;
    switch (level) {
      case 1:
        console.log("Welcome pack");
      case 2:
        console.log("Discount voucher");
      case 3:
        console.log("Free delivery");
    }
   """, ["Discount voucher", "Free delivery"], ["Assuming only the matching case runs when there is no break."], "Add break statements so level 2 only gets the voucher.", ["fall-through"], "switch", "loyalty", difficulty="intermediate"),
  EX("grouped-cases", "Grouping cases on purpose", "Several case labels can share one block.", """
    const month = 2;
    let days;
    switch (month) {
      case 4: case 6: case 9: case 11:
        days = 30;
        break;
      case 2:
        days = 28;
        break;
      default:
        days = 31;
    }
    console.log(`Month ${month} has ${days} days`);
   """, ["Month 2 has 28 days"], ["Writing case 4, 6, 9: (commas do not list cases)."], "Change month to 9 and to 12.", ["grouped cases"], "switch", "calendar"),
  EX("ternary", "The conditional operator", "A ternary chooses between two values inside an expression.", """
    const stock = 0;
    const label = stock > 0 ? "In stock" : "Sold out";
    console.log(label);
    const items = 1;
    console.log(`${items} ${items === 1 ? "item" : "items"} in your cart`);
   """, ["Sold out", "1 item in your cart"], ["Nesting several ternaries until nobody can read the line."], "Set items to 3 and run.", ["ternary"], "conditional operator", "shopping")
 ],
 "exercises": [
  {"type": "A", "slug": "add-the-breaks", "title": "Add the missing breaks", "objective": "Stop unwanted fall-through.",
   "starter": """
    const size = "M";
    switch (size) {
      case "S":
        console.log("Small: 10");
      case "M":
        console.log("Medium: 12");
      case "L":
        console.log("Large: 14");
    }
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Medium: 12", "Medium: 12 and Large: 14", "All three lines", "Nothing"], "answer": 1, "explanation": "The match is M, and without break the L case runs too."},
   "instructions": ["Predict, then run.", "Add `break` to each case so only `Medium: 12` prints.", "Add a `default` that prints `Unknown size`.", "Press **Run Tests**."],
   "sampleInput": "size M", "expectedOutput": "Medium: 12",
   "hints": ["Each case needs break as its last statement.", "default goes at the end, after the last case.", "case \"M\":\n  console.log(\"Medium: 12\");\n  break;"],
   "solution": """
    const size = "M";
    switch (size) {
      case "S":
        console.log("Small: 10");
        break;
      case "M":
        console.log("Medium: 12");
        break;
      case "L":
        console.log("Large: 14");
        break;
      default:
        console.log("Unknown size");
    }
   """,
   "tests": [{"name": "Prints only Medium: 12", "kind": "output", "expect": ["Medium: 12"]}, {"name": "Has breaks and a default", "kind": "check", "code": r"return (__jspa.source.match(/break;/g) || []).length >= 3 && /default\s*:/.test(__jspa.source)", "expectText": "three breaks and a default"}]},
  {"type": "B", "slug": "status-messages", "title": "Order status messages", "objective": "Write a switch with a default.",
   "starter": """
    const status = "delivered";
    let message;
    // TODO: switch on status:
    //   "pending" → "Waiting for payment"
    //   "shipped" → "On its way"
    //   "delivered" → "Delivered. Enjoy!"
    //   anything else → "Status unknown"
    console.log(message);
   """,
   "instructions": ["Write the switch that sets `message`.", "The output must be `Delivered. Enjoy!`.", "Press **Run Tests**."],
   "sampleInput": "status delivered", "expectedOutput": "Delivered. Enjoy!",
   "hints": ["switch (status) { case \"pending\": ... }", "Assign message in each case and break.", "case \"delivered\":\n  message = \"Delivered. Enjoy!\";\n  break;"],
   "solution": """
    const status = "delivered";
    let message;
    switch (status) {
      case "pending":
        message = "Waiting for payment";
        break;
      case "shipped":
        message = "On its way";
        break;
      case "delivered":
        message = "Delivered. Enjoy!";
        break;
      default:
        message = "Status unknown";
    }
    console.log(message);
   """,
   "tests": [{"name": "Prints the delivered message", "kind": "output", "expect": ["Delivered. Enjoy!"]}, {"name": "Uses switch with default", "kind": "check", "code": r"return /switch\s*\(\s*status\s*\)/.test(__jspa.source) && /default\s*:/.test(__jspa.source)", "expectText": "switch (status) with a default"}]},
  {"type": "C", "slug": "cart-badge", "title": "Cart badge text", "objective": "Use ternaries for small two-way choices.",
   "starter": """
    const count = 1;
    const total = 0;
   """,
   "instructions": ["Create `badge`: `\"1 item\"` when count is 1, otherwise `\"N items\"` (use a ternary inside a template literal).", "Create `totalLabel`: `\"Free\"` when total is 0, otherwise `\"$\"` + total.", "Print `1 item | Free`.", "Press **Run Tests**."],
   "sampleInput": "count 1, total 0", "expectedOutput": "1 item | Free",
   "hints": ["condition ? a : b gives one of two values.", "`${count} ${count === 1 ? \"item\" : \"items\"}`", "const totalLabel = total === 0 ? \"Free\" : \"$\" + total;"],
   "solution": """
    const count = 1;
    const total = 0;
    const badge = `${count} ${count === 1 ? "item" : "items"}`;
    const totalLabel = total === 0 ? "Free" : "$" + total;
    console.log(`${badge} | ${totalLabel}`);
   """,
   "tests": [{"name": "Prints 1 item | Free", "kind": "output", "expect": ["1 item | Free"]}, {"name": "Uses two ternaries", "kind": "check", "code": r"return (__jspa.source.match(/\?[^?:]+:/g) || []).length >= 2", "expectText": "two conditional operators"}, {"name": "badge is correct", "kind": "value", "expr": "badge", "expect": "1 item"}]}
 ],
 "prediction": {"code": "const x = 3;\nswitch (x) {\n  case 1: console.log(\"one\");\n  case 3: console.log(\"three\");\n  case 4: console.log(\"four\"); break;\n  default: console.log(\"other\");\n}\n", "question": "What is printed?", "options": ["three, four", "three", "three, four, other", "other"], "answer": 0, "explanation": "Case 3 matches; without break it falls into case 4, whose break stops the switch."},
 "debugging": "debug-014",
 "scenario": {"title": "Order status dashboard", "text": "Status values come from a fixed list, so a switch (or a lookup object) maps each status to its message and colour. The default branch catches any new status the back end introduces.", "code": "const s = \"refunded\";\nswitch (s) { case \"paid\": console.log(\"green\"); break; default: console.log(\"grey\"); }\n"},
 "quiz": [
  Q("q-014-1", "Predict the output", "What does this print?", ["Yes", "No", "true", "An error"], 1, ["5 > 10 is false.", "Correct.", "The ternary returns one of the two strings.", "Valid syntax."], 'console.log(5 > 10 ? "Yes" : "No");'),
  Q("q-014-2", "Concept", "What does break do inside a switch?", ["Skips the next case only", "Stops the switch", "Restarts the switch", "Causes an error"], 1, ["It leaves the whole switch.", "Correct.", "No.", "It is valid."]),
  Q("q-014-3", "Concept", "Which comparison does switch use?", ["==", "===", ">", "It depends"], 1, ["switch is strict.", "Correct.", "Only equality.", "Always ===."]),
  Q("q-014-4", "Predict the output", "What does this print?", ["none", "one", "An error", "nothing"], 0, ["Correct: \"1\" !== 1, so default runs.", "switch uses ===.", "No error.", "default runs."], 'switch ("1") { case 1: console.log("one"); break; default: console.log("none"); }'),
  Q("q-014-5", "Identify the bug", "Why do both messages print?", ["Two cases matched", "The first case has no break", "default always runs", "switch needs else"], 1, ["Only one matched.", "Correct: fall-through.", "default only runs if reached.", "No else in switch."], 'switch ("a") { case "a": console.log("A"); case "b": console.log("B"); }'),
  Q("q-014-6", "Compare two solutions", "For mapping 12 menu keys to actions, which is usually clearest?", ["12 nested ternaries", "A switch or a lookup object", "12 separate if statements without else", "A loop"], 1, ["Unreadable.", "Correct.", "Works, but all conditions are checked and intent is less clear.", "Not appropriate."])
 ],
 "summary": ["switch compares one value with several cases using ===.", "End each case with break unless fall-through is intended and commented.", "default handles unmatched values.", "Use condition ? a : b for short two-way choices; avoid nesting it."],
 "relatedProject": "project-09", "next": "lesson-015",
 "prompts": [
  P("Concept explanation", "switch versus if", "I know if/else if and am learning switch.", "Explain when switch reads better, with two side-by-side examples.", "Beginner level.", "I can choose between switch and if.", "Give me two scenarios to decide."),
  P("Code prediction", "Fall-through puzzles", "I know break and default.", "Give me five switch statements with missing breaks and ask what prints.", "Wait for answers.", "Each has one exact output.", "Explain the flow for any I miss."),
  P("Debugging", "Extra messages", "My switch prints two messages instead of one.", "Help me find why.", "Questions first.", "I fix it myself.", "Ask me to add a log at each case."),
  P("Exercise generation", "Menu choices", "I finished the order status exercise.", "Create two switch exercises (calculator operator, keyboard shortcut).", "Exact expected output.", "Each has a default.", "Include expected output for three inputs."),
  P("Code review", "Ternary readability", "My code has a ternary nested three levels deep.", "Rewrite suggestions that are easier to read.", "Same behaviour.", "No nested ternaries.", "List inputs and outputs that prove equivalence.")
 ]
}
D14 = {"id": "debug-014", "slug": "two-discounts-applied", "lesson": "lesson-014", "level": 1, "category": "Logic error", "title": "Silver members get two discounts",
 "problem": "Silver members should get 10% off. The checkout applies 10% and then another 5%, and the final price is too low.",
 "reproduce": ["Press **Run Code**.", "Count how many discount lines run for a silver member.", "Look at the end of each case."],
 "expected": "Price: 90", "actual": "Price: 85.5",
 "broken": """
  const tier = "silver";
  let price = 100;
  switch (tier) {
    case "gold":
      price = price * 0.8;
    case "silver":
      price = price * 0.9;
    case "bronze":
      price = price * 0.95;
  }
  console.log("Price:", price);
 """,
 "fixed": """
  const tier = "silver";
  let price = 100;
  switch (tier) {
    case "gold":
      price = price * 0.8;
      break;
    case "silver":
      price = price * 0.9;
      break;
    case "bronze":
      price = price * 0.95;
      break;
  }
  console.log("Price:", price);
 """,
 "hints": ["The silver case matched. What runs after it?", "Without break, execution falls through into the bronze case.", "Add break at the end of every case."],
 "tests": [{"name": "Prints Price: 90", "kind": "output", "expect": ["Price: 90"]}, {"name": "price is 90", "kind": "value", "expr": "price", "expect": 90}],
 "rootCause": "Each case lacked break, so after the silver case matched, execution continued into the bronze case and applied a second discount.",
 "prevention": ["End every case with break (or return).", "Enable the no-fallthrough lint rule.", "Test each tier separately."]}

# ------------------------------------------------------------------ Lesson 15
L15 = {
 "number": 15,
 "openingQuestion": "How would you write the rules of a password checker, a parking fee calculator or a quiz scorer so that every case is handled and tested?",
 "objective": "Plan a decision-making program from requirements, combine comparisons, logical operators and conditionals, and test it with boundary values.",
 "prerequisites": ["lesson-013", "lesson-014"], "estimatedMinutes": 50, "skills": ["logic", "problem-solving"],
 "starter": {"code": "const password = \"sunny42\";\nconst longEnough = password.length >= 8;\nconst hasDigit = /[0-9]/.test(password);\nif (longEnough && hasDigit) {\n  console.log(\"Strong enough\");\n} else {\n  console.log(\"Too weak\");\n}\n", "note": "Each rule gets a named boolean; the decision combines them. (The /[0-9]/ part is a regular expression that looks for a digit; you will meet them later.)"},
 "beginner": [
  "Decision programs follow a plan: **list the rules**, give each rule a **named boolean**, combine them in an **if chain**, and **print** the result.",
  "Write the rules in plain language first: \"A password is strong when it has at least 8 characters AND a digit.\" Each \"and\"/\"or\" becomes && or ||.",
  "Test **boundary values**: if the rule is \"8 or more\", test 7, 8 and 9. Most bugs hide at the edges.",
  "Handle invalid input before the main rules, and give every message a clear reason: \"Too short\" helps more than \"Invalid\"."
 ],
 "professional": [
  "Separate decision logic from input and output: a pure function (Lesson 21) that takes values and returns a decision is easy to test with many cases.",
  "Decision tables enumerate every combination of conditions and the expected outcome. They expose missing cases and are a direct source of test cases.",
  "Equivalence partitioning groups inputs that behave the same; boundary value analysis tests the edges of each group. Both keep test suites small but meaningful.",
  "Prefer data-driven rules (thresholds in constants or configuration) over magic numbers spread through conditions, so rules can change without rewriting logic."
 ],
 "definitions": [
  {"term": "Requirement", "definition": "A statement of what the program must do."},
  {"term": "Boundary value", "definition": "An input at the edge of a rule, such as exactly 8 characters for an \"8 or more\" rule."},
  {"term": "Decision table", "definition": "A table of condition combinations and the expected result for each."},
  {"term": "Magic number", "definition": "An unexplained number in code; replace it with a named constant."},
  {"term": "Edge case", "definition": "An unusual input, such as zero, empty text or the largest allowed value."}
 ],
 "visual": {"object": "object-009", "title": "Conditional decision tree", "caption": "Trace the decision path for different inputs and compare it with the rules."},
 "examples": [
  EX("parking-fee", "Parking fee rules", "Named constants keep the rules readable and easy to change.", """
    const FREE_MINUTES = 30;
    const HOURLY_RATE = 3;
    const DAILY_MAX = 15;
    const minutes = 200;
    let fee;
    if (minutes <= FREE_MINUTES) {
      fee = 0;
    } else {
      fee = Math.ceil(minutes / 60) * HOURLY_RATE;
      if (fee > DAILY_MAX) fee = DAILY_MAX;
    }
    console.log(`${minutes} minutes: $${fee}`);
   """, ["200 minutes: $12"], ["Hard-coding 3 and 15 in several places."], "Try 25, 61 and 400 minutes.", ["constants", "conditions"], "rules", "parking"),
  EX("boundaries", "Testing the boundaries", "Checking just below, at and above the limit catches off-by-one mistakes.", """
    const MIN_AGE = 18;
    const ages = [17, 18, 19];
    console.log(ages[0], ages[0] >= MIN_AGE);
    console.log(ages[1], ages[1] >= MIN_AGE);
    console.log(ages[2], ages[2] >= MIN_AGE);
   """, ["17 false", "18 true", "19 true"], ["Using > when the rule says \"at least\"."], "Change >= to > and see which boundary breaks.", ["boundary values"], "testing", "validation"),
  EX("quiz-result", "Quiz result with reasons", "Each outcome prints a specific reason.", """
    const correct = 7;
    const total = 10;
    const percent = correct / total * 100;
    let result;
    if (total === 0) {
      result = "No questions answered";
    } else if (percent >= 90) {
      result = "Excellent";
    } else if (percent >= 70) {
      result = "Pass";
    } else {
      result = `Not yet: ${70 - percent} points below the pass mark`;
    }
    console.log(`${percent}%: ${result}`);
   """, ["70%: Pass"], ["Dividing by total before checking it is not zero."], "Try correct = 5.", ["percentages", "else if"], "decisions", "quiz"),
  EX("password-feedback", "Specific feedback", "Checking rules separately lets the program say exactly what is missing.", """
    const password = "sunshine";
    const longEnough = password.length >= 8;
    const hasDigit = /[0-9]/.test(password);
    const hasUpper = password !== password.toLowerCase();
    if (!longEnough) console.log("Add more characters");
    if (!hasDigit) console.log("Add a digit");
    if (!hasUpper) console.log("Add a capital letter");
    if (longEnough && hasDigit && hasUpper) console.log("Strong password");
   """, ["Add a digit", "Add a capital letter"], ["Reporting only the first failure, so users fix one problem at a time."], "Change the password until it prints Strong password.", ["named booleans", "feedback"], "validation", "sign-up form", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-boundary", "title": "Fix the boundary", "objective": "Correct an off-by-one comparison.",
   "starter": """
    // Rule: orders of 50 or more ship free.
    const total = 50;
    if (total > 50) {
      console.log("Free shipping");
    } else {
      console.log("Shipping: 4.99");
    }
   """,
   "prediction": {"question": "What does the starter print for exactly 50?", "options": ["Free shipping", "Shipping: 4.99", "Both", "Nothing"], "answer": 1, "explanation": "50 > 50 is false, but the rule says 50 or more."},
   "instructions": ["Predict, then run.", "Fix the comparison so an order of exactly 50 ships free.", "Press **Run Tests**."],
   "sampleInput": "total 50", "expectedOutput": "Free shipping",
   "hints": ["\"50 or more\" includes 50.", "Use >= instead of >.", "if (total >= 50) {"],
   "solution": """
    const total = 50;
    if (total >= 50) {
      console.log("Free shipping");
    } else {
      console.log("Shipping: 4.99");
    }
   """,
   "tests": [{"name": "Prints Free shipping", "kind": "output", "expect": ["Free shipping"]}, {"name": "Uses >= 50", "kind": "check", "code": r"return />=\s*50/.test(__jspa.source)", "expectText": ">= 50"}]},
  {"type": "B", "slug": "loan-eligibility", "title": "Library e-book loan", "objective": "Complete a decision with several named rules.",
   "starter": """
    const MAX_LOANS = 5;
    const activeLoans = 3;
    const accountActive = true;
    const finesOwed = 2;
    // TODO: underLimit, noFines, then decide
    let decision = "";
    console.log(decision);
   """,
   "instructions": ["Create `underLimit` (activeLoans below MAX_LOANS) and `noFines` (finesOwed is 0).", "Set `decision`: account not active → `Account inactive`; fines → `Pay fines first`; at the limit → `Loan limit reached`; otherwise `Loan approved`.", "For the given values the output is `Pay fines first`.", "Press **Run Tests**."],
   "sampleInput": "3 loans, active, fines 2", "expectedOutput": "Pay fines first",
   "hints": ["Check the most serious problem first.", "Use if / else if / else with the named booleans.", "if (!accountActive) { decision = \"Account inactive\"; } else if (!noFines) { ... }"],
   "solution": """
    const MAX_LOANS = 5;
    const activeLoans = 3;
    const accountActive = true;
    const finesOwed = 2;
    const underLimit = activeLoans < MAX_LOANS;
    const noFines = finesOwed === 0;
    let decision = "";
    if (!accountActive) {
      decision = "Account inactive";
    } else if (!noFines) {
      decision = "Pay fines first";
    } else if (!underLimit) {
      decision = "Loan limit reached";
    } else {
      decision = "Loan approved";
    }
    console.log(decision);
   """,
   "tests": [{"name": "Prints Pay fines first", "kind": "output", "expect": ["Pay fines first"]}, {"name": "Named booleans are correct", "kind": "value", "expr": "[underLimit, noFines]", "expect": [True, False]}]},
  {"type": "C", "slug": "bmi-free-fitness-band", "title": "Delivery time estimator", "objective": "Turn a requirements list into a tested decision program.",
   "starter": """
    // Requirements
    // - distance in km, express true/false
    // - distance 0 or less → "Invalid distance"
    // - up to 10 km → 1 day, up to 100 km → 2 days, beyond → 4 days
    // - express removes one day, but never below 1 day
    const distance = 80;
    const express = true;
   """,
   "instructions": ["Compute `days` following the requirements and print `Delivery in 1 day` or `Delivery in N days`, or the invalid message.", "For 80 km express the output is `Delivery in 1 day`.", "Press **Run Tests**."],
   "sampleInput": "80 km, express", "expectedOutput": "Delivery in 1 day",
   "hints": ["Validate the distance first.", "Choose the base days with an else if chain, then apply express with Math.max(1, days - 1).", "const label = days === 1 ? \"day\" : \"days\";"],
   "solution": """
    const distance = 80;
    const express = true;
    let days;
    if (distance <= 0) {
      console.log("Invalid distance");
    } else {
      if (distance <= 10) {
        days = 1;
      } else if (distance <= 100) {
        days = 2;
      } else {
        days = 4;
      }
      if (express) days = Math.max(1, days - 1);
      console.log(`Delivery in ${days} ${days === 1 ? "day" : "days"}`);
    }
   """,
   "tests": [{"name": "Prints Delivery in 1 day", "kind": "output", "expect": ["Delivery in 1 day"]}, {"name": "days is 1", "kind": "value", "expr": "days", "expect": 1}, {"name": "Applies the minimum of 1 day", "kind": "check", "code": r"return /Math\.max\(\s*1/.test(__jspa.source) || /days\s*<\s*1/.test(__jspa.source) || /days\s*>\s*1/.test(__jspa.source)", "expectText": "express never goes below 1 day"}]}
 ],
 "prediction": {"code": "const MIN = 10;\nconst values = [9, 10, 11];\nconsole.log(values[0] >= MIN, values[1] >= MIN, values[2] > MIN);\n", "question": "What is printed?", "options": ["false true true", "false false true", "true true true", "false true false"], "answer": 0, "explanation": "9 is below; 10 is exactly at the limit; 11 > 10."},
 "debugging": "debug-015",
 "scenario": {"title": "From rules to code", "text": "The Tip Calculator's validation stage is a decision program: bill above 0 and at most 100,000, tip 0–100, people 1–50. Each rule is a named check, and the tests probe every boundary.", "code": "const people = 51;\nconsole.log(people >= 1 && people <= 50 ? \"ok\" : \"Enter 1 to 50 people\");\n"},
 "quiz": [
  Q("q-015-1", "Concept", "Which inputs best test the rule \"at least 8 characters\"?", ["1, 100", "7, 8, 9", "8 only", "0"], 1, ["They miss the edge.", "Correct: just below, at and above.", "One value misses mistakes on either side.", "Too little."]),
  Q("q-015-2", "Concept", "Why replace `if (fee > 15)` with `if (fee > DAILY_MAX)`?", ["It runs faster", "The rule is named and can change in one place", "It is required by JavaScript", "It avoids errors"], 1, ["Same speed.", "Correct.", "Not required.", "Clarity, not errors."]),
  Q("q-015-3", "Predict the output", "What does this print?", ["Pass", "Fail", "Excellent", "Nothing"], 0, ["Correct: 75 >= 70 but < 90.", "75 is above 70.", "Needs 90.", "A branch matches."], 'const p = 75;\nconsole.log(p >= 90 ? "Excellent" : p >= 70 ? "Pass" : "Fail");'),
  Q("q-015-4", "Identify the bug", "What happens when total is 0?", ["It prints 0", "It divides by zero and prints NaN or Infinity", "It throws an error", "It prints nothing"], 1, ["0 / 0 is not 0.", "Correct: check total first.", "JavaScript does not throw on division by zero.", "It prints NaN."], "const correct = 0, total = 0;\nconsole.log(correct / total * 100);"),
  Q("q-015-5", "Concept", "What is a decision table for?", ["Storing data", "Listing every combination of conditions and the expected result", "Drawing charts", "Sorting values"], 1, ["Not storage.", "Correct.", "Not charts.", "Not sorting."]),
  Q("q-015-6", "Compare two solutions", "Which feedback is more helpful?", ["\"Invalid password\"", "\"Add a digit and a capital letter\"", "Both are equally helpful", "No feedback"], 1, ["It hides what to fix.", "Correct: specific and actionable.", "Specific feedback is better.", "Users need feedback."])
 ],
 "summary": ["Start from plain-language rules; give each rule a named boolean.", "Validate input first and give specific feedback.", "Use named constants instead of magic numbers.", "Test boundary values just below, at and above each limit."],
 "relatedProject": "project-01", "next": "lesson-016",
 "prompts": [
  P("Concept explanation", "Boundary testing", "I am learning to test decision programs.", "Explain boundary values and equivalence classes with a parking-fee example.", "Beginner level.", "I can choose test inputs for any rule.", "Give me a rule and ask me for test inputs."),
  P("Planning", "Rules to plan", "I want to write a decision program for a cinema discount.", "Help me write the rules in plain language and a decision table before any code.", "No code until I approve the table.", "Every combination has an outcome.", "Ask me which outcomes surprised me."),
  P("Debugging", "Off by one", "My eligibility check fails for exactly the minimum age.", "Help me find the comparison error.", "Questions only.", "I fix it myself.", "Suggest the three boundary tests."),
  P("Exercise generation", "Decision projects", "I finished the delivery estimator.", "Create two small decision programs with requirements lists.", "Exact expected output for three inputs each.", "Each has a validation rule.", "Include expected outputs."),
  P("Code review", "Magic numbers", "My decision code has numbers like 30, 3 and 15 in several places.", "Show me which to turn into named constants.", "Keep behaviour identical.", "No unexplained numbers remain.", "List the constants and their meaning.")
 ]
}
D15 = {"id": "debug-015", "slug": "sixty-minutes-charged-two-hours", "lesson": "lesson-015", "level": 1, "category": "Boundary error", "title": "Exactly 60 minutes is charged as 2 hours",
 "problem": "Parking costs $3 per started hour. A driver who parks for exactly 60 minutes is charged $6.",
 "reproduce": ["Press **Run Code** with minutes = 60.", "Work out how many hours the formula counts.", "Test 59, 60 and 61 minutes."],
 "expected": "Fee: $3", "actual": "Fee: $6",
 "broken": """
  const RATE = 3;
  const minutes = 60;
  const hours = Math.floor(minutes / 60) + 1;
  console.log(`Fee: $${hours * RATE}`);
 """,
 "fixed": """
  const RATE = 3;
  const minutes = 60;
  const hours = Math.ceil(minutes / 60);
  console.log(`Fee: $${hours * RATE}`);
 """,
 "hints": ["The formula gives the right answer for 59 and 61 minutes, but not for exactly 60.", "floor(60 / 60) + 1 is 2. Which Math method rounds up only when there is a remainder?", "Use Math.ceil(minutes / 60)."],
 "tests": [{"name": "Prints Fee: $3", "kind": "output", "expect": ["Fee: $3"]}, {"name": "hours is 1", "kind": "value", "expr": "hours", "expect": 1}],
 "rootCause": "`Math.floor(x) + 1` only equals \"round up\" when x is not a whole number. At exact multiples it adds an extra hour.",
 "prevention": ["Use Math.ceil for \"per started unit\" rules.", "Test exactly at each boundary.", "Write the rule as a comment next to the formula."]}

if __name__ == "__main__":
    for L in (L11, L12, L13, L14, L15): write_lesson(L)
    for D in (D11, D12, D13, D14, D15): write_debug(D)
    print("module 3 written")
