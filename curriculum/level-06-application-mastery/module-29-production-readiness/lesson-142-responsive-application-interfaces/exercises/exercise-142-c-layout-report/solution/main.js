function report(design, widths) {
  return widths.map((width) => {
    const problems = [];
    for (const f of design.fixedWidths) if (f.width > width) problems.push(f.name + " wider than screen");
    for (const t of design.targets) if (t.size < 24) problems.push(t.name + " target too small");
    const columns = Math.max(1, Math.floor((width + design.gap) / (design.minColumn + design.gap)));
    if (columns === 1 && width >= 768) problems.push("single column");
    return width + "px: " + (problems.length ? problems.join("; ") : "ok");
  });
}
const design = { minColumn: 280, gap: 16, targets: [{ name: "close icon", size: 20 }, { name: "book button", size: 44 }], fixedWidths: [{ name: "timetable", width: 720 }] };
console.log(report(design, [360, 800, 1280]).join("\n"));
console.log(report({ ...design, minColumn: 900, targets: [], fixedWidths: [] }, [800]).join("\n"));
