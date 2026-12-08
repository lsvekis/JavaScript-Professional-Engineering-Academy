const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const source = `
  export function isEmail(text) { return /^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(text); }
  export function isRequired(text) { return String(text ?? "").trim() !== ""; }
  export function validate(form) {
    const problems = [];
    if (!isRequired(form.name)) problems.push("name is required");
    if (!isEmail(form.email)) problems.push("email is invalid");
    return problems;
  }
`;
const validation = await import(mod(source));
console.log(validation.validate({ name: "Ada", email: "ada@example.com" }));
console.log(validation.validate({ name: "  ", email: "ada@example" }));
