const members = [{ id: 1, name: "Ada" }, { id: 2, name: "Sam" }, { id: 3, name: "Lee" }];
const classes = [{ id: 10, title: "Yoga" }, { id: 11, title: "Spin" }];
const bookings = [{ memberId: 1, classId: 10 }, { memberId: 2, classId: 10 }, { memberId: 1, classId: 11 }];
for (const c of classes) console.log(c.title + ":", bookings.filter((b) => b.classId === c.id).map((b) => members.find((m) => m.id === b.memberId).name).join(", "));
for (const m of members) console.log(m.name, "has", bookings.filter((b) => b.memberId === m.id).length, "booking(s)");
