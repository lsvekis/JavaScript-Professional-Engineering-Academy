const tracked = new Set(["app.js", ".env"]);
const gitignore = [".env"];
function trackedAfterCleanup() {
  // .gitignore only stops NEW files from being added
  return tracked.has(".env");
}
console.log(".env tracked: " + trackedAfterCleanup());
