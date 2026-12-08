const source = `
/**
 * Creates a booking for a member.
 * @param {string} memberId - The member's id.
 * @param {number} classId - The class to book.
 * @returns {Booking}
 */
export function createBooking(memberId, classId) {}

/**
 * Cancels a booking and frees the place.
 * @param {string} bookingId
 */
export function cancelBooking(bookingId) {}

export function internalHelper() {}
`;
const docs = [...source.matchAll(/\/\*\*([\s\S]*?)\*\/\s*export function (\w+)\(([^)]*)\)/g)].map(([, body, name, params]) => {
  const summary = body.split("\n").map((l) => l.replace(/^\s*\*\s?/, "").trim()).find((l) => l && !l.startsWith("@"));
  return "| `" + name + "(" + params + ")` | " + summary + " |";
});
console.log(["| Function | Description |", "| --- | --- |", ...docs].join("\n"));
const undocumented = [...source.matchAll(/export function (\w+)/g)].map((m) => m[1]).filter((n) => !docs.some((d) => d.includes("`" + n + "(")));
console.log("undocumented exports:", undocumented);
