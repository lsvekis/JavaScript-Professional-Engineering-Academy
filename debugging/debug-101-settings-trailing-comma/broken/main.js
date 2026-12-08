const settingsText = `{
  "editor.formatOnSave": true,
  "editor.tabSize": 2,
}`;
let line;
try { line = "formatOnSave: " + JSON.parse(settingsText)["editor.formatOnSave"]; }
catch (e) { line = e.name + ": the settings are not valid JSON"; }
console.log(line);
