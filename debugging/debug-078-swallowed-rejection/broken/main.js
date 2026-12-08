const save = (doc) => new Promise((resolve, reject) => setTimeout(() => reject(new Error("Disk quota exceeded")), 10));
function saveAndReport(doc) {
  return Promise.resolve(doc)
    .then((d) => {
      save(d).catch(() => {});
    })
    .then(() => console.log("Saved!"))
    .catch((e) => console.log("Save failed: " + e.message));
}
saveAndReport({ title: "Notes" });
