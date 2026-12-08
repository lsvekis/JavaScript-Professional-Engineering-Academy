const text = `# local settings
PORT=4000
DATABASE_URL="postgres://localhost/shop_dev"
GREETING='Hello, world'
EMPTY=
`;
function parseEnv(text) {
  const out = {};
  for (const raw of text.split("\n")) {
    const line = raw.trim();
    if (!line || line.startsWith("#")) continue;
    const i = line.indexOf("=");
    let value = line.slice(i + 1).trim();
    if (/^(["']).*\1$/.test(value)) value = value.slice(1, -1);
    out[line.slice(0, i).trim()] = value;
  }
  return out;
}
console.log(parseEnv(text));
