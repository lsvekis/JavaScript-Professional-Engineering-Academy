"""Level 1 projects (2–8 and 10). Learners write the logic file; app.js (page wiring) is provided and
explained, because DOM programming is taught in Level 3. Built with project_kit."""
from project_kit import sec, build, prompts

L1_SCOPE = "Level 1 covers values, decisions, loops and functions, so you write the logic file. The page code (app.js) is provided and explained; you will write that kind of code yourself in Level 3."

# ---------------------------------------------------------------- Project 2
P02 = dict(
 number=2, level=1, appTitle="Temperature Conversion Studio", logicFile="convert.js",
 logicIntro="temperature logic. Pure functions: no page access, so they can be tested.",
 appIntro="connects the page to convert.js. Provided complete: you will write code like this in Level 3.",
 summary="Convert between Celsius, Fahrenheit and Kelvin, describe how a temperature feels and print a conversion table.",
 problem="A weather hobbyist reads forecasts from different countries and wants one tool that converts between Celsius, Fahrenheit and Kelvin, says in words how warm it is, and prints a quick reference table. Impossible readings such as text or values below absolute zero must be rejected.",
 scope=L1_SCOPE,
 requirements=["Convert Celsius to Fahrenheit and Kelvin, and back.", "Convert between any two of the three units through one convert function.", "Round results to two decimal places.", "Describe a temperature as Freezing, Cold, Mild, Warm or Hot.", "Reject empty or non-numeric input and temperatures below absolute zero (−273.15 °C).", "Print a Celsius-to-Fahrenheit table for a start, end and step."],
 userStories=["As a traveller, I want to type 30 °C and see it in °F so I know what to pack.", "As a hobbyist, I want a table from −10 °C to 40 °C so I can learn the common values.", "As a developer, I want the conversions covered by tests so I can add units safely."],
 acceptance=["100 °C converts to 212 °F.", "−40 °F converts to −40 °C.", "Typing 'warm' shows 'Enter a number.' next to the value.", "−300 °C shows 'That is below absolute zero.'", "A table from 0 to 20 in steps of 10 shows three lines, starting '0 °C = 32 °F'."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Conversion form, result, description and table form."}, {"name": "Logic", "file": "convert.js", "role": "Pure functions for conversions, descriptions, validation and the table. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Reads the forms, calls convert.js and shows the results. Provided."}],
 flow="Submit → parseTemperature(text, unit) → error? show it : convert(value, from, to) → roundTo → describeTemperature → display",
 html='''
<main class="app">
  <h1>Temperature Conversion Studio</h1>
  <form id="convert-form" novalidate>
    <div class="row">
      <div class="field"><label for="value">Temperature</label><input id="value" name="value" inputmode="decimal" value="100" aria-describedby="value-error"></div>
      <div class="field"><label for="from">From</label><select id="from" name="from"><option value="C">Celsius</option><option value="F">Fahrenheit</option><option value="K">Kelvin</option></select></div>
      <div class="field"><label for="to">To</label><select id="to" name="to"><option value="F">Fahrenheit</option><option value="C">Celsius</option><option value="K">Kelvin</option></select></div>
      <button type="submit">Convert</button>
    </div>
    <p id="value-error" class="error" aria-live="polite"></p>
  </form>
  <p class="big" id="result" role="status">–</p>
  <p id="feel" class="muted"></p>
  <h2>Conversion table</h2>
  <form id="table-form" class="row" novalidate>
    <div class="field"><label for="start">Start °C</label><input id="start" name="start" value="0" size="5"></div>
    <div class="field"><label for="end">End °C</label><input id="end" name="end" value="40" size="5"></div>
    <div class="field"><label for="step">Step</label><input id="step" name="step" value="10" size="5"></div>
    <button type="submit" class="secondary">Show table</button>
  </form>
  <pre id="table" aria-live="polite"></pre>
</main>
''',
 css=".big { font-size: 1.8rem; font-weight: 700; margin: .3em 0; }\npre { background: #f4f6fa; padding: 10px; border-radius: 8px; }",
 logic=[
  sec(0, "", '''
// Rounds a number to a number of decimal places. Provided.
function roundTo(value, places) {
  const factor = 10 ** places;
  return Math.round(value * factor) / factor;
}
'''),
  sec(1, "return the temperature in Fahrenheit: c × 9 / 5 + 32", '''
// Celsius → Fahrenheit.
function celsiusToFahrenheit(c) {
  return c * 9 / 5 + 32;
}
'''),
  sec(1, "return the temperature in Celsius: (f − 32) × 5 / 9", '''
// Fahrenheit → Celsius.
function fahrenheitToCelsius(f) {
  return (f - 32) * 5 / 9;
}
'''),
  sec(1, "return c + 273.15", '''
// Celsius → Kelvin.
function celsiusToKelvin(c) {
  return c + 273.15;
}
'''),
  sec(1, "return k − 273.15", '''
// Kelvin → Celsius.
function kelvinToCelsius(k) {
  return k - 273.15;
}
'''),
  sec(2, "convert any unit to Celsius first, then from Celsius to the target unit; round to 2 places", '''
// Converts value from one unit ("C", "F" or "K") to another, rounded to two decimals.
function convert(value, from, to) {
  let celsius;
  switch (from) {
    case "C": celsius = value; break;
    case "F": celsius = fahrenheitToCelsius(value); break;
    case "K": celsius = kelvinToCelsius(value); break;
    default: return NaN;
  }
  let result;
  if (to === "C") result = celsius;
  else if (to === "F") result = celsiusToFahrenheit(celsius);
  else if (to === "K") result = celsiusToKelvin(celsius);
  else return NaN;
  return roundTo(result, 2);
}
''', ret="NaN"),
  sec(2, 'return "°C", "°F" or "K" for the unit letter', '''
// The symbol shown after a value.
function unitSymbol(unit) {
  if (unit === "K") return "K";
  return "°" + unit;
}
''', ret='""'),
  sec(2, "return Freezing (0 or below), Cold (below 10), Mild (below 20), Warm (below 30) or Hot", '''
// Describes a Celsius temperature in words.
function describeTemperature(celsius) {
  if (celsius <= 0) return "Freezing";
  if (celsius < 10) return "Cold";
  if (celsius < 20) return "Mild";
  if (celsius < 30) return "Warm";
  return "Hot";
}
''', ret='""'),
  sec(3, "convert the text to a number; reject empty text, non-numbers and values below absolute zero", '''
// Checks the text typed for a temperature in a unit.
// Returns { ok: true, value } or { ok: false, error }.
function parseTemperature(text, unit) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isFinite(value)) return { ok: false, error: "Enter a number." };
  const celsius = convert(value, unit, "C");
  if (celsius < -273.15) return { ok: false, error: "That is below absolute zero." };
  return { ok: true, value };
}
''', ret='{ ok: true, value: Number(text) }'),
  sec(3, 'build one line per step: "0 °C = 32 °F", joined with "\\n"; return "" if step is not positive', '''
// A Celsius → Fahrenheit table from start to end (inclusive) in steps, one line per value.
function conversionTable(start, end, step) {
  if (!(step > 0)) return "";
  let text = "";
  for (let c = start; c <= end; c += step) {
    if (text !== "") text += "\\n";
    text += c + " °C = " + roundTo(celsiusToFahrenheit(c), 2) + " °F";
  }
  return text;
}
''', ret='""'),
 ],
 app=[sec(0, "", '''
const form = document.querySelector("#convert-form");
const valueInput = document.querySelector("#value");
const errorEl = document.querySelector("#value-error");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const from = form.from.value, to = form.to.value;
  const parsed = parseTemperature(valueInput.value, from);
  errorEl.textContent = parsed.ok ? "" : parsed.error;
  valueInput.setAttribute("aria-invalid", String(!parsed.ok));
  if (!parsed.ok) { document.querySelector("#result").textContent = "–"; document.querySelector("#feel").textContent = ""; return; }
  const result = convert(parsed.value, from, to);
  document.querySelector("#result").textContent = parsed.value + " " + unitSymbol(from) + " = " + result + " " + unitSymbol(to);
  document.querySelector("#feel").textContent = "It feels: " + describeTemperature(convert(parsed.value, from, "C"));
});

document.querySelector("#table-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const f = event.target;
  document.querySelector("#table").textContent = conversionTable(Number(f.start.value), Number(f.end.value), Number(f.step.value)) || "Enter a start, an end and a step greater than 0.";
});
''')],
 tests=[
  dict(stage=1, name="100 °C is 212 °F", kind="value", expr="celsiusToFahrenheit(100)", expect=212),
  dict(stage=1, name="32 °F is 0 °C", kind="value", expr="fahrenheitToCelsius(32)", expect=0),
  dict(stage=1, name="0 °C is 273.15 K", kind="value", expr="celsiusToKelvin(0)", expect=273.15),
  dict(stage=1, name="0 K is −273.15 °C", kind="value", expr="kelvinToCelsius(0)", expect=-273.15),
  dict(stage=1, name="−40 is the same in °C and °F", kind="value", expr="celsiusToFahrenheit(-40)", expect=-40, hidden=True),
  dict(stage=2, name="convert(100, 'C', 'F') is 212", kind="value", expr="convert(100, 'C', 'F')", expect=212),
  dict(stage=2, name="convert(98.6, 'F', 'C') is 37", kind="value", expr="convert(98.6, 'F', 'C')", expect=37),
  dict(stage=2, name="convert(300, 'K', 'F') rounds to 2 places", kind="value", expr="convert(300, 'K', 'F')", expect=80.33),
  dict(stage=2, name="Converting to the same unit changes nothing", kind="value", expr="convert(12.5, 'C', 'C')", expect=12.5),
  dict(stage=2, name="Unit symbols", kind="value", expr="[unitSymbol('C'), unitSymbol('F'), unitSymbol('K')]", expect=["°C", "°F", "K"]),
  dict(stage=2, name="Descriptions at the boundaries", kind="value", expr="[0, 9.9, 10, 19, 20, 30].map(describeTemperature)", expect=["Freezing", "Cold", "Mild", "Mild", "Warm", "Hot"]),
  dict(stage=3, name="Valid text becomes a number", kind="value", expr="parseTemperature('21.5', 'C')", expect={"ok": True, "value": 21.5}),
  dict(stage=3, name="Text that is not a number is rejected", kind="value", expr="parseTemperature('warm', 'C')", expect={"ok": False, "error": "Enter a number."}),
  dict(stage=3, name="Empty text is rejected", kind="value", expr="parseTemperature('  ', 'F').ok", expect=False),
  dict(stage=3, name="Below absolute zero is rejected in every unit", kind="value", expr="[parseTemperature('-300', 'C').error, parseTemperature('-1', 'K').ok, parseTemperature('-459.67', 'F').ok]", expect=["That is below absolute zero.", False, True]),
  dict(stage=3, name="Table from 0 to 20 in steps of 10", kind="value", expr="conversionTable(0, 20, 10)", expect="0 °C = 32 °F\n10 °C = 50 °F\n20 °C = 68 °F"),
  dict(stage=3, name="A step of 0 gives an empty table (no endless loop)", kind="value", expr="conversionTable(0, 10, 0)", expect="", hidden=True),
 ],
 ui=[
  dict(stage=3, name="Acceptance: 100 °C → 212 °F with a description", kind="check", code="document.querySelector('#convert-form').requestSubmit(); return document.querySelector('#result').textContent === '100 °C = 212 °F' && document.querySelector('#feel').textContent === 'It feels: Hot'", expectText="#result '100 °C = 212 °F', #feel 'It feels: Hot'"),
  dict(stage=3, name="Acceptance: −40 °F → −40 °C", kind="check", code="const f = document.querySelector('#convert-form'); f.value.value = '-40'; f.from.value = 'F'; f.to.value = 'C'; f.requestSubmit(); return document.querySelector('#result').textContent === '-40 °F = -40 °C'", expectText="#result '-40 °F = -40 °C'"),
  dict(stage=3, name="Acceptance: an invalid value shows an error next to the field", kind="check", code="const f = document.querySelector('#convert-form'); f.value.value = '-300'; f.from.value = 'C'; f.requestSubmit(); return document.querySelector('#value-error').textContent === 'That is below absolute zero.' && f.value.getAttribute('aria-invalid') === 'true'", expectText="#value-error message and aria-invalid=true"),
  dict(stage=3, name="Acceptance: the table form prints the table", kind="check", code="const f = document.querySelector('#table-form'); f.start.value = '0'; f.end.value = '20'; f.step.value = '10'; f.requestSubmit(); return document.querySelector('#table').textContent.split('\\n').length === 3", expectText="three table lines"),
 ],
 stages=[
  dict(n=1, slug="core-conversions", title="Core conversions", lessons=["lesson-008", "lesson-021", "lesson-023"], goal="Write the four formulas between Celsius, Fahrenheit and Kelvin.", concepts=["arithmetic", "functions", "return values"],
       steps=["Discover the problem: forecasts arrive in different units.", "Explore the finished app with Explore finished stage, then load the starter.", "Implement celsiusToFahrenheit, fahrenheitToCelsius, celsiusToKelvin and kelvinToCelsius in convert.js.", "Run the tests. Check that −40 is the same in both scales."]),
  dict(n=2, slug="convert-and-describe", title="Convert and describe", lessons=["lesson-013", "lesson-014", "lesson-025"], goal="Convert between any two units through Celsius and describe how a temperature feels.", concepts=["switch", "if/else chains", "combining functions"],
       steps=["Implement convert(value, from, to): first to Celsius, then to the target unit, rounded with roundTo.", "Implement unitSymbol and describeTemperature.", "Test the boundaries: 0, 10, 20 and 30 °C.", "Press Run App and try a conversion: the page uses your functions."]),
  dict(n=3, slug="validate-and-table", title="Validate and table", lessons=["lesson-010", "lesson-016", "lesson-012"], goal="Reject impossible input and print a conversion table with a loop.", concepts=["type conversion", "validation", "for loops", "acceptance tests"],
       steps=["Implement parseTemperature: empty, non-numeric and below absolute zero are errors.", "Implement conversionTable with a for loop; guard against a step of 0.", "Run the logic tests, then the acceptance tests against the page.", "Extend: try one of the extension challenges and add a test for it."]),
 ],
 troubleshooting=[("The result shows NaN.", "A function returned undefined, or a unit letter did not match. Run the logic tests to see which function fails."), ("The page freezes when I show the table.", "The loop never ends when step is 0 or negative. Return \"\" before the loop when step is not greater than 0."), ("98.6 °F shows 36.99999.", "Round the final result with roundTo(result, 2) inside convert.")],
 extensions=["Add the Rankine scale (°R = (°C + 273.15) × 9/5) to convert and unitSymbol, with tests.", "Let the table use any unit pair, not only °C → °F.", "Show a warning when a body temperature in °C is above 38."],
 prompts=prompts("Temperature Conversion Studio", "explain why converting through Celsius means I need only four formulas for three units.", "check my describeTemperature boundaries and my absolute-zero rule in every unit.", "add the Rankine scale."),
 sampleData={"conversions.json": [{"value": 100, "from": "C", "to": "F", "result": 212}, {"value": -40, "from": "F", "to": "C", "result": -40}, {"value": 300, "from": "K", "to": "F", "result": 80.33}, {"value": 98.6, "from": "F", "to": "C", "result": 37}]},
 demo="const f = document.querySelector('#convert-form'); f.value.value = '30'; f.requestSubmit(); document.querySelector('#table-form').requestSubmit();",
)

from projects_l1b import P03, P04, P05, P06
from projects_l1c import P07, P08, P10
PROJECTS = [P02, P03, P04, P05, P06, P07, P08, P10]

if __name__ == "__main__":
    for P in PROJECTS: print(build(P), "written")
