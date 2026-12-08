function createSignupService({ users, mailer, ids }) {
  return {
    signUp(email) {
      if (users.has(email)) return { ok: false, error: "already registered" };
      const id = ids();
      users.set(email, { id, email });
      mailer.send(email, "Welcome! Your id is " + id);
      return { ok: true, id };
    }
  };
}
const sent = [];
const service = createSignupService({
  users: new Map(),
  mailer: { send: (to, text) => sent.push(to + " | " + text) },
  ids: (() => { let n = 100; return () => "u" + ++n; })()
});
console.log(service.signUp("ada@example.com"));
console.log(service.signUp("ada@example.com"));
console.log(sent);
