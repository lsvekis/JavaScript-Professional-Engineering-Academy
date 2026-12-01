const saved = { theme: null, fontSize: 14 };
const { fontSize } = saved;
const theme = saved.theme ?? "light";
console.log(`Theme: ${theme}`);
