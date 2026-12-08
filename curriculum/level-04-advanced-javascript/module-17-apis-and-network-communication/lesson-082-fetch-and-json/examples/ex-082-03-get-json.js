async function getJSON(path) {
  const res = await fetch("https://api.example.com" + path);
  const data = await res.json().catch(() => null);
  if (!res.ok) throw new Error(`${res.status} ${res.statusText}: ${data?.error ?? "no details"}`);
  return data;
}
for (const path of ["/weather?city=Lisbon", "/weather?city=Atlantis", "/weather"]) {
  try {
    const w = await getJSON(path);
    console.log(w.city, w.temp + "°" + w.units, w.condition);
  } catch (e) {
    console.log("Error:", e.message);
  }
}
