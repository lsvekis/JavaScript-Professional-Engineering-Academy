async function hashName(name, content) {
  const bytes = new TextEncoder().encode(content);
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  const hex = [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
  return name.replace(/\.(\w+)$/, "." + hex.slice(0, 8) + ".$1");
}
(async () => {
  const v1 = { "app.js": "console.log('v1')", "vendor.js": "/* library */" };
  const v2 = { "app.js": "console.log('v2')", "vendor.js": "/* library */" };
  for (const file of Object.keys(v1)) {
    const a = await hashName(file, v1[file]), b = await hashName(file, v2[file]);
    console.log(file.padEnd(10), a === b ? "same name, cache kept" : "new name, users download it");
  }
})();
