function prepublish(repo) {
  const items = [];
  const check = (name, ok, detail) => items.push(ok ? "✓ " + name : "✗ " + name + ": " + detail);
  const has = (p) => Object.hasOwn(repo.files, p);
  check("README present", has("README.md"), "add README.md");
  check("licence present", has("LICENSE") || has("LICENSE.md"), "no LICENSE file");
  check(".env not published", !has(".env") || repo.gitignore.includes(".env"), ".env would be committed");
  check("example config present", !has(".env") || has(".env.example"), "add .env.example");
  const leaking = Object.keys(repo.files).filter((p) => !repo.gitignore.includes(p) && /(sk_live|sk_test)_[A-Za-z0-9]{6,}/.test(repo.files[p]));
  check("no secrets in files", leaking.length === 0, leaking.join(", "));
  check("demo URL uses https", typeof repo.demoUrl === "string" && repo.demoUrl.startsWith("https://"), repo.demoUrl || "none");
  check("tests passing", repo.testsPassing === true, "fix failing tests");
  return { ready: items.every((i) => i.startsWith("✓")), items };
}
const repo = {
  files: { "README.md": "# App", ".env": "KEY=sk_live_abcdef123", "src/pay.js": "const k = 'sk_test_999999zz';" },
  gitignore: ["node_modules", ".env"], demoUrl: "http://example.github.io/app/", testsPassing: true
};
const r = prepublish(repo);
console.log(r.ready);
console.log(r.items.join("\n"));
