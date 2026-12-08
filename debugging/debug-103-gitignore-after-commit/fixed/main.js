const tracked = new Set(["app.js", ".env"]);
const gitignore = [".env"];
function trackedAfterCleanup() {
  // git rm --cached .env : stop tracking it but keep the file on disk
  for (const pattern of gitignore) tracked.delete(pattern);
  return tracked.has(".env");
}
console.log(".env tracked: " + trackedAfterCleanup());
