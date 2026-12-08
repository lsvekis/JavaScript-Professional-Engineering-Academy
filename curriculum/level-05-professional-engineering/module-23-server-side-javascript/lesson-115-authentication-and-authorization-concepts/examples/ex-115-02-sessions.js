const sessions = new Map();
let counter = 0;
function newSessionId() { counter++; return "sess-" + counter.toString(36).padStart(6, "0"); } // real code: crypto.randomUUID()
function signIn(user) {
  const id = newSessionId();
  sessions.set(id, { userId: user.id, expires: Date.UTC(2026, 11, 8) });
  return "sid=" + id + "; HttpOnly; Secure; SameSite=Lax; Path=/";
}
function currentUser(cookieHeader, now) {
  const sid = /(?:^|; )sid=([^;]+)/.exec(cookieHeader || "")?.[1];
  const s = sid && sessions.get(sid);
  if (!s || now > s.expires) return null;
  return s.userId;
}
const setCookie = signIn({ id: 42 });
console.log(setCookie);
console.log(currentUser("theme=dark; sid=sess-000001", Date.UTC(2026, 11, 7)));
console.log(currentUser("sid=sess-000001", Date.UTC(2026, 11, 9)));
console.log(currentUser("sid=forged", Date.UTC(2026, 11, 7)));
