// In a browser page, JavaScript can change what you see.
const status = document.querySelector("#status");
status.textContent = "JavaScript changed this sentence.";
console.log("Updated:", status.textContent);
