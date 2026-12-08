"""Module 26 · Application Design and Planning (Lessons 126–130)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

PLAN_NOTE = "Planning lessons still run code: requirements, stories, architecture rules and schedules are written as data so you can check them automatically, the way professional teams lint their designs and plans."

# ------------------------------------------------------------------ Lesson 126
L126 = {
 "number": 126,
 "openingQuestion": "Most failed software projects were built well; they just built the wrong thing. How do you find out what an application really needs to do before you write it?",
 "objective": "Gather and write requirements: separate problems from solutions, write functional and non-functional requirements that can be tested, set scope with MoSCoW priorities and record assumptions and constraints.",
 "prerequisites": ["lesson-125"], "estimatedMinutes": 45, "skills": ["application-design", "requirements"],
 "starter": {"code": "const requirements = [\n  { id: \"R1\", text: \"A member can book a class up to 7 days ahead\", type: \"functional\", priority: \"must\" },\n  { id: \"R2\", text: \"The schedule page loads in under 2 seconds on 4G\", type: \"non-functional\", priority: \"should\" },\n  { id: \"R3\", text: \"Members can pay with gift cards\", type: \"functional\", priority: \"could\" }\n];\nfor (const r of requirements) console.log(r.id, r.priority.toUpperCase().padEnd(6), r.type.padEnd(14), r.text);\n",
  "note": PLAN_NOTE},
 "beginner": [
  "A **requirement** says what the application must do or how well it must do it, in words the client and the developers both understand.",
  "**Functional** requirements describe behaviour (\"a member can cancel a booking\"). **Non-functional** requirements describe qualities: speed, security, accessibility, availability.",
  "Start from the **problem**, not a solution: \"members miss classes because they forget\" leads to better ideas than \"add push notifications\".",
  "Good requirements are **testable**: \"fast\" is not testable; \"the page shows results within 1 second for 95% of searches\" is."
 ],
 "professional": [
  "Interview real users, watch them work and collect examples. Write down **assumptions** (\"members have a smartphone\") and **constraints** (\"must run on the existing hosting\") so they can be checked.",
  "Prioritise with **MoSCoW** (Must, Should, Could, Won't this time). An explicit Won't list protects the schedule as much as the Must list guides it.",
  "Give each requirement an id and keep it traceable to stories, tests and code, so you can see what a change affects and what is not yet covered.",
  "Ambiguous words (fast, easy, secure, some, etc.) are warnings. Replace them with numbers, examples or a definition both sides agree on."
 ],
 "definitions": [
  {"term": "Requirement", "definition": "A statement of what a system must do or a quality it must have."},
  {"term": "Functional requirement", "definition": "A requirement describing behaviour the system performs."},
  {"term": "Non-functional requirement", "definition": "A requirement describing a quality such as performance, security or accessibility."},
  {"term": "MoSCoW", "definition": "A prioritisation scheme: Must have, Should have, Could have, Won't have this time."},
  {"term": "Scope", "definition": "The agreed boundary of what will and will not be built."}
 ],
 "visual": {"object": "object-098", "title": "Application architecture designer", "caption": "Turn requirements into components and see which part of the design satisfies each one."},
 "examples": [
  EX("ambiguity", "Finding ambiguous requirements", "A simple checker flags words that make a requirement untestable.", """
    const vague = ["fast", "easy", "user-friendly", "secure", "some", "many", "etc", "should be able to", "as needed"];
    const reqs = {
      R1: "The search should be fast and easy to use",
      R2: "Search results appear within 1 second for 95% of queries",
      R3: "Admins can export some reports as needed",
      R4: "Passwords are stored as Argon2 hashes"
    };
    for (const [id, text] of Object.entries(reqs)) {
      const found = vague.filter((w) => new RegExp("\\\\b" + w + "\\\\b", "i").test(text));
      console.log(id, found.length ? "vague: " + found.join(", ") : "testable");
    }
   """, ["R1 vague: fast, easy", "R2 testable", "R3 vague: some, as needed", "R4 testable"], ["Accepting \"fast\" and arguing later about what it meant."], "Rewrite R3 so it names the reports and who can export them.", ["requirements", "testability"], "planning", "requirements review"),
  EX("moscow", "Scope with MoSCoW", "Group requirements by priority and check that the Musts fit the time available.", """
    const reqs = [
      { id: "R1", text: "Book a class", priority: "must", days: 4 },
      { id: "R2", text: "Cancel a booking", priority: "must", days: 2 },
      { id: "R3", text: "Waiting list", priority: "should", days: 3 },
      { id: "R4", text: "Gift cards", priority: "could", days: 5 },
      { id: "R5", text: "Native mobile app", priority: "wont", days: 30 }
    ];
    const order = ["must", "should", "could", "wont"];
    const budget = 10;
    let used = 0;
    for (const p of order) {
      const group = reqs.filter((r) => r.priority === p);
      const days = group.reduce((s, r) => s + r.days, 0);
      const fits = p !== "wont" && used + days <= budget;
      if (fits) used += days;
      console.log(p.toUpperCase().padEnd(6), group.map((r) => r.id).join(", ").padEnd(7), days + " days", p === "wont" ? "(not this release)" : fits ? "scheduled" : "does not fit");
    }
    console.log("scheduled:", used, "of", budget, "days");
   """, ["MUST   R1, R2  6 days scheduled", "SHOULD R3      3 days scheduled", "COULD  R4      5 days does not fit", "WONT   R5      30 days (not this release)", "scheduled: 9 of 10 days"], ["Treating every requirement as a must, so nothing can be cut when time runs short."], "Move R4 to should and see what no longer fits.", ["MoSCoW", "scope"], "planning", "fitness studio"),
  EX("traceability", "Tracing requirements to tests", "Each requirement should be covered by at least one test; the matrix shows gaps.", """
    const requirements = ["R1", "R2", "R3", "R4"];
    const tests = [
      { name: "books a class 7 days ahead", covers: ["R1"] },
      { name: "rejects booking 8 days ahead", covers: ["R1"] },
      { name: "cancels and frees the place", covers: ["R2", "R3"] }
    ];
    for (const r of requirements) {
      const covering = tests.filter((t) => t.covers.includes(r)).map((t) => t.name);
      console.log(r, covering.length ? covering.length + " test(s)" : "NOT COVERED");
    }
   """, ["R1 2 test(s)", "R2 1 test(s)", "R3 1 test(s)", "R4 NOT COVERED"], ["Discovering at release time that a must-have requirement was never tested."], "Add a test for R4 and re-run.", ["traceability", "coverage"], "planning", "quality", difficulty="intermediate"),
  EX("problem-first", "From problem to requirements", "Model a problem statement, users and goals, then derive candidate requirements.", """
    const brief = {
      problem: "Members forget booked classes, so 20% of places are wasted",
      users: ["member", "front desk"],
      goals: [{ metric: "no-show rate", from: 20, to: 10, unit: "%" }],
      constraints: ["existing website", "no budget for SMS"],
      assumptions: ["members check email daily"]
    };
    const candidates = [
      { text: "Email a reminder 24 hours before a booked class", supports: "no-show rate", violates: null },
      { text: "Send SMS reminders", supports: "no-show rate", violates: "no budget for SMS" },
      { text: "Front desk sees no-shows per class", supports: "no-show rate", violates: null }
    ];
    console.log("Goal:", brief.goals.map((g) => `${g.metric} ${g.from}${g.unit} -> ${g.to}${g.unit}`).join("; "));
    for (const c of candidates) console.log(c.violates ? "✗" : "✓", c.text + (c.violates ? " (conflicts with: " + c.violates + ")" : ""));
    console.log("Check assumption:", brief.assumptions[0]);
   """, ["Goal: no-show rate 20% -> 10%", "✓ Email a reminder 24 hours before a booked class", "✗ Send SMS reminders (conflicts with: no budget for SMS)", "✓ Front desk sees no-shows per class", "Check assumption: members check email daily"], ["Starting from a feature idea and never stating the problem or how success is measured."], "Add a goal for front-desk time saved and a requirement that supports it.", ["problem statements", "constraints", "assumptions"], "planning", "fitness studio", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "make-testable", "title": "Make it testable", "objective": "Rewrite a vague requirement so a check can verify it.",
   "starter": """
    const requirement = { id: "R7", text: "The report page should load quickly", maxMs: null };
    const measuredMs = [850, 920, 1100, 780, 990];
    const passes = requirement.maxMs !== null && measuredMs.every((ms) => ms <= requirement.maxMs);
    console.log(requirement.id, passes ? "met" : "cannot verify or not met");
   """,
   "prediction": {"question": "What is printed?", "options": ["R7 met", "R7 cannot verify or not met", "An error", "Nothing"], "answer": 1, "explanation": "\"Quickly\" has no number, so maxMs is null and nothing can be verified."},
   "instructions": ["Predict, then run.", "Change the text to say the page loads within 1200 ms and set maxMs to 1200.", "Press **Run Tests**."],
   "sampleInput": "five measurements", "expectedOutput": "R7 met",
   "hints": ["What number would make \"quickly\" checkable?", "All measurements are under 1200 ms.", "{ id: \"R7\", text: \"The report page loads within 1200 ms\", maxMs: 1200 }"],
   "solution": """
    const requirement = { id: "R7", text: "The report page loads within 1200 ms", maxMs: 1200 };
    const measuredMs = [850, 920, 1100, 780, 990];
    const passes = requirement.maxMs !== null && measuredMs.every((ms) => ms <= requirement.maxMs);
    console.log(requirement.id, passes ? "met" : "cannot verify or not met");
   """,
   "tests": [{"name": "Requirement verified", "kind": "output", "expect": ["R7 met"]}, {"name": "Text has a number", "kind": "value", "expr": "/\\d/.test(requirement.text) && !/quickly/.test(requirement.text)", "expect": True}]},
  {"type": "B", "slug": "classify", "title": "Classify requirements", "objective": "Sort requirements into functional and non-functional by their wording.",
   "starter": """
    // classify(text) returns "non-functional" when the text mentions a quality keyword:
    //   seconds, ms, available, uptime, accessible, WCAG, encrypted, concurrent, per cent or %
    // otherwise "functional". Matching ignores case.
    const reqs = ["A member can cancel a booking", "Pages meet WCAG 2.2 AA", "The API is available 99.9% of the month", "Staff can print the day's class list", "Search responds within 300 ms"];
    for (const r of reqs) console.log(classify(r).padEnd(15), r);
   """,
   "instructions": ["Write `classify(text)`.", "Press **Run Tests**."],
   "sampleInput": "five requirements", "expectedOutput": "functional      A member can cancel a booking\nnon-functional  Pages meet WCAG 2.2 AA\nnon-functional  The API is available 99.9% of the month\nfunctional      Staff can print the day's class list\nnon-functional  Search responds within 300 ms",
   "hints": ["Build one regular expression with alternatives.", "Use the i flag.", "/seconds|\\bms\\b|available|uptime|accessible|wcag|encrypted|concurrent|per cent|%/i"],
   "solution": """
    const QUALITY = /seconds|\\bms\\b|available|uptime|accessible|wcag|encrypted|concurrent|per cent|%/i;
    const classify = (text) => (QUALITY.test(text) ? "non-functional" : "functional");
    const reqs = ["A member can cancel a booking", "Pages meet WCAG 2.2 AA", "The API is available 99.9% of the month", "Staff can print the day's class list", "Search responds within 300 ms"];
    for (const r of reqs) console.log(classify(r).padEnd(15), r);
   """,
   "tests": [{"name": "Classifies", "kind": "output", "expect": ["functional      A member can cancel a booking", "non-functional  Pages meet WCAG 2.2 AA", "non-functional  The API is available 99.9% of the month", "functional      Staff can print the day's class list", "non-functional  Search responds within 300 ms"]},
             {"name": "Encrypted data", "kind": "value", "expr": "classify(\"Backups are ENCRYPTED at rest\")", "expect": "non-functional"}]},
  {"type": "C", "slug": "requirements-review", "title": "A requirements review tool", "objective": "Check a requirements list for missing fields, duplicate ids, vague words and an unrealistic Must list.",
   "starter": """
    // review(reqs, budgetDays) returns an array of findings in this order:
    //   1. for each requirement missing id, text, priority or days: "<id or ?>: missing <field>" (first missing field only)
    //   2. for each duplicate id (second and later occurrences): "<id>: duplicate id"
    //   3. for each text containing fast, easy, simple or user-friendly (any case): "<id>: vague wording"
    //   4. if the total days of "must" requirements exceeds budgetDays: "musts need <n> days, budget is <budgetDays>"
    const reqs = [
      { id: "R1", text: "Book a class", priority: "must", days: 5 },
      { id: "R2", text: "Easy cancellation", priority: "must", days: 4 },
      { id: "R2", text: "Waiting list", priority: "should", days: 3 },
      { id: "R4", text: "Monthly report", priority: "must" },
      { id: "R5", text: "Fast search", priority: "must", days: 3 }
    ];
    for (const f of review(reqs, 10)) console.log(f);
   """,
   "instructions": ["Write `review(reqs, budgetDays)`.", "Requirements without days count as 0 for the budget.", "Press **Run Tests**."],
   "sampleInput": "five requirements", "expectedOutput": "R4: missing days\nR2: duplicate id\nR2: vague wording\nR5: vague wording\nmusts need 12 days, budget is 10",
   "hints": ["for (const f of [\"id\", \"text\", \"priority\", \"days\"]) if (r[f] === undefined) { ...; break; }", "Track seen ids in a Set.", "/\\b(fast|easy|simple|user-friendly)\\b/i"],
   "solution": """
    function review(reqs, budgetDays) {
      const out = [];
      for (const r of reqs) for (const f of ["id", "text", "priority", "days"]) if (r[f] === undefined) { out.push((r.id || "?") + ": missing " + f); break; }
      const seen = new Set();
      for (const r of reqs) { if (seen.has(r.id)) out.push(r.id + ": duplicate id"); seen.add(r.id); }
      for (const r of reqs) if (/\\b(fast|easy|simple|user-friendly)\\b/i.test(r.text || "")) out.push(r.id + ": vague wording");
      const musts = reqs.filter((r) => r.priority === "must").reduce((s, r) => s + (r.days || 0), 0);
      if (musts > budgetDays) out.push("musts need " + musts + " days, budget is " + budgetDays);
      return out;
    }
    const reqs = [
      { id: "R1", text: "Book a class", priority: "must", days: 5 },
      { id: "R2", text: "Easy cancellation", priority: "must", days: 4 },
      { id: "R2", text: "Waiting list", priority: "should", days: 3 },
      { id: "R4", text: "Monthly report", priority: "must" },
      { id: "R5", text: "Fast search", priority: "must", days: 3 }
    ];
    for (const f of review(reqs, 10)) console.log(f);
   """,
   "tests": [{"name": "Finds every issue", "kind": "output", "expect": ["R4: missing days", "R2: duplicate id", "R2: vague wording", "R5: vague wording", "musts need 12 days, budget is 10"]},
             {"name": "Clean list", "kind": "value", "expr": "review([{ id: \"A\", text: \"Export CSV\", priority: \"must\", days: 2 }], 5).length", "expect": 0}]}
 ],
 "prediction": {"code": "const reqs = [{ p: \"must\" }, { p: \"must\" }, { p: \"could\" }, { p: \"wont\" }];\nconst counts = reqs.reduce((c, r) => ({ ...c, [r.p]: (c[r.p] || 0) + 1 }), {});\nconsole.log(counts.must, counts.should ?? 0, counts.wont);\n", "question": "What is printed?", "options": ["2 0 1", "2 undefined 1", "1 0 1", "2 1 1"], "answer": 0, "explanation": "There are two musts, no shoulds (so ?? gives 0) and one won't."},
 "debugging": "debug-126",
 "scenario": {"title": "A booking system for a fitness studio", "text": "A studio owner asks for \"an app like the big gyms have\". After two interviews and a morning at the front desk, the team writes 14 requirements, marks 6 as Must, and agrees that payments stay in the existing till for this release. The first version ships in five weeks.", "code": "const must = 6, total = 14;\nconsole.log(must + \" of \" + total + \" requirements are must-haves\");\n"},
 "quiz": [
  Q("q-126-1", "Concept", "Which is a non-functional requirement?", ["A user can reset their password", "Pages load in under 2 seconds on 4G", "Admins can delete posts", "Users can upload photos"], 1, ["Behaviour.", "Correct: a quality.", "Behaviour.", "Behaviour."]),
  Q("q-126-2", "Concept", "What does the W in MoSCoW mean?", ["Wanted", "Won't have this time", "Would be nice", "Weekly"], 1, ["No.", "Correct.", "That is Could.", "No."]),
  Q("q-126-3", "Concept", "Which requirement is testable?", ["The app is user-friendly", "Checkout takes at most 3 steps", "Search is fast", "The design is modern"], 1, ["Vague.", "Correct.", "Vague.", "Vague."]),
  Q("q-126-4", "Identify the bug", "A team built every requested feature but users still miss classes. What went wrong?", ["Bad code", "They started from solutions, not the problem", "Too many tests", "Wrong framework"], 1, ["Not necessarily.", "Correct.", "No.", "No."]),
  Q("q-126-5", "Concept", "Why record assumptions?", ["To fill documents", "So they can be checked before the design depends on them", "Clients require it", "To estimate cost"], 1, ["No.", "Correct.", "No.", "Partly, but no."]),
  Q("q-126-6", "Compare two solutions", "Everything is a Must, or a clear Must list with an explicit Won't list?", ["Everything Must", "Clear Must and Won't lists", "No priorities", "Only Coulds"], 1, ["Nothing can be cut.", "Correct.", "No.", "No."])
 ],
 "summary": ["Start from the problem and the people.", "Write functional and non-functional requirements that can be tested.", "Prioritise with MoSCoW and name what is out of scope.", "Record assumptions and constraints; trace requirements to tests."],
 "relatedProject": "project-51", "next": "lesson-127",
 "prompts": PR("software requirements", "Explain functional and non-functional requirements using planning a wedding venue as the analogy.", "Give me five requirements and ask which are vague and how to fix them.", "My client keeps saying the app is not what they wanted.", "Give me three small product briefs to turn into prioritised requirements.", "Review my requirements list for vague wording, missing priorities and untestable items.")
}
D126 = {"id": "debug-126", "slug": "priority-typo", "lesson": "lesson-126", "level": 6, "category": "Planning", "title": "A must-have is missing from the plan", "env": "worker",
 "problem": "The release plan should list every Must requirement, but R3 is missing even though the client marked it as a must.",
 "reproduce": ["Press **Run Code**.", "Print each requirement's priority exactly.", "Compare it with the filter."],
 "expected": "release plan: R1, R3, R4", "actual": "release plan: R1, R4",
 "broken": """
  const reqs = [{ id: "R1", priority: "must" }, { id: "R2", priority: "could" }, { id: "R3", priority: "Must " }, { id: "R4", priority: "must" }];
  const plan = reqs.filter((r) => r.priority === "must").map((r) => r.id);
  console.log("release plan: " + plan.join(", "));
 """,
 "fixed": """
  const reqs = [{ id: "R1", priority: "must" }, { id: "R2", priority: "could" }, { id: "R3", priority: "Must " }, { id: "R4", priority: "must" }];
  const plan = reqs.filter((r) => r.priority.trim().toLowerCase() === "must").map((r) => r.id);
  console.log("release plan: " + plan.join(", "));
 """,
 "hints": ["Print JSON.stringify(r.priority) for R3.", "It has a capital letter and a trailing space.", "Normalise with trim().toLowerCase() (and validate priorities when they are entered)."],
 "tests": [{"name": "All musts scheduled", "kind": "output", "expect": ["release plan: R1, R3, R4"]}],
 "rootCause": "R3's priority was typed as \"Must \" (capital letter, trailing space), so the strict comparison with \"must\" excluded it.",
 "prevention": ["Validate priorities against an allowed list when requirements are recorded.", "Normalise text before comparing.", "Count requirements per priority and compare with the client's list."]}

# ------------------------------------------------------------------ Lesson 127
L127 = {
 "number": 127,
 "openingQuestion": "\"Done\" means different things to a client, a developer and a tester. How do you agree in advance exactly when a feature is finished?",
 "objective": "Write user stories with clear value, split them into small slices, and express acceptance criteria as Given/When/Then scenarios that become automated tests.",
 "prerequisites": ["lesson-126"], "estimatedMinutes": 45, "skills": ["application-design", "acceptance-criteria"],
 "starter": {"code": "const story = { as: \"member\", want: \"to join a waiting list for a full class\", soThat: \"I get a place if someone cancels\" };\nconsole.log(`As a ${story.as}, I want ${story.want}, so that ${story.soThat}.`);\nconst criteria = [\n  \"Given a full class, when I tap Join waiting list, then I see my position\",\n  \"Given I am first on the list, when a member cancels, then I am booked and emailed\"\n];\ncriteria.forEach((c, i) => console.log(i + 1 + \".\", c));\n",
  "note": PLAN_NOTE},
 "beginner": [
  "A **user story** describes a feature from the user's point of view: *As a* (who), *I want* (what), *so that* (why). The why keeps the team focused on value.",
  "**Acceptance criteria** are the conditions that must be true for the story to be accepted. They are agreed before work starts.",
  "**Given / When / Then** is a clear format: *Given* a starting situation, *When* something happens, *Then* this is the result. Each scenario can become a test.",
  "Include the unhappy paths: what happens with invalid input, no permission or no network."
 ],
 "professional": [
  "Check stories with **INVEST**: Independent, Negotiable, Valuable, Estimable, Small, Testable. A story that fails one of these usually needs splitting or rewriting.",
  "Split large stories by workflow step, business rule, data variation or happy/unhappy path, not by technical layer (\"build the database\" is not a story).",
  "Write scenarios with concrete examples (names, dates, amounts). Examples expose disagreements that abstract rules hide.",
  "Keep a team-wide **Definition of Done** (code reviewed, tests passing, accessible, documented, deployed to staging) separate from each story's acceptance criteria."
 ],
 "definitions": [
  {"term": "User story", "definition": "A short description of a feature as a user's need: As a ..., I want ..., so that ...."},
  {"term": "Acceptance criteria", "definition": "Agreed conditions that a story must meet to be accepted."},
  {"term": "Given/When/Then", "definition": "A scenario format: starting context, action, expected outcome."},
  {"term": "INVEST", "definition": "A checklist for good stories: Independent, Negotiable, Valuable, Estimable, Small, Testable."},
  {"term": "Definition of Done", "definition": "The team's shared checklist that every finished story must satisfy."}
 ],
 "visual": {"object": "object-098", "title": "Application architecture designer", "caption": "Follow a story's scenarios to the components and tests that implement them."},
 "examples": [
  EX("story-format", "Checking story format", "Parse stories and flag ones missing the who, what or why.", """
    const stories = [
      "As a member, I want to cancel a booking, so that someone else can take my place.",
      "As an admin, I want a CSV export.",
      "Build the bookings table"
    ];
    const re = /^As an? (.+?), I want (.+?)(?:, so that (.+?))?\\.?$/i;
    for (const s of stories) {
      const m = s.match(re);
      if (!m) console.log("✗ not a user story:", s);
      else console.log(m[3] ? "✓" : "! missing why:", "who=" + m[1], "| what=" + m[2] + (m[3] ? " | why=" + m[3] : ""));
    }
   """, ["✓ who=member | what=to cancel a booking | why=someone else can take my place", "! missing why: who=admin | what=a CSV export", "✗ not a user story: Build the bookings table"], ["Writing technical tasks as stories, which hides the user value."], "Rewrite the admin story with a reason.", ["user stories", "regular expressions"], "planning", "booking system"),
  EX("gherkin", "Parsing Given/When/Then", "Turn scenario text into structured steps that a test runner could execute.", """
    const text = `Scenario: Join a full class's waiting list
      Given the class "Yoga 7am" has 0 places left
      And I am signed in as "Ada"
      When I join the waiting list
      Then I see "You are number 1 on the waiting list"`;
    const steps = [];
    let current = null;
    for (const raw of text.split("\\n").slice(1)) {
      const line = raw.trim();
      const [word, ...rest] = line.split(" ");
      if (["Given", "When", "Then"].includes(word)) current = word;
      steps.push({ kind: current, text: rest.join(" ") });
    }
    for (const s of steps) console.log(s.kind.padEnd(5), s.text);
   """, ["Given the class \"Yoga 7am\" has 0 places left", "Given I am signed in as \"Ada\"", "When  I join the waiting list", "Then  I see \"You are number 1 on the waiting list\""], ["Writing scenarios in terms of buttons and database rows instead of behaviour."], "Add support for But steps.", ["Gherkin", "BDD"], "planning", "booking system", difficulty="intermediate"),
  EX("criteria-as-tests", "Acceptance criteria as tests", "Each scenario becomes a test of the real logic, with concrete examples.", """
    const { assert } = academy;
    function joinWaitingList(cls, member) {
      if (cls.booked.includes(member)) return "You are already booked";
      if (cls.booked.length < cls.capacity) return "Places are still available: book instead";
      if (!cls.waiting.includes(member)) cls.waiting.push(member);
      return "You are number " + (cls.waiting.indexOf(member) + 1) + " on the waiting list";
    }
    const full = () => ({ capacity: 2, booked: ["Sam", "Lee"], waiting: [] });
    const t = academy.tests();
    t.test("Given a full class, when Ada joins, then she is number 1", () => assert.equal(joinWaitingList(full(), "Ada"), "You are number 1 on the waiting list"));
    t.test("Given Ada is waiting, when she joins again, then her position is unchanged", () => { const c = full(); joinWaitingList(c, "Ada"); assert.equal(joinWaitingList(c, "Ada"), "You are number 1 on the waiting list"); });
    t.test("Given free places, when Ada joins, then she is told to book", () => assert.equal(joinWaitingList({ capacity: 3, booked: ["Sam"], waiting: [] }, "Ada"), "Places are still available: book instead"));
    t.run();
   """, ["✓ Given a full class, when Ada joins, then she is number 1", "✓ Given Ada is waiting, when she joins again, then her position is unchanged", "✓ Given free places, when Ada joins, then she is told to book", "3 passed, 0 failed"], ["Writing acceptance criteria that nobody turns into tests, so they drift from the code."], "Add a scenario for a member who is already booked.", ["acceptance tests", "examples"], "planning", "booking system", difficulty="intermediate"),
  EX("invest", "Checking stories with INVEST", "Score stories against simple signals for size, value and testability.", """
    const stories = [
      { id: "S1", text: "As a member, I want to cancel a booking, so that I am not charged", points: 3, criteria: 3, dependsOn: [] },
      { id: "S2", text: "As a member, I want the whole member area", points: 40, criteria: 0, dependsOn: [] },
      { id: "S3", text: "As an admin, I want reports, so that I can see attendance", points: 5, criteria: 2, dependsOn: ["S9"] }
    ];
    for (const s of stories) {
      const problems = [];
      if (!/so that/.test(s.text)) problems.push("Valuable: no why");
      if (s.points > 13) problems.push("Small: split it");
      if (s.criteria === 0) problems.push("Testable: no acceptance criteria");
      if (s.dependsOn.length) problems.push("Independent: depends on " + s.dependsOn.join(", "));
      console.log(s.id, problems.length ? problems.join("; ") : "ready");
    }
   """, ["S1 ready", "S2 Valuable: no why; Small: split it; Testable: no acceptance criteria", "S3 Independent: depends on S9"], ["Starting a huge story that is still half-finished at the end of the sprint."], "Split S2 into three smaller stories with reasons.", ["INVEST", "story splitting"], "planning", "backlog", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "unhappy-path", "title": "Add the unhappy path", "objective": "Add an acceptance test for invalid input and make the code satisfy it.",
   "starter": """
    const { assert } = academy;
    function bookClass(cls, daysAhead) {
      cls.booked++;
      return "Booked";
    }
    const t = academy.tests();
    t.test("Given a class 3 days ahead, when I book, then it is booked", () => assert.equal(bookClass({ booked: 0 }, 3), "Booked"));
    t.test("Given a class 8 days ahead, when I book, then I am told the limit", () => assert.equal(bookClass({ booked: 0 }, 8), "You can book up to 7 days ahead"));
    t.run();
   """,
   "prediction": {"question": "How many tests pass?", "options": ["2", "1", "0", "An error"], "answer": 1, "explanation": "The second scenario is not implemented: everything is booked."},
   "instructions": ["Predict, then run.", "Change bookClass so more than 7 days ahead returns the message and does not book.", "Press **Run Tests**."],
   "sampleInput": "3 and 8 days ahead", "expectedOutput": "✓ Given a class 3 days ahead, when I book, then it is booked\n✓ Given a class 8 days ahead, when I book, then I am told the limit\n2 passed, 0 failed",
   "hints": ["Which scenario fails?", "Check daysAhead before changing anything.", "if (daysAhead > 7) return \"You can book up to 7 days ahead\";"],
   "solution": """
    const { assert } = academy;
    function bookClass(cls, daysAhead) {
      if (daysAhead > 7) return "You can book up to 7 days ahead";
      cls.booked++;
      return "Booked";
    }
    const t = academy.tests();
    t.test("Given a class 3 days ahead, when I book, then it is booked", () => assert.equal(bookClass({ booked: 0 }, 3), "Booked"));
    t.test("Given a class 8 days ahead, when I book, then I am told the limit", () => assert.equal(bookClass({ booked: 0 }, 8), "You can book up to 7 days ahead"));
    t.run();
   """,
   "tests": [{"name": "Both scenarios pass", "kind": "output", "expect": ["✓ Given a class 3 days ahead, when I book, then it is booked", "✓ Given a class 8 days ahead, when I book, then I am told the limit", "2 passed, 0 failed"]}, {"name": "Exactly 7 days is allowed", "kind": "value", "expr": "bookClass({ booked: 0 }, 7)", "expect": "Booked"}, {"name": "Rejected booking does not count", "kind": "value", "expr": "(() => { const c = { booked: 0 }; bookClass(c, 9); return c.booked; })()", "expect": 0}]},
  {"type": "B", "slug": "story-parser", "title": "Parse user stories", "objective": "Turn story text into objects and report missing parts.",
   "starter": """
    // parseStory(text) returns { who, what, why } or null when the text is not "As a/an ..., I want ..." form.
    //   why is null when there is no ", so that ..." part. A trailing full stop is removed.
    console.log(JSON.stringify(parseStory("As a member, I want to rate a class, so that instructors get feedback.")));
    console.log(JSON.stringify(parseStory("As an owner, I want a weekly summary")));
    console.log(JSON.stringify(parseStory("Add a ratings table")));
   """,
   "instructions": ["Write `parseStory(text)` with one regular expression.", "Press **Run Tests**."],
   "sampleInput": "three lines", "expectedOutput": "{\"who\":\"member\",\"what\":\"to rate a class\",\"why\":\"instructors get feedback\"}\n{\"who\":\"owner\",\"what\":\"a weekly summary\",\"why\":null}\nnull",
   "hints": ["/^As an? (.+?), I want (.+?)(?:, so that (.+?))?\\.?$/i", "m[3] ?? null for the why.", "Return null when match fails."],
   "solution": """
    function parseStory(text) {
      const m = text.trim().match(/^As an? (.+?), I want (.+?)(?:, so that (.+?))?\\.?$/i);
      return m ? { who: m[1], what: m[2], why: m[3] ?? null } : null;
    }
    console.log(JSON.stringify(parseStory("As a member, I want to rate a class, so that instructors get feedback.")));
    console.log(JSON.stringify(parseStory("As an owner, I want a weekly summary")));
    console.log(JSON.stringify(parseStory("Add a ratings table")));
   """,
   "tests": [{"name": "Parses stories", "kind": "output", "expect": ["{\"who\":\"member\",\"what\":\"to rate a class\",\"why\":\"instructors get feedback\"}", "{\"who\":\"owner\",\"what\":\"a weekly summary\",\"why\":null}", "null"]},
             {"name": "Ignores case of As", "kind": "value", "expr": "parseStory(\"as a guest, I want to browse\").who", "expect": "guest"}]},
  {"type": "C", "slug": "scenario-runner", "title": "A tiny scenario runner", "objective": "Run Given/When/Then text against step definitions, like Cucumber.",
   "starter": """
    // runScenario(text, steps) runs each line "Given|When|Then|And <text>" by finding the first step definition
    // whose regex matches the text, calling its fn with the captured groups and a shared world object.
    // It returns an array of lines: "✓ <line>" for passing steps, "✗ <line> -> <error message>" for a failing step
    // (and stops), or "? <line> (no step definition)" (and stops).
    const steps = [
      { re: /^a cart with (\\d+) items? costing (\\d+)$/, fn: (w, n, cost) => { w.cart = { items: Number(n), total: Number(cost) }; } },
      { re: /^I apply the code "(\\w+)"$/, fn: (w, code) => { if (code === "SAVE10") w.cart.total -= 10; else throw new Error("Unknown code " + code); } },
      { re: /^the total is (\\d+)$/, fn: (w, t) => academy.assert.equal(w.cart.total, Number(t)) }
    ];
    const text = "Given a cart with 2 items costing 50\\nWhen I apply the code \\"SAVE10\\"\\nThen the total is 40\\nAnd the total is 45";
    for (const line of runScenario(text, steps)) console.log(line);
   """,
   "instructions": ["Write `runScenario(text, steps)`.", "Strip the first word (Given/When/Then/And) before matching.", "Press **Run Tests**."],
   "sampleInput": "four steps, the last fails", "expectedOutput": "✓ Given a cart with 2 items costing 50\n✓ When I apply the code \"SAVE10\"\n✓ Then the total is 40\n✗ And the total is 45 -> Expected 40 to equal 45",
   "hints": ["const world = {};", "const body = line.replace(/^(Given|When|Then|And)\\s+/, \"\");", "const m = body.match(step.re); step.fn(world, ...m.slice(1));"],
   "solution": """
    function runScenario(text, steps) {
      const world = {}, out = [];
      for (const raw of text.split("\\n")) {
        const line = raw.trim();
        if (!line) continue;
        const body = line.replace(/^(Given|When|Then|And)\\s+/, "");
        const step = steps.find((s) => s.re.test(body));
        if (!step) { out.push("? " + line + " (no step definition)"); break; }
        try { step.fn(world, ...body.match(step.re).slice(1)); out.push("✓ " + line); }
        catch (e) { out.push("✗ " + line + " -> " + e.message); break; }
      }
      return out;
    }
    const steps = [
      { re: /^a cart with (\\d+) items? costing (\\d+)$/, fn: (w, n, cost) => { w.cart = { items: Number(n), total: Number(cost) }; } },
      { re: /^I apply the code "(\\w+)"$/, fn: (w, code) => { if (code === "SAVE10") w.cart.total -= 10; else throw new Error("Unknown code " + code); } },
      { re: /^the total is (\\d+)$/, fn: (w, t) => academy.assert.equal(w.cart.total, Number(t)) }
    ];
    const text = "Given a cart with 2 items costing 50\\nWhen I apply the code \\"SAVE10\\"\\nThen the total is 40\\nAnd the total is 45";
    for (const line of runScenario(text, steps)) console.log(line);
   """,
   "tests": [{"name": "Runs the scenario", "kind": "output", "expect": ["✓ Given a cart with 2 items costing 50", "✓ When I apply the code \"SAVE10\"", "✓ Then the total is 40", "✗ And the total is 45 -> Expected 40 to equal 45"]},
             {"name": "Missing step definition", "kind": "value", "expr": "runScenario(\"Given nothing matches\", []).join()", "expect": "? Given nothing matches (no step definition)"},
             {"name": "Stops after a failure", "kind": "value", "expr": "runScenario(\"Given a cart with 1 item costing 5\\nWhen I apply the code \\\"BAD\\\"\\nThen the total is 5\", steps).length", "expect": 2}]}
 ],
 "prediction": {"code": "const scenario = \"Given a full class\\nWhen I join\\nThen I am number 1\\nAnd I get an email\";\nconst kinds = scenario.split(\"\\n\").map((l) => l.split(\" \")[0]);\nconsole.log(kinds.filter((k) => k === \"Then\" || k === \"And\").length);\n", "question": "What is printed?", "options": ["1", "2", "3", "4"], "answer": 1, "explanation": "Then and And are the two outcome lines."},
 "debugging": "debug-127",
 "scenario": {"title": "Agreeing what done means", "text": "Before building the waiting list, the studio owner, a developer and a tester spend twenty minutes writing five scenarios with real class names and times. Two disagreements surface (what happens when the class is cancelled, and whether a waiting member is charged) and are settled before any code is written.", "code": "const scenarios = 5, disagreementsFound = 2;\nconsole.log(disagreementsFound + \" questions answered before coding, from \" + scenarios + \" scenarios\");\n"},
 "quiz": [
  Q("q-127-1", "Concept", "What does the \"so that\" part of a story capture?", ["The user role", "The value or reason", "The UI design", "The test"], 1, ["That is As a.", "Correct.", "No.", "No."]),
  Q("q-127-2", "Concept", "In Given/When/Then, what does When describe?", ["The starting state", "The action or event", "The expected result", "The user"], 1, ["Given.", "Correct.", "Then.", "No."]),
  Q("q-127-3", "Concept", "Which is a good way to split a large story?", ["Database, then API, then UI", "By workflow step or business rule", "By developer", "By file"], 1, ["Technical layers deliver no value alone.", "Correct.", "No.", "No."]),
  Q("q-127-4", "Identify the bug", "A story was accepted, then users found it fails for empty carts. What was missing?", ["Code review", "An acceptance scenario for the unhappy path", "More developers", "A database"], 1, ["Not the root cause.", "Correct.", "No.", "No."]),
  Q("q-127-5", "Concept", "What is the Definition of Done?", ["One story's criteria", "The team's checklist every story must meet", "The release date", "The backlog"], 1, ["That is acceptance criteria.", "Correct.", "No.", "No."]),
  Q("q-127-6", "Compare two solutions", "Abstract rules (\"discounts apply correctly\") or concrete examples (\"SAVE10 on $50 gives $40\")?", ["Abstract rules", "Concrete examples", "Neither", "Only UI mockups"], 1, ["Hides disagreements.", "Correct.", "No.", "Not enough."])
 ],
 "summary": ["Stories capture who, what and why.", "Acceptance criteria define done before work starts.", "Given/When/Then scenarios become tests.", "Keep stories small and valuable; include unhappy paths."],
 "relatedProject": "project-55", "next": "lesson-128",
 "prompts": PR("user stories and acceptance criteria", "Explain user stories and Given/When/Then using ordering food at a restaurant as the analogy.", "Give me five user stories and ask which fail INVEST and why.", "My team argues about whether features are finished.", "Give me three features to write as stories with Given/When/Then scenarios.", "Review my stories and acceptance criteria for missing value, vague outcomes and missing unhappy paths.")
}
D127 = {"id": "debug-127", "slug": "and-step", "lesson": "lesson-127", "level": 6, "category": "Planning", "title": "And steps are treated as Given", "env": "worker",
 "problem": "A scenario's And line after Then should be another outcome check, but the parser labels it as Given.",
 "reproduce": ["Press **Run Code**.", "Look at the kind assigned to the And line.", "Follow how the parser handles And."],
 "expected": "Given: a full class\nWhen: I join\nThen: I am number 1\nThen: I get an email", "actual": "… Given: I get an email",
 "broken": """
  const lines = ["Given a full class", "When I join", "Then I am number 1", "And I get an email"];
  for (const line of lines) {
    const [word, ...rest] = line.split(" ");
    const kind = word === "And" ? "Given" : word;
    console.log(kind + ": " + rest.join(" "));
  }
 """,
 "fixed": """
  const lines = ["Given a full class", "When I join", "Then I am number 1", "And I get an email"];
  let previous = "Given";
  for (const line of lines) {
    const [word, ...rest] = line.split(" ");
    const kind = word === "And" ? previous : word;
    previous = kind;
    console.log(kind + ": " + rest.join(" "));
  }
 """,
 "hints": ["What should And inherit?", "And continues the previous step's kind.", "Remember the last kind in a variable."],
 "tests": [{"name": "And inherits the previous kind", "kind": "output", "expect": ["Given: a full class", "When: I join", "Then: I am number 1", "Then: I get an email"]}],
 "rootCause": "And was always mapped to Given instead of continuing the kind of the step before it.",
 "prevention": ["Test parsers with And after each kind of step.", "Keep a variable for the current step kind.", "Prefer an established library (Cucumber) for real projects."]}

# ------------------------------------------------------------------ Lesson 128
L128 = {
 "number": 128,
 "openingQuestion": "Before the first file is created, you decide how the parts of an application will fit together. Which decisions are expensive to change later, and how do you make them deliberately?",
 "objective": "Design an application architecture: layers and components, data flow, dependency direction, client and server responsibilities, and recording decisions in architecture decision records.",
 "prerequisites": ["lesson-127", "lesson-094"], "estimatedMinutes": 50, "skills": ["application-design", "architecture"],
 "starter": {"code": "const layers = [\"ui\", \"application\", \"domain\", \"data\"];\nconst allowed = (from, to) => layers.indexOf(to) > layers.indexOf(from);\nconsole.log(\"ui -> domain:\", allowed(\"ui\", \"domain\"));\nconsole.log(\"domain -> ui:\", allowed(\"domain\", \"ui\"));\n",
  "note": PLAN_NOTE},
 "beginner": [
  "**Architecture** is the high-level structure of an application: its main parts, what each is responsible for and how they talk to each other.",
  "A common structure is **layers**: user interface, application logic (use cases), domain (business rules) and data access. Each layer only uses the layers below it.",
  "Draw the **data flow**: where data enters (forms, APIs), where it is checked, where it is stored and where it is shown. Many bugs live where data crosses a boundary.",
  "Decide what runs in the **browser** (display, quick feedback) and what runs on the **server** (rules that must be trusted, secrets, shared data)."
 ],
 "professional": [
  "Point dependencies inward: business rules should not import UI or database code. Then they can be tested alone and the outer parts can change.",
  "Choose the simplest architecture that meets the requirements: a well-structured single application (a modular monolith) beats premature microservices for most teams.",
  "Record significant decisions as **Architecture Decision Records** (ADRs): context, decision, alternatives considered and consequences. Future you will want to know why.",
  "Use the non-functional requirements to drive decisions: expected load, offline needs, privacy rules and team skills matter more than fashion."
 ],
 "definitions": [
  {"term": "Architecture", "definition": "The main components of a system, their responsibilities and how they interact."},
  {"term": "Layered architecture", "definition": "Organising code into layers where each depends only on layers beneath it."},
  {"term": "Dependency direction", "definition": "Which module imports which; stable business rules should not depend on volatile details."},
  {"term": "ADR", "definition": "Architecture Decision Record: a short document capturing a decision, its context and consequences."},
  {"term": "Modular monolith", "definition": "A single deployable application organised into well-separated modules."}
 ],
 "visual": {"object": "object-098", "title": "Application architecture designer", "caption": "Arrange components into layers and see which dependencies break the rules."},
 "examples": [
  EX("layer-check", "Checking dependency direction", "Imports are checked against the layer each module belongs to.", """
    const layerOf = { "ui/BookingPage": "ui", "app/bookClass": "application", "domain/Booking": "domain", "data/bookingRepo": "data" };
    const order = ["ui", "application", "domain", "data"];
    const imports = [
      ["ui/BookingPage", "app/bookClass"],
      ["app/bookClass", "domain/Booking"],
      ["app/bookClass", "data/bookingRepo"],
      ["domain/Booking", "ui/BookingPage"],
      ["data/bookingRepo", "domain/Booking"]
    ];
    for (const [from, to] of imports) {
      const ok = order.indexOf(layerOf[to]) > order.indexOf(layerOf[from]) || (layerOf[from] === "data" && layerOf[to] === "domain");
      console.log(ok ? "ok  " : "BAD ", from, "->", to);
    }
   """, ["ok   ui/BookingPage -> app/bookClass", "ok   app/bookClass -> domain/Booking", "ok   app/bookClass -> data/bookingRepo", "BAD  domain/Booking -> ui/BookingPage", "ok   data/bookingRepo -> domain/Booking"], ["Business rules importing UI code, so they cannot be tested or reused without the page."], "Add a rule that ui must never import data directly.", ["layers", "dependency rules"], "architecture", "booking system"),
  EX("responsibilities", "Client or server?", "Decide where each responsibility belongs using simple rules.", """
    const tasks = [
      { name: "show available classes", trusted: false, secret: false, shared: true },
      { name: "check the booking limit", trusted: true, secret: false, shared: true },
      { name: "charge a card", trusted: true, secret: true, shared: false },
      { name: "highlight the selected day", trusted: false, secret: false, shared: false },
      { name: "validate the email format for quick feedback", trusted: false, secret: false, shared: false }
    ];
    for (const t of tasks) {
      const where = t.secret || t.trusted ? "server" : t.shared ? "server API + client display" : "client";
      console.log(where.padEnd(27), t.name);
    }
   """, ["server API + client display show available classes", "server                      check the booking limit", "server                      charge a card", "client                      highlight the selected day", "client                      validate the email format for quick feedback"], ["Enforcing business rules only in the browser, where users can bypass them."], "Add \"validate the email format before saving\" and decide where it goes.", ["client vs server", "trust boundaries"], "architecture", "web app", difficulty="intermediate"),
  EX("adr", "An architecture decision record", "A structured ADR, checked for the parts a reader needs.", """
    const adr = {
      id: "ADR-003",
      title: "Use SQLite for the first release",
      status: "accepted",
      context: "One server, under 50 concurrent users, team knows SQL, backups must be simple.",
      decision: "Store data in a single SQLite file with nightly copies to object storage.",
      alternatives: ["PostgreSQL (more operations work now)", "JSON files (no constraints or queries)"],
      consequences: ["Simple deployment", "Must migrate if we need several servers"]
    };
    const required = ["id", "title", "status", "context", "decision", "alternatives", "consequences"];
    const missing = required.filter((k) => !adr[k] || (Array.isArray(adr[k]) && !adr[k].length));
    console.log(adr.id + ": " + adr.title + " [" + adr.status + "]");
    console.log("alternatives considered:", adr.alternatives.length, "| consequences:", adr.consequences.length);
    console.log(missing.length ? "missing: " + missing : "complete");
   """, ["ADR-003: Use SQLite for the first release [accepted]", "alternatives considered: 2 | consequences: 2", "complete"], ["Making big decisions in a chat thread that nobody can find six months later."], "Write ADR-004 choosing between server-rendered pages and a single-page app.", ["ADR", "decisions"], "architecture", "documentation", difficulty="intermediate"),
  EX("data-flow", "Tracing a data flow", "Follow one booking from the form to the database and back, listing every boundary check.", """
    const flow = [
      { step: "form", layer: "ui", checks: ["required fields", "date format"] },
      { step: "POST /bookings", layer: "api", checks: ["signed in", "schema"] },
      { step: "bookClass()", layer: "application", checks: ["7-day limit", "class not full"] },
      { step: "bookingRepo.save()", layer: "data", checks: ["UNIQUE(member, class)"] },
      { step: "201 response", layer: "api", checks: [] },
      { step: "confirmation", layer: "ui", checks: [] }
    ];
    flow.forEach((f, i) => console.log(String(i + 1) + ".", f.step.padEnd(19), f.layer.padEnd(12), f.checks.join(", ") || "-"));
    const serverChecks = flow.filter((f) => f.layer !== "ui").flatMap((f) => f.checks);
    console.log("checks the server enforces:", serverChecks.length);
   """, ["1. form                ui           required fields, date format", "2. POST /bookings      api          signed in, schema", "3. bookClass()         application  7-day limit, class not full", "4. bookingRepo.save()  data         UNIQUE(member, class)", "5. 201 response        api          -", "6. confirmation        ui           -", "checks the server enforces: 5"], ["Assuming the form's checks protect the database."], "Add a step that sends a confirmation email and decide which layer owns it.", ["data flow", "boundaries"], "architecture", "booking system", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "move-rule", "title": "Move the rule out of the UI", "objective": "Move a business rule from a UI handler into a domain function that can be tested alone.",
   "starter": """
    // The booking limit lives inside the click handler, so it cannot be tested without a page.
    function onBookClick(event, ui) {
      const days = ui.daysAhead;
      if (days > 7) { ui.message = "Too far ahead"; return; }
      ui.message = "Booked";
    }
    const ui = { daysAhead: 9, message: "" };
    onBookClick({}, ui);
    console.log(ui.message);
    console.log(typeof canBook === "function" ? canBook(7) + " " + canBook(8) : "no domain function");
   """,
   "prediction": {"question": "What is the second line printed?", "options": ["true false", "no domain function", "An error", "Booked"], "answer": 1, "explanation": "The rule only exists inside the handler."},
   "instructions": ["Predict, then run.", "Write `canBook(daysAhead)` returning true for 7 or fewer days.", "Use it inside onBookClick.", "Press **Run Tests**."],
   "sampleInput": "9 days ahead", "expectedOutput": "Too far ahead\ntrue false",
   "hints": ["Which part is a business rule?", "A pure function of the number of days.", "const canBook = (daysAhead) => daysAhead <= 7;"],
   "solution": """
    const canBook = (daysAhead) => daysAhead <= 7;
    function onBookClick(event, ui) {
      if (!canBook(ui.daysAhead)) { ui.message = "Too far ahead"; return; }
      ui.message = "Booked";
    }
    const ui = { daysAhead: 9, message: "" };
    onBookClick({}, ui);
    console.log(ui.message);
    console.log(typeof canBook === "function" ? canBook(7) + " " + canBook(8) : "no domain function");
   """,
   "tests": [{"name": "Rule extracted", "kind": "output", "expect": ["Too far ahead", "true false"]}, {"name": "Handler uses the rule", "kind": "check", "code": "return /canBook\\(ui\\.daysAhead\\)/.test(__jspa.source);"}]},
  {"type": "B", "slug": "dependency-rules", "title": "Enforce dependency rules", "objective": "Check imports against a list of allowed layer dependencies.",
   "starter": """
    // violations(modules, rules) where modules is { name: { layer, imports: [names] } } and rules is { layer: [layers it may import] }.
    // Return "<from> (<layer>) may not import <to> (<layer>)" for each forbidden import, in module order then import order.
    // Importing a module in the same layer is always allowed.
    const rules = { ui: ["application"], application: ["domain", "data"], domain: [], data: ["domain"] };
    const modules = {
      CartPage: { layer: "ui", imports: ["checkout", "cartRepo"] },
      checkout: { layer: "application", imports: ["Cart", "cartRepo"] },
      Cart: { layer: "domain", imports: ["prices", "checkout"] },
      prices: { layer: "domain", imports: [] },
      cartRepo: { layer: "data", imports: ["Cart"] }
    };
    for (const v of violations(modules, rules)) console.log(v);
   """,
   "instructions": ["Write `violations(modules, rules)`.", "Press **Run Tests**."],
   "sampleInput": "five modules", "expectedOutput": "CartPage (ui) may not import cartRepo (data)\nCart (domain) may not import checkout (application)",
   "hints": ["Loop over Object.entries(modules), then over each imports array.", "Look up the imported module's layer.", "Allowed when same layer or rules[from].includes(toLayer)."],
   "solution": """
    function violations(modules, rules) {
      const out = [];
      for (const [name, m] of Object.entries(modules)) for (const dep of m.imports) {
        const to = modules[dep].layer;
        if (to !== m.layer && !rules[m.layer].includes(to)) out.push(`${name} (${m.layer}) may not import ${dep} (${to})`);
      }
      return out;
    }
    const rules = { ui: ["application"], application: ["domain", "data"], domain: [], data: ["domain"] };
    const modules = {
      CartPage: { layer: "ui", imports: ["checkout", "cartRepo"] },
      checkout: { layer: "application", imports: ["Cart", "cartRepo"] },
      Cart: { layer: "domain", imports: ["prices", "checkout"] },
      prices: { layer: "domain", imports: [] },
      cartRepo: { layer: "data", imports: ["Cart"] }
    };
    for (const v of violations(modules, rules)) console.log(v);
   """,
   "tests": [{"name": "Finds violations", "kind": "output", "expect": ["CartPage (ui) may not import cartRepo (data)", "Cart (domain) may not import checkout (application)"]},
             {"name": "Clean design", "kind": "value", "expr": "violations({ a: { layer: \"ui\", imports: [\"b\"] }, b: { layer: \"application\", imports: [] } }, { ui: [\"application\"], application: [] }).length", "expect": 0}]},
  {"type": "C", "slug": "cycle-finder", "title": "Find dependency cycles", "objective": "Detect circular imports, which make modules hard to change and test.",
   "starter": """
    // findCycle(graph) where graph is { module: [imports] } returns the first cycle found as "a -> b -> c -> a",
    // or null when there is none. Visit modules in object order and imports in array order (depth-first search).
    const graph = { app: ["orders", "ui"], orders: ["billing"], billing: ["customers"], customers: ["orders"], ui: [] };
    console.log(findCycle(graph));
    console.log(findCycle({ a: ["b"], b: ["c"], c: [] }));
   """,
   "instructions": ["Write `findCycle(graph)` with depth-first search and a stack of the current path.", "Press **Run Tests**."],
   "sampleInput": "a graph with a cycle", "expectedOutput": "orders -> billing -> customers -> orders\nnull",
   "hints": ["Keep `path` (current chain) and `done` (fully explored) sets.", "If you reach a module already in path, slice the path from its first position.", "Return the cycle joined with \" -> \" plus the repeated module."],
   "solution": """
    function findCycle(graph) {
      const done = new Set();
      function visit(node, path) {
        if (path.includes(node)) return [...path.slice(path.indexOf(node)), node].join(" -> ");
        if (done.has(node)) return null;
        for (const next of graph[node] || []) { const c = visit(next, [...path, node]); if (c) return c; }
        done.add(node);
        return null;
      }
      for (const node of Object.keys(graph)) { const c = visit(node, []); if (c) return c; }
      return null;
    }
    const graph = { app: ["orders", "ui"], orders: ["billing"], billing: ["customers"], customers: ["orders"], ui: [] };
    console.log(findCycle(graph));
    console.log(findCycle({ a: ["b"], b: ["c"], c: [] }));
   """,
   "tests": [{"name": "Finds the cycle", "kind": "output", "expect": ["orders -> billing -> customers -> orders", "null"]},
             {"name": "Self-import", "kind": "value", "expr": "findCycle({ x: [\"x\"] })", "expect": "x -> x"}]}
 ],
 "prediction": {"code": "const order = [\"ui\", \"application\", \"domain\"];\nconst imports = [[\"ui\", \"domain\"], [\"domain\", \"application\"]];\nconsole.log(imports.map(([a, b]) => order.indexOf(b) > order.indexOf(a)).join(\" \"));\n", "question": "What is printed?", "options": ["true true", "true false", "false true", "false false"], "answer": 1, "explanation": "ui may use domain (further down); domain must not use application (further up)."},
 "debugging": "debug-128",
 "scenario": {"title": "Choosing a simple architecture", "text": "A team of three plans a booking system for one studio. Instead of the microservices one member suggested, they write an ADR choosing a modular monolith with SQLite, separate folders for ui, application, domain and data, and a lint rule for dependency direction. Two years later they split out payments, and the clean boundaries make it a two-week job.", "code": "const modules = [\"ui\", \"application\", \"domain\", \"data\"];\nconsole.log(\"one deployable app, \" + modules.length + \" layers\");\n"},
 "quiz": [
  Q("q-128-1", "Concept", "In a layered architecture, which direction should dependencies point?", ["Upwards to the UI", "Downwards or inwards towards business rules and data", "Any direction", "Only sideways"], 1, ["No.", "Correct.", "Leads to tangles.", "No."]),
  Q("q-128-2", "Concept", "Where must a rule like \"maximum 2 bookings per day\" be enforced?", ["Only in the browser", "On the server", "In CSS", "In the README"], 1, ["Can be bypassed.", "Correct.", "No.", "No."]),
  Q("q-128-3", "Concept", "What does an ADR record?", ["Bug reports", "A decision, its context, alternatives and consequences", "Test results", "Meeting notes"], 1, ["No.", "Correct.", "No.", "Not exactly."]),
  Q("q-128-4", "Identify the bug", "The domain module imports the UI component library. What problem does this cause?", ["Slower builds only", "Business rules cannot be tested or reused without the UI", "None", "CSS conflicts"], 1, ["Not the main issue.", "Correct.", "There is one.", "No."]),
  Q("q-128-5", "Concept", "For a small team building one application, which is usually the best start?", ["Microservices", "A modular monolith", "Serverless functions for every feature", "No structure"], 1, ["Heavy operational cost.", "Correct.", "Can fragment the design.", "No."]),
  Q("q-128-6", "Compare two solutions", "Pick an architecture because it is popular, or because it meets the non-functional requirements and team skills?", ["Popular", "Requirements and skills", "Random", "Whatever the last project used"], 1, ["No.", "Correct.", "No.", "Not necessarily."])
 ],
 "summary": ["Architecture defines components, responsibilities and interactions.", "Layer the code and point dependencies inward.", "Keep trusted rules on the server.", "Record big decisions as ADRs."],
 "relatedProject": "project-56", "next": "lesson-129",
 "prompts": PR("application architecture", "Explain layered architecture using a restaurant (dining room, kitchen, pantry) as the analogy.", "Give me five imports between modules and ask which break the layer rules.", "Every change to the UI breaks my business logic tests.", "Give me three small systems to sketch as layers with an ADR each.", "Review my folder structure and imports for wrong dependency directions and cycles.")
}
D128 = {"id": "debug-128", "slug": "client-only-rule", "lesson": "lesson-128", "level": 6, "category": "Architecture", "title": "Users book past the limit", "env": "worker",
 "problem": "The booking limit (2 per day) is checked in the page, but a script that calls the API directly booked 5 classes.",
 "reproduce": ["Press **Run Code**.", "See which path the script uses.", "Find where the limit is checked."],
 "expected": "page: limit reached\napi: limit reached", "actual": "page: limit reached\napi: booked 3",
 "broken": """
  const bookings = { ada: 2 };
  const api = { book(user) { bookings[user] = (bookings[user] || 0) + 1; return "booked " + bookings[user]; } };
  const page = { book(user) { if ((bookings[user] || 0) >= 2) return "limit reached"; return api.book(user); } };
  console.log("page: " + page.book("ada"));
  console.log("api: " + api.book("ada"));
 """,
 "fixed": """
  const bookings = { ada: 2 };
  const api = { book(user) { if ((bookings[user] || 0) >= 2) return "limit reached"; bookings[user] = (bookings[user] || 0) + 1; return "booked " + bookings[user]; } };
  const page = { book(user) { if ((bookings[user] || 0) >= 2) return "limit reached"; return api.book(user); } };
  console.log("page: " + page.book("ada"));
  console.log("api: " + api.book("ada"));
 """,
 "hints": ["Which layer can a user bypass?", "Anyone can call the API without the page.", "Enforce the limit in the API (server); the page check is only for quick feedback."],
 "tests": [{"name": "Server enforces the rule", "kind": "output", "expect": ["page: limit reached", "api: limit reached"]}],
 "rootCause": "The business rule was enforced only in the client layer, so calls that bypassed the page were not checked.",
 "prevention": ["Put trusted rules on the server; mirror them in the client only for feedback.", "Test the API directly, not only through the UI.", "Record trust boundaries in the architecture."]}

# ------------------------------------------------------------------ Lesson 129
L129 = {
 "number": 129,
 "openingQuestion": "The shape of your data decides which features are easy and which are painful. How do you design data that stays correct as the application grows?",
 "objective": "Model data: identify entities, attributes and relationships, choose keys, normalise to avoid duplication, validate with schemas and plan for change with versions and migrations.",
 "prerequisites": ["lesson-128", "lesson-114"], "estimatedMinutes": 50, "skills": ["application-design", "data-modeling"],
 "starter": {"code": "const members = [{ id: 1, name: \"Ada\" }, { id: 2, name: \"Sam\" }];\nconst classes = [{ id: 10, title: \"Yoga 7am\", capacity: 12 }];\nconst bookings = [{ memberId: 1, classId: 10 }, { memberId: 2, classId: 10 }];\nfor (const b of bookings) console.log(members.find((m) => m.id === b.memberId).name, \"->\", classes.find((c) => c.id === b.classId).title);\n",
  "note": PLAN_NOTE},
 "beginner": [
  "An **entity** is a kind of thing the application keeps data about: Member, Class, Booking. Each has **attributes** (name, capacity, date).",
  "Give every entity a stable **id**. Refer to other entities by id instead of copying their data, so a change happens in one place.",
  "**Relationships** connect entities: one-to-many (a class has many bookings), many-to-many (members and classes, through bookings).",
  "Write down the rules for each attribute: type, required or optional, allowed values. These become validation and database constraints."
 ],
 "professional": [
  "**Normalise** to remove duplicated facts (a member's email stored once), then denormalise deliberately for speed where measurements justify it, and document why.",
  "Model money as integer cents, dates as ISO strings or timestamps with time zones made explicit, and status as an enum of allowed values.",
  "Schemas change: add a `version` to stored documents or use migrations (numbered scripts that change the database step by step), and write code that reads old data safely.",
  "Think about the lifecycle of each record: who creates it, who can change it, when it is deleted or archived, and what must stay for audits or law."
 ],
 "definitions": [
  {"term": "Entity", "definition": "A kind of object the system stores data about."},
  {"term": "Relationship", "definition": "A link between entities, such as one-to-many or many-to-many."},
  {"term": "Foreign key", "definition": "An attribute holding the id of a related entity."},
  {"term": "Normalisation", "definition": "Structuring data so each fact is stored once."},
  {"term": "Migration", "definition": "A versioned, repeatable change to a data schema."}
 ],
 "visual": {"object": "object-098", "title": "Application architecture designer", "caption": "See how entities and relationships map to the data layer and repositories."},
 "examples": [
  EX("duplication", "The cost of duplicated data", "Copying a member's email into every booking means one change leaves stale copies.", """
    const denormalised = [
      { booking: 1, member: "Ada", email: "ada@old.example", cls: "Yoga" },
      { booking: 2, member: "Ada", email: "ada@old.example", cls: "Pilates" }
    ];
    denormalised[0].email = "ada@new.example";                        // updated in one place only
    console.log("emails for Ada:", [...new Set(denormalised.filter((b) => b.member === "Ada").map((b) => b.email))]);
    const members = { 1: { name: "Ada", email: "ada@old.example" } };
    const bookings = [{ id: 1, memberId: 1, cls: "Yoga" }, { id: 2, memberId: 1, cls: "Pilates" }];
    members[1].email = "ada@new.example";
    console.log("normalised:", [...new Set(bookings.map((b) => members[b.memberId].email))]);
   """, ["emails for Ada: [\"ada@new.example\", \"ada@old.example\"]", "normalised: [\"ada@new.example\"]"], ["Copying related data into every record to avoid a lookup."], "Add a member name change and check both models.", ["normalisation", "references"], "data modeling", "bookings"),
  EX("relationships", "One-to-many and many-to-many", "Bookings link members and classes; counts come from the link table.", """
    const members = [{ id: 1, name: "Ada" }, { id: 2, name: "Sam" }, { id: 3, name: "Lee" }];
    const classes = [{ id: 10, title: "Yoga" }, { id: 11, title: "Spin" }];
    const bookings = [{ memberId: 1, classId: 10 }, { memberId: 2, classId: 10 }, { memberId: 1, classId: 11 }];
    for (const c of classes) console.log(c.title + ":", bookings.filter((b) => b.classId === c.id).map((b) => members.find((m) => m.id === b.memberId).name).join(", "));
    for (const m of members) console.log(m.name, "has", bookings.filter((b) => b.memberId === m.id).length, "booking(s)");
   """, ["Yoga: Ada, Sam", "Spin: Ada", "Ada has 2 booking(s)", "Sam has 1 booking(s)", "Lee has 0 booking(s)"], ["Storing a list of class names inside each member, which makes \"who is in this class?\" slow and error-prone."], "Add an index (a Map) from classId to bookings for faster lookups.", ["relationships", "join tables"], "data modeling", "fitness studio", difficulty="intermediate"),
  EX("schema", "A schema for an entity", "Describe each attribute's type and rules once, then validate records against it.", """
    const BookingSchema = {
      id: { type: "string", required: true, pattern: /^bk_[a-z0-9]{6}$/ },
      memberId: { type: "number", required: true },
      classId: { type: "number", required: true },
      status: { type: "string", required: true, oneOf: ["booked", "waiting", "cancelled"] },
      priceCents: { type: "number", required: true, integer: true, min: 0 }
    };
    function validate(schema, record) {
      const errors = [];
      for (const [k, r] of Object.entries(schema)) {
        const v = record[k];
        if (v === undefined) { if (r.required) errors.push(k + " is required"); continue; }
        if (typeof v !== r.type) errors.push(k + " must be a " + r.type);
        else if (r.pattern && !r.pattern.test(v)) errors.push(k + " has the wrong format");
        else if (r.oneOf && !r.oneOf.includes(v)) errors.push(k + " must be one of " + r.oneOf.join("/"));
        else if (r.integer && !Number.isInteger(v)) errors.push(k + " must be a whole number");
        else if (r.min !== undefined && v < r.min) errors.push(k + " must be at least " + r.min);
      }
      for (const k of Object.keys(record)) if (!(k in schema)) errors.push(k + " is not allowed");
      return errors;
    }
    console.log(validate(BookingSchema, { id: "bk_a1b2c3", memberId: 1, classId: 10, status: "booked", priceCents: 1500 }));
    console.log(validate(BookingSchema, { id: "42", memberId: "1", status: "done", priceCents: 15.5, note: "x" }));
   """, ["[]", "[\"id has the wrong format\", \"memberId must be a number\", \"classId is required\", \"status must be one of booked/waiting/cancelled\", \"priceCents must be a whole number\", \"note is not allowed\"]"], ["Storing money as floating-point dollars (15.5) and getting rounding errors."], "Add a createdAt attribute that must be an ISO date string.", ["schemas", "validation", "enums"], "data modeling", "bookings", difficulty="intermediate"),
  EX("migrations", "Versioned data and migrations", "Old records are upgraded step by step to the current version when read.", """
    const migrations = {
      1: (r) => ({ ...r, version: 2, priceCents: Math.round(r.price * 100), price: undefined }),
      2: (r) => ({ ...r, version: 3, status: r.cancelled ? "cancelled" : "booked", cancelled: undefined })
    };
    const CURRENT = 3;
    function upgrade(record) {
      let r = { version: 1, ...record };
      while (r.version < CURRENT) r = migrations[r.version](r);
      return JSON.parse(JSON.stringify(r));     // drops undefined fields
    }
    console.log(upgrade({ id: "b1", price: 15, cancelled: true }));
    console.log(upgrade({ id: "b2", version: 2, priceCents: 900, cancelled: false }));
    console.log(upgrade({ id: "b3", version: 3, priceCents: 1200, status: "waiting" }));
   """, ["{version: 3, id: \"b1\", priceCents: 1500, status: \"cancelled\"}", "{version: 3, id: \"b2\", priceCents: 900, status: \"booked\"}", "{version: 3, id: \"b3\", priceCents: 1200, status: \"waiting\"}"], ["Changing the shape of stored data and crashing on every record saved before the change."], "Add migration 3 that renames classId to sessionId.", ["migrations", "versioning"], "data modeling", "long-lived data", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "use-ids", "title": "Reference by id", "objective": "Replace copied data with an id reference so updates appear everywhere.",
   "starter": """
    const classes = { 10: { title: "Yoga 7am", room: "Studio A" } };
    const bookings = [
      { id: 1, member: "Ada", classTitle: "Yoga 7am", room: "Studio A" },
      { id: 2, member: "Sam", classTitle: "Yoga 7am", room: "Studio A" }
    ];
    classes[10].room = "Studio B";                       // the class moves
    console.log(bookings.map((b) => b.member + ": " + b.room).join(", "));
   """,
   "prediction": {"question": "Which room do the bookings show?", "options": ["Studio B", "Studio A", "undefined", "Both"], "answer": 1, "explanation": "The bookings hold copies made before the change."},
   "instructions": ["Predict, then run.", "Store `classId: 10` in each booking instead of the copied title and room.", "Print the room by looking it up in classes.", "Press **Run Tests**."],
   "sampleInput": "two bookings", "expectedOutput": "Ada: Studio B, Sam: Studio B",
   "hints": ["Where is the room stored now?", "A booking needs only the class id.", "bookings.map((b) => b.member + \": \" + classes[b.classId].room)"],
   "solution": """
    const classes = { 10: { title: "Yoga 7am", room: "Studio A" } };
    const bookings = [
      { id: 1, member: "Ada", classId: 10 },
      { id: 2, member: "Sam", classId: 10 }
    ];
    classes[10].room = "Studio B";
    console.log(bookings.map((b) => b.member + ": " + classes[b.classId].room).join(", "));
   """,
   "tests": [{"name": "Shows the new room", "kind": "output", "expect": ["Ada: Studio B, Sam: Studio B"]}, {"name": "No copied room", "kind": "value", "expr": "bookings.every((b) => !(\"room\" in b) && b.classId === 10)", "expect": True}]},
  {"type": "B", "slug": "money-cents", "title": "Money in cents", "objective": "Convert prices to integer cents and total them exactly.",
   "starter": """
    // toCents(text) converts "$12.30", "12.3", "0.10" or "1,299.99" to whole cents (1230, 1230, 10, 129999).
    // formatCents(cents) returns "$12.30" style text with two decimals and thousands separators ("$1,299.99").
    const prices = ["$0.10", "0.20", "1,299.99"];
    const total = prices.map(toCents).reduce((a, b) => a + b, 0);
    console.log(total, formatCents(total));
   """,
   "instructions": ["Write `toCents` and `formatCents`.", "Avoid floating-point sums: convert to cents first.", "Press **Run Tests**."],
   "sampleInput": "three prices", "expectedOutput": "130029 $1,300.29",
   "hints": ["Remove $ and commas, then Math.round(Number(text) * 100).", "Use (cents / 100).toLocaleString(\"en-US\", { minimumFractionDigits: 2 }) or Intl.NumberFormat.", "new Intl.NumberFormat(\"en-US\", { style: \"currency\", currency: \"USD\" }).format(cents / 100)"],
   "solution": """
    const toCents = (text) => Math.round(Number(String(text).replace(/[$,\\s]/g, "")) * 100);
    const formatCents = (cents) => new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(cents / 100);
    const prices = ["$0.10", "0.20", "1,299.99"];
    const total = prices.map(toCents).reduce((a, b) => a + b, 0);
    console.log(total, formatCents(total));
   """,
   "tests": [{"name": "Totals exactly", "kind": "output", "expect": ["130029 $1,300.29"]},
             {"name": "No float drift", "kind": "value", "expr": "toCents(\"0.1\") + toCents(\"0.2\") === toCents(\"0.3\")", "expect": True},
             {"name": "Formats whole dollars", "kind": "value", "expr": "formatCents(500)", "expect": "$5.00"}]},
  {"type": "C", "slug": "normalise-orders", "title": "Normalise a flat export", "objective": "Split a flat spreadsheet export into customers, products and order lines with ids.",
   "starter": """
    // normalise(rows) takes rows { order, customerEmail, customerName, sku, productName, qty } and returns
    //   { customers: [{ id, email, name }], products: [{ sku, name }], orders: [{ id, customerId, lines: [{ sku, qty }] }] }
    // Customers get ids 1, 2, ... in first-seen order (matched by lower-cased email). Products are unique by sku (first-seen order).
    // Orders keep first-seen order and collect their lines.
    const rows = [
      { order: "A1", customerEmail: "ada@example.com", customerName: "Ada", sku: "PEN", productName: "Pen", qty: 2 },
      { order: "A1", customerEmail: "ada@example.com", customerName: "Ada", sku: "INK", productName: "Ink", qty: 1 },
      { order: "A2", customerEmail: "SAM@example.com", customerName: "Sam", sku: "PEN", productName: "Pen", qty: 5 },
      { order: "A3", customerEmail: "Ada@Example.com", customerName: "Ada", sku: "PAD", productName: "Pad", qty: 1 }
    ];
    console.log(JSON.stringify(normalise(rows)));
   """,
   "instructions": ["Write `normalise(rows)` using Maps keyed by email, sku and order id.", "Press **Run Tests**."],
   "sampleInput": "four flat rows", "expectedOutput": "{\"customers\":[{\"id\":1,\"email\":\"ada@example.com\",\"name\":\"Ada\"},{\"id\":2,\"email\":\"sam@example.com\",\"name\":\"Sam\"}],\"products\":[{\"sku\":\"PEN\",\"name\":\"Pen\"},{\"sku\":\"INK\",\"name\":\"Ink\"},{\"sku\":\"PAD\",\"name\":\"Pad\"}],\"orders\":[{\"id\":\"A1\",\"customerId\":1,\"lines\":[{\"sku\":\"PEN\",\"qty\":2},{\"sku\":\"INK\",\"qty\":1}]},{\"id\":\"A2\",\"customerId\":2,\"lines\":[{\"sku\":\"PEN\",\"qty\":5}]},{\"id\":\"A3\",\"customerId\":1,\"lines\":[{\"sku\":\"PAD\",\"qty\":1}]}]}",
   "hints": ["const customers = new Map(); key: email.toLowerCase().", "if (!orders.has(r.order)) orders.set(r.order, { id: r.order, customerId, lines: [] });", "Return [...map.values()] for each collection."],
   "solution": """
    function normalise(rows) {
      const customers = new Map(), products = new Map(), orders = new Map();
      for (const r of rows) {
        const email = r.customerEmail.toLowerCase();
        if (!customers.has(email)) customers.set(email, { id: customers.size + 1, email, name: r.customerName });
        if (!products.has(r.sku)) products.set(r.sku, { sku: r.sku, name: r.productName });
        if (!orders.has(r.order)) orders.set(r.order, { id: r.order, customerId: customers.get(email).id, lines: [] });
        orders.get(r.order).lines.push({ sku: r.sku, qty: r.qty });
      }
      return { customers: [...customers.values()], products: [...products.values()], orders: [...orders.values()] };
    }
    const rows = [
      { order: "A1", customerEmail: "ada@example.com", customerName: "Ada", sku: "PEN", productName: "Pen", qty: 2 },
      { order: "A1", customerEmail: "ada@example.com", customerName: "Ada", sku: "INK", productName: "Ink", qty: 1 },
      { order: "A2", customerEmail: "SAM@example.com", customerName: "Sam", sku: "PEN", productName: "Pen", qty: 5 },
      { order: "A3", customerEmail: "Ada@Example.com", customerName: "Ada", sku: "PAD", productName: "Pad", qty: 1 }
    ];
    console.log(JSON.stringify(normalise(rows)));
   """,
   "tests": [{"name": "Normalises", "kind": "output", "expect": ["{\"customers\":[{\"id\":1,\"email\":\"ada@example.com\",\"name\":\"Ada\"},{\"id\":2,\"email\":\"sam@example.com\",\"name\":\"Sam\"}],\"products\":[{\"sku\":\"PEN\",\"name\":\"Pen\"},{\"sku\":\"INK\",\"name\":\"Ink\"},{\"sku\":\"PAD\",\"name\":\"Pad\"}],\"orders\":[{\"id\":\"A1\",\"customerId\":1,\"lines\":[{\"sku\":\"PEN\",\"qty\":2},{\"sku\":\"INK\",\"qty\":1}]},{\"id\":\"A2\",\"customerId\":2,\"lines\":[{\"sku\":\"PEN\",\"qty\":5}]},{\"id\":\"A3\",\"customerId\":1,\"lines\":[{\"sku\":\"PAD\",\"qty\":1}]}]}"]},
             {"name": "Empty export", "kind": "value", "expr": "JSON.stringify(normalise([]))", "expect": "{\"customers\":[],\"products\":[],\"orders\":[]}"}]}
 ],
 "prediction": {"code": "console.log(0.1 + 0.2 === 0.3, 10 + 20 === 30);\n", "question": "What is printed?", "options": ["true true", "false true", "false false", "true false"], "answer": 1, "explanation": "Floating-point dollars drift; integer cents add exactly. Store money as cents."},
 "debugging": "debug-129",
 "scenario": {"title": "A studio's data model", "text": "The booking system models Member, Class, Session (a class on a date) and Booking. Bookings reference members and sessions by id, prices are integer cents, and status is one of booked, waiting or cancelled. When the studio later adds memberships, a migration adds a table instead of changing every booking.", "code": "const entities = [\"Member\", \"Class\", \"Session\", \"Booking\"];\nconsole.log(entities.join(\" · \"));\n"},
 "quiz": [
  Q("q-129-1", "Concept", "What is an entity?", ["A function", "A kind of thing the system stores data about", "A database server", "A CSS class"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-129-2", "Concept", "Members and classes, linked by bookings: which relationship?", ["One-to-one", "One-to-many", "Many-to-many", "None"], 2, ["No.", "Each side has many of the other.", "Correct.", "No."]),
  Q("q-129-3", "Concept", "How should money be stored?", ["Floating-point dollars", "Integer cents", "Strings like \"$5\"", "Any number"], 1, ["Rounding errors.", "Correct.", "Hard to compute.", "No."]),
  Q("q-129-4", "Identify the bug", "A customer changed their email, but old orders still show the old one. Cause?", ["Caching", "The email was copied into each order instead of referenced", "A database bug", "A typo"], 1, ["Possibly, but no.", "Correct.", "No.", "No."]),
  Q("q-129-5", "Concept", "What is a migration?", ["Moving servers", "A versioned change to the data schema", "A backup", "A user import"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-129-6", "Compare two solutions", "Free text for order status, or an enum of allowed values?", ["Free text", "An enum", "Numbers only", "Booleans"], 1, ["Leads to \"Done\", \"done \" and \"finished\".", "Correct.", "Unclear.", "Too few states."])
 ],
 "summary": ["Identify entities, attributes and relationships.", "Reference by id; store each fact once.", "Use precise types: cents, ISO dates, enums.", "Version data and change it with migrations."],
 "relatedProject": "project-56", "next": "lesson-130",
 "prompts": PR("data modeling", "Explain entities, relationships and normalisation using a school (students, courses, enrolments) as the analogy.", "Give me five data designs and ask which duplicate facts.", "Changing a customer's details leaves old values in other places.", "Give me three domains to model as entities with relationships and schemas.", "Review my data model for duplicated facts, wrong money types and missing constraints.")
}
D129 = {"id": "debug-129", "slug": "string-ids", "lesson": "lesson-129", "level": 6, "category": "Data modeling", "title": "Bookings cannot find their member", "env": "worker",
 "problem": "Every booking shows Unknown member even though the member exists.",
 "reproduce": ["Press **Run Code**.", "Print typeof for both ids.", "Compare how they are matched."],
 "expected": "Ada -> Yoga\nSam -> Yoga", "actual": "Unknown member -> Yoga (twice)",
 "broken": """
  const members = [{ id: 1, name: "Ada" }, { id: 2, name: "Sam" }];
  const bookings = JSON.parse('[{"memberId":"1","cls":"Yoga"},{"memberId":"2","cls":"Yoga"}]');
  for (const b of bookings) {
    const m = members.find((x) => x.id === b.memberId);
    console.log((m ? m.name : "Unknown member") + " -> " + b.cls);
  }
 """,
 "fixed": """
  const members = [{ id: 1, name: "Ada" }, { id: 2, name: "Sam" }];
  const bookings = JSON.parse('[{"memberId":"1","cls":"Yoga"},{"memberId":"2","cls":"Yoga"}]').map((b) => ({ ...b, memberId: Number(b.memberId) }));
  for (const b of bookings) {
    const m = members.find((x) => x.id === b.memberId);
    console.log((m ? m.name : "Unknown member") + " -> " + b.cls);
  }
 """,
 "hints": ["What type is memberId after JSON.parse?", "\"1\" === 1 is false.", "Convert ids when the data enters (and keep one id type in the model)."],
 "tests": [{"name": "Members found", "kind": "output", "expect": ["Ada -> Yoga", "Sam -> Yoga"]}],
 "rootCause": "The imported bookings stored member ids as strings while members used numbers, so strict comparison never matched.",
 "prevention": ["Choose one id type in the data model.", "Validate and convert data at the boundary where it enters.", "Use a schema that rejects ids of the wrong type."]}

# ------------------------------------------------------------------ Lesson 130
L130 = {
 "number": 130,
 "openingQuestion": "A plan that says \"done in three months\" usually is not. How do professional teams break work down, order it and track whether they are on course?",
 "objective": "Plan development: break work into tasks, order them by dependencies, estimate with ranges, define milestones with demos, track progress and manage risks.",
 "prerequisites": ["lesson-129"], "estimatedMinutes": 45, "skills": ["application-design", "planning"],
 "starter": {"code": "const tasks = [\n  { id: \"db\", days: 2, after: [] },\n  { id: \"api\", days: 3, after: [\"db\"] },\n  { id: \"ui\", days: 4, after: [\"api\"] },\n  { id: \"docs\", days: 1, after: [] }\n];\nconst finish = {};\nfor (const t of tasks) finish[t.id] = Math.max(0, ...t.after.map((a) => finish[a])) + t.days;\nconsole.log(finish);\n",
  "note": PLAN_NOTE},
 "beginner": [
  "Break the project into **tasks** small enough to finish in a day or two. Big, vague tasks hide most of the risk.",
  "Some tasks **depend** on others: the API needs the data model first. Ordering by dependencies shows what can happen in parallel.",
  "A **milestone** is a meaningful point where something works end to end and can be shown: \"members can book a class on staging\".",
  "Track progress by finished, working features, not by hours spent. Compare with the plan every week and adjust early."
 ],
 "professional": [
  "Estimate with ranges (best, likely, worst) instead of single numbers, and add up the uncertainty honestly. Teams are optimistic; past data helps.",
  "Build a thin **walking skeleton** first: one simple path through every layer, deployed. It exposes integration and deployment problems while they are cheap.",
  "Keep a **risk list**: what could go wrong, how likely, how bad and what you will do about it. Tackle the riskiest unknowns early with small spikes.",
  "Cut scope, not quality, when time runs short. The MoSCoW priorities from requirements decide what moves to the next release."
 ],
 "definitions": [
  {"term": "Milestone", "definition": "A significant, demonstrable point of progress in a project."},
  {"term": "Dependency", "definition": "A task that must finish before another can start."},
  {"term": "Critical path", "definition": "The longest chain of dependent tasks, which sets the earliest finish date."},
  {"term": "Walking skeleton", "definition": "A minimal end-to-end version of the system built and deployed early."},
  {"term": "Three-point estimate", "definition": "An estimate from best, most likely and worst cases, often combined as (b + 4m + w) / 6."}
 ],
 "visual": {"object": "object-098", "title": "Application architecture designer", "caption": "See which components each milestone delivers and which ones the next milestone depends on."},
 "examples": [
  EX("topo-order", "Ordering tasks by dependencies", "A topological sort lists tasks so every task comes after the ones it depends on.", """
    const tasks = { schema: [], repo: ["schema"], api: ["repo", "auth"], auth: ["schema"], ui: ["api"], deploy: ["ui", "ci"], ci: [] };
    function order(tasks) {
      const done = new Set(), out = [];
      const visit = (t) => { if (done.has(t)) return; tasks[t].forEach(visit); done.add(t); out.push(t); };
      Object.keys(tasks).forEach(visit);
      return out;
    }
    console.log(order(tasks).join(" -> "));
   """, ["schema -> repo -> auth -> api -> ui -> ci -> deploy"], ["Starting the UI before the API it needs exists, then rewriting it."], "Add a docs task that depends on api and see where it appears.", ["dependencies", "topological sort"], "planning", "project plan"),
  EX("critical-path", "The critical path", "Earliest finish times show which chain of tasks sets the end date.", """
    const tasks = [
      { id: "schema", days: 2, after: [] },
      { id: "auth", days: 3, after: ["schema"] },
      { id: "repo", days: 2, after: ["schema"] },
      { id: "api", days: 4, after: ["repo", "auth"] },
      { id: "ui", days: 5, after: ["api"] },
      { id: "content", days: 3, after: [] }
    ];
    const finish = {}, via = {};
    for (const t of tasks) {
      const prev = t.after.reduce((best, a) => (finish[a] > (finish[best] ?? -1) ? a : best), null);
      finish[t.id] = (prev ? finish[prev] : 0) + t.days;
      via[t.id] = prev;
    }
    const end = Object.keys(finish).reduce((a, b) => (finish[b] > finish[a] ? b : a));
    const path = [];
    for (let t = end; t; t = via[t]) path.unshift(t);
    console.log("finishes on day", finish[end], "| critical path:", path.join(" -> "));
    console.log("content has slack of", finish[end] - finish.content, "days");
   """, ["finishes on day 14 | critical path: schema -> auth -> api -> ui", "content has slack of 11 days"], ["Adding people to tasks that are not on the critical path and expecting an earlier finish."], "Shorten auth to 1 day. Does the critical path change?", ["critical path", "slack"], "planning", "project plan", difficulty="intermediate"),
  EX("estimates", "Three-point estimates", "Combine best, likely and worst cases into an expected value and a range.", """
    const tasks = [{ id: "booking API", b: 3, m: 5, w: 10 }, { id: "payments", b: 4, m: 6, w: 15 }, { id: "emails", b: 1, m: 2, w: 3 }];
    let expected = 0, variance = 0;
    for (const t of tasks) {
      const e = (t.b + 4 * t.m + t.w) / 6, sd = (t.w - t.b) / 6;
      expected += e; variance += sd * sd;
      console.log(t.id.padEnd(12), "expected", e.toFixed(1), "days");
    }
    const sd = Math.sqrt(variance);
    console.log("total", expected.toFixed(1), "days; likely range", (expected - sd).toFixed(1), "to", (expected + sd).toFixed(1));
    console.log("sum of 'likely' guesses only:", tasks.reduce((s, t) => s + t.m, 0), "days");
   """, ["booking API  expected 5.5 days", "payments     expected 7.2 days", "emails       expected 2.0 days", "total 14.7 days; likely range 12.5 to 16.9", "sum of 'likely' guesses only: 13 days"], ["Adding up single best guesses, which ignores how often things take longer."], "Add a risky integration task (b 2, m 4, w 20) and see the range widen.", ["estimation", "PERT"], "planning", "estimates", difficulty="intermediate"),
  EX("burndown", "Tracking against the plan", "A burndown compares remaining work with the ideal line and projects the finish.", """
    const total = 40, days = 10;
    const remaining = [40, 38, 35, 35, 31, 28, 27];           // story points left at the end of each day so far
    remaining.forEach((r, d) => {
      const ideal = total - (total / days) * d;
      console.log("day " + d, String(r).padStart(2), "left | ideal", ideal.toFixed(0).padStart(2), r > ideal ? "behind" : "on track");
    });
    const perDay = (total - remaining.at(-1)) / (remaining.length - 1);
    console.log("pace", perDay.toFixed(2), "points/day; projected finish day", Math.ceil(total / perDay));
   """, ["day 0 40 left | ideal 40 on track", "day 1 38 left | ideal 36 behind", "day 2 35 left | ideal 32 behind", "day 3 35 left | ideal 28 behind", "day 4 31 left | ideal 24 behind", "day 5 28 left | ideal 20 behind", "day 6 27 left | ideal 16 behind", "pace 2.17 points/day; projected finish day 19"], ["Noticing on day 9 that a 10-day plan needs 19 days."], "Decide which 15 points to move to the next release so the plan fits.", ["burndown", "tracking"], "planning", "sprint", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "split-task", "title": "Split the big task", "objective": "Break a large task into small ones and check none is longer than 2 days.",
   "starter": """
    const tasks = [
      { id: "setup", days: 1 },
      { id: "build the whole booking feature", days: 9 },
      { id: "deploy", days: 1 }
    ];
    const tooBig = tasks.filter((t) => t.days > 2).map((t) => t.id);
    console.log(tooBig.length ? "split: " + tooBig.join(", ") : "all tasks are small");
    console.log("total days:", tasks.reduce((s, t) => s + t.days, 0));
   """,
   "prediction": {"question": "What is the first line printed?", "options": ["all tasks are small", "split: build the whole booking feature", "split: setup, deploy", "An error"], "answer": 1, "explanation": "One task is 9 days long."},
   "instructions": ["Predict, then run.", "Replace the 9-day task with five tasks: booking schema (1), booking API (2), booking form (2), confirmation email (2), booking tests (2).", "Press **Run Tests**."],
   "sampleInput": "three tasks", "expectedOutput": "all tasks are small\ntotal days: 11",
   "hints": ["Which steps make up the booking feature?", "Each must be 2 days or fewer.", "Keep the total at 11 days."],
   "solution": """
    const tasks = [
      { id: "setup", days: 1 },
      { id: "booking schema", days: 1 },
      { id: "booking API", days: 2 },
      { id: "booking form", days: 2 },
      { id: "confirmation email", days: 2 },
      { id: "booking tests", days: 2 },
      { id: "deploy", days: 1 }
    ];
    const tooBig = tasks.filter((t) => t.days > 2).map((t) => t.id);
    console.log(tooBig.length ? "split: " + tooBig.join(", ") : "all tasks are small");
    console.log("total days:", tasks.reduce((s, t) => s + t.days, 0));
   """,
   "tests": [{"name": "Small tasks, same total", "kind": "output", "expect": ["all tasks are small", "total days: 11"]}, {"name": "At least 6 tasks", "kind": "value", "expr": "tasks.length >= 6", "expect": True}]},
  {"type": "B", "slug": "schedule", "title": "Earliest start and finish", "objective": "Compute each task's earliest start and finish from its dependencies.",
   "starter": """
    // schedule(tasks) where tasks is [{ id, days, after: [ids] }] in any order (dependencies may come later in the list).
    // Return an object id -> { start, finish } where start is the latest finish among dependencies (0 if none)
    // and finish = start + days. Throw Error("Unknown dependency: <id>") for a missing dependency.
    const tasks = [
      { id: "ui", days: 3, after: ["api"] },
      { id: "api", days: 2, after: ["db", "auth"] },
      { id: "db", days: 1, after: [] },
      { id: "auth", days: 2, after: ["db"] }
    ];
    console.log(JSON.stringify(schedule(tasks)));
   """,
   "instructions": ["Write `schedule(tasks)` with a recursive helper and memoisation.", "Press **Run Tests**."],
   "sampleInput": "four tasks", "expectedOutput": "{\"ui\":{\"start\":5,\"finish\":8},\"api\":{\"start\":3,\"finish\":5},\"db\":{\"start\":0,\"finish\":1},\"auth\":{\"start\":1,\"finish\":3}}",
   "hints": ["const byId = new Map(tasks.map((t) => [t.id, t]));", "function calc(id) { if (result[id]) return result[id]; ... }", "start = Math.max(0, ...t.after.map((a) => calc(a).finish))"],
   "solution": """
    function schedule(tasks) {
      const byId = new Map(tasks.map((t) => [t.id, t]));
      const result = {};
      function calc(id) {
        if (result[id]) return result[id];
        const t = byId.get(id);
        if (!t) throw new Error("Unknown dependency: " + id);
        const start = Math.max(0, ...t.after.map((a) => calc(a).finish));
        return (result[id] = { start, finish: start + t.days });
      }
      const ordered = {};
      for (const t of tasks) ordered[t.id] = calc(t.id);
      return ordered;
    }
    const tasks = [
      { id: "ui", days: 3, after: ["api"] },
      { id: "api", days: 2, after: ["db", "auth"] },
      { id: "db", days: 1, after: [] },
      { id: "auth", days: 2, after: ["db"] }
    ];
    console.log(JSON.stringify(schedule(tasks)));
   """,
   "tests": [{"name": "Schedules", "kind": "output", "expect": ["{\"ui\":{\"start\":5,\"finish\":8},\"api\":{\"start\":3,\"finish\":5},\"db\":{\"start\":0,\"finish\":1},\"auth\":{\"start\":1,\"finish\":3}}"]},
             {"name": "Unknown dependency", "kind": "value", "expr": "(() => { try { schedule([{ id: \"a\", days: 1, after: [\"zzz\"] }]); return \"none\"; } catch (e) { return e.message; } })()", "expect": "Unknown dependency: zzz"}]},
  {"type": "C", "slug": "milestones", "title": "Plan milestones", "objective": "Group ordered tasks into milestones that fit a capacity and report which one each feature lands in.",
   "starter": """
    // planMilestones(tasks, capacityDays) where tasks is an array already in dependency order [{ id, days, priority }].
    //  - "must" tasks are scheduled first (in their order), then "should", then "could"; a task never goes before its listed dependencies
    //    (tasks are already ordered so that keeping the original order within each priority is enough here).
    //  - Fill milestone 1 until adding the next task would exceed capacityDays, then start milestone 2, and so on.
    //  - Return an array of { milestone, tasks: [ids], days }.
    const tasks = [
      { id: "skeleton", days: 3, priority: "must" },
      { id: "booking", days: 4, priority: "must" },
      { id: "reminders", days: 3, priority: "should" },
      { id: "cancel", days: 2, priority: "must" },
      { id: "reports", days: 4, priority: "could" },
      { id: "waitlist", days: 3, priority: "should" }
    ];
    for (const m of planMilestones(tasks, 8)) console.log("M" + m.milestone, m.days + "d", m.tasks.join(", "));
   """,
   "instructions": ["Write `planMilestones(tasks, capacityDays)`.", "A single task longer than capacity gets its own milestone.", "Press **Run Tests**."],
   "sampleInput": "six tasks, 8 days each", "expectedOutput": "M1 7d skeleton, booking\nM2 8d cancel, reminders, waitlist\nM3 4d reports",
   "hints": ["Sort a copy by priority rank, keeping original order for ties (sort is stable).", "Keep a current milestone object; push it when the next task does not fit.", "Do not forget to push the last milestone."],
   "solution": """
    function planMilestones(tasks, capacityDays) {
      const rank = { must: 0, should: 1, could: 2 };
      const ordered = [...tasks].sort((a, b) => rank[a.priority] - rank[b.priority]);
      const out = [];
      let current = { milestone: 1, tasks: [], days: 0 };
      for (const t of ordered) {
        if (current.tasks.length && current.days + t.days > capacityDays) { out.push(current); current = { milestone: current.milestone + 1, tasks: [], days: 0 }; }
        current.tasks.push(t.id); current.days += t.days;
      }
      if (current.tasks.length) out.push(current);
      return out;
    }
    const tasks = [
      { id: "skeleton", days: 3, priority: "must" },
      { id: "booking", days: 4, priority: "must" },
      { id: "reminders", days: 3, priority: "should" },
      { id: "cancel", days: 2, priority: "must" },
      { id: "reports", days: 4, priority: "could" },
      { id: "waitlist", days: 3, priority: "should" }
    ];
    for (const m of planMilestones(tasks, 8)) console.log("M" + m.milestone, m.days + "d", m.tasks.join(", "));
   """,
   "tests": [{"name": "Plans milestones", "kind": "output", "expect": ["M1 7d skeleton, booking", "M2 8d cancel, reminders, waitlist", "M3 4d reports"]},
             {"name": "Oversized task", "kind": "value", "expr": "planMilestones([{ id: \"big\", days: 12, priority: \"must\" }, { id: \"x\", days: 1, priority: \"must\" }], 8).map((m) => m.tasks.join()).join(\"|\")", "expect": "big|x"},
             {"name": "No tasks", "kind": "value", "expr": "planMilestones([], 5).length", "expect": 0}]}
 ],
 "prediction": {"code": "const b = 2, m = 4, w = 12;\nconsole.log((b + 4 * m + w) / 6, m);\n", "question": "What is printed?", "options": ["4 4", "5 4", "6 4", "3 4"], "answer": 1, "explanation": "(2 + 16 + 12) / 6 = 5: the long worst case pulls the expected value above the likely guess."},
 "debugging": "debug-130",
 "scenario": {"title": "A five-week plan that held", "text": "The studio team set three milestones: a walking skeleton deployed in week 1, booking and cancelling in week 3, reminders and the waiting list in week 5. When payments integration slipped, the burndown showed it on day 6, and they moved gift cards to the next release instead of working weekends.", "code": "const milestones = [\"skeleton (week 1)\", \"book and cancel (week 3)\", \"reminders and waiting list (week 5)\"];\nmilestones.forEach((m, i) => console.log(\"M\" + (i + 1), m));\n"},
 "quiz": [
  Q("q-130-1", "Concept", "What is a milestone?", ["Any task", "A demonstrable point of progress", "A deadline only", "A bug"], 1, ["No.", "Correct.", "Not just a date.", "No."]),
  Q("q-130-2", "Concept", "What determines the earliest finish of a project?", ["The shortest task", "The critical path", "The number of developers", "The first task"], 1, ["No.", "Correct.", "Not directly.", "No."]),
  Q("q-130-3", "Concept", "Why build a walking skeleton first?", ["It looks good", "It exposes integration and deployment problems early", "It is required", "It replaces testing"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-130-4", "Identify the bug", "A team adds the likely estimates of 20 tasks and is late every time. Why?", ["Bad luck", "Likely estimates ignore the long tail of overruns", "Too many tasks", "Wrong tools"], 1, ["It is systematic.", "Correct: use ranges.", "Not the cause.", "No."]),
  Q("q-130-5", "Concept", "Time is running out. What should usually be cut?", ["Testing", "Lower-priority scope", "Code review", "Accessibility"], 1, ["Creates later costs.", "Correct.", "No.", "No."]),
  Q("q-130-6", "Compare two solutions", "Track progress by hours worked, or by working features delivered?", ["Hours", "Working features", "Lines of code", "Meetings held"], 1, ["Effort is not progress.", "Correct.", "Misleading.", "No."])
 ],
 "summary": ["Break work into small tasks and order them by dependencies.", "Estimate with ranges and find the critical path.", "Deliver milestones that can be demonstrated, starting with a walking skeleton.", "Track working features, watch risks and cut scope, not quality."],
 "relatedProject": "project-55", "next": "lesson-131",
 "prompts": PR("development planning and milestones", "Explain dependencies, the critical path and milestones using cooking a big holiday dinner as the analogy.", "Give me five task lists with dependencies and ask for the critical path.", "My projects are always late even though each task estimate seemed right.", "Give me three small projects to plan into milestones with estimates.", "Review my project plan for tasks that are too big, missing dependencies and single-point estimates.")
}
D130 = {"id": "debug-130", "slug": "dependency-order", "lesson": "lesson-130", "level": 6, "category": "Planning", "title": "The schedule starts tasks too early", "env": "worker",
 "problem": "The schedule says the UI can start on day 2, but it depends on the API, which only finishes on day 5.",
 "reproduce": ["Press **Run Code**.", "Check the start of ui against the finish of api.", "Look at the order tasks are processed in."],
 "expected": "db 0-1\napi 1-5\nui 5-8", "actual": "ui starts before api finishes",
 "broken": """
  const tasks = [{ id: "ui", days: 3, after: ["api"] }, { id: "db", days: 1, after: [] }, { id: "api", days: 4, after: ["db"] }];
  const finish = {};
  const out = [];
  for (const t of tasks) {
    const start = Math.max(0, ...t.after.map((a) => finish[a] ?? 0));
    finish[t.id] = start + t.days;
    out.push([t.id, start, finish[t.id]]);
  }
  out.sort((a, b) => a[1] - b[1]).forEach(([id, s, f]) => console.log(id + " " + s + "-" + f));
 """,
 "fixed": """
  const tasks = [{ id: "ui", days: 3, after: ["api"] }, { id: "db", days: 1, after: [] }, { id: "api", days: 4, after: ["db"] }];
  const byId = new Map(tasks.map((t) => [t.id, t]));
  const finish = {};
  const calc = (id) => finish[id] ?? (finish[id] = Math.max(0, ...byId.get(id).after.map(calc)) + byId.get(id).days);
  const out = tasks.map((t) => [t.id, calc(t.id) - t.days, calc(t.id)]);
  out.sort((a, b) => a[1] - b[1]).forEach(([id, s, f]) => console.log(id + " " + s + "-" + f));
 """,
 "hints": ["What is finish.api when ui is processed?", "ui comes first in the list, so api has no finish yet and ?? 0 hides that.", "Compute dependencies first (recursively) instead of relying on list order."],
 "tests": [{"name": "Dependencies respected", "kind": "output", "expect": ["db 0-1", "api 1-5", "ui 5-8"]}],
 "rootCause": "Tasks were processed in list order, and a missing dependency finish defaulted to 0, so ui was scheduled before api had been calculated.",
 "prevention": ["Order tasks topologically or compute recursively.", "Fail loudly on unknown or uncalculated dependencies instead of defaulting to 0.", "Check that every task starts after all its dependencies finish."]}

if __name__ == "__main__":
    for L in (L126, L127, L128, L129, L130): write_lesson(L)
    for D in (D126, D127, D128, D129, D130): write_debug(D)
    print("module 26 written")
