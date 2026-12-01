// Write validateBooking(values) -> errors object (pure, no DOM):
//   guests must be 1..6        -> guests: "1 to 6 guests"
//   checkout must be after checkin -> checkout: "Check-out must be after check-in"
// On submit: preventDefault, read values with FormData, set each field's
// custom validity, and log "booked" only when there are no errors,
// otherwise log the error field names joined with ",".
