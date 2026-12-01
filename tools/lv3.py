"""Shared helpers for the Level 3 authoring files (Modules 11–15): browser (DOM) examples."""
from module_02 import EX

def DEX(slug, title, explanation, html, code, out, mistakes, challenge, concepts, feature, app, difficulty="beginner", css=None, api=None, preview=None):
    """A DOM example: runs in the sandboxed preview with the given HTML (and CSS); out is the console output."""
    kw = {"env": "dom", "html": html}
    if css: kw["css"] = css
    if api: kw["browserApi"] = api
    if preview: kw["expectedPreview"] = preview
    return EX(slug, title, explanation, code, out, mistakes, challenge, concepts, feature, app, difficulty, **kw)
