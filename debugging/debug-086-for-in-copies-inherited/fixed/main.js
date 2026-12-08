const defaults = { theme: "light", fontSize: 14, language: "en" };
const user = Object.create(defaults);
user.fontSize = 18;
function changesOnly(settings) {
  const out = {};
  for (const key of Object.keys(settings)) out[key] = settings[key];
  return out;
}
console.log(changesOnly(user));
