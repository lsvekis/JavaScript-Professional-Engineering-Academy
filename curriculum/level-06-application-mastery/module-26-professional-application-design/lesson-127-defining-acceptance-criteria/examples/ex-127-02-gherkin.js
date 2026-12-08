const text = `Scenario: Join a full class's waiting list
  Given the class "Yoga 7am" has 0 places left
  And I am signed in as "Ada"
  When I join the waiting list
  Then I see "You are number 1 on the waiting list"`;
const steps = [];
let current = null;
for (const raw of text.split("\n").slice(1)) {
  const line = raw.trim();
  const [word, ...rest] = line.split(" ");
  if (["Given", "When", "Then"].includes(word)) current = word;
  steps.push({ kind: current, text: rest.join(" ") });
}
for (const s of steps) console.log(s.kind.padEnd(5), s.text);
