const problems = [];
document.querySelectorAll("img").forEach((img, i) => { if (!img.hasAttribute("alt")) problems.push("image " + (i + 1) + " has no alt"); });
document.querySelectorAll("input").forEach((input) => {
  const labelled = (input.id && document.querySelector('label[for="' + input.id + '"]')) || input.getAttribute("aria-label");
  if (!labelled) problems.push("input #" + input.id + " has no label (placeholder is not a label)");
});
document.querySelectorAll("button").forEach((b, i) => {
  const name = (b.getAttribute("aria-label") || b.textContent).trim();
  if (!name) problems.push("button " + (i + 1) + " has no accessible name");
});
console.log(problems.length + " problems");
problems.forEach((p) => console.log("- " + p));
