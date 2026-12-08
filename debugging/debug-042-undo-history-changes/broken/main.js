const draft = { title: "Report", tags: ["draft"] };
const snapshot = { ...draft };
draft.tags.push("urgent");
console.log(`Snapshot tags: ${snapshot.tags}`);
