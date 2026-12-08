const proto = { count: 0, tags: [] };
const a = Object.create(proto);
const b = Object.create(proto);
a.count = 5;
console.log(a.count, b.count, proto.count);
a.tags.push("shared!");
console.log(b.tags, proto.tags);
