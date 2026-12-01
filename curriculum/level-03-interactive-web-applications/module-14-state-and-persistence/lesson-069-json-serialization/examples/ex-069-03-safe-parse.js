function loadJSON(key, fallback) {
  const text = localStorage.getItem(key);
  if (text === null) return fallback;
  try {
    return JSON.parse(text);
  } catch (error) {
    console.log("Ignoring bad data:", error.name);
    return fallback;
  }
}
localStorage.setItem("prefs", "{theme: 'dark'}");
console.log(JSON.stringify(loadJSON("prefs", { theme: "light" })));
console.log(JSON.stringify(loadJSON("nothing", [])));
