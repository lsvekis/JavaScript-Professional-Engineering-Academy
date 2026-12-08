const sessions = { "s-sam": { name: "sam", role: "staff" }, "s-ada": { name: "ada", role: "admin" } };
function adminPage(req) {
  const user = sessions[req.headers.cookie];
  if (!user) return 401;
  const role = req.headers["x-role"] || user.role;
  return role === "admin" ? 200 : 403;
}
console.log("sam -> " + adminPage({ headers: { cookie: "s-sam", "x-role": "admin" } }));
console.log("ada -> " + adminPage({ headers: { cookie: "s-ada" } }));
