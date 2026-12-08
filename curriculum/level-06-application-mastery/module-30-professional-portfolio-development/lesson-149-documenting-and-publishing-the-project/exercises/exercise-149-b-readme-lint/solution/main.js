function lintReadme(md) {
  const problems = [];
  const lines = md.split("\n");
  const first = lines.find((l) => l.trim());
  if (!first || !first.startsWith("# ")) problems.push("missing title");
  for (const name of ["Getting started", "Features", "Testing", "Licence"]) {
    if (!lines.some((l) => l.trim() === "## " + name)) problems.push("missing section: " + name);
  }
  if (!lines.some((l) => /demo/i.test(l) && /https:\/\//.test(l))) problems.push("no live demo link");
  if (!/!\[[^\]]*\]\([^)]+\)/.test(md)) problems.push("no screenshot");
  if (/(sk|key|token)_[A-Za-z0-9]{8,}/.test(md)) problems.push("secret-looking value");
  return problems;
}
const md = "# ShiftMate\nVolunteer rotas without the group chat.\n\n## Features\n- Rota view\n\n## Getting started\nSet API token_ab12cd34ef in .env\n\n## Licence\nMIT";
console.log(lintReadme(md));
