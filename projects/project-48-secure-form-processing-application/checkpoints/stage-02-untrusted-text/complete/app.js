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
  for (const f of FIELDS) {
    $(f + "-error").textContent = errors[f] || "";
    $(f).setAttribute("aria-invalid", String(Boolean(errors[f])));
  }
}

// Live password strength.
function bindStrength() {
  $("password").addEventListener("input", () => {
    const s = passwordStrength($("password").value);
    $("strength-meter").value = s.score;
    $("strength").textContent = s.label + (s.tips.length ? ": " + s.tips[0] : "");
  });
}

// The submission flow.
function bindSubmit() {
  $("signup").addEventListener("submit", (event) => {
    event.preventDefault();
    const gate = limiter.attempt();
    if (!gate.allowed) {
      $("form-status").textContent = "Too many attempts. Try again in " + Math.ceil(gate.retryInMs / 1000) + " s.";
      return;
    }
    if (!verifyToken($("csrf").value, sessionToken)) {
      $("form-status").textContent = "This form has expired. Reload the page and try again.";
      log("Rejected: bad CSRF token");
      return;
    }
    const data = Object.fromEntries(FIELDS.map((f) => [f, $(f).value]));
    const r = validateSignup(data);
    showErrors(r.errors);
    if (!r.ok) {
      $("form-status").textContent = "Please fix " + Object.keys(r.errors).length + " field(s).";
      $(Object.keys(r.errors)[0]).focus();
      return;
    }
    $("form-status").textContent = "Welcome, " + r.value.name + ".";
    log(JSON.stringify(redact({ ...data, email: r.value.email })));
  });
}

// The comment preview: always text, never HTML.
function bindComment() {
  $("comment").addEventListener("input", () => {
    const clean = cleanComment($("comment").value);
    $("preview").textContent = clean;
    $("escaped").textContent = escapeHtml(clean);
  });
}

bindStrength();
bindSubmit();
bindComment();
