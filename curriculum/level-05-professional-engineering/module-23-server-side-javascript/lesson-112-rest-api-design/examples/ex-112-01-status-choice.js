function statusFor(method, outcome) {
  const table = {
    "GET ok": 200, "POST ok": 201, "PUT ok": 200, "PATCH ok": 200, "DELETE ok": 204,
    "any invalid": 400, "any unauthenticated": 401, "any forbidden": 403, "any missing": 404, "any conflict": 409
  };
  return table[method + " " + outcome] ?? table["any " + outcome] ?? 500;
}
for (const [m, o] of [["POST", "ok"], ["DELETE", "ok"], ["PATCH", "invalid"], ["GET", "missing"], ["POST", "conflict"], ["GET", "exploded"]]) console.log(m.padEnd(6), o.padEnd(9), statusFor(m, o));
