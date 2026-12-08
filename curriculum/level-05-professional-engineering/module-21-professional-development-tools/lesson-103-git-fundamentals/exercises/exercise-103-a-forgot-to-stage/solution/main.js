// A tiny model of Git: content-addressed commits, each pointing at its parent.
function hash(text) { let h = 2166136261; for (const c of text) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; } return h.toString(16).padStart(8, "0").slice(0, 7); }
function createRepo() {
  const commits = new Map();
  let head = null, staged = {}, files = {};
  return {
    write(name, text) { files[name] = text; },
    add(name) { staged[name] = files[name]; },
    commit(message) {
      const parent = head ? commits.get(head) : null;
      const tree = { ...(parent ? parent.tree : {}), ...staged };
      if (parent && JSON.stringify(tree) === JSON.stringify(parent.tree)) return "nothing to commit";
      const id = hash(message + JSON.stringify(tree) + head);
      commits.set(id, { id, message, tree, parent: head });
      head = id; staged = {};
      return id;
    },
    status() {
      const committed = head ? commits.get(head).tree : {};
      return Object.keys(files).sort().map((f) => (f in staged ? "staged:   " : files[f] === committed[f] ? "clean:    " : f in committed ? "modified: " : "untracked:") + " " + f);
    },
    log() { const out = []; for (let id = head; id; id = commits.get(id).parent) out.push(id + " " + commits.get(id).message); return out; },
    show(id) { return commits.get(id); }
  };
}
const repo = createRepo();
repo.write("cart.js", "v1"); repo.add("cart.js"); repo.commit("Add cart");
repo.write("cart.js", "v2 (fixed)");
repo.add("cart.js");
const result = repo.commit("Fix cart rounding");
console.log(result === "nothing to commit" ? "nothing to commit" : "committed");
console.log(repo.status());
