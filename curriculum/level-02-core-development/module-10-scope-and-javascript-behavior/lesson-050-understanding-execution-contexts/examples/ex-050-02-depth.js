let depth = 0;
let maxDepth = 0;
function enter(levels) {
  depth++;
  maxDepth = Math.max(maxDepth, depth);
  if (levels > 0) enter(levels - 1);
  depth--;
}
enter(4);
console.log(maxDepth, depth);
