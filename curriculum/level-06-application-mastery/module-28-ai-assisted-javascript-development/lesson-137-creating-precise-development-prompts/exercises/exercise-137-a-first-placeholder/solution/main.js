const template = "Write {name}. Test {name} with 3 cases.";
const prompt = template.replaceAll("{name}", "sum(list)");
console.log(prompt);
