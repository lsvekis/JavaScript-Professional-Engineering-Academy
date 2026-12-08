const features = [
  { name: "Browse classes", core: true, days: 3 },
  { name: "Book a place", core: true, days: 4 },
  { name: "Cancel a booking", core: true, days: 2 },
  { name: "Waiting list", core: false, days: 3 },
  { name: "Payments", core: false, days: 8 },
  { name: "Admin timetable editor", core: true, days: 5 },
  { name: "Mobile app", core: false, days: 30 }
];
const budget = 15;
const mvp = features.filter((f) => f.core);
const used = mvp.reduce((s, f) => s + f.days, 0);
console.log("MVP:", mvp.map((f) => f.name).join(", "));
console.log("days:", used, "of", budget, used <= budget ? "(fits)" : "(cut more)");
console.log("later:", features.filter((f) => !f.core).map((f) => f.name).join(", "));
