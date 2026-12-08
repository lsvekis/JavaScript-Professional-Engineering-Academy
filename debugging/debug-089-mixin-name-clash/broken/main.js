const validating = { run(data) { return Boolean(data.title); } };
const saving = { run(data) { return JSON.stringify(data); } };
const widget = Object.assign({}, saving, validating);
const data = { title: "Notes" };
console.log("valid: " + widget.run(data));
console.log("saved: " + widget.run(data));
