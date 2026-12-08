// app.js · applies the rules to a sign-up form and a comment box, and shows a redacted log. You write this file.

const $ = (id) => document.querySelector("#" + id);
const FIELDS = ["name", "email", "password", "confirm", "age"];
let limiter = createRateLimiter({ limit: 3, windowMs: 60000 });
const sessionToken = makeToken(crypto.getRandomValues(new Uint8Array(16)));
$("csrf").value = sessionToken;
// Adds a line to the server log.
function log(entry) {
  $("log").textContent += entry + "\n";
}

// Shows the errors next to their fields.
function showErrors(errors) {
  // TODO (stage 1): for each field: the message (or '') in #<field>-error and aria-invalid true/false on the input
}

// Live password strength.
function bindStrength() {
  // TODO (stage 1): on password input: set the meter value and '#strength' to '<label>' plus the first tip
}

// The submission flow.
function bindSubmit() {
  // TODO (stage 1): submit: rate limit, token, validate, showErrors; focus the first invalid field; on success 'Welcome, <name>.' and log(JSON.stringify(redact(data)))
}

// The comment preview: always text, never HTML.
function bindComment() {
  // TODO (stage 2): on #comment input: #preview.textContent = cleanComment(value); #escaped.textContent = escapeHtml(cleaned)
}

bindStrength();
bindSubmit();
bindComment();
