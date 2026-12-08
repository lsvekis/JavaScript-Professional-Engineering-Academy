// app.js · draws the document picker, the local analysis, the AI results with their checks, and the provider and outage controls. You write this file.

const $ = (id) => document.querySelector("#" + id);
const fixture = createFixtureProvider();
const practice = createPracticeAiProvider({ fetchFn: (...args) => fetch(...args) });
// The practice AI answers only on the academy website, where the sandbox provides it.
const practiceAvailable = typeof academy === "object";
let ready = Promise.resolve();

// The document picker.
function bindDocuments() {
  // TODO (stage 1): fill #doc with the DOCUMENTS (value = id), put the first text in #text; changing #doc replaces the text; both re-render the local analysis
}

// Local analysis: instant and works offline.
function renderLocal() {
  // TODO (stage 1): #stats '45 words · 5 sentences · 1 min read · 9 words per sentence'; keyword chips 'onboarding (3)'; entities 'Email: …', 'Date: …', 'Amount: $4,500.00' (or 'No emails, dates or amounts found.')
}

// Runs the AI part of the analysis.
async function analyze() {
  // TODO (stage 2): status 'Analyzing with <name>…', aria-busy and a disabled button while waiting; render the summary, 'By <name>' and 'Sentiment: x (by <name>)'; on error show it in #status
}

// Buttons and provider controls.
function bindAnalyze() {
  // TODO (stage 2): the Analyze button sets ready = analyze(); disable the practice option when practiceAvailable is false
}

// The providers to try, in order.
function chooseProviders() {
  // TODO (stage 3): [selected provider (wrapped to throw 'AI service unavailable (simulated).' when #outage is checked), then the fixture as the fallback]
  return [fixture];
}

// Shows the verification and any fallback.
function renderCheck(result) {
  // TODO (stage 3): #summary-check: 'Checked: every number and email appears in the document.' (class ok) or 'Check failed: …' (class warn); add 'Used <by> after: <failures>' to #summary-by when there were failures
}

bindDocuments();
bindAnalyze();
renderLocal();
ready = analyze();
