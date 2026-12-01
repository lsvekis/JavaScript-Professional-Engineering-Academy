function checkPassword(pw) {
  if (pw.length < 10) return "At least 10 characters";
  if (!/\d/.test(pw)) return "Add a number";
  if (!/[A-Z]/.test(pw)) return "Add a capital letter";
  return "";
}
for (const pw of ["short1A", "longenoughpw", "longenough12", "Longenough12"]) {
  console.log(checkPassword(pw) || "OK");
}
