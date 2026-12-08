async function getJSON(path) {
  const res = await fetch("https://api.example.com" + path);
  const data = await res.json();
  if (!res.ok) throw new Error("HTTP " + res.status + ": " + data.error);
  return data;
}
console.log((await getJSON("/users/2")).name);
try {
  await getJSON("/users/7");
} catch (e) {
  console.log(e.message);
}
