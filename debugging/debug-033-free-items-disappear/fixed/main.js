const lines = [
  { name: "Mug", price: 8 },
  { name: "Tote", price: 0 },
  { name: "Tea", price: 5 },
  { name: "Unknown", price: undefined }
];
const valid = lines.filter((l) => typeof l.price === "number");
console.log("Lines:", valid.map((l) => l.name).join(", "));
