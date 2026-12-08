function loadScore(callback) {
  setTimeout(() => callback(87), 40);
}
const verdict = (score) => (score >= 50 ? "pass" : "fail");
console.log("Loading score...");
loadScore((score) => console.log("Score: " + score + " (" + verdict(score) + ")"));
