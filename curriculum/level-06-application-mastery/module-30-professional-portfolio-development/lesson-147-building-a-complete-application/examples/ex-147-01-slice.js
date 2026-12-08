// data
function createClassRepo() {
  const classes = new Map([[1, { id: 1, title: "Yoga", capacity: 2, booked: [] }], [2, { id: 2, title: "Spin", capacity: 10, booked: [] }]]);
  return { get: (id) => classes.get(id), save: (c) => classes.set(c.id, c), all: () => [...classes.values()] };
}
// service
function createBookingService(repo) {
  return {
    book(classId, member) {
      const c = repo.get(classId);
      if (!c) return { ok: false, error: "No such class" };
      if (c.booked.includes(member)) return { ok: false, error: "Already booked" };
      if (c.booked.length >= c.capacity) return { ok: false, error: c.title + " is full" };
      repo.save({ ...c, booked: [...c.booked, member] });
      return { ok: true };
    },
    list: () => repo.all().map((c) => ({ title: c.title, left: c.capacity - c.booked.length }))
  };
}
// view (here as text; in the app this renders HTML)
const view = (list, message) => list.map((c) => c.title + ": " + c.left + " left").join(" | ") + (message ? "  [" + message + "]" : "");
const service = createBookingService(createClassRepo());
for (const [id, who] of [[1, "ada"], [1, "ada"], [1, "sam"], [1, "zoe"]]) {
  const r = service.book(id, who);
  console.log(view(service.list(), r.ok ? who + " booked" : r.error));
}
