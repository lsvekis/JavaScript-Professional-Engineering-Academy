const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const storeUrl = mod(`
  const items = [];
  export const add = (x) => items.push(x);
  export const size = () => items.length;
`);
const a = await import(storeUrl);
const b = await import(storeUrl);
a.add("lamp");
b.add("pen");
console.log(a === b, a.size(), b.size());
const fresh = await import(mod("export const size = () => 0;"));
console.log(fresh === a);
