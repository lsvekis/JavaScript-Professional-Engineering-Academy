const classes = { 10: { title: "Yoga 7am", room: "Studio A" } };
const bookings = [
  { id: 1, member: "Ada", classTitle: "Yoga 7am", room: "Studio A" },
  { id: 2, member: "Sam", classTitle: "Yoga 7am", room: "Studio A" }
];
classes[10].room = "Studio B";                       // the class moves
console.log(bookings.map((b) => b.member + ": " + b.room).join(", "));
