// wait(ms) resolves after ms milliseconds.
function wait(ms) {
  // TODO
}
// withTimeout(promise, ms) settles like promise, but rejects with
// new Error("Timed out after " + ms + " ms") if it takes longer than ms.
function withTimeout(promise, ms) {
  // TODO
}
withTimeout(wait(10).then(() => "fast"), 50).then((v) => console.log(v));
withTimeout(wait(80).then(() => "slow"), 30).catch((e) => console.log(e.message));
