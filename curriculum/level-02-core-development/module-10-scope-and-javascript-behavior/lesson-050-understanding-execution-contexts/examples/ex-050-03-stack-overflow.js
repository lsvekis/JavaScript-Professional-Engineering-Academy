function forever(n) {
  return forever(n + 1);
}
try {
  forever(0);
} catch (e) {
  console.log(e.name);
}
