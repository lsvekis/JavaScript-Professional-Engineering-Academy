// report(design, widths) returns one line per width: "<width>px: ok" or "<width>px: <problems joined with '; '>".
// design = { minColumn, gap, targets: [{ name, size }], fixedWidths: [{ name, width }] }
//   columns = max(1, floor((width + gap) / (minColumn + gap)))
//   problem "<name> wider than screen" for each fixed width greater than the screen width
//   problem "<name> target too small" for each target smaller than 24 (checked once per width line)
//   problem "single column" only when columns is 1 and width >= 768 (a wide screen wasting space)
// Problems are listed in that order: fixed widths, targets, single column.
const design = { minColumn: 280, gap: 16, targets: [{ name: "close icon", size: 20 }, { name: "book button", size: 44 }], fixedWidths: [{ name: "timetable", width: 720 }] };
console.log(report(design, [360, 800, 1280]).join("\n"));
console.log(report({ ...design, minColumn: 900, targets: [], fixedWidths: [] }, [800]).join("\n"));
