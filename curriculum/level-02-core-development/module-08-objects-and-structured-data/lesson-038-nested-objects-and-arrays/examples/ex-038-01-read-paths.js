const school = {
  name: "Hillside",
  classes: [
    { room: "A1", students: ["Ada", "Bo"] },
    { room: "B2", students: ["Cy"] }
  ]
};
console.log(school.classes[0].room);
console.log(school.classes[0].students[1]);
console.log(school.classes.length, school.classes[1].students.length);
