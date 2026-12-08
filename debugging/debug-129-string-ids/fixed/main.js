const members = [{ id: 1, name: "Ada" }, { id: 2, name: "Sam" }];
const bookings = JSON.parse('[{"memberId":"1","cls":"Yoga"},{"memberId":"2","cls":"Yoga"}]').map((b) => ({ ...b, memberId: Number(b.memberId) }));
for (const b of bookings) {
  const m = members.find((x) => x.id === b.memberId);
  console.log((m ? m.name : "Unknown member") + " -> " + b.cls);
}
