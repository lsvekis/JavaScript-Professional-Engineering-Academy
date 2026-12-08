function createSession(bug) {
  const hs = [];
  return {
    hypothesis(text) { const id = "h" + (hs.length + 1); hs.push({ id, text, result: undefined, log: [] }); return id; },
    experiment(id, description, confirmed) {
      const h = hs.find((x) => x.id === id);
      if (!h) throw new Error("Unknown hypothesis " + id);
      h.log.push(description); h.result = Boolean(confirmed);
    },
    summary() {
      const lines = ["Bug: expected " + bug.expected + ", got " + bug.actual];
      for (const h of hs) lines.push(h.id + " " + h.text + ": " + (h.result === undefined ? "untested" : h.result ? "confirmed" : "ruled out"));
      const confirmed = hs.find((h) => h.result === true), untested = hs.find((h) => h.result === undefined);
      lines.push(confirmed ? "Next: fix " + confirmed.text : untested ? "Next: test " + untested.text : "Next: new hypotheses needed");
      return lines;
    }
  };
}
const s = createSession({ expected: "total 30", actual: "total 1020" });
const a = s.hypothesis("items list is empty");
const b = s.hypothesis("prices are strings");
s.hypothesis("tax applied twice");
s.experiment(a, "logged items.length", false);
s.experiment(b, "logged typeof price", true);
console.log(s.summary().join("\n"));
