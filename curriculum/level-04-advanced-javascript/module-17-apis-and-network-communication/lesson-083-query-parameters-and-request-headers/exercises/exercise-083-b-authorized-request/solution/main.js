async function loadProfile(token) {
  const res = await fetch("https://api.example.com/profile", { headers: { Authorization: "Bearer " + token } });
  if (!res.ok) return "Not signed in (" + res.status + ")";
  const p = await res.json();
  return p.name + " (" + p.plan + ")";
}
console.log(await loadProfile("demo-token"));
console.log(await loadProfile("wrong"));
