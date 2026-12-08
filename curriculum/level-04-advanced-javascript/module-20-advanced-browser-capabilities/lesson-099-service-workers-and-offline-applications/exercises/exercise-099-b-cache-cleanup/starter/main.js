// oldCaches(keys, current, prefix) returns the cache names to delete:
// names that start with prefix but are not current. Other apps' caches (other prefixes) must be kept.
const keys = ["notes-v1", "notes-v2", "notes-v3", "fonts-v1", "notes-images-v1"];
console.log(oldCaches(keys, "notes-v3", "notes-v"));
console.log(oldCaches(["notes-v3"], "notes-v3", "notes-v"));
