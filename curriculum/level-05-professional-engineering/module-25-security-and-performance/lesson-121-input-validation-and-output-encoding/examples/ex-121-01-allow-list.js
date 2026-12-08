const blockList = (s) => !/<script>/i.test(s);
const allowList = (s) => /^[a-z0-9_-]{3,20}$/.test(s);
for (const name of ["ada_99", "<script>x</script>", "<SCRIPT >x", "<img src=x onerror=1>", "a", "Ada Lovelace"]) {
  console.log(name.padEnd(22), "block-list:", blockList(name) ? "accept" : "reject", "| allow-list:", allowList(name) ? "accept" : "reject");
}
