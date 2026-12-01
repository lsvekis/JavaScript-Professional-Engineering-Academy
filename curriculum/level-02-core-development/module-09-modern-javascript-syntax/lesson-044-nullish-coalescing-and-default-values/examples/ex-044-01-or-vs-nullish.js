const values = [0, "", false, null, undefined, 7];
for (const v of values) {
  console.log(String(v), "|", v || "fallback", "|", v ?? "fallback");
}
