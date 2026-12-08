// app.js · draws the document picker, the local analysis, the AI results with their checks, and the provider and outage controls. You write this file.

const $ = (id) => document.querySelector("#" + id);
const fixture = createFixtureProvider();
const practice = createPracticeAiProvider({ fetchFn: (...args) => fetch(...args) });
// The practice AI answers only on the academy website, where the sandbox provides it.
const practiceAvailable = typeof academy === "object";
let ready = Promise.resolve();

// The document picker.
function bindDocuments() {
  $("doc").replaceChildren(...DOCUMENTS.map((d) => Object.assign(document.createElement("option"), { value: d.id, textContent: d.title })));
  $("text").value = DOCUMENTS[0].text;
  $("doc").addEventListener("change", () => {
    $("text").value = DOCUMENTS.find((d) => d.id === $("doc").value).text;
    renderLocal();
  });
  $("text").addEventListener("input", renderLocal);
}

// Local analysis: instant and works offline.
function renderLocal() {
  const text = $("text").value;
  const s = wordStats(text);
  $("stats").textContent = s.words + " words · " + s.sentences + " sentences · " + s.readingMinutes + " min read · " + s.avgSentence + " words per sentence";
  $("keywords").replaceChildren(...keywords(text).map((k) => Object.assign(document.createElement("li"), { textContent: k.word + " (" + k.count + ")" })));
  const e = extractEntities(text);
  const money = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" });
  const lines = [...e.emails.map((x) => "Email: " + x), ...e.dates.map((x) => "Date: " + x), ...e.amounts.map((x) => "Amount: " + money.format(x))];
  $("entities").replaceChildren(...(lines.length ? lines : ["No emails, dates or amounts found."]).map((t) => Object.assign(document.createElement("li"), { textContent: t })));
}

// Runs the AI part of the analysis.
async function analyze() {
  const providers = chooseProviders();
  const text = $("text").value;
  if (!text.trim()) {
    $("status").textContent = "Add some text first.";
    return;
  }
  $("status").textContent = "Analyzing with " + providers[0].name + "…";
  $("ai").setAttribute("aria-busy", "true");
  $("analyze").disabled = true;
  try {
    const result = await analyzeDocument(text, providers);
    $("summary").textContent = result.summary.text;
    $("summary-by").textContent = "By " + result.summary.by;
    $("sentiment").textContent = "Sentiment: " + result.sentiment.text + " (by " + result.sentiment.by + ")";
    renderCheck(result);
    $("status").textContent = "Done.";
  } catch (error) {
    $("status").textContent = error.message;
  } finally {
    $("ai").setAttribute("aria-busy", "false");
    $("analyze").disabled = false;
  }
}

// Buttons and provider controls.
function bindAnalyze() {
  $("analyze").addEventListener("click", () => {
    ready = analyze();
  });
  if (!practiceAvailable) $("provider").querySelector("[value=practice]").disabled = true;
}

// The providers to try, in order.
function chooseProviders() {
  let first = $("provider").value === "practice" && practiceAvailable ? practice : fixture;
  if ($("outage").checked) {
    const real = first;
    first = { name: real.name, complete: async () => { throw new Error("AI service unavailable (simulated)."); } };
  }
  return first === fixture ? [fixture] : [first, fixture];
}

// Shows the verification and any fallback.
function renderCheck(result) {
  const c = result.summary.check;
  $("summary-check").className = c.ok ? "ok" : "warn";
  $("summary-check").textContent = c.ok ? "Checked: every number and email appears in the document." : "Check failed: " + c.problems.join(" ");
  const failures = result.summary.failures.map((f) => f.replace(/^[^:]+: /, ""));
  if (failures.length) $("summary-by").textContent = "Used " + result.summary.by + " after: " + failures.join("; ");
}

bindDocuments();
bindAnalyze();
renderLocal();
ready = analyze();
