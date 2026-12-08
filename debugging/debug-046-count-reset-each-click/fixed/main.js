let count = 0;
function like() {
  count += 1;
  return count;
}
like();
like();
const shown = like();
console.log(`Likes: ${shown}`);
