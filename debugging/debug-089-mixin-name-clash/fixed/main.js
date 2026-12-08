const validating = { validate(data) { return Boolean(data.title); } };
const saving = { save(data) { return JSON.stringify(data); } };
const widget = Object.assign({}, saving, validating);
const data = { title: "Notes" };
console.log("valid: " + widget.validate(data));
console.log("saved: " + widget.save(data));
