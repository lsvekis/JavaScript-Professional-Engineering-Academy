function validateBooking(values) {
  const errors = {};
  const guests = Number(values.guests);
  if (!(guests >= 1 && guests <= 6)) errors.guests = "1 to 6 guests";
  if (!(values.checkout > values.checkin)) errors.checkout = "Check-out must be after check-in";
  return errors;
}
const form = document.querySelector("#booking");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const values = Object.fromEntries(new FormData(form));
  const errors = validateBooking(values);
  for (const name of ["guests", "checkout"]) form.elements[name].setCustomValidity(errors[name] || "");
  const names = Object.keys(errors);
  console.log(names.length ? names.join(",") : "booked");
});
form.requestSubmit();
