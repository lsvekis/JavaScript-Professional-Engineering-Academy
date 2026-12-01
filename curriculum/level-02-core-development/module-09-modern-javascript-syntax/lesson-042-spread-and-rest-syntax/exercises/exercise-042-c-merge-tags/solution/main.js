function mergeTags(...lists) {
  const all = [].concat(...lists);
  return [...new Set(all)];
}
console.log(mergeTags(["js", "web"], ["web", "css"], ["js"]));
