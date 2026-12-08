const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const theme = await import(mod(`
  export let current = "light";
  export function toggle() { current = current === "light" ? "dark" : "light"; }
`));
console.log("before: " + theme.current);
theme.toggle();
console.log("after: " + theme.current);
