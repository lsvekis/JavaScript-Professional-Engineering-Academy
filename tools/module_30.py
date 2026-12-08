"""Module 30 · Professional Portfolio Development (Lessons 146–150)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR
from lv3 import DEX

PORT_NOTE = "This module is the capstone: you choose, build, test, document and present one complete application. The code here gives you working tools for each step (scoring ideas, wiring layers, checking quality, generating docs, planning a demo) that you can reuse on your own project."

# ------------------------------------------------------------------ Lesson 146
L146 = {
 "number": 146,
 "openingQuestion": "A reviewer spends a few minutes on your portfolio. Which single project will show them, quickly and convincingly, that you can engineer a real application?",
 "objective": "Select a portfolio project: generate ideas from real problems, score them on value, skills shown and feasibility, define a minimum viable scope, and plan which professional skills the project will demonstrate.",
 "prerequisites": ["lesson-145"], "estimatedMinutes": 45, "skills": ["portfolio", "project-selection"],
 "starter": {"code": "const ideas = [\n  { name: \"Another to-do app\", realUser: false, skills: 2, weeks: 1 },\n  { name: \"Booking system for a local studio\", realUser: true, skills: 7, weeks: 6 },\n  { name: \"Social network clone\", realUser: false, skills: 8, weeks: 30 }\n];\nfor (const i of ideas) console.log(i.name.padEnd(34), i.realUser ? \"real user\" : \"no user  \", i.skills + \" skills\", i.weeks + \" weeks\");\n",
  "note": PORT_NOTE},
 "beginner": [
  "A strong portfolio project solves a **real problem** for real or realistic users, not a copy of a tutorial.",
  "It should show the **skills** employers look for: a clean interface, data handling, tests, error handling, accessibility and clear documentation.",
  "It must be **finishable**. A complete, polished small application beats an impressive half-built one.",
  "Write a one-paragraph **pitch**: who it is for, what problem it solves and what the first version does."
 ],
 "professional": [
  "Score ideas against explicit criteria (user value, skills demonstrated, feasibility, originality) and be honest about time.",
  "Define an **MVP** (minimum viable product): the smallest set of features that solves the core problem end to end. List what is explicitly out of scope.",
  "Map features to skills so the project shows breadth: state management, an API or storage layer, validation, testing, accessibility, deployment.",
  "Prefer a domain you understand or can interview users about; real constraints make better engineering stories."
 ],
 "definitions": [
  {"term": "Portfolio project", "definition": "A complete application built to demonstrate your engineering skills to others."},
  {"term": "Minimum viable product", "definition": "The smallest version that solves the core problem end to end."},
  {"term": "Scope", "definition": "The agreed set of features in and out of a version."},
  {"term": "Weighted scoring", "definition": "Rating options on several criteria with weights to compare them fairly."},
  {"term": "Pitch", "definition": "A short statement of who a product is for, the problem and the solution."}
 ],
 "visual": {"object": "object-098", "title": "Application architecture designer", "caption": "Sketch the components of your candidate project and see which skills each one shows."},
 "examples": [
  EX("score", "Weighted scoring of ideas", "Rate each idea from 1 to 5 on four criteria with weights, then rank.", """
    const weights = { value: 3, skills: 3, feasible: 2, original: 1 };
    const ideas = [
      { name: "Studio booking system", value: 5, skills: 5, feasible: 4, original: 3 },
      { name: "Recipe cost calculator", value: 4, skills: 3, feasible: 5, original: 3 },
      { name: "Video streaming clone", value: 2, skills: 5, feasible: 1, original: 1 },
      { name: "Volunteer shift planner", value: 5, skills: 4, feasible: 4, original: 4 }
    ];
    const max = Object.values(weights).reduce((s, w) => s + w * 5, 0);
    const scored = ideas.map((i) => ({ name: i.name, score: Object.entries(weights).reduce((s, [k, w]) => s + w * i[k], 0) }))
      .sort((a, b) => b.score - a.score);
    for (const s of scored) console.log(String(s.score).padStart(2) + "/" + max, s.name);
   """, ["41/45 Studio booking system", "39/45 Volunteer shift planner", "34/45 Recipe cost calculator", "24/45 Video streaming clone"], ["Picking the most impressive-sounding idea without scoring feasibility."], "Add a 'learning' criterion with weight 2 and see whether the ranking changes.", ["weighted scoring", "decision making"], "portfolio", "project selection", difficulty="beginner"),
  EX("mvp", "Cutting a feature list to an MVP", "Keep features on the core path; fit them into the time budget.", """
    const features = [
      { name: "Browse classes", core: true, days: 3 },
      { name: "Book a place", core: true, days: 4 },
      { name: "Cancel a booking", core: true, days: 2 },
      { name: "Waiting list", core: false, days: 3 },
      { name: "Payments", core: false, days: 8 },
      { name: "Admin timetable editor", core: true, days: 5 },
      { name: "Mobile app", core: false, days: 30 }
    ];
    const budget = 15;
    const mvp = features.filter((f) => f.core);
    const used = mvp.reduce((s, f) => s + f.days, 0);
    console.log("MVP:", mvp.map((f) => f.name).join(", "));
    console.log("days:", used, "of", budget, used <= budget ? "(fits)" : "(cut more)");
    console.log("later:", features.filter((f) => !f.core).map((f) => f.name).join(", "));
   """, ["MVP: Browse classes, Book a place, Cancel a booking, Admin timetable editor", "days: 14 of 15 (fits)", "later: Waiting list, Payments, Mobile app"], ["Putting payments in version 1 and never finishing."], "Move the waiting list into the MVP and see whether it still fits.", ["MVP", "scope"], "portfolio", "planning", difficulty="beginner"),
  EX("skills-map", "Mapping features to skills", "Check the project demonstrates every skill area you want to show.", """
    const wanted = ["ui", "state", "storage", "api", "validation", "testing", "a11y", "deploy"];
    const features = {
      "Browse classes": ["ui", "state", "api"],
      "Book a place": ["ui", "validation", "storage", "api"],
      "Admin editor": ["ui", "validation", "a11y"],
      "CI pipeline": ["testing", "deploy"]
    };
    const covered = new Set(Object.values(features).flat());
    for (const skill of wanted) console.log((covered.has(skill) ? "✓ " : "✗ ") + skill);
    console.log("coverage:", [...covered].filter((s) => wanted.includes(s)).length + "/" + wanted.length);
   """, ["✓ ui", "✓ state", "✓ storage", "✓ api", "✓ validation", "✓ testing", "✓ a11y", "✓ deploy", "coverage: 8/8"], ["Building five UI screens and no tests, storage or deployment."], "Remove the CI pipeline and see which skills disappear.", ["skills mapping", "portfolio"], "portfolio", "planning", difficulty="beginner"),
  EX("pitch", "Writing and checking a pitch", "A pitch names the user, the problem and the first version, in under 60 words.", """
    const pitch = "ClassBook helps small fitness studios replace paper sign-up sheets. Members see the week's classes and book or cancel a place from their phone; staff edit the timetable and see who is coming. Version 1 covers browsing, booking, cancelling and the admin timetable.";
    const words = pitch.split(/\\s+/).length;
    const checks = { "names the user": /studios|members|staff/i.test(pitch), "states the problem": /replace|instead of|without/i.test(pitch), "defines version 1": /version 1|v1|first version/i.test(pitch), "under 60 words": words < 60 };
    for (const [k, v] of Object.entries(checks)) console.log(v ? "✓" : "✗", k);
    console.log(words, "words");
   """, ["✓ names the user", "✓ states the problem", "✓ defines version 1", "✓ under 60 words", "42 words"], ["A pitch that lists technologies but never says who it helps."], "Write a pitch for your own idea and run the checks.", ["pitch", "communication"], "portfolio", "project selection", difficulty="beginner")
 ],
 "exercises": [
  {"type": "A", "slug": "budget-overflow", "title": "The project that cannot finish", "objective": "See how scope exceeds the time available and cut it.",
   "starter": """
    const features = [["auth", 5], ["catalogue", 4], ["cart", 4], ["payments", 8], ["reviews", 5], ["recommendations", 10]];
    const weeksAvailable = 4, daysPerWeek = 5;
    const needed = features.reduce((s, [, d]) => s + d, 0);
    console.log("need", needed, "days, have", weeksAvailable * daysPerWeek);
   """,
   "prediction": {"question": "What is printed?", "options": ["need 36 days, have 20", "need 20 days, have 36", "need 36 days, have 4", "An error"], "answer": 0, "explanation": "5+4+4+8+5+10 = 36 days of work, but 4 weeks × 5 days = 20."},
   "instructions": ["Predict, then run.", "Remove features (keep catalogue and cart) until needed is at most 20, and print `fits` on a new line when it does.", "Press **Run Tests**."],
   "sampleInput": "six features", "expectedOutput": "need 18 days, have 20\nfits",
   "hints": ["Payments and recommendations are the biggest.", "Keep auth, catalogue, cart and reviews: 18 days.", "if (needed <= 20) console.log(\"fits\");"],
   "solution": """
    const features = [["auth", 5], ["catalogue", 4], ["cart", 4], ["reviews", 5]];
    const weeksAvailable = 4, daysPerWeek = 5;
    const needed = features.reduce((s, [, d]) => s + d, 0);
    console.log("need", needed, "days, have", weeksAvailable * daysPerWeek);
    if (needed <= weeksAvailable * daysPerWeek) console.log("fits");
   """,
   "tests": [{"name": "Prints fits", "kind": "check", "code": "return /console\\.log\\(\"fits\"\\)/.test(__jspa.source);"}, {"name": "Core kept", "kind": "value", "expr": "features.some(([n]) => n === \"catalogue\") && features.some(([n]) => n === \"cart\")", "expect": True}, {"name": "Within budget", "kind": "value", "expr": "needed <= 20", "expect": True}]},
  {"type": "B", "slug": "rank-ideas", "title": "Rank project ideas", "objective": "Write a weighted ranking function with a feasibility veto.",
   "starter": """
    // rank(ideas, weights) returns names sorted by weighted score (highest first; ties by name A-Z).
    // Any idea with feasible below 2 is excluded (it cannot be finished).
    const weights = { value: 3, skills: 2, feasible: 2 };
    const ideas = [
      { name: "Budget tracker", value: 3, skills: 3, feasible: 5 },
      { name: "Clinic booking", value: 5, skills: 4, feasible: 3 },
      { name: "Search engine", value: 4, skills: 5, feasible: 1 },
      { name: "Allotment planner", value: 4, skills: 3, feasible: 4 }
    ];
    console.log(rank(ideas, weights));
   """,
   "instructions": ["Write `rank(ideas, weights)`.", "Press **Run Tests**."],
   "sampleInput": "four ideas", "expectedOutput": "[\"Clinic booking\", \"Allotment planner\", \"Budget tracker\"]",
   "hints": ["Filter out feasible < 2 first.", "score = sum of weights[k] * idea[k].", "Sort by score, then name.localeCompare."],
   "solution": """
    function rank(ideas, weights) {
      const score = (i) => Object.entries(weights).reduce((s, [k, w]) => s + w * i[k], 0);
      return ideas.filter((i) => i.feasible >= 2)
        .map((i) => ({ name: i.name, score: score(i) }))
        .sort((a, b) => b.score - a.score || a.name.localeCompare(b.name))
        .map((i) => i.name);
    }
    const weights = { value: 3, skills: 2, feasible: 2 };
    const ideas = [
      { name: "Budget tracker", value: 3, skills: 3, feasible: 5 },
      { name: "Clinic booking", value: 5, skills: 4, feasible: 3 },
      { name: "Search engine", value: 4, skills: 5, feasible: 1 },
      { name: "Allotment planner", value: 4, skills: 3, feasible: 4 }
    ];
    console.log(rank(ideas, weights));
   """,
   "tests": [{"name": "Ranks ideas", "kind": "output", "expect": ["[\"Clinic booking\", \"Allotment planner\", \"Budget tracker\"]"]},
             {"name": "Ties by name", "kind": "value", "expr": "rank([{ name: \"B\", value: 1, feasible: 2 }, { name: \"A\", value: 1, feasible: 2 }], { value: 1 }).join()", "expect": "A,B"}]},
  {"type": "C", "slug": "project-brief", "title": "A project brief generator", "objective": "Validate a project plan and produce a brief with scope, skills and risks.",
   "starter": """
    // brief(plan) where plan = { name, user, problem, features: [{ name, days, mvp }], weeks, skills: [] }
    // Validation (throw Error with the first problem): "name is required", "user is required", "problem is required",
    //   "no MVP features".
    // Returns lines:
    //   "<name>: for <user>"
    //   "Problem: <problem>"
    //   "MVP: <mvp feature names joined ', '> (<mvp days> days)"
    //   "Later: <non-mvp names joined ', '>"   (only when there are any)
    //   "Skills: <skills joined ', '>"
    //   "Risk: MVP needs <days> days but only <weeks * 5> are available"  (only when mvp days > weeks * 5)
    //   "Risk: fewer than 5 skills shown"  (only when skills.length < 5)
    const plan = { name: "ShiftMate", user: "volunteer coordinators", problem: "shift rotas live in group chats and get lost",
      features: [{ name: "rota view", days: 4, mvp: true }, { name: "sign up", days: 5, mvp: true }, { name: "swap shifts", days: 6, mvp: true }, { name: "SMS reminders", days: 4, mvp: false }],
      weeks: 3, skills: ["ui", "state", "storage", "testing"] };
    console.log(brief(plan).join("\\n"));
    try { brief({ ...plan, features: [{ name: "x", days: 1, mvp: false }] }); } catch (e) { console.log(e.message); }
   """,
   "instructions": ["Write `brief(plan)`.", "Press **Run Tests**."],
   "sampleInput": "one plan", "expectedOutput": "ShiftMate: for volunteer coordinators\nProblem: shift rotas live in group chats and get lost\nMVP: rota view, sign up, swap shifts (15 days)\nLater: SMS reminders\nSkills: ui, state, storage, testing\nRisk: fewer than 5 skills shown\nno MVP features",
   "hints": ["Check name, user, problem in a loop.", "Split features with filter on mvp.", "15 days fits 3 × 5 = 15, so there is no time risk."],
   "solution": """
    function brief(plan) {
      for (const k of ["name", "user", "problem"]) if (!plan[k]) throw new Error(k + " is required");
      const mvp = plan.features.filter((f) => f.mvp), later = plan.features.filter((f) => !f.mvp);
      if (!mvp.length) throw new Error("no MVP features");
      const days = mvp.reduce((s, f) => s + f.days, 0);
      const lines = [plan.name + ": for " + plan.user, "Problem: " + plan.problem, "MVP: " + mvp.map((f) => f.name).join(", ") + " (" + days + " days)"];
      if (later.length) lines.push("Later: " + later.map((f) => f.name).join(", "));
      lines.push("Skills: " + plan.skills.join(", "));
      if (days > plan.weeks * 5) lines.push("Risk: MVP needs " + days + " days but only " + plan.weeks * 5 + " are available");
      if (plan.skills.length < 5) lines.push("Risk: fewer than 5 skills shown");
      return lines;
    }
    const plan = { name: "ShiftMate", user: "volunteer coordinators", problem: "shift rotas live in group chats and get lost",
      features: [{ name: "rota view", days: 4, mvp: true }, { name: "sign up", days: 5, mvp: true }, { name: "swap shifts", days: 6, mvp: true }, { name: "SMS reminders", days: 4, mvp: false }],
      weeks: 3, skills: ["ui", "state", "storage", "testing"] };
    console.log(brief(plan).join("\\n"));
    try { brief({ ...plan, features: [{ name: "x", days: 1, mvp: false }] }); } catch (e) { console.log(e.message); }
   """,
   "tests": [{"name": "Writes the brief", "kind": "output", "expect": ["ShiftMate: for volunteer coordinators\nProblem: shift rotas live in group chats and get lost\nMVP: rota view, sign up, swap shifts (15 days)\nLater: SMS reminders\nSkills: ui, state, storage, testing\nRisk: fewer than 5 skills shown", "no MVP features"]},
             {"name": "Time risk", "kind": "value", "expr": "brief({ name: \"a\", user: \"b\", problem: \"c\", features: [{ name: \"f\", days: 9, mvp: true }], weeks: 1, skills: [1, 2, 3, 4, 5] }).at(-1)", "expect": "Risk: MVP needs 9 days but only 5 are available"},
             {"name": "Missing user", "kind": "value", "expr": "(() => { try { brief({ name: \"a\", features: [] }); } catch (e) { return e.message; } })()", "expect": "user is required"}]}
 ],
 "prediction": {"code": "const ideas = [{ n: \"A\", s: 30 }, { n: \"B\", s: 42 }, { n: \"C\", s: 42 }];\nconst best = ideas.reduce((a, b) => (b.s > a.s ? b : a));\nconsole.log(best.n);\n", "question": "What is printed?", "options": ["A", "B", "C", "B,C"], "answer": 1, "explanation": "C's score is not greater than B's, so the first highest (B) is kept."},
 "debugging": "debug-146",
 "scenario": {"title": "Choosing a project that got an interview", "text": "A learner had three ideas: a chat app clone, a weather widget and a booking tool for their parent's dance school. Scoring them showed the booking tool had a real user, covered eight skill areas and fitted six weeks. In an interview, the story of the waiting-list bug found by a real teacher was what the hiring manager asked about most.", "code": "const ideas = 3, chosenSkills = 8, weeks = 6;\nconsole.log(\"chosen project shows \" + chosenSkills + \" skills in \" + weeks + \" weeks\");\n"},
 "quiz": [
  Q("q-146-1", "Concept", "What makes a strong portfolio project?", ["A tutorial copy", "A complete app solving a real problem that shows several engineering skills", "The most features", "A popular framework"], 1, ["Shows little.", "Correct.", "Not if unfinished.", "Not by itself."]),
  Q("q-146-2", "Concept", "What is an MVP?", ["The most valuable programmer", "The smallest version that solves the core problem end to end", "A prototype with no code", "The final release"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-146-3", "Concept", "Why score feasibility?", ["To pick easy projects", "Because an unfinished project shows less than a finished small one", "Reviewers ask", "It is required"], 1, ["Not exactly.", "Correct.", "Not why.", "No."]),
  Q("q-146-4", "Identify the bug", "Your plan's MVP has 40 days of work and you have 15. What do you do?", ["Work faster", "Cut to the core path and move the rest to 'later'", "Skip tests", "Start anyway"], 1, ["Unrealistic.", "Correct.", "Lowers quality.", "Risky."]),
  Q("q-146-5", "Compare two solutions", "A social network clone or a booking tool for a real local business?", ["Clone", "Booking tool with a real user", "Both at once", "Neither"], 1, ["Huge, unoriginal.", "Correct.", "Too much.", "No."]),
  Q("q-146-6", "Concept", "What should a pitch contain?", ["The tech stack only", "Who it is for, the problem and what version 1 does", "Your CV", "Screenshots"], 1, ["Not enough.", "Correct.", "No.", "Later."])
 ],
 "summary": ["Choose a real problem with a real or realistic user.", "Score ideas on value, skills, feasibility and originality.", "Define an MVP that fits the time.", "Map features to the skills you want to show."],
 "relatedProject": "project-60", "next": "lesson-147",
 "prompts": PR("selecting a portfolio project", "Explain choosing a portfolio project using choosing a dish to cook for a competition, as the analogy.", "Give me five project ideas and ask me to score and rank them.", "I keep starting projects and never finishing them.", "Give me three portfolio ideas with an MVP and skills map for each.", "Review my project plan for unrealistic scope, missing skills and a vague pitch.")
}
D146 = {"id": "debug-146", "slug": "score-strings", "lesson": "lesson-146", "level": 6, "category": "Portfolio", "title": "The ranking puts the weakest idea first", "env": "worker",
 "problem": "Scores were read from a form and the ranking now puts the idea with the lowest total first.",
 "reproduce": ["Press **Run Code**.", "Print each total.", "Check the types of the scores."],
 "expected": "Clinic booking 12\nBudget tracker 9\nNotes app 6", "actual": "Notes app 222 …",
 "broken": """
  const ideas = [{ name: "Budget tracker", scores: ["3", "3", "3"] }, { name: "Clinic booking", scores: ["5", "4", "3"] }, { name: "Notes app", scores: ["2", "2", "2"] }];
  const totals = ideas.map((i) => ({ name: i.name, total: i.scores.reduce((s, x) => s + x, "") }));
  totals.sort((a, b) => b.total.localeCompare(a.total)).forEach((t) => console.log(t.name, t.total));
 """,
 "fixed": """
  const ideas = [{ name: "Budget tracker", scores: ["3", "3", "3"] }, { name: "Clinic booking", scores: ["5", "4", "3"] }, { name: "Notes app", scores: ["2", "2", "2"] }];
  const totals = ideas.map((i) => ({ name: i.name, total: i.scores.reduce((s, x) => s + Number(x), 0) }));
  totals.sort((a, b) => b.total - a.total).forEach((t) => console.log(t.name, t.total));
 """,
 "hints": ["What is \"3\" + \"3\"?", "The scores are strings, so reduce concatenates them and sort compares text.", "Convert with Number and sort numerically."],
 "tests": [{"name": "Numeric ranking", "kind": "output", "expect": ["Clinic booking 12", "Budget tracker 9", "Notes app 6"]}],
 "rootCause": "Scores from form fields were strings, so the totals were concatenated text (\"543\", \"333\", \"222\") and sorted as text.",
 "prevention": ["Convert form input to numbers at the boundary.", "Validate numeric fields.", "Test rankings with known totals."]}

# ------------------------------------------------------------------ Lesson 147
L147 = {
 "number": 147,
 "openingQuestion": "You have a plan, a design and a skills list. How do you turn them into a working application without getting lost in one layer while the others are missing?",
 "objective": "Build a complete application in vertical slices: wire UI, state, services and storage for one feature end to end, then repeat; keep layers separate, handle errors and loading states, and commit working increments.",
 "prerequisites": ["lesson-146", "lesson-133"], "estimatedMinutes": 60, "skills": ["portfolio", "full-application"],
 "starter": {"code": "const slices = [\n  { feature: \"browse classes\", ui: true, service: true, storage: true, tests: true },\n  { feature: \"book a place\", ui: true, service: true, storage: false, tests: false },\n  { feature: \"cancel\", ui: false, service: false, storage: false, tests: false }\n];\nfor (const s of slices) {\n  const done = [\"ui\", \"service\", \"storage\", \"tests\"].filter((k) => s[k]).length;\n  console.log(s.feature.padEnd(15), \"█\".repeat(done) + \"░\".repeat(4 - done), done === 4 ? \"shippable\" : \"in progress\");\n}\n",
  "note": PORT_NOTE},
 "beginner": [
  "A **vertical slice** is one feature built through every layer: the screen, the state, the business rules and the storage. When it is done, a user can actually use it.",
  "Build the first slice end to end before starting the second. You find integration problems early, and you always have something that works.",
  "Keep the **layers** you learned: UI renders state and handles events; services hold rules; repositories store data.",
  "**Commit** after each small working step with a clear message, so you can always go back."
 ],
 "professional": [
  "Design the **state** shape first (what the screen needs), then the service functions that change it; the UI becomes a thin view.",
  "Every async action has three visible states: **loading**, **success** and **error**. Users should always know which one they are in.",
  "Add tests as you build each slice; untested slices become risky to change once the next slice depends on them.",
  "Keep a short **decision log** and a list of known issues as you go; they become your README and interview stories."
 ],
 "definitions": [
  {"term": "Vertical slice", "definition": "A feature implemented through all layers so it works end to end."},
  {"term": "Integration", "definition": "Connecting separately built parts so they work together."},
  {"term": "Loading state", "definition": "What the interface shows while an operation is in progress."},
  {"term": "Increment", "definition": "A small, working, committed step of progress."},
  {"term": "Decision log", "definition": "A running record of significant choices and their reasons."}
 ],
 "visual": {"object": "object-098", "title": "Application architecture designer", "caption": "Follow one feature through the UI, service and data layers of a complete app."},
 "examples": [
  EX("slice", "One complete slice", "Repository, service and a view function for 'book a class', wired together.", """
    // data
    function createClassRepo() {
      const classes = new Map([[1, { id: 1, title: "Yoga", capacity: 2, booked: [] }], [2, { id: 2, title: "Spin", capacity: 10, booked: [] }]]);
      return { get: (id) => classes.get(id), save: (c) => classes.set(c.id, c), all: () => [...classes.values()] };
    }
    // service
    function createBookingService(repo) {
      return {
        book(classId, member) {
          const c = repo.get(classId);
          if (!c) return { ok: false, error: "No such class" };
          if (c.booked.includes(member)) return { ok: false, error: "Already booked" };
          if (c.booked.length >= c.capacity) return { ok: false, error: c.title + " is full" };
          repo.save({ ...c, booked: [...c.booked, member] });
          return { ok: true };
        },
        list: () => repo.all().map((c) => ({ title: c.title, left: c.capacity - c.booked.length }))
      };
    }
    // view (here as text; in the app this renders HTML)
    const view = (list, message) => list.map((c) => c.title + ": " + c.left + " left").join(" | ") + (message ? "  [" + message + "]" : "");
    const service = createBookingService(createClassRepo());
    for (const [id, who] of [[1, "ada"], [1, "ada"], [1, "sam"], [1, "zoe"]]) {
      const r = service.book(id, who);
      console.log(view(service.list(), r.ok ? who + " booked" : r.error));
    }
   """, ["Yoga: 1 left | Spin: 10 left  [ada booked]", "Yoga: 1 left | Spin: 10 left  [Already booked]", "Yoga: 0 left | Spin: 10 left  [sam booked]", "Yoga: 0 left | Spin: 10 left  [Yoga is full]"], ["Building every screen first and discovering at the end that the data model cannot support them."], "Add a cancel(classId, member) slice through the same layers.", ["vertical slices", "layers"], "portfolio", "class booking", difficulty="advanced"),
  EX("async-states", "Loading, success and error states", "A tiny state machine for an async action.", """
    function createLoader(fetcher) {
      let state = { status: "idle", data: null, error: null };
      const listeners = [];
      const set = (next) => { state = { ...state, ...next }; listeners.forEach((fn) => fn(state)); };
      return {
        subscribe: (fn) => listeners.push(fn),
        async load() {
          set({ status: "loading", error: null });
          try { set({ status: "success", data: await fetcher() }); }
          catch (e) { set({ status: "error", error: e.message }); }
        }
      };
    }
    const render = (s) => console.log(s.status === "loading" ? "Loading…" : s.status === "error" ? "Could not load: " + s.error + " [Try again]" : s.data.length + " classes");
    const ok = createLoader(async () => ["Yoga", "Spin", "Pilates"]);
    ok.subscribe(render);
    const failing = createLoader(async () => { throw new Error("offline"); });
    failing.subscribe(render);
    ok.load().then(() => failing.load());
   """, ["Loading…", "3 classes", "Loading…", "Could not load: offline [Try again]"], ["Showing an empty list while loading, so users think there is no data."], "Add an 'empty' status when the data array has no items.", ["async UI states", "state machines"], "portfolio", "class list", difficulty="intermediate"),
  DEX("full-ui", "Wiring the slice to the page", "Render from state, handle events with delegation and announce results.", """
    <ul id="classes"></ul>
    <p id="status" aria-live="polite"></p>
   """, """
    const state = { classes: [{ id: 1, title: "Yoga", left: 1 }, { id: 2, title: "Spin", left: 0 }], message: "" };
    const list = document.getElementById("classes");
    const status = document.getElementById("status");
    function render() {
      list.replaceChildren(...state.classes.map((c) => {
        const li = document.createElement("li");
        const button = Object.assign(document.createElement("button"), { textContent: c.left ? "Book " + c.title : c.title + " (full)", disabled: c.left === 0 });
        button.dataset.id = c.id;
        li.append(button);
        return li;
      }));
      status.textContent = state.message;
    }
    list.addEventListener("click", (e) => {
      const id = Number(e.target.closest("button")?.dataset.id);
      const c = state.classes.find((x) => x.id === id);
      if (!c || c.left === 0) return;
      c.left -= 1;
      state.message = "Booked " + c.title;
      render();
    });
    render();
    list.querySelector("button").click();
    console.log([...list.querySelectorAll("button")].map((b) => b.textContent + (b.disabled ? " [disabled]" : "")));
    console.log(status.textContent);
   """, ["[\"Yoga (full) [disabled]\", \"Spin (full) [disabled]\"]", "Booked Yoga"], ["Changing the DOM directly in handlers and letting it drift from the state."], "Add a 'Cancel' button for booked classes.", ["rendering from state", "event delegation"], "portfolio", "class booking", difficulty="advanced"),
  EX("commits", "Small commits with clear messages", "Check a commit history for size and message quality.", """
    const commits = [
      { msg: "feat: list classes from repository", files: 3, lines: 80 },
      { msg: "wip", files: 14, lines: 1200 },
      { msg: "test: booking service rules", files: 1, lines: 60 },
      { msg: "fix stuff", files: 6, lines: 300 },
      { msg: "feat: book a class end to end", files: 4, lines: 140 }
    ];
    for (const c of commits) {
      const issues = [];
      if (!/^(feat|fix|test|docs|refactor|chore)(\\(.+\\))?: .{8,}/.test(c.msg)) issues.push("unclear message");
      if (c.lines > 400) issues.push("too large to review");
      console.log((issues.length ? "✗ " : "✓ ") + c.msg + (issues.length ? " (" + issues.join(", ") + ")" : ""));
    }
   """, ["✓ feat: list classes from repository", "✗ wip (unclear message, too large to review)", "✓ test: booking service rules", "✗ fix stuff (unclear message)", "✓ feat: book a class end to end"], ["Committing a week of work as 'wip' with 1,200 changed lines."], "Rewrite the two bad messages so they pass.", ["git commits", "incremental delivery"], "portfolio", "version control", difficulty="beginner")
 ],
 "exercises": [
  {"type": "A", "slug": "missing-loading", "title": "The empty screen", "objective": "Show a loading state while data loads.",
   "starter": """
    const screen = [];
    let classes = [];
    const render = () => screen.push(classes.length ? classes.join(", ") : "No classes this week");
    render();                                                   // before data arrives
    Promise.resolve(["Yoga", "Spin"]).then((data) => { classes = data; render(); console.log(screen); });
   """,
   "prediction": {"question": "What is printed?", "options": ["[\"Yoga, Spin\"]", "[\"No classes this week\", \"Yoga, Spin\"]", "[\"Loading…\", \"Yoga, Spin\"]", "[]"], "answer": 1, "explanation": "Before data arrives the list is empty, so the user is told there are no classes, which is wrong."},
   "instructions": ["Predict, then run.", "Add a `loading` variable (true at first) and render `Loading…` while it is true; set it to false when data arrives.", "Press **Run Tests**."],
   "sampleInput": "one load", "expectedOutput": "[\"Loading…\", \"Yoga, Spin\"]",
   "hints": ["let loading = true;", "Check loading first in render.", "Set loading = false before the second render."],
   "solution": """
    const screen = [];
    let classes = [];
    let loading = true;
    const render = () => screen.push(loading ? "Loading…" : classes.length ? classes.join(", ") : "No classes this week");
    render();
    Promise.resolve(["Yoga", "Spin"]).then((data) => { classes = data; loading = false; render(); console.log(screen); });
   """,
   "tests": [{"name": "Loading then data", "kind": "output", "expect": ["[\"Loading…\", \"Yoga, Spin\"]"]}]},
  {"type": "B", "slug": "notes-slice", "title": "A notes slice", "objective": "Build repository, service and view for one feature.",
   "starter": """
    // createNotesApp() returns { add(text), toggle(id), view() }:
    //   add: trims text; empty text returns "Note cannot be empty", otherwise stores { id, text, done: false } (ids 1, 2, ...) and returns "Added #<id>"
    //   toggle: flips done, returns "Toggled #<id>" or "No note #<id>"
    //   view: returns lines "[x] <text>" or "[ ] <text>", open notes first, then done notes, each in id order
    const app = createNotesApp();
    console.log(app.add("  Buy chalk "), app.add(""), app.add("Book room"), app.toggle(1), app.toggle(9));
    console.log(app.view());
   """,
   "instructions": ["Write `createNotesApp()` with a repository object and a service inside it.", "Press **Run Tests**."],
   "sampleInput": "three adds and two toggles", "expectedOutput": "Added #1 Note cannot be empty Added #2 Toggled #1 No note #9\n[\"[ ] Book room\", \"[x] Buy chalk\"]",
   "hints": ["A Map for notes and a nextId counter.", "Sort a copy: (a, b) => a.done - b.done || a.id - b.id.", "Return strings from add and toggle."],
   "solution": """
    function createNotesApp() {
      const repo = { notes: new Map(), nextId: 1 };
      return {
        add(text) {
          const t = String(text).trim();
          if (!t) return "Note cannot be empty";
          const id = repo.nextId++;
          repo.notes.set(id, { id, text: t, done: false });
          return "Added #" + id;
        },
        toggle(id) {
          const n = repo.notes.get(id);
          if (!n) return "No note #" + id;
          n.done = !n.done;
          return "Toggled #" + id;
        },
        view() {
          return [...repo.notes.values()].sort((a, b) => a.done - b.done || a.id - b.id).map((n) => (n.done ? "[x] " : "[ ] ") + n.text);
        }
      };
    }
    const app = createNotesApp();
    console.log(app.add("  Buy chalk "), app.add(""), app.add("Book room"), app.toggle(1), app.toggle(9));
    console.log(app.view());
   """,
   "tests": [{"name": "Notes slice works", "kind": "output", "expect": ["Added #1 Note cannot be empty Added #2 Toggled #1 No note #9", "[\"[ ] Book room\", \"[x] Buy chalk\"]"]},
             {"name": "Independent apps", "kind": "value", "expr": "(() => { createNotesApp().add(\"x\"); return createNotesApp().view().length; })()", "expect": 0}]},
  {"type": "C", "slug": "inventory-app", "title": "A small inventory application", "objective": "Combine validation, a service with rules, an event log and a summary view into one working app.",
   "starter": """
    // createInventory() returns { addItem(sku, name, qty), adjust(sku, delta, reason), summary(), history(sku) }
    //   addItem: sku must match /^[A-Z]{3}-\\d{3}$/ else "Invalid SKU <sku>"; duplicate sku -> "Duplicate SKU <sku>";
    //            qty must be a whole number >= 0 else "Invalid quantity"; on success "Added <sku>"
    //   adjust: unknown sku -> "Unknown SKU <sku>"; reason required -> "Reason required";
    //           result below 0 -> "Not enough stock (<current>)"; on success "<sku> now <qty>"
    //   history(sku): array of "<delta with sign> <reason>" for that sku (adds count as "+<qty> initial")
    //   summary(): "<n> items, <total units> units, low stock: <skus with qty < 5 joined ', ' or 'none'>"
    const inv = createInventory();
    console.log(inv.addItem("MAT-001", "Yoga mat", 12), inv.addItem("mat-2", "Mat", 1), inv.addItem("BLK-002", "Block", 3), inv.addItem("MAT-001", "Mat", 1));
    console.log(inv.adjust("MAT-001", -9, "sold"), inv.adjust("BLK-002", -5, "sold"), inv.adjust("BLK-002", 10, ""), inv.adjust("BLK-002", 4, "delivery"));
    console.log(inv.summary());
    console.log(inv.history("MAT-001"));
   """,
   "instructions": ["Write `createInventory()`.", "Press **Run Tests**."],
   "sampleInput": "a short session", "expectedOutput": "Added MAT-001 Invalid SKU mat-2 Added BLK-002 Duplicate SKU MAT-001\nMAT-001 now 3 Not enough stock (3) Reason required BLK-002 now 7\n2 items, 10 units, low stock: MAT-001\n[\"+12 initial\", \"-9 sold\"]",
   "hints": ["Keep items in a Map and a log array of { sku, delta, reason }.", "Format deltas with (d > 0 ? \"+\" : \"\") + d.", "Validate in the order the comments list."],
   "solution": """
    function createInventory() {
      const items = new Map(), log = [];
      return {
        addItem(sku, name, qty) {
          if (!/^[A-Z]{3}-\\d{3}$/.test(sku)) return "Invalid SKU " + sku;
          if (items.has(sku)) return "Duplicate SKU " + sku;
          if (!Number.isInteger(qty) || qty < 0) return "Invalid quantity";
          items.set(sku, { sku, name, qty });
          log.push({ sku, delta: qty, reason: "initial" });
          return "Added " + sku;
        },
        adjust(sku, delta, reason) {
          const item = items.get(sku);
          if (!item) return "Unknown SKU " + sku;
          if (!reason) return "Reason required";
          if (item.qty + delta < 0) return "Not enough stock (" + item.qty + ")";
          item.qty += delta;
          log.push({ sku, delta, reason });
          return sku + " now " + item.qty;
        },
        history: (sku) => log.filter((e) => e.sku === sku).map((e) => (e.delta > 0 ? "+" : "") + e.delta + " " + e.reason),
        summary() {
          const all = [...items.values()];
          const low = all.filter((i) => i.qty < 5).map((i) => i.sku);
          return all.length + " items, " + all.reduce((s, i) => s + i.qty, 0) + " units, low stock: " + (low.length ? low.join(", ") : "none");
        }
      };
    }
    const inv = createInventory();
    console.log(inv.addItem("MAT-001", "Yoga mat", 12), inv.addItem("mat-2", "Mat", 1), inv.addItem("BLK-002", "Block", 3), inv.addItem("MAT-001", "Mat", 1));
    console.log(inv.adjust("MAT-001", -9, "sold"), inv.adjust("BLK-002", -5, "sold"), inv.adjust("BLK-002", 10, ""), inv.adjust("BLK-002", 4, "delivery"));
    console.log(inv.summary());
    console.log(inv.history("MAT-001"));
   """,
   "tests": [{"name": "Inventory session", "kind": "output", "expect": ["Added MAT-001 Invalid SKU mat-2 Added BLK-002 Duplicate SKU MAT-001", "MAT-001 now 3 Not enough stock (3) Reason required BLK-002 now 7", "2 items, 10 units, low stock: MAT-001", "[\"+12 initial\", \"-9 sold\"]"]},
             {"name": "Invalid quantity", "kind": "value", "expr": "createInventory().addItem(\"ABC-123\", \"x\", 1.5)", "expect": "Invalid quantity"},
             {"name": "Empty summary", "kind": "value", "expr": "createInventory().summary()", "expect": "0 items, 0 units, low stock: none"}]}
 ],
 "prediction": {"code": "let state = { status: \"idle\" };\nconst set = (s) => { state = { ...state, ...s }; };\nset({ status: \"loading\" });\nset({ data: [1, 2] });\nconsole.log(state.status, state.data.length);\n", "question": "What is printed?", "options": ["idle 2", "loading 2", "success 2", "loading undefined"], "answer": 1, "explanation": "The second update only adds data; status stays loading, a common bug when success is never set."},
 "debugging": "debug-147",
 "scenario": {"title": "Building in slices", "text": "A learner building a volunteer rota spent two weeks on screens before realising swaps needed a different data model. On their second attempt they built 'view my shifts' end to end in two days, then 'sign up', then 'swap'. Each slice had tests and a commit; when the swap rules changed, only the service and its tests needed editing.", "code": "const slices = [\"view shifts\", \"sign up\", \"swap\"];\nconsole.log(slices.length + \" working slices, each tested and committed\");\n"},
 "quiz": [
  Q("q-147-1", "Concept", "What is a vertical slice?", ["One layer completed for all features", "One feature built through every layer so it works end to end", "A CSS technique", "A test type"], 1, ["That is horizontal.", "Correct.", "No.", "No."]),
  Q("q-147-2", "Concept", "Why build the first slice end to end early?", ["It is faster to type", "Integration problems show up early and you always have something working", "Reviewers prefer it", "It avoids tests"], 1, ["No.", "Correct.", "Not the reason.", "No."]),
  Q("q-147-3", "Concept", "Which three states should an async action show?", ["Start, middle, end", "Loading, success, error", "On, off, unknown", "Draft, saved, deleted"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-147-4", "Identify the bug", "The page says 'No classes' for a second before the list appears. Fix?", ["Faster server", "Show a loading state until data arrives", "Hide the page", "Cache forever"], 1, ["Not reliable.", "Correct.", "No.", "No."]),
  Q("q-147-5", "Compare two solutions", "One big commit at the end, or small commits after each working step?", ["One big commit", "Small commits", "No commits", "Daily zip files"], 1, ["Hard to review or undo.", "Correct.", "No.", "No."]),
  Q("q-147-6", "Concept", "Where should a rule like 'a class cannot be overbooked' live?", ["In the button handler", "In the service layer", "In CSS", "In the README"], 1, ["Bypassable and untestable.", "Correct.", "No.", "No."])
 ],
 "summary": ["Build features as vertical slices through every layer.", "Keep UI, services and storage separate.", "Show loading, success and error states.", "Test each slice and commit small working increments."],
 "relatedProject": "project-60", "next": "lesson-148",
 "prompts": PR("building a complete application", "Explain vertical slices using building a house room by room versus wall by wall, as the analogy.", "Give me four feature plans and ask me to split them into slices.", "My project has lots of screens but nothing works end to end.", "Give me three features to build as complete slices with tests.", "Review my application structure for mixed layers, missing async states and oversized commits.")
}
D147 = {"id": "debug-147", "slug": "stale-render", "lesson": "lesson-147", "level": 6, "category": "Portfolio", "title": "The counter shows the old number", "env": "worker",
 "problem": "After booking, the class still shows the old number of places left until another action happens.",
 "reproduce": ["Press **Run Code**.", "Compare the state with what was rendered.", "Check when render is called."],
 "expected": "Yoga: 3 left\nYoga: 2 left", "actual": "Yoga: 3 left\nYoga: 3 left",
 "broken": """
  const state = { title: "Yoga", left: 3 };
  const screen = [];
  const render = () => screen.push(state.title + ": " + state.left + " left");
  function book() { render(); state.left -= 1; }
  render();
  book();
  console.log(screen.join("\\n"));
 """,
 "fixed": """
  const state = { title: "Yoga", left: 3 };
  const screen = [];
  const render = () => screen.push(state.title + ": " + state.left + " left");
  function book() { state.left -= 1; render(); }
  render();
  book();
  console.log(screen.join("\\n"));
 """,
 "hints": ["When does book render, before or after the change?", "It renders the old state, then changes it.", "Update state first, then render."],
 "tests": [{"name": "Shows the new state", "kind": "output", "expect": ["Yoga: 3 left\nYoga: 2 left"]}],
 "rootCause": "book() rendered before updating the state, so the screen always lagged one action behind.",
 "prevention": ["Always update state, then render.", "Centralise updates in a setState function that renders.", "Test the rendered output after each action."]}

# ------------------------------------------------------------------ Lesson 148
L148 = {
 "number": 148,
 "openingQuestion": "Your application works on your machine. How do you prove to yourself, and to a reviewer, that it is correct, robust and maintainable?",
 "objective": "Test and review a finished implementation: balance unit, integration and end-to-end tests, measure coverage meaningfully, review your own code with a checklist, run accessibility and performance checks, and track and fix the findings.",
 "prerequisites": ["lesson-147", "lesson-116", "lesson-120"], "estimatedMinutes": 55, "skills": ["portfolio", "quality-review"],
 "starter": {"code": "const suite = { unit: 48, integration: 12, e2e: 3 };\nconst total = Object.values(suite).reduce((s, n) => s + n, 0);\nfor (const [kind, n] of Object.entries(suite)) console.log(kind.padEnd(12), \"█\".repeat(Math.round(n / total * 30)), n);\n",
  "note": PORT_NOTE},
 "beginner": [
  "Test at different levels: many fast **unit** tests for rules, some **integration** tests for layers working together, a few **end-to-end** tests for the main user journeys.",
  "**Coverage** shows which lines ran during tests. Low coverage shows gaps; high coverage does not prove the tests check the right things.",
  "**Review** your own code as if someone else wrote it: read the diff, run it, try to break it.",
  "Write down what you find, fix the important things, and note what you decided not to fix and why."
 ],
 "professional": [
  "Test the **unhappy paths**: invalid input, network failures, empty states, double clicks, slow responses.",
  "Use a **review checklist**: naming, duplication, error handling, security (input, output encoding, secrets), accessibility, performance, documentation.",
  "Run automated audits (accessibility, Lighthouse-style performance, dependency vulnerabilities) and include the results in your README.",
  "Ask someone else to review or use the app: fresh eyes find the assumptions you no longer see."
 ],
 "definitions": [
  {"term": "Test pyramid", "definition": "A balance of many unit tests, fewer integration tests and few end-to-end tests."},
  {"term": "End-to-end test", "definition": "A test that drives the whole application the way a user would."},
  {"term": "Code coverage", "definition": "The share of code executed by a test run."},
  {"term": "Self-review", "definition": "Reviewing your own changes critically before asking others."},
  {"term": "Finding", "definition": "A recorded issue from a review or audit, with a severity and an owner."}
 ],
 "visual": {"object": "object-092", "title": "Test coverage explorer", "caption": "See which lines and branches your tests reach, and which important paths they miss."},
 "examples": [
  EX("pyramid", "Checking the test pyramid", "Warn when the shape is inverted (many slow tests, few fast ones).", """
    function pyramid(suite) {
      const { unit, integration, e2e } = suite;
      const total = unit + integration + e2e;
      const shape = unit >= integration && integration >= e2e ? "pyramid" : "inverted or uneven";
      const time = (unit * 0.01 + integration * 0.3 + e2e * 5).toFixed(1);
      return shape + ", " + total + " tests, about " + time + " s";
    }
    console.log(pyramid({ unit: 120, integration: 25, e2e: 4 }));
    console.log(pyramid({ unit: 10, integration: 15, e2e: 40 }));
   """, ["pyramid, 149 tests, about 28.7 s", "inverted or uneven, 65 tests, about 204.6 s"], ["Testing every rule through the browser, so the suite takes minutes and breaks often."], "Find the e2e count where the suite passes 60 seconds.", ["test pyramid", "test strategy"], "quality", "test suite", difficulty="intermediate"),
  EX("coverage-trap", "Coverage is not correctness", "100% line coverage with a test that checks nothing.", """
    const discount = (total, code) => (code === "SAVE10" ? total * 0.9 : total);
    const covered = new Set();
    const tracked = (total, code) => { covered.add(code === "SAVE10" ? "branch-save" : "branch-none"); return discount(total, code); };
    // a "test" that runs both branches but asserts nothing useful
    tracked(100, "SAVE10"); tracked(100, "OTHER");
    console.log("branches covered:", covered.size + "/2");
    // a real test
    const results = [[100, "SAVE10", 90], [100, "OTHER", 100], [0, "SAVE10", 0], [100, "save10", 90]];
    for (const [t, c, want] of results) { const got = discount(t, c); console.log(got === want ? "✓" : "✗", t, c, "->", got, "expected", want); }
   """, ["branches covered: 2/2", "✓ 100 SAVE10 -> 90 expected 90", "✓ 100 OTHER -> 100 expected 100", "✓ 0 SAVE10 -> 0 expected 0", "✗ 100 save10 -> 100 expected 90"], ["Celebrating 100% coverage while the case-insensitive requirement is untested."], "Fix discount to accept any case and rerun the tests.", ["code coverage", "assertions"], "quality", "checkout", difficulty="intermediate"),
  EX("checklist", "A self-review checklist", "Scan a diff for common review findings.", """
    const diff = [
      "+ const data = JSON.parse(localStorage.getItem('cart'));",
      "+ el.innerHTML = `<p>${item.name}</p>`;",
      "+ // TODO: handle errors",
      "+ console.log('debug', state);",
      "+ function calc(a, b, c, d, e, f) {",
      "+ const total = items.reduce((s, i) => s + i.price * i.qty, 0);"
    ];
    const rules = [
      [/JSON\\.parse\\((?!.*try)/, "unguarded JSON.parse (wrap in try/catch, validate shape)"],
      [/innerHTML\\s*=.*\\$\\{/, "innerHTML with interpolated data (XSS risk)"],
      [/TODO/, "TODO left in code"],
      [/console\\.log/, "debug logging left in"],
      [/function \\w+\\(([^,)]+,){4,}/, "too many parameters (pass an object)"]
    ];
    diff.forEach((line, i) => {
      for (const [re, msg] of rules) if (re.test(line)) console.log("line " + (i + 1) + ": " + msg);
    });
   """, ["line 1: unguarded JSON.parse (wrap in try/catch, validate shape)", "line 2: innerHTML with interpolated data (XSS risk)", "line 3: TODO left in code", "line 4: debug logging left in", "line 5: too many parameters (pass an object)"], ["Requesting review without reading your own diff first."], "Add a rule for magic numbers in comparisons.", ["code review", "checklists"], "quality", "self-review", difficulty="intermediate"),
  EX("e2e", "An end-to-end journey with the practice server", "Drive the API the way the app would: create, read, update and check errors.", """
    (async () => {
      const base = "https://api.example.com/todos";
      const steps = [];
      const post = await fetch(base, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ title: "Review the README" }) });
      const created = await post.json();
      steps.push(["create", post.status === 201]);
      const get = await fetch(base + "/" + created.id);
      steps.push(["read back", get.ok && (await get.json()).title === "Review the README"]);
      const patch = await fetch(base + "/" + created.id, { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ done: true }) });
      steps.push(["complete", (await patch.json()).done === true]);
      const bad = await fetch(base, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ title: "  " }) });
      steps.push(["reject empty title", bad.status === 422]);
      for (const [name, ok] of steps) console.log(ok ? "✓" : "✗", name);
    })();
   """, ["✓ create", "✓ read back", "✓ complete", "✓ reject empty title"], ["Only testing the happy path end to end."], "Add a step that deletes the to-do and checks a 404 afterwards.", ["end-to-end tests", "user journeys"], "quality", "to-do API", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "assert-nothing", "title": "The test that cannot fail", "objective": "Spot a test without an assertion and add one.",
   "starter": """
    const slugify = (s) => s.toLowerCase().trim().replace(/\\s+/g, "-");
    const results = [];
    function test(name, fn) { try { fn(); results.push("✓ " + name); } catch (e) { results.push("✗ " + name + ": " + e.message); } }
    test("slugify works", () => { slugify("Hello World"); });
    console.log(results.join("\\n"));
   """,
   "prediction": {"question": "What is printed?", "options": ["✓ slugify works", "✗ slugify works", "Nothing", "An error"], "answer": 0, "explanation": "The test calls slugify but never checks the result, so it passes no matter what slugify returns."},
   "instructions": ["Predict, then run.", "Make the test throw `Error(\"got <result>\")` unless slugify(\"Hello World\") === \"hello-world\".", "Press **Run Tests**."],
   "sampleInput": "one test", "expectedOutput": "✓ slugify works",
   "hints": ["Store the result.", "if (got !== \"hello-world\") throw new Error(\"got \" + got);", "Try breaking slugify to see the test fail."],
   "solution": """
    const slugify = (s) => s.toLowerCase().trim().replace(/\\s+/g, "-");
    const results = [];
    function test(name, fn) { try { fn(); results.push("✓ " + name); } catch (e) { results.push("✗ " + name + ": " + e.message); } }
    test("slugify works", () => { const got = slugify("Hello World"); if (got !== "hello-world") throw new Error("got " + got); });
    console.log(results.join("\\n"));
   """,
   "tests": [{"name": "Test passes", "kind": "output", "expect": ["✓ slugify works"]}, {"name": "Has an assertion", "kind": "check", "code": "return /throw new Error/.test(__jspa.source) && /hello-world/.test(__jspa.source);"}]},
  {"type": "B", "slug": "findings", "title": "Track review findings", "objective": "Sort and summarise review findings by severity.",
   "starter": """
    // summarise(findings): findings are { id, severity: "high"|"medium"|"low", status: "open"|"fixed"|"wontfix", note }
    // Returns lines: "<open high> high, <open medium> medium, <open low> low open"
    // then one line per OPEN finding, sorted high -> medium -> low then by id: "<id> [<severity>] <note>"
    // then "ready to publish" if no high findings are open, else "fix high findings first".
    const findings = [
      { id: "F3", severity: "low", status: "open", note: "inconsistent button labels" },
      { id: "F1", severity: "high", status: "fixed", note: "XSS in comment list" },
      { id: "F4", severity: "medium", status: "open", note: "no loading state on save" },
      { id: "F2", severity: "high", status: "open", note: "API key in client bundle" },
      { id: "F5", severity: "low", status: "wontfix", note: "IE11 layout" }
    ];
    console.log(summarise(findings).join("\\n"));
   """,
   "instructions": ["Write `summarise(findings)`.", "Press **Run Tests**."],
   "sampleInput": "five findings", "expectedOutput": "1 high, 1 medium, 1 low open\nF2 [high] API key in client bundle\nF4 [medium] no loading state on save\nF3 [low] inconsistent button labels\nfix high findings first",
   "hints": ["const rank = { high: 0, medium: 1, low: 2 }.", "Filter open findings first.", "Count with filter per severity."],
   "solution": """
    function summarise(findings) {
      const rank = { high: 0, medium: 1, low: 2 };
      const open = findings.filter((f) => f.status === "open").sort((a, b) => rank[a.severity] - rank[b.severity] || a.id.localeCompare(b.id));
      const count = (s) => open.filter((f) => f.severity === s).length;
      return [
        count("high") + " high, " + count("medium") + " medium, " + count("low") + " low open",
        ...open.map((f) => f.id + " [" + f.severity + "] " + f.note),
        count("high") ? "fix high findings first" : "ready to publish"
      ];
    }
    const findings = [
      { id: "F3", severity: "low", status: "open", note: "inconsistent button labels" },
      { id: "F1", severity: "high", status: "fixed", note: "XSS in comment list" },
      { id: "F4", severity: "medium", status: "open", note: "no loading state on save" },
      { id: "F2", severity: "high", status: "open", note: "API key in client bundle" },
      { id: "F5", severity: "low", status: "wontfix", note: "IE11 layout" }
    ];
    console.log(summarise(findings).join("\\n"));
   """,
   "tests": [{"name": "Summary", "kind": "output", "expect": ["1 high, 1 medium, 1 low open\nF2 [high] API key in client bundle\nF4 [medium] no loading state on save\nF3 [low] inconsistent button labels\nfix high findings first"]},
             {"name": "Ready", "kind": "value", "expr": "summarise([{ id: \"A\", severity: \"low\", status: \"open\", note: \"x\" }]).at(-1)", "expect": "ready to publish"}]},
  {"type": "C", "slug": "mini-runner", "title": "A mini test runner with coverage of requirements", "objective": "Run tests tagged with requirement ids and report which requirements are untested or failing.",
   "starter": """
    // createRunner(requirements) where requirements = ["R1", "R2", ...].
    //   test(name, reqIds, fn): registers a test that covers those requirement ids
    //   run(): runs every test (fn throws to fail) and returns lines:
    //     "✓ <name>" or "✗ <name>: <message>" for each test in order,
    //     "<passed> passed, <failed> failed",
    //     "untested: <ids with no tests joined ', ' or 'none'>",
    //     "failing requirements: <ids covered by a failing test, in requirement order, or 'none'>"
    const runner = createRunner(["R1", "R2", "R3", "R4"]);
    const total = (items) => items.reduce((s, i) => s + i.price * i.qty, 0);
    runner.test("totals two items", ["R1"], () => { if (total([{ price: 2, qty: 3 }, { price: 1, qty: 1 }]) !== 7) throw new Error("wrong total"); });
    runner.test("empty cart is 0", ["R1", "R2"], () => { if (total([]) !== 0) throw new Error("not 0"); });
    runner.test("rejects negative qty", ["R3"], () => { if (total([{ price: 5, qty: -1 }]) >= 0) throw new Error("negative qty accepted"); else throw new Error("negative total"); });
    console.log(runner.run().join("\\n"));
   """,
   "instructions": ["Write `createRunner(requirements)`.", "Press **Run Tests**."],
   "sampleInput": "three tests, four requirements", "expectedOutput": "✓ totals two items\n✓ empty cart is 0\n✗ rejects negative qty: negative total\n2 passed, 1 failed\nuntested: R4\nfailing requirements: R3",
   "hints": ["Store tests as { name, reqIds, fn }.", "Collect a Set of covered ids and a Set of failing ids.", "Filter the requirements array for the two summary lines."],
   "solution": """
    function createRunner(requirements) {
      const tests = [];
      return {
        test(name, reqIds, fn) { tests.push({ name, reqIds, fn }); },
        run() {
          const lines = [], covered = new Set(), failing = new Set();
          let passed = 0, failed = 0;
          for (const t of tests) {
            t.reqIds.forEach((r) => covered.add(r));
            try { t.fn(); passed++; lines.push("✓ " + t.name); }
            catch (e) { failed++; lines.push("✗ " + t.name + ": " + e.message); t.reqIds.forEach((r) => failing.add(r)); }
          }
          const untested = requirements.filter((r) => !covered.has(r));
          const bad = requirements.filter((r) => failing.has(r));
          lines.push(passed + " passed, " + failed + " failed", "untested: " + (untested.join(", ") || "none"), "failing requirements: " + (bad.join(", ") || "none"));
          return lines;
        }
      };
    }
    const runner = createRunner(["R1", "R2", "R3", "R4"]);
    const total = (items) => items.reduce((s, i) => s + i.price * i.qty, 0);
    runner.test("totals two items", ["R1"], () => { if (total([{ price: 2, qty: 3 }, { price: 1, qty: 1 }]) !== 7) throw new Error("wrong total"); });
    runner.test("empty cart is 0", ["R1", "R2"], () => { if (total([]) !== 0) throw new Error("not 0"); });
    runner.test("rejects negative qty", ["R3"], () => { if (total([{ price: 5, qty: -1 }]) >= 0) throw new Error("negative qty accepted"); else throw new Error("negative total"); });
    console.log(runner.run().join("\\n"));
   """,
   "tests": [{"name": "Runner report", "kind": "output", "expect": ["✓ totals two items\n✓ empty cart is 0\n✗ rejects negative qty: negative total\n2 passed, 1 failed\nuntested: R4\nfailing requirements: R3"]},
             {"name": "All good", "kind": "value", "expr": "(() => { const r = createRunner([\"A\"]); r.test(\"t\", [\"A\"], () => {}); return r.run().slice(-2).join(\"|\"); })()", "expect": "untested: none|failing requirements: none"}]}
 ],
 "prediction": {"code": "const tests = [() => {}, () => { throw new Error(\"x\"); }, () => {}];\nlet passed = 0;\nfor (const t of tests) { try { t(); passed++; } catch {} }\nconsole.log(passed + \"/\" + tests.length);\n", "question": "What is printed?", "options": ["3/3", "2/3", "1/3", "0/3"], "answer": 1, "explanation": "Two tests return normally; one throws."},
 "debugging": "debug-148",
 "scenario": {"title": "A review that changed the README", "text": "Before publishing, a learner ran a self-review, an accessibility audit and asked a friend to use the app. The friend found that a double click booked twice; the audit found two unlabeled inputs; the self-review found a token in a config file. All three were fixed, a regression test was added for the double booking, and the README gained a Quality section listing the checks.", "code": "const findings = { doubleBooking: \"fixed\", unlabeledInputs: \"fixed\", tokenInConfig: \"fixed\" };\nconsole.log(Object.keys(findings).length + \" findings fixed before publishing\");\n"},
 "quiz": [
  Q("q-148-1", "Concept", "What does the test pyramid recommend?", ["Mostly end-to-end tests", "Many unit tests, fewer integration tests, few end-to-end tests", "Only manual testing", "Equal numbers of each"], 1, ["Slow and brittle.", "Correct.", "No.", "No."]),
  Q("q-148-2", "Concept", "What does 100% line coverage prove?", ["The code is correct", "Every line ran during tests, not that results were checked", "There are no bugs", "Performance is good"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-148-3", "Identify the bug", "A test calls a function but never compares the result. Effect?", ["It is fine", "It passes whatever the function returns", "It fails", "It is slow"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-148-4", "Concept", "Which is an unhappy path worth testing?", ["Valid login", "Double-clicking Submit", "Loading the home page", "Reading the README"], 1, ["Happy path.", "Correct.", "Happy path.", "No."]),
  Q("q-148-5", "Compare two solutions", "Ask for review straight away, or self-review the diff first?", ["Straight away", "Self-review first", "Skip review", "Review only tests"], 1, ["Wastes the reviewer's time.", "Correct.", "No.", "No."]),
  Q("q-148-6", "Concept", "What should a recorded finding include?", ["Only a screenshot", "What, where, severity and status", "The reviewer's opinion of you", "Nothing"], 1, ["Not enough.", "Correct.", "No.", "No."])
 ],
 "summary": ["Balance unit, integration and end-to-end tests.", "Use coverage to find gaps, not to prove correctness.", "Self-review with a checklist; run audits.", "Record findings by severity and fix the important ones."],
 "relatedProject": "project-60", "next": "lesson-149",
 "prompts": PR("testing and reviewing an implementation", "Explain the test pyramid and code review using a car inspection (parts, systems, test drive) as the analogy.", "Give me five tests and ask which assert nothing or test the wrong thing.", "My app has 90% coverage but bugs keep appearing.", "Give me three features to test at unit, integration and end-to-end level.", "Review my test suite and self-review checklist for missing assertions, unhappy paths and uneven test levels.")
}
D148 = {"id": "debug-148", "slug": "async-test-passes", "lesson": "lesson-148", "level": 6, "category": "Testing", "title": "A failing async test reports as passed", "env": "worker",
 "problem": "The test for loading a profile is reported as passed, but the function returns the wrong name. The failure appears later as an unhandled error.",
 "reproduce": ["Press **Run Code**.", "Look at when the assertion runs.", "Check whether the runner waits for the test."],
 "expected": "✗ loads profile: got Sam", "actual": "✓ loads profile",
 "broken": """
  const loadProfile = async () => ({ name: "Sam" });
  const results = [];
  function test(name, fn) {
    try { const r = fn(); if (r && r.catch) r.catch(() => {}); results.push("✓ " + name); }   // "keeps the console quiet"
    catch (e) { results.push("✗ " + name + ": " + e.message); }
  }
  test("loads profile", async () => { const p = await loadProfile(); if (p.name !== "Ada") throw new Error("got " + p.name); });
  console.log(results.join("\\n"));
 """,
 "fixed": """
  const loadProfile = async () => ({ name: "Sam" });
  const results = [];
  async function test(name, fn) { try { await fn(); results.push("✓ " + name); } catch (e) { results.push("✗ " + name + ": " + e.message); } }
  test("loads profile", async () => { const p = await loadProfile(); if (p.name !== "Ada") throw new Error("got " + p.name); })
    .then(() => console.log(results.join("\\n")));
 """,
 "hints": ["What does calling an async function return?", "A promise; the try/catch finishes before the assertion runs.", "Make test async, await fn(), and print after it finishes."],
 "tests": [{"name": "Failure reported", "kind": "output", "expect": ["✗ loads profile: got Sam"]}],
 "rootCause": "The runner called the async test without awaiting it (and silenced the returned promise), so the try block finished immediately and the later rejection was never reported.",
 "prevention": ["Await async tests in runners.", "Use a test framework that supports promises.", "Write a deliberately failing test to check the runner reports it."]}

# ------------------------------------------------------------------ Lesson 149
L149 = {
 "number": 149,
 "openingQuestion": "A great application nobody can run, understand or find is invisible. What turns a repository into a project people can try, trust and evaluate in five minutes?",
 "objective": "Document and publish a project: write a README with purpose, screenshots, setup and architecture, document decisions and APIs, choose a licence, check the repository for secrets, and deploy a live demo with correct paths.",
 "prerequisites": ["lesson-148", "lesson-145"], "estimatedMinutes": 50, "skills": ["portfolio", "publishing"],
 "starter": {"code": "const readme = [\"# ClassBook\", \"Book fitness classes from your phone.\", \"## Live demo\", \"## Getting started\", \"## Features\", \"## Architecture\", \"## Testing\", \"## Licence\"];\nconst wanted = [\"## Live demo\", \"## Getting started\", \"## Features\", \"## Architecture\", \"## Testing\", \"## Licence\", \"## Screenshots\"];\nconsole.log(\"missing:\", wanted.filter((h) => !readme.includes(h)));\n",
  "note": PORT_NOTE},
 "beginner": [
  "The **README** is your project's front door: what it is, who it is for, a screenshot, a live demo link and how to run it locally.",
  "Getting-started steps must work on a fresh machine: prerequisites, install, configure (with an example `.env.example`, never real secrets), run, test.",
  "Explain the **architecture** briefly: the main parts and how data flows. A small diagram helps.",
  "Choose a **licence** so others know what they may do with your code; without one, nobody may legally reuse it."
 ],
 "professional": [
  "Record important **decisions** (ADRs) and known limitations honestly; reviewers value judgement more than perfection.",
  "Scan the repository and its history for **secrets** before publishing; a key committed once stays in the history until it is rotated.",
  "Deploy a **live demo** with seeded, fictional data. On static hosts with a sub-path (e.g. GitHub Pages), make asset paths relative or set the base path.",
  "Add a short **changelog**, issue templates or a contribution note if others might use it, and pin the README's key facts at the top."
 ],
 "definitions": [
  {"term": "README", "definition": "The main document explaining what a project is and how to use it."},
  {"term": "Architecture decision record", "definition": "A short document recording a significant decision, its context and consequences."},
  {"term": "Licence", "definition": "The legal terms under which others may use, change and share the code."},
  {"term": "Live demo", "definition": "A publicly reachable deployment of the project with sample data."},
  {"term": "Base path", "definition": "The URL prefix under which a site is served, such as /my-project/."}
 ],
 "visual": {"object": "object-100", "title": "Production readiness assessment", "caption": "Score the project's documentation, publishing and demo readiness."},
 "examples": [
  EX("readme", "Generating a README skeleton", "Build a README from project facts so nothing important is forgotten.", """
    const project = {
      name: "ClassBook", tagline: "Book fitness classes from your phone.", demo: "https://example.github.io/classbook/",
      features: ["Browse the week's classes", "Book and cancel a place", "Waiting list", "Admin timetable editor"],
      stack: ["JavaScript (ES modules)", "Node test runner", "localStorage + JSON API"],
      scripts: { start: "npm start", test: "npm test" }, licence: "MIT"
    };
    const md = [
      "# " + project.name, "", project.tagline, "", "**Live demo:** " + project.demo, "", "![Screenshot](docs/screenshot.png)", "",
      "## Features", ...project.features.map((f) => "- " + f), "",
      "## Getting started", "```", "npm install", "cp .env.example .env", project.scripts.start, "```", "",
      "## Testing", "`" + project.scripts.test + "`", "", "## Built with", project.stack.join(" · "), "", "## Licence", project.licence
    ].join("\\n");
    console.log(md.split("\\n").filter((l) => l.startsWith("#")).join(" | "));
    console.log(md.split("\\n").length, "lines");
   """, ["# ClassBook | ## Features | ## Getting started | ## Testing | ## Built with | ## Licence", "29 lines"], ["A README that only says 'my project' and the framework name."], "Add an Architecture section generated from a list of layers.", ["README", "documentation"], "publishing", "portfolio", difficulty="beginner"),
  EX("secrets-scan", "Scanning files for secrets before publishing", "Search files for patterns that look like credentials.", """
    const files = {
      "src/api.js": "const BASE = import.meta.env.VITE_API_BASE;",
      ".env": "STRIPE_KEY=sk_live_abc123def456ghi789",
      ".env.example": "STRIPE_KEY=",
      "config.json": '{ "password": "hunter2", "port": 3000 }',
      "README.md": "Set STRIPE_KEY in .env"
    };
    const patterns = [[/sk_(live|test)_[A-Za-z0-9]{10,}/, "Stripe-style key"], [/"password"\\s*:\\s*"[^"]+"/, "hard-coded password"], [/AKIA[0-9A-Z]{16}/, "AWS access key"]];
    const ignored = [".env"];        // listed in .gitignore
    for (const [file, text] of Object.entries(files)) {
      for (const [re, label] of patterns) if (re.test(text)) console.log((ignored.includes(file) ? "ignored  " : "PUBLISHED") + " " + file + ": " + label);
    }
   """, ["ignored   .env: Stripe-style key", "PUBLISHED config.json: hard-coded password"], ["Committing .env and deleting it later, leaving the key in Git history."], "Add a check that .env.example has no values after the = sign.", ["secrets", "publishing"], "publishing", "repository", difficulty="intermediate"),
  EX("base-path", "Fixing asset paths for a sub-path deployment", "Absolute paths break when the site lives under /classbook/.", """
    const base = "/classbook/";
    const pageUrl = "https://example.github.io/classbook/";
    const assets = ["/app.js", "./style.css", "img/logo.svg", "/classbook/data.json"];
    for (const a of assets) {
      const resolved = new URL(a, pageUrl).pathname;
      const ok = resolved.startsWith(base);
      console.log(a.padEnd(22), "->", resolved.padEnd(24), ok ? "ok" : "404 on GitHub Pages");
    }
   """, ["/app.js                -> /app.js                  404 on GitHub Pages", "./style.css            -> /classbook/style.css     ok", "img/logo.svg           -> /classbook/img/logo.svg  ok", "/classbook/data.json   -> /classbook/data.json     ok"], ["Testing only on localhost at the root path."], "Rewrite /app.js so it works under the base path.", ["deployment", "URLs"], "publishing", "GitHub Pages", difficulty="intermediate"),
  EX("licence", "Choosing a licence", "A small decision helper for common open-source licences.", """
    const licences = [
      { id: "MIT", permissive: true, patentGrant: false, shareAlike: false },
      { id: "Apache-2.0", permissive: true, patentGrant: true, shareAlike: false },
      { id: "GPL-3.0", permissive: false, patentGrant: true, shareAlike: true }
    ];
    function suggest({ wantShareAlike, wantPatentGrant }) {
      return licences.filter((l) => l.shareAlike === wantShareAlike && (!wantPatentGrant || l.patentGrant)).map((l) => l.id);
    }
    console.log("simple, permissive:", suggest({ wantShareAlike: false, wantPatentGrant: false }));
    console.log("permissive + patents:", suggest({ wantShareAlike: false, wantPatentGrant: true }));
    console.log("changes must stay open:", suggest({ wantShareAlike: true, wantPatentGrant: false }));
   """, ["simple, permissive: [\"MIT\", \"Apache-2.0\"]", "permissive + patents: [\"Apache-2.0\"]", "changes must stay open: [\"GPL-3.0\"]"], ["Publishing with no licence, which legally means 'all rights reserved'."], "Add MPL-2.0 (file-level share-alike) to the list.", ["licensing", "open source"], "publishing", "repository", difficulty="beginner")
 ],
 "exercises": [
  {"type": "A", "slug": "absolute-path", "title": "The demo that loads nothing", "objective": "Fix an absolute asset path for a sub-path deployment.",
   "starter": """
    const pageUrl = "https://example.github.io/shiftmate/";
    const script = "/main.js";
    console.log(new URL(script, pageUrl).href);
   """,
   "prediction": {"question": "What is printed?", "options": ["https://example.github.io/shiftmate/main.js", "https://example.github.io/main.js", "/main.js", "An error"], "answer": 1, "explanation": "A path starting with / is resolved from the site root, not the project folder."},
   "instructions": ["Predict, then run.", "Change the script path so it resolves inside /shiftmate/.", "Press **Run Tests**."],
   "sampleInput": "a GitHub Pages URL", "expectedOutput": "https://example.github.io/shiftmate/main.js",
   "hints": ["Relative paths resolve from the page's folder.", "Remove the leading slash.", "\"./main.js\" or \"main.js\""],
   "solution": """
    const pageUrl = "https://example.github.io/shiftmate/";
    const script = "./main.js";
    console.log(new URL(script, pageUrl).href);
   """,
   "tests": [{"name": "Resolves under the project", "kind": "output", "expect": ["https://example.github.io/shiftmate/main.js"]}]},
  {"type": "B", "slug": "readme-lint", "title": "Lint a README", "objective": "Check a README for the sections and facts reviewers look for.",
   "starter": """
    // lintReadme(md) returns an array of problems:
    //   "missing title" when the first non-empty line does not start with "# "
    //   "missing section: <name>" for each of Getting started, Features, Testing, Licence without a "## <name>" heading
    //   "no live demo link" when there is no https:// URL on a line containing "demo" (any case)
    //   "no screenshot" when there is no Markdown image ![...](...)
    //   "secret-looking value" when the text matches /(sk|key|token)_[A-Za-z0-9]{8,}/
    const md = "# ShiftMate\\nVolunteer rotas without the group chat.\\n\\n## Features\\n- Rota view\\n\\n## Getting started\\nSet API token_ab12cd34ef in .env\\n\\n## Licence\\nMIT";
    console.log(lintReadme(md));
   """,
   "instructions": ["Write `lintReadme(md)`.", "Press **Run Tests**."],
   "sampleInput": "a short README", "expectedOutput": "[\"missing section: Testing\", \"no live demo link\", \"no screenshot\", \"secret-looking value\"]",
   "hints": ["Split into lines for the title and demo checks.", "new RegExp(\"^## \" + name + \"\\\\s*$\", \"m\")", "/!\\[[^\\]]*\\]\\([^)]+\\)/ for images."],
   "solution": """
    function lintReadme(md) {
      const problems = [];
      const lines = md.split("\\n");
      const first = lines.find((l) => l.trim());
      if (!first || !first.startsWith("# ")) problems.push("missing title");
      for (const name of ["Getting started", "Features", "Testing", "Licence"]) {
        if (!lines.some((l) => l.trim() === "## " + name)) problems.push("missing section: " + name);
      }
      if (!lines.some((l) => /demo/i.test(l) && /https:\\/\\//.test(l))) problems.push("no live demo link");
      if (!/!\\[[^\\]]*\\]\\([^)]+\\)/.test(md)) problems.push("no screenshot");
      if (/(sk|key|token)_[A-Za-z0-9]{8,}/.test(md)) problems.push("secret-looking value");
      return problems;
    }
    const md = "# ShiftMate\\nVolunteer rotas without the group chat.\\n\\n## Features\\n- Rota view\\n\\n## Getting started\\nSet API token_ab12cd34ef in .env\\n\\n## Licence\\nMIT";
    console.log(lintReadme(md));
   """,
   "tests": [{"name": "Finds problems", "kind": "output", "expect": ["[\"missing section: Testing\", \"no live demo link\", \"no screenshot\", \"secret-looking value\"]"]},
             {"name": "Clean README", "kind": "value", "expr": "lintReadme(\"# A\\n![s](s.png)\\nDemo: https://x.example\\n## Getting started\\n## Features\\n## Testing\\n## Licence\").length", "expect": 0}]},
  {"type": "C", "slug": "publish-check", "title": "A pre-publish checklist", "objective": "Combine repository checks into a publish decision.",
   "starter": """
    // prepublish(repo) where repo = { files: { path: text }, gitignore: [paths], demoUrl, testsPassing }
    // Returns { ready, items } where items are "✓ <check>" or "✗ <check>: <detail>", in this order:
    //   "README present"          -> README.md exists
    //   "licence present"         -> LICENSE or LICENSE.md exists
    //   ".env not published"      -> if .env exists it must be in gitignore (detail: ".env would be committed")
    //   "example config present"  -> .env.example exists when .env exists (skip this check, still ✓, when there is no .env)
    //   "no secrets in files"     -> no non-ignored file matches /(sk_live|sk_test)_[A-Za-z0-9]{6,}/ (detail: the file names joined ', ')
    //   "demo URL uses https"     -> demoUrl starts with https:// (detail: the url or "none")
    //   "tests passing"           -> testsPassing is true
    // ready is true when every item starts with ✓.
    const repo = {
      files: { "README.md": "# App", ".env": "KEY=sk_live_abcdef123", "src/pay.js": "const k = 'sk_test_999999zz';" },
      gitignore: ["node_modules", ".env"], demoUrl: "http://example.github.io/app/", testsPassing: true
    };
    const r = prepublish(repo);
    console.log(r.ready);
    console.log(r.items.join("\\n"));
   """,
   "instructions": ["Write `prepublish(repo)`.", "Press **Run Tests**."],
   "sampleInput": "one repository", "expectedOutput": "false\n✓ README present\n✗ licence present: no LICENSE file\n✓ .env not published\n✗ example config present: add .env.example\n✗ no secrets in files: src/pay.js\n✗ demo URL uses https: http://example.github.io/app/\n✓ tests passing",
   "hints": ["Write a small check(name, ok, detail) helper that pushes the right string.", "Non-ignored files: Object.keys(files).filter((p) => !gitignore.includes(p)).", "ready = items.every((i) => i.startsWith(\"✓\"))."],
   "solution": """
    function prepublish(repo) {
      const items = [];
      const check = (name, ok, detail) => items.push(ok ? "✓ " + name : "✗ " + name + ": " + detail);
      const has = (p) => Object.hasOwn(repo.files, p);
      check("README present", has("README.md"), "add README.md");
      check("licence present", has("LICENSE") || has("LICENSE.md"), "no LICENSE file");
      check(".env not published", !has(".env") || repo.gitignore.includes(".env"), ".env would be committed");
      check("example config present", !has(".env") || has(".env.example"), "add .env.example");
      const leaking = Object.keys(repo.files).filter((p) => !repo.gitignore.includes(p) && /(sk_live|sk_test)_[A-Za-z0-9]{6,}/.test(repo.files[p]));
      check("no secrets in files", leaking.length === 0, leaking.join(", "));
      check("demo URL uses https", typeof repo.demoUrl === "string" && repo.demoUrl.startsWith("https://"), repo.demoUrl || "none");
      check("tests passing", repo.testsPassing === true, "fix failing tests");
      return { ready: items.every((i) => i.startsWith("✓")), items };
    }
    const repo = {
      files: { "README.md": "# App", ".env": "KEY=sk_live_abcdef123", "src/pay.js": "const k = 'sk_test_999999zz';" },
      gitignore: ["node_modules", ".env"], demoUrl: "http://example.github.io/app/", testsPassing: true
    };
    const r = prepublish(repo);
    console.log(r.ready);
    console.log(r.items.join("\\n"));
   """,
   "tests": [{"name": "Checklist", "kind": "output", "expect": ["false", "✓ README present\n✗ licence present: no LICENSE file\n✓ .env not published\n✗ example config present: add .env.example\n✗ no secrets in files: src/pay.js\n✗ demo URL uses https: http://example.github.io/app/\n✓ tests passing"]},
             {"name": "Ready repository", "kind": "value", "expr": "prepublish({ files: { \"README.md\": \"\", \"LICENSE\": \"MIT\" }, gitignore: [], demoUrl: \"https://x.example\", testsPassing: true }).ready", "expect": True}]}
 ],
 "prediction": {"code": "const base = \"https://example.github.io/app/\";\nconsole.log([\"a.js\", \"/a.js\", \"../a.js\"].map((p) => new URL(p, base).pathname).join(\" \"));\n", "question": "What is printed?", "options": ["/app/a.js /a.js /a.js", "/app/a.js /app/a.js /a.js", "/app/a.js /a.js /app/a.js", "/a.js /a.js /a.js"], "answer": 0, "explanation": "Relative paths resolve from /app/; /a.js is root-relative; ../ goes up one folder to /."},
 "debugging": "debug-149",
 "scenario": {"title": "Publishing a capstone", "text": "Before sharing a capstone link, a learner ran a pre-publish check. It found a test Stripe key in a config file, a missing licence and a demo that loaded no CSS under GitHub Pages because of absolute paths. After rotating the key, adding an MIT licence and switching to relative paths, the README showed a screenshot, a live demo, setup in four commands and a short architecture diagram.", "code": "const problemsFound = 3, minutesToFix = 40;\nconsole.log(problemsFound + \" publishing problems fixed in \" + minutesToFix + \" minutes\");\n"},
 "quiz": [
  Q("q-149-1", "Concept", "What should be at the top of a README?", ["The licence text", "What the project is, who it is for, a screenshot and a demo link", "The changelog", "Contributor list"], 1, ["At the end.", "Correct.", "Later.", "Later."]),
  Q("q-149-2", "Concept", "What goes in .env.example?", ["Your real keys", "The variable names with empty or fake values", "Nothing", "The database"], 1, ["Never.", "Correct.", "It documents config.", "No."]),
  Q("q-149-3", "Concept", "What does publishing code with no licence mean?", ["Public domain", "All rights reserved: others may not legally reuse it", "MIT by default", "GPL by default"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-149-4", "Identify the bug", "The demo works locally but loads no scripts on GitHub Pages. Likely?", ["Slow host", "Absolute /paths that ignore the /project/ base path", "Too many files", "Missing README"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-149-5", "Concept", "You committed an API key last month and removed it today. Is it safe?", ["Yes", "No: it is still in Git history; rotate the key", "Only if private", "If you force-push"], 1, ["No.", "Correct.", "Still risky.", "Still copied elsewhere."]),
  Q("q-149-6", "Compare two solutions", "Hide known limitations, or list them honestly in the README?", ["Hide them", "List them with the fixes you intend to make", "Delete the features", "Ignore"], 1, ["Reviewers notice.", "Correct.", "No.", "No."])
 ],
 "summary": ["Write a README with purpose, demo, screenshot, setup, architecture and testing.", "Choose a licence and record decisions and limitations.", "Scan for secrets; publish only example config.", "Deploy a live demo with correct base paths."],
 "relatedProject": "project-60", "next": "lesson-150",
 "prompts": PR("documenting and publishing a project", "Explain READMEs, licences and live demos using a museum exhibit (label, guide, opening hours) as the analogy.", "Give me three READMEs and ask what each is missing.", "Nobody tries my projects even when I share the link.", "Give me a project to write a full README, ADR and publishing checklist for.", "Review my repository for README gaps, secrets, missing licence and broken demo paths.")
}
D149 = {"id": "debug-149", "slug": "gitignore-path", "lesson": "lesson-149", "level": 6, "category": "Publishing", "title": "The secrets file is still published", "env": "worker",
 "problem": "config/.env is listed in .gitignore, but the pre-publish check says it would be committed.",
 "reproduce": ["Press **Run Code**.", "Print the ignore patterns and the file path.", "Check how they are compared."],
 "expected": "config/.env ignored\nsrc/app.js published", "actual": "config/.env published",
 "broken": """
  const gitignore = [".env", "node_modules/"];
  const isIgnored = (path) => gitignore.includes(path);
  for (const p of ["config/.env", "src/app.js"]) console.log(p + " " + (isIgnored(p) ? "ignored" : "published"));
 """,
 "fixed": """
  const gitignore = [".env", "node_modules/"];
  const isIgnored = (path) => gitignore.some((pattern) => pattern.endsWith("/") ? path.split("/").includes(pattern.slice(0, -1)) : path.split("/").at(-1) === pattern);
  for (const p of ["config/.env", "src/app.js"]) console.log(p + " " + (isIgnored(p) ? "ignored" : "published"));
 """,
 "hints": ["Is \"config/.env\" equal to \".env\"?", "In .gitignore a name without a slash matches that name in any folder.", "Compare the last path segment with the pattern."],
 "tests": [{"name": "Matches in any folder", "kind": "output", "expect": ["config/.env ignored", "src/app.js published"]}],
 "rootCause": "The check compared whole paths with the pattern, but a .gitignore name without a slash matches files with that name in any directory.",
 "prevention": ["Use git check-ignore or a real ignore library.", "Test ignore rules with nested paths.", "Keep secrets out of the repository folder entirely when possible."]}

# ------------------------------------------------------------------ Lesson 150
L150 = {
 "number": 150,
 "openingQuestion": "You have built, tested and published a complete application. How do you present it so others understand its value and your engineering, and how do you plan what comes next?",
 "objective": "Present and extend a finished application: plan a short demo around a user story, explain technical decisions and trade-offs, tell clear problem-solving stories, gather feedback, and prioritise a roadmap for the next version.",
 "prerequisites": ["lesson-149"], "estimatedMinutes": 50, "skills": ["portfolio", "presentation"],
 "starter": {"code": "const demo = [\n  { part: \"problem and user\", seconds: 30 },\n  { part: \"live walkthrough of the main journey\", seconds: 120 },\n  { part: \"one technical decision and its trade-off\", seconds: 60 },\n  { part: \"testing and quality\", seconds: 30 },\n  { part: \"what's next\", seconds: 30 }\n];\nconst total = demo.reduce((s, d) => s + d.seconds, 0);\ndemo.forEach((d) => console.log(String(d.seconds).padStart(3) + \"s\", d.part));\nconsole.log(\"total:\", total / 60, \"minutes\");\n",
  "note": PORT_NOTE},
 "beginner": [
  "A good **demo** follows a user: who they are, what they need, and the journey through your app that solves it. Features are shown in that story, not as a list.",
  "Keep it short (about five minutes), rehearse it, and have a backup (screenshots or a recording) in case the network fails.",
  "Be ready to explain **why** you made key choices, and what you would do differently. Trade-offs show engineering judgement.",
  "Finish with **what's next**: a short, prioritised list of improvements."
 ],
 "professional": [
  "Prepare two or three **problem-solving stories** in a Situation, Task, Action, Result shape: a bug you tracked down, a design you changed, a performance fix.",
  "Use numbers where you can: test counts, load time, bundle size, accessibility score, users who tried it.",
  "Collect **feedback** deliberately (a short form, observed sessions) and turn it into issues with clear acceptance criteria.",
  "Prioritise the roadmap with a simple model such as **RICE** (Reach × Impact × Confidence ÷ Effort), and keep the application maintainable as it grows."
 ],
 "definitions": [
  {"term": "Demo script", "definition": "A prepared, timed sequence for presenting an application."},
  {"term": "Trade-off", "definition": "A choice that gains one quality at the cost of another."},
  {"term": "STAR story", "definition": "A structured account: Situation, Task, Action, Result."},
  {"term": "Roadmap", "definition": "A prioritised plan of future work."},
  {"term": "RICE score", "definition": "Reach × Impact × Confidence ÷ Effort, used to rank ideas."}
 ],
 "visual": {"object": "object-100", "title": "Production readiness assessment", "caption": "Review the finished application's readiness and plan the next version."},
 "examples": [
  EX("demo-timer", "Fitting a demo into five minutes", "Check the plan against the time limit and trim the lowest-priority parts first.", """
    const plan = [
      { part: "Problem and user", seconds: 40, priority: 1 },
      { part: "Main journey: book a class", seconds: 120, priority: 1 },
      { part: "Admin timetable editor", seconds: 90, priority: 3 },
      { part: "Decision: localStorage then API", seconds: 60, priority: 2 },
      { part: "Testing and accessibility", seconds: 45, priority: 2 },
      { part: "Roadmap", seconds: 30, priority: 2 }
    ];
    const limit = 300;
    let total = plan.reduce((s, p) => s + p.seconds, 0);
    console.log("total:", total, "s");
    const cut = [];
    for (const p of [...plan].sort((a, b) => b.priority - a.priority)) {
      if (total <= limit) break;
      total -= p.seconds; cut.push(p.part);
    }
    console.log("cut:", cut.join(", ") || "nothing");
    console.log("final:", total, "s");
   """, ["total: 385 s", "cut: Admin timetable editor", "final: 295 s"], ["Showing every screen and running out of time before the interesting part."], "Lower the limit to 240 s and see what else goes.", ["demo planning", "time boxing"], "presentation", "portfolio demo", difficulty="beginner"),
  EX("star", "Structuring a problem-solving story", "Check a STAR story has all four parts and a measurable result.", """
    const story = {
      situation: "Members reported double bookings when the studio Wi-Fi was slow.",
      task: "Find the cause and stop duplicates without slowing booking down.",
      action: "Reproduced it with a throttled network, found two requests from a double tap, disabled the button while pending and added a unique constraint on (member, class).",
      result: "No duplicates in 3 weeks; a regression test covers the double tap."
    };
    const parts = ["situation", "task", "action", "result"];
    for (const p of parts) console.log((story[p] ? "✓ " : "✗ ") + p + ": " + (story[p] || "").split(" ").length + " words");
    console.log("measurable result:", /\\d/.test(story.result));
    console.log("talk time ≈", Math.round(parts.reduce((s, p) => s + story[p].split(" ").length, 0) / 2.5), "seconds");
   """, ["✓ situation: 10 words", "✓ task: 10 words", "✓ action: 26 words", "✓ result: 12 words", "measurable result: true", "talk time ≈ 23 seconds"], ["Telling a story with no result, or a result with no numbers."], "Write a STAR story about a design decision you changed.", ["STAR stories", "communication"], "presentation", "interviews", difficulty="beginner"),
  EX("rice", "Prioritising the roadmap with RICE", "Score next-version ideas and sort them.", """
    const ideas = [
      { name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 },
      { name: "Payments", reach: 500, impact: 3, confidence: 0.5, effort: 8 },
      { name: "Dark mode", reach: 400, impact: 0.5, confidence: 1, effort: 1 },
      { name: "Instructor app", reach: 15, impact: 3, confidence: 0.8, effort: 6 }
    ];
    const rice = (i) => (i.reach * i.impact * i.confidence) / i.effort;
    for (const i of [...ideas].sort((a, b) => rice(b) - rice(a))) console.log(rice(i).toFixed(0).padStart(4), i.name);
   """, [" 200 Dark mode", " 160 Waiting list", "  94 Payments", "   6 Instructor app"], ["Building the most exciting feature for 15 users first."], "Lower dark mode's confidence to 0.5 and see the order change.", ["RICE", "prioritisation"], "planning", "roadmap", difficulty="intermediate"),
  EX("feedback", "Turning feedback into issues", "Group raw feedback by theme and count it to find what matters most.", """
    const feedback = [
      "Couldn't find how to cancel", "Love the timetable", "Cancel button is hidden on mobile",
      "Please add a waiting list", "Booking was quick", "Where do I cancel?", "Waiting list would be great"
    ];
    const themes = { cancel: /cancel/i, "waiting list": /waiting list/i, praise: /love|quick|great/i };
    const counts = {};
    for (const f of feedback) for (const [theme, re] of Object.entries(themes)) if (re.test(f)) counts[theme] = (counts[theme] || 0) + 1;
    for (const [theme, n] of Object.entries(counts).sort((a, b) => b[1] - a[1])) console.log(n, theme);
    console.log("Issue: Make cancelling easy to find on mobile (3 reports). Acceptance: a member can cancel in two taps from the home screen.");
   """, ["3 cancel", "3 praise", "2 waiting list", "Issue: Make cancelling easy to find on mobile (3 reports). Acceptance: a member can cancel in two taps from the home screen."], ["Treating each comment as a separate request instead of finding themes."], "Add a 'payments' theme and some feedback that mentions it.", ["feedback", "issues"], "planning", "product feedback", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "seconds-minutes", "title": "The demo that overran", "objective": "Catch a units mistake in a demo plan.",
   "starter": """
    const parts = [["intro", 0.5], ["journey", 2], ["decisions", 1], ["questions", 90]];   // minutes... or are they?
    const total = parts.reduce((s, [, m]) => s + m, 0);
    console.log("demo length:", total, "minutes");
   """,
   "prediction": {"question": "What is printed?", "options": ["demo length: 5 minutes", "demo length: 93.5 minutes", "demo length: 4.5 minutes", "An error"], "answer": 1, "explanation": "Questions were entered as 90 (seconds) while the rest are minutes, so the total is 93.5."},
   "instructions": ["Predict, then run.", "Fix the questions value so all parts are in minutes and the demo is 5 minutes.", "Press **Run Tests**."],
   "sampleInput": "four parts", "expectedOutput": "demo length: 5 minutes",
   "hints": ["Which value is not in minutes?", "90 seconds is 1.5 minutes.", "[\"questions\", 1.5]"],
   "solution": """
    const parts = [["intro", 0.5], ["journey", 2], ["decisions", 1], ["questions", 1.5]];
    const total = parts.reduce((s, [, m]) => s + m, 0);
    console.log("demo length:", total, "minutes");
   """,
   "tests": [{"name": "Five minutes", "kind": "output", "expect": ["demo length: 5 minutes"]}]},
  {"type": "B", "slug": "roadmap", "title": "Plan the next version", "objective": "Rank ideas with RICE and fit them into the next release's capacity.",
   "starter": """
    // planNext(ideas, capacityWeeks): rank by RICE (reach * impact * confidence / effort, highest first),
    // then take ideas in that order while their total effort (weeks) fits; skip ones that do not fit and keep going.
    // Return { scheduled: [names], deferred: [names], weeks: <used> }.
    const ideas = [
      { name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 },
      { name: "Payments", reach: 500, impact: 3, confidence: 0.5, effort: 8 },
      { name: "Dark mode", reach: 400, impact: 0.5, confidence: 1, effort: 1 },
      { name: "Email reminders", reach: 450, impact: 1, confidence: 0.9, effort: 2 }
    ];
    console.log(planNext(ideas, 6));
   """,
   "instructions": ["Write `planNext(ideas, capacityWeeks)`.", "Press **Run Tests**."],
   "sampleInput": "four ideas, 6 weeks", "expectedOutput": "{scheduled: [\"Email reminders\", \"Dark mode\", \"Waiting list\"], deferred: [\"Payments\"], weeks: 6}",
   "hints": ["Sort a copy by RICE descending.", "Keep a running total of effort.", "Push to scheduled if it fits, otherwise to deferred."],
   "solution": """
    function planNext(ideas, capacityWeeks) {
      const rice = (i) => (i.reach * i.impact * i.confidence) / i.effort;
      const scheduled = [], deferred = [];
      let weeks = 0;
      for (const i of [...ideas].sort((a, b) => rice(b) - rice(a))) {
        if (weeks + i.effort <= capacityWeeks) { scheduled.push(i.name); weeks += i.effort; }
        else deferred.push(i.name);
      }
      return { scheduled, deferred, weeks };
    }
    const ideas = [
      { name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 },
      { name: "Payments", reach: 500, impact: 3, confidence: 0.5, effort: 8 },
      { name: "Dark mode", reach: 400, impact: 0.5, confidence: 1, effort: 1 },
      { name: "Email reminders", reach: 450, impact: 1, confidence: 0.9, effort: 2 }
    ];
    console.log(planNext(ideas, 6));
   """,
   "tests": [{"name": "Plans the release", "kind": "output", "expect": ["{scheduled: [\"Email reminders\", \"Dark mode\", \"Waiting list\"], deferred: [\"Payments\"], weeks: 6}"]},
             {"name": "Skips and continues", "kind": "value", "expr": "planNext([{ name: \"Big\", reach: 100, impact: 3, confidence: 1, effort: 5 }, { name: \"Small\", reach: 10, impact: 1, confidence: 1, effort: 1 }], 2).scheduled.join()", "expect": "Small"}]},
  {"type": "C", "slug": "portfolio-page", "title": "A portfolio summary generator", "objective": "Produce the summary card for a finished project from its data, with checks a reviewer would make.",
   "starter": """
    // portfolioCard(p) where p = { name, tagline, demoUrl, repoUrl, stack: [], metrics: { tests, a11y, bundleKB }, stories: [{ title, result }] }
    // Returns lines:
    //   "<name>: <tagline>"
    //   "Demo: <demoUrl> | Code: <repoUrl>"
    //   "Built with: <stack joined ' · '>"
    //   "Quality: <tests> tests · accessibility <a11y>/100 · <bundleKB> KB JavaScript"
    //   "Stories:" followed by "- <title>: <result>" for each story
    //   "Warnings: <comma-separated list or 'none'>" where warnings are, in this order:
    //     "demo is not https" (demoUrl not starting with https://), "few tests" (tests < 20),
    //     "accessibility below 90" (a11y < 90), "large bundle" (bundleKB > 200), "no stories" (no stories)
    const card = portfolioCard({
      name: "ClassBook", tagline: "Book fitness classes from your phone",
      demoUrl: "https://example.github.io/classbook/", repoUrl: "https://github.com/example/classbook",
      stack: ["JavaScript", "Node test runner", "GitHub Actions"],
      metrics: { tests: 64, a11y: 96, bundleKB: 48 },
      stories: [{ title: "Double bookings on slow Wi-Fi", result: "fixed with a pending state and a unique constraint" }]
    });
    console.log(card.join("\\n"));
   """,
   "instructions": ["Write `portfolioCard(p)`.", "Press **Run Tests**."],
   "sampleInput": "one project", "expectedOutput": "ClassBook: Book fitness classes from your phone\nDemo: https://example.github.io/classbook/ | Code: https://github.com/example/classbook\nBuilt with: JavaScript · Node test runner · GitHub Actions\nQuality: 64 tests · accessibility 96/100 · 48 KB JavaScript\nStories:\n- Double bookings on slow Wi-Fi: fixed with a pending state and a unique constraint\nWarnings: none",
   "hints": ["Build an array of lines and push stories with map.", "Collect warnings in a separate array in the listed order.", "warnings.join(\", \") || \"none\"."],
   "solution": """
    function portfolioCard(p) {
      const m = p.metrics;
      const warnings = [];
      if (!String(p.demoUrl).startsWith("https://")) warnings.push("demo is not https");
      if (m.tests < 20) warnings.push("few tests");
      if (m.a11y < 90) warnings.push("accessibility below 90");
      if (m.bundleKB > 200) warnings.push("large bundle");
      if (!p.stories.length) warnings.push("no stories");
      return [
        p.name + ": " + p.tagline,
        "Demo: " + p.demoUrl + " | Code: " + p.repoUrl,
        "Built with: " + p.stack.join(" · "),
        "Quality: " + m.tests + " tests · accessibility " + m.a11y + "/100 · " + m.bundleKB + " KB JavaScript",
        "Stories:", ...p.stories.map((s) => "- " + s.title + ": " + s.result),
        "Warnings: " + (warnings.join(", ") || "none")
      ];
    }
    const card = portfolioCard({
      name: "ClassBook", tagline: "Book fitness classes from your phone",
      demoUrl: "https://example.github.io/classbook/", repoUrl: "https://github.com/example/classbook",
      stack: ["JavaScript", "Node test runner", "GitHub Actions"],
      metrics: { tests: 64, a11y: 96, bundleKB: 48 },
      stories: [{ title: "Double bookings on slow Wi-Fi", result: "fixed with a pending state and a unique constraint" }]
    });
    console.log(card.join("\\n"));
   """,
   "tests": [{"name": "Card", "kind": "output", "expect": ["ClassBook: Book fitness classes from your phone\nDemo: https://example.github.io/classbook/ | Code: https://github.com/example/classbook\nBuilt with: JavaScript · Node test runner · GitHub Actions\nQuality: 64 tests · accessibility 96/100 · 48 KB JavaScript\nStories:\n- Double bookings on slow Wi-Fi: fixed with a pending state and a unique constraint\nWarnings: none"]},
             {"name": "Warnings", "kind": "value", "expr": "portfolioCard({ name: \"x\", tagline: \"y\", demoUrl: \"http://x\", repoUrl: \"r\", stack: [], metrics: { tests: 5, a11y: 70, bundleKB: 500 }, stories: [] }).at(-1)", "expect": "Warnings: demo is not https, few tests, accessibility below 90, large bundle, no stories"}]}
 ],
 "prediction": {"code": "const rice = (r, i, c, e) => r * i * c / e;\nconsole.log(rice(100, 2, 0.5, 2), rice(1000, 0.25, 1, 1));\n", "question": "What is printed?", "options": ["50 250", "100 250", "50 25", "200 250"], "answer": 0, "explanation": "100 × 2 × 0.5 ÷ 2 = 50; 1000 × 0.25 × 1 ÷ 1 = 250."},
 "debugging": "debug-150",
 "scenario": {"title": "The final presentation", "text": "A learner presented ClassBook in five minutes: a member's story, a live booking on a phone, the decision to start with localStorage and move to an API, 64 tests and a 96 accessibility score, and a RICE-ranked roadmap. The panel's questions were all about the double-booking story, and the learner answered with the commit that fixed it.", "code": "const minutes = 5, tests = 64, a11y = 96;\nconsole.log(minutes + \" minutes, \" + tests + \" tests, accessibility \" + a11y + \"/100\");\n"},
 "quiz": [
  Q("q-150-1", "Concept", "What should a demo be built around?", ["A list of every feature", "A user's journey that solves their problem", "The code editor", "The database schema"], 1, ["Hard to follow.", "Correct.", "Not first.", "Not first."]),
  Q("q-150-2", "Concept", "What does a STAR story contain?", ["Stars and ratings", "Situation, Task, Action, Result", "Start, Test, Assert, Release", "Summary, Timeline, Audience, Risks"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-150-3", "Concept", "What does RICE help with?", ["Testing", "Prioritising ideas by reach, impact, confidence and effort", "Styling", "Deployment"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-150-4", "Identify the bug", "The demo fails because the venue Wi-Fi is down. What should you have prepared?", ["Nothing", "A recording or screenshots as a backup", "A longer talk", "A second laptop only"], 1, ["Risky.", "Correct.", "No.", "Still needs network."]),
  Q("q-150-5", "Compare two solutions", "Explain decisions as 'it's best practice', or with the trade-off you accepted?", ["Best practice", "The trade-off and why it fitted", "Avoid explaining", "Blame the framework"], 1, ["Shows little judgement.", "Correct.", "No.", "No."]),
  Q("q-150-6", "Concept", "How should you use user feedback?", ["Implement every comment", "Group by theme, count, and write prioritised issues with acceptance criteria", "Ignore it", "Only read praise"], 1, ["Unfocused.", "Correct.", "No.", "No."])
 ],
 "summary": ["Demo a user's journey in about five minutes.", "Explain decisions with their trade-offs and real numbers.", "Prepare STAR stories about problems you solved.", "Turn feedback into a RICE-prioritised roadmap."],
 "relatedProject": "project-60", "next": None,
 "prompts": PR("presenting and extending an application", "Explain demos, STAR stories and roadmaps using a chef presenting a new menu, as the analogy.", "Give me a demo plan and ask what to cut to fit five minutes.", "I freeze when asked about my technical decisions.", "Give me three projects to write a demo script, STAR story and roadmap for.", "Review my presentation plan for missing user story, vague results and an unprioritised roadmap.")
}
D150 = {"id": "debug-150", "slug": "rice-zero-effort", "lesson": "lesson-150", "level": 6, "category": "Planning", "title": "One roadmap idea scores Infinity", "env": "worker",
 "problem": "The roadmap ranks 'Fix typo' above everything with a score of Infinity.",
 "reproduce": ["Press **Run Code**.", "Print each idea's effort.", "Check what dividing by zero gives."],
 "expected": "Error: Fix typo: effort must be greater than 0", "actual": "Infinity Fix typo",
 "broken": """
  const ideas = [{ name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 }, { name: "Fix typo", reach: 50, impact: 0.25, confidence: 1, effort: 0 }];
  const rice = (i) => (i.reach * i.impact * i.confidence) / i.effort;
  try {
    for (const i of [...ideas].sort((a, b) => rice(b) - rice(a))) console.log(rice(i), i.name);
  } catch (e) { console.log("Error: " + e.message); }
 """,
 "fixed": """
  const ideas = [{ name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 }, { name: "Fix typo", reach: 50, impact: 0.25, confidence: 1, effort: 0 }];
  const rice = (i) => { if (!(i.effort > 0)) throw new Error(i.name + ": effort must be greater than 0"); return (i.reach * i.impact * i.confidence) / i.effort; };
  try {
    for (const i of [...ideas].sort((a, b) => rice(b) - rice(a))) console.log(rice(i), i.name);
  } catch (e) { console.log("Error: " + e.message); }
 """,
 "hints": ["What is 12.5 / 0 in JavaScript?", "Infinity, which sorts above every real score.", "Validate effort > 0 (use a small value like 0.25 weeks for tiny tasks)."],
 "tests": [{"name": "Rejects zero effort", "kind": "output", "expect": ["Error: Fix typo: effort must be greater than 0"]}],
 "rootCause": "An effort of 0 made the RICE score divide by zero, giving Infinity, which sorted above every real idea.",
 "prevention": ["Validate inputs to scoring formulas.", "Use a minimum effort for tiny tasks.", "Sanity-check that scores are finite."]}

if __name__ == "__main__":
    for L in (L146, L147, L148, L149, L150): write_lesson(L)
    for D in (D146, D147, D148, D149, D150): write_debug(D)
    print("module 30 written")
