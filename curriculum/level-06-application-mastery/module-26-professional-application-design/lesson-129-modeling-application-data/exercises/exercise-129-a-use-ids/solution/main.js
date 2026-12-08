const classes = { 10: { title: "Yoga 7am", room: "Studio A" } };
const bookings = [
  { id: 1, member: "Ada", classId: 10 },
  { id: 2, member: "Sam", classId: 10 }
];
classes[10].room = "Studio B";
console.log(bookings.map((b) => b.member + ": " + classes[b.classId].room).join(", "));
