const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\n// " + Math.random());
const theme = await import(mod(`
  export let current = "light";
  export function toggle() { current = current === "light" ? "dark" : "light"; }
`));
const savedTheme = theme.current;
console.log("before: " + savedTheme);
theme.toggle();
console.log("after: " + savedTheme);
