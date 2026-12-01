const zip = document.querySelector("#zip");
console.log(zip.matches(":invalid"));
zip.value = "90210";
console.log(zip.matches(":invalid"), zip.matches(":valid"));
