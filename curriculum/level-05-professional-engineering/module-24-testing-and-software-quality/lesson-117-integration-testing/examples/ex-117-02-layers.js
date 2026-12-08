const { assert } = academy;
const t = academy.tests();
const validate = (body) => (typeof body.email === "string" && body.email.includes("@") ? [] : ["email is invalid"]);
const toUser = (form) => ({ name: form.name, emailAddress: form.email });          // maps a form to a user record
function signUp(form) { const user = toUser(form); const errors = validate(user); return errors.length ? { status: 400, errors } : { status: 201 }; }
t.test("unit: validate accepts an email", () => assert.deepEqual(validate({ email: "a@b.c" }), []));
t.test("unit: toUser copies the email", () => assert.equal(toUser({ email: "a@b.c" }).emailAddress, "a@b.c"));
t.test("integration: sign-up with a valid form", () => assert.equal(signUp({ name: "Ada", email: "ada@example.com" }).status, 201));
t.run();
