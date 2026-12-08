// Build the search for #q, #status and #results:
//  - debounce input by 80 ms; terms shorter than 2 letters: status "Type at least 2 letters", clear results, no request
//  - cancel the previous request (AbortController); while loading, status "Searching…"
//  - success: one <li> per product "Name - $price" (2 decimals), status "<n> result(s)"
//  - no matches: status "No products match <term>"
//  - failure (not ok or network error, but not AbortError): status "Search is unavailable"
// Expose a `requests` counter. Then run the demo below.
const input = document.querySelector("#q");
const type = async (text) => { input.value = text; input.dispatchEvent(new Event("input")); await new Promise((r) => setTimeout(r, 200)); };
await type("p");
console.log(document.querySelector("#status").textContent);
await type("pe"); input.value = "pen"; input.dispatchEvent(new Event("input"));
await new Promise((r) => setTimeout(r, 200));
console.log(document.querySelector("#status").textContent, "|", document.querySelector("#results").textContent);
await type("zzz");
console.log(document.querySelector("#status").textContent);
console.log("requests:", requests);
