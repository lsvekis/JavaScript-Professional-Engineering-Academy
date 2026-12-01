function loadSettings() {
  const defaults = { version: 2, theme: "light" };
  const text = localStorage.getItem("settings");
  if (text === null) return defaults;
  let data;
  try {
    data = JSON.parse(text);
  } catch {
    return defaults;
  }
  if (data && typeof data === "object" && data.version === 2 && typeof data.theme === "string") return data;
  return defaults;
}
for (const text of ["not json", "{\"version\":1,\"theme\":\"dark\"}", "{\"version\":2,\"theme\":\"dark\"}"]) {
  localStorage.setItem("settings", text);
  console.log(loadSettings().theme);
}
