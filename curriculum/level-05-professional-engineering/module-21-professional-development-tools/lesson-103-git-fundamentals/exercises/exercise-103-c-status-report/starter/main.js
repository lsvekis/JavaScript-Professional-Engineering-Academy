// status(head, index, work) compares three snapshots ({ file: content }):
//   head = last commit, index = staging area, work = files on disk.
// Return lines, sorted by file name, for every file that is not clean:
//   "new file:   x"   in index but not in head
//   "staged:     x"   in index with different content from head
//   "modified:   x"   work differs from index (only if the file is in index)
//   "deleted:    x"   in index but missing from work
//   "untracked:  x"   in work but not in index
// A file can produce two lines (staged and then modified).
const head = { "a.js": "1", "b.js": "2", "c.js": "3" };
const index = { "a.js": "1", "b.js": "2b", "c.js": "3", "d.js": "4" };
const work = { "a.js": "1x", "b.js": "2b", "d.js": "4", "e.js": "5" };
status(head, index, work).forEach((l) => console.log(l));
