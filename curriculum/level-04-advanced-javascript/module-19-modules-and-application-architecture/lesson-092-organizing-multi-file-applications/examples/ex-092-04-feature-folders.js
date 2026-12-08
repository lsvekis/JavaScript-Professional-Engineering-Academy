const files = ["api/cart.js", "api/user.js", "logic/cart.js", "logic/user.js", "ui/cart.js", "ui/user.js"];
const byFeature = {};
for (const f of files) {
  const [layer, name] = f.split("/");
  const feature = name.replace(".js", "");
  (byFeature[feature] ??= []).push("features/" + feature + "/" + layer + ".js");
}
for (const [feature, list] of Object.entries(byFeature)) console.log(feature + ": " + list.join(", "));
