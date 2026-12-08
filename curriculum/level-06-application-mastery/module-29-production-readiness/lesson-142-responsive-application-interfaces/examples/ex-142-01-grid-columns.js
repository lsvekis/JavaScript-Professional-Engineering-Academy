function autoFitColumns(containerWidth, minCol, gap) {
  return Math.max(1, Math.floor((containerWidth + gap) / (minCol + gap)));
}
for (const width of [320, 600, 900, 1280]) {
  const cols = autoFitColumns(width, 240, 16);
  const colWidth = (width - gap(cols)) / cols;
  function gap(n) { return (n - 1) * 16; }
  console.log(width + "px:", cols, "column(s) of", Math.round(colWidth) + "px");
}
