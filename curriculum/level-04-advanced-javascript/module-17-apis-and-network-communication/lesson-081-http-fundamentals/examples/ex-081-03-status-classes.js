function describe(status) {
  if (status >= 200 && status < 300) return "success";
  if (status >= 300 && status < 400) return "redirect";
  if (status >= 400 && status < 500) return "client error";
  if (status >= 500) return "server error";
  return "informational";
}
for (const code of [200, 201, 404, 422, 503]) {
  const res = await fetch("https://api.example.com/status/" + code);
  console.log(code, res.statusText, "-", describe(res.status), "- ok:", res.ok);
}
