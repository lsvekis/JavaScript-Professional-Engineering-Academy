function checkPassword(pw) {
  // TODO: return the first failing message, or "":
  // "At least 10 characters", "Add a number", "Add a capital letter"
}
for (const pw of ["short1A", "longenoughpw", "longenough12", "Longenough12"]) {
  console.log(checkPassword(pw) || "OK");
}
