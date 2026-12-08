function wait(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}
function withTimeout(promise, ms) {
  const timer = new Promise((_, reject) => setTimeout(() => reject(new Error("Timed out after " + ms + " ms")), ms));
  return Promise.race([promise, timer]);
}
withTimeout(wait(10).then(() => "fast"), 50).then((v) => console.log(v));
withTimeout(wait(80).then(() => "slow"), 30).catch((e) => console.log(e.message));
