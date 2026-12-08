const project = {
  name: "ClassBook", tagline: "Book fitness classes from your phone.", demo: "https://example.github.io/classbook/",
  features: ["Browse the week's classes", "Book and cancel a place", "Waiting list", "Admin timetable editor"],
  stack: ["JavaScript (ES modules)", "Node test runner", "localStorage + JSON API"],
  scripts: { start: "npm start", test: "npm test" }, licence: "MIT"
};
const md = [
  "# " + project.name, "", project.tagline, "", "**Live demo:** " + project.demo, "", "![Screenshot](docs/screenshot.png)", "",
  "## Features", ...project.features.map((f) => "- " + f), "",
  "## Getting started", "```", "npm install", "cp .env.example .env", project.scripts.start, "```", "",
  "## Testing", "`" + project.scripts.test + "`", "", "## Built with", project.stack.join(" · "), "", "## Licence", project.licence
].join("\n");
console.log(md.split("\n").filter((l) => l.startsWith("#")).join(" | "));
console.log(md.split("\n").length, "lines");
