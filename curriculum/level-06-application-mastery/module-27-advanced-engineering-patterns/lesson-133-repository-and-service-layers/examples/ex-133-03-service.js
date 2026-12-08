const bookingsRepo = { rows: [], add(b) { this.rows.push(b); return b; }, forMemberOnDay(m, day) { return this.rows.filter((b) => b.member === m && b.day === day); } };
const classesRepo = { find: (id) => ({ yoga: { id: "yoga", capacity: 2, booked: 2 }, spin: { id: "spin", capacity: 10, booked: 3 } })[id] ?? null };
class LimitReached extends Error {}
const bookingService = {
  book(member, classId, day) {
    const cls = classesRepo.find(classId);
    if (!cls) throw new Error("No class " + classId);
    if (cls.booked >= cls.capacity) throw new LimitReached("Class full");
    if (bookingsRepo.forMemberOnDay(member, day).length >= 2) throw new LimitReached("Two bookings per day");
    return bookingsRepo.add({ member, classId, day });
  }
};
for (const [c, d] of [["spin", "mon"], ["yoga", "mon"], ["spin", "mon"], ["spin", "mon"], ["pilates", "tue"]]) {
  try { console.log("ok", bookingService.book("ada", c, d).classId); }
  catch (e) { console.log(e.constructor.name + ":", e.message); }
}
