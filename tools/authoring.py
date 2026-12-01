"""Authoring helper: writes canonical lesson files into the repository.

The repository files (lesson.json, example files, exercise folders, debugging folders) are the
canonical source after they are written. This helper only exists to create them consistently.
"""
import json, os, textwrap

import os as _os
REPO = _os.path.abspath(_os.path.join(_os.path.dirname(__file__), ".."))
MAN = json.load(open(os.path.join(REPO, "manifest/curriculum.json")))


def lesson_meta(n):
    return next(l for l in MAN["lessons"] if l["number"] == n)


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not text.endswith("\n"):
        text += "\n"
    open(path, "w", encoding="utf-8").write(text)


def d(s):
    return textwrap.dedent(s).strip("\n") + "\n"


def write_lesson(L):
    meta = lesson_meta(L["number"])
    root = os.path.join(REPO, meta["path"])
    out = {k: v for k, v in L.items() if k not in ("examples", "exercises")}
    st = dict(L["starter"])
    if not st.get("html") and "document" in st["code"] and L["examples"][0].get("env") == "dom":
        # a browser starter runs against the first example's page unless it brings its own
        st["html"] = L["examples"][0]["html"]
        if L["examples"][0].get("css"): st["css"] = L["examples"][0]["css"]
    for k in ("html", "css"):
        if st.get(k): st[k] = d(st[k])
    if st.get("html"): st["env"] = "dom"
    out["starter"] = st
    out.update({"id": meta["id"], "title": meta["title"], "slug": meta["slug"], "module": meta["module"], "level": meta["level"], "version": "1.0.0"})
    exs = []
    for i, e in enumerate(L["examples"], 1):
        eid = "ex-%03d-%02d" % (L["number"], i)
        base = "examples/%s-%s" % (eid, e["slug"])
        files = {"js": base + ".js"}
        w(os.path.join(root, files["js"]), d(e["code"]))
        if e.get("html"):
            files["html"] = base + ".html"
            w(os.path.join(root, files["html"]), d(e["html"]))
        if e.get("css"):
            files["css"] = base + ".css"
            w(os.path.join(root, files["css"]), d(e["css"]))
        m = {k: v for k, v in e.items() if k not in ("code", "html", "css", "slug")}
        m.update({"id": eid, "files": files})
        m.setdefault("env", "worker")
        exs.append(m)
    out["examples"] = exs
    xs = []
    for x in L["exercises"]:
        xid = "exercise-%03d-%s" % (L["number"], x["type"].lower())
        xdir = "exercises/%s-%s" % (xid, x["slug"])
        w(os.path.join(root, xdir, "starter/main.js"), d(x["starter"]))
        w(os.path.join(root, xdir, "solution/main.js"), d(x["solution"]))
        for kind in ("starter", "solution"): write_page_files(os.path.join(root, xdir, kind), x["title"], x.get("html"), x.get("css"))
        w(os.path.join(root, xdir, "tests/tests.json"), json.dumps({"exercise": xid, "runtime": x.get("env", "worker"), "tests": x["tests"]}, indent=2))
        meta_x = {k: (d(v) if k in ("html", "css") else v) for k, v in x.items() if k not in ("starter", "solution", "tests", "slug")}
        meta_x.update({"id": xid, "dir": xdir})
        w(os.path.join(root, xdir, "exercise.json"), json.dumps(meta_x, indent=2, ensure_ascii=False))
        xs.append(xid)
    out["exercises"] = xs
    w(os.path.join(root, "lesson.json"), json.dumps(out, indent=2, ensure_ascii=False))
    return root


def page_html(title, body, css):
    """A standalone page for a DOM exercise or investigation folder, so the download opens in a browser."""
    head = '<link rel="stylesheet" href="style.css">' if css else ""
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n%s\n</head>\n<body>\n%s\n<script src="main.js"></script>\n</body>\n</html>\n' % (title, head, d(body).strip()))

def write_page_files(folder, title, html, css):
    if not html: return
    w(os.path.join(folder, "index.html"), page_html(title, html, css))
    if css: w(os.path.join(folder, "style.css"), d(css))

def write_debug(D):
    root = os.path.join(REPO, "debugging", D["id"] + "-" + D["slug"])
    w(os.path.join(root, "broken/main.js"), d(D["broken"]))
    w(os.path.join(root, "fixed/main.js"), d(D["fixed"]))
    for kind in ("broken", "fixed"): write_page_files(os.path.join(root, kind), D["title"], D.get("html"), D.get("css"))
    w(os.path.join(root, "tests/tests.json"), json.dumps({"investigation": D["id"], "runtime": D.get("env", "worker"), "tests": D["tests"]}, indent=2))
    m = {k: (d(v) if k in ("html", "css") else v) for k, v in D.items() if k not in ("broken", "fixed", "tests")}
    w(os.path.join(root, "investigation.json"), json.dumps(m, indent=2, ensure_ascii=False))
