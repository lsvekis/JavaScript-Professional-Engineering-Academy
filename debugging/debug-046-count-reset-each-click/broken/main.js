function like() {
  let count = 0;
  count += 1;
  return count;
}
like();
like();
const shown = like();
console.log(`Likes: ${shown}`);
