const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
// Write the source of a module with three named exports:
//   isEmail(text)    -> true when text has one "@" with characters on both sides and a "." after it
//   isRequired(text) -> true when text is not empty after trimming
//   validate(form)   -> an array of messages: "email is invalid", "name is required"
// Load it with import(mod(source)) into a const called validation, then:
const source = `
  // TODO
`;
const validation = await import(mod(source));
console.log(validation.validate({ name: "Ada", email: "ada@example.com" }));
console.log(validation.validate({ name: "  ", email: "ada@example" }));
