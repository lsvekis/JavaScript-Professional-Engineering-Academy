// lintReadme(md) returns an array of problems:
//   "missing title" when the first non-empty line does not start with "# "
//   "missing section: <name>" for each of Getting started, Features, Testing, Licence without a "## <name>" heading
//   "no live demo link" when there is no https:// URL on a line containing "demo" (any case)
//   "no screenshot" when there is no Markdown image ![...](...)
//   "secret-looking value" when the text matches /(sk|key|token)_[A-Za-z0-9]{8,}/
const md = "# ShiftMate\nVolunteer rotas without the group chat.\n\n## Features\n- Rota view\n\n## Getting started\nSet API token_ab12cd34ef in .env\n\n## Licence\nMIT";
console.log(lintReadme(md));
