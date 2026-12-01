const original = { name: "Plan A", tags: ["new"] };
const copy = { ...original };
copy.name = "Plan B";
copy.tags.push("edited");
console.log(original);
