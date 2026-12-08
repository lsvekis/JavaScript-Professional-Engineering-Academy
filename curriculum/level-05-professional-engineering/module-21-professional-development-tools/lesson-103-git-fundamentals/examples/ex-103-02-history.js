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
for (const [file, text, msg] of [["a.js", "1", "Add a"], ["b.js", "2", "Add b"], ["a.js", "1!", "Update a"]]) {
  repo.write(file, text); repo.add(file); repo.commit(msg);
}
const log = repo.log();
console.log(log.map((l) => l.slice(8)));
const newest = repo.show(log[0].slice(0, 7));
console.log("parent of newest is", newest.parent === log[1].slice(0, 7) ? "the previous commit" : "?");
console.log("same content, same commit?", repo.commit("Nothing changed"));
