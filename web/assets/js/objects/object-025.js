// Learning object 025: Nested object explorer. Follows a property path one step at a time and shows where a plain chain would throw.
import { h, announce, exprField, chips, report, FMT } from "./kit.js";

// "customer.address.city" or "lines[0].name" -> ["customer", "address", "city"] / ["lines", "0", "name"]
export function splitPath(path) {
  return String(path).replace(/^\s*(data)?\.?/, "").split(/\.|\[|\]/).map((s) => s.trim().replace(/^["']|["']$/g, "")).filter(Boolean);
}

export function mount(host, cfg) {
  host.innerHTML = "";
  const obj = exprField("Data", cfg.start || "{ id: 7, customer: { name: \"Ada\", address: { city: \"York\" } }, lines: [{ name: \"Mug\", qty: 2 }] }", go);
  const path = exprField("Path from data", cfg.path || "customer.address.city", go);
  const steps = h("div", { class: "path-steps", "aria-label": "Each step of the path" });
  const err = h("div"), verdict = h("p", { class: "feedback" }), code = h("pre", { class: "mono small path-code" });
  host.append(obj.el, path.el, h("div", { class: "runbar" }, h("button", { type: "button", class: "primary", onclick: go }, "Follow path")),
    chips("Paths", cfg.paths || ["customer.address.city", "customer.phone.mobile", "lines[0].name", "lines[3].name", "customer.name.length"], (p) => { path.input.value = p; go(); }),
    h("h3", {}, "Step by step"), steps, verdict, code, err);
  async function go() {
    const keys = splitPath(path.input.value);
    const src = FMT + "let __c = (\n" + obj.input.value + "\n);\nconst __steps = [];\nlet __broke = -1;\nconst __keys = " + JSON.stringify(keys) + ";\n" +
      "for (let i = 0; i < __keys.length; i++) { if (__c === null || __c === undefined) { __broke = i; break; } __c = __c[__keys[i]]; __steps.push([__keys[i], __f(__c), Array.isArray(__c) ? \"array\" : __c === null ? \"null\" : typeof __c]); }\n" +
      "console.log(JSON.stringify({ steps: __steps, broke: __broke }));\n";
    steps.innerHTML = "";
    const r = await report(src, err); if (!r) return;
    steps.append(h("span", { class: "path-step mono" }, "data"));
    r.steps.forEach(([k, v, t]) => steps.append(h("span", { "aria-hidden": "true" }, "→"), h("span", { class: "path-step mono" + (v === "undefined" || v === "null" ? " missing" : "") }, (/^\d+$/.test(k) ? "[" + k + "]" : "." + k) + " = " + v + "  (" + t + ")")));
    const plain = "data" + keys.map((k) => /^\d+$/.test(k) ? "[" + k + "]" : "." + k).join("");
    const opt = "data" + keys.map((k, i) => (i ? "?." : ".") + (/^\d+$/.test(k) ? "[" + k + "]" : k)).join("").replace(/\?\.\[/g, "?.[").replace(/\.\[/g, "[");
    if (r.broke >= 0) {
      const at = keys[r.broke], prev = r.steps[r.steps.length - 1];
      steps.append(h("span", { "aria-hidden": "true" }, "→"), h("span", { class: "path-step mono missing" }, (/^\d+$/.test(at) ? "[" + at + "]" : "." + at) + " = TypeError"));
      verdict.className = "feedback no";
      verdict.textContent = "The step before ." + at + " is " + prev[1] + ", so the plain chain throws TypeError: Cannot read properties of " + prev[1] + ". The optional chain gives undefined instead.";
    } else {
      const last = r.steps[r.steps.length - 1];
      verdict.className = "feedback " + (last && last[1] !== "undefined" ? "ok" : "no");
      verdict.textContent = last && last[1] !== "undefined" ? "Every step exists. The path reads " + last[1] + "." : "The last property is missing, so the path reads undefined (no error, because the object before it exists).";
    }
    code.textContent = "Plain:     " + plain + "\nOptional:  " + opt + "\nFallback:  " + opt + " ?? \"Unknown\"";
    announce(verdict.textContent);
  }
  return go();
}
