const draft = { title: "Report", tags: ["draft"] };
const snapshot = { ...draft, tags: [...draft.tags] };
draft.tags.push("urgent");
console.log(`Snapshot tags: ${snapshot.tags}`);
