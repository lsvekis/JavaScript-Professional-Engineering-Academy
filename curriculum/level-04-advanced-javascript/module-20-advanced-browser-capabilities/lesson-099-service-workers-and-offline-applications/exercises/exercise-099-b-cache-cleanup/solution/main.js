const oldCaches = (keys, current, prefix) => keys.filter((k) => k.startsWith(prefix) && k !== current);
const keys = ["notes-v1", "notes-v2", "notes-v3", "fonts-v1", "notes-images-v1"];
console.log(oldCaches(keys, "notes-v3", "notes-v"));
console.log(oldCaches(["notes-v3"], "notes-v3", "notes-v"));
