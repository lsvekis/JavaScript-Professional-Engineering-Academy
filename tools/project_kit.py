"""Project kit: builds a staged browser project from one compact spec.

A project's JavaScript files are lists of sections. Each section belongs to a stage (0 = provided).
Stage k's starter has every section of stage < k finished and the rest as TODO stubs; stage k's
complete files have every section of stage <= k finished. The stub keeps the function's comments
and signature, adds a TODO line, and (optionally) returns a safe default so the page still loads.

Tests: `logic` (value/throws tests run against the logic files in the worker, each tagged with a stage)
and `ui` (check tests run against the page, each tagged with a stage). Node unit tests are generated
from the logic tests, so the downloaded project can be checked with `node --test`.
"""
import json, os, re, shutil
from authoring import w, d, REPO

BASE_CSS = d('''
.app { max-width: 640px; margin: 0 auto; font: 16px/1.5 system-ui, sans-serif; color: #1b1f2a; }
h1 { font-size: 1.55rem; margin: .2em 0 .5em; }
h2 { font-size: 1.15rem; margin: 1em 0 .4em; }
.field { display: grid; gap: 4px; margin-bottom: 10px; }
.row { display: flex; flex-wrap: wrap; gap: 8px; align-items: end; }
label { font-weight: 600; }
input, select, textarea { font: inherit; padding: 6px 8px; border: 1px solid #b9c1cf; border-radius: 8px; background: #fff; color: inherit; }
input[aria-invalid="true"], select[aria-invalid="true"], textarea[aria-invalid="true"] { border-color: #b3261e; }
.error { color: #b3261e; margin: 0; min-height: 1.2em; font-size: .9rem; }
button { font: inherit; font-weight: 600; padding: 7px 14px; border-radius: 8px; border: 0; background: #2f5bd3; color: #fff; cursor: pointer; }
button.secondary { background: #e7ebf3; color: #1b1f2a; }
button:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible, a:focus-visible { outline: 3px solid #2f5bd3; outline-offset: 2px; }
.result { display: grid; grid-template-columns: 1fr auto; gap: 4px 16px; }
.result dd { margin: 0; text-align: right; font-variant-numeric: tabular-nums; font-weight: 700; }
table { border-collapse: collapse; width: 100%; }
th, td { text-align: left; padding: 5px 8px; border-bottom: 1px solid #dde2ea; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
.list { list-style: none; padding: 0; margin: 0; display: grid; gap: 6px; }
.list li { border: 1px solid #dde2ea; border-radius: 8px; padding: 8px 10px; display: flex; gap: 8px; align-items: center; justify-content: space-between; }
.muted { color: #5b6475; }
.badge { display: inline-block; padding: 1px 8px; border-radius: 99px; background: #e7ebf3; font-size: .85rem; }
.ok { color: #1f7a3a; } .warn { color: #a05a00; } .bad { color: #b3261e; }
[hidden] { display: none !important; }
''')

def sec(stage, todo, code, ret=None):
    """A section of a file. stage 0 = provided. ret = JS expression a stub returns (keeps the page working)."""
    return {"stage": stage, "todo": todo, "code": d(code).strip("\n") + "\n", "ret": ret}

def _stub(s):
    lines = s["code"].rstrip("\n").split("\n")
    i = next((k for k, l in enumerate(lines) if re.match(r"^(async\s+)?function\s+\w+", l)), None)
    c = next((k for k, l in enumerate(lines) if re.match(r"^class\s+\w+", l)), None)
    if i is None and c is not None:  # a class: keep the declaration, leave the body empty
        return "\n".join(lines[:c + 1] + ["  // TODO (stage %d): %s" % (s["stage"], s["todo"]), "}"]) + "\n"
    if i is None:
        raise ValueError("Only function sections can be stubbed: " + lines[0])
    head = lines[:i + 1]
    while not head[-1].rstrip().endswith("{"):  # multi-line signature
        i += 1; head.append(lines[i])
    body = ["  // TODO (stage %d): %s" % (s["stage"], s["todo"])]
    if s["ret"] is not None: body.append("  return %s;" % s["ret"])
    return "\n".join(head + body + ["}"]) + "\n"

def _compose(header, sections, upto, finished_below):
    out = [header.rstrip("\n") + "\n"] if header else []
    for s in sections:
        done = s["stage"] == 0 or s["stage"] < finished_below or s["stage"] <= upto
        out.append(s["code"] if done else _stub(s))
    return "\n".join(out)

def _names(text, kind):
    return re.findall(r"^(?:async\s+)?(?:function|class)\s+(\w+)" if kind == "fn" else r"^const\s+(\w+)", text, flags=re.M)

def build(P):
    num = P["number"]; pid = "project-%02d" % num
    man = json.load(open(os.path.join(REPO, "manifest/curriculum.json")))
    M = next(x for x in man["projects"] if x["id"] == pid)
    root = os.path.join(REPO, M["path"])
    for sub in ("checkpoints", "solution", "starter", "tests", "sample-data"):
        p = os.path.join(root, sub)
        if os.path.isdir(p): shutil.rmtree(p)
    logic_name, app_name = P["logicFile"], "app.js"
    data_name = P.get("dataFile")
    scripts = ([data_name] if data_name else []) + [logic_name, app_name]
    stages = P["stages"]; last = stages[-1]["n"]
    html = d(P["html"]).strip("\n") + "\n"
    head = '<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>%s</title>\n  <link rel="stylesheet" href="style.css">\n</head>\n<body>\n' % P["appTitle"]
    tail = "".join('  <script src="%s"></script>\n' % s for s in scripts) + "</body>\n</html>\n"
    INDEX = head + "\n".join("  " + l if l.strip() else l for l in html.rstrip("\n").split("\n")) + "\n" + tail
    CSS = BASE_CSS + ("\n" + d(P["css"]).strip("\n") + "\n" if P.get("css") else "")
    logic_head = "// %s · %s\n" % (logic_name, P["logicIntro"])
    app_head = "// app.js · %s\n" % P["appIntro"]
    exports_fn = lambda text: "\nif (typeof module !== \"undefined\" && module.exports) {\n  module.exports = { %s };\n}\n" % ", ".join(_names(text, "const") + _names(text, "fn"))

    def files(starter_of=None, complete_of=None):
        k = starter_of if starter_of is not None else complete_of
        upto = k - 1 if starter_of is not None else k
        logic = _compose(logic_head, P["logic"], upto, 0)
        logic += exports_fn(logic)
        app = _compose(app_head, P["app"], upto, 0)
        f = {"index.html": INDEX, "style.css": CSS, logic_name: logic, app_name: app}
        for fn, txt in P.get("extra", {}).items():  # provided files that the page does not load (e.g. cli.js for Node)
            f[fn] = d(txt).strip("\n") + "\n"
        if data_name:
            data = d(P["data"]).strip("\n") + "\n"
            data += "\nif (typeof module !== \"undefined\" && module.exports) {\n  module.exports = { %s };\n}\n" % ", ".join(_names(data, "const"))
            f[data_name] = data
        return f

    strip = lambda t: {k: v for k, v in t.items() if k != "stage"}
    meta = []
    for s in stages:
        n = s["n"]
        sdir = "checkpoints/stage-%02d-%s" % (n, s["slug"])
        st, co = files(starter_of=n), files(complete_of=n)
        if st == co: raise ValueError("%s stage %d starter equals complete" % (pid, n))
        for kind, fs in (("starter", st), ("complete", co)):
            for fn, txt in fs.items(): w(os.path.join(root, sdir, kind, fn), txt)
        ui = [strip(t) for t in P.get("ui", []) if t["stage"] <= n]
        lg = [strip(t) for t in P["tests"] if t["stage"] <= n]
        own = [t for t in P.get("ui", []) + P["tests"] if t["stage"] == n]
        if not own: raise ValueError("%s stage %d has no tests of its own" % (pid, n))
        t = {"stage": n, "runtime": "dom", "tests": ui}
        if lg: t["logicTests"] = lg
        w(os.path.join(root, sdir, "tests.json"), json.dumps(t, indent=2, ensure_ascii=False))
        w(os.path.join(root, sdir, "README.md"), "# Stage %d · %s\n\n%s\n\n**Builds on lessons:** %s\n\n## Steps\n\n%s\n\n`starter/` is where this stage begins; `complete/` is the finished stage. Open `complete/index.html` in a browser to use it without the website.\n" % (n, s["title"], s["goal"], ", ".join(s["lessons"]), "\n".join("%d. %s" % (i + 1, x) for i, x in enumerate(s["steps"]))))
        m = {k: v for k, v in s.items()}
        m.update({"env": "dom", "level": P["level"], "scripts": scripts, "dir": sdir, "starterFiles": sorted(st), "completeFiles": sorted(co)})
        if P.get("inspect"): m["inspect"] = P["inspect"]
        meta.append(m)
    for fn, txt in files(starter_of=stages[0]["n"]).items(): w(os.path.join(root, "starter", fn), txt)
    sol = files(complete_of=last)
    for fn, txt in sol.items(): w(os.path.join(root, "solution", fn), txt)
    # Node unit tests generated from the logic tests
    req = ([data_name] if data_name else []) + [logic_name]
    names = sorted(set(_names(sol[logic_name], "fn") + _names(sol[logic_name], "const") + (_names(sol[data_name], "const") if data_name else [])))
    lines = ['// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.', 'const test = require("node:test");', 'const assert = require("node:assert/strict");', 'const path = require("node:path");'] + (
            ['// The browser loads %s first as a script; in Node its values become globals the same way.' % data_name, 'Object.assign(globalThis, require(path.join(__dirname, "../solution/%s")));' % data_name] if data_name and P.get("dataGlobal") else []) + [
             "const lib = Object.assign({}, %s);" % ", ".join('require(path.join(__dirname, "../solution/%s"))' % f for f in req),
             "const { %s } = lib;" % ", ".join(names),
             "// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).",
             "const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);", ""]
    for t in P["tests"]:
        aw = "await" in t["expr"]
        if t["kind"] == "value": body = ("same(await (%s), %s);" if aw else "same(%s, %s);") % (t["expr"], json.dumps(t["expect"], ensure_ascii=False))
        elif t["kind"] == "throws": body = "assert.throws(() => %s);" % t["expr"]
        else: continue
        lines.append(("test(%s, async () => {\n  %s\n});" if aw else "test(%s, () => {\n  %s\n});") % (json.dumps("Stage %d: %s" % (t["stage"], t["name"]), ensure_ascii=False), body))
    tfile = re.sub(r"\.js$", "", logic_name) + ".test.js"
    w(os.path.join(root, "tests", tfile), "\n".join(lines) + "\n")
    w(os.path.join(root, "tests/README.md"), "# Tests\n\n- `%s`: Node.js unit tests for `solution/%s`, generated from the stage logic tests. Run `node --test` from the project folder (Node 18+).\n- `checkpoints/stage-*/tests.json`: the checks the website runs for each stage: `logicTests` run against the logic files, `tests` run against the page.\n" % (tfile, logic_name))
    for fn, val in P.get("sampleData", {}).items():
        w(os.path.join(root, "sample-data", fn), json.dumps(val, indent=2, ensure_ascii=False))
    project = {
        "id": pid, "title": M["title"], "level": P["level"], "runtime": M["runtime"], "version": "1.0.0",
        "summary": P["summary"], "problem": P["problem"], "scope": P["scope"],
        "requirements": P["requirements"], "userStories": P["userStories"], "acceptance": P["acceptance"],
        "architecture": {"layers": P["layers"], "flow": P["flow"]},
        "stages": meta, "files": {"starter": sorted(files(starter_of=stages[0]["n"])), "solution": sorted(sol)},
        "tests": {"browser": "checkpoints/stage-*/tests.json", "node": "tests/" + tfile},
        "sampleData": ["sample-data/" + f for f in P.get("sampleData", {})],
        "troubleshooting": [{"problem": a, "fix": b} for a, b in P["troubleshooting"]],
        "extensions": P["extensions"], "prompts": P["prompts"],
    }
    if P.get("demo"): project["demo"] = P["demo"]
    if P.get("note"): project["recurring"] = P["note"]
    w(os.path.join(root, "project.json"), json.dumps(project, indent=2, ensure_ascii=False))
    return pid

def prompts(title, stage_task, review_task, extend_task):
    """Three structured prompts (Context / Task / Constraints / Expected behaviour / Testing)."""
    return [
        "Context: I am building the academy's %s. Task: %s Constraints: explain the idea and point to the line that matters; do not write the whole solution. Expected behaviour: I can finish the stage myself. Testing: suggest two inputs that would show whether my code is right." % (title, stage_task),
        "Context: My %s passes the visible tests. Task: %s Constraints: do not rewrite my code; list issues in order of importance. Expected behaviour: I understand each issue and can fix it. Testing: give one test case per issue." % (title, review_task),
        "Context: I finished the %s. Task: help me plan this extension: %s Constraints: keep the logic file free of page code; existing tests must still pass. Expected behaviour: a short plan with the functions to add or change. Testing: describe the new tests I should write first." % (title, extend_task),
    ]
