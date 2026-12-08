// layerFor(description) returns "api", "logic", "state" or "ui" using keywords:
//   api:   fetch, request, server, endpoint
//   ui:    DOM, render, click, element, HTML
//   state: store, subscribe, current state
//   logic: anything else
// Check keywords case-insensitively in the order api, ui, state.
const jobs = ["Fetch products from the server", "Render the cart as HTML", "Calculate tax and discounts", "Store the current state and notify subscribers"];
for (const j of jobs) console.log(layerFor(j) + ": " + j);
