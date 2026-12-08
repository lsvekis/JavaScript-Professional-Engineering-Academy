const appDefaults = { theme: "light", fontSize: 14, language: "en" };
const teamSettings = Object.create(appDefaults);
teamSettings.language = "fr";
const userSettings = Object.create(teamSettings);
userSettings.fontSize = 18;
const labels = new Map([[appDefaults, "app"], [teamSettings, "team"], [userSettings, "user"]]);
function describe(settings) {
  return Object.keys(appDefaults).map((key) => {
    let layer = settings;
    while (!Object.hasOwn(layer, key)) layer = Object.getPrototypeOf(layer);
    return key + "=" + settings[key] + " (" + labels.get(layer) + ")";
  }).join(", ");
}
console.log(describe(userSettings));
