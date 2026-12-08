const settings = { prefs: { theme: "light", alerts: true } };
function setTheme(theme) {
  settings.prefs.theme = theme;
}
setTheme("dark");
console.log(settings.prefs.theme, settings.prefs.alerts);
