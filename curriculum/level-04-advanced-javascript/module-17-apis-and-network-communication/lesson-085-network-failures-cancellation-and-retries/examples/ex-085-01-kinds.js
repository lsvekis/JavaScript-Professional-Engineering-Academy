async function attempt(path) {
  try {
    const res = await fetch("https://api.example.com" + path);
    return res.ok ? "ok " + res.status : "server answered " + res.status;
  } catch (e) {
    return "request failed: " + e.name + " (" + e.message + ")";
  }
}
console.log(await attempt("/users/1"));
console.log(await attempt("/status/503"));
console.log(await attempt("/network-error"));
