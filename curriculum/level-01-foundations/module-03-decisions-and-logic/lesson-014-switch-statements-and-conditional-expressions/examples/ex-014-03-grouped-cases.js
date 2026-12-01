const month = 2;
let days;
switch (month) {
  case 4: case 6: case 9: case 11:
    days = 30;
    break;
  case 2:
    days = 28;
    break;
  default:
    days = 31;
}
console.log(`Month ${month} has ${days} days`);
