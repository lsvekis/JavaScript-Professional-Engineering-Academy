const settingsJson = `{
  "editor.formatOnSave": true,
  "editor.tabSize": 2,
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "files.eol": "\\n"
}`;
const required = { "editor.formatOnSave": true, "editor.tabSize": 2, "eslint.validate": ["javascript"] };
const settings = JSON.parse(settingsJson);
for (const [key, want] of Object.entries(required)) {
  const have = settings[key];
  console.log((JSON.stringify(have) === JSON.stringify(want) ? "ok      " : "missing ") + key + (have === undefined ? "" : " = " + JSON.stringify(have)));
}
