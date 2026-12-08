const { assert } = academy;
function joinWaitingList(cls, member) {
  if (cls.booked.includes(member)) return "You are already booked";
  if (cls.booked.length < cls.capacity) return "Places are still available: book instead";
  if (!cls.waiting.includes(member)) cls.waiting.push(member);
  return "You are number " + (cls.waiting.indexOf(member) + 1) + " on the waiting list";
}
const full = () => ({ capacity: 2, booked: ["Sam", "Lee"], waiting: [] });
const t = academy.tests();
t.test("Given a full class, when Ada joins, then she is number 1", () => assert.equal(joinWaitingList(full(), "Ada"), "You are number 1 on the waiting list"));
t.test("Given Ada is waiting, when she joins again, then her position is unchanged", () => { const c = full(); joinWaitingList(c, "Ada"); assert.equal(joinWaitingList(c, "Ada"), "You are number 1 on the waiting list"); });
t.test("Given free places, when Ada joins, then she is told to book", () => assert.equal(joinWaitingList({ capacity: 3, booked: ["Sam"], waiting: [] }, "Ada"), "Places are still available: book instead"));
t.run();
