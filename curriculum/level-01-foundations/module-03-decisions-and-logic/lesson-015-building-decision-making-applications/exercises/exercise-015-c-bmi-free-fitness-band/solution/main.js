const distance = 80;
const express = true;
let days;
if (distance <= 0) {
  console.log("Invalid distance");
} else {
  if (distance <= 10) {
    days = 1;
  } else if (distance <= 100) {
    days = 2;
  } else {
    days = 4;
  }
  if (express) days = Math.max(1, days - 1);
  console.log(`Delivery in ${days} ${days === 1 ? "day" : "days"}`);
}
