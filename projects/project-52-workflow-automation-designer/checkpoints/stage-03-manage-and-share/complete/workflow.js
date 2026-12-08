// workflow.js · a rule engine: operator and action strategies made by factories, rule matching, validation, a workflow runner and import/export.

// Fictional help-desk tickets and the starting rules.
const TICKETS = [
  {
    "id": "T-101",
    "subject": "Refund request for order 88",
    "priority": "high",
    "channel": "email",
    "amount": 120,
    "assignee": "",
    "tags": []
  },
  {
    "id": "T-102",
    "subject": "Password reset not arriving",
    "priority": "normal",
    "channel": "chat",
    "amount": 0,
    "assignee": "",
    "tags": []
  },
  {
    "id": "T-103",
    "subject": "Invoice shows wrong amount",
    "priority": "normal",
    "channel": "email",
    "amount": 340,
    "assignee": "",
    "tags": []
  },
  {
    "id": "T-104",
    "subject": "Website down for our team",
    "priority": "urgent",
    "channel": "phone",
    "amount": 0,
    "assignee": "",
    "tags": []
  },
  {
    "id": "T-105",
    "subject": "Question about refund timing",
    "priority": "low",
    "channel": "chat",
    "amount": 45,
    "assignee": "",
    "tags": []
  }
];
const DEFAULT_RULES = [
  {
    "id": "r1",
    "name": "Money questions to Billing",
    "match": "any",
    "conditions": [
      {
        "field": "subject",
        "op": "contains",
        "value": "refund"
      },
      {
        "field": "subject",
        "op": "contains",
        "value": "invoice"
      }
    ],
    "actions": [
      {
        "type": "assign",
        "value": "Billing"
      },
      {
        "type": "tag",
        "value": "money"
      }
    ]
  },
  {
    "id": "r2",
    "name": "Large amounts need review",
    "match": "all",
    "conditions": [
      {
        "field": "amount",
        "op": "gt",
        "value": "100"
      }
    ],
    "actions": [
      {
        "type": "tag",
        "value": "review"
      }
    ]
  },
  {
    "id": "r3",
    "name": "Outages go on-call",
    "match": "all",
    "conditions": [
      {
        "field": "subject",
        "op": "contains",
        "value": "down"
      }
    ],
    "actions": [
      {
        "type": "priority",
        "value": "urgent"
      },
      {
        "type": "assign",
        "value": "On-call"
      }
    ],
    "stop": true
  },
  {
    "id": "r4",
    "name": "Everything else to Support",
    "match": "all",
    "conditions": [
      {
        "field": "assignee",
        "op": "equals",
        "value": ""
      }
    ],
    "actions": [
      {
        "type": "assign",
        "value": "Support"
      }
    ]
  }
];
const FIELDS = ["subject", "priority", "channel", "amount", "assignee"];

// Factory for the operator strategies. Each one: (actual, expected) => boolean.
function makeOperators() {
  const text = (v) => String(v ?? "").toLowerCase();
  return {
    equals: (a, b) => text(a) === text(b),
    notEquals: (a, b) => text(a) !== text(b),
    contains: (a, b) => text(a).includes(text(b)),
    gt: (a, b) => Number(a) > Number(b),
    lt: (a, b) => Number(a) < Number(b),
  };
}

// Factory for the action strategies. Each one returns a new record.
function makeActions() {
  return {
    tag: (r, v) => (r.tags.includes(v) ? r : { ...r, tags: [...r.tags, v] }),
    assign: (r, v) => ({ ...r, assignee: v }),
    priority: (r, v) => ({ ...r, priority: v }),
  };
}

const OPERATORS = makeOperators();
const ACTIONS = makeActions();
const OP_WORDS = { equals: "is", notEquals: "is not", contains: "contains", gt: "is more than", lt: "is less than" };
const ACTION_WORDS = { tag: "tag", assign: "assign", priority: "set priority" };

// Does the rule match the record?
function matches(rule, record) {
  const test = (c) => OPERATORS[c.op](record[c.field], c.value);
  return rule.match === "any" ? rule.conditions.some(test) : rule.conditions.every(test);
}

// Applies actions in order and returns the new record.
function applyActions(record, actions) {
  return actions.reduce((r, a) => ACTIONS[a.type](r, a.value), record);
}

// The rule in plain words.
function describeRule(rule) {
  const when = rule.conditions.map((c) => c.field + " " + OP_WORDS[c.op] + ' "' + c.value + '"').join(rule.match === "any" ? " or " : " and ");
  const then = rule.actions.map((a) => ACTION_WORDS[a.type] + " " + a.value).join(", ");
  return "When " + when + " → " + then + (rule.stop ? " (then stop)" : "");
}

// Checks a rule. Returns a list of messages (empty when valid).
function validateRule(rule) {
  const errors = [];
  if (!rule || typeof rule !== "object") return ["A rule must be an object."];
  if (!String(rule.name || "").trim()) errors.push("Give the rule a name.");
  const conditions = Array.isArray(rule.conditions) ? rule.conditions : [];
  const actions = Array.isArray(rule.actions) ? rule.actions : [];
  if (!conditions.length) errors.push("Add at least one condition.");
  if (!actions.length) errors.push("Add at least one action.");
  conditions.forEach((c, i) => {
    const n = "Condition " + (i + 1) + ": ";
    if (!FIELDS.includes(c.field)) errors.push(n + 'unknown field "' + c.field + '".');
    if (!Object.hasOwn(OPERATORS, c.op)) errors.push(n + 'unknown operator "' + c.op + '".');
    else if ((c.op === "gt" || c.op === "lt") && (String(c.value).trim() === "" || Number.isNaN(Number(c.value)))) errors.push(n + c.op + " needs a number.");
  });
  actions.forEach((a, i) => {
    const n = "Action " + (i + 1) + ": ";
    if (!Object.hasOwn(ACTIONS, a.type)) errors.push(n + 'unknown action "' + a.type + '".');
    else if (!String(a.value ?? "").trim()) errors.push(n + "needs a value.");
  });
  return errors;
}

// Runs every rule over every record. Returns { records, log, counts, stopped }.
function runWorkflow(rules, records) {
  const log = [];
  const counts = Object.fromEntries(rules.map((r) => [r.id, 0]));
  let stopped = 0;
  const out = records.map((original) => {
    let record = original;
    for (const rule of rules) {
      if (!matches(rule, record)) continue;
      record = applyActions(record, rule.actions);
      counts[rule.id] += 1;
      log.push({ record: record.id, rule: rule.name });
      if (rule.stop) {
        stopped += 1;
        break;
      }
    }
    return record;
  });
  return { records: out, log, counts, stopped };
}

// One line about a run.
function summarize(result) {
  const n = result.records.length, m = result.log.length;
  return n + (n === 1 ? " ticket" : " tickets") + " · " + m + (m === 1 ? " rule match" : " rule matches") + " · " + result.stopped + " stopped early";
}

// Moves a rule up or down (pure).
function moveRule(rules, id, delta) {
  const i = rules.findIndex((r) => r.id === id);
  const j = i + delta;
  const copy = [...rules];
  if (i < 0 || j < 0 || j >= rules.length) return copy;
  [copy[i], copy[j]] = [copy[j], copy[i]];
  return copy;
}

// Rules as a JSON file.
function exportRules(rules) {
  return JSON.stringify({ version: 1, rules }, null, 2);
}

// Reads a workflow file. Returns { rules, errors }; invalid rules are left out.
function importRules(text) {
  let data;
  try {
    data = JSON.parse(text);
  } catch (e) {
    return { rules: [], errors: ["The file is not valid JSON."] };
  }
  if (!data || data.version !== 1 || !Array.isArray(data.rules)) return { rules: [], errors: ["Not a workflow file."] };
  const rules = [], errors = [];
  data.rules.forEach((rule, i) => {
    const problems = validateRule(rule);
    if (problems.length) errors.push(...problems.map((p) => "Rule " + (i + 1) + " (" + (rule && rule.name ? rule.name : "no name") + "): " + p));
    else rules.push({ ...rule, id: String(rule.id || "r" + (i + 1)) });
  });
  return { rules, errors };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { TICKETS, DEFAULT_RULES, FIELDS, OPERATORS, ACTIONS, OP_WORDS, ACTION_WORDS, makeOperators, makeActions, matches, applyActions, describeRule, validateRule, runWorkflow, summarize, moveRule, exportRules, importRules };
}
