const vague = ["fast", "easy", "user-friendly", "secure", "some", "many", "etc", "should be able to", "as needed"];
const reqs = {
  R1: "The search should be fast and easy to use",
  R2: "Search results appear within 1 second for 95% of queries",
  R3: "Admins can export some reports as needed",
  R4: "Passwords are stored as Argon2 hashes"
};
for (const [id, text] of Object.entries(reqs)) {
  const found = vague.filter((w) => new RegExp("\\b" + w + "\\b", "i").test(text));
  console.log(id, found.length ? "vague: " + found.join(", ") : "testable");
}
