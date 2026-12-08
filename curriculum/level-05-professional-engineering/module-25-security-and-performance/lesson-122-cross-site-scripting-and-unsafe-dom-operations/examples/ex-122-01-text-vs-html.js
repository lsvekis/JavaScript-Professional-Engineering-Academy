const hostile = '<img src="data:," onerror="window.ranXss = true">Hi';
document.querySelector("#safe").textContent = hostile;
document.querySelector("#unsafe").innerHTML = hostile;
console.log("safe images:", document.querySelectorAll("#safe img").length);
console.log("unsafe images:", document.querySelectorAll("#unsafe img").length);
console.log("safe shows:", document.querySelector("#safe").textContent.slice(0, 12));
