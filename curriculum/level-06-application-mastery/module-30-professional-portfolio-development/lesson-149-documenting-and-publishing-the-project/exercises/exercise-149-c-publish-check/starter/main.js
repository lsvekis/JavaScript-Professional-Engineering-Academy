// prepublish(repo) where repo = { files: { path: text }, gitignore: [paths], demoUrl, testsPassing }
// Returns { ready, items } where items are "✓ <check>" or "✗ <check>: <detail>", in this order:
//   "README present"          -> README.md exists
//   "licence present"         -> LICENSE or LICENSE.md exists
//   ".env not published"      -> if .env exists it must be in gitignore (detail: ".env would be committed")
//   "example config present"  -> .env.example exists when .env exists (skip this check, still ✓, when there is no .env)
//   "no secrets in files"     -> no non-ignored file matches /(sk_live|sk_test)_[A-Za-z0-9]{6,}/ (detail: the file names joined ', ')
//   "demo URL uses https"     -> demoUrl starts with https:// (detail: the url or "none")
//   "tests passing"           -> testsPassing is true
// ready is true when every item starts with ✓.
const repo = {
  files: { "README.md": "# App", ".env": "KEY=sk_live_abcdef123", "src/pay.js": "const k = 'sk_test_999999zz';" },
  gitignore: ["node_modules", ".env"], demoUrl: "http://example.github.io/app/", testsPassing: true
};
const r = prepublish(repo);
console.log(r.ready);
console.log(r.items.join("\n"));
