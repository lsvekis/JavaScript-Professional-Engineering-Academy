# Authoring source for presenter/demos.json. Every step's target is checked against the live UI by
# tests/browser/presenter.cjs, so narration never names a button that does not exist.
import json, os
L1 = "lessons/lesson-001-what-is-javascript/"
L2 = "lessons/lesson-002-first-javascript-program/"
L5 = "lessons/lesson-005-reading-errors-and-developing-a-programming-mindset/"
CART = "projects/project-09-shopping-cart-price-calculator/"
def S(say, do, expect, text=None, selector=None):
    t = {}
    if text: t["text"] = text
    if selector: t["selector"] = selector
    return {"say": say, "do": do, "expect": expect, "target": t}
demos = [
 {"id": "demo-01", "title": "Your first JavaScript in three minutes", "page": "#mission", "minutes": 3, "objective": "Show a complete beginner running, changing and breaking code safely.", "steps": [
   S("Here is a real JavaScript editor on the academy home page. No install, no account.", "Point at the mission editor.", "The editor shows console.log with a hello message.", selector="#mission textarea"),
   S("Press Run Code and the console underneath shows exactly what the program printed.", "Click Run Code.", "Console: Hello! I am writing JavaScript.", text="▶ Run Code"),
   S("Each step on the left is checked against a real run, so the learner always knows they did it.", "Point at the step list.", "Step 1 shows done.", selector=".mission-steps"),
 ]},
 {"id": "demo-02", "title": "How a lesson works: predict, run, explain", "page": L1, "minutes": 5, "objective": "Tour the lesson structure of Lesson 1.", "steps": [
   S("Every lesson opens with a question from real applications, then working code you can run straight away.", "Scroll to Start with working code.", "A run panel with two console.log lines.", selector="#start"),
   S("Explanations come at two depths. Beginners see plain language; professionals see the precise terms.", "Click Professional in the Explanation section.", "The professional explanation appears.", text="Professional"),
   S("Before running the prediction code, learners commit to an answer.", "Choose an option, then click Lock in my prediction and run.", "Actual output appears with feedback.", text="Lock in my prediction and run"),
 ]},
 {"id": "demo-03", "title": "Guided exercise with three-level hints", "page": L2 + "#exercises", "minutes": 5, "objective": "Show the A exercise flow: predict, modify, run tests, hints.", "steps": [
   S("Exercise A starts with a prediction, so the learner thinks before typing.", "Answer the prediction and click Check my prediction.", "Feedback explains the answer.", text="Check my prediction"),
   S("Run Tests checks the behaviour, not the exact text of the code, so any correct solution passes.", "Click Run Tests on the starter.", "Some tests fail with expected and actual values.", text="✓ Run Tests"),
   S("Hints come in three levels: the concept, the direction, then partial code.", "Click Show Hint.", "Hint 1 · Concept appears.", text="Show Hint (1 of 3)"),
   S("The solution is only offered after a genuine attempt.", "Point at Reveal Solution.", "Button enabled after one test run.", text="Reveal Solution"),
 ]},
 {"id": "demo-04", "title": "Debugging investigation: the welcome banner", "page": L1 + "#debugging", "minutes": 4, "objective": "Model the reproduce, locate, fix, verify loop.", "steps": [
   S("This investigation starts from a bug report, not from an explanation.", "Read the problem statement.", "Expected and actual results are listed.", selector="#debugging"),
   S("Hints narrow the search without giving the answer away.", "Click Hint 1.", "The first hint appears.", text="Hint 1 of 3"),
   S("Verify Fix runs automated checks: they fail on the broken code and pass on a correct fix.", "Click Verify Fix before changing anything.", "Checks fail.", text="✓ Verify Fix"),
 ]},
 {"id": "demo-05", "title": "Reading an error message", "page": L5 + "#visual", "minutes": 3, "objective": "Decode error name, message and line with the Error message decoder.", "steps": [
   S("Errors are messages, not failures. Let us reproduce a real one.", "Choose Misspelled variable in the list.", "ReferenceError: totl is not defined on line 2.", selector="#ed-sample"),
   S("The decoder splits the message into type, message and line, and suggests a plan.", "Click Decode.", "A table and an investigation plan appear.", text="Decode"),
 ]},
 {"id": "demo-06", "title": "Watch the call stack in the visualizer", "page": "visualizer/", "minutes": 4, "objective": "Step through nested function calls.", "steps": [
   S("The visualizer records each step of a real run with tracing added.", "Click Function calls.", "Code with lineTotal and cartTotal loads.", text="Function calls"),
   S("Step forward and watch cartTotal, then lineTotal, appear on the call stack.", "Click Step several times.", "The call stack shows lineTotal above cartTotal.", text="Step ▶"),
 ]},
 {"id": "demo-07", "title": "Shopping Cart: build a stage and test it", "page": CART + "#studio", "minutes": 6, "objective": "Show the project studio with preserved stages and tests.", "steps": [
   S("The cart is built in ten stages. Each stage keeps its own files, so nothing is overwritten.", "Open the stage list.", "Ten stages are listed.", selector="#stage-select"),
   S("Explore the finished stage first to see the goal running.", "Click Explore finished stage.", "The completed stage runs.", text="Explore finished stage"),
   S("Run Tests checks the stage against its requirements: totals, discount and tax.", "Click Run Tests.", "All stage tests pass on the finished version.", text="✓ Run Tests"),
 ]},
 {"id": "demo-08", "title": "Inspecting values with the Data type inspector", "page": "objects/002-data-type-inspector/", "minutes": 3, "objective": "Compare \"25\" and 25 and explain conversions.", "steps": [
   S("Type any expression and see its type, how the console shows it, and how it converts.", "Click the preset \"42\".", "typeof is string.", text="\"42\""),
   S("An empty string converts to 0 with Number. That is a trap in form validation.", "Click the preset \"\".", "Number(value) is 0.", text="\"\""),
 ]},
 {"id": "demo-09", "title": "Operator precedence, visually", "page": "objects/005-mathematical-expression-evaluator/", "minutes": 3, "objective": "Show grouping and evaluation order.", "steps": [
   S("JavaScript groups multiplication before addition. The tree shows the grouping.", "Click 4 + 6 * 2.", "Step 1 is 6 * 2 = 12, step 2 is 4 + 12 = 16.", text="4 + 6 * 2"),
   S("Parentheses change the grouping.", "Click (4 + 6) * 2.", "Result 20.", text="(4 + 6) * 2"),
 ]},
 {"id": "demo-10", "title": "Your portfolio and progress export", "page": "portfolio/", "minutes": 3, "objective": "Show that progress is based on demonstrated work and stays in the browser.", "steps": [
   S("Progress counts passed tests, solved investigations and correct answers, never page views.", "Point at the statistics.", "Counts of lessons, exercises, investigations and stages.", selector=".stats"),
   S("Learners can download a README for their own portfolio repository.", "Click Download portfolio README.", "A README.md file downloads.", text="Download portfolio README"),
 ]},
 {"id": "demo-11", "title": "Why professionals use ===", "page": "objects/007-equality-comparison-laboratory/", "minutes": 3, "objective": "Compare strict and loose equality on real values.", "steps": [
   S("Two values go in; every comparison operator is evaluated in the sandbox.", "Point at the two value fields.", "Left and right values are shown with their types.", selector=".fields-grid"),
   S("When === and == disagree, the lab explains which conversion == performed.", "Click Compare.", "A verdict says whether === and == agree.", text="Compare"),
 ]},
 {"id": "demo-12", "title": "Counting loop iterations", "page": "objects/011-for-loop-execution-explorer/", "minutes": 3, "objective": "Show that the condition is checked once more than the body runs.", "steps": [
   S("Each part of the for loop is an input: start, comparison, limit and update.", "Change the comparison from <= to <.", "The list of checks gets one line shorter.", selector="#fle-op"),
   S("The last check is always false: that is how the loop ends.", "Point at the list of condition checks.", "The final line says the loop ends.", selector=".fle-steps"),
 ]},
 {"id": "demo-13", "title": "Nested loops draw patterns", "page": "objects/013-nested-loop-pattern-builder/", "minutes": 3, "objective": "Connect rows × columns to the inner iteration count.", "steps": [
   S("The outer loop picks the row; the inner loop builds it.", "Choose Rectangle of * in the pattern list.", "A rectangle and a rows × columns count appear.", selector="#nlp-pat"),
   S("Change the rows and predict the inner count before it updates.", "Change Rows to 6.", "The inner count becomes 6 × columns.", selector="#nlp-rows"),
 ]},
 {"id": "demo-14", "title": "Parameters, arguments and defaults", "page": "objects/014-function-argument-explorer/", "minutes": 3, "objective": "Show which parameter receives each argument.", "steps": [
   S("Write a parameter list and a call; the explorer runs it in the sandbox.", "Click the Default used example.", "country shows \"Canada\" and the reason.", text="Default used"),
   S("Defaults replace undefined but not null.", "Click the undefined vs null example.", "a uses its default, b is null.", text="undefined vs null"),
 ]},
 {"id": "demo-15", "title": "Stepping through a function call", "page": "objects/015-function-return-value-visualizer/", "minutes": 4, "objective": "Show call-stack frames and return values.", "steps": [
   S("Composition runs from the inside out. Let us watch it.", "Click Composition.", "The program with parse, addTip and money loads.", text="Composition"),
   S("Each step shows the next line, the variables and the call stack.", "Click Step several times.", "Frames appear and disappear on the call stack.", text="Step ▶"),
 ]},

 {"id": "demo-16", "title": "Which array methods change the array?", "page": "objects/016-array-operation-explorer/", "minutes": 3, "objective": "Contrast mutating and non-mutating array methods.", "steps": [
   S("splice removes items from the array itself. The explorer shows the array before and after.", "Click the .splice(1, 1) operation.", "The verdict says the original array changed.", text=".splice(1, 1)"),
   S("slice copies part of the array and leaves the original alone.", "Click the .slice(1, 3) operation.", "The verdict says the original is unchanged.", text=".slice(1, 3)"),
 ]},
 {"id": "demo-17", "title": "Watching map call your function", "page": "objects/020-map-transformation-visualizer/", "minutes": 3, "objective": "Show every callback call and the missing-return mistake.", "steps": [
   S("Every call of the callback is recorded with the item, its index and what it returned.", "Click Run.", "A table with one row per item and the new array.", text="Run"),
   S("A block body without return gives undefined for every item.", "Click the Missing return example.", "Every returned value is undefined.", text="Missing return"),
 ]},
 {"id": "demo-18", "title": "Following the reduce accumulator", "page": "objects/022-reduce-accumulator-explorer/", "minutes": 3, "objective": "Show the accumulator passing from call to call.", "steps": [
   S("Each row shows the accumulator coming in and the value passed on to the next call.", "Point at the table of calls.", "Four rows ending with the total.", selector=".grid-table"),
   S("The accumulator can be an object: here it counts words.", "Click the Word count example.", "The result is an object of counts.", text="Word count"),
 ]},
 {"id": "demo-19", "title": "Optional chaining and ?? versus ||", "page": "objects/030-optional-chaining-laboratory/", "minutes": 4, "objective": "Show where a plain chain throws and why ?? keeps 0.", "steps": [
   S("The plain chain throws because address is null. The optional chain stops there and returns undefined.", "Click Compare chains.", "The plain chain shows a TypeError; the optional chain shows undefined.", text="Compare chains"),
   S("With the value 0, || falls back but ?? keeps it.", "Click Compare fallbacks.", "|| gives \"fallback\", ?? gives 0.", text="Compare fallbacks"),
 ]},
 {"id": "demo-20", "title": "How closures keep state", "page": "objects/034-closure-visualizer/", "minutes": 4, "objective": "Show two counters keeping separate counts.", "steps": [
   S("Each call of makeCounter creates its own count variable.", "Click Two counters.", "The counter program loads.", text="Two counters"),
   S("Step through and watch the two counts grow independently.", "Click Step several times.", "likes reaches 3 while views stays at 1.", text="Step ▶"),
 ]},
 {"id": "demo-21", "title": "What the browser builds from HTML", "page": "objects/036-dom-tree-inspector/", "minutes": 3, "objective": "Show elements, text nodes and repaired markup in the DOM tree.", "steps": [
   S("The browser turns HTML into a tree of nodes. Each tag is an element; text is a separate node.", "Click the Card sample.", "The tree shows article, h2, p, span and button.", text="Card"),
   S("Whitespace between tags becomes text nodes too, which is why children and childNodes differ.", "Tick Show whitespace-only text nodes.", "Extra #text nodes appear between the elements.", selector=".dom-tree"),
 ]},
 {"id": "demo-22", "title": "Finding elements with CSS selectors", "page": "objects/037-css-selector-explorer/", "minutes": 3, "objective": "Show which elements a selector matches and what querySelector returns.", "steps": [
   S("querySelectorAll returns every match in document order; querySelector returns the first.", "Click the .item selector.", "Three matches are listed.", text=".item"),
   S("Adding a class narrows the match; an invalid selector throws.", "Click .item.sale, then li[.", "One match, then a SyntaxError message.", text=".item.sale"),
 ]},
 {"id": "demo-23", "title": "An event's trip down and back up", "page": "objects/041-event-propagation-visualizer/", "minutes": 4, "objective": "Show capture, target and bubble phases in order.", "steps": [
   S("Each box has a capture listener and a bubble listener that log their phase.", "Point at the console after the first run.", "Capture lines for outer and middle, the target, then bubble lines outwards.", selector=".console"),
   S("stopPropagation keeps a click inside the element that handled it.", "Click stopPropagation.", "Only \"delete only\" is logged for the button click.", text="stopPropagation"),
 ]},
 {"id": "demo-24", "title": "Data that survives a reload", "page": "objects/047-local-storage-inspector/", "minutes": 3, "objective": "Show localStorage keys, string values and a simulated reload.", "steps": [
   S("The visit counter reads the stored number, adds one and saves it again.", "Point at the storage table.", "visits is stored as the string \"1\".", selector=".lab-extra"),
   S("A reload runs the page again with the stored data, so the count keeps going.", "Click Simulate a page reload twice.", "The console shows visits: 3.", text="Simulate a page reload"),
 ]},
 {"id": "demo-25", "title": "Pagination arithmetic", "page": "objects/052-pagination-explorer/", "minutes": 3, "objective": "Show page counts, slice bounds and clamping.", "steps": [
   S("23 items at 5 per page need Math.ceil(23 / 5) = 5 pages; the last page is partial.", "Click Next until the last page.", "Page 5 shows items 21 to 23.", text="Next"),
   S("A page number that does not exist is clamped to the last page.", "Type 9 in the Page field.", "The message says page 9 was clamped to 5.", selector=".feedback"),
 ]},
 {"id": "demo-26", "title": "Microtasks before timers", "page": "objects/061-event-loop-laboratory/", "minutes": 4, "objective": "Show the order of script, microtasks and timers, and how a busy loop delays a timer.", "steps": [
   S("Synchronous code runs first, then every microtask, then the timer.", "Point at the console for Classic order.", "Lines appear in the order 1 to 5.", selector=".console"),
   S("A long loop blocks the main thread, so even a 0 ms timer waits.", "Click Blocking.", "The timer reports it ran after 100+ ms.", text="Blocking"),
 ]},
 {"id": "demo-27", "title": "Request, response and retry", "page": "objects/069-retry-and-backoff-explorer/", "minutes": 4, "objective": "Show retrying a temporary 503 with backoff and stopping on a 404.", "steps": [
   S("The practice API fails twice with 503, then succeeds. Each wait doubles.", "Point at the console.", "Two waits, then attempt 3: ok.", selector=".console"),
   S("A 404 is permanent, so the client gives up at once instead of retrying.", "Read the last console line.", "attempt 1: giving up with 404.", selector=".console"),
 ]},
 {"id": "demo-28", "title": "Heavy work off the main thread", "page": "objects/078-web-worker-communication-explorer/", "minutes": 4, "objective": "Show a worker round trip and the page staying responsive.", "steps": [
   S("The page sends an array to a worker and gets the squares back as a message.", "Point at the console.", "squares from the worker: [1, 4, 9, 16].", selector=".console"),
   S("While the worker is busy for 300 ms, timers on the page keep ticking.", "Click Main thread stays free.", "The console says the page stayed responsive.", text="Main thread stays free"),
 ]},
 {"id": "demo-29", "title": "Following a request through middleware", "page": "objects/087-middleware-execution-visualizer/", "minutes": 4, "objective": "Show middleware running in and back out, and an error handler wrapping a failing handler.", "steps": [
   S("Each middleware logs on the way in, calls next(), then logs on the way out.", "Point at the console for Onion.", "timer in -> logger in -> auth in -> handler -> auth out -> logger out -> timer out.", selector=".console"),
   S("An error thrown deep inside is caught by the handler that wraps it.", "Click Error handling.", "The console shows 500 caught: database offline.", text="Error handling"),
 ]},
 {"id": "demo-30", "title": "Why placeholders stop SQL injection", "page": "objects/088-database-query-explorer/", "minutes": 4, "objective": "Show a string-built query returning every row and the parameterised query returning none.", "steps": [
   S("The attacker's text closes the quote and adds OR '1'='1', which is true for every row.", "Click Injection.", "string-built: 2 rows.", text="Injection"),
   S("With a ? placeholder the same text is only a value to compare, so nothing matches.", "Point at the second console line.", "parameterised: 0 rows.", selector=".console"),
 ]},
 {"id": "demo-31", "title": "Pin a bug with a regression test", "page": "objects/093-regression-investigation-studio/", "minutes": 4, "objective": "Show reproducing a bug, a failing test, and the same test passing after the fix.", "steps": [
   S("The bug report: prices over $1,000 come out wrong. Reproduce it first.", "Point at the console for Reproduce.", "$1,299.00 -> 1.", selector=".console"),
   S("The regression test fails with the buggy parser and passes with the fix.", "Click Pin and fix.", "buggy 1 passed, 1 failed; fixed 2 passed, 0 failed.", text="Pin and fix"),
 ]},
 {"id": "demo-32", "title": "Text, not HTML", "page": "objects/095-xss-prevention-explorer/", "minutes": 3, "objective": "Show that innerHTML creates elements from hostile text while textContent does not.", "steps": [
   S("The same string is inserted three ways.", "Point at the console for Sinks.", "a: 0 elements, b: 2, c: 2.", selector=".console"),
   S("Links need URL checks too: javascript: in any case is blocked.", "Click Links.", "Only the https and http links are allowed.", text="Links"),
 ]},
 {"id": "demo-33", "title": "Layers and dependency rules", "page": "objects/098-application-architecture-designer/", "minutes": 4, "objective": "Show a layered design, a dependency that breaks the rules, and a feature traced through the layers.", "steps": [
   S("Each import is checked: layers may only depend on layers below them.", "Point at the console for Layer rules.", "The last import, Booking (domain) -> TimetableView (ui), is marked ✗.", selector=".console"),
   S("Follow one booking from the button to the database and back.", "Click Trace a feature.", "4 of 6 steps run on the server, where rules cannot be bypassed.", text="Trace a feature"),
 ]},
 {"id": "demo-34", "title": "Verifying AI-generated code", "page": "objects/099-ai-generated-code-verification-laboratory/", "minutes": 4, "objective": "Show requirement tests catching a plausible generated bug, and a refactor that changes behaviour.", "steps": [
   S("The suggested sum looks fine, but tests written from the requirement fail for every non-empty list.", "Point at the console for Requirement tests.", "Only the empty list passes.", selector=".console"),
   S("A tidy refactor to a default parameter changes the result for 0 and null.", "Click Refactor check.", "Two lines are marked CHANGED.", text="Refactor check"),
 ]},
 {"id": "demo-35", "title": "Is it ready for production?", "page": "objects/100-production-readiness-assessment/", "minutes": 4, "objective": "Score an application against a readiness checklist and show error budgets.", "steps": [
   S("Each area lists what is still missing; the total decides the grade.", "Point at the console for Readiness score.", "score 68% not ready.", selector=".console"),
   S("Six bad minutes used more than the whole month's error budget.", "Click Service levels.", "error budget used 468 of 300 = 156%.", text="Service levels"),
 ]},
]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "presenter", "demos.json")
json.dump(demos, open(out, "w"), indent=1, ensure_ascii=False)
print(len(demos), "demos")
