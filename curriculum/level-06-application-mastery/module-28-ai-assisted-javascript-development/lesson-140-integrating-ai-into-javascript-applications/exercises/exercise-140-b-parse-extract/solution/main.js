function parseExtraction(reply) {
  let data;
  try { data = JSON.parse(reply); } catch { return { ok: false, error: "not JSON" }; }
  const arrayOf = (x, type) => Array.isArray(x) && x.every((v) => typeof v === type);
  if (!data || typeof data !== "object" || !arrayOf(data.emails, "string") || !arrayOf(data.numbers, "number")) return { ok: false, error: "wrong shape" };
  return { ok: true, emails: data.emails, numbers: data.numbers };
}
console.log(parseExtraction('{"emails":["ada@example.com"],"numbers":[3,12.5]}'));
console.log(parseExtraction("Sure! Here is the JSON you asked for"));
console.log(parseExtraction('{"emails":"ada@example.com","numbers":[]}'));
