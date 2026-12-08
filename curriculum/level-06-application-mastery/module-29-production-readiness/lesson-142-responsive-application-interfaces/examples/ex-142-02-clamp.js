const rem = 16;
function fluid(viewport, min = 1, preferredRem = 0.75, preferredVw = 1.5, max = 1.5) {
  const preferred = preferredRem * rem + (preferredVw / 100) * viewport;
  return Math.min(Math.max(preferred, min * rem), max * rem);
}
for (const vw of [320, 768, 1200, 1920]) console.log(vw + "px viewport -> " + fluid(vw).toFixed(1) + "px text");
