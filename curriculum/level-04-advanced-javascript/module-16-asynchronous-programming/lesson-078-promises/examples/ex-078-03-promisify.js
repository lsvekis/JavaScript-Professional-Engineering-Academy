function readSetting(name, callback) {
  setTimeout(() => {
    const settings = { theme: "dark", lang: "en" };
    name in settings ? callback(null, settings[name]) : callback(new Error("Unknown setting " + name));
  }, 10);
}
const readSettingAsync = (name) => new Promise((resolve, reject) => {
  readSetting(name, (err, value) => (err ? reject(err) : resolve(value)));
});
readSettingAsync("theme").then((v) => console.log("theme =", v));
readSettingAsync("font").catch((e) => console.log(e.message));
