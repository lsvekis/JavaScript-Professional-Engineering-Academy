const data = new FormData(document.querySelector("#contact"));
const obj = Object.fromEntries(data);
console.log(Object.keys(obj).join(","));
console.log(JSON.stringify(obj.name.trim()), data.has("newsletter"));
